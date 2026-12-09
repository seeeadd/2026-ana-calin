/* ---- /join (the offer short, v6 design with Ana's Exit Lab offer, Dec 2). Read by assets/offer-lab.js.
   The old pages (/program-v6, /join-v6, /welcome) keep assets/offer-settings.js + offer.js; nothing here touches them. ---- */
window.OFFER = {
  PROGRAM:         'The Exit Lab',
  /* Back on ThriveCart (Sean, Dec 9: Ana fixed the Exit Lab checkout, creatingowners.thrivecart.com/the-exit-lab/, Slack
     Dec 9 5:39 pm PH). ThriveCart shows both options ($1,500 or 2 x $850) on its own checkout, so the two plan links are
     empty and every Join button opens CHECKOUT. The one-click Built For You upsell only works for buyers who pay here.
     In ThriveCart: The Exit Lab > Funnel adds Built For You as the upsell (custom page /built-for-you/); the success page
     stays /welcome/, where the funnel ends after Yes or No. Old Stripe links, if ever needed again:
     full https://buy.stripe.com/6oU7sL14s42654kg6bc7u0H · plan https://buy.stripe.com/4gMaEX4gEgOS8gwbPVc7u0I */
  CHECKOUT_FULL:   '',
  CHECKOUT_PLAN:   '',
  CHECKOUT:        'https://creatingowners.thrivecart.com/the-exit-lab/',
  CLOSED_URL:      'https://howwegrowtoday.substack.com/subscribe',        // where the buttons go once doors close
  BACKUP_PAY_URL:  '',            // a second way to pay if a card fails. Empty = the line stays hidden.
  BACKUP_PAY_TEXT: ''
};
