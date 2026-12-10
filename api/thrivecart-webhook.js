// After a ThriveCart purchase: ThriveCart calls this, and it adds the buyer to Ana's Flodesk segments.
//   The Exit Lab (product 7, pay in full or 2 payments)  ->  exitlab_buyer
//   Built For You (upsell 3, the $3,000 one-click upsell) ->  Built For You buyers
// Every Exit Lab sales email excludes exitlab_buyer, so a buyer stops getting them.
// Lab buyers are also tagged in Kit (ep_lab_full or ep_lab_2pay, plus ep_registered), as the Stripe webhook does, because
// the buyer receipt email lives in Kit (Sean, Dec 9: "Keep it on Kit"). Needs KIT_API_KEY, already set for the site.
//
// Why this exists: Flodesk's own ThriveCart trigger lists products but not upsells, and ThriveCart's Flodesk rule could
// not load Ana's segments (Dec 9). The Exit Lab is also covered by the Flodesk workflow "Exit Lab buyers (ThriveCart
// purchase)"; adding someone to a segment twice is harmless.
//
// Set up in ThriveCart: Settings > API & Webhooks > Webhooks & notifications > Add webhook
//   URL: https://exitplan.howwegrowtoday.com/api/thrivecart-webhook/  (with the final slash: the site redirects without it)
//   ThriveCart checks the URL with a HEAD request first; this answers 200.
// Vercel environment variables (Production):
//   FLODESK_API_KEY     Flodesk > Account > Integrations > API keys
//   THRIVECART_SECRET   ThriveCart > Settings > API & Webhooks > ThriveCart order validation > secret word.
//                       Every webhook carries it as thrivecart_secret; a call without the right one is refused.
//   FLODESK_SEG_LAB, FLODESK_SEG_BFY  optional: segment ids, if the segments are ever replaced.
//
// Only order.success counts (the first payment, so 2-payment buyers are tagged right away). Rebills, refunds and other
// products are answered "ignored". Test-mode orders are tagged too, so a test with your own email shows up in Flodesk;
// never test with a lead's email.
var count = require('./_count');
var FLODESK = 'https://api.flodesk.com/v1';
var LAB_PRODUCT = '7';
var BFY_UPSELL = '3';
var SEG_LAB = process.env.FLODESK_SEG_LAB || '6b194dbe227f833962413d06';   // exitlab_buyer
var SEG_BFY = process.env.FLODESK_SEG_BFY || '6b196a8504ceeca1dd54949f';   // Built For You buyers

// ThriveCart posts form fields with bracket names (customer[email], order[charges][0][item_id]). Depending on the parser
// they arrive flat ("customer[email]") or nested; read either.
function pick(b, path) {
  var flat = path[0] + path.slice(1).map(function (p) { return '[' + p + ']' }).join('');
  if (b[flat] !== undefined) return b[flat];
  var v = b;
  for (var i = 0; i < path.length; i++) { if (v == null || typeof v !== 'object') return undefined; v = v[path[i]] }
  return v;
}

function parse(req) {
  var b = req.body || {};
  if (typeof b === 'string') {
    try { b = JSON.parse(b) } catch (e) { b = Object.fromEntries(new URLSearchParams(b)) }
  }
  return b;
}

// every "product-7" / "upsell-3" this order contains
function items(b) {
  var out = [];
  var flat = String(pick(b, ['purchase_map_flat']) || '');
  flat.split(',').forEach(function (s) { s = s.trim(); if (s) out.push(s) });
  for (var k in b) {   // flat keys: purchase_map[0], order[charges][0][item_type]
    if (/^purchase_map\[\d+\]$/.test(k)) out.push(String(b[k]));
    var m = k.match(/^order\[charges\]\[(\d+)\]\[item_type\]$/);
    if (m) out.push(b[k] + '-' + b['order[charges][' + m[1] + '][item_id]']);
  }
  var pm = b.purchase_map;
  if (Array.isArray(pm)) pm.forEach(function (s) { out.push(String(s)) });
  var ch = b.order && b.order.charges;
  if (ch && typeof ch === 'object') Object.keys(ch).forEach(function (i) { out.push(ch[i].item_type + '-' + ch[i].item_id) });
  return out;
}

async function flodesk(path, body, key) {
  var r = await fetch(FLODESK + path, {
    method: 'POST',
    headers: { Authorization: 'Basic ' + Buffer.from(key + ':').toString('base64'), 'Content-Type': 'application/json',
      'User-Agent': 'exitplan-site' },
    body: JSON.stringify(body)
  });
  if (!r.ok) throw new Error('flodesk_' + r.status);
  return r.json().catch(function () { return {} });
}

// The Lab's 2-payment pricing option. ThriveCart names the option a buyer chose in the order's charges
// (payment_plan_id, or a plan name such as "2 monthly payments of $850"); anything else counts as paid in full.
var PLAN_2PAY = process.env.THRIVECART_PLAN_2PAY || '41973';
function twoPay(b) {
  for (var k in b) {
    var v = b[k];
    if (/payment_plan/.test(k) && (String(v) === PLAN_2PAY || /2 monthly payments/i.test(String(v)))) return true;
  }
  var ch = b.order && b.order.charges;
  if (ch && typeof ch === 'object') {
    for (var i in ch) {
      var c = ch[i] || {};
      if (String(c.payment_plan_id) === PLAN_2PAY || /2 monthly payments/i.test(String(c.payment_plan_name || ''))) return true;
    }
  }
  return false;
}

// Kit: the same tags the Stripe webhook gives a Lab buyer, so Kit's buyer automation sends the receipt email
// (tools/emails/kit-buyer-email.html). Tags are found by name, or made, unless their ids are set.
async function kitTags(email, first, what) {
  var kitKey = process.env.KIT_API_KEY;
  var kit = function (p, body) {
    return fetch('https://api.kit.com/v4' + p, {
      method: 'POST',
      headers: { 'X-Kit-Api-Key': kitKey, 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(body)
    });
  };
  var sub = await kit('/subscribers', { email_address: email, first_name: first || null });
  if (!sub.ok) throw new Error('kit_subscriber_' + sub.status);
  var byName = async function (envId, name) {
    if (envId) return envId;
    var t = await kit('/tags', { name: name });
    if (!t.ok) throw new Error('kit_tag_lookup_' + t.status);
    return (await t.json()).tag.id;
  };
  var tags = [
    what === 'lab_plan' ? await byName(process.env.KIT_TAG_LAB_2PAY, 'ep_lab_2pay') : await byName(process.env.KIT_TAG_LAB_FULL, 'ep_lab_full'),
    await byName(process.env.KIT_TAG_ID, 'ep_registered')
  ];
  for (var i = 0; i < tags.length; i++) {
    var r = await kit('/tags/' + tags[i] + '/subscribers', { email_address: email });
    if (!r.ok) throw new Error('kit_tag_' + r.status);
  }
  return tags.length;
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method === 'HEAD' || req.method === 'GET') return res.status(200).end();
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  var key = process.env.FLODESK_API_KEY, secret = process.env.THRIVECART_SECRET;
  // the secret is required; each of Flodesk and Kit runs when its own key is set
  if (!secret || (!key && !process.env.KIT_API_KEY)) return res.status(503).json({ ok: false, error: 'not_configured' });

  var b = parse(req);
  if (String(pick(b, ['thrivecart_secret']) || '') !== secret) return res.status(401).json({ ok: false, error: 'secret' });

  var event = String(pick(b, ['event']) || '');
  if (event !== 'order.success') return res.status(200).json({ ok: true, ignored: event || 'no_event' });

  var got = items(b);
  var segs = [];
  if (got.indexOf('product-' + LAB_PRODUCT) >= 0 || String(pick(b, ['base_product']) || '') === LAB_PRODUCT) segs.push(SEG_LAB);
  if (got.indexOf('upsell-' + BFY_UPSELL) >= 0) segs.push(SEG_BFY, SEG_LAB);   // Built For You buyers are Lab buyers
  segs = segs.filter(function (s, i) { return segs.indexOf(s) === i });
  if (!segs.length) return res.status(200).json({ ok: true, ignored: 'other_product' });

  // the Exit Lab page counter (api/_count.js, Dec 10): one sale per order id, so a ThriveCart retry never counts twice.
  // Test orders are counted apart ("sale_test"). Only the order id is kept, never who bought. Does nothing if not set up.
  if (segs.indexOf(SEG_LAB) >= 0) {
    var oid = String(pick(b, ['order_id']) || pick(b, ['invoice_id']) || '').replace(/[^\w-]/g, '').slice(0, 60);
    var isTest = /test/i.test(String(pick(b, ['mode']) || ''));
    if (oid) {
      var fresh = await count.redis([['SADD', 'ep:orders', oid]]);
      var sk = isTest ? 'sale_test' : 'sale';   // and which way they paid (Dec 10): sale|plan:full or sale|plan:plan
      if (fresh && fresh[0] === 1) await count.redis([['HINCRBY', 'ep:' + count.nyDay(), sk, 1], ['HINCRBY', 'ep:' + count.nyDay(), sk + '|plan:' + (twoPay(b) ? 'plan' : 'full'), 1], ['EXPIRE', 'ep:' + count.nyDay(), 60 * 60 * 24 * 120]]);
    }
  }

  var email = String(pick(b, ['customer', 'email']) || '').trim().toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return res.status(400).json({ ok: false, error: 'email' });
  var first = String(pick(b, ['customer', 'first_name']) || '').trim();
  var last = String(pick(b, ['customer', 'last_name']) || '').trim();

  // Flodesk and Kit run on their own: one failing never stops the other. Any failure answers 500 so
  // ThriveCart retries; both steps are safe to repeat.
  var sub = { email: email };
  if (first) sub.first_name = first;
  if (last) sub.last_name = last;
  var errors = [], segDone = 0, tagged = 0;
  if (key) {
    try {
      await flodesk('/subscribers', sub, key);   // creates them, or updates the name of someone already there
      await flodesk('/subscribers/' + encodeURIComponent(email) + '/segments', { segment_ids: segs }, key);
      segDone = segs.length;
    } catch (e) { errors.push('flodesk: ' + String(e && e.message || e)); }
  }
  if (process.env.KIT_API_KEY) {
    try { tagged = await kitTags(email, first, twoPay(b) ? 'lab_plan' : 'lab_full'); }
    catch (e) { errors.push('kit: ' + String(e && e.message || e)); }
  }
  var out = { ok: !errors.length, segments: segDone, kit: tagged, mode: String(pick(b, ['mode']) || '') };
  if (errors.length) out.errors = errors;
  console.log('thrivecart-webhook', JSON.stringify({ items: got, segments: segDone, kit: tagged, errors: errors, mode: out.mode }));
  return res.status(errors.length ? 500 : 200).json(out);
};
