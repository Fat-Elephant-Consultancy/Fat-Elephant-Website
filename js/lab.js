// Fat Lab: choose a product, read about it, join its waitlist.
(function () {
  var stage = document.getElementById('lab');
  if (!stage) return;

  var cards = Array.prototype.slice.call(stage.querySelectorAll('.lab-card'));
  var copies = Array.prototype.slice.call(stage.querySelectorAll('.lab-copy'));
  var counter = document.getElementById('labNum');
  var ids = cards.map(function (c) { return c.getAttribute('data-product'); });
  var current = 0;

  function track(name, params) {
    if (window.feTrack) window.feTrack(name, params);
  }

  // i: which product (wraps round). fromUser: tracked, and the address is updated so it can be shared.
  function show(i, fromUser) {
    var n = cards.length;
    current = ((i % n) + n) % n;

    cards.forEach(function (card, k) {
      var on = k === current;
      card.classList.toggle('is-active', on);
      card.setAttribute('aria-current', on ? 'true' : 'false');
    });

    copies.forEach(function (copy, k) {
      copy.classList.toggle('is-active', k === current);
    });

    stage.setAttribute('data-active', ids[current]);
    stage.setAttribute('data-i', String(current));
    // the words sit on the side away from the chosen card, so they never meet the lifted card
    stage.setAttribute('data-side', current < n / 2 ? 'right' : 'left');
    if (counter) counter.textContent = String(current + 1);

    if (fromUser) {
      try { history.replaceState(null, '', '#' + ids[current]); } catch (e) { /* ignore */ }
      track('lab_select', { product: ids[current] });
    }
  }

  cards.forEach(function (card, k) {
    card.querySelector('.lab-pick').addEventListener('click', function () { show(k, true); });
    card.querySelector('.lab-arrow--prev').addEventListener('click', function () { show(current - 1, true); });
    card.querySelector('.lab-arrow--next').addEventListener('click', function () { show(current + 1, true); });
  });

  stage.addEventListener('keydown', function (e) {
    if (e.target.closest('input, textarea, select')) return;
    if (e.key === 'ArrowRight') { show(current + 1, true); e.preventDefault(); }
    if (e.key === 'ArrowLeft') { show(current - 1, true); e.preventDefault(); }
  });

  // a link like /lab#maxx opens on that product
  var wanted = ids.indexOf(location.hash.replace('#', ''));
  show(wanted > -1 ? wanted : 0, false);

  // ...and so does changing the address while the page is open (back button, a link elsewhere on the page)
  window.addEventListener('hashchange', function () {
    var i = ids.indexOf(location.hash.replace('#', ''));
    if (i > -1 && i !== current) show(i, false);
  });

  // ---- the waitlist box ----
  var dialog = document.getElementById('labDialog');
  var form = document.getElementById('labForm');
  var done = document.getElementById('labDone');
  var email = document.getElementById('labEmail');
  var errorLine = document.getElementById('labError');
  var submit = document.getElementById('labSubmit');
  var title = document.getElementById('labDialogTitle');
  var text = document.getElementById('labDialogText');
  var eyebrow = document.getElementById('labDialogEyebrow');
  var doneText = document.getElementById('labDoneText');
  var opener = null;
  var chosen = { id: '', name: '' };

  function openWaitlist(button) {
    if (!dialog || typeof dialog.showModal !== 'function') {
      // very old browsers: fall back to an email to us
      window.location.href = 'mailto:hello@fatelephant.co.in?subject=' + encodeURIComponent('Fat Lab waitlist: ' + button.getAttribute('data-name'));
      return;
    }
    opener = button;
    chosen = { id: button.getAttribute('data-waitlist'), name: button.getAttribute('data-name') };

    title.textContent = 'Join the ' + chosen.name + ' waitlist';
    eyebrow.textContent = 'Fat Lab · ' + chosen.name;
    text.textContent = 'Leave your email and we will write when ' + chosen.name + ' is ready. We will only use it for that.';
    form.hidden = false;
    done.hidden = true;
    errorLine.textContent = '';
    submit.disabled = false;
    submit.textContent = 'Notify me';
    email.removeAttribute('aria-invalid');
    dialog.showModal();
    email.focus();
    track('lab_waitlist_open', { product: chosen.id });
  }

  function closeWaitlist() {
    if (dialog && dialog.open) dialog.close();
    if (opener) opener.focus();
  }

  stage.addEventListener('click', function (e) {
    var wait = e.target.closest('[data-waitlist]');
    if (wait) { openWaitlist(wait); return; }
    var visit = e.target.closest('[data-visit]');
    if (visit) track('lab_visit', { product: visit.getAttribute('data-visit') });
  });

  if (dialog) {
    dialog.addEventListener('click', function (e) {
      if (e.target === dialog || e.target.closest('[data-close]')) closeWaitlist();
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();

      // the hidden field is only ever filled in by bots
      if (form.elements.website && form.elements.website.value) return;

      var value = email.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value)) {
        errorLine.textContent = 'Please enter a valid email address.';
        email.setAttribute('aria-invalid', 'true');
        email.focus();
        return;
      }

      errorLine.textContent = '';
      email.removeAttribute('aria-invalid');
      submit.disabled = true;
      submit.textContent = 'Sending...';

      sendForm({
        email: value,
        product: chosen.name,
        source: 'fat-lab-waitlist',
        _subject: 'Fat Lab waitlist: ' + chosen.name
      }).then(function () {
        doneText.textContent = "We'll write to " + value + ' when ' + chosen.name + ' is ready.';
        form.hidden = true;
        done.hidden = false;
        form.reset();
        track('lab_waitlist_join', { product: chosen.id });
      }).catch(function () {
        submit.disabled = false;
        submit.textContent = 'Notify me';
        errorLine.textContent = "That didn't go through. Please try again, or email hello@fatelephant.co.in.";
      });
    });
  }
})();
