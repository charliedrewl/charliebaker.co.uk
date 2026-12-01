/* Cal.com inline booking: replaces the design's booker panel with the real Cal.com calendar,
   in the "Let's chat" section and in the "Let's chat" pop-up. Mounts each one when it first becomes visible. */
(function () {
  var LINK = 'charlie-baker/intro';
  (function (C, A, L) { var p = function (a, ar) { a.q.push(ar); }; var d = C.document; C.Cal = C.Cal || function () { var cal = C.Cal; var ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement('script')).src = A; cal.loaded = true; } if (ar[0] === L) { var api = function () { p(api, arguments); }; var namespace = ar[1]; api.q = api.q || []; if (typeof namespace === 'string') { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ['initNamespace', namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, 'https://app.cal.com/embed/embed.js', 'init');

  var css = document.createElement('style');
  css.textContent =
    '.cb-bk.has-cal .cb-bk-body,.cb-bk.has-cal .cb-bk-go{display:none!important}' +
    '.cb-bk.has-cal{height:auto}' +
    '.cb-cal{width:100%;min-height:420px;overflow:auto;background:#fff}' +
    '.cb-cal iframe{display:block}' +
    '@media (min-width:761px){.cb-book .cb-cal{max-width:460px;margin:0 auto}.bkm .cb-cal{zoom:.82}}';
  document.head.appendChild(css);

  var n = 0, raf = 0;
  function visible(el) { return !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length); }
  function mount(bk) {
    if (bk.querySelector('.cb-cal') || !visible(bk)) return;
    var ns = 'cb' + (n++);
    var host = document.createElement('div');
    host.className = 'cb-cal'; host.id = 'cb-cal-' + ns;
    bk.appendChild(host); bk.classList.add('has-cal');
    Cal('init', ns, { origin: 'https://app.cal.com' });
    Cal.ns[ns]('inline', { elementOrSelector: '#' + host.id, calLink: LINK, config: { layout: 'month_view', theme: 'light' } });
    Cal.ns[ns]('ui', { theme: 'light', hideEventTypeDetails: true, layout: 'month_view', styles: { body: { background: '#ffffff' } }, cssVarsPerTheme: { light: { 'cal-brand': '#121212', 'cal-bg-muted': '#ffffff', 'cal-border-booker': '#ffffff', 'cal-border-booker-width': '0px' } } });
  }
  function scan() { raf = 0; var l = document.querySelectorAll('.cb-bk'); for (var i = 0; i < l.length; i++) mount(l[i]); }
  function soon() { if (!raf) raf = requestAnimationFrame(scan); }
  new MutationObserver(soon).observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
  addEventListener('load', soon); soon();
})();
