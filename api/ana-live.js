// exitplan.howwegrowtoday.com/live and /vip-live: forward to Ana's Zoom meetings. This repo is public, so the meeting
// links (they hold the passcode) live only in Vercel's environment variables: ZOOM_LIVE_URL (Dec 8 to 10) and
// ZOOM_VIP_URL (Dec 11). Change them there and redeploy; every email, page and calendar keeps working.
// Dec 10 (Thea): each forward is also counted for the stats page /lab-stats/ (api/_count.js): clicks on the live link
// per New York day and different people, in "ep:<day>" as live|main or live|vip. Not who: nothing personal is kept.
// Email scanners that open links count too, so this is people who clicked to join, not Zoom attendance.
var C = require('./_count');
var BOTS = /bot|crawl|spider|slurp|preview|facebookexternalhit|headless|lighthouse|pingdom|monitor|curl|wget|python|node-fetch|axios|safelinks|proofpoint|mimecast|barracuda/i;
function countJoin(req, room) {
  var ua = String(req.headers['user-agent'] || '');
  if (!ua || BOTS.test(ua) || !C.ready()) return Promise.resolve();
  var day = C.nyDay(), k = 'ep:' + day, f = 'live|' + room, who = C.visitor(req, day), age = 60 * 60 * 24 * 120;
  var cmds = [['HINCRBY', k, f, 1], ['HINCRBY', k, f + '|hr:' + C.nyHour(), 1], ['EXPIRE', k, age]];
  if (who) cmds.push(['PFADD', 'ep:u:' + day + ':' + f, who], ['EXPIRE', 'ep:u:' + day + ':' + f, age]);
  return Promise.race([C.redis(cmds), new Promise(function (ok) { setTimeout(ok, 800) })]);   // never holds up Zoom for long
}

function page(h, p) {
  return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>The Exit Plan on Zoom</title>'
    + '<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#FFF8EE;color:#1A1412;font:500 18px/1.5 Manrope,Helvetica,Arial,sans-serif;text-align:center;padding:24px;box-sizing:border-box}h1{font:400 44px/1.05 "Instrument Serif",Georgia,serif;margin:0 0 12px}p{max-width:440px;margin:0 auto 22px}a{display:inline-block;background:#FFD400;color:#1A1412;border:2.5px solid #1A1412;border-radius:999px;padding:14px 26px;font-weight:800;text-decoration:none;box-shadow:4px 4px 0 #1A1412}</style></head><body><main><h1>' + h + '</h1><p>' + p + '</p><a href="/whatsapp/">Get reminders on WhatsApp</a></main></body></html>';
}
module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  var vip = String((req.query && req.query.room) || '') === 'vip';
  var url = String((vip ? process.env.ZOOM_VIP_URL : process.env.ZOOM_LIVE_URL) || '').trim();
  if (/^https:\/\/([a-z0-9-]+\.)?zoom\.us\//.test(url)) {
    if (req.method === 'GET') { try { await countJoin(req, vip ? 'vip' : 'main') } catch (e) {} }
    res.setHeader('Location', url); return res.status(302).end();
  }
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  return res.status(200).send(page('The Zoom room isn’t open yet.', vip ? 'The VIP Q&amp;A is Friday, December 11 at 12:00 pm New York. Come back here then.' : 'The Exit Plan is live December 8, 9 and 10 at 12:00 pm New York. Come back here then.'));
};
