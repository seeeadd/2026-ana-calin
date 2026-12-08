/* ---- /join (the offer short, v6 design with Ana's Exit Lab offer, Dec 2). Read by assets/offer-lab.js.
   The old pages (/program-v6, /join-v6, /welcome) keep assets/offer-settings.js + offer.js; nothing here touches them. ---- */
window.OFFER = {
  PROGRAM:         'The Exit Lab',
  /* Stripe Payment Links for now (Sean, Dec 8: ThriveCart's Exit Lab checkout says "None of the selected payment processors
     are currently supported"). Back to ThriveCart once it works: CHECKOUT = 'https://creatingowners.thrivecart.com/the-exit-lab/'
     and empty the two Stripe links. In Stripe, each link's "After payment" should redirect to /welcome/ (?plan=2 on the plan). */
  CHECKOUT_FULL:   'https://buy.stripe.com/6oU7sL14s42654kg6bc7u0H',   // $1,500 in full
  CHECKOUT_PLAN:   'https://buy.stripe.com/4gMaEX4gEgOS8gwbPVc7u0I',   // 2 payments of $850
  CHECKOUT:        'https://buy.stripe.com/6oU7sL14s42654kg6bc7u0H',
  CLOSED_URL:      'https://howwegrowtoday.substack.com/subscribe',        // where the buttons go once doors close
  BACKUP_PAY_URL:  '',            // a second way to pay if a card fails. Empty = the line stays hidden.
  BACKUP_PAY_TEXT: ''
};
