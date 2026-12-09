// Registrations for the workshop page (index.html): the sign-up popup posts here, and this sends the person to
// Ana's Kit through the v4 API. Posting from the page straight to Kit's public form address gets
// parked by Kit's bot check ("one more step"), which nobody sees, so nobody gets added.
// Needs KIT_API_KEY (a Kit v4 API key, Vercel environment variable). Optional: KIT_SEQUENCE_ID, the
// "EP · Confirmation" sequence, so someone who signs up again gets the "You're in." email again
// (the form's visual automation only runs the first time someone joins the form).
// Optional: KIT_TAG_ID, Kit tag id(s), comma separated, put straight on every sign-up (for example ep_registered), so the
// tag no longer depends on the form's automation. KIT_SUBSTACK_TAG_ID: tag id(s) only for sign-ups with ref=substack.
// Optional: FLODESK_API_KEY and FLODESK_SEGMENT_ID (segment id(s), comma separated): every sign-up is also added to
// Flodesk, best effort, in parallel with Kit, at most 3 seconds, never changes the answer.
var FORM_ID = process.env.KIT_REG_FORM_ID || '10120079';
var FIELDS = ['ref', 'situation', 'sticky_variant', 'utm_source', 'utm_medium', 'utm_campaign'];
var dns = require('dns').promises;
// Can this email's domain receive mail? A made-up or misspelled domain (gmial.co, hotmal.com) has no mail server.
// Only a clear "this domain doesn't exist" (no mail server and no address at all) says no; a slow or failed lookup
// lets the sign-up through.
async function canReceive(domain) {
  var look = function (q) { return Promise.race([q, new Promise(function (ok) { setTimeout(function () { ok('slow') }, 2500) })]) };
  try { await look(dns.resolveMx(domain)); return true } catch (e) { if (e.code !== 'ENOTFOUND') return true }
  try { await look(dns.resolve4(domain)); return true } catch (e) { return e.code !== 'ENOTFOUND' }
}
var THROWAWAY = /^(mailinator\.com|guerrillamail\.(com|net)|sharklasers\.com|10minutemail\.(com|net)|temp-?mail\.(com|org|net|dev)|yopmail\.(com|fr)|trashmail\.com|getnada\.com|maildrop\.cc|throwawaymail\.com|fakeinbox\.com|dispostable\.com|example\.(com|org|net)|test\.com|domain\.com)$/;
var ORIGINS = /^https:\/\/(2026-ana-calin[a-z0-9-]*\.vercel\.app|exitplan\.howwegrowtoday\.com)$/;

// Every sign-up also goes to the "Registrants" tab of Ana's Google Sheet (tools/survey-sheet.gs), best effort: it waits
// at most 3.5 seconds and never changes the answer. Needs SURVEY_SHEET_URL and SURVEY_SHEET_KEY, as for the survey.
function toSheet(row) {
  var url = process.env.SURVEY_SHEET_URL, key = process.env.SURVEY_SHEET_KEY;
  if (!url || !key) return Promise.resolve();
  var post = fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, redirect: 'follow', body: JSON.stringify({ key: key, row: row }) })
    .catch(function () {});
  return Promise.race([post, new Promise(function (ok) { setTimeout(ok, 3500) })]);
}

function ids(v) { return String(v || '').split(',').map(function (x) { return x.trim() }).filter(Boolean) }
function capped(p, ms) { return Promise.race([p.catch(function () { return 'error' }), new Promise(function (ok) { setTimeout(function () { ok('slow') }, ms) })]) }
// Flodesk: POST /v1/subscribers creates or updates by email; the key is the Basic auth username with an empty password.
function toFlodesk(email, name) {
  var key = process.env.FLODESK_API_KEY;
  if (!key) return Promise.resolve('off');
  var body = { email: email, segment_ids: ids(process.env.FLODESK_SEGMENT_ID) };
  if (name) body.first_name = name;
  return capped(fetch('https://api.flodesk.com/v1/subscribers', {
    method: 'POST',
    headers: { Authorization: 'Basic ' + Buffer.from(key + ':').toString('base64'), 'Content-Type': 'application/json', 'User-Agent': 'Exit Plan site (exitplan.howwegrowtoday.com)' },
    body: JSON.stringify(body)
  }).then(function (r) { return r.ok ? 'ok' : 'error ' + r.status }), 3000);
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  var origin = req.headers.origin || '';
  if (origin && !ORIGINS.test(origin)) return res.status(403).json({ ok: false });
  var key = process.env.KIT_API_KEY;
  if (!key) return res.status(503).json({ ok: false, error: 'not_configured' });

  var b = req.body || {};
  if (typeof b === 'string') { try { b = Object.fromEntries(new URLSearchParams(b)) } catch (e) { b = {} } }
  if (b.ep_check) return res.status(200).json({ ok: true }); // the hidden honeypot field: only bots fill it
  var email = String(b.email_address || '').trim().toLowerCase();
  var name = String(b.first_name || '').trim().slice(0, 60);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || email.length > 254) return res.status(400).json({ ok: false, error: 'email' });
  var domain = email.slice(email.lastIndexOf('@') + 1);
  if (THROWAWAY.test(domain)) return res.status(400).json({ ok: false, error: 'email_domain' });
  if (!(await canReceive(domain))) return res.status(400).json({ ok: false, error: 'email_domain' });
  var fields = {};
  FIELDS.forEach(function (k) { var v = b['fields[' + k + ']']; if (v != null && v !== '') fields[k] = String(v).slice(0, 200) });

  var kit = function (path, body) {
    return fetch('https://api.kit.com/v4' + path, {
      method: 'POST',
      headers: { 'X-Kit-Api-Key': key, 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(body)
    });
  };
  var sheet = function (again, kitResult) {
    return toSheet({ kind: 'register', page: 'reg', first: name, email: email, ref: fields.ref || '', tz: String(b.tz || '').slice(0, 60),
      situation: fields.situation || '', again: again ? 'yes' : '', utm_source: fields.utm_source || '', utm_medium: fields.utm_medium || '',
      utm_campaign: fields.utm_campaign || '', sticky_variant: fields.sticky_variant || '', kit: kitResult });
  };
  var flo = toFlodesk(email, name);
  try {
    var s = await kit('/subscribers', { email_address: email, first_name: name || null, fields: fields });
    if (s.status === 422 && Object.keys(fields).length) s = await kit('/subscribers', { email_address: email, first_name: name || null });
    if (!s.ok) { await sheet(false, 'error ' + s.status); return res.status(502).json({ ok: false, error: 'kit_subscriber_' + s.status }); }
    var f = await kit('/forms/' + FORM_ID + '/subscribers', { email_address: email, referrer: String(b.referrer || req.headers.referer || '').slice(0, 500) || null });
    if (!f.ok) { await sheet(false, 'error ' + f.status); return res.status(502).json({ ok: false, error: 'kit_form_' + f.status }); }
    var again = f.status === 200; // 200 = already on the form (signed up before), 201 = first time
    var tags = ids(process.env.KIT_TAG_ID).concat(fields.ref === 'substack' ? ids(process.env.KIT_SUBSTACK_TAG_ID) : []);
    var after = tags.map(function (t) { return capped(kit('/tags/' + t + '/subscribers', { email_address: email }), 3000) });
    if (again && process.env.KIT_SEQUENCE_ID) after.push(kit('/sequences/' + process.env.KIT_SEQUENCE_ID + '/subscribers', { email_address: email }));
    after.push(flo);
    await Promise.all(after);
    await sheet(again, 'ok');
    return res.status(200).json({ ok: true, again: again, created: f.status === 201 });
  } catch (e) {
    await sheet(false, 'unreachable');
    return res.status(502).json({ ok: false, error: 'kit_unreachable' });
  }
};
