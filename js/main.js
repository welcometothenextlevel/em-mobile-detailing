/* EM Mobile Detailing — menu, language switch, before/after, gallery lightbox, quote form → SMS. No libraries. */
(function () {
  'use strict';
  var doc = document;
  var $ = function (sel, ctx) { return (ctx || doc).querySelector(sel); };
  var $$ = function (sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); };

  /* ---------- Mobile menu ---------- */
  var menuBtn = $('[data-menu-btn]');
  var nav = $('[data-nav]');
  function setMenu(open) {
    menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    nav.classList.toggle('is-open', open);
  }
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () { setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'); });
    $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    doc.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  }

  /* ---------- Language switch keeps the current section ---------- */
  var langLinks = $$('[data-lang-switch]');
  var sections = $$('main section[id]');
  if (langLinks.length && 'IntersectionObserver' in window) {
    var base = langLinks.map(function (a) { return a.getAttribute('href').split('#')[0]; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = en.target.id === 'top' ? '' : '#' + en.target.id;
        langLinks.forEach(function (a, i) { a.setAttribute('href', base[i] + id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach(function (s) { io.observe(s); });
  }

  /* ---------- Before / after slider ---------- */
  var ba = $('[data-ba]');
  if (ba) {
    var stage = $('.ba-stage', ba);
    var range = $('[data-ba-range]', ba);
    var frames = $$('[data-ba-frame]', ba);
    var picks = $$('[data-ba-pick]', ba);
    var setPos = function (p) {
      p = Math.max(0, Math.min(100, p));
      stage.style.setProperty('--pos', p + '%');
      range.value = Math.round(p);
    };
    range.addEventListener('input', function () { setPos(+range.value); });
    var dragging = false;
    var fromEvent = function (e) {
      var r = stage.getBoundingClientRect();
      setPos(((e.clientX - r.left) / r.width) * 100);
    };
    stage.addEventListener('pointerdown', function (e) {
      if (e.button && e.button !== 0) return;
      dragging = true; fromEvent(e);
      if (stage.setPointerCapture) stage.setPointerCapture(e.pointerId);
    });
    stage.addEventListener('pointermove', function (e) { if (dragging) fromEvent(e); });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (t) {
      stage.addEventListener(t, function () { dragging = false; });
    });
    picks.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var n = btn.getAttribute('data-ba-pick');
        frames.forEach(function (f) { f.hidden = f.getAttribute('data-ba-frame') !== n; });
        picks.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        setPos(50);
      });
    });
  }

  /* ---------- Gallery: short on phones until asked ---------- */
  var galleryEl = $('[data-gallery]');
  var moreBtn = $('[data-gallery-more]');
  if (galleryEl && moreBtn) {
    galleryEl.classList.add('is-collapsed');
    moreBtn.addEventListener('click', function () {
      galleryEl.classList.remove('is-collapsed');
      var next = $$('.tile', galleryEl)[9];
      if (next) next.focus();
    });
  }

  /* ---------- Gallery lightbox ---------- */
  var lb = $('[data-lightbox]');
  var tiles = $$('[data-gallery] .tile');
  if (lb && tiles.length && typeof lb.showModal === 'function') {
    var lbImg = $('[data-lb-img]', lb);
    var lbCap = $('[data-lb-cap]', lb);
    var lbCount = $('[data-lb-count]', lb);
    var current = 0;
    var lastFocus = null;
    var show = function (i) {
      current = (i + tiles.length) % tiles.length;
      var t = tiles[current];
      var alt = $('img', t).getAttribute('alt');
      lbImg.removeAttribute('src');
      lbImg.width = +t.getAttribute('data-w');
      lbImg.height = +t.getAttribute('data-h');
      lbImg.src = t.getAttribute('data-full');
      lbImg.alt = alt;
      lbCap.textContent = alt;
      lbCount.textContent = (current + 1) + ' / ' + tiles.length;
      // warm the next photo
      var next = tiles[(current + 1) % tiles.length];
      (new Image()).src = next.getAttribute('data-full');
    };
    tiles.forEach(function (t, i) {
      t.addEventListener('click', function () {
        lastFocus = t; show(i); lb.showModal(); doc.documentElement.style.overflow = 'hidden';
      });
    });
    $('[data-lb-prev]', lb).addEventListener('click', function () { show(current - 1); });
    $('[data-lb-next]', lb).addEventListener('click', function () { show(current + 1); });
    $('[data-lb-close]', lb).addEventListener('click', function () { lb.close(); });
    lb.addEventListener('close', function () {
      doc.documentElement.style.overflow = '';
      if (lastFocus) lastFocus.focus();
    });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); show(current - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); show(current + 1); }
    });
    // click on the dark area closes
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lb-figure')) lb.close(); });
    // swipe
    var sx = null, sy = null;
    lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
    lb.addEventListener('touchend', function (e) {
      if (sx === null || e.touches.length) return;
      var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) show(current + (dx < 0 ? 1 : -1));
      sx = sy = null;
    }, { passive: true });
  }

  /* ---------- Service buttons preselect the form ---------- */
  var form = $('[data-quote-form]');
  $$('[data-service]').forEach(function (a) {
    a.addEventListener('click', function () {
      var sel = form && form.elements.service;
      if (sel) sel.value = a.getAttribute('data-service');
    });
  });

  /* ---------- Quote form → prefilled SMS ---------- */
  if (form) {
    var lang = doc.documentElement.lang || 'en';
    var d = form.dataset;
    var done = $('[data-form-done]', form);
    var preview = $('[data-preview]', form);
    var copyBtn = $('[data-copy]', form);
    var smsAgain = $('[data-sms-again]', form);
    var message = '';

    var smsHref = function (body) { return 'sms:' + d.phone + '?&body=' + encodeURIComponent(body); };
    var niceDate = function (v) {
      if (!v) return '';
      var p = v.split('-');
      if (p.length !== 3) return v;
      var dt = new Date(+p[0], +p[1] - 1, +p[2]);
      try {
        return dt.toLocaleDateString(lang === 'es' ? 'es' : 'en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });
      } catch (err) { return v; }
    };
    var validate = function () {
      var firstBad = null;
      ['name', 'phone', 'vehicle', 'service'].forEach(function (n) {
        var el = form.elements[n];
        var v = (el.value || '').trim();
        var ok = n === 'phone' ? v.replace(/\D/g, '').length >= 7 : v.length > 0;
        el.closest('.field').classList.toggle('is-invalid', !ok);
        el.setAttribute('aria-invalid', ok ? 'false' : 'true');
        if (!ok && !firstBad) firstBad = el;
      });
      if (firstBad) firstBad.focus();
      return !firstBad;
    };
    $$('input, select', form).forEach(function (el) {
      el.addEventListener('input', function () {
        var f = el.closest('.field');
        if (f && f.classList.contains('is-invalid') && (el.value || '').trim()) f.classList.remove('is-invalid');
      });
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!validate()) return;
      var f = form.elements;
      var lines = [d.msgIntro, ''];
      lines.push(d.msgName + ': ' + f.name.value.trim());
      lines.push(d.msgPhone + ': ' + f.phone.value.trim());
      lines.push(d.msgVehicle + ': ' + f.vehicle.value.trim());
      lines.push(d.msgService + ': ' + f.service.value);
      if (f.date.value) lines.push(d.msgDate + ': ' + niceDate(f.date.value));
      if (f.message.value.trim()) lines.push(d.msgMessage + ': ' + f.message.value.trim());
      lines.push('', d.msgEnd);
      message = lines.join('\n');

      preview.textContent = message;
      smsAgain.href = smsHref(message);
      done.hidden = false;
      done.focus({ preventScroll: true });
      done.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      window.location.href = smsHref(message);
    });

    var fallbackCopy = function (text) {
      var ta = doc.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      doc.body.appendChild(ta); ta.select(); ta.setSelectionRange(0, text.length);
      var ok = false;
      try { ok = doc.execCommand('copy'); } catch (err) { ok = false; }
      doc.body.removeChild(ta);
      return ok;
    };
    copyBtn.addEventListener('click', function () {
      var label = copyBtn.textContent;
      var flash = function () {
        copyBtn.textContent = copyBtn.getAttribute('data-copied');
        setTimeout(function () { copyBtn.textContent = label; }, 2000);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(message).then(flash, function () { if (fallbackCopy(message)) flash(); });
      } else if (fallbackCopy(message)) { flash(); }
    });
  }
})();
