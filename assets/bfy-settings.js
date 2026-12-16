/* ---- /built-for-you/ : the one upsell after someone buys The Exit Lab (Sean's DFY + DWY idea, Slack Dec 9; Ana: "let's do it").
   Read by assets/bfy.js. Change these lines only; the page follows.

   HOW THE PAGE IS REACHED (Dec 9: the Exit Lab checkout is back on ThriveCart, creatingowners.thrivecart.com/the-exit-lab/):
     1. ThriveCart: create Built For You ($3,000) as an upsell product. Its page: "use my own page", URL
        https://exitplan.howwegrowtoday.com/built-for-you/ . ThriveCart gives an accept/decline embed code.
     2. The Exit Lab > Funnel: add Built For You as the upsell after purchase.
     3. Paste the embed code into THRIVECART_EMBED below, publish, then press Verify in ThriveCart.
     The Exit Lab's success page STAYS /welcome/: ThriveCart shows the upsell first by itself and sends people to the
     success page after Yes or No. Pointing the success page at this page instead would lose the one-click (they'd type
     their card again). If verification fails, ThriveCart shows its own hosted upsell page instead of this one.

   MODE
     'thrivecart' : one-click. The ThriveCart embed sits in the order card; "Yes" charges the card they just used.
                    Only works if they bought the Lab through ThriveCart (not the Stripe links).
     'link'       : a normal checkout. Every "Yes" button opens CHECKOUT (a ThriveCart or Stripe link for $3,000).
     While CHECKOUT is empty in 'link' mode, the buttons only scroll to the order card (safe for previews). ---- */
window.BFY = {
  MODE:            'thrivecart',       // one-click once THRIVECART_EMBED is pasted; until then the buttons scroll to the order card
  CHECKOUT:        '',                 // $3,000 checkout link for 'link' mode
  THRIVECART_EMBED:'<script async src="//tinder.thrivecart.com/embed/v1/thrivecart.upsells.js"></script><div class="thrivecart-custom-upsell-target" data-thrivecart-account="creatingowners"  data-thrivecart-product="7" data-thrivecart-v="v2"></div>',   // ThriveCart's accept/decline embed for this upsell (Exit Lab funnel, Dec 9), one string
  DECLINE_URL:     '/welcome/',        // "No thanks" goes here (the Lab welcome page); ?plan= is passed along
  PLACES_TOTAL:    10,
  PLACES_LEFT:     10,                 // set by hand after EVERY sale (whoever sees the sale notification), or the page oversells. 0 = full: the page sends everyone to DECLINE_URL
  PRICE:           '$3,000',
  /* Ana's call in the hero (assets/bfy-call.js). The card stays hidden while both are empty.
     CALL_MP4: the edit's direct mp4 (after Sean uploads it to Wistia: the mp4 asset URL from
     https://fast.wistia.com/embed/medias/<id>.json). CALL_WISTIA: a Wistia id, used once assets/wistia-vsl.js v12 exists. */
  CALL_MP4:        'https://embed-ssl.wistia.com/deliveries/1a58318b81597a822274d52e66584f10/file.mp4',   // Wistia fphkvpqrvj (Dec 9), the original 720p file
  CALL_MP4_FALLBACK: '/video/bfy-call.mp4',
  CALL_WISTIA:     'fphkvpqrvj'
};
