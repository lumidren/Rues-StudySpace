// Rues Space: self-marking topic pages, mock exam, case study notes. Everything saved stays on this device.
(function () {
  var ANSWERS = 'rues-ent-answers', NOTES = 'rues-ent-notes';

  function load(key) { try { return JSON.parse(localStorage.getItem(key)) || {}; } catch (e) { return {}; } }
  function store(key, value) { try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) {} }
  function $(id) { return document.getElementById(id); }
  function each(list, fn) { Array.prototype.forEach.call(list, fn); }

  // ---- Night mode: follows the device until the button is used ----
  var root = document.documentElement, night = document.querySelector('.night');
  var systemDark = window.matchMedia('(prefers-color-scheme: dark)');
  function savedTheme() { try { return localStorage.getItem('rues-theme'); } catch (e) { return null; } }
  function setTheme(theme) { root.dataset.theme = theme; night.setAttribute('aria-pressed', theme === 'dark'); }
  function syncTheme() { setTheme(savedTheme() || (systemDark.matches ? 'dark' : 'light')); }
  night.addEventListener('click', function () {
    var theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('rues-theme', theme); } catch (e) {}
    setTheme(theme);
  });
  systemDark.addEventListener('change', syncTheme);
  window.addEventListener('pageshow', syncTheme);       // coming back with the Back button
  window.addEventListener('storage', syncTheme);        // changed in another tab
  syncTheme();

  // Show a question as marked. picked is null when it was left blank.
  function mark(card, picked) {
    var right = Number(card.dataset.a), ok = picked === right;
    card.classList.add('done', ok ? 'is-right' : 'is-wrong');
    each(card.querySelectorAll('.opt'), function (o, i) {
      o.disabled = true;
      o.classList.remove('chosen');
      o.classList.toggle('right', i === right);
      o.classList.toggle('wrong', i === picked && !ok);
    });
    var verdict = card.querySelector('.verdict');
    verdict.textContent = ok ? 'Correct.' : picked === null ? 'Not answered.' : 'Not quite.';
    verdict.className = 'verdict ' + (ok ? 'ok' : 'no');
    card.querySelector('.why').hidden = false;
    return ok;
  }

  function unmark(card) {
    card.classList.remove('done', 'is-right', 'is-wrong');
    each(card.querySelectorAll('.opt'), function (o) { o.disabled = false; o.classList.remove('right', 'wrong', 'chosen'); });
    card.querySelector('.why').hidden = true;
  }

  // ---- Topic pages ----
  if ($('topic')) {
    var cards = document.querySelectorAll('.q');
    var sections = document.querySelectorAll('#topic section');

    var tally = function () {
      var done = document.querySelectorAll('.q.done').length;
      var wrong = document.querySelectorAll('.q.is-wrong').length;
      $('right').textContent = done - wrong;
      $('answered').textContent = done;
      $('bar').style.width = (100 * done / cards.length) + '%';
      $('retry').hidden = wrong === 0;
      $('retry').textContent = 'Retry ' + wrong + (wrong === 1 ? ' mistake' : ' mistakes');
    };
    var only = function (test) {
      each(cards, function (c) { c.hidden = !!test && !test(c); });
      each(sections, function (s) { s.hidden = !s.querySelector('.q:not([hidden])'); });
      $('showAll').hidden = !test;
    };
    var forget = function (list) {
      var saved = load(ANSWERS);
      each(list, function (c) { unmark(c); delete saved[c.dataset.id]; });
      store(ANSWERS, saved);
      tally();
    };

    each(cards, function (card) {
      each(card.querySelectorAll('.opt'), function (btn, i) {
        btn.addEventListener('click', function () {
          if (card.classList.contains('done')) return;
          mark(card, i);
          var saved = load(ANSWERS);
          saved[card.dataset.id] = i;
          store(ANSWERS, saved);
          tally();
        });
      });
    });

    $('retry').addEventListener('click', function () {
      var wrong = Array.prototype.slice.call(document.querySelectorAll('.q.is-wrong'));
      only(function (c) { return wrong.indexOf(c) !== -1; });
      forget(wrong);
      wrong[0].scrollIntoView({ block: 'center' });
    });
    $('showAll').addEventListener('click', function () { only(null); });
    $('reset').addEventListener('click', function () {
      if (!document.querySelector('.q.done') || confirm('Clear your answers for this topic?')) { only(null); forget(cards); }
    });

    var before = load(ANSWERS);
    each(cards, function (c) { if (typeof before[c.dataset.id] === 'number') mark(c, before[c.dataset.id]); });
    tally();
  }

  // ---- Mock exam ----
  if ($('exam')) {
    var bank = JSON.parse($('bank').textContent);
    var paper = $('paper'), picks = {}, current = [], warned = false;

    var press = function (chip, on) { chip.classList.toggle('on', on); chip.setAttribute('aria-pressed', on); };
    each(document.querySelectorAll('[data-topic]'), function (chip) {
      chip.addEventListener('click', function () {
        var on = document.querySelectorAll('[data-topic].on');
        if (on.length === 1 && on[0] === chip) return;      // keep at least one topic
        press(chip, !chip.classList.contains('on'));
      });
    });
    ['data-kind', 'data-size'].forEach(function (attr) {
      var group = document.querySelectorAll('[' + attr + ']');
      each(group, function (chip) {
        chip.addEventListener('click', function () { each(group, function (o) { press(o, o === chip); }); });
      });
    });

    var shuffle = function (a) {
      for (var i = a.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1)), t = a[i];
        a[i] = a[j]; a[j] = t;
      }
      return a;
    };
    var el = function (tag, cls, text) {
      var n = document.createElement(tag);
      if (cls) n.className = cls;
      if (text !== undefined) n.textContent = text;
      return n;
    };

    var draw = function (q, number) {
      var card = el('article', 'card q ' + q.k);
      card.dataset.id = q.id; card.dataset.a = q.a;
      var head = el('div', 'q-head'), text = el('p', 'q-text', q.q);
      text.id = 'x' + q.id;
      head.append(el('span', 'qn', number), text);
      var opts = el('div', 'opts');
      opts.setAttribute('role', 'group'); opts.setAttribute('aria-labelledby', text.id);
      q.o.forEach(function (label, i) {
        var b = el('button', 'opt');
        b.type = 'button'; b.setAttribute('aria-pressed', 'false');
        if (q.k === 'mcq') b.append(el('b', '', 'ABCD'[i]));
        b.append(el('span', '', label));
        b.addEventListener('click', function () {
          picks[q.id] = i;
          each(opts.children, function (o) { o.classList.toggle('chosen', o === b); o.setAttribute('aria-pressed', o === b); });
          progress();
        });
        opts.append(b);
      });
      var why = el('div', 'why');
      why.hidden = true;
      why.append(el('b', 'verdict'), ' ' + q.w);
      card.append(head, opts, why);
      return card;
    };
    var progress = function () {
      var n = Object.keys(picks).length;
      $('examAnswered').textContent = n;
      $('bar').style.width = (100 * n / current.length) + '%';
      warned = false;
      $('handNote').textContent = '';
      $('submit').textContent = 'Hand it in';
    };

    $('start').addEventListener('click', function () {
      var topics = Array.prototype.map.call(document.querySelectorAll('[data-topic].on'), function (c) { return Number(c.dataset.topic); });
      var kind = document.querySelector('[data-kind].on').dataset.kind;
      var size = Number(document.querySelector('[data-size].on').dataset.size);
      current = shuffle(bank.filter(function (q) { return topics.indexOf(q.t) !== -1 && (kind === 'all' || q.k === kind); })).slice(0, size);
      current.sort(function (a, b) { return a.k === b.k ? 0 : a.k === 'tf' ? -1 : 1; });   // true/false first, like the bank
      picks = {};
      paper.replaceChildren.apply(paper, current.map(function (q, i) { return draw(q, i + 1); }));
      $('examTotal').textContent = current.length;
      $('setup').hidden = true; $('result').hidden = true;
      $('examBar').hidden = false; $('handIn').hidden = false;
      progress();
      window.scrollTo(0, $('examBar').offsetTop - 10);
    });

    $('submit').addEventListener('click', function () {
      var blank = current.length - Object.keys(picks).length;
      if (blank && !warned) {
        warned = true;
        $('handNote').textContent = blank + (blank === 1 ? ' question is' : ' questions are') + ' still blank and will count as wrong.';
        $('submit').textContent = 'Hand it in anyway';
        return;
      }
      var score = 0, by = {};
      each(paper.children, function (card, i) {
        var q = current[i], ok = mark(card, q.id in picks ? picks[q.id] : null);
        by[q.t] = by[q.t] || { right: 0, total: 0 };
        by[q.t].total++;
        if (ok) { score++; by[q.t].right++; }
      });
      var box = $('result'), wrong = current.length - score;
      box.replaceChildren(
        el('div', 'big-score', score + ' / ' + current.length),
        el('p', 'sub', Math.round(100 * score / current.length) + '%' + (wrong ? ' · the answers are marked below' : ' · every answer right')));
      var list = el('ul', 'by-topic');
      Object.keys(by).forEach(function (t) {
        var li = el('li');
        li.append(el('span', '', document.querySelector('[data-topic="' + t + '"]').textContent), el('b', '', by[t].right + ' / ' + by[t].total));
        list.append(li);
      });
      var row = el('div', 'course-actions');
      if (wrong) {
        var toggle = el('button', 'btn ghost', 'Show only my mistakes');
        toggle.type = 'button';
        toggle.addEventListener('click', function () {
          var hide = toggle.classList.toggle('on');
          each(paper.children, function (c) { c.hidden = hide && c.classList.contains('is-right'); });
          toggle.textContent = hide ? 'Show every question' : 'Show only my mistakes';
        });
        row.append(toggle);
      }
      var again = el('button', 'btn', 'New exam');
      again.type = 'button';
      again.addEventListener('click', function () {
        paper.replaceChildren(); box.hidden = true; $('setup').hidden = false; window.scrollTo(0, 0);
      });
      row.prepend(again);
      box.append(list, row);
      box.hidden = false; $('examBar').hidden = true; $('handIn').hidden = true;
      window.scrollTo(0, 0);
      box.focus({ preventScroll: true });
    });
  }

  // ---- Case studies: keep what was typed ----
  var notes = load(NOTES);
  each(document.querySelectorAll('[data-note]'), function (area) {
    area.value = notes[area.dataset.note] || '';
    area.addEventListener('input', function () { notes[area.dataset.note] = area.value; store(NOTES, notes); });
  });

  // ---- Home: progress per topic ----
  var answered = Object.keys(load(ANSWERS));
  each(document.querySelectorAll('[data-progress]'), function (p) {
    var n = answered.filter(function (id) { return id[0] === p.dataset.progress; }).length;
    if (n) p.textContent = n === Number(p.dataset.total) ? '✓ all answered' : n + ' of ' + p.dataset.total + ' answered';
  });
})();
