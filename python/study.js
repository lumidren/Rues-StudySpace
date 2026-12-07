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
