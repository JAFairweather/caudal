/* Caudal i18n. Text is translated by looking up each element's English HTML in a dictionary.
   Language: ?lang=es|fr|de|en, then the last choice, then the browser language. */
(function () {
  var D = window.CAUDAL_I18N || {}, LANGS = ['en', 'es', 'fr', 'de'];
  var SEL = '.gloss,h1,h2,h3,p,figcaption,th,td,li,.btn,.bar nav a,.unit,.n,.k,.state a,.netcard a,footer .wrap>div,.pipefig text';
  var C = window.CI = { lang: 'en' };
  C.t = function (s) { var d = D[C.lang]; return (d && d[s]) || s; };
  C.f = function (s) { var a = arguments; return C.t(s).replace(/\{(\d)\}/g, function (m, i) { return a[+i + 1]; }); };
  C.nf = function (o) { return new Intl.NumberFormat(C.lang === 'en' ? 'en-US' : C.lang, o); };
  C.apply = function () {
    document.querySelectorAll(SEL).forEach(function (el) {
      if (el._en === undefined) {
        if (el.id || el.closest('[data-noi18n]') || el.querySelector('p,div,ul,table,figure,h1,h2,h3,svg,[id]')) { el._en = null; return; }
        el._en = el.innerHTML.trim();
      }
      if (el._en) el.innerHTML = C.t(el._en);
    });
    document.querySelectorAll('[alt],[aria-label]').forEach(function (el) {
      ['alt', 'aria-label'].forEach(function (a) {
        if (!el.hasAttribute(a) || el.closest('[data-noi18n]')) return;
        var k = '_' + a; if (el[k] === undefined) el[k] = el.getAttribute(a);
        if (el[k]) el.setAttribute(a, C.t(el[k]));
      });
    });
    document.querySelectorAll('img[data-langs]').forEach(function (im) {
      if (!im._src) im._src = im.getAttribute('src');
      im.src = im.dataset.langs.split(',').indexOf(C.lang) >= 0 ? im._src.replace(/\.jpg$/, '-' + C.lang + '.jpg') : im._src;
    });
    document.querySelectorAll('a[data-langq]').forEach(function (a) {
      if (!a._href) a._href = a.getAttribute('href');
      a.href = C.lang === 'en' ? a._href : a._href + (a._href.indexOf('?') < 0 ? '?lang=' : '&lang=') + C.lang;
    });
    document.querySelectorAll('.langs button').forEach(function (b) { b.classList.toggle('on', b.dataset.lang === C.lang); });
  };
  C.set = function (l, save) {
    if (LANGS.indexOf(l) < 0) l = 'en';
    C.lang = l; document.documentElement.lang = l;
    if (save) try { localStorage.setItem('caudalLang', l); } catch (e) {}
    C.apply();
    document.dispatchEvent(new Event('caudal-lang'));
  };
  var q = new URLSearchParams(location.search).get('lang'), st = null;
  try { st = localStorage.getItem('caudalLang'); } catch (e) {}
  var nav = (navigator.language || 'en').slice(0, 2).toLowerCase();
  C.lang = LANGS.indexOf(q) >= 0 ? q : LANGS.indexOf(st) >= 0 ? st : LANGS.indexOf(nav) >= 0 ? nav : 'en';
  document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('.langs button'); if (b) C.set(b.dataset.lang, true); });
  C.init = function () { C.set(C.lang, false); };
})();
