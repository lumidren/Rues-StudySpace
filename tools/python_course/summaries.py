"""One-minute revision summary for every week.

points: the key facts, in plain words.
cheat:  (code, what it does, result). When the result isn't None, the build
        evaluates the code and checks that it really gives that result (an
        error name such as "TypeError" means the code must raise that error).
setup:  optional code run before the cheat lines, and shown above them.
"""

SUMMARIES = {
    5: dict(
        points=[
            "An <b>algorithm</b> is a recipe: ordered steps that solve a problem. <b>Pseudocode</b> is that recipe in plain English. Plan first, then code.",
            "<code>print()</code> shows things on the screen. It's all lowercase, and each print starts a new line.",
            "<b>Quotes mean text</b>, shown exactly as written. <b>No quotes</b> means Python calculates it.",
            "Commas inside print separate items and add one space between them.",
            "<code>#</code> starts a comment: a note for humans that Python ignores.",
            "Write code in Jupyter or Colab (<kbd>Shift</kbd> + <kbd>Enter</kbd> runs a cell) or in a <code>.py</code> file.",
            "Common errors: <code>Print</code> → NameError · <code>print(Hello)</code> → NameError · a missing comma → SyntaxError.",
        ],
        cheat=[
            ('5 + 9', "no quotes: calculated", "14"),
            ('"5 + 9"', "quotes: text, shown as typed", "5 + 9"),
            ('print("Total:", 500)', "shows Total: 500 (comma adds a space)", None),
            ('# note', "comment: ignored", None),
        ],
    ),
    6: dict(
        points=[
            "A <b>variable</b> is a labelled box. <code>=</code> means <b>store the right side in the box on the left</b>; it doesn't mean equals.",
            "Four types: <b>int</b> (whole number), <b>float</b> (decimal point), <b>str</b> (in quotes), <b>bool</b> (True / False).",
            "<code>type(x)</code> shows the type. <code>int()</code>, <code>float()</code> and <code>str()</code> convert. <code>int()</code> <b>chops</b> decimals and doesn't round.",
            "Names: letters, digits and <code>_</code>. No digit at the start, no spaces, no dashes, no keywords. <b>Case matters.</b>",
            "<code>cash = cash + 500</code>: the right side is worked out first, then stored. It's like posting to an account.",
            "Python reads top to bottom, so using a variable before creating it gives a <b>NameError</b>.",
        ],
        cheat=[
            ('type(45.5)', "check the type", "<class 'float'>"),
            ('type("500")', "quotes make it text", "<class 'str'>"),
            ('int(9.99)', "chops the decimals", "9"),
            ('float(7)', "to a decimal", "7.0"),
            ('10 + 5', "what x = x + 5 stores when x is 10", "15"),
        ],
    ),
    7: dict(
        points=[
            "<code>/</code> always gives a float. <code>//</code> keeps the whole part. <code>%</code> gives the remainder. <code>**</code> is power.",
            "Order: <b>( ) → ** → * / // % → + −</b>. When in doubt, add brackets.",
            "<code>round(x, 2)</code>, <code>max()</code>, <code>min()</code>, <code>abs()</code>: the built-in helpers for money.",
            "<code>+= -= *= /=</code> update a value in place, which is how running totals work.",
            "Decimals can show tiny errors (<code>0.1 + 0.2</code>), so <b>always round money</b> before showing it.",
            "Formulas: total with VAT = subtotal × (1 + rate) · compound interest = <code>P * (1 + r) ** n</code>.",
        ],
        cheat=[
            ('7 / 2', "divide", "3.5"),
            ('7 // 2', "whole part", "3"),
            ('7 % 2', "remainder", "1"),
            ('2 ** 3', "power", "8"),
            ('2 + 3 * 4', "multiplication first", "14"),
            ('round(1234.5678, 2)', "round to 2 decimals", "1234.57"),
            ('abs(-343)', "drop the minus sign", "343"),
            ('1729 // 100, 1729 % 100', "pounds and piasters", "(17, 29)"),
        ],
    ),
    8: dict(
        points=[
            "<code>+</code> joins text, <code>*</code> repeats it, and <code>len()</code> counts characters.",
            "Indexing starts at <b>0</b>, and <b>−1</b> is the last character.",
            "A slice <code>[a:b]</code> goes up to, <b>but not including</b>, b, so you get b − a characters.",
            "Methods: <code>.strip() .title() .upper() .lower() .replace(a, b) .count(x)</code>. They need <code>()</code> and chain left to right.",
            "<b>f-strings</b>: <code>f\"...{x}...\"</code>. For money use <code>{x:,.2f}</code>, which gives 63,270.50.",
            "<code>\"Total: \" + 500</code> is a <b>TypeError</b>, so use an f-string or <code>str()</code>.",
        ],
        cheat=[
            ('"Sara" + " " + "Ahmed"', "join", "Sara Ahmed"),
            ('"-" * 5', "repeat", "-----"),
            ('len("Cash")', "count characters", "4"),
            ('"INV2026"[0]', "first character", "I"),
            ('"INV2026"[-1]', "last character", "6"),
            ('"ACC-2026"[4:8]', "slice (8 not included)", "2026"),
            ('"  ali  ".strip().title()', "clean up a name", "Ali"),
            ('f"{63270.5:,.2f}"', "money format", "63,270.50"),
            ('"Total: " + 500', "text + number", "TypeError"),
        ],
    ),
    9: dict(
        points=[
            "<code>input(\"Prompt: \")</code> waits for the user and <b>always returns text (str)</b>.",
            "Convert before doing maths: <code>int(input(...))</code> for whole numbers, <code>float(input(...))</code> for amounts. input goes <b>inside</b>.",
            "If you forget to convert, <code>\"100\" + 50</code> is a TypeError and <code>\"3\" * 2</code> gives 33.",
            "<code>int(\"12.5\")</code> is a <b>ValueError</b>, so use <code>float()</code> for decimals.",
            "<code>\\n</code> new line · <code>\\t</code> tab (lines up columns) · <code>\\\"</code> a quote inside a string.",
            "Break-even units = fixed costs ÷ (price − variable cost). The bracket is the contribution margin.",
        ],
        cheat=[
            ('float(input("Price: "))', "ask for an amount", None),
            ('int("4") * 250', "convert, then calculate", "1000"),
            ('"3" * 2', "forgot to convert", "33"),
            ('"100" + 50', "forgot to convert", "TypeError"),
            ('int("12.5")', "int can't read decimals", "ValueError"),
            ('60000 / (150 - 90)', "break-even units", "1000.0"),
        ],
    ),
    10: dict(
        points=[
            "Comparisons (<code>== != &gt; &lt; &gt;= &lt;=</code>) answer <b>True</b> or <b>False</b>. <code>==</code> compares and <code>=</code> stores.",
            "<code>and</code>: both must be True. <code>or</code>: at least one True. <code>not</code>: flips the answer.",
            "<code>if condition:</code> needs a <b>colon</b> and an <b>indented</b> body. <code>else:</code> has no condition.",
            "Exactly one of the if / else blocks runs. A line back at the left edge runs every time.",
            "Text comparison is case-sensitive: <code>\"Yes\" == \"yes\"</code> is False.",
            "Draw a flowchart first: the diamond is the question, and the arrows are True / False.",
        ],
        cheat=[
            ('500 == 500', "equal?", "True"),
            ('1200 > 1500', "greater?", "False"),
            ('1000 >= 1000', "greater or equal?", "True"),
            ('(5 > 3) and (2 > 7)', "both needed", "False"),
            ('(5 > 3) or (2 > 7)', "one is enough", "True"),
            ('not (5 > 3)', "flip", "False"),
            ('"Yes" == "yes"', "case-sensitive", "False"),
        ],
    ),
    11: dict(
        points=[
            "<code>if / elif / else</code> is checked top to bottom, and <b>only the first true block runs</b>: exactly one block.",
            "<b>Check the highest threshold first</b>, or the low bar catches everything.",
            "<code>elif</code> has a condition and <code>else</code> never does.",
            "A <b>nested if</b> sits inside another if, indented twice. Use it when the second question only matters if the first is True.",
            "Progressive tax: each rate applies <b>only to the part above</b> its threshold. The fixed amounts are the tax from the lower bands.",
            "Example: 50,000 → 1,500 + 15% × (50,000 − 45,000) = <b>2,250</b>.",
        ],
        cheat=[
            ('elif amount > 1000:', "next check, only if the ones above failed", None),
            ('else:', "everything left over (no condition)", None),
            ('(40000 - 30000) * 0.10', "tax on 40,000", "1000.0"),
            ('1500 + (50000 - 45000) * 0.15', "tax on 50,000", "2250.0"),
            ('3750 + (72000 - 60000) * 0.20', "tax on 72,000", "6150.0"),
        ],
    ),
    12: dict(
        points=[
            "A <b>list</b> <code>[a, b, c]</code> keeps many values in one variable. Index 0 is the first. <code>len sum max min</code> work on it, and <code>.append()</code> adds to the end.",
            "<code>for x in list:</code> runs the indented block <b>once per item</b>.",
            "Running total: <code>total = 0</code> <b>before</b>, <code>total += x</code> <b>inside</b>, print <b>after</b> the loop.",
            "Loop + if + counter is the way to flag or count the items that match a rule.",
            "<code>range(a, b)</code> stops <b>before</b> b, so use <code>range(1, n + 1)</code> to count 1…n.",
            "<code>while condition:</code> repeats while True, and something inside must change or it never stops.",
            "Straight-line depreciation = (cost − salvage) ÷ life.",
        ],
        cheat=[
            ('[50, 80, 90][0]', "first item", "50"),
            ('len([1000, 2500, 750])', "how many items", "3"),
            ('sum([3200, 1500, 870, 2430])', "total", "8000"),
            ('sum([3200, 1500, 870, 2430]) / 4', "average", "2000.0"),
            ('list(range(1, 4))', "1 up to 3", "[1, 2, 3]"),
            ('list(range(3))', "starts at 0", "[0, 1, 2]"),
            ('(50000 - 5000) / 5', "yearly depreciation", "9000.0"),
        ],
    ),
    13: dict(
        points=[
            "A function is a reusable tool: <code>def name(parameters):</code> then an indented body.",
            "<code>def</code> only <b>builds</b> it. <b>Calling</b> <code>name(values)</code> runs it, as often as you like.",
            "Values go into the parameters <b>in order</b>.",
            "<code>return</code> hands the answer back so you can store it. <code>print</code> only shows it. No return means <b>None</b>.",
            "Default values (<code>rate=0.14</code>) are used when the caller leaves them out, and can be overridden.",
            "Fix a function once and every call is fixed. Functions can contain if statements and be used inside loops.",
        ],
        setup='def add_vat(price, rate=0.14):\n    return round(price * (1 + rate), 2)\n\ndef net_salary(basic, deductions):\n    return basic - deductions',
        cheat=[
            ('add_vat(1000)', "uses the default 0.14", "1140.0"),
            ('add_vat(1000, 0.05)', "overrides the default", "1050.0"),
            ('net_salary(8000, 500)', "values in order", "7500"),
            ('net_salary(500, 8000)', "wrong order", "-7500"),
            ('add_vat(net_salary(1500, 500))', "one call inside another", "1140.0"),
        ],
    ),
    14: dict(
        points=[
            "A <b>library</b> is ready-made code. <code>import matplotlib.pyplot as plt</code> at the top, and <code>pip install</code> only once.",
            "<b>Line</b> = change over time · <b>bar</b> = compare categories · <b>pie</b> = parts of one whole.",
            "Add <code>plt.title()</code>, <code>plt.xlabel()</code> and <code>plt.ylabel()</code>. <code>plt.legend()</code> needs <code>label=</code> on each series.",
            "<code>plt.savefig(\"file.png\")</code> <b>before</b> <code>plt.show()</code>.",
            "The x list and the y list must be the same length.",
            "Other libraries: <b>pandas</b> (tables and ledgers) and <b>numpy</b> (fast number crunching).",
        ],
        cheat=[
            ('plt.plot(months, revenue)', "line chart", None),
            ('plt.bar(categories, amounts)', "bar chart", None),
            ('plt.pie(sizes, labels=labels)', "pie chart", None),
            ('plt.legend()', "show the series names", None),
            ('plt.savefig("chart.png")', "save as an image", None),
            ('plt.show()', "display it", None),
            ('round(12000 / 21500 * 100, 1)', "a pie slice's %", "55.8"),
        ],
    ),
    15: dict(
        points=[
            "Read the <b>last line</b> of an error first: it names the problem and the line.",
            "<b>SyntaxError</b>: a missing colon, quote or bracket. <b>IndentationError</b>: a body that isn't indented.",
            "<b>NameError</b>: a typo, or a variable used too early. <b>TypeError</b>: mixing text and numbers. <b>ZeroDivisionError</b>: dividing by 0, so guard it with an if.",
            "<code>range(len(names))</code> gives the positions 0, 1, 2…, so you can read two lists side by side.",
            "A real tool is the pieces combined: <b>function + list + loop + if + running total + f-string</b>.",
        ],
        cheat=[
            ('"100" + 50', "text + number", "TypeError"),
            ('10 / 0', "divide by zero", "ZeroDivisionError"),
            ('totl', "misspelt name", "NameError"),
            ('if total > 500 print("ok")', "missing colon", "SyntaxError"),
            ('"100" * 2', "text repeated", "100100"),
            ('list(range(len(["Mona", "Omar", "Laila"])))', "positions of a list", "[0, 1, 2]"),
        ],
    ),
}
