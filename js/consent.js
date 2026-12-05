/* Exypnos IT: cookie consent for Google Analytics.
   Analytics (G-5HSP2FPER5) only loads after the visitor clicks Accept.
   The choice is kept in localStorage under "exy-consent" ("granted" or "denied"). */
(function () {
  var GA_ID = 'G-5HSP2FPER5', KEY = 'exy-consent', loaded = false, bar = null;

  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  function loadGA() {
    if (loaded) return;
    loaded = true;
    gtag('consent', 'update', { analytics_storage: 'granted' });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    gtag('js', new Date());
    gtag('config', GA_ID);
  }

  function clearGA() {
    var host = location.hostname.replace(/^www\./, '');
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (name.indexOf('_ga') === 0) {
        ['', '; domain=' + host, '; domain=.' + host].forEach(function (d) {
          document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + d;
        });
      }
    });
  }

  function hide() { if (bar) { bar.remove(); bar = null; } }

  function show() {
    if (bar) return;
    bar = document.createElement('div');
    bar.className = 'consent';
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'Cookie choice');
    bar.innerHTML =
      '<div class="wrap">' +
        '<p>We\'d like to use Google Analytics cookies to see how visitors use this site. ' +
        'They\'re only set if you accept. <a href="privacy.html#cookies">Privacy notice</a></p>' +
        '<div class="consent-actions">' +
          '<button type="button" class="btn btn-tan" data-choice="granted">Accept analytics</button>' +
          '<button type="button" class="btn btn-ghost" data-choice="denied">Decline</button>' +
        '</div>' +
      '</div>';
    bar.addEventListener('click', function (e) {
      var choice = e.target.getAttribute && e.target.getAttribute('data-choice');
      if (!choice) return;
      var before = get();
      set(choice);
      hide();
      if (choice === 'granted') { loadGA(); }
      else {
        gtag('consent', 'update', { analytics_storage: 'denied' });
        clearGA();
        if (before === 'granted' && loaded) location.reload();
      }
    });
    document.body.appendChild(bar);
  }

  function init() {
    var c = get();
    if (c === 'granted') loadGA();
    else if (c === 'denied') clearGA();
    else show();
    document.querySelectorAll('[data-cookie-settings]').forEach(function (b) {
      b.addEventListener('click', function () { show(); var f = bar && bar.querySelector('button'); if (f) f.focus(); });
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
