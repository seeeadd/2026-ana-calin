// Shared runtime for the mock pages: Ana's sunflower symbol and signature from the live site, pieces cloned into the
// board's devices at the right scale, then body[data-ready] for render.js.
(async () => {
  const get = async (u) => { try { return await (await fetch(u)).text(); } catch (e) { return ''; } };
  // the sunflower smiley (#sf) exactly as the live pages use it
  const idx = await get('/index.html');
  const i = idx.indexOf('<symbol id="sf"'), j = idx.indexOf('</symbol>', i);
  const sp = document.createElement('div');
  sp.style.cssText = 'position:absolute;width:0;height:0;overflow:hidden';
  sp.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg">' + (i > 0 ? idx.slice(i, j + 9) : '') + ICONS + '</svg>';
  document.body.prepend(sp);
  // Ana's traced signature (the one on the offer page's guarantee)
  const sig = document.querySelector('[data-sig]') ? await get('/tools/offer-pages/parts/sig.html') : '';
  document.querySelectorAll('.raw [data-sig]').forEach((el) => { el.innerHTML = sig; });
  // clone each raw piece into its device on the board
  for (const d of document.querySelectorAll('.board [data-src]')) {
    const src = document.getElementById(d.dataset.src);
    const scr = d.querySelector('.scr') || d;
    const c = src.cloneNode(true);
    c.removeAttribute('id'); c.classList.add('clone');
    const s = scr.clientWidth / src.offsetWidth;
    c.style.transform = `scale(${s})`; c.style.transformOrigin = '0 0';
    scr.style.height = Math.round(src.offsetHeight * s) + 'px';
    scr.appendChild(c);
  }
  await document.fonts.ready;
  await Promise.all([...document.images].map((im) => (im.complete ? 0 : new Promise((r) => { im.onload = im.onerror = r; }))));
  await new Promise((r) => setTimeout(r, 120));
  document.body.dataset.ready = 1;
})();

// small line icons, drawn for these mockups (original, not any app's trademark)
var ICONS = `
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></symbol>
<symbol id="i-sheet" viewBox="0 0 24 24"><path d="M7 3.5h7l4 4v13H7z"/><path d="M14 3.5v4h4M9.8 12h5.4M9.8 15.5h5.4"/></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path d="M5 5.5h14v10H10l-4 3.5v-3.5H5z"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="m5 12.5 4.2 4.2L19 7"/></symbol>
<symbol id="i-lock" viewBox="0 0 24 24"><rect x="5.5" y="10.5" width="13" height="9.5" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/></symbol>
<symbol id="i-unlock" viewBox="0 0 24 24"><rect x="5.5" y="10.5" width="13" height="9.5" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 6.8-1.2"/></symbol>
<symbol id="i-video" viewBox="0 0 24 24"><rect x="3.5" y="6.5" width="12" height="11" rx="2.2"/><path d="m15.5 10.5 5-3v9l-5-3"/></symbol>
<symbol id="i-mic" viewBox="0 0 24 24"><rect x="9" y="3.5" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v2.5"/></symbol>
<symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="9" r="3.2"/><path d="M3.5 19c.6-3 2.8-4.6 5.5-4.6s4.9 1.6 5.5 4.6"/><circle cx="16.5" cy="8.5" r="2.6"/><path d="M15.5 13.6c2.6-.2 4.5 1.3 5 4.4"/></symbol>
<symbol id="i-share" viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="12" rx="2"/><path d="M12 14V8.5M9.2 11 12 8.2l2.8 2.8M8 20h8"/></symbol>
<symbol id="i-hand" viewBox="0 0 24 24"><path d="M8 12V6.5a1.5 1.5 0 0 1 3 0V11M11 10V5a1.5 1.5 0 0 1 3 0v6M14 10V6.5a1.5 1.5 0 0 1 3 0V14c0 4-2.5 6.5-6 6.5-2.6 0-4.2-1.3-5.4-3.4L4.2 14.5a1.4 1.4 0 0 1 2.3-1.6L8 14.5"/></symbol>
<symbol id="i-smile" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M8.5 13.8c1 1.5 2.1 2.1 3.5 2.1s2.5-.6 3.5-2.1M9.2 9.6h.01M14.8 9.6h.01"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M9 4h6l-1 5 3.5 3.5h-11L10 9z"/><path d="M12 12.5V20"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor" stroke="none"/></symbol>
<symbol id="i-pause" viewBox="0 0 24 24"><rect x="6.5" y="5" width="4" height="14" rx="1.2" fill="currentColor" stroke="none"/><rect x="13.5" y="5" width="4" height="14" rx="1.2" fill="currentColor" stroke="none"/></symbol>
<symbol id="i-vol" viewBox="0 0 24 24"><path d="M4.5 9.5h3.5l4.5-4v13l-4.5-4H4.5z"/><path d="M15.5 9a4.5 4.5 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11"/></symbol>
<symbol id="i-full" viewBox="0 0 24 24"><path d="M4.5 9V4.5H9M15 4.5h4.5V9M19.5 15v4.5H15M9 19.5H4.5V15"/></symbol>
<symbol id="i-cc" viewBox="0 0 24 24"><rect x="3.5" y="6" width="17" height="12" rx="2.5"/><path d="M10.5 10.4a2.3 2.3 0 1 0 0 3.2M16.5 10.4a2.3 2.3 0 1 0 0 3.2"/></symbol>
<symbol id="i-back" viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="M12 19V6M6.5 11.5 12 6l5.5 5.5"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-dl" viewBox="0 0 24 24"><path d="M12 4.5v11M7.5 11 12 15.5 16.5 11M5 19.5h14"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="m15.5 15.5 4 4"/></symbol>
<symbol id="i-star" viewBox="0 0 24 24"><path d="m12 4 2.4 5 5.4.6-4 3.7 1.1 5.4L12 16l-4.9 2.7 1.1-5.4-4-3.7 5.4-.6z"/></symbol>
<symbol id="i-gift" viewBox="0 0 24 24"><rect x="4" y="9" width="16" height="11" rx="1.5"/><path d="M3.5 9h17M12 9v11M12 9c-1.5-3.5-5.5-4-5.5-1.5S10 9 12 9c2 0 5.5-.5 5.5-1.5S13.5 5.5 12 9"/></symbol>
<symbol id="i-cal" viewBox="0 0 24 24"><rect x="4" y="5.5" width="16" height="14.5" rx="2"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/></symbol>
<symbol id="i-more" viewBox="0 0 24 24"><circle cx="6" cy="12" r="1.2" fill="currentColor"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/><circle cx="18" cy="12" r="1.2" fill="currentColor"/></symbol>
<symbol id="i-flash" viewBox="0 0 24 24"><path d="M9 3.5h6l-1 5h-4zM10 8.5h4v11a2 2 0 0 1-4 0z"/></symbol>
<symbol id="i-cam" viewBox="0 0 24 24"><path d="M4 8h3.5l1.5-2.5h6L16.5 8H20v11H4z"/><circle cx="12" cy="13" r="3.4"/></symbol>
<symbol id="i-sig" viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx=".8" fill="currentColor" stroke="none"/><rect x="5" y="5.5" width="3" height="6.5" rx=".8" fill="currentColor" stroke="none"/><rect x="10" y="3" width="3" height="9" rx=".8" fill="currentColor" stroke="none"/><rect x="15" y="0" width="3" height="12" rx=".8" fill="currentColor" stroke="none"/></symbol>
<symbol id="i-wifi" viewBox="0 0 16 12"><path d="M8 11.6 5.7 9.2a3.3 3.3 0 0 1 4.6 0z" fill="currentColor" stroke="none"/><path d="M3.3 6.9a6.6 6.6 0 0 1 9.4 0l-1.4 1.4a4.6 4.6 0 0 0-6.6 0z" fill="currentColor" stroke="none"/><path d="M1 4.6a9.9 9.9 0 0 1 14 0l-1.4 1.4a7.9 7.9 0 0 0-11.2 0z" fill="currentColor" stroke="none"/></symbol>
<symbol id="i-bat" viewBox="0 0 26 13"><rect x=".6" y=".6" width="22.4" height="11.8" rx="3.4" fill="none" stroke="currentColor" stroke-width="1.1" opacity=".45"/><rect x="2.2" y="2.2" width="17" height="8.6" rx="2" fill="currentColor" stroke="none"/><path d="M24.6 4.4v4.2a2.2 2.2 0 0 0 0-4.2z" fill="currentColor" stroke="none" opacity=".5"/></symbol>
`;
