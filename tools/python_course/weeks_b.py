"""Weeks 9-11: input, if/else, elif and nested if."""

FLOW_IF = """<svg viewBox="0 0 480 300" class="flow" role="img" aria-label="if/else flowchart">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5c5247"/></marker></defs>
<rect x="195" y="8" width="90" height="32" rx="16" class="f-term"/><text x="240" y="29" class="f-t">Start</text>
<line x1="240" y1="40" x2="240" y2="66" class="f-l" marker-end="url(#ah)"/>
<polygon points="240,68 340,118 240,168 140,118" class="f-dec"/><text x="240" y="114" class="f-t">expenses</text><text x="240" y="131" class="f-t">&gt; budget ?</text>
<line x1="140" y1="118" x2="95" y2="118" class="f-l"/><line x1="95" y1="118" x2="95" y2="196" class="f-l" marker-end="url(#ah)"/><text x="112" y="110" class="f-yes">True</text>
<line x1="340" y1="118" x2="385" y2="118" class="f-l"/><line x1="385" y1="118" x2="385" y2="196" class="f-l" marker-end="url(#ah)"/><text x="368" y="110" class="f-no">False</text>
<rect x="10" y="198" width="170" height="36" rx="6" class="f-box"/><text x="95" y="221" class="f-c">print("Over budget!")</text>
<rect x="300" y="198" width="170" height="36" rx="6" class="f-box"/><text x="385" y="221" class="f-c">print("Within budget")</text>
<line x1="95" y1="234" x2="95" y2="270" class="f-l"/><line x1="95" y1="270" x2="193" y2="270" class="f-l" marker-end="url(#ah)"/>
<line x1="385" y1="234" x2="385" y2="270" class="f-l"/><line x1="385" y1="270" x2="287" y2="270" class="f-l" marker-end="url(#ah)"/>
<rect x="195" y="254" width="90" height="32" rx="16" class="f-term"/><text x="240" y="275" class="f-t">End</text>
</svg>"""

W09 = dict(
    n=9, lecture=5, slides="57–68",
    title="Getting Input from the User",
    tagline="Programs that ask questions, and the conversion you must never forget",
    chips=["input()", "int(input())", "float(input())", "\\n and \\t"],
    big_idea="<code>input()</code> <b>always gives you text</b>, even when the user types 500. "
             "So wrap it: <code>float(input(\"Price: \"))</code>. <code>input</code> runs first, then <code>float</code> converts the text to a number.",
    sections=[
        dict(
            h="input(): ask the user",
            analogy="a cashier asking “name for the receipt?” and writing down exactly what you say.",
            body="<ul><li><code>input(\"message\")</code> shows the message and <b>waits</b> for the user to type and press Enter.</li>"
                 "<li>Whatever they type is stored in the variable on the left.</li><li>End the message with a space so the answer isn't squashed against it.</li></ul>",
            code='name = input("Enter your name: ")\nprint("Welcome,", name)',
            inputs=["Mona"], out="Enter your name: Mona\nWelcome, Mona",
        ),
        dict(
            h="Turning text into numbers",
            body="<p>Numbers the user types arrive as <b>text</b>. Wrap <code>input()</code> in <code>int()</code> for whole numbers "
                 "or in <code>float()</code> for amounts with decimals.</p>",
            code='qty = int(input("Quantity: "))\nprice = float(input("Unit price: "))\nprint("Total:", qty * price)',
            inputs=[4, 250.5], out="Quantity: 4\nUnit price: 250.5\nTotal: 1002.0",
            say="Input hands you a string. If you want to do maths with it, convert it first.",
        ),
        dict(
            h="The classic mistake: forgetting to convert",
            body="<p><code>\"100\" + 50</code> tries to add text to a number, so Python stops with a <b>TypeError</b>. "
                 "The fix is to convert the input before you calculate.</p>",
            code='amount = input("Amount: ")\nprint(amount + 50)',
            inputs=["100"], err="TypeError",
            out='Amount: 100\nTypeError: can only concatenate str (not "int") to str',
        ),
        dict(
            h="Escape sequences",
            body="<p>A backslash gives the next letter a special meaning inside a string:</p>",
            table=(["Write", "Gives you", "Use it for"], [
                ["<code>\\n</code>", "a new line", "a blank line before a total"], ["<code>\\t</code>", "a tab", "lining up columns"],
                ["<code>\\\"</code>", "a quote mark inside a string", "<code>\"He said \\\"paid\\\"\"</code>"]]),
            code='print("Item\\tQty\\tPrice")\nprint("Pen\\t10\\t5.50")\nprint("Line 1\\nLine 2")',
            out="Item\tQty\tPrice\nPen\t10\t5.50\nLine 1\nLine 2",
        ),
        dict(
            h="Worked example: an interactive VAT calculator",
            body="<p>Ask for an item and its net price, then show the 14% VAT and the total in neat columns.</p>",
            code='# Ask for the net price and compute VAT\nitem = input("Item name: ")\nprice = float(input("Net price: "))\nvat_rate = 0.14\n\nvat = price * vat_rate\ntotal = price + vat\n\nprint(f"\\nItem:\\t{item}")\nprint(f"VAT:\\t{vat:,.2f}")\nprint(f"Total:\\t{total:,.2f}")',
            inputs=["Printer", "7500"], out="Item name: Printer\nNet price: 7500\n\nItem:\tPrinter\nVAT:\t1,050.00\nTotal:\t8,550.00",
            predict=True,
        ),
        dict(
            h="Worked example: break-even point",
            body="<p><b>Break-even units = fixed costs ÷ (selling price − variable cost per unit).</b> "
                 "The part in brackets is the <i>contribution margin</i>: what each unit adds towards covering the fixed costs.</p>",
            code='fixed = float(input("Fixed costs: "))\nprice = float(input("Selling price per unit: "))\nvariable = float(input("Variable cost per unit: "))\n\nmargin = price - variable\nbreak_even = fixed / margin\n\nprint(f"Contribution margin: {margin:.2f}")\nprint(f"Break-even units: {break_even:,.0f}")',
            inputs=[60000, 150, 90], out="Fixed costs: 60000\nSelling price per unit: 150\nVariable cost per unit: 90\nContribution margin: 60.00\nBreak-even units: 1,000",
            predict=True,
        ),
    ],
    traps=[
        "<code>type(input(...))</code> is <b>always str</b>.",
        "The order is <code>float(input(\"...\"))</code>. <code>input(float(\"...\"))</code> is backwards and crashes.",
        "<code>int(\"12.5\")</code> is a <b>ValueError</b>, because int can't read a decimal from text. Use <code>float()</code> for money.",
        "New line is <code>\\n</code> with a <b>back</b>slash. <code>/n</code> just prints /n.",
        "If you forget to convert, <code>\"3\" * 2</code> gives <b>33</b> (text repeated), not 6.",
    ],
    quiz=[
        dict(q="<code>x = input(\"Amount: \")</code> and the user types 500. What is <code>type(x)</code>?", opts=["int", "float", "str", "bool"], a=2,
             why="input() always returns text, even when only digits are typed."),
        dict(q="Which line correctly reads a price with decimals?", code_opts=True,
             opts=['price = input(float("Price: "))', 'price = float(input("Price: "))', 'price = float("Price: ")', 'price = input("Price: ") + 0.0'],
             a=1, why="input() reads the text first, then float() converts it."),
        dict(q="Which escape sequence starts a new line?", code_opts=True, opts=["\\t", "\\n", "\\\\", "/n"], a=1, why="\\n is new line. \\t is a tab."),
        dict(q="What happens?", code='print(int("12.5"))', opts=["12", "12.5", "ValueError", "TypeError"], a=2, check=True,
             why="int() can only read whole-number text. For \"12.5\" you need float()."),
        dict(q="The user types 3. What is printed after the prompt?", code='x = input("Qty: ")\nprint(x * 2)',
             opts=["6", "33", "3 3", "TypeError"], a=1, why="x is the text \"3\", and text × 2 repeats it."),
        dict(q="What is between A and B on the screen?", code='print("A\\tB")', opts=["a new line", "a tab gap", "the letters \\t", "nothing"], a=1,
             why="\\t is a tab character, which lines things up in columns."),
        dict(q="How many lines does this print?", code='print("Year 1\\nYear 2\\nYear 3")', opts=["1", "2", "3", "0"], a=2,
             why="Each \\n starts a new line, so three lines from one print."),
        dict(q="What is printed?", code='qty = "4"\nprint(int(qty) * 250)', opts=["4444", "1000", "TypeError", "250250250250"], a=1, check=True,
             why="int(\"4\") is the number 4, so 4 × 250 = 1000."),
    ],
    paper=[
        dict(kind="predict", q="The user types the three values shown. Write <b>everything</b> on the screen, including the prompts and the blank line.",
             code='name = input("Client: ")\nhours = int(input("Hours: "))\nrate = float(input("Rate: "))\nfee = hours * rate\nprint(f"\\n{name}\\t{fee:,.2f}")',
             inputs=["Delta Co", 6, 350],
             answer_out="Client: Delta Co\nHours: 6\nRate: 350\n\nDelta Co\t2,100.00",
             answer="<p>The <code>\\n</code> at the start of the f-string makes an empty line, and <code>\\t</code> puts a tab between the name and the fee.</p>", lines=6),
        dict(kind="fix", q="The user types 12.5 and 4. Why does this crash, and how do you fix it?",
             code='price = input("Price: ")\nqty = input("Qty: ")\nprint(price * qty)', run=False,
             solution='price = float(input("Price: "))\nqty = int(input("Qty: "))\nprint(price * qty)', inputs=[12.5, 4],
             answer_out="Price: 12.5\nQty: 4\n50.0",
             answer="<p>Both values are <b>text</b>, and you can't multiply text by text (<b>TypeError</b>). Convert them: <code>float</code> for the price, <code>int</code> for the quantity.</p>", lines=4),
        dict(kind="write", q="Write a commission calculator: ask for the salesperson's name and their sales, then print their <b>3% commission</b> with a comma and 2 decimals.",
             solution='name = input("Salesperson: ")\nsales = float(input("Sales: "))\ncommission = sales * 0.03\nprint(f"{name} earns {commission:,.2f} EGP commission")',
             inputs=["Karim", 48000], answer_out="Salesperson: Karim\nSales: 48000\nKarim earns 1,440.00 EGP commission", lines=5),
        dict(kind="predict", q="Draw the output. Show where the tab gaps are.",
             code='print("Cash\\t5,000\\nBank\\t12,000")\nprint("He said \\"paid\\"")',
             answer_out='Cash\t5,000\nBank\t12,000\nHe said "paid"', lines=3),
        dict(kind="calc", q="By hand: fixed costs 24,000, selling price 80 per unit, variable cost 50 per unit. Work out the contribution margin and the break-even units. Show your working.",
             verify='fixed = 24000\nprice = 80\nvariable = 50\nmargin = price - variable\nprint(margin)\nprint(fixed / margin)', verify_out="30\n800.0",
             answer="<p>Margin = 80 − 50 = <b>30</b> per unit. Break-even = 24,000 ÷ 30 = <b>800 units</b>. "
                    "Check: 800 × 30 = 24,000, which exactly covers the fixed costs.</p>", lines=4),
    ],
)

W10 = dict(
    n=10, lecture=6, slides="69–80",
    title="Making Decisions: if / else",
    tagline="True/False questions, and running different code depending on the answer",
    chips=["== != > < >= <=", "and · or · not", "if / else", "colon + indent"],
    big_idea="A comparison is a yes/no question that gives <b>True</b> or <b>False</b>. <code>if</code> runs its indented block only when the answer is True, "
             "and <code>else</code> runs when it's False. <b>Colon at the end, indent underneath.</b>",
    sections=[
        dict(
            h="Comparison operators give True or False",
            table=(["Operator", "Meaning", "Example", "Result"], [
                ["<code>==</code>", "equal to", "<code>500 == 500</code>", "True"], ["<code>!=</code>", "not equal to", "<code>500 != 400</code>", "True"],
                ["<code>&gt;</code>", "greater than", "<code>1200 &gt; 1500</code>", "False"], ["<code>&lt;</code>", "less than", "<code>300 &lt; 450</code>", "True"],
                ["<code>&gt;=</code>", "greater than or equal", "<code>1000 &gt;= 1000</code>", "True"], ["<code>&lt;=</code>", "less than or equal", "<code>999 &lt;= 998</code>", "False"]]),
            body="<p><b>Careful:</b> one <code>=</code> <i>stores</i> a value and two <code>==</code> <i>compare</i> two values.</p>",
            code='print(500 == 500)\nprint(1200 > 1500)\nprint(1000 >= 1000)',
            out="True\nFalse\nTrue",
        ),
        dict(
            h="Combining conditions: and / or / not",
            analogy="loan rules at a bank. <b>and</b> means every rule must pass. <b>or</b> means one passing rule is enough. <b>not</b> flips the answer.",
            table=(["Operator", "True when…", "Example", "Result"], [
                ["<code>and</code>", "<b>both</b> are true", "<code>(5 &gt; 3) and (2 &gt; 7)</code>", "False"],
                ["<code>or</code>", "<b>at least one</b> is true", "<code>(5 &gt; 3) or (2 &gt; 7)</code>", "True"],
                ["<code>not</code>", "flips True ↔ False", "<code>not (5 &gt; 3)</code>", "False"]]),
            body="<p>An accounting example: approve credit if <code>(balance &lt; limit) and paid_on_time</code>.</p>",
        ),
        dict(
            h="How if / else works",
            body="<p>Draw it as a flowchart first. The diamond is the question, and each arrow out of it is one possible answer.</p>" + FLOW_IF,
            code='budget = 20000\nexpenses = 23500\n\nif expenses > budget:\n    print("Over budget!")\nelse:\n    print("Within budget")',
            out="Over budget!",
        ),
        dict(
            h="The rules of if",
            body="<ul><li>The <code>if</code> line ends with a <b>colon</b> <code>:</code>.</li><li>The code inside it is <b>indented</b> (4 spaces or Tab).</li>"
                 "<li><code>else</code> has <b>no condition</b>. It runs when the if was False.</li><li>Code that <b>isn't indented</b> runs every time, whatever the answer.</li></ul>",
            code='profit = -1500\n\nif profit >= 0:\n    print("Profit")\n    print("Great month!")\nelse:\n    print("Loss")\nprint("Report finished")',
            out="Loss\nReport finished",
            say="The colon asks the question, the indent is the answer block, and the first line back at the edge runs no matter what.",
        ),
        dict(
            h="Worked example: student loan approval",
            body="<p>The bank grants a loan only if GPA ≥ 3.7 <b>and</b> the student is going to an approved institution.</p>",
            code='gpa = float(input("GPA: "))\napproved = input("Approved? (yes/no): ")\n\nif gpa >= 3.7 and approved == "yes":\n    print("Loan granted")\nelse:\n    print("Loan not granted")',
            inputs=[3.8, "yes"], out="GPA: 3.8\nApproved? (yes/no): yes\nLoan granted",
            predict=True,
        ),
        dict(
            h="Worked example: customer credit limit",
            body="<p>The credit limit is 50,000 EGP. Before accepting an order, check that balance + new order stays within the limit.</p>",
            code='credit_limit = 50000\nbalance = float(input("Current balance: "))\norder = float(input("New order amount: "))\n\nif balance + order <= credit_limit:\n    print("Order approved")\nelse:\n    over = balance + order - credit_limit\n    print(f"Rejected: over the limit by {over:,.2f}")',
            inputs=[42000, 12500], out="Current balance: 42000\nNew order amount: 12500\nRejected: over the limit by 4,500.00",
            predict=True,
        ),
    ],
    traps=[
        "<code>if x = 5:</code> is a SyntaxError. To compare, use <code>==</code>.",
        "Without the colon (<code>if sales &gt; 1000 print(...)</code>) you get a SyntaxError.",
        "If the body isn't indented, you get an IndentationError.",
        "<code>\"Yes\" == \"yes\"</code> is <b>False</b>, because text comparison is case-sensitive.",
        "<code>&gt;</code> vs <code>&gt;=</code>: with <code>hours &gt; 40</code>, exactly 40 hours gives False.",
    ],
    quiz=[
        dict(q="What is printed?", code='print((10 > 5) and (3 > 7))', opts=["True", "False", "10", "Error"], a=1, check=True,
             why="and needs both to be true, and 3 > 7 is False."),
        dict(q="What's wrong with this code?", code='if sales > 1000 print("Bonus")',
             opts=["Nothing", "Missing colon and indentation", "Should use = instead of >", "sales must be text"], a=1,
             why="An if line ends with : and its body goes on the next line, indented."),
        dict(q="What is printed?", code='x = 500\nif x >= 500:\n    print("A")\nelse:\n    print("B")', opts=["A", "B", "A and B", "Nothing"], a=0, check=True,
             why="500 >= 500 is True, so only the if block runs."),
        dict(q="What is printed?", code='print(1000 != 1000)', opts=["True", "False", "1000", "Error"], a=1, check=True, why="They are equal, so not-equal is False."),
        dict(q="What is printed?", code='answer = "Yes"\nif answer == "yes":\n    print("Approved")\nelse:\n    print("Rejected")',
             opts=["Approved", "Rejected", "Yes", "Error"], a=1, check=True, why="\"Yes\" with a capital Y is not equal to \"yes\"."),
        dict(q="What appears on the screen?", code='profit = 0\nif profit > 0:\n    print("Profit")\nelse:\n    print("No profit")\nprint("Done")',
             opts=["Profit, then Done", "No profit, then Done", "Done only", "No profit only"], a=1,
             why="0 > 0 is False, so else runs. Then the unindented Done line runs every time."),
        dict(q="What is printed?", code='member = False\norder = 15000\nprint(member or order > 10000)', opts=["True", "False", "15000", "Error"], a=0, check=True,
             why="or needs only one True, and order > 10000 is True."),
        dict(q="What is printed?", code='print(not (5 > 3) or 2 == 2)', opts=["True", "False", "Error", "2"], a=0, check=True,
             why="not (True) is False, and 2 == 2 is True. False or True is True."),
        dict(q="Which line <b>compares</b> two values?", code_opts=True, opts=["total = 500", "total == 500", "total := 500", "total => 500"], a=1,
             why="== compares. = stores."),
    ],
    paper=[
        dict(kind="predict", q="Write True or False for each line.",
             code='a = 1200\nb = 800\nprint(a > b)\nprint(a == b + 400)\nprint(a < 1000 and b < 1000)\nprint(a < 1000 or b < 1000)\nprint(not a > b)',
             answer_out="True\nTrue\nFalse\nTrue\nFalse", lines=5),
        dict(kind="predict", q="Predict the output. Then write what it would print if <code>hours = 40</code>.",
             code='hours = 46\nif hours > 40:\n    extra = hours - 40\n    print("Overtime hours:", extra)\nelse:\n    print("No overtime")\nprint("Payroll checked")',
             answer_out="Overtime hours: 6\nPayroll checked",
             verify='hours = 40\nif hours > 40:\n    print("Overtime hours:", hours - 40)\nelse:\n    print("No overtime")\nprint("Payroll checked")',
             verify_out="No overtime\nPayroll checked",
             answer="<p>With 40 hours: <code>40 &gt; 40</code> is False, so it prints <b>No overtime</b> and then <b>Payroll checked</b>.</p>", lines=4),
        dict(kind="write",
             q="Draw a flowchart, then write the code. Orders of <b>2,000 EGP or more</b> get free shipping. Smaller orders pay <b>75 EGP</b> shipping. Ask for the order amount and print the total to pay.",
             solution='order = float(input("Order amount: "))\nif order >= 2000:\n    shipping = 0\nelse:\n    shipping = 75\nprint(f"Total to pay: {order + shipping:,.2f}")',
             inputs=[1850], answer_out="Order amount: 1850\nTotal to pay: 1,925.00",
             answer="<p>Flowchart: Start → input order → ◇ <i>order ≥ 2000?</i> → True: shipping = 0 / False: shipping = 75 → print total → End.</p>", lines=7),
        dict(kind="fix", q="Find <b>three</b> mistakes and rewrite it so it also prints the balance when the account isn't empty.",
             code='balance = 300\nif balance = 0\nprint("Empty account")', run=False,
             solution='balance = 300\nif balance == 0:\n    print("Empty account")\nelse:\n    print("Balance:", balance)',
             answer_out="Balance: 300",
             answer="<ol><li><code>=</code> should be <code>==</code></li><li>a colon is missing after the condition</li><li>the print must be indented</li></ol>", lines=5),
        dict(kind="explain",
             q="Write the Python condition for each rule:<br>(a) approve an expense if it's under 5,000 <b>or</b> the manager signed it (<code>manager_signed</code> is True/False)<br>"
               "(b) flag an invoice if it's over 10,000 <b>and</b> not yet paid (<code>is_paid</code>)",
             verify='amount = 12000\nmanager_signed = False\nis_paid = False\nprint(amount < 5000 or manager_signed)\nprint(amount > 10000 and not is_paid)',
             verify_out="False\nTrue",
             answer="<p>(a) <code>amount &lt; 5000 or manager_signed</code><br>(b) <code>amount &gt; 10000 and not is_paid</code></p>", lines=3),
    ],
)

W11 = dict(
    n=11, lecture=7, slides="81–92",
    title="Multiple Conditions: elif &amp; Nested if",
    tagline="More than two choices, why order matters, and progressive tax",
    chips=["elif", "order matters", "nested if", "tax brackets"],
    big_idea="Python checks an <code>if / elif / else</code> chain <b>top to bottom</b> and runs <b>only the first true block</b>, then skips the rest. "
             "That's why the order matters: <b>check the biggest threshold first</b>.",
    sections=[
        dict(
            h="elif: more than two choices",
            analogy="a set of sorting trays. The paper drops into the <b>first</b> tray it fits and stops there.",
            body="<ul><li><code>elif</code> means “else if”. It has its own condition.</li><li>Python checks from top to bottom.</li>"
                 "<li>Only the <b>first</b> true block runs.</li><li><code>else</code> catches everything left over and has no condition.</li></ul>",
            code='amount = 4500\n\nif amount > 10000:\n    print("Major expense")\nelif amount > 1000:\n    print("Moderate expense")\nelse:\n    print("Minor expense")',
            out="Moderate expense",
        ),
        dict(
            h="Order matters!",
            body="<p>If the <b>lowest</b> threshold comes first, it catches everything. Here a 95 gets a C, and the A line can never run:</p>",
            code='grade = 95\n# Wrong: the first check catches everything\nif grade >= 70:\n    print("C")\nelif grade >= 90:\n    print("A")',
            out="C",
            say="Check the highest first. Otherwise the low bar catches everyone.",
        ),
        dict(
            h="Worked example: a grading scale",
            body="<p>90+ A · 80+ B · 70+ C · 60+ D · below 60 F. We don't need <code>grade &lt; 90</code> in the B line: "
                 "if we reach it, the A check has already failed.</p>",
            code='grade = int(input("Enter grade: "))\n\nif grade >= 90:\n    print("A - GPA 4.0")\nelif grade >= 80:\n    print("B - GPA 3.0")\nelif grade >= 70:\n    print("C - GPA 2.0")\nelif grade >= 60:\n    print("D - GPA 1.0")\nelse:\n    print("F - GPA 0.0")',
            inputs=[84], out="Enter grade: 84\nB - GPA 3.0",
            predict=True,
        ),
        dict(
            h="Nested if: a decision inside a decision",
            body="<p>Put an <code>if</code> inside another, indented one more level. Use it when the second question <b>only matters</b> if the first answer was yes. "
                 "Here the order size only matters for members.</p>",
            code='is_member = True\norder = 12000\n\nif is_member:\n    if order > 10000:\n        print("Discount: 15%")\n    else:\n        print("Discount: 5%")\nelse:\n    print("No discount")',
            out="Discount: 15%",
        ),
        dict(
            h="Simplified tax brackets (practice only)",
            body="<p>Progressive tax means each rate applies <b>only to the slice of income inside its band</b>, not to the whole income. "
                 "The fixed amounts (1,500 and 3,750) are the tax already owed on all the lower bands combined.</p>",
            table=(["Annual income (EGP)", "Tax", "Where the fixed part comes from"], [
                ["up to 30,000", "0%", "–"], ["30,001 – 45,000", "10% of the part above 30,000", "–"],
                ["45,001 – 60,000", "1,500 + 15% of the part above 45,000", "10% × 15,000 = 1,500"],
                ["above 60,000", "3,750 + 20% of the part above 60,000", "1,500 + 15% × 15,000 = 3,750"]]),
        ),
        dict(
            h="Worked example: progressive income tax",
            body="<p>Income 50,000 → it's in the 45,001–60,000 band → 1,500 + 15% × (50,000 − 45,000) = 1,500 + 750 = <b>2,250</b>.</p>",
            code='income = float(input("Annual income: "))\n\nif income <= 30000:\n    tax = 0\nelif income <= 45000:\n    tax = (income - 30000) * 0.10\nelif income <= 60000:\n    tax = 1500 + (income - 45000) * 0.15\nelse:\n    tax = 3750 + (income - 60000) * 0.20\n\nprint(f"Tax due: {tax:,.2f} EGP")',
            inputs=[50000], out="Annual income: 50000\nTax due: 2,250.00 EGP",
            predict=True,
        ),
    ],
    traps=[
        "In a chain, <b>exactly one</b> block runs: the first true one, or <code>else</code> if none are true.",
        "Putting the low threshold first makes every later <code>elif</code> unreachable.",
        "<code>else grade &lt; 60:</code> is wrong because <code>else</code> never takes a condition. Use <code>elif</code>.",
        "A nested if needs <b>two</b> levels of indentation, and its else lines up with its own if.",
        "Tax brackets apply to the <b>part above</b> each threshold, not the whole income.",
    ],
    quiz=[
        dict(q="What is printed?", code='score = 85\nif score >= 90:\n    print("A")\nelif score >= 80:\n    print("B")\nelif score >= 70:\n    print("C")',
             opts=["A", "B", "C", "B and C"], a=1, check=True, why="85 >= 80 is the first true condition, so the chain stops there."),
        dict(q="In an if / elif / else chain, how many blocks can run?", opts=["All the true ones", "Exactly one", "Always two", "None"], a=1,
             why="Only the first true block runs, or else if none are true."),
        dict(q="What is printed?", code='is_member = False\norder = 20000\nif is_member:\n    if order > 10000:\n        print("Discount: 15%")\nelse:\n    print("No discount")',
             opts=["Discount: 15%", "Discount: 5%", "No discount", "Error"], a=2, check=True,
             why="The outer if is False, so Python goes straight to its else. The inner if is never checked."),
        dict(q="What is printed?", code='amount = 10000\nif amount > 10000:\n    print("Major")\nelif amount > 1000:\n    print("Moderate")\nelse:\n    print("Minor")',
             opts=["Major", "Moderate", "Minor", "Major and Moderate"], a=1, check=True, why="10000 > 10000 is False (it's equal), and 10000 > 1000 is True."),
        dict(q="What is printed?", code='grade = 95\nif grade >= 70:\n    print("C")\nelif grade >= 90:\n    print("A")',
             opts=["A", "C", "A and C", "Nothing"], a=1, check=True, why="The first check, 95 >= 70, is already True. That's the wrong-order trap."),
        dict(q="With the course's brackets, what is the tax on 45,000?",
             code='income = 45000\nif income <= 30000:\n    tax = 0\nelif income <= 45000:\n    tax = (income - 30000) * 0.10\nelse:\n    tax = -1\nprint(tax)',
             opts=["4500.0", "1500.0", "0", "2250.0"], a=1, check=True, why="45,000 ≤ 45,000, so it's the 10% band: 10% × 15,000 = 1,500."),
        dict(q="Which line is a mistake?", code_opts=True, opts=["elif grade >= 60:", "else:", "else grade < 60:", "if grade >= 90:"], a=2,
             why="else takes no condition."),
        dict(q="What is printed?", code='is_member = True\norder = 8000\nif is_member:\n    if order > 10000:\n        print("Discount: 15%")\n    else:\n        print("Discount: 5%")\nelse:\n    print("No discount")',
             opts=["Discount: 15%", "Discount: 5%", "No discount", "Nothing"], a=1, check=True, why="A member with an order that isn't over 10,000 gets the inner else."),
    ],
    paper=[
        dict(kind="calc", q="Using the grading program in section 3, write the letter each grade gets: <b>60, 79, 80, 100, 59</b>.",
             verify='for grade in [60, 79, 80, 100, 59]:\n    if grade >= 90:\n        print("A")\n    elif grade >= 80:\n        print("B")\n    elif grade >= 70:\n        print("C")\n    elif grade >= 60:\n        print("D")\n    else:\n        print("F")',
             verify_out="D\nC\nB\nA\nF",
             answer_table=(["Grade", "Letter", "First true check"], [["60", "D", "≥ 60"], ["79", "C", "≥ 70"], ["80", "B", "≥ 80"], ["100", "A", "≥ 90"], ["59", "F", "none, so else"]]),
             lines=5),
        dict(kind="calc", q="Using the simplified brackets, work out the tax by hand for incomes of <b>28,000</b>, <b>40,000</b> and <b>72,000</b>. Show which band each falls in.",
             verify='def tax(income):\n    if income <= 30000:\n        return 0\n    elif income <= 45000:\n        return (income - 30000) * 0.10\n    elif income <= 60000:\n        return 1500 + (income - 45000) * 0.15\n    return 3750 + (income - 60000) * 0.20\nfor i in [28000, 40000, 72000]:\n    print(tax(i))',
             verify_out="0\n1000.0\n6150.0",
             answer="<ul><li>28,000: first band, so <b>0</b></li><li>40,000: 10% × (40,000 − 30,000) = <b>1,000</b></li>"
                    "<li>72,000: 3,750 + 20% × (72,000 − 60,000) = 3,750 + 2,400 = <b>6,150</b></li></ul>", lines=5),
        dict(kind="predict", q="Predict the output. Then explain why it isn't Gold, and fix the code.",
             code='sales = 120000\nif sales > 50000:\n    print("Silver")\nelif sales > 100000:\n    print("Gold")\nelse:\n    print("Bronze")',
             answer_out="Silver",
             solution='sales = 120000\nif sales > 100000:\n    print("Gold")\nelif sales > 50000:\n    print("Silver")\nelse:\n    print("Bronze")', solution_out="Gold",
             answer="<p>120,000 > 50,000 is already True, so the chain stops at Silver. Fix: check the <b>higher</b> threshold first.</p>", lines=5),
        dict(kind="write",
             q="Receivables aging: ask how many days since the invoice, then print <b>Current</b> (≤ 30), <b>31-60 days</b>, <b>61-90 days</b>, or <b>Over 90 days: follow up</b>.",
             solution='days = int(input("Days since invoice: "))\nif days <= 30:\n    print("Current")\nelif days <= 60:\n    print("31-60 days")\nelif days <= 90:\n    print("61-90 days")\nelse:\n    print("Over 90 days: follow up")',
             inputs=[75], answer_out="Days since invoice: 75\n61-90 days", lines=8),
        dict(kind="explain",
             q="Rewrite the nested member-discount code from section 4 <b>without nesting</b>, using <code>if / elif / else</code> and <code>and</code>.",
             solution='is_member = True\norder = 12000\nif is_member and order > 10000:\n    print("Discount: 15%")\nelif is_member:\n    print("Discount: 5%")\nelse:\n    print("No discount")',
             answer_out="Discount: 15%",
             answer="<p>The elif only runs if the first check failed, so “member but small order” is covered by just <code>elif is_member</code>.</p>", lines=6),
    ],
)

WEEKS_B = [W09, W10, W11]
