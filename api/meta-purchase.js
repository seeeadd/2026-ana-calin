const { createHash } = require('node:crypto');
const { stripe, kind } = require('../lib/exit-plan-stripe');

module.exports = async function (req, res) {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).end();
  const id = req.body && req.body.session_id;
  if (typeof id !== 'string' || !/^cs_live_[A-Za-z0-9]{12,200}$/.test(id)) return res.status(400).end();
  const key = process.env.STRIPE_SECRET_KEY;
  if (!key) return res.status(503).end();
  try {
    const session = await stripe('/checkout/sessions/' + id, key);
    if (!session.livemode || session.payment_status !== 'paid' || session.currency !== 'usd' ||
        !Number.isSafeInteger(session.amount_total) || session.amount_total <= 0 ||
        !(await kind(session, key))) return res.status(404).end();
    return res.json({ value: session.amount_total / 100, currency: 'USD',
      eventId: createHash('sha256').update(id).digest('hex') });
  } catch (error) {
    return res.status(error.message === 'stripe_404' ? 404 : 503).end();
  }
};
