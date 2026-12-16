// The numbers behind the private stats page /lab-stats/ (Thea, Dec 10): per New York day, from Dec 9 to today, the
// Exit Lab page counts kept by api/ep-hit.js and the sales counted by api/thrivecart-webhook.js.
// Needs the Upstash database (api/_count.js) and STATS_KEY, a secret word of your own set in Vercel (Production).
// The page sends it as the "x-stats-key" header; a wrong or missing word gets nothing.
// The event funnel (Dec 10): Kit tag counts (registered, VIP, Exit Lab buyers), read with KIT_API_KEY and kept 10 minutes,
// and the numbers no tool here can read (Zoom attendance, replay plays, list size), typed on the stats page and kept in
// "ep:manual". POST {manual:{live1: 812}} with the key saves them; an empty value removes one.
var crypto = require('crypto');
var C = require('./_count');
var FIRST = Date.UTC(2026, 11, 9, 12);   // Dec 9, the day the Exit Lab offer was first shown live

function same(a, b) {
  a = Buffer.from(String(a)); b = Buffer.from(String(b));
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

var KIT_TAGS = { registered: ['KIT_TAG_ID', 'ep_registered'], vip: ['KIT_TAG_VIP', 'ep_vip'], lab_full: ['KIT_TAG_LAB_FULL', 'ep_lab_full'], lab_2pay: ['KIT_TAG_LAB_2PAY', 'ep_lab_2pay'] };
var MANUAL = ['list', 'live1', 'live2', 'live3', 'vipq', 'rep1', 'rep2', 'rep3'];

// active subscribers with each tag, from Kit (null when Kit can't say)
async function kitCounts() {
  var key = process.env.KIT_API_KEY;
  if (!key) return null;
  var kit = function (path, opt) {
    var go = fetch('https://api.kit.com/v4' + path, Object.assign({ headers: { 'X-Kit-Api-Key': key, 'Content-Type': 'application/json', Accept: 'application/json' } }, opt || {}))
      .then(function (r) { return r.ok ? r.json() : null }).catch(function () { return null });
    return Promise.race([go, new Promise(function (ok) { setTimeout(function () { ok(null) }, 5000) })]);
  };
  var out = {};
  await Promise.all(Object.keys(KIT_TAGS).map(async function (name) {
    var id = String(process.env[KIT_TAGS[name][0]] || '').split(',')[0].trim();
    if (!id) { var t = await kit('/tags', { method: 'POST', body: JSON.stringify({ name: KIT_TAGS[name][1] }) }); id = t && t.tag && t.tag.id }
    if (!id) { out[name] = null; return }
    // Kit's docs name include_total_count but not the field it fills, so look in the likely places; failing that,
    // count the pages (1,000 a page, at most 10)
    var r = await kit('/tags/' + id + '/subscribers?per_page=1&include_total_count=true');
    var n = r ? [r.pagination && r.pagination.total_count, r.total_count, r.meta && r.meta.total_count].filter(function (x) { return typeof x === 'number' })[0] : null;
    if (typeof n !== 'number' && r) {
      n = 0; var after = '', pg;
      for (var i = 0; i < 10; i++) {
        pg = await kit('/tags/' + id + '/subscribers?per_page=1000' + (after ? '&after=' + encodeURIComponent(after) : ''));
        if (!pg || !Array.isArray(pg.subscribers)) { n = null; break }
        n += pg.subscribers.length;
        if (!(pg.pagination && pg.pagination.has_next_page && pg.pagination.end_cursor)) break;
        after = pg.pagination.end_cursor;
        if (i === 9) n = null;   // more than 10,000: say unknown rather than a wrong number
      }
    }
    out[name] = typeof n === 'number' ? n : null;
  }));
  return out;
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  var want = process.env.STATS_KEY || '';
  if (!want) return res.status(503).json({ ok: false, error: 'no_key' });
  if (!same(req.headers['x-stats-key'] || '', want)) return res.status(401).json({ ok: false, error: 'key' });
  if (!C.ready()) return res.status(503).json({ ok: false, error: 'no_store' });

  if (req.method === 'POST') {   // save the typed-in funnel numbers
    var b = req.body || {};
    if (typeof b === 'string') { try { b = JSON.parse(b) } catch (e) { b = {} } }
    var m = b.manual || {}, set = ['HSET', 'ep:manual'], del = ['HDEL', 'ep:manual'];
    MANUAL.forEach(function (x) {
      if (!(x in m)) return;
      var v = String(m[x]).replace(/[^\d]/g, '').slice(0, 9);
      if (v) set.push(x, v); else del.push(x);
    });
    var cmds = [];
    if (set.length > 2) cmds.push(set);
    if (del.length > 2) cmds.push(del);
    if (cmds.length && !(await C.redis(cmds))) return res.status(502).json({ ok: false, error: 'store' });
    return res.status(200).json({ ok: true });
  }

  var days = [], today = C.nyDay();
  for (var t = FIRST; ; t += 864e5) { var d = C.nyDay(new Date(t)); if (days.indexOf(d) < 0) days.push(d); if (d >= today || days.length > 120) break }
  // per day: the counts, then the different people (api/ep-hit.js, api/ana-live.js) for each page and event
  var U = [];
  ['/join/', '/program/', '/exit-lab/', 'all'].forEach(function (p) { ['view', 'click'].forEach(function (e) { U.push(p + '|' + e) }) });
  ['/replays/', '/replays/day-1/', '/replays/day-2/', '/replays/day-3/', '/replay-1-free/', '/replay-2-free/', '/replay-3-free/'].forEach(function (p) { U.push(p + '|view') });
  U.push('live|main', 'live|vip', 'all|again');
  var cmds = [];
  days.forEach(function (d) { cmds.push(['HGETALL', 'ep:' + d]); U.forEach(function (u) { cmds.push(['PFCOUNT', 'ep:u:' + d + ':' + u]) }) });
  cmds.push(['HGETALL', 'ep:manual'], ['GET', 'ep:kitcache']);
  var got = await C.redis(cmds);
  if (!got) return res.status(502).json({ ok: false, error: 'store' });
  var per = 1 + U.length;
  var out = days.map(function (d, i) {
    var a = got[i * per] || [], o = {}, u = {};
    for (var j = 0; j + 1 < a.length; j += 2) o[a[j]] = Number(a[j + 1]) || 0;
    U.forEach(function (x, k) { u[x] = Number(got[i * per + 1 + k]) || 0 });
    return { day: d, n: o, u: u };
  });
  var ma = got[days.length * per] || [], manual = {};
  for (var j = 0; j + 1 < ma.length; j += 2) manual[ma[j]] = Number(ma[j + 1]) || 0;
  var kit = null, cached = got[days.length * per + 1];
  try { kit = cached ? JSON.parse(cached) : null } catch (e) {}
  if (!kit) {
    kit = await kitCounts();
    if (kit) { kit.at = new Date().toISOString(); await C.redis([['SET', 'ep:kitcache', JSON.stringify(kit), 'EX', 600]]) }
  }
  return res.status(200).json({ ok: true, today: today, days: out, manual: manual, kit: kit });
};
