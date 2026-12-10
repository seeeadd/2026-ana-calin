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

module.exports = { ready: ready, nyDay: nyDay, redis: redis };
