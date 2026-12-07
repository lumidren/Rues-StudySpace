"""Build the Python for Accountants study pages into ../../python/.

Every code snippet in the content is executed first and its printed output
compared with the output written on the page, so a page can never show an
output that Python would not actually produce. Stdlib only.

    python tools/python_course/build.py          # check + build
    python tools/python_course/build.py --check  # check only
"""
import contextlib
import html
import json
import io
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from content import WEEKS  # noqa: E402

OUT = HERE.parent.parent                    # Rues Space: the site is served from the repo root
SECTION_DIR = "application-development"     # this course lives in the Application Development section
COURSE = OUT / SECTION_DIR

# --------------------------------------------------------------------------
# running snippets
# --------------------------------------------------------------------------


def run(code, inputs=()):
    """Run code like a terminal would. Returns (printed_text, error_name)."""
    feed = list(inputs)
    buf = io.StringIO()

    def fake_input(prompt=""):
        value = str(feed.pop(0))
        buf.write(f"{prompt}{value}\n")  # a terminal shows what was typed
        return value

    env = {"__name__": "__main__", "input": fake_input}
    err = None
    with contextlib.redirect_stdout(buf):
        try:
            exec(compile(code, "<snippet>", "exec"), env)
        except Exception as exc:  # noqa: BLE001 - we want the error's name
            err = type(exc).__name__
    if feed:
        raise AssertionError(f"unused inputs {feed} for:\n{code}")
    return buf.getvalue().rstrip("\n"), err


PROBLEMS = []


def expect(where, code, inputs, out=None, err=None):
    got, got_err = run(code, inputs)
    if err:
        if got_err != err:
            PROBLEMS.append(f"{where}: expected {err}, got {got_err!r} / {got!r}")
        return
    if got_err:
        PROBLEMS.append(f"{where}: raised {got_err}\n{code}")
        return
    if out is not None and got != out.rstrip("\n"):
        PROBLEMS.append(f"{where}: output differs\n--- page ---\n{out}\n--- python ---\n{got}")


def check_week(w):
    tag = f"week {w['n']}"
    for i, s in enumerate(w["sections"], 1):
        if s.get("code") and s.get("run", True):
            expect(f"{tag} section {i}", s["code"], s.get("inputs", ()), s.get("out"), s.get("err"))
    for i, q in enumerate(w["quiz"], 1):
        assert 0 <= q["a"] < len(q["opts"]), f"{tag} quiz {i}: bad answer index"
        assert len(set(q["opts"])) == len(q["opts"]), f"{tag} quiz {i}: duplicate options"
        if q.get("check"):
            want = q["opts"][q["a"]]
            if want.endswith("Error"):
                expect(f"{tag} quiz {i}", q["code"], q.get("inputs", ()), err=want)
            else:
                expect(f"{tag} quiz {i}", q["code"], q.get("inputs", ()), want)
    for i, p in enumerate(w["paper"], 1):
        where = f"{tag} paper {i}"
        if p.get("run") is False:
            continue
        if p["kind"] in ("predict", "trace") and p.get("code"):
            expect(where, p["code"], p.get("inputs", ()), p.get("answer_out"), p.get("err"))
        if p.get("solution"):
            expect(where + " (model answer)", p["solution"], p.get("inputs", ()),
                   p.get("solution_out", p.get("answer_out")))
        if p.get("verify"):
            # hidden check of an answer written by hand on the page
            expect(where + " (hidden check)", p["verify"], (), p.get("verify_out"), p.get("verify_err"))
    for i, card in enumerate(w["flash"], 1):
        if card["code"] and (card["out"] is not None or card["err"]):
            expect(f"{tag} flashcard {i}", card["code"], card["inputs"], card["out"], card["err"])
    summ = w["summary"]
    for code, _meaning, result in summ["cheat"]:
        if result is None:
            continue
        env = {}
        if summ.get("setup"):
            exec(summ["setup"], env)
        try:
            got = str(eval(code, env))
        except Exception as exc:  # noqa: BLE001 - an error name is a valid expected result
            got = type(exc).__name__
        if got != result:
            PROBLEMS.append(f"{tag} summary: {code} gives {got!r}, page says {result!r}")


# --------------------------------------------------------------------------
# rendering helpers
# --------------------------------------------------------------------------
esc = html.escape

KEYWORDS = {
    "def", "return", "if", "elif", "else", "for", "while", "in", "and", "or", "not",
    "import", "as", "from", "True", "False", "None", "break", "continue", "pass",
}
BUILTINS = {
    "print", "input", "int", "float", "str", "bool", "type", "len", "round", "max",
    "min", "abs", "sum", "range", "list",
}
TOKEN = re.compile(
    r"(?P<com>#[^\n]*)"
    r"|(?P<str>[fF]?(?:\"[^\"\n]*\"|'[^'\n]*'))"
    r"|(?P<num>\b\d[\d_]*(?:\.\d+)?\b)"
    r"|(?P<word>\b[A-Za-z_]\w*\b)"
)


def hl(code):
    out, pos = [], 0
    for m in TOKEN.finditer(code):
        out.append(esc(code[pos:m.start()]))
        text = m.group(0)
        kind = m.lastgroup
        if kind == "word":
            if text in KEYWORDS:
                kind = "kw"
            elif text in BUILTINS:
                kind = "bi"
            else:
                kind = None
        if kind == "str" and text[:1] in "fF":
            # colour the {placeholders} inside f-strings
            inner = esc(text)
            inner = re.sub(r"\{[^}]*\}", lambda mm: f'<span class="ph">{mm.group(0)}</span>', inner)
            out.append(f'<span class="tk-str">{inner}</span>')
        elif kind:
            out.append(f'<span class="tk-{kind}">{esc(text)}</span>')
        else:
            out.append(esc(text))
        pos = m.end()
    out.append(esc(code[pos:]))
    return "".join(out)


def code_block(code, label="Python code"):
    return (f'<div class="code"><div class="code-lbl">{label}</div>'
            f'<pre><code>{hl(code)}</code></pre></div>')


def out_block(text, predict=False, label="Output"):
    pre = f'<pre class="out-pre">{esc(text)}</pre>'
    if predict:
        return (f'<details class="out predict"><summary>{label} · predict it first, then tap</summary>'
                f'{pre}</details>')
    return f'<div class="out"><div class="code-lbl">{label}</div>{pre}</div>'


def table(headers, rows, cls="tbl"):
    head = "".join(f"<th>{h}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl-wrap"><table class="{cls}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


# ---- tiny SVG charts for the matplotlib week -------------------------------
PALETTE = ["#d07a98", "#86679c", "#c9956b", "#5f9a7a", "#7f9cc4"]  # calm pinks / mauves


def svg_line(labels, series, title):
    w, h, l, r, t, b = 520, 260, 56, 16, 34, 34
    top = max(max(v) for v in series.values())
    top = math.ceil(top / 5000) * 5000
    xs = [l + i * (w - l - r) / (len(labels) - 1) for i in range(len(labels))]
    y = lambda v: t + (h - t - b) * (1 - v / top)  # noqa: E731
    parts = [f'<text x="{w/2}" y="20" class="ct">{esc(title)}</text>']
    for k in range(0, 5):
        v = top * k / 4
        parts.append(f'<line x1="{l}" x2="{w-r}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="grid"/>')
        parts.append(f'<text x="{l-6}" y="{y(v)+4:.1f}" class="ax" text-anchor="end">{int(v):,}</text>')
    for x, lab in zip(xs, labels):
        parts.append(f'<text x="{x:.1f}" y="{h-12}" class="ax" text-anchor="middle">{esc(lab)}</text>')
    for i, (name, vals) in enumerate(series.items()):
        c = PALETTE[i]
        pts = " ".join(f"{x:.1f},{y(v):.1f}" for x, v in zip(xs, vals))
        parts.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.5"/>')
        parts += [f'<circle cx="{x:.1f}" cy="{y(v):.1f}" r="4" fill="{c}"/>' for x, v in zip(xs, vals)]
        if len(series) > 1:
            parts.append(f'<rect x="{l+10+i*110}" y="{t-2}" width="12" height="12" fill="{c}"/>'
                         f'<text x="{l+27+i*110}" y="{t+8}" class="ax">{esc(name)}</text>')
    return f'<svg viewBox="0 0 {w} {h}" class="chart" role="img" aria-label="{esc(title)}">{"".join(parts)}</svg>'


def svg_bar(labels, values, title):
    w, h, l, r, t, b = 520, 260, 56, 16, 34, 34
    top = math.ceil(max(values) / 5000) * 5000
    y = lambda v: t + (h - t - b) * (1 - v / top)  # noqa: E731
    slot = (w - l - r) / len(labels)
    parts = [f'<text x="{w/2}" y="20" class="ct">{esc(title)}</text>']
    for k in range(0, 5):
        v = top * k / 4
        parts.append(f'<line x1="{l}" x2="{w-r}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="grid"/>')
        parts.append(f'<text x="{l-6}" y="{y(v)+4:.1f}" class="ax" text-anchor="end">{int(v):,}</text>')
    for i, (lab, v) in enumerate(zip(labels, values)):
        x = l + i * slot + slot * 0.2
        parts.append(f'<rect x="{x:.1f}" y="{y(v):.1f}" width="{slot*0.6:.1f}" height="{y(0)-y(v):.1f}" fill="{PALETTE[1]}" rx="3"/>')
        parts.append(f'<text x="{x+slot*0.3:.1f}" y="{h-12}" class="ax" text-anchor="middle">{esc(lab)}</text>')
    return f'<svg viewBox="0 0 {w} {h}" class="chart" role="img" aria-label="{esc(title)}">{"".join(parts)}</svg>'


def svg_pie(labels, values, title):
    w, h, cx, cy, rad = 520, 260, 170, 140, 100
    total = sum(values)
    parts = [f'<text x="{w/2}" y="20" class="ct">{esc(title)}</text>']
    a0 = -math.pi / 2
    for i, (lab, v) in enumerate(zip(labels, values)):
        a1 = a0 + 2 * math.pi * v / total
        large = 1 if a1 - a0 > math.pi else 0
        x0, y0 = cx + rad * math.cos(a0), cy + rad * math.sin(a0)
        x1, y1 = cx + rad * math.cos(a1), cy + rad * math.sin(a1)
        c = PALETTE[i % len(PALETTE)]
        parts.append(f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{rad},{rad} 0 {large} 1 {x1:.1f},{y1:.1f} Z" fill="{c}" stroke="#fffbfc" stroke-width="2"/>')
        mid = (a0 + a1) / 2
        parts.append(f'<text x="{cx+rad*0.62*math.cos(mid):.1f}" y="{cy+rad*0.62*math.sin(mid)+4:.1f}" class="pl" text-anchor="middle">{100*v/total:.1f}%</text>')
        parts.append(f'<rect x="320" y="{70+i*26}" width="14" height="14" fill="{c}"/>'
                     f'<text x="342" y="{82+i*26}" class="ax">{esc(lab)} ({v:,})</text>')
        a0 = a1
    return f'<svg viewBox="0 0 {w} {h}" class="chart" role="img" aria-label="{esc(title)}">{"".join(parts)}</svg>'


CHARTS = {"line": svg_line, "bar": svg_bar, "pie": svg_pie}

# --------------------------------------------------------------------------
# page shell
# --------------------------------------------------------------------------
FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700;9..144,900"
         "&family=Spectral:ital,wght@0,400;0,500;0,600;0,700;1,400&family=JetBrains+Mono:wght@400;600"
         "&family=El+Messiri:wght@500;600&display=swap")


def shell(title, body, desc, base="../", meta="Rues Space · Application Development · Python for Accountants"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="{base}style.css">
</head>
<body>
{body}
<footer class="site-footer">
  <div class="footer-divider"></div>
  <div class="arabic-dua" lang="ar">لا تَنْسَوْنَا مِنْ صَالِحِ دُعَائِكُمْ</div>
  <div class="credits">Designed &amp; Crafted by <span class="author-name">lumidren</span></div>
  <div class="footer-meta">{meta}</div>
</footer>
<script src="{base}study.js"></script>
</body>
</html>
"""


KIND_LABEL = {
    "predict": "Predict the output",
    "trace": "Trace it by hand",
    "write": "Write the code",
    "fix": "Find the bug",
    "explain": "Explain in words",
    "calc": "Work it out",
}


def week_file(n):
    return f"week-{n:02d}.html"


def deck_cards(weeks):
    """Flashcards as JSON-ready dicts (code pre-highlighted, outputs checked)."""
    cards = []
    for w in weeks:
        for i, cd in enumerate(w["flash"], 1):
            typed = ""
            if cd["inputs"]:
                typed = "User types: " + ", ".join(str(x) for x in cd["inputs"])
            out = cd["out"]
            if cd["err"]:
                out = f"Python stops with a {cd['err']}"
            cards.append({"id": f"{w['n']}-{i}", "w": w["n"], "f": cd["f"], "b": cd["b"],
                          "code": hl(cd["code"]) if cd["code"] else "", "typed": typed,
                          "out": out or "", "err": bool(cd["err"])})
    return cards


def deck_html(deck_id, weeks, filter_chips=False):
    data = json.dumps(deck_cards(weeks), ensure_ascii=False).replace("</", "<\\/")
    chips = ""
    if filter_chips:
        chips = ('<div class="deck-filter" role="group" aria-label="Weeks in the deck"><span>Weeks</span>'
                 + "".join(f'<button class="chip on" data-week="{w["n"]}" aria-pressed="true">{w["n"]}</button>' for w in weeks)
                 + '<button class="chip all" data-week="all">All</button></div>')
    return f"""<div class="deck" data-deck="{deck_id}">
  {chips}
  <div class="deck-top">
    <span>Card <b class="d-pos">1</b> / <b class="d-len">0</b> · <span class="d-known-wrap">✓ <b class="d-known">0</b> known</span></span>
    <span class="deck-tools"><button class="ghost-btn d-shuffle">Shuffle</button><button class="ghost-btn d-missed" aria-pressed="false">Only unknown</button><button class="ghost-btn d-reset">Reset</button></span>
  </div>
  <div class="fc" tabindex="0" role="button" aria-label="Flashcard: press to flip">
    <div class="fc-inner"><div class="fc-face fc-front"></div><div class="fc-face fc-back"></div></div>
  </div>
  <div class="deck-done card" hidden><b>You know every card in this deck.</b> <button class="btn d-restart">Start over</button></div>
  <div class="deck-nav"><button class="pill d-prev">← Prev</button><button class="btn d-flip">Flip</button><button class="pill d-next">Next →</button></div>
  <div class="deck-judge" hidden><button class="btn ghost d-again">↺ Still learning</button><button class="btn good d-got">✓ Got it</button></div>
  <p class="deck-keys">Tap the card or press <kbd>Space</kbd> to flip · <kbd>←</kbd> <kbd>→</kbd> to move · progress is saved on this device</p>
</div>
<script type="application/json" id="{deck_id}">{data}</script>"""


def summary_body(w):
    """The revision summary of one week: key points + code to remember."""
    s = w["summary"]
    points = "".join(f"<li>{p}</li>" for p in s["points"])
    def result_cell(result):
        return f'<code class="r">{esc(result)}</code>' if result is not None else "–"

    rows = "".join(
        f'<tr><td><code class="c">{esc(code)}</code></td><td>{meaning}</td><td>{result_cell(result)}</td></tr>'
        for code, meaning, result in s["cheat"])
    setup = code_block(s["setup"], "Using these functions") if s.get("setup") else ""
    return (f'<div class="sum-cols"><div><div class="sum-lbl">In one minute</div><ul class="sum-points">{points}</ul></div>'
            f'<div><div class="sum-lbl">Code to remember</div>{setup}'
            f'<div class="tbl-wrap"><table class="tbl cheat"><thead><tr><th>Code</th><th>What it does</th><th>Result</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></div></div>')


def render_week(w, prev_w, next_w):
    n = w["n"]
    nav_prev = (f'<a class="pill" href="{week_file(prev_w["n"])}">← Week {prev_w["n"]}</a>'
                if prev_w else '<span></span>')
    nav_next = (f'<a class="pill" href="{week_file(next_w["n"])}">Week {next_w["n"]} →</a>'
                if next_w else '<span></span>')
    topnav = (f'<nav class="topnav"><a class="pill home" href="index.html">All weeks</a>'
              f'<div class="pn">{nav_prev}{nav_next}</div></nav>')

    head = f"""
<header class="site">
  <div class="eyebrow">Week {n} · Python Lecture {w['lecture']} · Slides {w['slides']}</div>
  <h1>{w['title']}</h1>
  <div class="sub">{w['tagline']}</div>
  <div class="rule"></div>
</header>
<div class="friend card">
  <div class="friend-lbl">If you only remember one thing</div>
  <p>{w['big_idea']}</p>
</div>
<div class="jump">
  <a href="#explain">① Explanation</a><a href="#questions">② Questions <b>{len(w['quiz'])}</b></a><a href="#paper">③ Try it on paper <b>{len(w['paper'])}</b></a><a href="#summary">④ Summary</a><a href="#flashcards">⑤ Flashcards <b>{len(w['flash'])}</b></a>
</div>"""

    # ① explanation
    secs = []
    for i, s in enumerate(w["sections"], 1):
        parts = [f'<h3><span class="num">{i}</span>{s["h"]}</h3>']
        if s.get("analogy"):
            parts.append(f'<p class="analogy"><span>Think of it like</span>{s["analogy"]}</p>')
        parts.append(s["body"])
        if s.get("table"):
            parts.append(table(*s["table"]))
        if s.get("code"):
            pair = [code_block(s["code"])]
            if s.get("inputs"):
                pair.append(f'<div class="typed">User types: {", ".join(f"<kbd>{esc(str(x))}</kbd>" for x in s["inputs"])}</div>')
            if s.get("err"):
                pair.append(out_block(s.get("out") or s["err"], s.get("predict", False)))
            elif s.get("out") is not None:
                pair.append(out_block(s["out"], s.get("predict", False)))
            parts.append(f'<div class="pair">{"".join(pair)}</div>')
        if s.get("chart"):
            kind, *args = s["chart"]
            parts.append(f'<div class="chart-box"><div class="code-lbl">What you will see</div>{CHARTS[kind](*args)}</div>')
        if s.get("say"):
            parts.append(f'<p class="say"><span>Say it like this</span>“{s["say"]}”</p>')
        secs.append(f'<article class="card sec">{"".join(parts)}</article>')

    traps = "".join(f"<li>{t}</li>" for t in w["traps"])
    explain = f"""
<section id="explain">
  <h2 class="part"><span>①</span> Explanation</h2>
  {''.join(secs)}
  <div class="card traps"><h3>Traps that catch almost everyone</h3><ul>{traps}</ul></div>
</section>"""

    # ② questions
    qs = []
    for i, q in enumerate(w["quiz"], 1):
        code = code_block(q["code"], "Code") if q.get("code") else ""
        opts = "".join(
            f'<button class="opt" data-ok="{1 if j == q["a"] else 0}"><b>{"ABCD"[j]}</b><span>{esc(o) if q.get("code_opts") else o}</span></button>'
            for j, o in enumerate(q["opts"]))
        qs.append(f"""<div class="q card" data-q="{i}">
  <div class="q-head"><span class="qn">Q{i}</span><div class="q-text">{q['q']}</div></div>
  {code}
  <div class="opts{' mono' if q.get('code_opts') else ''}">{opts}</div>
  <div class="why" hidden><b class="verdict"></b> {q['why']}</div>
</div>""")
    questions = f"""
<section id="questions">
  <h2 class="part"><span>②</span> Questions</h2>
  <div class="scorebar card"><span>Pick an answer and you'll see right away if it's correct, and why.</span>
    <span class="score"><b id="score">0</b> / <b id="answered">0</b> correct · {len(w['quiz'])} questions</span>
    <button class="ghost-btn" id="resetQuiz">Reset</button></div>
  {''.join(qs)}
</section>"""

    # ③ paper
    ps = []
    for i, p in enumerate(w["paper"], 1):
        code = code_block(p["code"], "On paper · don't run it") if p.get("code") else ""
        typed = (f'<div class="typed">Pretend the user types: {", ".join(f"<kbd>{esc(str(x))}</kbd>" for x in p["inputs"])}</div>'
                 if p.get("inputs") else "")
        ans = []
        if p.get("answer"):
            ans.append(f"<div>{p['answer']}</div>")
        if p.get("answer_table"):
            ans.append(table(*p["answer_table"], cls="tbl trace"))
        if p.get("solution"):
            ans.append(code_block(p["solution"], "One good answer"))
        if p.get("answer_out") is not None:
            label = "Python prints" if p["kind"] in ("predict", "trace") else "The fixed / model code prints"
            ans.append(out_block(p["answer_out"], label=label))
        if p.get("solution_out") is not None:
            ans.append(out_block(p["solution_out"], label="The fixed code prints"))
        if p.get("answer_chart"):
            kind, *args = p["answer_chart"]
            ans.append(f'<div class="chart-box">{CHARTS[kind](*args)}</div>')
        lines = '<div class="ruled">' + '<i></i>' * p.get("lines", 4) + "</div>"
        ps.append(f"""<div class="ptask card">
  <div class="p-head"><span class="qn">{i}</span><span class="kind k-{p['kind']}">{KIND_LABEL[p['kind']]}</span></div>
  <div class="p-text">{p['q']}</div>
  {code}{typed}
  {lines}
  <details class="answer"><summary>Check your answer</summary><div class="answer-body">{''.join(ans)}</div></details>
</div>""")
    paper = f"""
<section id="paper">
  <h2 class="part"><span>③</span> Try it yourself on paper</h2>
  <div class="card paper-intro">
    <p>Grab a pen and a sheet of paper. <b>Don't run anything.</b> Work each one out by hand, write your answer, and only then open <i>Check your answer</i>. In the exam you won't have a computer to run the code for you, so this is the skill that counts.</p>
    <div class="print-row"><button class="btn" data-print="sheet">🖨 Print worksheet (no answers)</button><button class="btn ghost" data-print="key">Print answer key</button></div>
  </div>
  {''.join(ps)}
</section>"""

    summary = f"""
<section id="summary">
  <h2 class="part"><span>④</span> Summary</h2>
  <div class="card summary">
    <p class="sum-intro">Everything from this week on one card. Read it the night before, or cover the <i>Result</i> column and test yourself.</p>
    {summary_body(w)}
    <a class="sum-all" href="summary.html#week-{n}">All weeks' summaries on one page →</a>
  </div>
</section>"""

    flash = f"""
<section id="flashcards">
  <h2 class="part"><span>⑤</span> Flashcards</h2>
  {deck_html(f"deck-{n}", [w])}
  <a class="sum-all" href="flashcards.html">Mix flashcards from every week →</a>
</section>"""

    bottom = f'<nav class="topnav bottom"><a class="pill home" href="index.html">All weeks</a><div class="pn">{nav_prev}{nav_next}</div></nav>'
    body = f'<div class="wrap">{topnav}{head}{explain}{questions}{paper}{summary}{flash}{bottom}</div>'
    return shell(f"Week {n}: {strip_tags(w['title'])} | Rues Space", body,
                 f"Week {n} of Python for Accountants explained simply, with questions and on-paper practice.")


def strip_tags(s):
    """Plain text for <title>: drop tags and entities (shell() escapes it again)."""
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def render_index():
    cards = []
    for w in WEEKS:
        chips = "".join(f"<span>{c}</span>" for c in w["chips"])
        cards.append(f"""<a class="wk card" href="{week_file(w['n'])}">
  <div class="wk-n"><small>Week</small>{w['n']}</div>
  <div class="wk-body"><div class="wk-meta">Lecture {w['lecture']} · slides {w['slides']}</div>
  <h3>{w['title']}</h3><div class="chips">{chips}</div>
  <div class="wk-count">{len(w['sections'])} explanations · {len(w['quiz'])} questions · {len(w['paper'])} on paper · {len(w['flash'])} flashcards</div></div>
</a>""")
    first = [c for w, c in zip(WEEKS, cards) if w["n"] <= 11]
    later = [c for w, c in zip(WEEKS, cards) if w["n"] > 11]
    total_q = sum(len(w["quiz"]) for w in WEEKS)
    total_p = sum(len(w["paper"]) for w in WEEKS)
    total_f = sum(len(w["flash"]) for w in WEEKS)
    body = f"""<div class="wrap">
<nav class="topnav"><a class="pill home" href="../index.html">← Rues Space</a><a class="pill" href="flashcards.html">🃏 Flashcards</a></nav>
<header class="site">
  <div class="eyebrow">Rues Space · Application Development · Weeks 5–15</div>
  <h1>Python for Accountants</h1>
  <div class="sub">Every week explained the way you'd explain it to a friend, then questions, then a try on paper</div>
  <div class="rule"></div>
</header>
<div class="card how">
  <h2>How each week works</h2>
  <ol>
    <li><b>① Explanation:</b> the idea in plain words, an everyday comparison, the code and what it prints.</li>
    <li><b>② Questions:</b> multiple choice that marks itself and tells you why. {total_q} in total.</li>
    <li><b>③ Try it on paper:</b> predict outputs, trace variables, write small programs by hand. Print the worksheet if you like. {total_p} in total.</li>
    <li><b>④ Summary:</b> the whole week on one card (key points plus the code to remember) for quick revision.</li>
    <li><b>⑤ Flashcards:</b> flip, then mark “Got it” or “Still learning” and drill only the ones you don't know yet. {total_f} in total.</li>
  </ol>
  <p class="note">Every code example and output on these pages was run through Python, so what you see is exactly what Python prints. The weekly graded assignments aren't solved here. The practice uses different numbers and problems so you still do your own work.</p>
</div>
<a class="card revise" href="summary.html">
  <span class="rv-icon" aria-hidden="true">📝</span>
  <span><b>Revision sheet: every week's summary on one page</b>
  <small>Quick to read the night before, and you can print it.</small></span>
</a>
<a class="card revise fc-link" href="flashcards.html">
  <span class="rv-icon" aria-hidden="true">🃏</span>
  <span><b>All flashcards: pick any weeks and drill them together</b>
  <small>{total_f} cards, shuffle them, and keep only the ones you don't know yet.</small></span>
</a>
<h2 class="part"><span>Slides 1–93</span> Weeks 5–11</h2>
<div class="weeks">{''.join(first)}</div>
<h2 class="part"><span>Slides 94–143</span> Weeks 12–15</h2>
<div class="weeks">{''.join(later)}</div>
</div>"""
    return shell("Python for Accountants | Rues Space", body,
                 "Week-by-week explanations, self-marking questions and on-paper practice for Python for Accountants.")


def render_summary_page():
    toc = "".join(f'<a href="#week-{w["n"]}">{w["n"]}</a>' for w in WEEKS)
    blocks = []
    for w in WEEKS:
        blocks.append(f"""<section class="card summary sum-week" id="week-{w['n']}">
  <div class="sum-head"><span class="wk-n sm"><small>Week</small>{w['n']}</span>
  <div><div class="wk-meta">Lecture {w['lecture']} · slides {w['slides']}</div><h2>{w['title']}</h2>
  <p class="sum-big">{w['big_idea']}</p></div></div>
  {summary_body(w)}
  <a class="sum-all" href="{week_file(w['n'])}">Open Week {w['n']}: explanation, questions, on paper →</a>
</section>""")
    body = f"""<div class="wrap">
<nav class="topnav"><a class="pill home" href="index.html">← All weeks</a><button class="pill" onclick="window.print()">🖨 Print</button></nav>
<header class="site">
  <div class="eyebrow">Python for Accountants · Weeks 5–15</div>
  <h1>Revision Sheet</h1>
  <div class="sub">Every week summed up: the one big idea, the key points, and the code to remember</div>
  <div class="rule"></div>
</header>
<nav class="sum-toc" aria-label="Jump to week"><span>Week</span>{toc}</nav>
<p class="sum-tip">Tip: cover the <b>Result</b> column with your hand and say each answer before you look.</p>
{''.join(blocks)}
</div>"""
    return shell("Revision Sheet · Python for Accountants | Rues Space", body,
                 "Every week of Python for Accountants summed up on one page for quick revision.")


def render_flash_page():
    total = sum(len(w["flash"]) for w in WEEKS)
    body = f"""<div class="wrap">
<nav class="topnav"><a class="pill home" href="index.html">← All weeks</a><a class="pill" href="summary.html">Revision sheet</a></nav>
<header class="site">
  <div class="eyebrow">Python for Accountants · Weeks 5–15</div>
  <h1>Flashcards</h1>
  <div class="sub">{total} cards. Choose the weeks, flip, and keep drilling the ones you don't know yet</div>
  <div class="rule"></div>
</header>
{deck_html("deck-all", WEEKS, filter_chips=True)}
</div>"""
    return shell("Flashcards · Python for Accountants | Rues Space", body,
                 "Flashcards for every week of Python for Accountants, with shuffle and spaced drilling.")


# Rues Space home: one block per section. Add a dict here to add a section.
SECTIONS = [
    dict(id="application-development", name="Application Development",
         blurb="Learning to build small accounting tools with code, from the very first line.",
         courses=[dict(title="Python for Accountants", dir=SECTION_DIR, weeks=WEEKS,
                       meta="Weeks 5–15 · 11 lectures",
                       about="Every week explained like you'd explain it to a friend, then questions, "
                             "practice on paper, a summary and flashcards.")]),
]


def render_home():
    nav = "".join(f'<a href="#{s["id"]}">{s["name"]}</a>' for s in SECTIONS)
    blocks = []
    for k, s in enumerate(SECTIONS, 1):
        courses = []
        for c in s["courses"]:
            ws = c["weeks"]
            d = c["dir"]
            chips = "".join(f'<a href="{d}/{week_file(w["n"])}" title="{esc(strip_tags(w["title"]))}">{w["n"]}</a>' for w in ws)
            stats = [(sum(len(w["sections"]) for w in ws), "explanations"), (sum(len(w["quiz"]) for w in ws), "questions"),
                     (sum(len(w["paper"]) for w in ws), "on paper"), (sum(len(w["flash"]) for w in ws), "flashcards")]
            stat_html = "".join(f"<div><b>{v}</b><span>{lbl}</span></div>" for v, lbl in stats)
            courses.append(f"""<article class="course card">
  <div class="course-head"><span class="course-icon" aria-hidden="true">🐍</span>
    <div><div class="wk-meta">{c['meta']}</div><h3><a href="{d}/index.html">{c['title']}</a></h3></div></div>
  <p>{c['about']}</p>
  <div class="stats">{stat_html}</div>
  <div class="course-weeks"><span>Jump to week</span>{chips}</div>
  <div class="course-actions">
    <a class="btn" href="{d}/index.html">Open the course</a>
    <a class="btn ghost" href="{d}/summary.html">📝 Revision sheet</a>
    <a class="btn ghost" href="{d}/flashcards.html">🃏 Flashcards</a>
  </div>
</article>""")
        blocks.append(f"""<section class="space-section" id="{s['id']}">
  <div class="section-head"><span class="section-num">Section {k:02d}</span><h2>{s['name']}</h2><p>{s['blurb']}</p></div>
  {''.join(courses)}
</section>""")
    body = f"""<div class="wrap">
<header class="site home-hero">
  <div class="eyebrow">Study space</div>
  <h1>Rues Space</h1>
  <div class="sub">Calm, simple study notes. One section per subject: read, practise, revise.</div>
  <div class="rule"></div>
</header>
<nav class="section-nav" aria-label="Sections"><span>Sections</span>{nav}</nav>
{''.join(blocks)}
</div>"""
    return shell("Rues Space", body, "Rues Space: calm study notes, practice and flashcards, one section per subject.",
                 base="", meta="Rues Space · study notes, practice &amp; flashcards")


def main():
    for w in WEEKS:
        check_week(w)
    if PROBLEMS:
        print(f"{len(PROBLEMS)} problem(s):\n")
        print("\n\n".join(PROBLEMS))
        sys.exit(1)
    snippets = sum(1 for w in WEEKS for s in w["sections"] if s.get("code") and s.get("run", True))
    snippets += sum(1 for w in WEEKS for q in w["quiz"] if q.get("check"))
    snippets += sum(1 for w in WEEKS for p in w["paper"] if (p.get("code") or p.get("solution")) and p.get("run") is not False)
    print(f"checked {len(WEEKS)} weeks, {snippets} runnable snippets: all outputs match")
    if "--check" in sys.argv:
        return
    COURSE.mkdir(parents=True, exist_ok=True)
    for i, w in enumerate(WEEKS):
        prev_w = WEEKS[i - 1] if i else None
        next_w = WEEKS[i + 1] if i + 1 < len(WEEKS) else None
        (COURSE / week_file(w["n"])).write_text(render_week(w, prev_w, next_w), encoding="utf-8")
    (COURSE / "index.html").write_text(render_index(), encoding="utf-8")
    (COURSE / "summary.html").write_text(render_summary_page(), encoding="utf-8")
    (COURSE / "flashcards.html").write_text(render_flash_page(), encoding="utf-8")
    (OUT / "index.html").write_text(render_home(), encoding="utf-8")
    flash_checked = sum(1 for w in WEEKS for c in w["flash"] if c["code"] and (c["out"] is not None or c["err"]))
    print(f"flashcards: {sum(len(w['flash']) for w in WEEKS)} cards, {flash_checked} code answers checked")
    cheats = sum(1 for w in WEEKS for c in w["summary"]["cheat"] if c[2] is not None)
    print(f"summary results checked: {cheats}")
    print(f"wrote Rues Space home + {len(WEEKS) + 3} pages in {SECTION_DIR}/")

if __name__ == "__main__":
    main()
