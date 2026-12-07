"""Weeks 12-15: lists and loops, functions, charts, putting it together."""

W12 = dict(
    n=12, lecture=8, slides="93–105",
    title="Lists &amp; Loops",
    tagline="Many values in one variable, and repeating work for every one of them",
    chips=["lists [ ]", "for loops", "running totals", "range()", "while"],
    big_idea="A list holds many values in one box: <code>[1000, 2500, 750]</code>. A <code>for</code> loop runs its indented block <b>once for each item</b>. "
             "For a total, <b>start at 0 before the loop, add inside it, print after it</b>.",
    sections=[
        dict(
            h="Lists: many values in one variable",
            analogy="one column in a spreadsheet. One name, many rows, and row numbers starting at 0.",
            body="<ul><li>Values go inside <code>[ ]</code>, separated by commas.</li><li>Indexing works like strings: <code>[0]</code> is the first item.</li>"
                 "<li><code>len()</code>, <code>sum()</code>, <code>max()</code> and <code>min()</code> work on a list.</li><li><code>.append(x)</code> adds x at the end.</li></ul>",
            code='invoices = [1000, 2500, 750, 4200]\nprint(invoices[0])\nprint(len(invoices))\nprint(sum(invoices))\ninvoices.append(1800)\nprint(invoices)',
            out="1000\n4\n8450\n[1000, 2500, 750, 4200, 1800]",
        ),
        dict(
            h="for loops: repeat for each item",
            body="<p><code>for amount in invoices:</code> means: take the first item and call it <code>amount</code>, run the indented block, "
                 "then take the next item, and so on until the list runs out. Don't forget the <b>colon</b> and the <b>indent</b>, same as with if.</p>",
            code='invoices = [1000, 2500, 750]\n\nfor amount in invoices:\n    vat = amount * 0.14\n    print(f"{amount}: VAT {vat:.2f}")',
            out="1000: VAT 140.00\n2500: VAT 350.00\n750: VAT 105.00",
            say="A for loop is drag-the-formula-down in Excel: same steps, once per row.",
        ),
        dict(
            h="Running totals (accumulators)",
            analogy="a calculator tape. Clear it to 0 first, add each figure as you go, and read the total at the end.",
            body="<ol><li><b>Before</b> the loop: <code>total = 0</code></li><li><b>Inside</b> the loop: <code>total += e</code></li>"
                 "<li><b>After</b> the loop (not indented): <code>print(total)</code></li></ol>",
            code='expenses = [3200, 1500, 870, 2430]\ntotal = 0\n\nfor e in expenses:\n    total += e\n\nprint("Total expenses:", total)',
            out="Total expenses: 8000",
        ),
        dict(
            h="Loops + if: flag large invoices",
            body="<p>Put an <code>if</code> inside the loop to check every item. Add a counter to see how many matched. "
                 "This is a typical audit task: find the unusual transactions.</p>",
            code='invoices = [1000, 2500, 750, 4200]\ncount = 0\n\nfor amount in invoices:\n    if amount > 2000:\n        print("Review:", amount)\n        count += 1\n\nprint(count, "invoices need review")',
            out="Review: 2500\nReview: 4200\n2 invoices need review",
        ),
        dict(
            h="range(): loop a set number of times",
            body="<p><code>range(1, 4)</code> gives 1, 2, 3, because the <b>end number isn't included</b> (same idea as slicing). "
                 "To count from 1 to n, use <code>range(1, n + 1)</code>. That's handy for years, months and periods.</p>",
            code='for year in range(1, 4):\n    print("Year", year)',
            out="Year 1\nYear 2\nYear 3",
        ),
        dict(
            h="while loops: repeat until…",
            body="<p>A <code>while</code> loop repeats <b>as long as its condition is True</b>. Use it when you don't know in advance how many repeats you need. "
                 "Something inside the loop <b>must change</b> the condition, or the loop runs forever.</p>",
            code='balance = 10000\nyears = 0\n\nwhile balance < 20000:\n    balance = balance * 1.10\n    years += 1\n\nprint("Years to double:", years)',
            out="Years to double: 8",
        ),
        dict(
            h="Worked example: a depreciation schedule",
            body="<p>A machine costs 50,000 EGP, with 5,000 salvage value and a 5-year life. Straight-line depreciation = (cost − salvage) ÷ life = 9,000 a year. "
                 "Print each year's depreciation and book value.</p>",
            code='cost = 50000\nsalvage = 5000\nlife = 5\n\ndep = (cost - salvage) / life\nbook_value = cost\n\nprint("Year: depreciation | book value")\nfor year in range(1, life + 1):\n    book_value -= dep\n    print(f"Year {year}: {dep:,.0f} | {book_value:,.0f}")',
            out="Year: depreciation | book value\nYear 1: 9,000 | 41,000\nYear 2: 9,000 | 32,000\nYear 3: 9,000 | 23,000\nYear 4: 9,000 | 14,000\nYear 5: 9,000 | 5,000",
            predict=True,
        ),
    ],
    traps=[
        "<code>prices[0]</code> is the <b>first</b> item, and <code>prices[len(prices)]</code> is an error (IndexError).",
        "<code>range(1, 4)</code> stops at 3. <code>range(3)</code> is 0, 1, 2.",
        "Putting <code>total = 0</code> <b>inside</b> the loop resets it every time, so you only get the last item.",
        "An indented print inside the loop runs once per item. Unindent it to print once at the end.",
        "If nothing inside a <code>while</code> changes the condition, it never stops.",
    ],
    quiz=[
        dict(q="What is printed?", code='prices = [50, 80, 90]\nprint(prices[0])', opts=["80", "50", "90", "Error"], a=1, check=True, why="The first item is at index 0."),
        dict(q="Which numbers does <code>range(1, 4)</code> produce?", opts=["1, 2, 3, 4", "0, 1, 2, 3", "1, 2, 3", "4"], a=2, why="It starts at 1 and stops before 4."),
        dict(q="What is printed?", code='total = 0\nfor x in [10, 20, 30]:\n    total += x\nprint(total)', opts=["30", "60", "10 20 30", "0"], a=1, check=True,
             why="0 + 10 + 20 + 30 = 60, printed once after the loop."),
        dict(q="What appears on the screen?", code='total = 0\nfor x in [10, 20, 30]:\n    total += x\n    print(total)',
             opts=["60 only", "10, 30, 60 on three lines", "10, 20, 30 on three lines", "0"], a=1,
             why="The print is indented, so it runs inside the loop and shows the running total each time."),
        dict(q="What is printed?", code='print(len([5, 10, 15, 20]))', opts=["4", "20", "50", "3"], a=0, check=True, why="len counts the items, not their sum."),
        dict(q="What is printed?", code='amounts = [1200, 300, 4500, 800]\ncount = 0\nfor a in amounts:\n    if a >= 800:\n        count += 1\nprint(count)',
             opts=["2", "3", "4", "1"], a=1, check=True, why="1200, 4500 and 800 (≥ includes 800) match."),
        dict(q="What is printed?", code='n = 1\nwhile n < 20:\n    n = n * 3\nprint(n)', opts=["9", "20", "27", "18"], a=2, check=True,
             why="1 → 3 → 9 → 27. At 27 the condition 27 < 20 is False and the loop stops."),
        dict(q="What is printed?", code='expenses = [3200, 1500, 870, 2430]\nprint(sum(expenses) / len(expenses))', opts=["8000", "2000.0", "2000", "4"], a=1, check=True,
             why="8000 ÷ 4 = 2000.0 (a float, because of /). That's the average."),
        dict(q="Where does <code>invoices.append(500)</code> put 500?", opts=["At the start", "At the end", "In sorted position", "It replaces the last item"], a=1,
             why="append always adds to the end."),
    ],
    paper=[
        dict(kind="trace", q="Make a trace table with columns <b>s</b> and <b>total</b>, one row per loop turn. Then write the output.",
             code='sales = [1200, 800, 1500, 500]\ntotal = 0\nfor s in sales:\n    total += s\nprint(total)',
             answer_table=(["Turn", "s", "total after the turn"], [["1", "1200", "1200"], ["2", "800", "2000"], ["3", "1500", "3500"], ["4", "500", "4000"]]),
             answer_out="4000", lines=5),
        dict(kind="predict", q="Write everything this prints.",
             code='expenses = [450, 2200, 120, 5600, 980]\nflagged = 0\nfor e in expenses:\n    if e > 1000:\n        print("Check", e)\n        flagged += 1\nprint(flagged, "flagged")',
             answer_out="Check 2200\nCheck 5600\n2 flagged", lines=3),
        dict(kind="trace", q="Trace <code>balance</code> and <code>years</code> on every turn of the while loop. When does it stop?",
             code='balance = 1000\nyears = 0\nwhile balance < 1500:\n    balance = balance * 1.2\n    years += 1\nprint(years, round(balance, 2))',
             answer_table=(["Check", "balance < 1500?", "balance after", "years after"], [["1", "1000 → True", "1200", "1"], ["2", "1200 → True", "1440", "2"], ["3", "1440 → True", "1728", "3"], ["4", "1728 → False, stop", "–", "–"]]),
             answer_out="3 1728.0", lines=5),
        dict(kind="write",
             q="A customer owes <b>10,000 EGP</b> and pays <b>1,800</b> a month. Write a <code>while</code> loop that counts the months until the debt is paid off, then prints the months and how much was overpaid in the last month.",
             solution='debt = 10000\nmonths = 0\nwhile debt > 0:\n    debt -= 1800\n    months += 1\nprint("Months:", months)\nprint("Overpaid in last month:", -debt)',
             answer_out="Months: 6\nOverpaid in last month: 800",
             answer="<p>By hand: 6 payments × 1,800 = 10,800, which is 800 more than the 10,000 owed.</p>", lines=7),
        dict(kind="predict", q="Predict the output.", code='for year in range(2024, 2027):\n    print(year)\nprint(len([1, 2, 3]) + 1)',
             answer_out="2024\n2025\n2026\n4", answer="<p>2027 isn't included. The last line runs once, after the loop.</p>", lines=4),
        dict(kind="fix", q="This should print 600 but prints 300. Why? Fix it.",
             code='amounts = [100, 200, 300]\nfor a in amounts:\n    total = 0\n    total += a\nprint(total)',
             verify='amounts = [100, 200, 300]\nfor a in amounts:\n    total = 0\n    total += a\nprint(total)', verify_out="300",
             solution='amounts = [100, 200, 300]\ntotal = 0\nfor a in amounts:\n    total += a\nprint(total)', answer_out="600",
             answer="<p><code>total = 0</code> is inside the loop, so it's reset on every turn and only the last amount survives. Move it <b>above</b> the loop.</p>", lines=5),
    ],
)

W13 = dict(
    n=13, lecture=9, slides="106–118",
    title="Functions: Reusable Tools",
    tagline="Write a calculation once, give it a name, use it everywhere",
    chips=["def", "parameters", "return", "print vs return", "defaults"],
    big_idea="<code>def</code> <b>builds</b> a tool but doesn't use it, and <b>calling it</b> by name runs it. "
             "<code>return</code> <b>hands the answer back</b> so you can keep using it, while <code>print</code> only shows it. A function with no return gives back <b>None</b>.",
    sections=[
        dict(
            h="Why functions? Stop repeating yourself",
            analogy="an Excel formula you write once and drag down 1,000 rows. Fix it in one place and every row is fixed.",
            body="<p>Copying the same calculation again and again is where mistakes creep in. A function lets you write it once, give it a name, and reuse it.</p>"
                 "<p>Look at the second number in the output: that's the Week 7 decimal surprise again. This is exactly why the next examples put <code>round()</code> inside the function: you fix it once and every call is fixed.</p>",
            code='# Without a function: repeated code\ntax1 = 1000 * 0.14\ntax2 = 2500 * 0.14\ntax3 = 750 * 0.14\n\n# With a function: write it once\ndef calculate_tax(price):\n    return price * 0.14\n\nprint(calculate_tax(1000), calculate_tax(2500))',
            out="140.0 350.00000000000006",
        ),
        dict(
            h="Anatomy of a function",
            code='def calculate_tax(price):\n    tax = price * 0.14\n    return tax', run=False,
            body="",
            table=(["Part", "Meaning"], [
                ["<code>def</code>", "the keyword that says “I'm defining a function”"], ["<code>calculate_tax</code>", "the function's name (you choose it)"],
                ["<code>(price)</code>", "the <b>parameter</b>: the input the function needs"], ["<code>:</code>", "starts the body, just like if and for"],
                ["indented lines", "the body: the steps of the calculation"], ["<code>return</code>", "sends the result back to whoever called it"]]),
        ),
        dict(
            h="Calling a function",
            body="<p>Defining a function does <b>nothing</b> by itself. You run it by <b>calling</b> it with a value in brackets, and you can call it as many times as you like.</p>",
            code='def calculate_total(price):\n    tax = price * 0.14\n    return round(price + tax, 2)\n\nprint(calculate_total(1000))\nprint(calculate_total(2500))',
            out="1140.0\n2850.0",
        ),
        dict(
            h="Several parameters",
            body="<p>Separate parameters with commas, and <b>pass the values in the same order</b>. The first value goes into the first parameter.</p>",
            code='def net_salary(basic, deductions):\n    return basic - deductions\n\nprint(net_salary(8000, 500))\nprint(net_salary(12000, 1350))',
            out="7500\n10650",
        ),
        dict(
            h="print vs return",
            analogy="a colleague who <b>reads a number out loud</b> (print) versus one who <b>hands you the paper</b> with the number on it (return). "
                    "Only the paper can go into your next calculation.",
            body="<ul><li><code>print()</code> only shows a value on the screen.</li><li><code>return</code> hands the value back so you can store it and calculate with it.</li>"
                 "<li>No return means the function gives back <code>None</code>.</li></ul>",
            code='def show_tax(price):\n    print(price * 0.10)\n\ndef get_tax(price):\n    return price * 0.10\n\na = show_tax(1000)\nb = get_tax(1000)\nprint(a)\nprint(b + 50)',
            out="100.0\nNone\n150.0",
            say="Print is for your eyes. Return is for the next line of code.",
        ),
        dict(
            h="Default values",
            body="<p>Give a parameter a normal value like <code>tax_rate=0.14</code>. If the caller doesn't pass it, the default is used. They can still override it.</p>",
            code='def add_vat(price, tax_rate=0.14):\n    return round(price * (1 + tax_rate), 2)\n\nprint(add_vat(1000))\nprint(add_vat(1000, 0.05))',
            out="1140.0\n1050.0",
        ),
        dict(
            h="Worked example: invoice batch processor",
            body="<p>Two functions and a loop: add VAT to each invoice and label it Low, Medium or High.</p>",
            code='def calculate_total(price, tax_rate=0.14):\n    return round(price * (1 + tax_rate), 2)\n\ndef classify(total):\n    if total > 10000:\n        return "High"\n    elif total > 2000:\n        return "Medium"\n    else:\n        return "Low"\n\nfor price in [1500, 8200, 12000]:\n    total = calculate_total(price)\n    print(f"{price} -> {total:,.2f} ({classify(total)})")',
            out="1500 -> 1,710.00 (Low)\n8200 -> 9,348.00 (Medium)\n12000 -> 13,680.00 (High)",
            predict=True,
        ),
    ],
    traps=[
        "Writing <code>def</code> doesn't run anything. Nothing happens until you call it.",
        "If the function <i>prints</i> instead of <i>returning</i>, storing its result gives you <b>None</b>.",
        "Parameter order matters: <code>net_salary(500, 8000)</code> gives −7500.",
        "Code after <code>return</code> in the same block never runs, because return leaves the function immediately.",
        "Writing a function's name without <code>()</code> doesn't call it.",
    ],
    quiz=[
        dict(q="Which keyword defines a function?", opts=["function", "def", "define", "func"], a=1, why="Every function starts with def."),
        dict(q="What's the difference between print and return?",
             opts=["They are the same", "return sends a value back; print only displays it", "print sends a value back; return displays it", "return can only be used once per program"],
             a=1, why="Only a returned value can be stored and used in later calculations."),
        dict(q="What is printed?", code='def add_vat(price, tax_rate=0.14):\n    return round(price * (1 + tax_rate), 2)\n\nprint(add_vat(1000))',
             opts=["1000", "140.0", "1140.0", "Error"], a=2, check=True, why="No rate is passed, so the default 0.14 is used: 1000 × 1.14."),
        dict(q="What is printed?", code='def double(x):\n    return x * 2\n\nprint(double(double(5)))', opts=["10", "20", "25", "Error"], a=1, check=True,
             why="The inner call runs first: double(5) = 10, then double(10) = 20."),
        dict(q="What appears on the screen?", code='def show(x):\n    print(x)\n\nr = show(7)\nprint(r)', opts=["7 then 7", "7 then None", "None only", "7 only"], a=1,
             why="show prints 7, but it has no return, so r is None."),
        dict(q="What is printed?", code='def net_salary(basic, deductions):\n    return basic - deductions\n\nprint(net_salary(500, 8000))', opts=["7500", "-7500", "8500", "Error"], a=1, check=True,
             why="The values go in order: basic = 500, deductions = 8000."),
        dict(q="What is printed?", code='def greet():\n    print("Hi")\n\nprint("Start")', opts=["Hi", "Start", "Hi then Start", "Nothing"], a=1, check=True,
             why="greet is defined but never called, so only Start appears."),
        dict(q="What is printed?", code='def fee(amount, rate=0.02):\n    return amount * rate\n\nprint(fee(5000, 0.05))', opts=["100.0", "250.0", "5000", "0.05"], a=1, check=True,
             why="The 0.05 overrides the default 0.02: 5000 × 0.05 = 250.0."),
        dict(q="What does a function return if it has no return line?", opts=["0", "An empty string", "None", "An error"], a=2, why="Python gives back the special value None."),
    ],
    paper=[
        dict(kind="predict", q="Predict all three lines.",
             code='def profit(revenue, costs):\n    return revenue - costs\n\na = profit(9000, 6500)\nb = profit(4000, 5200)\nprint(a)\nprint(b)\nprint(a + b)',
             answer_out="2500\n-1200\n1300", lines=3),
        dict(kind="predict", q="Which calls use the default rate? Predict each result.",
             code='def price_with_vat(price, rate=0.14):\n    return round(price * (1 + rate), 2)\n\nprint(price_with_vat(200))\nprint(price_with_vat(200, 0))\nprint(price_with_vat(50, 0.05))',
             answer_out="228.0\n200\n52.5",
             answer="<p>Only the first call uses the default 0.14. The sneaky one is the middle line: with <code>rate</code> = 0 (an int), "
                    "<code>1 + 0</code> is the int 1 and <code>200 * 1</code> is the int 200, so <code>round()</code> gives back <b>200</b>, not 200.0. "
                    "With 0.14 or 0.05 a float is involved, so you get a decimal point.</p>", lines=3),
        dict(kind="write",
             q="Write a function <code>margin_percent(revenue, cost)</code> that <b>returns</b> the gross margin percentage rounded to 1 decimal "
               "(margin % = (revenue − cost) ÷ revenue × 100). Call it with (8000, 5000) and (12000, 9900).",
             solution='def margin_percent(revenue, cost):\n    return round((revenue - cost) / revenue * 100, 1)\n\nprint(margin_percent(8000, 5000))\nprint(margin_percent(12000, 9900))',
             answer_out="37.5\n17.5", lines=5),
        dict(kind="fix", q="This prints 125 and then crashes. Explain why, and fix it so the last line prints 250.",
             code='def add_fee(amount):\n    total = amount + 25\n    print(total)\n\nresult = add_fee(100)\nprint(result * 2)',
             verify='def add_fee(amount):\n    total = amount + 25\n    print(total)\n\nresult = add_fee(100)\nprint(result * 2)', verify_out=None,
             verify_err="TypeError",
             solution='def add_fee(amount):\n    total = amount + 25\n    return total\n\nresult = add_fee(100)\nprint(result * 2)', answer_out="250",
             answer="<p>The function <b>prints</b> instead of returning, so <code>result</code> is <b>None</b>. <code>None * 2</code> is a TypeError. Change <code>print(total)</code> to <code>return total</code>.</p>", lines=5),
        dict(kind="predict", q="A function inside a loop. Predict all three lines.",
             code='def label(amount):\n    if amount >= 5000:\n        return "Large"\n    return "Small"\n\nfor a in [1200, 5000, 7300]:\n    print(a, label(a))',
             answer_out="1200 Small\n5000 Large\n7300 Large",
             answer="<p>For 5000 the first return runs, and the function stops there, so “Small” is never reached.</p>", lines=3),
        dict(kind="explain", q="Label every part of this line: <code>def bonus(salary, rate=0.1):</code>",
             answer="<ul><li><code>def</code>: defines a function</li><li><code>bonus</code>: its name</li><li><code>salary</code>: a required parameter</li>"
                    "<li><code>rate=0.1</code>: a parameter with a default (used when the caller leaves it out)</li><li><code>:</code>: the indented body comes next</li></ul>",
             lines=4),
    ],
)

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May"]
REV = [12000, 15000, 11000, 18000, 20000]
EXP = [9000, 10000, 9500, 13000, 14000]
CATS = ["Rent", "Salaries", "Utilities", "Marketing"]
CAT_V = [5000, 12000, 1500, 3000]

W14 = dict(
    n=14, lecture=10, slides="119–131",
    title="Libraries &amp; Charts with matplotlib",
    tagline="Use ready-made code, and turn numbers into charts for a report",
    chips=["import", "plt.plot", "plt.bar", "plt.pie", "savefig"],
    big_idea="A library is <b>ready-made code</b> you <code>import</code> instead of writing yourself. With <code>import matplotlib.pyplot as plt</code>: "
             "<b>line</b> = change over time, <b>bar</b> = compare categories, <b>pie</b> = parts of a whole.",
    sections=[
        dict(
            h="A library is ready-made code",
            analogy="your calculator. You don't build a new one every time you add numbers; you pick it up and use it.",
            table=(["Library", "What it does", "Accounting use"], [
                ["matplotlib", "draws charts and graphs", "revenue trends, expense breakdowns"], ["pandas", "works with tables of data", "load a ledger from Excel, filter transactions"],
                ["numpy", "fast number crunching", "calculations on large financial datasets"]]),
            body="",
        ),
        dict(
            h="Importing matplotlib",
            body="<ul><li>Install it <b>once</b> with <code>pip install matplotlib</code>. It's already included in Anaconda and Colab.</li>"
                 "<li>Import it at the <b>top</b> of your code.</li><li><code>plt</code> is a short nickname that saves typing.</li></ul>",
            code='import matplotlib.pyplot as plt', run=False,
        ),
        dict(
            h="Your first line chart",
            body="<p>Two lists of the same length: the x-axis labels and the y values. <code>marker=\"o\"</code> puts a dot on each point.</p>",
            code='import matplotlib.pyplot as plt\n\nmonths = ["Jan", "Feb", "Mar", "Apr", "May"]\nrevenue = [12000, 15000, 11000, 18000, 20000]\n\nplt.plot(months, revenue, marker="o")\nplt.title("Monthly Revenue")\nplt.xlabel("Month")\nplt.ylabel("Revenue (EGP)")\nplt.show()',
            run=False, chart=("line", MONTHS, {"Revenue": REV}, "Monthly Revenue"),
        ),
        dict(
            h="Chart commands cheat sheet",
            table=(["Command", "What it does"], [
                ["<code>plt.plot(x, y)</code>", "line chart: change over time"], ["<code>plt.bar(x, y)</code>", "bar chart: compare categories"],
                ["<code>plt.pie(values, labels=...)</code>", "pie chart: parts of a whole"], ["<code>plt.title()</code> / <code>xlabel()</code> / <code>ylabel()</code>", "title and axis labels"],
                ["<code>plt.legend()</code>", "show the series names (each needs <code>label=</code>)"], ["<code>plt.savefig(\"chart.png\")</code>", "save the chart as an image file"],
                ["<code>plt.show()</code>", "display the chart"]]),
            body="<p>Call <code>savefig</code> <b>before</b> <code>show</code>. After show the figure is cleared, so you'd save a blank image.</p>",
            say="Line for time, bar for comparing, pie for slices of one whole.",
        ),
        dict(
            h="Bar chart: expenses by category",
            code='import matplotlib.pyplot as plt\n\ncategories = ["Rent", "Salaries", "Utilities", "Marketing"]\nexpenses = [5000, 12000, 1500, 3000]\n\nplt.bar(categories, expenses, color="steelblue")\nplt.title("Expenses by Category")\nplt.ylabel("Amount (EGP)")\nplt.show()',
            run=False, body="", chart=("bar", CATS, CAT_V, "Expenses by Category"),
        ),
        dict(
            h="Pie chart: budget breakdown",
            body="<p><code>autopct=\"%1.1f%%\"</code> writes each slice's percentage with 1 decimal. Each slice is its value ÷ the total × 100, e.g. Salaries = 12,000 ÷ 21,500 = 55.8%.</p>",
            code='import matplotlib.pyplot as plt\n\nlabels = ["Rent", "Salaries", "Utilities", "Marketing"]\nsizes = [5000, 12000, 1500, 3000]\n\nplt.pie(sizes, labels=labels, autopct="%1.1f%%")\nplt.title("Budget Breakdown")\nplt.show()',
            run=False, chart=("pie", CATS, CAT_V, "Budget Breakdown"),
        ),
        dict(
            h="Worked example: revenue vs expenses report",
            body="<p>Two <code>plt.plot</code> calls draw two lines on the same chart. <code>label=</code> plus <code>plt.legend()</code> shows which line is which.</p>",
            code='import matplotlib.pyplot as plt\n\nmonths = ["Jan", "Feb", "Mar", "Apr", "May"]\nrevenue = [12000, 15000, 11000, 18000, 20000]\nexpenses = [9000, 10000, 9500, 13000, 14000]\n\nplt.plot(months, revenue, label="Revenue", marker="o")\nplt.plot(months, expenses, label="Expenses", marker="o")\nplt.title("Revenue vs Expenses")\nplt.legend()\nplt.savefig("revenue_report.png")\nplt.show()',
            run=False, chart=("line", MONTHS, {"Revenue": REV, "Expenses": EXP}, "Revenue vs Expenses"),
        ),
    ],
    traps=[
        "The import is <code>import matplotlib.pyplot as plt</code>, not just <code>import plt</code>.",
        "<code>plt.legend()</code> shows nothing unless each plot has a <code>label=\"...\"</code>.",
        "Commands need <code>()</code>: <code>plt.show</code> without brackets does nothing.",
        "The x list and the y list must be the <b>same length</b>.",
        "<code>pip install</code> is typed once in a terminal, not inside every program.",
    ],
    quiz=[
        dict(q="Which line imports matplotlib correctly?", code_opts=True, opts=["import plt", "import matplotlib.pyplot as plt", "from plt import chart", "install matplotlib"], a=1,
             why="We import the pyplot module and give it the nickname plt."),
        dict(q="Which chart best shows a revenue trend over 12 months?", opts=["Pie chart", "Line chart", "A single number", "A text table"], a=1, why="Line charts show change over time."),
        dict(q="What does <code>plt.savefig(\"report.png\")</code> do?", opts=["Shows the chart on screen", "Saves the chart as an image file", "Deletes the chart", "Prints the data"], a=1,
             why="It writes the chart to a file you can paste into a report."),
        dict(q="Which chart best shows how a budget is split into parts?", opts=["Line chart", "Pie chart", "No chart", "Scatter chart"], a=1, why="A pie shows parts of one whole."),
        dict(q="You want to compare total sales of 4 branches. Which command?", code_opts=True, opts=["plt.pie(...)", "plt.bar(...)", "plt.plot(...)", "plt.legend(...)"], a=1,
             why="Bars compare separate categories side by side."),
        dict(q="You drew two lines but <code>plt.legend()</code> shows an empty box. What's missing?", opts=["plt.show()", "label= in each plt.plot", "marker=\"o\"", "import numpy"], a=1,
             why="The legend lists the labels you gave each series."),
        dict(q="Which command adds the text under the x-axis?", code_opts=True, opts=["plt.title()", "plt.xlabel()", "plt.ylabel()", "plt.x()"], a=1, why="xlabel is the horizontal axis; ylabel is the vertical one."),
        dict(q="Sizes are [5000, 12000, 1500, 3000]. What percentage does the pie show for 12000?",
             code='print(f"{12000 / sum([5000, 12000, 1500, 3000]) * 100:.1f}%")', opts=["12.0%", "55.8%", "40.0%", "25.0%"], a=1, check=True,
             why="12,000 ÷ 21,500 × 100 = 55.8%."),
    ],
    paper=[
        dict(kind="explain",
             q="Pick the best chart for each and say why in a few words: (a) cash balance every month for a year, (b) share of costs by department, "
               "(c) sales of 5 products this quarter, (d) revenue and expenses over 6 months on one chart.",
             answer="<ul><li>(a) <b>line</b>: change over time</li><li>(b) <b>pie</b>: parts of one whole</li><li>(c) <b>bar</b>: comparing categories</li>"
                    "<li>(d) <b>two lines + legend</b>: two series over time</li></ul>", lines=4),
        dict(kind="write",
             q="On paper, write the code for a <b>bar chart</b> of branch profit: Cairo 42,000, Alex 31,000, Giza 27,500. Include a title and a y-axis label, and save it as <code>branches.png</code>.",
             solution='import matplotlib.pyplot as plt\n\nbranches = ["Cairo", "Alex", "Giza"]\nprofit = [42000, 31000, 27500]\n\nplt.bar(branches, profit)\nplt.title("Profit by Branch")\nplt.ylabel("Profit (EGP)")\nplt.savefig("branches.png")\nplt.show()',
             run=False, answer_chart=("bar", ["Cairo", "Alex", "Giza"], [42000, 31000, 27500], "Profit by Branch"), lines=9),
        dict(kind="calc",
             q="<b>Sketch by hand</b> the chart this code draws. Mark the months on the x-axis and roughly where each point sits.",
             code='import matplotlib.pyplot as plt\nmonths = ["Jan", "Feb", "Mar", "Apr"]\ncash = [5000, 3000, 6500, 6000]\nplt.plot(months, cash, marker="o")\nplt.title("Cash Balance")\nplt.show()',
             run=False, answer_chart=("line", ["Jan", "Feb", "Mar", "Apr"], {"Cash": [5000, 3000, 6500, 6000]}, "Cash Balance"),
             answer="<p>A dip in February, a jump in March, then slightly down in April.</p>", lines=6),
        dict(kind="fix", q="Find the two problems. Each one alone stops the chart from working properly.",
             code='import matplotlib.pyplot as plt\nplt.plot(months, revenue, label="Revenue")\nplt.title("Revenue")\nplt.legend\nplt.show()', run=False,
             answer="<ol><li><code>months</code> and <code>revenue</code> are never created, which gives a <b>NameError</b>. Define both lists first.</li>"
                    "<li><code>plt.legend</code> has no <code>()</code>, so it never runs and the legend doesn't appear.</li></ol>", lines=4),
        dict(kind="calc", q="By hand, work out the percentage the pie chart shows for each slice of the budget: Rent 5,000 · Salaries 12,000 · Utilities 1,500 · Marketing 3,000.",
             verify='sizes = [5000, 12000, 1500, 3000]\nfor s in sizes:\n    print(f"{s / sum(sizes) * 100:.1f}%")', verify_out="23.3%\n55.8%\n7.0%\n14.0%",
             answer_table=(["Slice", "Working", "Pie shows"], [["Rent", "5,000 ÷ 21,500", "23.3%"], ["Salaries", "12,000 ÷ 21,500", "55.8%"], ["Utilities", "1,500 ÷ 21,500", "7.0%"], ["Marketing", "3,000 ÷ 21,500", "14.0%"]]),
             lines=4),
    ],
)

W15 = dict(
    n=15, lecture=11, slides="132–143",
    title="Putting It All Together",
    tagline="Course review, reading error messages, and a mini payroll system",
    chips=["review", "error messages", "range(len())", "mini project"],
    big_idea="When something breaks, <b>read the last line of the error first</b>: it names the problem and the line. "
             "A real tool is just the pieces combined: <b>function + list + loop + if + running total + f-string</b>.",
    sections=[
        dict(
            h="What you can do now",
            table=(["Week", "Skill", "Key code"], [
                ["5", "write and run a program", "<code>print()</code>, <code>#</code>"], ["6", "store values", "<code>x = 5</code>, <code>type()</code>"],
                ["7", "do financial maths", "<code>// % ** round()</code>"], ["8", "format text and money", "<code>f\"{x:,.2f}\"</code>, <code>[0:3]</code>"],
                ["9", "ask the user", "<code>float(input())</code>"], ["10", "make decisions", "<code>if / else</code>, <code>and or not</code>"],
                ["11", "handle many cases", "<code>elif</code>, nested if"], ["12", "loop over data", "<code>for</code>, <code>while</code>, <code>range()</code>"],
                ["13", "reusable tools", "<code>def</code>, <code>return</code>"], ["14", "charts for reports", "<code>plt.plot / bar / pie</code>"]]),
            body="",
        ),
        dict(
            h="Reading error messages",
            analogy="an audit finding. It tells you <b>what</b> is wrong and <b>where</b>. Read the conclusion (the last line) first.",
            table=(["Error", "Usual cause", "How to fix it"], [
                ["SyntaxError", "missing colon, quote or bracket", "check the end of the line"], ["IndentationError", "code inside if / for / def not indented", "indent with 4 spaces"],
                ["NameError", "variable misspelt or used before it exists", "check spelling and order"], ["TypeError", "mixing text and numbers: <code>\"100\" + 50</code>", "convert with int() or float()"],
                ["ZeroDivisionError", "dividing by zero", "check the value with if first"]]),
            body="",
        ),
        dict(
            h="An error you can prevent",
            body="<p>Dividing by a count that might be 0 crashes the program. Guard it with an <code>if</code>:</p>",
            code='units_sold = 0\ntotal_cost = 4500\nif units_sold > 0:\n    print("Cost per unit:", total_cost / units_sold)\nelse:\n    print("No units sold: cannot compute cost per unit")',
            out="No units sold: cannot compute cost per unit",
        ),
        dict(
            h="Two lists, one loop: range(len())",
            body="<p>When two lists line up (names and salaries), loop over the <b>positions</b> 0, 1, 2 and read both lists at the same position. "
                 "<code>len(employees)</code> is 3, so <code>range(3)</code> gives 0, 1, 2.</p>",
            code='employees = ["Mona", "Omar", "Laila"]\nsalaries = [12000, 8500, 15000]\nfor i in range(len(employees)):\n    print(i, employees[i], salaries[i])',
            out="0 Mona 12000\n1 Omar 8500\n2 Laila 15000",
        ),
        dict(
            h="Mini project: a payroll system",
            body="<p>Everything together: a function for net pay (with a default tax rate), two lists, a loop, a running total and f-strings.</p>",
            code='def net_pay(gross, tax_rate=0.10):\n    tax = gross * tax_rate\n    return gross - tax\n\nemployees = ["Mona", "Omar", "Laila"]\nsalaries = [12000, 8500, 15000]\ntotal = 0\n\nfor i in range(len(employees)):\n    net = net_pay(salaries[i])\n    total += net\n    print(f"{employees[i]}: {net:,.2f} EGP")\n\nprint(f"Total payroll: {total:,.2f} EGP")',
            out="Mona: 10,800.00 EGP\nOmar: 7,650.00 EGP\nLaila: 13,500.00 EGP\nTotal payroll: 31,950.00 EGP",
            predict=True,
            say="It's the same recipe as Week 5, just with better tools for each step.",
        ),
    ],
    traps=[
        "<code>\"100\" * 2</code> is <b>100100</b>, because text is repeated, not doubled.",
        "Don't panic at a long error. Read the <b>last line</b> and the line number.",
        "IndentationError and SyntaxError usually point at the line <i>after</i> the real mistake, so check the line above too.",
        "A function only runs when it is <b>called</b>.",
        "Practise: twenty minutes of coding a week keeps the skill alive (Colab, W3Schools, docs.python.org).",
    ],
    quiz=[
        dict(q="What is printed?", code='x = "100"\nprint(x * 2)', opts=["200", "100100", "Error", '"200"'], a=1, check=True, why="x is text, so * 2 repeats it."),
        dict(q="What is printed?", code='sales = [400, 900, 1500]\ncount = 0\nfor s in sales:\n    if s > 800:\n        count += 1\nprint(count)', opts=["1", "2", "3", "0"], a=1, check=True,
             why="900 and 1500 are above 800."),
        dict(q="Which error does this line cause?", code='if total > 500 print("ok")', opts=["NameError", "TypeError", "SyntaxError", "ZeroDivisionError"], a=2, check=True,
             why="The colon is missing, which breaks Python's grammar rules. Python spots this before it even looks for <code>total</code>."),
        dict(q="Which statement about functions is TRUE?",
             opts=["A function runs as soon as it is defined", "Every function must have exactly one parameter", "A function runs only when it is called", "Functions cannot use if statements"],
             a=2, why="def only creates the function, and calling it runs it."),
        dict(q="What happens?", code='print(10 / 0)', opts=["0", "10", "ZeroDivisionError", "TypeError"], a=2, check=True, why="Dividing by zero is impossible, so Python stops."),
        dict(q="Which error?", code='if 5 > 3:\nprint("yes")', opts=["SyntaxError", "IndentationError", "NameError", "No error"], a=1, check=True,
             why="The body of the if isn't indented."),
        dict(q="Which error?", code='total = 5\nprint(totl)', opts=["NameError", "TypeError", "SyntaxError", "It prints 5"], a=0, check=True, why="totl is a typo, so it's a name Python has never seen."),
        dict(q="With three employees, what does <code>range(len(employees))</code> give?", opts=["1, 2, 3", "0, 1, 2", "3", "0, 1, 2, 3"], a=1,
             why="len is 3, and range(3) gives 0, 1, 2: exactly the valid positions."),
    ],
    paper=[
        dict(kind="explain", q="Name the error each line would cause: (a) <code>print(\"Total: \" + 50)</code> (b) <code>for x in [1, 2]</code> (c) <code>print(revnue)</code> (d) <code>avg = 900 / 0</code>",
             answer_table=(["Line", "Error", "Why"], [["(a)", "TypeError", "text + number"], ["(b)", "SyntaxError", "missing colon"], ["(c)", "NameError", "misspelt variable"], ["(d)", "ZeroDivisionError", "dividing by zero"]]),
             lines=4),
        dict(kind="predict", q="Mini payroll: predict all three lines.",
             code='def net_pay(gross, tax_rate=0.10):\n    return gross - gross * tax_rate\n\nnames = ["Hana", "Youssef"]\ngross = [9000, 14000]\ntotal = 0\nfor i in range(len(names)):\n    net = net_pay(gross[i])\n    total += net\n    print(f"{names[i]}: {net:,.2f}")\nprint(f"Total: {total:,.2f}")',
             answer_out="Hana: 8,100.00\nYoussef: 12,600.00\nTotal: 20,700.00", lines=3),
        dict(kind="trace", q="Trace the loop: for each order write the discount rate chosen and the discount printed.",
             code='orders = [3000, 7500, 12000]\nfor o in orders:\n    if o >= 10000:\n        rate = 0.10\n    elif o >= 5000:\n        rate = 0.05\n    else:\n        rate = 0\n    print(o, o * rate)',
             answer_table=(["o", "rate", "printed"], [["3000", "0", "3000 0"], ["7500", "0.05", "7500 375.0"], ["12000", "0.10", "12000 1200.0"]]),
             answer_out="3000 0\n7500 375.0\n12000 1200.0",
             answer="<p>The first line prints <b>0</b>, not 0.0, because 3000 × 0 is an int times an int.</p>", lines=3),
        dict(kind="write",
             q="Write a function <code>with_vat(amount)</code> that returns the amount plus 14%. Then loop over <code>[1000, 2500, 400]</code>, print each total, and print the grand total, all with 2 decimals.",
             solution='def with_vat(amount):\n    return amount * 1.14\n\ngrand = 0\nfor a in [1000, 2500, 400]:\n    t = with_vat(a)\n    grand += t\n    print(f"{a} -> {t:,.2f}")\nprint(f"Grand total: {grand:,.2f}")',
             answer_out="1000 -> 1,140.00\n2500 -> 2,850.00\n400 -> 456.00\nGrand total: 4,446.00", lines=9),
        dict(kind="fix", q="Two bugs. Find them, name each error, and fix the code.",
             code='def average(values)\n    return sum(values) / len(values)\n\nsales = [1200, 1800, 900]\nprint("Average: " + average(sales))', run=False,
             solution='def average(values):\n    return sum(values) / len(values)\n\nsales = [1200, 1800, 900]\nprint(f"Average: {average(sales)}")', answer_out="Average: 1300.0",
             answer="<ol><li>Missing colon after <code>def average(values)</code>, a <b>SyntaxError</b>.</li><li>Text + float in the print, a <b>TypeError</b>. Use an f-string.</li></ol>", lines=5),
        dict(kind="explain", q="Your friend gets <code>NameError: name 'totl' is not defined</code> on line 7. What do you tell them to check, in one sentence?",
             answer="<p>Line 7 uses <code>totl</code>, which was never created. It's almost certainly a typo for <code>total</code> (or the variable is used before the line that creates it).</p>", lines=2),
    ],
)

WEEKS_C = [W12, W13, W14, W15]
