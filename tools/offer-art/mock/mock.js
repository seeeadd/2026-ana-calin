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
  // band and still pictures embed real pieces from the mock pages: <div data-embed="mock-01.html#p-screen" data-strip="..."></div>
  const done = new Set();
  for (const el of document.querySelectorAll('[data-embed]')) {
    const [file, id] = el.dataset.embed.split('#');
    const doc = new DOMParser().parseFromString(await get('/tools/offer-art/mock/' + file), 'text/html');
    if (!done.has(file)) { done.add(file); doc.querySelectorAll('style').forEach((st) => { const c = document.createElement('style'); c.textContent = st.textContent.replace(/\/\*[^]*?\*\//g, ''); c.dataset.from = file; document.head.insertBefore(c, document.head.querySelector('style[data-own]')); }); }
    const piece = doc.getElementById(id);
    piece.removeAttribute('id'); piece.classList.add('emb');
    el.replaceWith(piece);
    piece.querySelectorAll('img').forEach((im) => { im.loading = 'eager'; });
  }
  // the close-up pieces (-z): the page inside the browser at 150% zoom, menu bar and toolbar unchanged
  if (/[?&]z=1/.test(location.search)) { const st = document.createElement('style'); st.textContent = '.sf-page>*{zoom:1.5}.ml{zoom:1.5;top:16px!important}'; document.head.appendChild(st); document.body.classList.add('zmode'); }
  // Ana's traced signature (the one on the offer page's guarantee)
  const sig = document.querySelector('[data-sig]') ? await get('/tools/offer-pages/parts/sig.html') : '';
  document.querySelectorAll('.raw [data-sig]').forEach((el) => { el.innerHTML = sig; });
  fillChrome();
  window.dispatchEvent(new Event('chrome-ready'));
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
    // G1: mark the 16:10 close-up (the screen's left two thirds) on every laptop
    if (d.classList.contains('laptop') && !d.dataset.nocz) {
      const cz = document.createElement('div'); cz.className = 'cz';
      const w = scr.clientWidth * 2 / 3; cz.style.width = w + 'px'; cz.style.height = (w * 10 / 16) + 'px';
      cz.innerHTML = '<span>close-up 16:10</span>'; scr.appendChild(cz);
    }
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

// ---------- realistic chrome generators (real.css) ----------
function svgI(id, cls) { return `<svg class="${cls || ''}"><use href="#${id}"/></svg>`; }
function fillChrome() {
  // macOS menu bar: data-mbar="App|Menu,Menu,...|Tue Jan 5  7:42 AM"
  document.querySelectorAll('[data-mbar]').forEach((el) => {
    const [app, menus, clock] = el.dataset.mbar.split('|');
    el.classList.add('mbar');
    el.innerHTML = `<b>${app}</b>` + menus.split(',').map((m) => `<span>${m}</span>`).join('') +
      `<span class="r"><svg viewBox="0 0 27 13"><rect x=".75" y=".75" width="22.5" height="11.5" rx="3.2"/><rect x="2.6" y="2.6" width="15" height="7.8" rx="1.6" fill="#1d1d1f" stroke="none"/><path d="M25 4.6v3.8" stroke-linecap="round"/></svg>` +
      `<svg class="f" viewBox="0 0 16 12"><use href="#i-wifi"/></svg><svg viewBox="0 0 16 16"><circle cx="6.8" cy="6.8" r="4.6"/><path d="m10.3 10.3 3.6 3.6" stroke-linecap="round"/></svg>` +
      `<svg viewBox="0 0 18 14"><rect x=".75" y=".75" width="16.5" height="5.2" rx="2.6"/><circle cx="14.6" cy="3.35" r="1.6" fill="#1d1d1f" stroke="none"/><rect x=".75" y="8" width="16.5" height="5.2" rx="2.6"/><circle cx="3.4" cy="10.6" r="1.6" fill="#1d1d1f" stroke="none"/></svg>` +
      `<span>${clock}</span></span>`;
  });
  // Safari toolbar + tabs: data-safari="domain|Tab one*;Tab two;Tab three" (* = active), data-fav="sf|letter"
  document.querySelectorAll('[data-safari]').forEach((el) => {
    const [dom, tabs] = el.dataset.safari.split('|');
    const fav = (t) => (t.includes('@') ? `<i class="lf">${t.split('@')[1][0]}</i>` : t.includes('Exit Lab') || t.includes('How We Grow') ? '<svg><use href="#sf"/></svg>' : `<i class="lf">${t.trim()[0]}</i>`);
    el.innerHTML = `<div class="sf-tool"><span class="tl3"><i></i><i></i><i></i></span><span class="ic" style="margin-left:14px">${svgI('i-side')}</span><span class="ic">${svgI('i-back')}</span><span class="ic dim">${svgI('i-fwd')}</span>` +
      `<div class="sf-url"><svg class="lk" viewBox="0 0 24 24"><use href="#i-lock"/></svg>${dom}<svg class="rl" viewBox="0 0 24 24"><use href="#i-reload"/></svg></div>` +
      `<span class="rt"><span class="ic">${svgI('i-shareup')}</span><span class="ic">${svgI('i-plus')}</span><span class="ic">${svgI('i-tabs')}</span></span></div>` +
      (tabs.split(';').length > 1 ? `<div class="sf-tabs">` + tabs.split(';').map((t) => `<span class="sf-tab${t.endsWith('*') ? ' on' : ''}">${fav(t)}${t.replace('*', '').replace(/@.*/, '')}</span>`).join('') + `</div>` : '');
  });
  // iOS status bar: data-ios-st="9:41" (add class lt for white)
  document.querySelectorAll('[data-ios-st]').forEach((el) => {
    el.classList.add('ios-st');
    el.innerHTML = `<span>${el.dataset.iosSt}</span><span class="r"><svg style="width:19px;height:12px" viewBox="0 0 18 12"><use href="#i-sig"/></svg><svg style="width:17px;height:12px" viewBox="0 0 16 12"><use href="#i-wifi"/></svg><svg style="width:27px;height:13px" viewBox="0 0 26 13"><use href="#i-bat"/></svg></span>`;
  });
  document.querySelectorAll('[data-ipad-st]').forEach((el) => {
    el.classList.add('ipad-st');
    const [l] = el.dataset.ipadSt.split('|');
    el.innerHTML = `<span>${l}</span><span class="r"><svg style="width:17px;height:12px" viewBox="0 0 16 12"><use href="#i-wifi"/></svg>100%<svg style="width:27px;height:13px" viewBox="0 0 26 13"><use href="#i-bat"/></svg></span>`;
  });
  // keyboard: data-kb="sug1|sug2|sug3"
  document.querySelectorAll('[data-kb]').forEach((el) => {
    el.classList.add('kb');
    const sg = el.dataset.kb.split('|');
    const row = (ks) => ks.split('').map((k) => `<span class="k">${k}</span>`).join('');
    el.innerHTML = `<div class="sug">${sg.map((x) => `<span>${x}</span>`).join('')}</div>` +
      `<div class="rw">${row('qwertyuiop')}</div><div class="rw r2">${row('asdfghjkl')}</div>` +
      `<div class="rw"><span class="k s"><svg viewBox="0 0 24 24"><path d="M12 4 4 12.5h4.5V20h7v-7.5H20z"/></svg></span><span style="width:4px"></span>${row('zxcvbnm')}<span style="width:4px"></span><span class="k s"><svg viewBox="0 0 24 24"><path d="M8.5 5.5H20v13H8.5L3 12z"/><path d="m11 9.5 5 5M16 9.5l-5 5" stroke-linecap="round"/></svg></span></div>` +
      `<div class="rw"><span class="k n">123</span><span class="k sp">space</span><span class="k n">return</span></div>` +
      `<div class="bt"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="9" cy="10" r=".6" fill="#59595e"/><circle cx="15" cy="10" r=".6" fill="#59595e"/><path d="M8 14.2c1.1 1.5 2.4 2.2 4 2.2s2.9-.7 4-2.2" stroke-linecap="round"/></svg><svg viewBox="0 0 24 24"><rect x="9" y="3.5" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v2.5" stroke-linecap="round"/></svg></div>`;
  });
  // macOS arrow cursor
  document.querySelectorAll('[data-cur]').forEach((el) => {
    el.classList.add('cur');
    el.innerHTML = el.dataset.cur === 'hand'
      ? `<svg viewBox="0 0 24 26" width="24" height="26"><path d="M8.2 12.6V3.9a1.6 1.6 0 0 1 3.2 0v6.3l.1-1.3a1.6 1.6 0 0 1 3.2.2v1.4l.1-.8a1.6 1.6 0 0 1 3.1.4v1.3a1.5 1.5 0 0 1 3 .3v5.4c0 3.9-2.7 6.9-6.6 6.9h-1.6c-2.4 0-3.9-.9-5.2-2.8l-3.6-5.3a1.6 1.6 0 0 1 2.4-2z" fill="#fff" stroke="#000" stroke-width="1.3" stroke-linejoin="round"/><path d="M11.4 13.2v4.6M14.6 13.4v4.4M17.8 13.8v4" stroke="#000" stroke-width="1.1" stroke-linecap="round"/></svg>`
      : `<svg viewBox="0 0 22 30" width="22" height="30"><path d="M2 2v22.5l5.6-5.4 3.6 8.3 3.7-1.6-3.6-8.1h7.6z" fill="#000" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>`;
  });
}
ICONS += `
<symbol id="i-side" viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="14" rx="2.5"/><path d="M9.5 5v14"/></symbol>
<symbol id="i-fwd" viewBox="0 0 24 24"><path d="m9 5 7 7-7 7"/></symbol>
<symbol id="i-reload" viewBox="0 0 24 24"><path d="M19 12a7 7 0 1 1-2.1-5"/><path d="M19.5 4.5v4h-4"/></symbol>
<symbol id="i-shareup" viewBox="0 0 24 24"><path d="M8.5 9H6.5v11h11V9h-2M12 3.5v11M8.5 7 12 3.5 15.5 7"/></symbol>
<symbol id="i-tabs" viewBox="0 0 24 24"><rect x="7.5" y="7.5" width="12" height="12" rx="2"/><path d="M4.5 15.5v-9a2 2 0 0 1 2-2h9"/></symbol>
<symbol id="i-caret" viewBox="0 0 24 24"><path d="m8 10 4 4 4-4"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3.5 5 6v5.5c0 4.2 3 7.6 7 9 4-1.4 7-4.8 7-9V6z"/></symbol>
<symbol id="i-rec" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3.4" fill="currentColor"/></symbol>
<symbol id="i-apps" viewBox="0 0 24 24"><rect x="4" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.6"/></symbol>
<symbol id="i-pen" viewBox="0 0 24 24"><path d="M15.5 4.5 19.5 8.5 9 19H5v-4z"/></symbol>
<symbol id="i-gear" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.2"/><path d="M10.3 3.5h3.4l.5 2.3 1.8.9 2.1-1.1 2.3 2.4-1.1 2.1.8 1.8 2.3.5v3.4l-2.3.5-.8 1.8 1.1 2.1-2.3 2.4-2.1-1.1-1.8.8-.5 2.3h-3.4l-.5-2.3-1.8-.8-2.1 1.1-2.4-2.4 1.1-2.1-.8-1.8-2.3-.5v-3.4l2.3-.5.8-1.8-1.1-2.1 2.4-2.4 2.1 1.1 1.8-.9z"/></symbol>
<symbol id="i-inbox" viewBox="0 0 24 24"><path d="M4 13.5 6.5 5h11l2.5 8.5V19H4z"/><path d="M4 13.5h4.5l1 2h5l1-2H20"/></symbol>
<symbol id="i-send" viewBox="0 0 24 24"><path d="M4 12 20 4l-4 16-4.5-6.5z"/><path d="M11.5 13.5 20 4"/></symbol>
<symbol id="i-file" viewBox="0 0 24 24"><path d="M7 3.5h7l4 4v13H7z"/><path d="M14 3.5v4h4"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-bold" viewBox="0 0 24 24"><path d="M7.5 5h5.5a3.5 3.5 0 0 1 0 7H7.5zM7.5 12h6.5a3.5 3.5 0 0 1 0 7H7.5z"/></symbol>
<symbol id="i-ital" viewBox="0 0 24 24"><path d="M10 5h7M7 19h7M14 5l-4 14"/></symbol>
<symbol id="i-link" viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></symbol>
<symbol id="i-img" viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="14" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="m4.5 17 5-5 4 4 2.5-2.5 3.5 3.5"/></symbol>
<symbol id="i-quote" viewBox="0 0 24 24"><path d="M6 17c0-4 1-7 4-9M14 17c0-4 1-7 4-9"/></symbol>
<symbol id="i-star2" viewBox="0 0 24 24"><path d="m12 4 2.4 5 5.4.6-4 3.7 1.1 5.4L12 16l-4.9 2.7 1.1-5.4-4-3.7 5.4-.6z"/></symbol>
<symbol id="i-archive" viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="4" rx="1"/><path d="M5 9v10h14V9M10 13h4"/></symbol>
<symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M5.6 18.4 7 17M17 7l1.4-1.4"/></symbol>
<symbol id="i-bell" viewBox="0 0 24 24"><path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 1.5h-15z"/><path d="M10 20.5a2.2 2.2 0 0 0 4 0"/></symbol>
<symbol id="i-micoff" viewBox="0 0 24 24"><rect x="9" y="3.5" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v2.5M4 4l16 16"/></symbol>
<symbol id="i-videooff" viewBox="0 0 24 24"><rect x="3.5" y="6.5" width="12" height="11" rx="2.2"/><path d="m15.5 10.5 5-3v9l-5-3M3 3.5l17 17"/></symbol>
<symbol id="i-caretup" viewBox="0 0 24 24"><path d="m8 14 4-4 4 4"/></symbol>
<symbol id="i-clockr" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></symbol>
`;
