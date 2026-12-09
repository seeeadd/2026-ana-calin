/* ---- /built-for-you/ : the one upsell after someone buys The Exit Lab (Sean's DFY + DWY idea, Slack Dec 9; Ana: "let's do it").
   Read by assets/bfy.js. Change these lines only; the page follows.

   HOW THE PAGE IS REACHED: the Exit Lab checkout must send buyers here after payment (not straight to /welcome/).
     ThriveCart: Products > The Exit Lab > Funnel: add the upsell product, choose "use my own page", URL
     https://exitplan.howwegrowtoday.com/built-for-you/ . ThriveCart then gives an accept/decline embed code
     (one per funnel). Paste it into THRIVECART_EMBED below, publish, and press Verify in ThriveCart.
     Stripe Payment Links (what /join uses right now): set each link's "After payment" redirect to this page.

   MODE
     'thrivecart' : one-click. The ThriveCart embed sits in the order card; "Yes" charges the card they just used.
                    Only works if they bought the Lab through ThriveCart (not the Stripe links).
     'link'       : a normal checkout. Every "Yes" button opens CHECKOUT (a ThriveCart or Stripe link for $3,000).
     While CHECKOUT is empty in 'link' mode, the buttons only scroll to the order card (safe for previews). ---- */
window.BFY = {
  MODE:            'link',
  CHECKOUT:        '',                 // $3,000 checkout link for 'link' mode
  THRIVECART_EMBED:'',                 // the accept/decline embed code from ThriveCart, pasted as one string
  DECLINE_URL:     '/welcome/',        // "No thanks" goes here (the Lab welcome page); ?plan= is passed along
  PLACES_TOTAL:    10,
  PLACES_LEFT:     10,                 // set by hand after EVERY sale (whoever sees the sale notification), or the page oversells. 0 = full: the page sends everyone to DECLINE_URL
  PRICE:           '$3,000'
};
