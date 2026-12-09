var STRIPE = 'https://api.stripe.com/v1';

async function stripe(path, key) {
  var r = await fetch(STRIPE + path, { headers: { Authorization: 'Bearer ' + key } });
  if (!r.ok) throw new Error('stripe_' + r.status);
  return r.json();
}

// the three Exit Plan payment links (the same as in vip/index.html and assets/offer-settings.js), by the code at the end
// of their buy.stripe.com address
var LINKS = { '28EcN57sQcyC54k6vBc7u0G': 'vip', '6oU7sL14s42654kg6bc7u0H': 'lab_full', '4gMaEX4gEgOS8gwbPVc7u0I': 'lab_plan' };
var seen = {};   // payment link id -> what it sells, while the function stays warm

async function kind(session, key) {
  var pl = session.payment_link || '';
  if (!pl) return null;   // not from a payment link: not one of ours
  if (pl === process.env.STRIPE_PLINK_VIP) return 'vip';
  if (pl === process.env.STRIPE_PLINK_FULL) return 'lab_full';
  if (pl === process.env.STRIPE_PLINK_PLAN) return 'lab_plan';
  if (!(pl in seen)) {
    var link = await stripe('/payment_links/' + pl, key);
    var code = String(link.url || '').replace(/\/+$/, '').split('/').pop();
    seen[pl] = LINKS[code] || null;
  }
  return seen[pl];
}

module.exports = { stripe, kind };
