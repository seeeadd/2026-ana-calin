// The numbers behind the private stats page /lab-stats/ (Thea, Dec 10): per New York day, from Dec 9 to today, the
// Exit Lab page counts kept by api/ep-hit.js and the sales counted by api/thrivecart-webhook.js.
// Needs the Upstash database (api/_count.js) and STATS_KEY, a secret word of your own set in Vercel (Production).
// The page sends it as the "x-stats-key" header; a wrong or missing word gets nothing.
var crypto = require('crypto');
var C = require('./_count');
var FIRST = Date.UTC(2026, 11, 9, 12);   // Dec 9, the day the Exit Lab offer was first shown live

function same(a, b) {
  a = Buffer.from(String(a)); b = Buffer.from(String(b));
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  var want = process.env.STATS_KEY || '';
  if (!want) return res.status(503).json({ ok: false, error: 'no_key' });
  if (!same(req.headers['x-stats-key'] || '', want)) return res.status(401).json({ ok: false, error: 'key' });
  if (!C.ready()) return res.status(503).json({ ok: false, error: 'no_store' });

  var days = [], today = C.nyDay();
  for (var t = FIRST; ; t += 864e5) { var d = C.nyDay(new Date(t)); if (days.indexOf(d) < 0) days.push(d); if (d >= today || days.length > 120) break }
  var got = await C.redis(days.map(function (d) { return ['HGETALL', 'ep:' + d] }));
  if (!got) return res.status(502).json({ ok: false, error: 'store' });
  var out = days.map(function (d, i) {
    var a = got[i] || [], o = {};
    for (var j = 0; j + 1 < a.length; j += 2) o[a[j]] = Number(a[j + 1]) || 0;
    return { day: d, n: o };
  });
  return res.status(200).json({ ok: true, today: today, days: out });
};
