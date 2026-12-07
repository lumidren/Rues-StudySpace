// Self-marking questions and worksheet printing for the Python week pages.
(function () {
  var questions = document.querySelectorAll('.q');
  var scoreEl = document.getElementById('score');
  var answeredEl = document.getElementById('answered');

  function tally() {
    if (!scoreEl) return;
    scoreEl.textContent = document.querySelectorAll('.q .opt.right.picked').length;
    answeredEl.textContent = document.querySelectorAll('.q.done').length;
  }

  questions.forEach(function (q) {
    var opts = q.querySelectorAll('.opt');
    var why = q.querySelector('.why');
    var verdict = q.querySelector('.verdict');
    opts.forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (q.classList.contains('done')) return;
        q.classList.add('done');
        var ok = btn.dataset.ok === '1';
        btn.classList.add('picked', ok ? 'right' : 'wrong');
        opts.forEach(function (o) {
          o.disabled = true;
          if (o.dataset.ok === '1') o.classList.add('right');
        });
        verdict.textContent = ok ? 'Correct.' : 'Not quite.';
        verdict.className = 'verdict ' + (ok ? 'ok' : 'no');
        why.hidden = false;
        tally();
      });
    });
  });

  var reset = document.getElementById('resetQuiz');
  if (reset) reset.addEventListener('click', function () {
    questions.forEach(function (q) {
      q.classList.remove('done');
      q.querySelector('.why').hidden = true;
      q.querySelectorAll('.opt').forEach(function (o) {
        o.disabled = false;
        o.classList.remove('right', 'wrong', 'picked');
      });
    });
    tally();
  });

  // Print the on-paper section only: a blank worksheet or the answer key.
  var paper = document.getElementById('paper');
  if (paper) paper.dataset.title = document.title.split('|')[0].trim();
  var opened = [];
  document.querySelectorAll('[data-print]').forEach(function (b) {
    b.addEventListener('click', function () {
      var key = b.dataset.print === 'key';
      document.body.classList.add('printing', key ? 'print-key' : 'print-sheet');
      opened = [];
      if (key) document.querySelectorAll('details.answer:not([open])').forEach(function (d) {
        d.open = true; opened.push(d);
      });
      window.print();
    });
  });
  window.addEventListener('afterprint', function () {
    document.body.classList.remove('printing', 'print-key', 'print-sheet');
    opened.forEach(function (d) { d.open = false; });
  });
})();

// Flashcard decks. "Got it" progress is shared by every deck on this device.
(function () {
  var STORE = 'pyacc-flash-known';
  var known;
  try { known = new Set(JSON.parse(localStorage.getItem(STORE) || '[]')); } catch (e) { known = new Set(); }
  function save() { try { localStorage.setItem(STORE, JSON.stringify(Array.from(known))); } catch (e) {} }

  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }

  document.querySelectorAll('.deck').forEach(function (root) {
    var all = JSON.parse(document.getElementById(root.dataset.deck).textContent);
    var $ = function (sel) { return root.querySelector(sel); };
    var card = $('.fc'), front = $('.fc-front'), back = $('.fc-back');
    var judge = $('.deck-judge'), done = $('.deck-done'), nav = $('.deck-nav');
    var weeks = null;           // null = every week in the deck
    var onlyUnknown = false;
    var order = [], pos = 0;

    function pool() {
      return all.filter(function (c) {
        return (!weeks || weeks.has(String(c.w))) && (!onlyUnknown || !known.has(c.id));
      });
    }
    function rebuild(shuffle) {
      order = pool();
      if (shuffle) for (var i = order.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1)); var t = order[i]; order[i] = order[j]; order[j] = t;
      }
      pos = 0; show();
    }
    function show() {
      card.classList.remove('flipped');
      judge.hidden = true;
      var empty = order.length === 0;
      done.hidden = !empty; card.hidden = empty; nav.hidden = empty;
      $('.d-len').textContent = order.length;
      $('.d-pos').textContent = empty ? 0 : pos + 1;
      var ids = all.filter(function (c) { return !weeks || weeks.has(String(c.w)); });
      $('.d-known').textContent = ids.filter(function (c) { return known.has(c.id); }).length;
      if (empty) return;
      var c = order[pos];
      var tag = '<div class="fc-tag">Week ' + c.w + (known.has(c.id) ? ' · <span class="ok">✓ known</span>' : '') + '</div>';
      front.innerHTML = tag + '<div class="fc-q">' + c.f + '</div>' +
        (c.code ? '<div class="code"><pre><code>' + c.code + '</code></pre></div>' : '') +
        (c.typed ? '<div class="typed">' + esc(c.typed) + '</div>' : '') +
        '<div class="fc-hint">tap to flip</div>';
      back.innerHTML = '<div class="fc-tag">Answer</div>' +
        (c.out ? '<pre class="fc-out' + (c.err ? ' err' : '') + '">' + esc(c.out) + '</pre>' : '') +
        '<div class="fc-a">' + c.b + '</div>';
    }
    function flip() {
      if (!order.length) return;
      card.classList.toggle('flipped');
      judge.hidden = !card.classList.contains('flipped');
    }
    function move(step) {
      if (!order.length) return;
      pos = (pos + step + order.length) % order.length; show();
    }
    function mark(isKnown) {
      var c = order[pos];
      if (isKnown) known.add(c.id); else known.delete(c.id);
      save();
      if (onlyUnknown && isKnown) {          // drop it from the drill
        order.splice(pos, 1);
        if (pos >= order.length) pos = 0;
        show();
      } else move(1);
    }

    card.addEventListener('click', flip);
    $('.d-flip').addEventListener('click', flip);
    $('.d-next').addEventListener('click', function () { move(1); });
    $('.d-prev').addEventListener('click', function () { move(-1); });
    $('.d-got').addEventListener('click', function () { mark(true); });
    $('.d-again').addEventListener('click', function () { mark(false); });
    $('.d-shuffle').addEventListener('click', function () { rebuild(true); });
    $('.d-missed').addEventListener('click', function () {
      onlyUnknown = !onlyUnknown;
      this.setAttribute('aria-pressed', onlyUnknown);
      this.classList.toggle('on', onlyUnknown);
      rebuild(false);
    });
    function resetKnown() {
      all.forEach(function (c) { if (!weeks || weeks.has(String(c.w))) known.delete(c.id); });
      save(); rebuild(false);
    }
    $('.d-reset').addEventListener('click', resetKnown);
    $('.d-restart').addEventListener('click', resetKnown);

    var chips = root.querySelectorAll('.deck-filter .chip');
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        if (chip.dataset.week === 'all') {
          chips.forEach(function (o) { if (o.dataset.week !== 'all') { o.classList.add('on'); o.setAttribute('aria-pressed', 'true'); } });
        } else {
          var on = !chip.classList.contains('on');
          chip.classList.toggle('on', on); chip.setAttribute('aria-pressed', on);
        }
        var picked = new Set();
        chips.forEach(function (o) { if (o.dataset.week !== 'all' && o.classList.contains('on')) picked.add(o.dataset.week); });
        weeks = picked.size === chips.length - 1 ? null : picked;
        rebuild(false);
      });
    });

    root.addEventListener('keydown', function (e) {
      if (e.target.tagName === 'BUTTON' && e.target !== card) return;
      if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); flip(); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.target.closest && e.target.closest('input,textarea')) return;
      var r = root.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;   // only the deck on screen
      if (e.key === 'ArrowRight') move(1);
      else if (e.key === 'ArrowLeft') move(-1);
      else if (e.key === ' ' && e.target === document.body) { e.preventDefault(); flip(); }
    });

    rebuild(false);
  });
})();
