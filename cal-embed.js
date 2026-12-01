/* Cal.com inline booking: replaces the design's booker panel with the real Cal.com calendar,
   in the "Let's chat" section and in the "Let's chat" pop-up. */
(function () {
  var LINK = 'charlie-baker/intro';
  var ORIGIN = 'https://app.cal.com';
  /* Cal.com's booker at 780px wide is about 680px of content with 50px of padding each side (5px kept so borders show).
     On desktop the iframe is kept at 780px, scaled to fit, and shifted so the padding sits outside the box. */
  var FRAME = 780, CONTENT = 690, PAD = 45;

  var pc = document.createElement('link'); pc.rel = 'preconnect'; pc.href = ORIGIN; document.head.appendChild(pc);

  (function (C, A, L) { var p = function (a, ar) { a.q.push(ar); }; var d = C.document; C.Cal = C.Cal || function () { var cal = C.Cal; var ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement('script')).src = A; cal.loaded = true; } if (ar[0] === L) { var api = function () { p(api, arguments); }; var namespace = ar[1]; api.q = api.q || []; if (typeof namespace === 'string') { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ['initNamespace', namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, ORIGIN + '/embed/embed.js', 'init');

  /* Start loading the booking page straight away, so the pop-up opens quickly. */
  Cal('init', { origin: ORIGIN });
  Cal('preload', { calLink: LINK });

  var css = document.createElement('style');
  css.textContent =
    '.cb-bk.has-cal .cb-bk-body,.cb-bk.has-cal .cb-bk-go{display:none!important}' +
    '.cb-bk.has-cal{height:auto}' +
    '.cb-cal{position:relative;width:100%;min-height:400px;overflow:hidden;background:#fff}' +
    '.cb-cal.is-ready{min-height:0}' +
    '.cb-cal iframe{display:block;width:100%!important}' +
    '.cb-cal:not(.is-ready)::before{content:"Loading available times\\2026";position:absolute;left:0;right:0;top:44%;text-align:center;font:400 14px/1.4 Inter,system-ui,sans-serif;color:#8a8a90}' +
    '@media (min-width:761px){.cb-book .cb-book-r{padding:40px 40px 32px}}';
  document.head.appendChild(css);

  function fit(host) {
    var inner = host.firstChild; if (!inner) return;
    if (innerWidth <= 760) { inner.style.cssText = ''; return; }
    var cw = host.clientWidth; if (!cw) return;
    var z = Math.min(1, cw / CONTENT);
    var ml = -PAD + Math.max(0, (cw / z - CONTENT) / 2);
    inner.style.cssText = 'zoom:' + z.toFixed(4) + ';width:' + FRAME + 'px;margin-left:' + ml.toFixed(1) + 'px';
  }
  function fitAll() { var l = document.querySelectorAll('.cb-cal'); for (var i = 0; i < l.length; i++) fit(l[i]); }

  var n = 0, raf = 0;
  var ro = window.ResizeObserver ? new ResizeObserver(fitAll) : null;
  function visible(el) { return !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length); }
  function mount(bk) {
    if (bk.querySelector('.cb-cal') || !visible(bk)) return;
    var ns = 'cb' + (n++);
    var host = document.createElement('div');
    host.className = 'cb-cal';
    var inner = document.createElement('div'); inner.id = 'cb-cal-' + ns; host.appendChild(inner);
    bk.appendChild(host); bk.classList.add('has-cal'); fit(host);
    if (ro) ro.observe(host);
    Cal('init', ns, { origin: ORIGIN });
    Cal.ns[ns]('inline', { elementOrSelector: '#' + inner.id, calLink: LINK, config: { layout: 'month_view', theme: 'light' } });
    Cal.ns[ns]('ui', { theme: 'light', hideEventTypeDetails: true, layout: 'month_view', styles: { body: { background: '#ffffff' } }, cssVarsPerTheme: { light: { 'cal-brand': '#121212', 'cal-bg-muted': '#ffffff', 'cal-border-booker': '#ffffff', 'cal-border-booker-width': '0px' } } });
    Cal.ns[ns]('on', { action: 'linkReady', callback: function () { host.classList.add('is-ready'); fit(host); } });
  }
  function scan() { raf = 0; var l = document.querySelectorAll('.cb-bk'); for (var i = 0; i < l.length; i++) mount(l[i]); fitAll(); }
  function soon() { if (!raf) raf = requestAnimationFrame(scan); }
  new MutationObserver(soon).observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
  addEventListener('load', soon); addEventListener('resize', fitAll); soon();
})();
