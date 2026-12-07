"""Weeks 5-8: first programs, variables, arithmetic, strings."""

W05 = dict(
    n=5, lecture=1, slides="4–17",
    title="Getting Started with Python",
    tagline="What a program is, how to plan one, and your first print()",
    chips=["algorithm", "pseudocode", "print()", "comments"],
    big_idea="A program is a <b>recipe</b> the computer follows line by line, top to bottom. "
             "<code>print()</code> shows things on the screen. <b>Quotes mean text</b>, shown exactly as written. "
             "<b>No quotes means Python calculates it.</b>",
    sections=[
        dict(
            h="Why should an accountant bother?",
            body="<p>Three reasons, and the course keeps coming back to them:</p><ul>"
                 "<li><b>Automate:</b> run the same calculation on 5,000 invoices in a second instead of one by one.</li>"
                 "<li><b>Accuracy:</b> no copy-paste slips, no dragged-wrong Excel formula.</li>"
                 "<li><b>Insight:</b> summarise and chart the numbers for a report or a decision.</li></ul>",
            say="Python is Excel without the mouse: you write the steps once and it repeats them perfectly.",
        ),
        dict(
            h="An algorithm is a recipe",
            analogy="a recipe card. Same steps, same order, and you get the same dish every time.",
            body="<p>An <b>algorithm</b> is a numbered list of steps that solves a problem. "
                 "<b>The order matters</b>: you can't subtract the deductions before you know them.</p>"
                 "<p>Algorithm for an employee's net salary:</p>"
                 "<ol><li>Get the gross salary</li><li>Get the total deductions</li>"
                 "<li>Net = gross − deductions</li><li>Show the net salary</li></ol>",
        ),
        dict(
            h="Pseudocode → Python",
            body="<p><b>Pseudocode</b> is the algorithm written in plain English, with no rules. "
                 "<b>Python code</b> is the same steps in a language the computer understands. "
                 "The golden rule is <b>plan first, then code</b>. Each pseudocode step becomes one line below.</p>",
            code='# Pseudocode: get gross, get deductions,\n# subtract, show the result\ngross = 12000\ndeductions = 1500\nnet = gross - deductions\nprint(net)',
            out="10500",
        ),
        dict(
            h="Where do you write Python?",
            body="<p>Any of these three works. Colab is the easiest because there's nothing to install.</p>",
            table=(["Tool", "What it is", "How you run code"], [
                ["Jupyter Notebook", "Comes with Anaconda. Code lives in <i>cells</i>.", "<kbd>Shift</kbd> + <kbd>Enter</kbd> runs a cell"],
                ["Google Colab", "Free, in the browser at colab.research.google.com", "Same cells, same <kbd>Shift</kbd> + <kbd>Enter</kbd>"],
                [".py file", "A whole program saved in one file", "Runs from the first line to the last"],
            ]),
        ),
        dict(
            h="Your first program: print()",
            body="<ul><li><code>print()</code> shows a message on the screen.</li>"
                 "<li>Text goes <b>inside quotes</b>: <code>\"...\"</code> or <code>'...'</code>.</li>"
                 "<li>Python is <b>case-sensitive</b>: <code>Print()</code> with a capital P is an error.</li>"
                 "<li>One instruction per line, and each <code>print</code> starts a new line on screen.</li></ul>",
            code='print("Hello, Accounting!")\nprint("Welcome to Python")',
            out="Hello, Accounting!\nWelcome to Python",
        ),
        dict(
            h="Text and numbers together",
            body="<ul><li>Separate items with <b>commas</b>. Python puts <b>one space</b> between them for you.</li>"
                 "<li>Numbers don't need quotes.</li>"
                 "<li>The big one: <code>print(5 + 9)</code> calculates and shows <b>14</b>. "
                 "<code>print(\"5 + 9\")</code> is text, so it shows <b>5 + 9</b> exactly as typed.</li></ul>",
            code='print("Total sales:", 25000)\nprint(5 + 9)\nprint("5 + 9")',
            out="Total sales: 25000\n14\n5 + 9",
            say="Quotes freeze it as text. Without quotes, Python does the maths.",
        ),
        dict(
            h="Comments: notes for humans",
            analogy="a sticky note on a working paper. The auditor reads it; the numbers ignore it.",
            body="<ul><li>A comment starts with <code>#</code>. Python ignores everything after it on that line.</li>"
                 "<li>Use comments to explain <i>why</i> the code does something.</li>"
                 "<li>Good habit: start every program with a comment that says what it's for.</li></ul>",
            code='# Program: print a receipt header\n# Author: student name\nprint("ABC Trading Co.")  # company name\nprint("Sales Receipt")',
            out="ABC Trading Co.\nSales Receipt",
        ),
        dict(
            h="Worked example: an invoice header",
            body="<p>Your manager wants every printout to start with the company name, address, invoice number and date. "
                 "Read the code and <b>say the output out loud before you open it</b>.</p>",
            code='# Invoice header for ABC Trading Co.\nprint("==============================")\nprint("       ABC Trading Co.")\nprint("   12 Tahrir St., Cairo")\nprint("==============================")\nprint("Invoice No:", 1045)\nprint("Date: 20-10-2026")',
            out="==============================\n       ABC Trading Co.\n   12 Tahrir St., Cairo\n==============================\nInvoice No: 1045\nDate: 20-10-2026",
            predict=True,
        ),
    ],
    traps=[
        "<code>Print(\"Hi\")</code> with a capital P gives a <b>NameError</b>. Python only knows <code>print</code>.",
        "<code>print(Hello)</code> without quotes: Python looks for a <i>variable</i> called Hello, can't find it, and gives a <b>NameError</b>.",
        "<code>print(\"5 + 9\")</code> shows <b>5 + 9</b>, not 14.",
        "Forgetting the comma: <code>print(\"Total\" 500)</code> is a <b>SyntaxError</b>.",
        "A line that starts with <code>#</code> never runs, even if it looks like code.",
    ],
    quiz=[
        dict(q="What is an algorithm?",
             opts=["A part of the computer", "A step-by-step set of instructions to solve a problem", "A type of spreadsheet", "A programming error"],
             a=1, why="Like a recipe: ordered steps that complete a task."),
        dict(q="Which line correctly prints Hello?", code_opts=True,
             opts=['print(Hello)', 'Print("Hello")', 'print("Hello")', 'print "Hello"'],
             a=2, why="Text needs quotes, and <code>print</code> is written in lowercase with brackets."),
        dict(q="What does this display?", code='print(7 * 3)', opts=["7 * 3", "21", "73", "Error"], a=1, check=True,
             why="No quotes, so Python calculates 7 × 3."),
        dict(q="And this one?", code='print("7 * 3")', opts=["21", "7 * 3", '"7 * 3"', "Error"], a=1, check=True,
             why="Inside quotes it's text, shown exactly as written. The quotes themselves aren't shown."),
        dict(q="What does this display?", code='print("Net:", 900)', opts=["Net:900", "Net: 900", "Net:, 900", "Error"], a=1, check=True,
             why="A comma between items prints them with one space in between."),
        dict(q="What happens when you run this?", code='Print("Hi")', opts=["SyntaxError", "NameError", "It prints Hi", "TypeError"], a=1, check=True,
             why="Python is case-sensitive, so it doesn't know any <code>Print</code> with a capital P."),
        dict(q="How many lines appear on the screen?",
             code='# print("Header")\nprint("Sales")\nprint("Report")  # title',
             opts=["1", "2", "3", "0"], a=1,
             why="The first line is a comment, so only the two <code>print</code> lines run. The <code># title</code> after the code is also a comment."),
        dict(q="Pseudocode is…",
             opts=["Python with mistakes in it", "The algorithm written in plain English before coding", "A Python error message", "Code that only runs in Colab"],
             a=1, why="It's the plan. You write the steps in normal words first, then turn each step into Python."),
        dict(q="In Jupyter or Colab, which keys run the current cell?",
             opts=["Ctrl + S", "Shift + Enter", "Alt + F4", "Tab"], a=1, why="<kbd>Shift</kbd> + <kbd>Enter</kbd> runs the cell and moves to the next one."),
    ],
    paper=[
        dict(kind="predict", q="Write exactly what appears on the screen, line by line.",
             code='print("Branch:", "Giza")\nprint(100 + 250)\nprint("100 + 250")\n# print("Done")\nprint("Units", 40, "Price", 12)',
             answer_out="Branch: Giza\n350\n100 + 250\nUnits 40 Price 12",
             answer="<p>Line 4 is a comment, so <i>Done</i> never appears. Commas add single spaces.</p>", lines=5),
        dict(kind="explain",
             q="Write the <b>algorithm</b> (numbered steps in plain English) for finding the <b>average daily sales</b> of a shop over 3 days.",
             answer="<ol><li>Get day 1 sales</li><li>Get day 2 sales</li><li>Get day 3 sales</li>"
                    "<li>Total = day 1 + day 2 + day 3</li><li>Average = total ÷ 3</li><li>Show the average</li></ol>"
                    "<p>Your wording can differ. What matters is that every step is there and in an order that works.</p>",
             lines=6),
        dict(kind="fix", q="This program has <b>three</b> mistakes. Circle each one and write the fixed line.",
             code='Print("Receipt")\nprint(Thank you)\nprint("Total" 500)', run=False,
             solution='print("Receipt")\nprint("Thank you")\nprint("Total", 500)',
             answer_out="Receipt\nThank you\nTotal 500",
             answer="<ol><li><code>Print</code> → <code>print</code> (lowercase)</li><li><code>Thank you</code> needs quotes</li><li>a comma is missing between <code>\"Total\"</code> and <code>500</code></li></ol>",
             lines=3),
        dict(kind="write",
             q="On paper, write a program that prints this receipt footer. Use a comma to print the number 1250, and add <b>one comment</b>.<pre class='target'>--------------------\nPaid: 1250 EGP\nThank you!</pre>",
             solution='# Receipt footer\nprint("--------------------")\nprint("Paid:", 1250, "EGP")\nprint("Thank you!")',
             answer_out="--------------------\nPaid: 1250 EGP\nThank you!", lines=5),
        dict(kind="predict", q="Which lines are comments? Then write what's printed.",
             code='# Program: show a balance\nprint("Balance")   # label\nprint(3000 - 1200)\n#print(3000)',
             answer_out="Balance\n1800",
             answer="<p>Lines 1 and 4 are full comments. Line 2 has a comment after the code, so the code still runs.</p>",
             lines=3),
    ],
)

W06 = dict(
    n=6, lecture=2, slides="18–30",
    title="Variables &amp; Data Types",
    tagline="Storing values under names, and the four kinds of value",
    chips=["variables", "int · float · str · bool", "naming rules", "type()"],
    big_idea="A variable is a <b>labelled box</b>. <code>=</code> means <b>put the right side into the box on the left</b>; it doesn't mean equals. "
             "Every value has a type: <b>int</b> (whole number), <b>float</b> (decimal), <b>str</b> (text) or <b>bool</b> (True/False).",
    sections=[
        dict(
            h="A variable is a labelled box",
            analogy="a ledger account. It has a name (<i>Cash</i>) and holds a balance you can look up any time.",
            body="<ul><li><code>revenue = 50000</code>: the name goes on the left, the value on the right.</li>"
                 "<li>After that, write <code>revenue</code> instead of retyping 50000.</li>"
                 "<li>Change the number in one place and everything that uses it updates.</li></ul>",
            code='revenue = 50000\nexpenses = 32000\nprint(revenue)\nprint(expenses)',
            out="50000\n32000",
        ),
        dict(
            h="The four basic data types",
            body="<p>Python decides the type from how you write the value.</p>",
            table=(["Type", "Meaning", "Accounting example", "How to spot it"], [
                ["<code>int</code>", "Whole number", "<code>units_sold = 120</code>", "no decimal point"],
                ["<code>float</code>", "Number with decimals", "<code>unit_price = 45.75</code>", "has a decimal point (even <code>12.0</code>)"],
                ["<code>str</code>", "Text", "<code>customer = \"Nile Foods\"</code>", "inside quotes (even <code>\"500\"</code>)"],
                ["<code>bool</code>", "True or False", "<code>is_paid = True</code>", "capital T / capital F, no quotes"],
            ]),
            say="Point, quotes, or True/False. Those three clues tell you the type.",
        ),
        dict(
            h="Checking and converting types",
            body="<ul><li><code>type(x)</code> tells you what kind of value <code>x</code> holds.</li>"
                 "<li><code>int()</code>, <code>float()</code> and <code>str()</code> convert a value.</li>"
                 "<li><b>Careful:</b> <code>int(888.89)</code> gives <b>888</b>. It <b>chops off</b> the decimals and does <b>not</b> round.</li></ul>",
            code='price = 888.89\nprint(type(price))\nprint(int(price))\nprint(float(7))\nunits = 120\nprint(type(units))',
            out="<class 'float'>\n888\n7.0\n<class 'int'>",
        ),
        dict(
            h="Naming rules",
            body="<p>Names may use letters, digits and <code>_</code>, but can't <b>start</b> with a digit. "
                 "No spaces, no dashes, and no Python keywords like <code>class</code>, <code>if</code> or <code>for</code>. "
                 "<b>Case matters</b>: <code>Revenue</code> and <code>revenue</code> are two different boxes.</p>",
            table=(["Allowed ✓", "Not allowed ✗", "Why not"], [
                ["<code>net_income</code>", "<code>net income</code>", "space"],
                ["<code>total_sales_2025</code>", "<code>2025_sales</code>", "starts with a digit"],
                ["<code>_tax_rate</code>", "<code>net-income</code>", "dash means minus"],
                ["<code>unitPrice</code>", "<code>class</code>", "reserved word"],
            ]),
        ),
        dict(
            h="Changing a variable's value",
            analogy="posting to the cash account. Each transaction updates the same balance.",
            body="<p><code>cash = cash + 500</code> looks impossible in maths. In Python it means: "
                 "<b>work out the right side first</b> (old cash + 500), <b>then store</b> the answer back in <code>cash</code>.</p>",
            code='cash = 1000\ncash = cash + 500   # receive 500\ncash = cash - 200   # pay 200\nprint(cash)',
            out="1300",
        ),
        dict(
            h="Common error: using a variable too early",
            body="<p>Python reads <b>top to bottom</b>. If a line uses <code>units</code> before the line that creates it, "
                 "you get a <b>NameError</b>. The fix is to create the variable first.</p>",
            code='total_cost = 5 * units\nunits = 1000',
            err="NameError", out="NameError: name 'units' is not defined",
        ),
        dict(
            h="Worked example: a mini income statement",
            body="<p>Nile Foods: sales 85,000 EGP, cost of goods sold 51,000, operating expenses 19,500. Work out the gross profit and net income.</p>",
            code='company = "Nile Foods"\nsales = 85000\ncogs = 51000\nop_expenses = 19500\n\ngross_profit = sales - cogs\nnet_income = gross_profit - op_expenses\n\nprint("Company:", company)\nprint("Gross profit:", gross_profit)\nprint("Net income:", net_income)',
            out="Company: Nile Foods\nGross profit: 34000\nNet income: 14500",
            predict=True,
        ),
    ],
    traps=[
        "<code>=</code> stores a value. It doesn't compare (comparing is <code>==</code>, in Week 10).",
        "<code>int(9.99)</code> is <b>9</b>, not 10. Use <code>round()</code> if you want rounding.",
        "<code>\"500\"</code> is a <b>str</b> because it's in quotes, even though it looks like a number.",
        "<code>true</code> in lowercase is not a bool. It must be <code>True</code>.",
        "<code>Revenue</code> and <code>revenue</code> are different variables, so a capital letter typo gives a NameError.",
    ],
    quiz=[
        dict(q="Which is a valid variable name?", code_opts=True,
             opts=["2nd_quarter", "net income", "net_income", "net-income"], a=2,
             why="Names can't start with a digit or contain spaces or dashes."),
        dict(q="What type is <code>45.5</code>?", opts=["int", "float", "str", "bool"], a=1,
             why="A number with a decimal point is a float."),
        dict(q="What is printed?", code='x = 10\nx = x + 5\nprint(x)', opts=["10", "5", "15", "Error"], a=2, check=True,
             why="The right side, 10 + 5 = 15, is worked out first and then stored back in x."),
        dict(q="What is printed?", code='print(int(9.99))', opts=["10", "9", "9.99", "Error"], a=1, check=True,
             why="<code>int()</code> cuts off the decimals. It does not round."),
        dict(q="What type is <code>is_paid = True</code>?", opts=["str", "int", "bool", "float"], a=2,
             why="True and False (capitalised, no quotes) are booleans."),
        dict(q="<code>amount = \"500\"</code>. What type is <code>amount</code>?", opts=["int", "float", "str", "bool"], a=2,
             why="Quotes make it text, even though the characters are digits."),
        dict(q="What is printed?", code='cash = 2000\ncash = cash - 750\ncash = cash + 300\nprint(cash)',
             opts=["2000", "1550", "950", "2300"], a=1, check=True, why="2000 − 750 = 1250, then 1250 + 300 = 1550."),
        dict(q="What happens?", code='Revenue = 100\nprint(revenue)', opts=["100", "revenue", "NameError", "0"], a=2, check=True,
             why="Case matters. <code>revenue</code> (small r) was never created."),
        dict(q="Which value is a float?", code_opts=True, opts=["12", '"12.0"', "12.0", "True"], a=2,
             why="<code>12.0</code> has a decimal point and no quotes. <code>\"12.0\"</code> is text."),
    ],
    paper=[
        dict(kind="trace", q="Fill in a table showing the value of each variable <b>after every line</b>, then write the output.",
             code='stock = 50\nstock = stock + 20\nstock = stock - 35\nsold = 50 - stock\nprint(stock, sold)',
             answer_table=(["After line", "stock", "sold"], [["1", "50", "–"], ["2", "70", "–"], ["3", "35", "–"], ["4", "35", "15"]]),
             answer_out="35 15", lines=5),
        dict(kind="predict", q="Write the four lines this prints.",
             code='a = 250\nb = 250.0\nc = "250"\nd = False\nprint(type(a))\nprint(type(b))\nprint(type(c))\nprint(type(d))',
             answer_out="<class 'int'>\n<class 'float'>\n<class 'str'>\n<class 'bool'>", lines=4),
        dict(kind="explain",
             q="Valid or not? For each name, write ✓ or ✗ and the reason: <code>total sales</code>, <code>vat_2026</code>, <code>2026_vat</code>, <code>Net-Profit</code>, <code>_rate</code>, <code>for</code>.",
             answer_table=(["Name", "Valid?", "Reason"], [
                 ["<code>total sales</code>", "✗", "has a space"], ["<code>vat_2026</code>", "✓", "letters, _ and digits, not starting with a digit"],
                 ["<code>2026_vat</code>", "✗", "starts with a digit"], ["<code>Net-Profit</code>", "✗", "the dash is read as minus"],
                 ["<code>_rate</code>", "✓", "may start with _"], ["<code>for</code>", "✗", "reserved Python word"]]),
             lines=6),
        dict(kind="write",
             q="Petty cash starts at 2,000 EGP. Spend 150 on a taxi and 320.5 on stationery, then top it up with 500. "
               "Write the code that updates <b>one variable</b> step by step and prints the closing balance and its type.",
             solution='petty_cash = 2000\npetty_cash = petty_cash - 150      # taxi\npetty_cash = petty_cash - 320.5    # stationery\npetty_cash = petty_cash + 500      # top-up\nprint("Closing petty cash:", petty_cash)\nprint(type(petty_cash))',
             answer_out="Closing petty cash: 2029.5\n<class 'float'>",
             answer="<p>The type becomes <b>float</b> as soon as a decimal value (320.5) is involved.</p>", lines=7),
        dict(kind="fix", q="This crashes. Name the error and rewrite the program so it works.",
             code='print(profit)\nsales = 9000\ncosts = 6500\nprofit = sales - costs', run=False,
             solution='sales = 9000\ncosts = 6500\nprofit = sales - costs\nprint(profit)', answer_out="2500",
             answer="<p><b>NameError</b>: <code>profit</code> is used before it exists. Python reads top to bottom, so move the print to the end.</p>",
             lines=4),
    ],
)

W07 = dict(
    n=7, lecture=3, slides="31–44",
    title="Arithmetic &amp; Financial Calculations",
    tagline="Operators, order of operations, rounding, and real money maths",
    chips=["+ − * / // % **", "order of operations", "round · max · min · abs", "+= -="],
    big_idea="<code>/</code> always gives a decimal. <code>//</code> keeps the <b>whole part</b> and <code>%</code> gives the <b>leftover</b>. "
             "Python follows <b>brackets → power → × ÷ → + −</b>, and you should <b>round money before you show it</b>.",
    sections=[
        dict(
            h="The arithmetic operators",
            table=(["Operator", "Meaning", "Example", "Result"], [
                ["<code>+</code>", "add", "<code>1200 + 300</code>", "1500"], ["<code>-</code>", "subtract", "<code>1200 - 300</code>", "900"],
                ["<code>*</code>", "multiply", "<code>40 * 25</code>", "1000"], ["<code>/</code>", "divide (always a float)", "<code>7 / 2</code>", "3.5"],
                ["<code>//</code>", "floor division: whole part only", "<code>7 // 2</code>", "3"],
                ["<code>%</code>", "remainder: what's left over", "<code>7 % 2</code>", "1"], ["<code>**</code>", "power", "<code>2 ** 3</code>", "8"],
            ]),
            body="<p>Most of these work like a calculator. The two new ones are <code>//</code> and <code>%</code>. Also, <code>**</code> is power (not <code>^</code>).</p>",
        ),
        dict(
            h="// and %: splitting an amount",
            analogy="changing coins into notes. <code>//</code> counts the full notes and <code>%</code> counts the coins left in your hand.",
            body="<p>1,729 piasters: how many full pounds, and how many piasters are left?</p>",
            code='piasters = 1729\npounds = piasters // 100\nleft = piasters % 100\nprint(pounds, "pounds and", left, "piasters")',
            out="17 pounds and 29 piasters",
            say="Double slash means how many whole times it fits. Percent means what's left over.",
        ),
        dict(
            h="Order of operations",
            body="<ol><li><code>( )</code> brackets</li><li><code>**</code> power</li><li><code>*  /  //  %</code></li><li><code>+  −</code></li></ol>"
                 "<p>When you're unsure, add brackets. It makes the meaning clear to anyone reading it.</p>",
            code='print(10 + 5 * 2)\nprint((10 + 5) * 2)\nprint(2 ** 3 * 10)',
            out="20\n30\n80",
        ),
        dict(
            h="Useful built-in functions",
            body="<ul><li><code>round(x, 2)</code>: round to 2 decimals</li><li><code>max()</code> / <code>min()</code>: the largest and smallest value</li>"
                 "<li><code>abs()</code>: drops the minus sign, which helps when a variance can be either way</li></ul>",
            code='print(round(1234.5678, 2))\nprint(max(200, 450, 1209, 3245))\nprint(min(200, 450, 1209, 3245))\nprint(abs(-343))',
            out="1234.57\n3245\n200\n343",
        ),
        dict(
            h="Shortcut operators",
            body="<p><code>balance += 500</code> is short for <code>balance = balance + 500</code>. The same works for <code>-=</code>, <code>*=</code> and <code>/=</code>. "
                 "You'll use these all the time for running totals.</p>",
            code='balance = 10000\nbalance += 2500   # deposit\nbalance -= 4000   # withdrawal\nbalance *= 1.05   # 5% interest\nprint(round(balance, 2))',
            out="8925.0",
        ),
        dict(
            h="Decimal surprises",
            body="<p>Computers store decimals in binary, so tiny errors can creep in. That's normal and not a bug in your code. "
                 "It's the reason <b>money always gets rounded before you show it</b>.</p>",
            code='print(0.1 + 0.2)\nprint(round(0.1 + 0.2, 2))',
            out="0.30000000000000004\n0.3",
        ),
        dict(
            h="Worked example: invoice with 14% VAT",
            body="<p>3 laptops at 18,500 EGP each, plus 14% VAT. Show the subtotal, the VAT and the total.</p>",
            code='quantity = 3\nunit_price = 18500\nvat_rate = 0.14\n\nsubtotal = quantity * unit_price\nvat = subtotal * vat_rate\ntotal = subtotal + vat\n\nprint("Subtotal:", subtotal)\nprint("VAT:", round(vat, 2))\nprint("Total:", round(total, 2))',
            out="Subtotal: 55500\nVAT: 7770.0\nTotal: 63270.0",
            predict=True,
        ),
        dict(
            h="Worked example: compound interest",
            body="<p>50,000 EGP at 12% a year for 3 years. Formula: <b>amount = P × (1 + r)<sup>n</sup></b>, written as <code>P * (1 + r) ** n</code>.</p>",
            code='principal = 50000\nrate = 0.12\nyears = 3\n\namount = principal * (1 + rate) ** years\ninterest = amount - principal\n\nprint("Final amount:", round(amount, 2))\nprint("Interest earned:", round(interest, 2))',
            out="Final amount: 70246.4\nInterest earned: 20246.4",
            predict=True,
        ),
    ],
    traps=[
        "<code>7 / 2</code> is <b>3.5</b>, and even <code>8 / 2</code> is <b>4.0</b>. Plain division always gives a float.",
        "<code>2 + 3 * 4</code> is <b>14</b>, not 20, because multiplication comes first.",
        "Power is <code>**</code>. <code>^</code> is something else in Python.",
        "<code>-3 ** 2</code> is <b>−9</b>: the power happens first, then the minus.",
        "Showing <code>0.30000000000000004</code> on an invoice looks broken, so round money with <code>round(x, 2)</code>.",
    ],
    quiz=[
        dict(q="What is printed?", code='print(17 // 5)', opts=["3.4", "3", "2", "4"], a=1, check=True, why="// keeps only the whole part of 3.4."),
        dict(q="What is printed?", code='print(17 % 5)', opts=["3", "2", "5", "0"], a=1, check=True, why="5 fits into 17 three times (15), and 2 is left over."),
        dict(q="What is printed?", code='print(2 + 3 * 4)', opts=["20", "14", "24", "9"], a=1, check=True, why="3 × 4 = 12 first, then 2 + 12."),
        dict(q="What is printed?", code='print(10 / 4)', opts=["2", "2.5", "2.0", "3"], a=1, check=True, why="Plain <code>/</code> gives the exact decimal answer."),
        dict(q="What is printed?", code='print(round(1499.456, 2))', opts=["1499.45", "1499.46", "1499.5", "1500"], a=1, check=True,
             why="The third decimal is 6, so the second decimal rounds up."),
        dict(q="What is printed?", code='x = 200\nx -= 50\nx *= 2\nprint(x)', opts=["300", "400", "250", "350"], a=0, check=True,
             why="200 − 50 = 150, then 150 × 2 = 300."),
        dict(q="What is printed?", code='print(2 ** 3 + 1)', opts=["16", "9", "7", "6"], a=1, check=True, why="Power first: 2³ = 8, then + 1."),
        dict(q="Boxes hold 12 items. What is printed?", code='print(100 // 12, 100 % 12)', opts=["8 4", "8.33 0", "4 8", "8 12"], a=0, check=True,
             why="8 full boxes (96 items) and 4 items left over."),
        dict(q="What is printed?", code='print(max(300, 1200, 950) - min(300, 1200, 950))', opts=["900", "250", "1500", "650"], a=0, check=True,
             why="Largest 1200 minus smallest 300. That's the range of the figures."),
    ],
    paper=[
        dict(kind="predict", q="Work out each line by hand. Watch which ones give a decimal.",
             code='print(45 // 7)\nprint(45 % 7)\nprint(45 / 9)\nprint(3 ** 2 * 2)\nprint((8 + 2) * 3 - 4 / 2)',
             answer_out="6\n3\n5.0\n18\n28.0",
             answer="<p><code>45 / 9</code> is <b>5.0</b>, not 5, because <code>/</code> always gives a float. The last line contains a <code>/</code>, so it's a float too.</p>",
             lines=5),
        dict(kind="trace", q="Trace <code>balance</code> after every line, then write the output.",
             code='balance = 4000\nbalance += 1500\nbalance -= 2500\nbalance *= 2\nbalance //= 3\nprint(balance)',
             answer_table=(["After line", "balance"], [["1", "4000"], ["2", "5500"], ["3", "3000"], ["4", "6000"], ["5", "2000"]]),
             answer_out="2000", lines=5),
        dict(kind="write", q="A job took <b>250 minutes</b>. Write code using <code>//</code> and <code>%</code> that prints it as hours and minutes.",
             solution='minutes = 250\nhours = minutes // 60\nleft = minutes % 60\nprint(hours, "hours and", left, "minutes")',
             answer_out="4 hours and 10 minutes", lines=4),
        dict(kind="write",
             q="An item costs 800 EGP. The shop adds a <b>25% markup</b> to get the selling price, then <b>14% VAT</b> on top. "
               "Write the code that prints the selling price, the VAT and the total, with money rounded to 2 decimals.",
             solution='cost = 800\nmarkup_rate = 0.25\nvat_rate = 0.14\n\nprice = cost * (1 + markup_rate)\nvat = price * vat_rate\ntotal = price + vat\n\nprint("Selling price:", price)\nprint("VAT:", round(vat, 2))\nprint("Total:", round(total, 2))',
             answer_out="Selling price: 1000.0\nVAT: 140.0\nTotal: 1140.0",
             answer="<p>By hand: 800 × 1.25 = 1,000; 1,000 × 0.14 = 140; 1,000 + 140 = 1,140.</p>", lines=8),
        dict(kind="predict", q="Order of operations. Be careful with the last one.",
             code='print(10 - 4 - 2)\nprint(10 - (4 - 2))\nprint(2 * 3 ** 2)\nprint(-3 ** 2)',
             answer_out="4\n8\n18\n-9",
             answer="<p>Minus works left to right: (10 − 4) − 2. Power comes before multiplication: 3² = 9, × 2 = 18. "
                    "In <code>-3 ** 2</code> the power happens before the minus, so it's −(9).</p>",
             lines=4),
        dict(kind="explain", q="Your friend's invoice shows <code>0.30000000000000004</code>. In two sentences, explain why, and what they should change.",
             answer="<p>Computers store decimals in binary, which can't hold most decimals exactly, so tiny errors appear. "
                    "That's normal, and the fix is to round money before showing it, e.g. <code>round(total, 2)</code> or an f-string with <code>:.2f</code> (Week 8).</p>",
             lines=4),
    ],
)

W08 = dict(
    n=8, lecture=4, slides="45–56",
    title="Working with Text (Strings)",
    tagline="Joining, cutting and cleaning text, and printing money that looks professional",
    chips=["+ and *", "indexing [0]", "slicing [a:b]", "methods", "f-strings"],
    big_idea="A string is a row of characters, and <b>counting starts at 0</b>. <code>text[a:b]</code> takes from a up to, <b>but not including</b>, b. "
             "For money, use an <b>f-string</b>: <code>f\"{total:,.2f}\"</code> gives <b>63,270.50</b>.",
    sections=[
        dict(
            h="Joining and repeating text",
            body="<ul><li><code>+</code> glues strings together. Add the space <code>\" \"</code> yourself.</li>"
                 "<li><code>*</code> repeats a string, which is handy for drawing lines.</li><li><code>len()</code> counts the characters.</li></ul>",
            code='first = "Sara"\nlast = "Ahmed"\nprint(first + " " + last)\nprint("-" * 30)\nprint(len("Accounting"))',
            out="Sara Ahmed\n------------------------------\n10",
        ),
        dict(
            h="Indexing: picking one character",
            analogy="seat numbers that start at 0. The first seat is 0, and the last seat is also called −1.",
            body="<p>Every character has a position number. Negative numbers count backwards from the end.</p>",
            table=(["Character", "I", "N", "V", "2", "0", "2", "6"], [
                ["index", "0", "1", "2", "3", "4", "5", "6"], ["negative", "-7", "-6", "-5", "-4", "-3", "-2", "-1"]]),
            code='code = "INV2026"\nprint(code[0])\nprint(code[3])\nprint(code[-1])',
            out="I\n2\n6",
        ),
        dict(
            h="Slicing: taking a part",
            body="<ul><li><code>text[start:end]</code> goes from <code>start</code> up to, <b>but not including</b>, <code>end</code>.</li>"
                 "<li>Leave <code>start</code> empty to begin at the start, or leave <code>end</code> empty to go to the end.</li>"
                 "<li>A quick check: <code>end − start</code> = how many characters you get.</li></ul>",
            code='account = "ACC-2026-015"\nprint(account[0:3])\nprint(account[4:8])\nprint(account[-3:])',
            out="ACC\n2026\n015",
            say="The slice stops just before the end number. Four to eight gives four characters.",
        ),
        dict(
            h="Handy string methods",
            body="<p>A method goes after a dot and always needs <code>()</code>. You can <b>chain</b> them, and they run left to right.</p>",
            table=(["Method", "What it does", "Example", "Result"], [
                ["<code>.upper()</code>", "ALL CAPITALS", "<code>\"cash\".upper()</code>", "CASH"],
                ["<code>.lower()</code>", "all small letters", "<code>\"CASH\".lower()</code>", "cash"],
                ["<code>.title()</code>", "Capitalise Each Word", "<code>\"nile foods\".title()</code>", "Nile Foods"],
                ["<code>.strip()</code>", "remove spaces at both ends", "<code>\"  ali  \".strip()</code>", "ali"],
                ["<code>.replace(a, b)</code>", "replace a with b", "<code>\"2025\".replace(\"5\", \"6\")</code>", "2026"],
                ["<code>.count(x)</code>", "how many times x appears", "<code>\"A,B,A\".count(\"A\")</code>", "2"],
            ]),
            code='messy = "  nile foods co.  "\nprint(messy.strip().title())\nprint("cash".upper())',
            out="Nile Foods Co.\nCASH",
        ),
        dict(
            h="f-strings: clean, professional output",
            body="<p>Put <code>f</code> before the opening quote and variables inside <code>{ }</code>. After a colon you can add a format:</p>",
            table=(["Format", "Means", "63270.5 becomes"], [
                ["<code>{x:.2f}</code>", "exactly 2 decimals", "63270.50"], ["<code>{x:,}</code>", "thousands comma", "63,270.5"],
                ["<code>{x:,.2f}</code>", "comma and 2 decimals (money)", "63,270.50"], ["<code>{x:,.0f}</code>", "comma, no decimals", "63,270"],
            ]),
            code='customer = "Nile Foods"\ntotal = 63270.5\nprint(f"Customer: {customer}")\nprint(f"Total: {total:,.2f} EGP")',
            out="Customer: Nile Foods\nTotal: 63,270.50 EGP",
            say="The f stands for format. Curly brackets mean put the value here, and :,.2f makes it look like money.",
        ),
        dict(
            h="Worked example: an invoice summary",
            body="<p>The customer name was typed messily. Clean it up, take the year out of the invoice number, and print a neat summary.</p>",
            code='customer = "  nile foods co.  "\ninvoice_no = "INV-2026-0457"\namount = 18500\nvat = amount * 0.14\n\nname = customer.strip().title()\nyear = invoice_no[4:8]\n\nprint("=" * 30)\nprint(f"Customer: {name}")\nprint(f"Invoice year: {year}")\nprint(f"Amount: {amount:,.2f} EGP")\nprint(f"VAT 14%: {vat:,.2f} EGP")\nprint(f"Total: {amount + vat:,.2f} EGP")\nprint("=" * 30)',
            out="==============================\nCustomer: Nile Foods Co.\nInvoice year: 2026\nAmount: 18,500.00 EGP\nVAT 14%: 2,590.00 EGP\nTotal: 21,090.00 EGP\n==============================",
            predict=True,
        ),
    ],
    traps=[
        "Index 0 is the <b>first</b> character, so <code>name[1]</code> is the second.",
        "The slice end isn't included: <code>\"ACC-2026\"[0:3]</code> is <b>ACC</b>, not ACC-.",
        "<code>\"Total: \" + 500</code> is a <b>TypeError</b> because you can't glue text and a number with +. Use an f-string or <code>str(500)</code>.",
        "Without the <code>()</code>, <code>.upper</code> doesn't run.",
        "Without the <code>f</code> before the quotes, <code>{total}</code> is printed literally, curly brackets and all.",
    ],
    quiz=[
        dict(q="What is printed?", code='name = "Ledger"\nprint(name[0])', opts=["L", "e", "Ledger", "Error"], a=0, check=True,
             why="Indexing starts at 0, so [0] is the first character."),
        dict(q="What is printed?", code='print(len("Cash"))', opts=["3", "4", "5", "Error"], a=1, check=True, why="C-a-s-h has 4 characters."),
        dict(q="What is printed?", code='print(f"{1234.5:,.2f}")', opts=["1234.5", "1,234.5", "1,234.50", "1234.50"], a=2, check=True,
             why="<code>,</code> adds the comma and <code>.2f</code> shows exactly 2 decimals."),
        dict(q="What is printed?", code='code = "INV-2026"\nprint(code[-1])', opts=["I", "6", "2026", "-"], a=1, check=True, why="−1 is always the last character."),
        dict(q="What is printed?", code='print("ACC-2026-015"[4:8])', opts=["-2026", "2026", "2026-", "ACC-"], a=1, check=True,
             why="Positions 4, 5, 6 and 7 (8 isn't included). That's 8 − 4 = 4 characters."),
        dict(q="What is printed?", code='print("ab" * 3)', opts=["ab3", "ababab", "ab ab ab", "Error"], a=1, check=True, why="* repeats the string 3 times with nothing in between."),
        dict(q="What is printed?", code='print("  cash  ".strip().upper())', opts=["  CASH  ", "CASH", "cash", "Cash"], a=1, check=True,
             why="strip removes the spaces, then upper capitalises. Methods run left to right."),
        dict(q="What happens?", code='print("Total: " + 500)', opts=["Total: 500", "Total:500", "TypeError", "NameError"], a=2, check=True,
             why="+ can't join text and a number. Use <code>f\"Total: {500}\"</code> instead."),
        dict(q="What is printed?", code='print("nile foods".title())', opts=["NILE FOODS", "Nile foods", "Nile Foods", "nile Foods"], a=2, check=True,
             why=".title() capitalises the first letter of every word."),
    ],
    paper=[
        dict(kind="predict",
             q="First write the index numbers (positive and negative) under each letter of <code>PAYROLL</code>. Then predict the output.",
             code='s = "PAYROLL"\nprint(s[0])\nprint(s[3])\nprint(s[-1])\nprint(s[2:5])\nprint(s[:3])\nprint(s[-4:])',
             answer_table=(["", "P", "A", "Y", "R", "O", "L", "L"], [["index", "0", "1", "2", "3", "4", "5", "6"], ["negative", "-7", "-6", "-5", "-4", "-3", "-2", "-1"]]),
             answer_out="P\nR\nL\nYRO\nPAY\nROLL", lines=7),
        dict(kind="predict", q="Predict each line. Methods run left to right.",
             code='name = "  ahmed ALI  "\nprint(name.strip())\nprint(name.strip().title())\nprint(name.strip().lower().count("a"))\nprint("2025-Q4".replace("2025", "2026"))',
             answer_out="ahmed ALI\nAhmed Ali\n2\n2026-Q4",
             answer="<p>Line 3: after <code>.lower()</code> it's <i>ahmed ali</i>, which has two a's.</p>", lines=4),
        dict(kind="predict", q="Write each formatted number exactly as Python prints it.",
             code='amount = 98765.4321\nunits = 1500\nprint(f"{amount:.2f}")\nprint(f"{amount:,.2f}")\nprint(f"{amount:,.0f}")\nprint(f"{units:,} units")',
             answer_out="98765.43\n98,765.43\n98,765\n1,500 units", lines=4),
        dict(kind="write",
             q="Given <code>item = \"printer ink\"</code>, <code>qty = 3</code> and <code>price = 425.5</code>, write code that prints the following. Use <code>*</code> for the lines, <code>.title()</code> for the name and an f-string for the money.<pre class='target'>*************************\nPrinter Ink x3 = 1,276.50 EGP\n*************************</pre>",
             solution='item = "printer ink"\nqty = 3\nprice = 425.5\nprint("*" * 25)\nprint(f"{item.title()} x{qty} = {qty * price:,.2f} EGP")\nprint("*" * 25)',
             answer_out="*************************\nPrinter Ink x3 = 1,276.50 EGP\n*************************", lines=6),
        dict(kind="fix", q="This line crashes. Name the error and give <b>two</b> different fixes.",
             code='total = 1500\nprint("Total: " + total + " EGP")', run=False,
             solution='total = 1500\nprint(f"Total: {total} EGP")\nprint("Total: " + str(total) + " EGP")',
             answer_out="Total: 1500 EGP\nTotal: 1500 EGP",
             answer="<p><b>TypeError</b>: + can't join a string and an int. Fix 1 is an f-string. Fix 2 is converting with <code>str()</code>.</p>", lines=3),
        dict(kind="explain", q="With <code>code = \"TAX2026\"</code>, what's the difference between <code>code[3]</code> and <code>code[0:3]</code>?",
             verify='code = "TAX2026"\nprint(code[3])\nprint(code[0:3])', verify_out="2\nTAX",
             answer="<p><code>code[3]</code> is <b>one</b> character, the one at position 3: <b>2</b>. "
                    "<code>code[0:3]</code> is a <b>slice</b> of positions 0, 1 and 2: <b>TAX</b>.</p>", lines=3),
    ],
)

WEEKS_A = [W05, W06, W07, W08]
