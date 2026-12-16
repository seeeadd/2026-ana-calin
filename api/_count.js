// The Exit Lab page counter's store (Thea, Dec 10). Not a route: Vercel skips files in api/ that start with "_".
// Counts live in an Upstash Redis database, one hash per New York day ("ep:2026-12-10"), fields like "/join/|view",
// "/join/|click", "/join/|view|src:substack" and "sale". No names, emails or IP addresses are ever stored.
// Set up once: Vercel > project 2026-ana-calin > Storage > Create > Upstash (Redis), free plan, connect it to the
// project. That adds KV_REST_API_URL and KV_REST_API_TOKEN (or UPSTASH_REDIS_REST_URL / _TOKEN); then redeploy.
// Without them every call here quietly does nothing, and the counts only go to the Sheet (tools/survey-sheet.gs).
var URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL || '';
var TOKEN = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || '';

function ready() { return !!(URL_ && TOKEN) }

// New York date, "2026-12-10"
function nyDay(t) {
  var p = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit' }).format(t || new Date());
  return p;
}

// New York hour, "00" to "23"
function nyHour(t) {
  var h = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', hour: '2-digit', hourCycle: 'h23' }).format(t || new Date());
  return ('0' + parseInt(h, 10)).slice(-2);
}

// one-way, per-day visitor code: a secret, the New York day, the connection's IP and the browser. Never stored itself:
// it only goes into a Redis HyperLogLog (PFADD), which keeps an estimate of how many different codes it saw.
function visitor(req, day) {
  var ip = String(req.headers['x-forwarded-for'] || req.headers['x-real-ip'] || '').split(',')[0].trim();
  var secret = process.env.STATS_KEY || TOKEN;
  if (!ip || !secret) return '';
  return require('crypto').createHash('sha256').update(secret + '|' + day + '|' + ip + '|' + String(req.headers['user-agent'] || '')).digest('hex').slice(0, 20);
}

// several Redis commands in one request; resolves to the list of results (or null when not set up / failed)
async function redis(cmds) {
  if (!ready()) return null;
  try {
    var r = await fetch(URL_.replace(/\/$/, '') + '/pipeline', {
      method: 'POST',
      headers: { Authorization: 'Bearer ' + TOKEN, 'Content-Type': 'application/json' },
      body: JSON.stringify(cmds)
    });
    if (!r.ok) return null;
    return (await r.json()).map(function (x) { return x && x.result });
  } catch (e) { return null }
}

module.exports = { ready: ready, nyDay: nyDay, nyHour: nyHour, visitor: visitor, redis: redis };
