// Kennedy Secondary School: menu, videos, gallery and the WhatsApp enquiry forms. No libraries.
(function () {
  'use strict';
  var WHATSAPP = '256701576101', EMAIL = 'kennedysecondaryschool97@gmail.com';
  var burger = document.querySelector('.burger'), menu = document.querySelector('.menu');
  function setMenu(open) { menu.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); burger.textContent = open ? 'Close' : 'Menu'; }
  burger.addEventListener('click', function () { setMenu(!menu.classList.contains('open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) { setMenu(false); burger.focus(); } });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });

  // YouTube loads only after a tap
  document.querySelectorAll('.vid').forEach(function (b) {
    b.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0';
      f.title = b.dataset.title; f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true;
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      b.replaceWith(f); f.focus();
    });
  });

  var dlg = document.querySelector('dialog');
  if (dlg) {
    document.querySelectorAll('.gal button').forEach(function (b) {
      b.addEventListener('click', function () {
        var i = b.querySelector('img'), t = dlg.querySelector('img');
        t.src = i.src; t.alt = i.alt; dlg.querySelector('p').textContent = b.querySelector('span').textContent; dlg.showModal();
      });
    });
    dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.closest('button')) dlg.close(); });
  }

  // Forms open WhatsApp (or email) with the details filled in. Nothing is stored on this site.
  document.querySelectorAll('form[data-title]').forEach(function (form) {
    function check(el) {
      var v = el.value.trim(), msg = '';
      if (el.required && !v) msg = el.dataset.need;
      else if (v && el.type === 'tel' && v.replace(/\D/g, '').length < 9) msg = 'Enter a full phone number, for example 0701 234 567.';
      el.setAttribute('aria-invalid', msg ? 'true' : 'false');
      document.getElementById(el.id + '-e').textContent = msg;
      return !msg;
    }
    var fields = [].slice.call(form.querySelectorAll('input,select,textarea'));
    // Errors clear while typing, not on blur: clearing on blur moved the Send button away from the tap
    fields.forEach(function (el) { el.addEventListener('input', function () { if (el.getAttribute('aria-invalid') === 'true') check(el); }); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = fields.filter(function (el) { return !check(el); });
      if (bad.length) { bad[0].focus(); return; }
      var lines = [form.dataset.title, ''];
      fields.forEach(function (el) { if (el.value.trim()) lines.push(form.querySelector('label[for="' + el.id + '"]').firstChild.textContent.trim() + ': ' + el.value.trim()); });
      var text = encodeURIComponent(lines.join('\n')), mail = e.submitter && e.submitter.value === 'email', st = form.querySelector('.status');
      if (mail) location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(form.dataset.title) + '&body=' + text;
      else window.open('https://wa.me/' + WHATSAPP + '?text=' + text, '_blank', 'noopener');
      st.textContent = (mail ? 'Your email app should now be open' : 'WhatsApp should now be open') + ' with your details filled in. Press send there to reach the school. If nothing opened, call 0701 576 101.';
    });
  });
})();
