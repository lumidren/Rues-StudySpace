"""Build Rues Space from the question bank. Standard library only.

    python tools/question_bank/build.py          check the bank, then write the pages
    python tools/question_bank/build.py --check  check only
"""
import html
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent
sys.path.insert(0, str(HERE))

from cases import CASES  # noqa: E402
from corrections import CORRECTIONS  # noqa: E402

COURSE = "Entrepreneurship & Innovation"
DIR = "entrepreneurship"
ICONS = {1: "📣", 2: "💰", 3: "📋"}
TOPICS = json.loads((HERE / "bank.json").read_text(encoding="utf-8"))
FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700;9..144,900"
         "&family=Spectral:ital,wght@0,400;0,500;0,600;0,700;1,400&family=El+Messiri:wght@500;600&display=swap")

# Runs before the page is drawn, so night mode never flashes white.
THEME_JS = ("(function(){var t;try{t=localStorage.getItem('rues-theme')}catch(e){}"
            "document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')})()")
NIGHT = '<button type="button" class="night" aria-label="Night mode" title="Night mode"></button>'

N_TF = sum(len(t["tf"]) for t in TOPICS)
N_MCQ = sum(len(t["mcq"]) for t in TOPICS)


def esc(s):
    return html.escape(s, quote=True)


def check():
    problems = []
    false_ids = set()
    for t in TOPICS:
        for i, x in enumerate(t["tf"], 1):
            if x["a"] not in ("T", "F"):
                problems.append(f"topic {t['n']} statement {i}: answer is {x['a']!r}")
            if x["a"] == "F":
                false_ids.add((t["n"], i))
        for i, x in enumerate(t["mcq"], 1):
            if len(x["o"]) != 4 or len(set(x["o"])) != 4 or not all(x["o"]):
                problems.append(f"topic {t['n']} question {i}: needs 4 different options")
            if x["a"] not in list("ABCD"):
                problems.append(f"topic {t['n']} question {i}: answer is {x['a']!r}")
    for key in sorted(false_ids ^ set(CORRECTIONS)):
        problems.append(f"topic {key[0]} statement {key[1]}: a correction must exist only for False statements")
    return problems


def shell(title, body, desc, base="../", meta=f"Rues Space · {COURSE}"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{esc(FONTS)}" rel="stylesheet">
<script>{THEME_JS}</script>
<link rel="stylesheet" href="{base}style.css">
</head>
<body>
{body}
<footer class="site-footer">
  <div class="footer-divider"></div>
  <div class="arabic-dua" lang="ar">لا تَنْسَوْنَا مِنْ صَالِحِ دُعَائِكُمْ</div>
  <div class="credits">Designed &amp; Crafted by <span class="author-name">lumidren</span></div>
  <div class="footer-meta">{esc(meta)}</div>
</footer>
<script src="{base}study.js"></script>
</body>
</html>
"""


def header(eyebrow, title, sub):
    return f"""<header class="site">
  <div class="eyebrow">{esc(eyebrow)}</div>
  <h1>{esc(title)}</h1>
  <div class="sub">{esc(sub)}</div>
  <div class="rule"></div>
</header>"""


def topnav(right=""):
    return f'<nav class="topnav"><a class="pill" href="../index.html">← Home</a><div class="pn">{right}{NIGHT}</div></nav>'


def questions_of(t):
    """Every question of a topic in one shape, shared by the topic page and the mock exam."""
    out = []
    for i, x in enumerate(t["tf"], 1):
        why = CORRECTIONS.get((t["n"], i), "The statement is true.")
        out.append(dict(id=f"{t['n']}t{i}", t=t["n"], k="tf", n=i, q=x["q"], o=["True", "False"],
                        a=0 if x["a"] == "T" else 1, w=why))
    for i, x in enumerate(t["mcq"], 1):
        a = "ABCD".index(x["a"])
        out.append(dict(id=f"{t['n']}m{i}", t=t["n"], k="mcq", n=i, q=x["q"], o=x["o"], a=a, w=f"{x['a']}. {x['o'][a]}"))
    return out


def question_card(q):
    tf = q["k"] == "tf"
    opts = "".join(
        f'<button type="button" class="opt" data-i="{i}">{"" if tf else f"<b>{chr(65 + i)}</b>"}<span>{esc(o)}</span></button>'
        for i, o in enumerate(q["o"]))
    return f"""<article class="card q {q['k']}" data-id="{q['id']}" data-a="{q['a']}">
  <div class="q-head"><span class="qn">{q['n']}</span><p class="q-text" id="q{q['id']}">{esc(q['q'])}</p></div>
  <div class="opts" role="group" aria-labelledby="q{q['id']}">{opts}</div>
  <div class="why" role="status" hidden><b class="verdict"></b> {esc(q['w'])}</div>
</article>"""


def render_topic(t):
    qs = questions_of(t)
    tf = "".join(question_card(q) for q in qs if q["k"] == "tf")
    mcq = "".join(question_card(q) for q in qs if q["k"] == "mcq")
    prev_t = next((x for x in TOPICS if x["n"] == t["n"] - 1), None)
    next_t = next((x for x in TOPICS if x["n"] == t["n"] + 1), None)
    links = ""
    if prev_t:
        links += f'<a class="pill" href="topic-{prev_t["n"]}.html">← Topic {prev_t["n"]}</a>'
    links += (f'<a class="pill" href="topic-{next_t["n"]}.html">Topic {next_t["n"]} →</a>' if next_t
              else '<a class="pill" href="case-studies.html">Case studies →</a>')
    body = f"""<div class="wrap" id="topic">
{topnav(links)}
{header(f"{COURSE} · Topic {t['n']}", t['title'], "Tap an answer and it marks itself. Your progress is saved on this device.")}
<div class="jump"><a href="#true-false">True or False <b>{len(t['tf'])}</b></a><a href="#mcq">Multiple choice <b>{len(t['mcq'])}</b></a></div>
<div class="scorebar card">
  <div class="score"><b id="right">0</b> correct · <b id="answered">0</b> of {len(qs)} answered</div>
  <div class="tools"><button type="button" class="ghost-btn" id="retry" hidden></button><button type="button" class="ghost-btn" id="showAll" hidden>Show all</button><button type="button" class="ghost-btn" id="reset">Start again</button></div>
  <div class="bar" aria-hidden="true"><i id="bar"></i></div>
</div>
<section id="true-false"><h2 class="part">True or False</h2>
{tf}
</section>
<section id="mcq"><h2 class="part">Multiple choice</h2>
{mcq}
</section>
<nav class="topnav bottom"><a class="pill" href="mock-exam.html">Try a mock exam</a><div class="pn">{links}</div></nav>
</div>"""
    return shell(f"Topic {t['n']}: {t['title']} | Rues Space", body,
                 f"{t['title']}: {len(t['tf'])} true/false and {len(t['mcq'])} multiple choice questions that mark themselves.")


def render_exam():
    data = json.dumps([q for t in TOPICS for q in questions_of(t)], ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    chips = "".join(f'<button type="button" class="chip on" data-topic="{t["n"]}" aria-pressed="true">{t["n"]}. {esc(t["title"])}</button>'
                    for t in TOPICS)
    kinds = "".join(f'<button type="button" class="chip{" on" if k == "all" else ""}" data-kind="{k}" aria-pressed="{str(k == "all").lower()}">{lbl}</button>'
                    for k, lbl in [("all", "Mixed"), ("tf", "True / False"), ("mcq", "Multiple choice")])
    sizes = "".join(f'<button type="button" class="chip{" on" if n == 40 else ""}" data-size="{n}" aria-pressed="{str(n == 40).lower()}">{n}</button>'
                    for n in (20, 40, 60, 100))
    body = f"""<div class="wrap" id="exam">
{topnav('<a class="pill" href="case-studies.html">Case studies →</a>')}
{header(COURSE, "Mock exam", "Random questions from the bank. Nothing is marked until you hand it in.")}
<section class="card" id="setup">
  <fieldset class="pick"><legend>Topics</legend>{chips}</fieldset>
  <fieldset class="pick"><legend>Type</legend>{kinds}</fieldset>
  <fieldset class="pick"><legend>How many questions</legend>{sizes}</fieldset>
  <button type="button" class="btn" id="start">Start the exam</button>
</section>
<section class="card result" id="result" tabindex="-1" hidden></section>
<div class="scorebar card" id="examBar" hidden><div class="score"><b id="examAnswered">0</b> of <b id="examTotal">0</b> answered</div><div class="bar" aria-hidden="true"><i id="bar"></i></div></div>
<div id="paper"></div>
<div class="hand-in" id="handIn" hidden><p id="handNote" role="status"></p><button type="button" class="btn" id="submit">Hand it in</button></div>
</div>
<script type="application/json" id="bank">{data}</script>"""
    return shell("Mock exam | Rues Space", body, f"Random mock exams from {N_TF + N_MCQ} entrepreneurship questions.")


def groups(items):
    return "".join(f"<h4>{esc(h)}</h4><ul>{''.join(f'<li>{esc(p)}</li>' for p in pts)}</ul>" for h, pts in items)


def render_cases():
    cards = []
    for n, c in enumerate(CASES, 1):
        title, listing = c["listing"]
        answers = [f"<h3>{esc(title)}</h3>{groups(listing)}",
                   f'<p class="best"><span>Best choices</span>{esc(c["best"])}</p>{groups(c["why"])}']
        tasks = "".join(f"""<div class="task">
    <p class="q-text"><b>{k}.</b> <span id="c{n}q{k}">{esc(task)}</span></p>
    <textarea rows="4" data-note="c{n}q{k}" aria-labelledby="c{n}q{k}" placeholder="Write your answer first…"></textarea>
    <details class="answer"><summary>Suggested answer</summary><div class="answer-body">{ans}</div></details>
  </div>""" for k, (task, ans) in enumerate(zip(c["tasks"], answers), 1))
        cards.append(f"""<article class="card case" id="case-{n}">
  <div class="course-head"><span class="course-icon" aria-hidden="true">{c['icon']}</span><div><div class="wk-meta">Case study {n} · {esc(c['topic'])}</div><h2>{esc(c['title'])}</h2></div></div>
  <p class="scenario">{esc(c['scenario'])}</p>
  {tasks}
</article>""")
    jump = "".join(f'<a href="#case-{n}">Case {n}</a>' for n in range(1, len(CASES) + 1))
    body = f"""<div class="wrap" id="cases">
{topnav('<a class="pill" href="topic-3.html">← Topic 3</a><a class="pill" href="mock-exam.html">Mock exam →</a>')}
{header(COURSE, "Case studies", "Write your own answer, then open the suggested one. What you type stays on this device.")}
<div class="jump">{jump}</div>
{''.join(cards)}
</div>"""
    return shell("Case studies | Rues Space", body, f"{len(CASES)} entrepreneurship case studies with suggested answers.")


def render_home():
    rows = "".join(f"""<a class="card wk" href="{DIR}/topic-{t['n']}.html">
    <span class="wk-n"><small>Topic</small>{t['n']}</span>
    <span class="wk-body"><span class="wk-title">{ICONS[t['n']]} {esc(t['title'])}</span><span class="wk-count">{len(t['tf'])} true/false · {len(t['mcq'])} multiple choice</span><span class="wk-progress" data-progress="{t['n']}" data-total="{len(t['tf']) + len(t['mcq'])}"></span></span>
  </a>""" for t in TOPICS)
    stats = "".join(f"<div><b>{v}</b><span>{lbl}</span></div>"
                    for v, lbl in [(len(TOPICS), "topics"), (N_TF, "true / false"), (N_MCQ, "multiple choice"), (len(CASES), "case studies")])
    body = f"""<div class="wrap">
<div class="home-top">{NIGHT}</div>
<header class="site home-hero">
  <div class="eyebrow">Study space</div>
  <h1>Rues Space</h1>
  <div class="sub">A calm place to practise before the final.</div>
  <div class="rule"></div>
</header>
<section class="space-section" id="{DIR}">
  <div class="section-head"><span class="section-num">Final test bank</span><h2>{esc(COURSE)}</h2><p>Every question in the bank, marked as you go.</p></div>
  <div class="stats">{stats}</div>
  <div class="weeks">{rows}</div>
  <div class="course-actions">
    <a class="btn" href="{DIR}/mock-exam.html">Take a mock exam</a>
    <a class="btn ghost" href="{DIR}/case-studies.html">Case studies</a>
  </div>
</section>
</div>"""
    return shell("Rues Space", body, f"Rues Space: {N_TF + N_MCQ} self-marking {COURSE} questions, mock exams and case studies.", base="")


def main():
    problems = check()
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print(f"checked {N_TF} true/false, {N_MCQ} multiple choice, {len(CASES)} case studies")
    if "--check" in sys.argv:
        return
    course = OUT / DIR
    course.mkdir(exist_ok=True)
    pages = {course / f"topic-{t['n']}.html": render_topic(t) for t in TOPICS}
    pages[course / "mock-exam.html"] = render_exam()
    pages[course / "case-studies.html"] = render_cases()
    pages[OUT / "index.html"] = render_home()
    for path, text in pages.items():
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {len(pages)} pages")


if __name__ == "__main__":
    main()
