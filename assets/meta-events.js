// Use Meta's image pixel transport with an explicit clean URL. No form fields,
// prefilled links, Stripe session IDs, or automatic matching go to Meta.
(function () {
  if (window === parent || parent !== top) return;
  const path = parent.location.pathname.replace(/\/+$/, '') || '/';
  const content = ['/', '/vip', '/program', '/join'];
  let viewed = false;
  let checking = false;
  function allowed() {
    try {
      return localStorage.getItem('ep_ads_consent') === 'allow' &&
        !navigator.globalPrivacyControl && navigator.doNotTrack !== '1' && window.doNotTrack !== '1';
    } catch (_) { return false; }
  }
  function track(event, purchase) {
    if (!allowed()) return;
    const url = new URL('https://www.facebook.com/tr/');
    const params = url.searchParams;
    params.set('id', '925153509944098');
    params.set('ev', event);
    params.set('dl', location.origin + path);
    params.set('noscript', '1');
    if (purchase) {
      params.set('cd[value]', String(purchase.value));
      params.set('cd[currency]', purchase.currency);
      params.set('eid', purchase.eventId);
    }
    const image = new Image();
    image.hidden = true;
    image.referrerPolicy = 'no-referrer';
    document.body.appendChild(image);
    image.onload = image.onerror = () => image.remove();
    image.src = url.href;
  }
  window.metaRegistration = function () {
    if (path === '/') track('Lead');
  };
  async function sync() {
    if (!allowed()) return;
    if (content.includes(path) && !viewed) {
      viewed = true;
      track('ViewContent');
    }
    if (checking || !['/vip-confirmed', '/welcome'].includes(path)) return;
    const id = new URLSearchParams(parent.location.search).get('session_id');
    if (!id || !/^cs_live_[A-Za-z0-9]{12,200}$/.test(id)) return;
    checking = true;
    try {
      const response = await fetch('/api/meta-purchase/', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ session_id: id })
      });
      if (!response.ok || !allowed()) return;
      const purchase = await response.json();
      const key = 'ep_meta_purchase_' + purchase.eventId;
      if (!allowed() || localStorage.getItem(key)) return;
      localStorage.setItem(key, '1');
      track('Purchase', purchase);
    } catch (_) { /* Measurement must never block access. */ }
    finally { checking = false; }
  }
  window.addEventListener('storage', sync);
  window.addEventListener('pageshow', sync);
  sync();
})();
