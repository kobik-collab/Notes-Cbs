"""Source for the Applied Micro exam-question solver.
Edit here, then run:  python3 notes/applied-micro/solver/_build.py
It writes solver.json next to this file (build-site.mjs copies it to docs/).

Text mini-syntax (rendered by the site): **bold**, `code`, x^{1/4} superscript, p_x subscript.
Style rule: short words, short sentences. Name the trick, show the algebra lines, stop.
"""
import json, os

N = {}
def choice(id, title, options, short=None, help=None):
    N[id] = dict(type="choice", title=title, short=short or title, help=help,
                 options=[dict(label=l, cue=c, to=t) for (l, c, t) in options])
def recipe(id, tag, title, short=None, spot=(), goal=None, steps=(), traps=(), examples=(), next=(), fig=None, figCaption=None):
    N[id] = dict(type="recipe", tag=tag, title=title, short=short or title, spot=list(spot), goal=goal,
                 steps=[dict(t=s[0], m=list(s[1:])) for s in ((x,) if isinstance(x, str) else x for x in steps)], traps=list(traps),
                 examples=[dict(src=e[0], q=e[1], lines=list(e[2]), ans=e[3]) for e in examples],
                 next=[dict(label=l, to=t) for (l, t) in next], fig=fig, figCaption=figCaption)

# ============================================================ START
choice("start", "What is the question about?", short="Start", help=
"Look at what the question **gives** you. That tells you the topic.", options=[
 ("Consumer choice", "You get a utility function U(x, y) and a budget / prices", "cc"),
 ("Firm costs & perfect competition", "You get TC = … and words like \"perfectly competitive\", \"short run\", \"long run\", \"how many firms\"", "pc"),
 ("Monopoly", "One firm sets the price: \"monopoly\", \"monopolist\", \"price discriminate\", \"price cap\"", "mono"),
 ("Supply & demand market", "You get a demand curve AND a supply curve (equilibrium, elasticity, tax, subsidy)", "sd"),
 ("Externalities & fixing them", "MC_E, MB_E, pollution, smoke, \"socially optimal\", permits, private agreement", "ext"),
 ("Game theory", "A payoff matrix with two players", "game"),
 ("Experiments & explain-in-words questions", "\"In class we played…\", \"use your economic intuition\", no numbers to compute", "disc"),
 ("None of these fit", "A new kind of question you haven't seen", "edge"),
])

# ============================================================ CONSUMER CHOICE
choice("cc", "Consumer choice: what does the utility function look like?", short="Consumer choice", help=
"The **shape** of U decides the method. Find U in the question and match it below.", options=[
 ("U = x^{a} · y^{b}  (multiplied, with powers)", "Cobb-Douglas. e.g. U = x^{1/4}·y^{3/4}, U = x^{0.5}·y^{0.5}", "cc-cd"),
 ("U = a·x + b·y  (added, no powers)", "Perfect substitutes. e.g. U = 4x + 2y, U = x + 3y", "cc-subs"),
 ("U = min{a·x, b·y}", "Perfect complements. e.g. U = min{x, 4y}", "cc-comp"),
 ("They ask for MU or MRS", "\"Calculate the marginal utility\", \"derive the MRS\"", "cc-mu"),
 ("They give you a bundle: \"is it optimal?\"", "\"Martin is considering x = 12 and y = 4…\"", "cc-check"),
 ("\"What price makes them switch?\"", "\"minimum price that would push Jacob to only consume x\"", "cc-switch"),
])

recipe("cc-cd", "Consumer choice", "Optimal bundle with Cobb-Douglas: U = x^{a} · y^{b}", short="Cobb-Douglas",
 spot=["U has x and y **multiplied**, each with a power: U = x^{a}·y^{b}",
       "You get a budget M (or I) and prices p_x, p_y"],
 goal="How much x and y the person buys (x*, y*).",
 steps=[("The shortcut: the powers tell you the **share of money** spent on each good.",
         "share on x = a / (a + b)", "share on y = b / (a + b)"),
        ("Money on each good = share × budget. Then divide by the price.",
         "x* = [a/(a+b)] · M / p_x", "y* = [b/(a+b)] · M / p_y"),
        ("Check: p_x·x* + p_y·y* = M. If yes, you're done."),
        ("If they want you to **show the method**: set MRS = p_x / p_y, solve for y in terms of x, put it in the budget.",
         "MRS = MU_x / MU_y = (a·y) / (b·x)", "(a·y)/(b·x) = p_x/p_y  →  y = (b/a)·(p_x/p_y)·x  →  into budget")],
 traps=["If a + b = 1 the shares are just a and b. If not (e.g. U = x²y), divide by a + b.",
        "A price change of y does **not** change x* (only y* moves). That's a Cobb-Douglas special feature — say it if asked.",
        "Write the share as a fraction, then divide by the **price** of that good, not the other one."],
 examples=[("Retake 2025/26 · Q1 A",
   "U = x^{1/4} · y^{3/4}, budget M = 80, p_x = 4, p_y = 2. Find the optimal bundle.",
   ["Shares: x gets 1/4, y gets 3/4 (they add to 1)",
    "Money on x = ¼ · 80 = 20  →  x* = 20 / 4 = 5",
    "Money on y = ¾ · 80 = 60  →  y* = 60 / 2 = 30",
    "Check: 4·5 + 2·30 = 20 + 60 = 80 ✓"], "x* = 5, y* = 30"),
  ("Retake 2025/26 · Q1 B",
   "Same Anna, but now p_y = 4.",
   ["Money on x is still 20  →  x* = 20 / 4 = 5 (unchanged)",
    "Money on y is still 60  →  y* = 60 / 4 = 15"], "x* = 5, y* = 15"),
  ("Retake 2024/25 · Q2 C",
   "U = x^{0.75} · y^{0.25}, budget 1200, p_x = 60, p_y = 30. Find the optimal bundle.",
   ["x* = 0.75 · 1200 / 60 = 900 / 60 = 15",
    "y* = 0.25 · 1200 / 30 = 300 / 30 = 10"], "x* = 15, y* = 10")],
 next=[("Derive MU and MRS", "cc-mu"), ("Is a given bundle optimal?", "cc-check")],
 fig="l4-utility-max.png", figCaption="The optimum is where the indifference curve just touches the budget line (MRS = price ratio).")

recipe("cc-subs", "Consumer choice", "Optimal bundle with perfect substitutes: U = a·x + b·y", short="Perfect substitutes",
 spot=["U has x and y **added**, no powers: U = 4x + 2y, U = x + 3y"],
 goal="Which good they buy (usually only one!) and how much.",
 steps=[("Find the **bang per buck** of each good = MU / price. Here MU is just the number in front.",
         "x: a / p_x", "y: b / p_y"),
        ("The good with the **bigger** bang per buck wins. Spend **all** the money on it.",
         "winner = M / its price,  loser = 0"),
        ("If they are **equal**: any bundle on the budget line is optimal. Say that.")],
 traps=["Do **not** use the Cobb-Douglas share trick or MRS = price ratio here — you get a corner (one good = 0).",
        "A price rise of the winning good can cut its quantity without making them switch. Say both: \"buys less x, still no y\".",
        "Tie (equal bang per buck) → \"indifferent, any point on the budget line\" — don't pick one number."],
 examples=[("Retake 2025/26 · Q1 C",
   "Jacob: U = x + 3y, M = 80, p_x = 4, p_y = 2. Find the optimal bundle.",
   ["x: 1 / 4 = 0.25", "y: 3 / 2 = 1.5  →  y wins",
    "y* = 80 / 2 = 40, x* = 0"], "x* = 0, y* = 40"),
  ("Retake 2025/26 · Q1 D",
   "Same Jacob, p_y rises to 4.",
   ["x: 1/4 = 0.25", "y: 3/4 = 0.75  →  y still wins",
    "y* = 80 / 4 = 20, x* = 0"], "x* = 0, y* = 20 — the price rise did not make him buy any vegetables"),
  ("Regular 2024/25 · Q1 A–B",
   "Anna: U = 4x + 2y, budget 100. (A) p_x = 1, p_y = 1. (B) p_x = 1.5.",
   ["A: x: 4/1 = 4, y: 2/1 = 2 → x wins → x* = 100, y* = 0",
    "B: x: 4/1.5 ≈ 2.67, y: 2 → x still wins → x* = 100/1.5 ≈ 66.67, y* = 0"],
   "A: (100, 0). B: (66.67, 0) — less junk food, but still no healthy food")],
 next=[("\"What price makes them switch?\"", "cc-switch")],
 fig="l4-preference-types.png", figCaption="Substitutes = straight indifference curves → you end up in a corner.")

recipe("cc-comp", "Consumer choice", "Optimal bundle with perfect complements: U = min{a·x, b·y}", short="Perfect complements",
 spot=["U = min{ … , … }"],
 goal="The bundle where they buy the goods in a fixed ratio.",
 steps=[("Set the two parts inside min equal. That is the ratio they always buy in.",
         "a·x = b·y"),
        ("Put that ratio into the budget and solve.",
         "p_x·x + p_y·y = M")],
 traps=["Raising the price of one good makes them buy **less of both** — they move together.",
        "So taxing one good can never raise consumption of its complement."],
 examples=[("Regular 2024/25 · Q1 D",
   "Mark: U = min{x, 4y}, budget 100. p_x goes from 1 to 1.5 (p_y = 1). Does junk food (x) fall? Does healthy food (y) rise?",
   ["Ratio: x = 4y",
    "Before: 4y + y = 100 → y = 20, x = 80",
    "After: 1.5·(4y) + y = 100 → 7y = 100 → y ≈ 14.29, x ≈ 57.14"],
   "Junk food falls (80 → 57), but healthy food **also** falls (20 → 14) — the policy fails on healthy food")],
 next=[("Perfect substitutes instead", "cc-subs")])

recipe("cc-mu", "Consumer choice", "Find MU_x, MU_y and the MRS", short="MU & MRS",
 spot=["\"Calculate the marginal utility\"", "\"derive the MRS showing all steps\""],
 goal="MU_x, MU_y (formulas) and MRS = MU_x / MU_y.",
 steps=[("MU_x: take the derivative of U with respect to x. Treat y like a number.",
         "power rule: x^{a} → a·x^{a−1}"),
        ("MU_y: same, with respect to y."),
        ("MRS = MU_x / MU_y. Cancel what you can.",
         "for U = x^{a}·y^{b}:  MRS = (a·y) / (b·x)"),
        ("Say what it means: MU_x = extra happiness from one more x. MRS = how many y they'd give up for one more x.")],
 traps=["Negative powers are fine: x^{−0.25} = 1 / x^{0.25}.",
        "MU falls as you get more of the good (diminishing MU). They often ask you to explain this with two numbers."],
 examples=[("Retake 2024/25 · Q2 A",
   "U = x^{0.75} · y^{0.25}. Find MU_x, MU_y and the MRS.",
   ["MU_x = 0.75 · x^{−0.25} · y^{0.25}",
    "MU_y = 0.25 · x^{0.75} · y^{−0.75}",
    "MRS = MU_x / MU_y = (0.75 · y) / (0.25 · x) = 3y / x"], "MRS = 3y / x"),
  ("Regular 2024/25 · Q1 E",
   "U = x^{0.5}·y^{0.5}. Amalia has x = 25, Lone has x = 64, both y = 1. MU_x for each?",
   ["MU_x = 0.5 · x^{−0.5} · y^{0.5} = 0.5 · √y / √x",
    "Amalia: 0.5 · 1 / 5 = 0.10", "Lone: 0.5 · 1 / 8 = 0.0625"],
   "0.10 vs 0.0625 — Lone already has more x, so one more unit adds less (diminishing MU)")],
 next=[("Is a given bundle optimal?", "cc-check"), ("Cobb-Douglas optimal bundle", "cc-cd")])

recipe("cc-check", "Consumer choice", "Is this bundle optimal?", short="Check a bundle",
 spot=["They give you a bundle (x = …, y = …) and ask if it's affordable / optimal"],
 goal="Two checks: (1) does it cost exactly the budget? (2) does MRS = p_x / p_y?",
 steps=[("Cost of the bundle = p_x·x + p_y·y. Compare with M.",
         "< M: money left over (not optimal)", "> M: can't afford it", "= M: on the budget line"),
        ("Compute MRS at that bundle and compare with p_x / p_y.",
         "MRS = p_x / p_y → optimal",
         "MRS < p_x / p_y → x is too expensive for what it gives → buy less x, more y",
         "MRS > p_x / p_y → buy more x, less y"),
        ("Give the real optimum if you can (Cobb-Douglas shortcut).")],
 examples=[("Retake 2024/25 · Q2 B",
   "U = x^{0.75}·y^{0.25}, budget 1200, p_x = 90, p_y = 30. Is x = 12, y = 4 optimal?",
   ["Cost: 90·12 + 30·4 = 1080 + 120 = 1200 → exactly the budget",
    "MRS = 3y / x = 3·4 / 12 = 1", "p_x / p_y = 90 / 30 = 3",
    "1 < 3 → not optimal: buy less x, more y",
    "Real optimum: x* = 0.75·1200/90 = 10, y* = 0.25·1200/30 = 10"],
   "Affordable (costs exactly 1200), but not optimal. Optimum is (10, 10)")],
 next=[("Derive MU and MRS", "cc-mu")])

recipe("cc-switch", "Consumer choice", "\"What price makes them switch good?\" (substitutes)", short="Switch price",
 spot=["Perfect substitutes (U = a·x + b·y)", "\"minimum price of y that would push them to only consume x\""],
 goal="The price where the other good's bang per buck becomes bigger.",
 steps=[("Write: they switch to x when x's bang per buck beats y's.",
         "a / p_x > b / p_y"),
        ("Put in the numbers you know and solve for the unknown price."),
        ("At exact equality they are indifferent. If they ask for \"only x\" in integers, go one step past the tie.")],
 examples=[("Retake 2025/26 · Q1 E",
   "Jacob: U = x + 3y, p_x = 4. Smallest integer p_y that makes him buy only x?",
   ["Only x when 1/4 > 3/p_y", "→ p_y > 12",
    "At p_y = 12 it's a tie (indifferent)"], "p_y = 13")],
 next=[("Perfect substitutes", "cc-subs")])

# ============================================================ PERFECT COMPETITION
choice("pc", "Firm costs & perfect competition: what are they asking?", short="Perfect competition", options=[
 ("Cost functions from TC", "\"What is AC, FC, VC, AVC, MC?\"", "pc-costs"),
 ("Short run: how much to produce, profit, shut down?", "\"price in the short run is …\", \"produce or shut down\"", "pc-sr"),
 ("How many firms?", "Market demand given + you know each firm's q", "pc-nfirms"),
 ("Long run equilibrium", "\"long run\", \"more or less firms\", \"long-run price\"", "pc-lr"),
])

recipe("pc-costs", "Firm costs", "Get FC, VC, AC, AVC, MC from TC", short="Cost functions",
 spot=["TC = … is given (e.g. TC = q² + 4q + 16, TC = 10Q)"],
 goal="Five formulas.",
 steps=[("**FC** = the part of TC with no q in it.", "TC = q² + 4q + 16 → FC = 16"),
        ("**VC** = the rest (everything with q).", "VC = q² + 4q"),
        ("**AC** = TC / q.  **AVC** = VC / q.", "AC = q + 4 + 16/q", "AVC = q + 4"),
        ("**MC** = derivative of TC.", "MC = 2q + 4")],
 traps=["If there's no number alone in TC (e.g. TC = 10Q), FC = 0 and AC = AVC = MC.",
        "MC comes from TC, not from AC."],
 examples=[("Retake 2025/26 · Q2 A", "TC = q² + 4q + 16. Find AC, FC, VC, AVC, MC.",
   ["FC = 16", "VC = q² + 4q", "AC = q + 4 + 16/q", "AVC = q + 4", "MC = 2q + 4"], None),
  ("Retake 2024/25 · Q1 A", "Monopolist Starfly: TC = 10Q. Find AC, MC, AVC, FC.",
   ["FC = 0", "AC = AVC = 10Q/Q = 10", "MC = 10"], "AC = MC = AVC = 10, FC = 0")],
 next=[("Short run: produce or shut down?", "pc-sr")], fig="l6-cost-curves.png",
 figCaption="MC cuts AVC and AC at their lowest points.")

recipe("pc-sr", "Perfect competition", "Short run: quantity, profit, produce or shut down?", short="Short run",
 spot=["\"perfectly competitive\" + a price (\"p_SR = 10\")", "TC given"],
 goal="q*, profit, and whether the firm keeps producing.",
 steps=[("Price taker → set **p = MC** and solve for q.", "p = MC → q*"),
        ("Profit = p·q − TC(q).", "π = p·q* − TC(q*)"),
        ("Shut down only if **p < min AVC**. Losing money is OK in the short run if price covers AVC (you lose less than FC).")],
 traps=["A negative profit does **not** mean shut down. Compare p with min AVC.",
        "Min AVC: if AVC = q + 4, its lowest value is 4 (at q = 0)."],
 examples=[("Retake 2025/26 · Q2 B", "TC = q² + 4q + 16, short-run price p = 10. Find q, profit. Produce or shut down?",
   ["p = MC: 10 = 2q + 4 → q = 3",
    "π = 10·3 − (9 + 12 + 16) = 30 − 37 = −7",
    "min AVC = 4 < 10 → keep producing (loses 7, would lose 16 if shut)"],
   "q = 3, profit = −7, keep producing")],
 next=[("How many firms?", "pc-nfirms"), ("Long run", "pc-lr")], fig="l6-profit-max.png")

recipe("pc-nfirms", "Perfect competition", "How many firms are in the market?", short="Number of firms",
 spot=["Market demand Q = … is given", "You know the price and each firm's q"],
 goal="n = market quantity ÷ quantity per firm.",
 steps=[("Put the price into market demand → total Q."),
        ("Divide by one firm's q.", "n = Q / q")],
 examples=[("Retake 2025/26 · Q2 C", "Demand Q = 40 − p, p = 10, each firm makes q = 3.",
   ["Q = 40 − 10 = 30", "n = 30 / 3 = 10"], "10 firms")],
 next=[("Long run", "pc-lr")])

recipe("pc-lr", "Perfect competition", "Long run: price, firm size, number of firms", short="Long run",
 spot=["\"long run\"", "\"will there be more or fewer firms?\""],
 goal="Long-run price = **min AC**, profit = 0.",
 steps=[("Direction: short-run profit > 0 → firms **enter**. Profit < 0 → firms **leave**."),
        ("Find min AC: set **MC = AC** (or dAC/dq = 0) and solve for q.", "MC = AC → q_LR"),
        ("Long-run price = AC at that q."),
        ("Total Q from market demand at that price. n = Q / q_LR. Profit = 0 (check it).")],
 traps=["Don't keep the short-run number of firms — it changes.",
        "If TC has no FC and constant MC, min AC = MC."],
 examples=[("Retake 2025/26 · Q2 D–E", "TC = q² + 4q + 16, demand Q = 40 − p. Long run?",
   ["Short run profit was −7 → firms leave",
    "MC = AC: 2q + 4 = q + 4 + 16/q → q = 16/q → q = 4",
    "p = AC(4) = 4 + 4 + 4 = 12",
    "Q = 40 − 12 = 28 → n = 28 / 4 = 7",
    "π = 12·4 − (16 + 16 + 16) = 0 ✓"], "p = 12, q = 4, 7 firms, profit 0")],
 fig="l7-lr-equilibrium.png")

# ============================================================ MONOPOLY
choice("mono", "Monopoly: what are they asking?", short="Monopoly", help=
"Monopoly = **one** seller. It does **not** use p = MC. It uses **MR = MC** and then reads the price off the demand curve.", options=[
 ("Basic: quantity, price, profit", "Demand + TC given, \"find optimal quantity and price\"", "mono-basic"),
 ("Two markets: price discrimination", "Two demand curves (e.g. Rural & Urban), \"can price discriminate\"", "mono-pd"),
 ("Consumer surplus, producer surplus, deadweight loss", "\"CS, PS, DWL from the market being monopolistic\"", "mono-welfare"),
 ("Price cap", "\"cannot charge more than …\", \"price ceiling\"", "mono-cap"),
 ("Subsidy so it produces the competitive amount", "\"subsidize the monopolist… as much as a perfectly competitive market\"", "mono-subsidy"),
 ("Elasticity: which market is more inelastic?", "\"slope of the demand curve\", \"more inelastic\"", "mono-elast"),
 ("Cost functions from TC", "\"AC, MC, AVC, FC of the company\"", "pc-costs"),
])

recipe("mono-basic", "Monopoly", "Monopoly: quantity, price, profit (MR = MC)", short="MR = MC",
 spot=["\"monopoly\" / \"monopolist\"", "Inverse demand p = a − b·Q and TC given",
       "**No supply curve?** Fine — the monopolist's MC comes from TC"],
 goal="Q*, P*, profit.",
 steps=[("MR: same start as demand, **double** the slope.", "p = a − b·Q  →  MR = a − 2b·Q"),
        ("MC = derivative of TC.", "TC = 14Q → MC = 14"),
        ("Set MR = MC, solve for Q*."),
        ("Put Q* into **demand** (not MR!) to get P*."),
        ("Profit = P*·Q* − TC(Q*).")],
 traps=["P = MC is the **competition** rule. Monopoly uses MR = MC.",
        "Read the price from the **demand** curve, never from MR.",
        "If demand is given as Q = … (direct), flip it to p = … first."],
 examples=[("Retake 2024/25 · Q1 B", "Starfly: p = 100 − Q, TC = 10Q.",
   ["MR = 100 − 2Q, MC = 10", "100 − 2Q = 10 → Q* = 45", "P* = 100 − 45 = 55",
    "π = 55·45 − 10·45 = 2475 − 450 = 2025"], "Q* = 45, P* = 55, profit = 2025"),
  ("Regular 2025/26 · Q1 B (Rural market)", "P_R = 22 − 2Q_R, TC_R = 14Q_R.",
   ["MR = 22 − 4Q, MC = 14", "22 − 4Q = 14 → Q = 2", "P = 22 − 2·2 = 18",
    "π = 18·2 − 14·2 = 36 − 28 = 8"], "Q = 2, P = 18, profit = 8")],
 next=[("Two markets (price discrimination)", "mono-pd"), ("CS, PS, DWL", "mono-welfare")],
 fig="l10-monopoly.png", figCaption="Q where MR meets MC, then go UP to the demand curve for the price.")

recipe("mono-pd", "Monopoly", "Price discrimination across two markets", short="Two markets",
 spot=["Two demand curves (two groups/markets) and \"the monopolist can price discriminate\""],
 goal="Q, P, profit in **each** market.",
 steps=[("Treat each market as its **own** monopoly."),
        ("In each: MR = MC → Q, then demand → P, then profit.", "market 1: MR_1 = MC_1", "market 2: MR_2 = MC_2"),
        ("Total profit = sum of the two (if asked)."),
        ("Sanity check: the **more inelastic** market gets the **higher** price (when MC is the same).")],
 traps=["Don't add the demand curves together — that's for one uniform price.",
        "Each market can have its own MC (different TC)."],
 examples=[("Regular 2025/26 · Q1 B", "Rural: P_R = 22 − 2Q_R, TC_R = 14Q_R. Urban: P_U = 20 − Q_U, TC_U = 4Q_U.",
   ["Rural: 22 − 4Q = 14 → Q = 2, P = 18, π = 36 − 28 = 8",
    "Urban: 20 − 2Q = 4 → Q = 8, P = 12, π = 96 − 32 = 64"],
   "Rural (2, 18, 8) · Urban (8, 12, 64)")],
 next=[("CS, PS, DWL", "mono-welfare"), ("Price cap", "mono-cap")], fig="l11-price-discrimination.png")

recipe("mono-welfare", "Monopoly", "Monopoly: CS, PS, DWL", short="CS / PS / DWL",
 spot=["\"consumer surplus\", \"producer surplus\", \"deadweight loss\" after a monopoly question"],
 goal="Three areas on the graph.",
 steps=[("**CS** = triangle under demand, above P*.", "CS = ½ · (top of demand − P*) · Q*"),
        ("**PS** = area above MC, below P*. With flat MC it's a rectangle (= profit if no FC).", "PS = (P* − MC) · Q*"),
        ("**DWL**: first find the competitive Q (where demand = MC).", "P = MC → Q_c"),
        ("DWL = triangle between Q* and Q_c.", "DWL = ½ · (P* − MC) · (Q_c − Q*)")],
 traps=["\"Top of demand\" = price where Q = 0 (the number alone in p = a − bQ).",
        "Government revenue = 0 unless there's a tax."],
 examples=[("Retake 2024/25 · Q1 C", "Starfly: p = 100 − Q, MC = 10, Q* = 45, P* = 55.",
   ["CS = ½ · (100 − 55) · 45 = 1012.5", "PS = (55 − 10) · 45 = 2025",
    "Competitive: 100 − Q = 10 → Q_c = 90",
    "DWL = ½ · (55 − 10) · (90 − 45) = 1012.5"], "CS = 1012.5, PS = 2025, Gov = 0, DWL = 1012.5"),
  ("Regular 2025/26 · Q1 C", "Rural (Q = 2, P = 18, MC = 14, top = 22). Urban (Q = 8, P = 12, MC = 4, top = 20).",
   ["Rural: CS = ½·(22 − 18)·2 = 4, PS = (18 − 14)·2 = 8",
    "Urban: CS = ½·(20 − 12)·8 = 32, PS = (12 − 4)·8 = 64"], "Rural CS 4, PS 8 · Urban CS 32, PS 64")],
 fig="l8-deadweight.png")

recipe("mono-cap", "Monopoly", "Price cap on a monopolist", short="Price cap",
 spot=["\"price cap\", \"cannot charge more than …\""],
 goal="What the monopolist does under the cap, and what happens to CS.",
 steps=[("Under the cap, demand becomes **flat** at the cap. For those units, MR = the cap."),
        ("**Cap below MC** → each unit loses money → it sells **nothing** → CS = 0."),
        ("**Cap between MC and old price** → it sells the Q from demand at the cap → more Q, more CS."),
        ("**Best cap for consumers = MC** (the competitive price). Q from demand at p = MC.")],
 traps=["Always ask: how does the monopolist **react**? A cap that looks generous can kill the market."],
 examples=[("Regular 2025/26 · Q1 D–E", "Rural: P = 22 − 2Q, MC = 14, now P = 18. Cap rural price at the urban price (12). Good idea? Best cap?",
   ["12 < MC 14 → loses 2 per unit → sells nothing → CS goes from 4 to 0 ✗",
    "Best cap = MC = 14: 14 = 22 − 2Q → Q = 4",
    "CS = ½ · (22 − 14) · 4 = 16"], "Cap at 12 backfires (CS = 0). Best cap is 14 → CS = 16")])

recipe("mono-subsidy", "Monopoly", "Subsidy that makes a monopolist produce the competitive Q", short="Subsidy to monopolist",
 spot=["\"subsidize the monopolist\", \"produce as much as a perfectly competitive market\""],
 goal="The per-unit subsidy s, its cost, and the welfare effect.",
 steps=[("Find the competitive Q_c (demand = MC)."),
        ("With a subsidy the firm gets p + s per unit, so it sets **MR + s = MC**. Put in Q_c, solve for s.", "MR(Q_c) + s = MC"),
        ("Cost to government = s · Q_c."),
        ("Welfare = CS + PS − subsidy cost. Compare with no subsidy.")],
 examples=[("Retake 2024/25 · Q1 D–E", "Starfly: p = 100 − Q, MC = 10.",
   ["Q_c: 100 − Q = 10 → Q_c = 90",
    "MR + s = MC: (100 − 2·90) + s = 10 → s = 90",
    "Cost = 90 · 90 = 8100; price paid = 100 − 90 = 10",
    "With subsidy: CS = ½·90·90 = 4050, PS = (10 + 90 − 10)·90 = 8100, minus 8100 → W = 4050",
    "Without: CS + PS = 1012.5 + 2025 = 3037.5"],
   "s = 90, costs 8100. Welfare rises by 1012.5 (the old DWL) — so yes, if the goal is total welfare")])

recipe("mono-elast", "Monopoly", "Slopes & which market is more inelastic", short="Which is inelastic?",
 spot=["\"compute the slope of the demand curve (ΔQ/ΔP)\"", "\"which consumers are more inelastic?\""],
 goal="The slopes, then a comparison of elasticity.",
 steps=[("Flip each demand to Q = … and read the slope ΔQ/ΔP.", "P = 22 − 2Q → Q = 11 − P/2 → slope −½"),
        ("Elasticity = slope · P/Q. Slope alone is **not** elasticity."),
        ("Compare at the **same price** P (or at each market's chosen price). Smaller |ε| = more inelastic.")],
 traps=["\"Steeper\" depends on the axis. Use the elasticity formula, not the look of the graph.",
        "Elastic = buyers react a lot (|ε| > 1). Inelastic = they barely react (|ε| < 1)."],
 examples=[("Regular 2025/26 · Q1 A", "Rural: P = 22 − 2Q. Urban: P = 20 − Q.",
   ["Rural: Q = 11 − P/2 → slope −½", "Urban: Q = 20 − P → slope −1",
    "At the same P: |ε_R| = P/(22 − P), |ε_U| = P/(20 − P)",
    "22 − P > 20 − P → |ε_R| smaller"], "Rural consumers are more inelastic (e.g. fewer other things to do)")],
 next=[("Elasticity in a normal market", "sd-elast")])

# ============================================================ SUPPLY & DEMAND
choice("sd", "Supply & demand market: what are they asking?", short="Supply & demand", options=[
 ("Equilibrium price and quantity", "\"What is the equilibrium price and quantity?\"", "sd-eq"),
 ("Elasticity", "\"elasticity of demand / supply at the equilibrium\"", "sd-elast"),
 ("A tax", "\"tax on consumers / producers\", τ = …, t = …", "sd-tax"),
 ("A subsidy", "\"per-unit subsidy s = …\"", "sd-subsidy"),
 ("CS, PS, DWL after a tax/subsidy", "\"how much consumer surplus do consumers lose\", \"deadweight loss\"", "sd-welfare"),
 ("Who pays the tax? (explain)", "Tax on consumers vs producers, \"which consumers pay the larger share\"", "sd-incidence"),
])

recipe("sd-eq", "Supply & demand", "Market equilibrium", short="Equilibrium",
 spot=["A demand and a supply curve"],
 goal="P* and Q*.",
 steps=[("Make both curves the **same form**: both p = … or both Q = …"),
        ("Set them equal, solve."),
        ("Put the answer back into either curve.")],
 traps=["Direct (Q = …) vs inverse (p = …). Mixing them is the #1 mistake.",
        "Fractions like Q = 20 − ½P: just solve; or multiply by 2 first."],
 examples=[("Regular 2025/26 · Q2 A", "Demand Q = 20 − ½P, supply Q = ½P − 2.",
   ["20 − ½P = ½P − 2", "22 = P", "Q = 20 − 11 = 9"], "P* = 22, Q* = 9"),
  ("Regular 2024/25 · Q2 A", "Inverse demand p = 200 − 2Q, inverse supply p = 2Q.",
   ["200 − 2Q = 2Q → Q = 50", "p = 2·50 = 100"], "Q* = 50, p* = 100")],
 next=[("Elasticity at the equilibrium", "sd-elast"), ("Add a tax", "sd-tax")], fig="l2-equilibrium.png")

recipe("sd-elast", "Elasticity", "Elasticity at a point", short="Elasticity",
 spot=["\"elasticity of demand/supply at the equilibrium\"", "a point (P, Q) on a curve"],
 goal="ε = (ΔQ/ΔP) · (P/Q).",
 steps=[("Write the curve as Q = … and read ΔQ/ΔP (the number in front of P).", "p = 200 − 2Q → Q = 100 − ½p → ΔQ/ΔP = −½"),
        ("Multiply by P/Q at the point.", "ε = (ΔQ/ΔP) · P / Q"),
        ("Name it: |ε| > 1 elastic, |ε| < 1 inelastic, |ε| = 1 unit elastic.")],
 traps=["If you use the slope of p = … (ΔP/ΔQ) you get it upside down. Flip first.",
        "Smaller |ε| = more inelastic."],
 examples=[("Regular 2024/25 · Q2 A", "p = 200 − 2Q (demand), p = 2Q (supply), equilibrium Q = 50, p = 100.",
   ["Demand: ΔQ/ΔP = −½ → ε_D = −½ · 100/50 = −1",
    "Supply: Q = p/2 → ΔQ/ΔP = ½ → ε_S = ½ · 100/50 = 1"], "ε_D = −1 (unit elastic), ε_S = 1")],
 next=[("Which market is more inelastic?", "mono-elast")])

recipe("sd-tax", "Taxes", "A per-unit tax", short="Tax",
 spot=["\"tax τ = …\" / \"t = …\" on consumers or producers"],
 goal="New Q, price buyers pay (p_b), price sellers keep (p_s).",
 steps=[("The trick: **p_b = p_s + t**. Who is taxed doesn't matter for the answer."),
        ("Demand uses p_b, supply uses p_s. Put p_b = p_s + t into demand, set = supply.",
         "demand(p_s + t) = supply(p_s)"),
        ("Solve for p_s. Then p_b = p_s + t. Then Q."),
        ("Tax revenue = t · Q.")],
 traps=["Don't shift both curves. Use the one equation p_b = p_s + t.",
        "Check: the two prices must differ by exactly t."],
 examples=[("Regular 2025/26 · Q2 B", "Demand Q = 20 − ½P, supply Q = ½P − 2, tax τ = 8 on consumers.",
   ["20 − ½(p_s + 8) = ½p_s − 2", "20 − ½p_s − 4 = ½p_s − 2", "18 = p_s",
    "p_b = 18 + 8 = 26, Q = ½·18 − 2 = 7"], "Q = 7, consumers pay 26, producers keep 18"),
  ("Lecture 3 example", "Q_D = 23 − p_b, Q_S = −1 + p_s/2, t = 3.",
   ["23 − (p_s + 3) = −1 + p_s/2", "21 = 1.5p_s → p_s = 14", "p_b = 17, Q = 6", "Revenue = 3·6 = 18"],
   "p_s = 14, p_b = 17, Q = 6")],
 next=[("CS lost and DWL", "sd-welfare"), ("Who pays the tax?", "sd-incidence")], fig="l3-tax-equivalence.png",
 figCaption="Taxing firms or consumers gives the same result.")

recipe("sd-subsidy", "Subsidies", "A per-unit subsidy", short="Subsidy",
 spot=["\"per-unit subsidy s = …\""],
 goal="New Q, price consumers pay, price producers pocket, cost to government.",
 steps=[("The trick: **p_s = p_b + s** (sellers get more than buyers pay)."),
        ("Put it in, set demand = supply, solve.", "inverse curves: demand(Q) = supply(Q) − s"),
        ("Government cost = s · Q.")],
 examples=[("Regular 2024/25 · Q2 B", "p = 200 − 2Q (demand), p = 2Q (supply), s = 60.",
   ["200 − 2Q = 2Q − 60 → 260 = 4Q → Q = 65",
    "consumers pay 200 − 2·65 = 70, producers get 70 + 60 = 130",
    "cost = 60 · 65 = 3900"], "Q = 65, pay 70, pocket 130, cost 3900")],
 next=[("Optimal (Pigouvian) subsidy", "ext-pos")])

recipe("sd-welfare", "Taxes", "CS lost and deadweight loss from a tax", short="Tax CS & DWL",
 spot=["\"how much consumer surplus do consumers lose\"", "\"deadweight loss\""],
 goal="CS before − CS after, and the DWL triangle.",
 steps=[("Find the top of demand (price where Q = 0)."),
        ("CS = ½ · (top − price) · Q. Do it before and after the tax.", "CS lost = CS before − CS after"),
        ("DWL = ½ · t · (Q before − Q after).")],
 traps=["After the tax, use the price **buyers pay** (p_b) for CS.",
        "More elastic demand → Q falls more → **bigger** DWL."],
 examples=[("Regular 2025/26 · Q2 C", "Demand Q = 20 − ½P (top = 40). Before: P = 22, Q = 9. After τ = 8: p_b = 26, Q = 7.",
   ["CS before = ½·(40 − 22)·9 = 81", "CS after = ½·(40 − 26)·7 = 49", "CS lost = 32",
    "DWL = ½·8·(9 − 7) = 8"], "CS lost = 32, DWL = 8. More elastic consumers → bigger DWL")],
 fig="l8-deadweight.png")

recipe("sd-incidence", "Taxes", "Who really pays a tax? (explain)", short="Tax incidence",
 spot=["Same market, tax on consumers in one country and on producers in another", "\"which consumers pay the larger share\""],
 goal="An explanation, not a number.",
 steps=[("Under perfect competition: **it doesn't matter who is legally taxed**. Same prices, same Q."),
        ("List the assumptions: many buyers & sellers (price takers), same good, full information, no transaction costs, free entry/exit."),
        ("Who pays more: the **more inelastic** side (it can't escape).", "consumer share = ε_S / (ε_S + |ε_D|)"),
        ("To break the equivalence: relax an assumption, e.g. consumers don't notice a tax hidden in the price (not full information / salience), or there are transaction costs.")],
 fig="l3-tax-incidence-ped.png")

# ============================================================ EXTERNALITIES
choice("ext", "Externalities: what kind?", short="Externalities", options=[
 ("Negative externality with a number (MC_E = …)", "pollution, sugar, damage per unit", "ext-neg"),
 ("Positive externality with a number (MB_E = …)", "vaccines, education, benefit to others", "ext-pos"),
 ("Two people, private agreement (Coase)", "\"Greg smokes at the window\", \"gains from trade\", \"private agreement\"", "ext-coase"),
 ("Permits / quotas", "\"laundry permits\", \"how many permits\", \"allocation\"", "ext-permits"),
 ("Explain in words (no numbers)", "\"effect of a negative externality on price and quantity\", \"tools the government could use\"", "ext-words"),
])

recipe("ext-neg", "Externalities", "Negative externality: social optimum & Pigouvian tax", short="Negative externality",
 spot=["MC_E = … (damage per unit)", "\"tax to correct the externality\""],
 goal="Social optimum Q and the right tax.",
 steps=[("Social cost = private supply + MC_E. (Or: demand − MC_E if buyers cause it.)", "p = MC + MC_E"),
        ("Social optimum: demand = social cost → Q_social."),
        ("Optimal tax t = MC_E. It gives exactly Q_social."),
        ("If they compare with a monopoly: solve MR = MC and compare Q.")],
 examples=[("Regular 2024/25 · Q2 D", "Sugary drinks: p = 1200 − 4Q, supply p = 2Q, MC_E = 480. Tax τ = 480 vs turning it into a monopoly. Which gives less output?",
   ["Tax: (1200 − 4Q) − 480 = 2Q → 720 = 6Q → Q = 120",
    "Monopoly: MR = 1200 − 8Q = 2Q → Q = 120"], "Both give Q = 120 — the same")],
 next=[("Positive externality", "ext-pos")])

recipe("ext-pos", "Externalities", "Positive externality: optimal subsidy", short="Positive externality",
 spot=["MB_E = … (benefit to others per unit)", "\"if citizens internalized\", \"optimal subsidy\""],
 goal="Social optimum Q, and whether a given subsidy was too high/low.",
 steps=[("Social demand = private demand + MB_E.", "p = (demand) + MB_E"),
        ("Set = supply → Q_social."),
        ("Optimal subsidy s = MB_E. Compare with the subsidy they used: bigger Q than Q_social → too high."),
        ("Spending difference = (old s · old Q) − (MB_E · Q_social).")],
 examples=[("Regular 2024/25 · Q2 C", "p = 200 − 2Q, supply p = 2Q, MB_E = 40. Earlier subsidy s = 60 gave Q = 65.",
   ["240 − 2Q = 2Q → Q = 60, price = 120",
    "65 > 60 → s = 60 was too high; optimal s = 40",
    "Spending: 60·65 = 3900 vs 40·60 = 2400 → 1500 less"], "Q* = 60, p = 120; subsidy too high; would spend 1500 less")])

recipe("ext-coase", "Externalities", "Coase: two people can make a deal", short="Coase bargaining",
 spot=["Two people, a payoff table for doing / not doing something", "\"gains from trade\", \"private agreement\", \"no transaction costs\""],
 goal="The socially best action, what happens without a deal, and the deal.",
 steps=[("Social best = the action with the **highest total** payoff (add both)."),
        ("Without a deal: the person with the right does what's best **for them**."),
        ("Gains from trade = how much the other side gains − how much the actor loses. If positive → a deal exists."),
        ("Deal: pay them **between** their loss and your gain. With no transaction costs you reach the social best (Coase).")],
 examples=[("Retake 2024/25 · Q3 D–E", "| | Greg | You |\n|---|---|---|\n| Greg smokes | 14 | 1 |\n| Greg doesn't | 8 | 10 |",
   ["Total: smoke 15, not smoke 18 → not smoking is socially best",
    "Alone, Greg smokes (14 > 8)",
    "Greg loses 6 by stopping, you gain 9 → pay him between 6 and 9"],
   "Pay Greg 6–9 to smoke downstairs → both better off, social optimum reached")])

recipe("ext-permits", "Externalities", "Permits and how to hand them out", short="Permits",
 spot=["\"permits\", \"how many permits to issue\", \"allocation\""],
 goal="An explanation: total amount, who gets them, why trading helps.",
 steps=[("Total permits = the target (e.g. the water limit ÷ water per cycle)."),
        ("A rule to hand them out: e.g. per person in the unit, or past use."),
        ("A fixed handout is usually **not** cheapest: people value the last cycle differently."),
        ("Fix: let people **trade** permits. Those who value them most buy them → same total, lower total cost.")])

recipe("ext-words", "Externalities", "Explain an externality in words", short="Externality in words",
 spot=["\"Using your intuition, explain…\" about pollution / flights / smoke"],
 goal="3 short points.",
 steps=[("Effect: negative externality → market Q **too high**, price **too low** vs. the social optimum. (Positive → Q too low.)"),
        ("Tools: tax (Pigouvian), quota/cap, tradable permits, regulation, information campaigns."),
        ("Trade-off: cutting Q removes the external damage, but also removes some consumer + producer surplus. Act only while the damage avoided is bigger.")])

# ============================================================ GAME THEORY
choice("game", "Game theory: what are they asking?", short="Game theory", options=[
 ("Pure-strategy Nash equilibria", "\"Are there any Nash equilibria in pure strategies?\"", "g-pure"),
 ("Dominated strategies / iterated elimination", "\"strictly dominated\", \"iterated elimination\"", "g-ide"),
 ("Mixed-strategy equilibrium", "\"Find the mixed strategy Nash equilibrium\", penalty kicks", "g-mixed"),
 ("Best response to a given mix", "\"Camilla plays 50-50 and Ralf knows\"", "g-br"),
 ("Change the payoffs (surplus, transfers, promises)", "\"payoff equal to the total surplus\", \"commit to transfer\"", "g-change"),
])

recipe("g-pure", "Game theory", "Pure-strategy Nash equilibria", short="Pure NE",
 spot=["A payoff matrix", "\"Nash equilibria in pure strategies\""],
 goal="Every cell where nobody wants to switch.",
 steps=[("Row player: in each **column**, underline the biggest **first** number."),
        ("Column player: in each **row**, underline the biggest **second** number."),
        ("A cell with **both** numbers underlined = Nash equilibrium. Ties: underline both."),
        ("None found? Say \"no pure NE\" and go to mixed.")],
 traps=["First number = row player, second = column player. Check the question says so.",
        "There can be 0, 1 or several."],
 examples=[("Retake 2025/26 · Q3 A", "Ron (rows) vs Chris (columns):\n\n| | Left | Right |\n|---|---|---|\n| Up | 9, 9 | 0, 7 |\n| Down | 7, 0 | 8, 8 |",
   ["Ron: Left → Up (9 > 7), Right → Down (8 > 0)",
    "Chris: Up → Left (9 > 7), Down → Right (8 > 0)"], "(Up, Left) and (Down, Right)"),
  ("Regular 2025/26 · Q3 A", "Rita (rows) vs Carl (columns):\n\n| | A | B | C | D |\n|---|---|---|---|---|\n| X | 2, 2 | 2, 4 | 3, 4 | 1, 2 |\n| Y | 0, 2 | 3, 4 | 2, 4 | 2, 0 |\n| Z | 4, 1 | 0, 5 | 0, 2 | 2, 0 |\n| Q | 1, 5 | 1, 4 | 0, 0 | 4, 2 |",
   ["Rita's best per column: A → Z, B → Y, C → X, D → Q",
    "Carl's best per row: X → B, C · Y → B, C · Z → B · Q → A",
    "Both underlined: (Y, B) and (X, C)"], "(Y, B) and (X, C), both pay (3, 4)"),
  ("Retake 2024/25 · Q3 A", "Ralf (rows) vs Camilla (columns):\n\n| | Left | Right |\n|---|---|---|\n| Up | 4, 1 | 2, 4 |\n| Down | 2, 4 | 3, 2 |",
   ["Ralf: Left → Up, Right → Down", "Camilla: Up → Right, Down → Left", "No cell has both"], "No pure NE → go to mixed")],
 next=[("Mixed equilibrium", "g-mixed"), ("Iterated elimination", "g-ide")])

recipe("g-ide", "Game theory", "Dominated strategies & iterated elimination", short="Iterated elimination",
 spot=["\"strictly dominated\"", "\"iterated elimination of dominated strategies\""],
 goal="The actions that survive.",
 steps=[("A strategy is **strictly dominated** if another one is **better in every** column (or row). Remove it."),
        ("Look at the smaller matrix. Something new may now be dominated. Remove it."),
        ("Repeat until nothing is dominated. What's left is the answer.")],
 traps=["\"Strictly\" = better in **every** case. Equal in one case = not strict.",
        "Check the row player's payoffs with the first number, the column player's with the second."],
 examples=[("Regular 2025/26 · Q3 B", "Rita (rows) vs Carl (columns):\n\n| | A | B | C | D |\n|---|---|---|---|---|\n| X | 2, 2 | 2, 4 | 3, 4 | 1, 2 |\n| Y | 0, 2 | 3, 4 | 2, 4 | 2, 0 |\n| Z | 4, 1 | 0, 5 | 0, 2 | 2, 0 |\n| Q | 1, 5 | 1, 4 | 0, 0 | 4, 2 |",
   ["Carl: D (2,0,0,2) < B (4,4,5,4) everywhere → remove D",
    "Rita: Q (1,1,0) < X (2,2,3) → remove Q",
    "Carl: A (2,2,1) < B (4,4,5) → remove A",
    "Rita: Z (0,0) < X (2,3) → remove Z",
    "Left: Rita X, Y · Carl B, C. Nothing more is strictly dominated"], "{X, Y} for Rita and {B, C} for Carl")])

recipe("g-mixed", "Game theory", "Mixed-strategy Nash equilibrium", short="Mixed NE",
 spot=["\"mixed strategy Nash equilibrium\"", "No pure NE, or penalty-kick style questions"],
 goal="The probability each player puts on each action.",
 steps=[("Let the column player play Left with q. Make the **row player indifferent**: his payoff from Up = from Down.",
         "Up: q·a + (1 − q)·b = Down: q·c + (1 − q)·d → solve q"),
        ("Let the row player play Up with p. Make the **column player indifferent**.",
         "Left = Right → solve p"),
        ("Answer: row plays Up with p, column plays Left with q.")],
 traps=["Each player's mix is set by the **other** player's payoffs. That feels backwards — it's right.",
        "Penalty kicks: if the kicker likes scoring left more, the keeper must jump left **more** often to keep him indifferent."],
 examples=[("Retake 2024/25 · Q3 B", "Ralf (rows) vs Camilla (columns):\n\n| | Left | Right |\n|---|---|---|\n| Up | 4, 1 | 2, 4 |\n| Down | 2, 4 | 3, 2 |",
   ["Camilla plays Left with q: Ralf Up = 4q + 2(1 − q), Down = 2q + 3(1 − q)",
    "2 + 2q = 3 − q → q = 1/3",
    "Ralf plays Up with p: Camilla Left = p + 4(1 − p), Right = 4p + 2(1 − p)",
    "4 − 3p = 2 + 2p → p = 2/5"], "Ralf: Up 2/5, Down 3/5 · Camilla: Left 1/3, Right 2/3"),
  ("Retake 2025/26 · Q3 B", "Ron (rows) vs Chris (columns):\n\n| | Left | Right |\n|---|---|---|\n| Up | 9, 9 | 0, 7 |\n| Down | 7, 0 | 8, 8 |",
   ["Ron indifferent: 9q = 7q + 8(1 − q) → 9q = 8 − q → q = 0.8",
    "Chris indifferent: 9p = 7p + 8(1 − p) → p = 0.8"], "Up 0.8, Left 0.8")],
 next=[("Best response to a given mix", "g-br")])

recipe("g-br", "Game theory", "Best response to a known mix", short="Best response to a mix",
 spot=["\"If X plays 50-50 and Y knows it…\""],
 goal="Which action is best, and why it isn't an equilibrium.",
 steps=[("Expected payoff of each action = probability · payoff, summed."),
        ("Pick the bigger one."),
        ("Not an equilibrium: the other player would then switch to beat that action — so 50-50 isn't stable unless it makes the opponent indifferent.")],
 examples=[("Retake 2024/25 · Q3 C", "Camilla plays Left/Right 50-50 and Ralf knows it.\n\n| | Left | Right |\n|---|---|---|\n| Up | 4, 1 | 2, 4 |\n| Down | 2, 4 | 3, 2 |",
   ["Up: 0.5·4 + 0.5·2 = 3", "Down: 0.5·2 + 0.5·3 = 2.5", "Ralf plays Up",
    "Then Camilla prefers Right (4 > 1) → she'd leave 50-50"], "Up. Not an equilibrium: Camilla would switch to Right")])

recipe("g-change", "Game theory", "Changing the payoffs: surplus, transfers, promises", short="Change the game",
 spot=["\"payoff equal to the total surplus\"", "\"commit to transfer\", \"promise\""],
 goal="Write the new matrix, find the new NE.",
 steps=[("Build the new matrix cell by cell (e.g. each payoff = sum of both, or add/subtract the transfer)."),
        ("Find the NE again with underlining."),
        ("\"Only NE?\" → check that no other cell is also an NE."),
        ("Transfers: pay the other just a bit more than their best alternative to make your favourite cell their best reply.")],
 examples=[("Regular 2024/25 · Q3 B–C", "Robin/Cecilia. Surplus: HH 100, HL 25, LH 25, LL 40, (Out,H) 200, (Out,L) 20.",
   ["New NE: (Out, High) = 200 and (Low, Low) = 40 → two NE, so the plan fails",
    "Cecilia promises Robin 51 if he stays out → Out beats High (50) for Robin → unique NE (Out, High)"],
   "Government fails (2 NE). Cecilia's transfer of ~51 makes (Out, High) the only NE")])

# ============================================================ DISCUSSION
choice("disc", "Experiments & explain-in-words questions", short="Explain in words", options=[
 ("How to write any \"explain\" answer", "\"use your economic intuition\", \"motivate your answer\"", "d-howto"),
 ("Ultimatum game", "proposer / receiver split 100 dkk", "d-ultimatum"),
 ("Public goods game", "contribute to a group pot, contributions fall over rounds", "d-public"),
 ("Trading pit / market experiment", "buyers & sellers with max/min willingness, predicted price", "d-pit"),
 ("Elasticity intuition (policy, habits)", "\"which parent faces a higher cost\", \"sin taxes\"", "d-elast"),
 ("Pros & cons (location, policy)", "\"arguments in favor and against\"", "d-proscons"),
])

recipe("d-howto", "Explain in words", "How to write an \"explain\" answer", short="Explain answers",
 spot=["\"use your economic intuition\", \"explain why or why not\", \"motivate\""],
 goal="3–5 short sentences with one concept named.",
 steps=[("**Answer first** in one line (yes/no, bigger/smaller)."),
        ("**Name the concept** (elasticity, externality, Nash equilibrium, social preferences, MR = MC…)."),
        ("**Mechanism**: \"because … so …\"."),
        ("**Example or number** from the question if there is one."),
        ("If asked \"what assumptions\": say what must be true for your story (e.g. people care about fairness).")])

recipe("d-ultimatum", "Explain in words", "Ultimatum game", short="Ultimatum game",
 spot=["proposer offers a split, receiver accepts or rejects (both get 0)"],
 goal="Theory vs what people actually do, and how a twist changes it.",
 steps=[("**Theory (selfish)**: receiver accepts anything > 0 → proposer offers the smallest amount (1)."),
        ("**Data**: offers around 40–50%, low offers often rejected. Explained by **social preferences**: fairness, inequity aversion, reciprocity (punishing unfair offers)."),
        ("**Twist: computer sometimes offers 0** → a 0 may not be the proposer's fault → receivers punish less → proposers can offer less."),
        ("**Twist: receiver can send a message** → cheap talk, NE unchanged; in practice proposers may offer more (fear of blame, guilt)."),
        ("**Twist: roles by ability test** → proposers feel they **earned** it (entitlement) → lower offers, and receivers accept more. NE unchanged.")])

recipe("d-public", "Explain in words", "Public goods game", short="Public goods game",
 spot=["contribute to a group pot that is multiplied and shared", "contributions fall over rounds"],
 goal="Why contributions fall and how to raise them.",
 steps=[("Theory: each euro you give returns less than a euro to you → **free-ride**, contribute 0 (NE)."),
        ("Data: people start around half, then fall — conditional cooperators get disappointed by free-riders."),
        ("Fixes + counterarguments:", "• **Punishment** → but it's costly and can cause revenge",
         "• **Communication / pledges** → but talk is cheap",
         "• **Smaller groups / repeated with same people** → but last round still collapses")])

recipe("d-pit", "Explain in words", "Trading pit game (market experiment)", short="Trading pit",
 spot=["buyers & sellers with private max/min prices, predicted equilibrium price"],
 goal="Explain the result, or a rule change.",
 steps=[("Prediction: price and Q where demand = supply. Real trades usually end near it."),
        ("Add a negative externality → want fewer trades: e.g. charge buyers a fee per unit."),
        ("Who reacts: the **marginal** buyers (max willingness just above the price) drop out first. High-value buyers still trade.")])

recipe("d-elast", "Explain in words", "Elasticity intuition questions", short="Elasticity intuition",
 spot=["\"using the concept of the elasticity of demand\"", "habits, addiction, policy"],
 goal="Say which side is more/less elastic and why it matters.",
 steps=[("More substitutes / less habit → **more elastic** → easy to reduce use."),
        ("Habit / addiction / few alternatives → **inelastic** → reducing use is costly (lots of conflict for a small drop)."),
        ("Policy: build alternatives early, keep demand elastic (rules, other activities) so later limits are cheap.")])

recipe("d-proscons", "Explain in words", "Pros & cons questions", short="Pros & cons",
 spot=["\"provide at least two in favor and two against\""],
 goal="Two economic arguments each way.",
 steps=[("Use course words: demand / market size, costs (rent, wages), competition, market power, agglomeration (suppliers, workers, reputation)."),
        ("One line each: argument → why it raises/lowers profit.")],
 examples=[("Regular 2024/25 · Q3 E", "Open a restaurant in Copenhagen or a smaller city?",
   ["For: bigger demand (more people, tourists)", "For: agglomeration (workers, suppliers, reputation)",
    "Against: higher rent & wages", "Against: more competition → less market power"], None)])

# ============================================================ EDGE CASES
recipe("edge", "New question type", "None of these fit — how to attack it", short="New type",
 spot=["A question you haven't seen before"],
 goal="Turn it into one you know.",
 steps=[("List what you're **given**: a utility? a TC? a demand? a matrix? Each one points to a topic above."),
        ("List what they **want**: a quantity, a price, a surplus, a probability, an explanation."),
        ("Ask: who decides? A consumer (maximise U), a price-taking firm (p = MC), a monopolist (MR = MC), players (best responses)."),
        ("No supply curve but TC given? MC from TC **is** the supply (competition) or the cost side (monopoly)."),
        ("Direct demand (Q = …) when you need inverse? Flip it."),
        ("Still stuck: draw the graph. Label curves and the point they ask about."),
        ("Write the method in words even if the numbers fail — that still earns points.")],
 next=[("Back to the start", "start")])


# ============================================================ ADDITIONS (full exam library 2011–2026)
def add_opt(node, label, cue, to, pos=None):
    o = dict(label=label, cue=cue, to=to)
    N[node]["options"].insert(len(N[node]["options"]) if pos is None else pos, o)
def add_ex(node, src, q, lines, ans):
    N[node]["examples"].append(dict(src=src, q=q, lines=list(lines), ans=ans))
def add_trap(node, t): N[node]["traps"].append(t)
def add_step(node, t, *m): N[node]["steps"].append(dict(t=t, m=list(m)))
def add_next(node, label, to): N[node]["next"].append(dict(label=label, to=to))

# ---- start: new topic + edge becomes a menu
add_opt("start", "Risk & expected utility", "A lottery / gamble, probabilities, U(Y) = √Y or Y², \"risk averse\", \"insurance\"", "risk", pos=6)
N["edge-plan"] = N.pop("edge"); N["edge-plan"]["title"] = "General attack plan for a new question"; N["edge-plan"]["short"] = "Attack plan"
choice("edge", "Doesn't fit? Pick the closest", short="Other / new", help=
"Older papers (2011–2013) had a few topics that haven't come back since. And some variants are **likely** but haven't shown up yet. They're all here.", options=[
 ("Two or more firms competing (oligopoly)", "Cournot, Stackelberg, Bertrand, \"duopoly\", \"leader/follower\" — only 2011–2013", "olig"),
 ("Production with K and L", "Q = K^{a}·L^{b}, \"MRTS\", \"returns to scale\", \"cost-minimising inputs\"", "pc-production"),
 ("A game drawn as a tree (who moves first)", "\"moves first\", \"sequential\", \"backward induction\", \"credible threat\"", "g-sequential"),
 ("Preference rules (old)", "\"which property of preferences is violated?\", \"monotonicity\", \"transitivity\"", "cc-axioms"),
 ("Price floor / ceiling in a normal market", "\"price ceiling\", \"maximum price\", \"minimum price\"", "sd-ceiling"),
 ("Still nothing fits", "Use the general attack plan", "edge-plan"),
])

# ---- consumer choice
add_opt("cc", "Demand as a formula of M or prices", "\"as a function of her budget M\", \"derive the demand curve\"", "cc-demandfn")
add_opt("cc", "Find the prices that make a bundle optimal", "\"government wants him to consume exactly x = 40, y = 5. Find p_x, p_y\"", "cc-inverse")
add_opt("cc", "Income & substitution effect (graph)", "\"explain with a graph the income and substitution effect\"", "cc-incsub")
add_trap("cc-cd", "Powers that don't add to 1 (e.g. X^{½}·Y^{¼}): shares are ½ ÷ ¾ = 2/3 and ¼ ÷ ¾ = 1/3. A number in front (100·…) changes nothing.")
add_trap("cc-cd", "Log form a·ln x + b·ln y works exactly the same: shares a/(a+b) and b/(a+b).")
add_ex("cc-cd", "Retake Jan 2013 · Q3 (powers don't add to 1)", "U = 100·X^{½}·Y^{¼}, M = 150, P_X = 1, P_Y = 10.",
 ["½ + ¼ = ¾", "share X = ½ ÷ ¾ = 2/3, share Y = ¼ ÷ ¾ = 1/3",
  "X* = (2/3)·150 / 1 = 100", "Y* = (1/3)·150 / 10 = 5"], "X* = 100, Y* = 5")
add_ex("cc-cd", "Regular 2017/18 · Q1 A (a square)", "U = X²·Y, P_X = 1, P_Y = 2, M = 150. Also give the utility.",
 ["Powers 2 and 1 → shares 2/3 and 1/3", "X* = (2/3)·150 / 1 = 100", "Y* = (1/3)·150 / 2 = 25",
  "U = 100²·25 = 250,000"], "X* = 100, Y* = 25, U = 250,000")
add_ex("cc-subs", "Retake 2020/21 · Q2 C (a tie)", "U = 4x + y, M = 100, p_x = 8, p_y = 2.",
 ["x: 4/8 = 0.5", "y: 1/2 = 0.5", "Equal → tie"], "Indifferent: any bundle with 8x + 2y = 100 is optimal")
add_trap("cc-subs", "Asked to draw? Budget line hits the axes at M/p_x and M/p_y. Indifference curves are straight lines.")
add_ex("cc-switch", "Regular 2022/23 · Q2 B", "U = x + 0.2y, budget 140, p_y = 10. Smallest integer p_x that makes her buy only y? How many y?",
 ["Only y when 0.2/10 > 1/p_x", "0.02 > 1/p_x → p_x > 50", "Tie at 50 → take 51", "y = 140 / 10 = 14"], "p_x = 51, she buys 14 units of y")
add_trap("cc-comp", "Asked \"what type of preferences?\" → perfect complements (L-shaped indifference curves).")
add_ex("cc-comp", "Regular 2023/24 · Q2 C", "U = min{2x, y}, M = 100, p_x = 1, p_y = 2.",
 ["Ratio: y = 2x", "x + 2·(2x) = 100 → 5x = 100", "x = 20, y = 40, U = min{40, 40} = 40"], "x = 20, y = 40")
add_ex("cc-mu", "Regular 2011 · Q5 (MRS at a bundle)", "U = 0.4·ln A + 0.6·ln B, bananas cost twice as much as apples. (a) With 9 bananas and 3 apples, how many bananas would she give up for one more apple? (b) Optimal apples = 8: how many bananas?",
 ["MU_A = 0.4/A, MU_B = 0.6/B", "MRS = MU_A/MU_B = (0.4·B)/(0.6·A) = (2/3)·B/A",
  "(a) (2/3)·9/3 = 2 bananas", "(b) optimum: MRS = P_A/P_B = ½ → (2/3)·B/8 = ½ → B = 6"], "(a) 2 bananas (b) 6 bananas")

recipe("cc-demandfn", "Consumer choice", "Demand as a formula of the budget or the price", short="Demand formula",
 spot=["\"as a function of M\"", "\"derive the demand curve\"", "\"price elasticity of demand\" for a Cobb-Douglas person"],
 goal="x* written with M (or p_x) still in it.",
 steps=[("Use the Cobb-Douglas shortcut but **keep the letter** you don't know.", "x* = [a/(a+b)] · M / p_x"),
        ("Income rises → x* rises → normal good."),
        ("Price elasticity of a Cobb-Douglas demand = **−1** (spending on x never changes).")],
 examples=[("Regular 2019/20 · Q3 C", "U = B^{⅔}·S^{⅓}, P_B = 60, P_S = 30, budget M (unknown).",
   ["B* = (2/3)·M / 60 = M / 90", "S* = (1/3)·M / 30 = M / 90"], "B* = S* = M/90")],
 next=[("Cobb-Douglas bundle", "cc-cd")])

recipe("cc-inverse", "Consumer choice", "Find the prices that make a given bundle optimal", short="Prices for a target bundle",
 spot=["\"wants him to consume exactly x = …, y = …\"", "\"find p_x and p_y\""],
 goal="Two prices.",
 steps=[("Optimum needs MRS = p_x / p_y. Compute MRS at the target bundle."),
        ("That gives p_y in terms of p_x."),
        ("Put both into the budget p_x·x + p_y·y = M and solve.")],
 examples=[("Regular 2023/24 · Q2 B", "U = 12·x^{0.2}·y^{0.8}, M = 100. Target x = 40, y = 5.",
   ["MRS = (0.2/0.8)·(y/x) = 0.25·5/40 = 1/32", "p_x/p_y = 1/32 → p_y = 32·p_x",
    "40·p_x + 5·32·p_x = 100 → 200·p_x = 100", "p_x = 0.5, p_y = 16"], "p_x = 0.5, p_y = 16")])

recipe("cc-incsub", "Consumer choice", "Income & substitution effect (graph)", short="Income & substitution",
 spot=["\"income and substitution effect\"", "\"explain with a graph\""],
 goal="A graph that splits a price change into two moves.",
 steps=[("Draw the old budget line and the optimum A."),
        ("Price of x falls → budget line pivots out. New optimum C."),
        ("Draw a **helper line**: new slope, but tangent to the **old** indifference curve → point B."),
        ("A → B = **substitution effect** (x got relatively cheaper, always more x)."),
        ("B → C = **income effect** (you feel richer: more x if normal, less if inferior).")],
 traps=["Perfect complements: no substitution effect. Perfect substitutes: can jump corner to corner."],
 fig="l5-is-normal.png", figCaption="Substitution effect then income effect for a normal good.")

recipe("cc-axioms", "Consumer choice", "Which preference rule is broken? (old exams)", short="Preference rules",
 spot=["\"which property/assumption of preferences is violated?\""],
 goal="Name the rule.",
 steps=[("**Completeness**: you can always rank any two bundles. \"Can't compare C and E\" breaks it."),
        ("**Transitivity**: A > B and B > C means A > C. A circle (B > C, E > B, C > E) breaks it."),
        ("**More is better (monotonicity)**: more of both is better. Preferring a bundle with **less** breaks it. Also why indifference curves slope down."),
        ("**Convexity**: averages beat extremes. Liking the ends more than the middle point breaks it.")],
 examples=[("Retake Jan 2013 · Q1", "A(2,3), B(6,3), C(2,7), E(4,5), F(6,5), G(5,4). Which rule is broken? (a) B preferred to F (b) can't rank C and E (c) B > C, E > B, C > E (d) E ~ B but E > G.",
   ["(a) F has more of y, same x → monotonicity", "(b) completeness", "(c) transitivity",
    "(d) G is the middle of E and B → convexity"], None)])

# ---- supply & demand
add_opt("sd", "Two groups → one market demand", "two demand curves, \"aggregate / market demand\", \"is it linear?\"", "sd-aggregate", pos=1)
add_opt("sd", "% of the tax paid by consumers", "\"what percentage of the tax is paid by consumers\", \"tax burden\"", "sd-share")
add_opt("sd", "Which market should be taxed?", "two markets, \"maximise revenue\", \"smallest loss of CS\"", "sd-whichmarket")
add_opt("sd", "Price ceiling or floor", "\"maximum price\", \"price ceiling\", \"minimum price\"", "sd-ceiling")
add_trap("sd-eq", "Odd demand like Q = 1/p: set 1/p = supply and solve (you may get p² = …).")
add_trap("sd-elast", "Q = 1/p or P = 100/Q: elasticity is **−1 at every point** (constant elasticity).")
add_step("sd-elast", "Revenue: if |ε| < 1, raising the price **raises** revenue. If |ε| > 1, it lowers revenue.")
add_ex("sd-tax", "Retake 2021/22 · Q1 D (tax on producers)", "p = 30 − ¼Q (demand), p = ⅙Q (supply), tax 10 on producers.",
 ["Producers need p_b − 10 = ⅙Q", "30 − ¼Q − 10 = ⅙Q", "20 = (¼ + ⅙)Q = (5/12)Q → Q = 48",
  "p_b = 30 − 12 = 18, p_s = 18 − 10 = 8"], "Q = 48, consumers pay 18, producers keep 8")
add_step("sd-subsidy", "Target Q given? The subsidy = demand price − supply price **at that Q**.")
add_trap("sd-welfare", "Flat (horizontal) long-run supply → PS = 0 and consumers pay the whole tax.")
add_ex("sd-welfare", "Retake 2023/24 · Q1 E (% drop)", "q = 12 − 6p (demand, top price 2). Before: p = 1, q = 6. After τ = 1: p_b = 1.25, q = 4.5. Scrap the tax if CS falls more than 50%?",
 ["CS before = ½·(2 − 1)·6 = 3", "CS after = ½·(2 − 1.25)·4.5 = 1.6875",
  "Fall = (3 − 1.6875)/3 = 43.75%"], "43.75% < 50% → keep the tax")

recipe("sd-aggregate", "Supply & demand", "Add two demand curves (market demand, kink)", short="Aggregate demand",
 spot=["Two buyer groups / markets", "\"market demand\", \"aggregate demand\", \"is it linear?\""],
 goal="One demand curve, usually with a kink.",
 steps=[("Write each as **Q = …** (direct). You add quantities, not prices.", "p = 30 − 2q → q = 15 − p/2"),
        ("Each group only buys **below its top price**."),
        ("Above the lower top price: only the bigger group buys. Below it: add both."),
        ("So it is **not** linear — it kinks at the lower top price.")],
 traps=["Adding p = … equations directly is wrong.", "Check which piece your answer price lands on."],
 examples=[("Retake 2022/23 · Q2 A", "p₁ = 30 − 2q₁ and p₂ = 80 − 2q₂.",
   ["q₁ = 15 − p/2 (only if p < 30)", "q₂ = 40 − p/2 (only if p < 80)",
    "p < 30: Q = 55 − p", "30 ≤ p < 80: Q = 40 − p/2"], "Kinked at p = 30, so not linear")],
 next=[("Monopoly with one price for both", "mono-uniform")])

recipe("sd-share", "Taxes", "% of the tax paid by consumers", short="Tax share %",
 spot=["\"what percentage of the tax is paid by consumers?\""],
 goal="Consumer share and producer share in %.",
 steps=[("Find the price **without** tax (P*) and the price buyers pay **with** tax (p_b)."),
        ("Consumer share = (p_b − P*) / t.", "producer share = 1 − consumer share"),
        ("Check with elasticities: the more **inelastic** side pays more.")],
 examples=[("Regular 2020/21 · Q1", "Supply p = Q, tax 2 on consumers. Denmark demand p = 10 − Q, Jamaica demand p = 10 − 3Q.",
   ["Denmark: no tax P* = 5. Tax: 10 − Q − 2 = Q → Q = 4, p_b = 6 → (6 − 5)/2 = 50%",
    "Jamaica: no tax P* = 2.5. Tax: 10 − 3Q − 2 = Q → Q = 2, p_b = 4 → (4 − 2.5)/2 = 75%"],
   "Denmark 50%, Jamaica 75% (steeper, more inelastic demand pays more)")],
 next=[("Who pays? (explain)", "sd-incidence")])

recipe("sd-whichmarket", "Taxes", "Which market to tax?", short="Which market to tax",
 spot=["Two markets, same tax, \"which gives more revenue / hurts consumers least?\""],
 goal="Compare revenue and CS loss.",
 steps=[("Do the tax in each market (p_b = p_s + t)."),
        ("Revenue = t · Q_new. CS loss = CS before − CS after."),
        ("Rule: **inelastic** market → more revenue (Q barely falls). **Elastic** market → buyers dodge it.")],
 examples=[("Regular 2022/23 · Q1 D–E", "Supply q = p. A: p = 15 − ½q. B: p = 30 − 2q. Tax 3 on consumers.",
   ["Both start at q = 10, p = 10",
    "A: 15 − ½q − 3 = q → q = 8 → revenue 24; CS 25 → 16, loss 9",
    "B: 30 − 2q − 3 = q → q = 9 → revenue 27; CS 100 → 81, loss 19"],
   "Revenue: tax B (27 > 24). Smallest CS loss: tax A (9 < 19)")])

recipe("sd-ceiling", "Supply & demand", "Price ceiling or price floor", short="Ceiling / floor",
 spot=["\"price ceiling\", \"maximum price\" (below P*)", "\"price floor\", \"minimum price\" (above P*)"],
 goal="New Q, shortage/surplus, CS, PS, DWL.",
 steps=[("Ceiling **below** P* → sellers decide: Q = supply at the ceiling. Shortage = demand − supply."),
        ("Floor **above** P* → buyers decide: Q = demand at the floor. Surplus = supply − demand."),
        ("CS and PS: areas up to the **new** Q. DWL = triangle between new Q and old Q*.")],
 traps=["A ceiling above P* (or floor below P*) does nothing."],
 examples=[("Regular 2013 · Q1 c", "Q_D = 100 − P, Q_S = P (so P* = 50, Q* = 50). Ceiling at 40.",
   ["Q_S = 40, Q_D = 60 → shortage 20", "PS = ½·40·40 = 800",
    "CS = area under demand above 40, for 40 units = 60·40 − ½·40·40 = 1600",
    "DWL = ½·(60 − 40)·(50 − 40) = 100"], "Q = 40, shortage 20, CS 1600, PS 800, DWL 100")])

# ---- monopoly
add_opt("mono", "Two markets, but ONE price for both", "\"not able to price discriminate\"", "mono-uniform", pos=2)
add_opt("mono", "Tax on a monopolist", "\"tax of … per unit\" + \"monopolist\"", "mono-tax")
add_opt("mono", "Markup, Lerner index, market power", "\"price markup\", \"a lot of or little market power\"", "mono-lerner")
add_trap("mono-basic", "Rising MC (TC = 3q² + 2q → MC = 6q + 2): set MR = MC, both sides have Q.")
add_trap("mono-basic", "Big fixed cost? Check profit > 0, else it wouldn't operate in the long run.")
add_ex("mono-basic", "Retake 2023/24 · Q2 A (rising MC, direct demand)", "TC = 3q² + 2q, demand q = 26 − p.",
 ["Flip: p = 26 − q → MR = 26 − 2q", "MC = 6q + 2", "26 − 2q = 6q + 2 → 24 = 8q → q = 3",
  "p = 26 − 3 = 23"], "q = 3, p = 23")
add_step("mono-pd", "MC rises with **total** output (e.g. TC = 2Q²)? Set MR₁ = MR₂ = MC(q₁ + q₂). If one q comes out **negative**, that market isn't served: set it to 0 and redo with the other.")
add_ex("mono-pd", "Retake 2022/23 · Q2 B–C (corner!)", "TC = 2Q² (MC = 4Q, Q = q₁ + q₂). p₁ = 30 − 2q₁, p₂ = 80 − 2q₂.",
 ["MR₁ = 30 − 4q₁, MR₂ = 80 − 4q₂", "Solving both gives q₁ < 0 → market 1 not served",
  "Only market 2: 80 − 4q₂ = 4q₂ → q₂ = 10, p₂ = 60",
  "Check: MC = 40 > MR₁(0) = 30 → serving market 1 loses money"], "Market 1: nothing. Market 2: q = 10, p = 60")

recipe("mono-uniform", "Monopoly", "Two markets, one price (no discrimination)", short="One price, two markets",
 spot=["Two demand curves but \"not able to price discriminate\""],
 goal="One Q and one P for the combined market.",
 steps=[("Add the two demands as **Q = …** (see aggregate demand)."),
        ("Flip back to p = … for the part where both buy."),
        ("MR = MC → Q, then P from that combined demand."),
        ("Check the price is below **both** top prices. If not, only one market buys — redo with that one.")],
 examples=[("Regular 2019/20 · Q2 E", "P_DK = 50 − 5Q, P_UK = 100 − 5Q, TC = 10Q.",
   ["Q_DK = 10 − P/5, Q_UK = 20 − P/5", "Both buy (P < 50): Q = 30 − 0.4P → P = 75 − 2.5Q",
    "MR = 75 − 5Q = 10 → Q = 13", "P = 75 − 2.5·13 = 42.5 (< 50 ✓)"], "Q = 13, P = 42.5")],
 next=[("Aggregate demand", "sd-aggregate"), ("With price discrimination", "mono-pd")])

recipe("mono-tax", "Monopoly", "Tax on a monopolist", short="Monopoly + tax",
 spot=["\"monopolist\" + \"tax of … per unit\""],
 goal="New Q, price consumers pay, price the firm keeps.",
 steps=[("Tax on consumers: the firm keeps demand price − t. So shift demand **down** by t.", "p_firm = (a − bQ) − t"),
        ("New MR from that: same start (a − t), double slope."),
        ("MR = MC → Q. Consumers pay the demand price at Q; the firm keeps that minus t.")],
 examples=[("Regular 2017/18 · Q2 E", "Q = 20 − 2P (→ P = 10 − ½Q), TC = Q² + 2Q + 1, tax 2 on consumers.",
   ["Firm keeps 10 − ½Q − 2 = 8 − ½Q → MR = 8 − Q", "MC = 2Q + 2",
    "8 − Q = 2Q + 2 → Q = 2", "Consumers pay 10 − 1 = 9, firm keeps 7",
    "(No tax: 10 − Q = 2Q + 2 → Q ≈ 2.67, P ≈ 8.67)"], "Q = 2, consumers pay 9, firm keeps 7")])

recipe("mono-lerner", "Monopoly", "Markup, Lerner index, market power", short="Lerner index",
 spot=["\"markup\", \"market power\", \"Lerner\""],
 goal="L = (P − MC)/P, and what it says.",
 steps=[("Solve the monopoly (MR = MC) → P, MC at that Q."),
        ("Lerner = (P − MC) / P. It also equals 1 / |ε| at that point.", "L = (P − MC)/P = 1/|ε|"),
        ("Big L (close to 1) = a lot of market power. Elastic demand → small L.")],
 examples=[("Retake 2023/24 · Q2 B", "TC = 3q² + 2q, demand q = 26 − p. Solution q = 3, p = 23.",
   ["MC = 6·3 + 2 = 20", "L = (23 − 20)/23 ≈ 0.13", "ε = (dq/dp)·p/q = −1·23/3 ≈ −7.7 → 1/7.7 ≈ 0.13 ✓"],
   "Markup ≈ 13% — little market power (very elastic demand)")])

# ---- perfect competition
add_opt("pc", "Firm supply curve from TC", "\"derive the supply curve of the firm\", cubic TC, \"minimum of MC\"", "pc-supply")
add_opt("pc", "Production function (K, L)", "Q = K^{a}·L^{b}, MRTS, returns to scale, cheapest inputs, supply from production", "pc-production")
add_trap("pc-lr", "q can be ugly (q = √(65/15) ≈ 2.08) and n can be a fraction (12.5) — that's fine, say \"about\".")
add_trap("pc-lr", "Short-run **losses** → firms **leave** → price goes **up** in the long run.")
add_ex("pc-lr", "Retake 2022/23 · Q1 D (losses → exit)", "TC = 15Q² + 5Q + 65.",
 ["AC = 15Q + 5 + 65/Q", "Lowest AC: 15 − 65/Q² = 0 → Q = √(65/15) ≈ 2.08",
  "p = AC(2.08) ≈ 31.2 + 5 + 31.2 ≈ 67.4"], "q ≈ 2.08, long-run price ≈ 67.4")

recipe("pc-supply", "Perfect competition", "The firm's supply curve from TC", short="Supply from TC",
 spot=["\"derive the supply curve\"", "cubic TC like Q³ − 4Q² + 5Q"],
 goal="Supply = the MC curve, above min AVC.",
 steps=[("MC = derivative of TC."),
        ("Min AVC: derivative of AVC = 0."),
        ("Supply: P = MC for prices **above** min AVC. Below it: Q = 0."),
        ("Market supply of n firms: write q = … and multiply by n.")],
 examples=[("Regular 2019/20 · Q1 B–D", "TC = Q³ − 4Q² + 5Q (no FC), demand Q = 15 − P.",
   ["MC = 3Q² − 8Q + 5; lowest MC: 6Q − 8 = 0 → Q = 4/3",
    "AVC = AC = Q² − 4Q + 5; lowest: 2Q − 4 = 0 → Q = 2, AC = 1",
    "Long run: p = 1, each firm q = 2", "Q = 15 − 1 = 14 → n = 7, PS = 0"], "LR p = 1, q = 2, 7 firms")])

recipe("pc-production", "Firm costs", "Production function: MRTS, cheapest inputs, returns to scale", short="Production (K, L)",
 spot=["Q = K^{a}·L^{b}", "\"MRTS\", \"returns to scale\", \"cost-minimising\", wage w and rental rate r"],
 goal="Depends on the question — pick the line below.",
 steps=[("**MP**: derivative of Q w.r.t. L (MP_L) or K (MP_K)."),
        ("**MRTS** = MP_L / MP_K. For Cobb-Douglas: (b·K)/(a·L)."),
        ("**Cheapest inputs** for a given Q: MRTS = w / r → K in terms of L → put into Q."),
        ("**Returns to scale**: add the powers. > 1 increasing, = 1 constant, < 1 decreasing."),
        ("**Supply with K fixed**: write L from Q, VC = w·L, MC = VC′, then P = MC.")],
 examples=[("Regular 2017/18 · Q3 C", "Q = K^{0.25}·L^{0.75}, r = 5, w = 10, make Q = 100 cheaply.",
   ["MRTS = 0.75K / 0.25L = 3K/L", "3K/L = 10/5 = 2 → K = (2/3)·L",
    "100 = ((2/3)L)^{0.25}·L^{0.75} = (2/3)^{0.25}·L", "L ≈ 110.67, K ≈ 73.78"], "L ≈ 110.7, K ≈ 73.8"),
  ("Regular 2016/17 · Q1 B–C (supply)", "Q = K^{0.5}·L^{0.5}, K = 9, w = 9, 10 firms.",
   ["Q = 3·√L → L = Q²/9", "VC = 9·Q²/9 = Q² → MC = 2Q", "Firm: P = 2q → q = P/2", "10 firms: Q = 5P"], "Market supply Q = 5P"),
  ("Regular 2019/20 · Q1 A", "Q = L^{0.25}·K^{0.25}.", ["0.25 + 0.25 = 0.5 < 1"], "Decreasing returns to scale")],
 fig="l6-isoquant-isocost.png")

# ---- externalities
add_trap("ext-coase", "Right reversed (you have the right to clean air)? Then **Greg** must pay **you** to smoke — the outcome is the same efficient one, only who pays changes.")
add_trap("ext-coase", "If transaction costs are bigger than the gains, no deal happens.")
add_ex("ext-neg", "Built from Regular 2024/25 · Q2 D", "p = 1200 − 4Q, supply p = 2Q, MC_E = 480. Market Q vs social Q, and the DWL of doing nothing?",
 ["Market: 1200 − 4Q = 2Q → Q = 200", "Social: 1200 − 4Q = 2Q + 480 → Q = 120",
  "DWL = ½·480·(200 − 120) = 19,200"], "Market 200, optimum 120, DWL 19,200, tax 480 fixes it")
add_ex("ext-permits", "Practice (made up)", "Two households must cut 10 units of water in total. Cutting costs A 2 per unit, B 5 per unit. Manager gives 5 cuts each. Can trading help?",
 ["Equal split: 5·2 + 5·5 = 35", "Let A do all 10 cuts (B pays A for it): 10·2 = 20",
  "Same total cut, 15 cheaper"], "Yes: trading moves the cutting to whoever does it cheapest")

# ---- game theory
add_opt("game", "Repeated game (prisoner's dilemma)", "\"played 7 times\", \"can cooperation be sustained?\"", "g-repeated")
add_opt("game", "Someone moves first (game tree)", "\"moves first\", \"sequential\", \"credible\"", "g-sequential")
add_trap("g-ide", "**Weakly** dominated (equal in one cell) is not strictly dominated — don't remove it when they ask for strict.")
add_trap("g-pure", "Ties give **several** best responses — that can create extra equilibria (e.g. a 2×4 with three NE).")

recipe("g-repeated", "Game theory", "Repeated prisoner's dilemma", short="Repeated game",
 spot=["The same game \"played N times\"", "\"can cooperation be sustained?\""],
 goal="Prediction with a known end vs an unknown end.",
 steps=[("**Known last round**: in the last round nobody can be punished → defect. Then the round before is like the last → defect. All the way back: **defect every round** (backward induction)."),
        ("**No known end** (could go on): cooperation can survive with \"I cooperate as long as you do\" strategies."),
        ("**Real data**: people cooperate early and drop near the end. Fixes: communication, punishment, reputation, unknown end.")])

recipe("g-sequential", "Game theory", "Game tree: one player moves first", short="Game tree",
 spot=["\"moves first\", \"observes\", \"sequential\", \"credible threat\""],
 goal="The subgame-perfect equilibrium.",
 steps=[("Start at the **end** of the tree. Pick the best move for whoever moves last."),
        ("Replace that branch with its payoff. Step back one move. Repeat."),
        ("A threat is **not credible** if carrying it out would hurt the player making it.")],
 examples=[("Practice (made up)", "Entrant: Out → (0, 10). In → Incumbent chooses Fight → (−2, 2) or Accommodate → (3, 5). (Entrant first.)",
   ["Last move: incumbent compares Fight 2 vs Accommodate 5 → Accommodate",
    "Entrant compares Out 0 vs In 3 → In"], "(In, Accommodate). The fight threat is not credible")])

# ---- oligopoly (old)
choice("olig", "Two or more firms competing (old exams 2011–2013)", short="Oligopoly", options=[
 ("Cournot: choose quantities at the same time", "\"Cournot\", \"simultaneously choose output\"", "o-cournot"),
 ("Stackelberg: one firm chooses first", "\"leader\", \"follower\", \"moves first\"", "o-stackelberg"),
 ("Bertrand: choose prices", "\"Bertrand\", \"compete in prices\"", "o-bertrand"),
])
recipe("o-cournot", "Oligopoly", "Cournot duopoly", short="Cournot",
 spot=["Two identical firms choose quantities simultaneously"],
 goal="q for each firm, total Q, P.",
 steps=[("Firm 1's MR treats q₂ as fixed: P = a − b(q₁ + q₂) → MR₁ = a − 2b·q₁ − b·q₂."),
        ("MR₁ = MC → q₁ in terms of q₂ (best response)."),
        ("Same firms → q₁ = q₂. Shortcut: q = (a − c) / (3b) each.")],
 examples=[("Regular 2013 · Q4", "P = 15 − Q, TC = 5Q each.",
   ["q = (15 − 5)/3 ≈ 3.33 each, Q ≈ 6.67, P ≈ 8.33",
    "Compare: monopoly Q = 5, P = 10 · competition Q = 10, P = 5"], "Cournot sits between monopoly and competition")])
recipe("o-stackelberg", "Oligopoly", "Stackelberg: leader and follower", short="Stackelberg",
 spot=["One firm picks quantity first, the other sees it"],
 goal="Leader q, follower q, price, profits.",
 steps=[("Follower's best response (as in Cournot): q₂ = (a − c − b·q₁)/(2b)."),
        ("Put it into the leader's demand, then leader does MR = MC. Shortcut (same costs): q₁ = (a − c)/(2b), q₂ = half of that."),
        ("Price from demand. Profit = (P − MC)·q − FC.")],
 examples=[("Regular 2011 · Q1 b", "P = 78 − 2Q, TC = 10 + 2Q each.",
   ["q₁ = (78 − 2)/(2·2) = 19", "q₂ = (76 − 2·19)/4 = 9.5", "P = 78 − 2·28.5 = 21",
    "π₁ = 19·19 − 10 = 351, π₂ = 9.5·19 − 10 = 170.5"], "Leader 19, follower 9.5, P = 21, profits 351 and 170.5")])
recipe("o-bertrand", "Oligopoly", "Bertrand: competing in prices", short="Bertrand",
 spot=["Identical firms choose prices"],
 goal="The price.",
 steps=[("Same product, same MC: whoever is cheaper takes all the buyers → they undercut each other."),
        ("Ends at **P = MC**, zero profit — even with only two firms.")])

# ---- risk & expected utility
choice("risk", "Risk & expected utility: what are they asking?", short="Risk", help=
"**EV** = average money. **EU** = average happiness. **CE** = sure money that feels as good as the gamble.", options=[
 ("Risk averse, neutral or loving?", "\"what is his attitude towards risk?\", U = √Y, Y², Y^{r}", "r-attitude"),
 ("Expected value & expected utility", "\"calculate EV, EU and U(EV)\"", "r-eu"),
 ("Certainty equivalent, risk premium, offer to buy/sell", "\"how much is she willing to pay\", \"minimum price to sell\", \"risk premium\"", "r-ce"),
 ("Insurance / protection / pay to avoid a risk", "\"maximum willingness to pay for insurance / the pass\"", "r-insurance"),
 ("Moving money from rich to poor", "\"does total utility rise if 1 kr moves from Linda to Mark?\"", "r-redis"),
])
recipe("r-attitude", "Risk", "Risk averse, neutral or loving?", short="Risk attitude",
 spot=["U(Y) given, \"attitude towards risk\""],
 goal="Name it from the shape of U.",
 steps=[("Look at the power of Y:", "U = √Y (power < 1) → curved down → **risk averse**",
         "U = 4Y (power = 1) → straight → **risk neutral**", "U = Y² (power > 1) → curved up → **risk loving**"),
        ("Formal: U″ < 0 averse, = 0 neutral, > 0 loving.", "U = Y^{r}: U″ = r(r − 1)·Y^{r−2} → r < 1 averse, r = 1 neutral, r > 1 loving")])
recipe("r-eu", "Risk", "Expected value, expected utility, U(EV)", short="EV & EU",
 spot=["Probabilities and money amounts", "\"calculate EV, EU\""],
 goal="Three numbers and a comparison.",
 steps=[("EV = Σ probability · money."),
        ("EU = Σ probability · U(money). Apply U **before** averaging."),
        ("U(EV) = U of the average."),
        ("EU < U(EV) → averse. EU = U(EV) → neutral. EU > U(EV) → loving.")],
 examples=[("Regular 2020/21 · Q2 B", "U = Y². 80%: 10 kr, 20%: 2000 kr.",
   ["EV = 0.8·10 + 0.2·2000 = 408", "EU = 0.8·100 + 0.2·4,000,000 = 800,080",
    "U(EV) = 408² = 166,464"], "EU > U(EV) → risk loving")],
 next=[("Certainty equivalent", "r-ce")])
recipe("r-ce", "Risk", "Certainty equivalent, risk premium, buy/sell a lottery", short="CE & risk premium",
 spot=["\"how much would she pay for the ticket\"", "\"minimum price to sell\"", "\"risk premium\"", "\"will he accept an offer of …\""],
 goal="CE and RP.",
 steps=[("Compute EU."), ("CE: solve U(CE) = EU.", "√: CE = EU²   ·   Y²: CE = √EU"),
        ("Risk premium = EV − CE (negative for a risk lover)."),
        ("Sell the lottery only for **at least CE**. Buy it only for **at most CE**.")],
 traps=["Prizes × 100 → EV, CE and RP all × 100 (for power utilities)."],
 examples=[("Regular 2017/18 · Q1 D", "U = √Y. 20%: 100, 80%: 25.",
   ["EV = 20 + 20 = 40", "EU = 0.2·10 + 0.8·5 = 6", "CE = 6² = 36", "RP = 40 − 36 = 4"], "CE = 36, risk premium = 4"),
  ("Regular 2022/23 · Q3 C–D", "Bob U = w². 30%: 0, 70%: 300. Someone offers 230 for his lottery.",
   ["EU = 0.7·90,000 = 63,000", "CE = √63,000 ≈ 251", "EV = 210 → RP = 210 − 251 = −41"],
   "Reject 230. Minimum price ≈ 251 (risk lover, negative RP)")])
recipe("r-insurance", "Risk", "Insurance: most you'd pay to remove a risk", short="Insurance / WTP",
 spot=["\"maximum willingness to pay\" for insurance, a pass, protection"],
 goal="The biggest sure payment that still beats taking the risk.",
 steps=[("EU without protection = Σ p · U(wealth in each case)."),
        ("With protection you're certain: U(W − X)."), ("Max WTP: U(W − X) = EU → solve X."),
        ("Buy if the price ≤ X.")],
 examples=[("Regular 2013 · Q3", "Pat: U = √W, W = 1000. 1% chance of a 700 fine; a pass costs 75. Then she thinks the chance is 10%.",
   ["1%: EU = 0.99·√1000 + 0.01·√300 ≈ 31.48 → 1000 − X = 31.48² ≈ 991 → X ≈ 9",
    "75 > 9 → don't buy",
    "10%: EU = 0.9·√1000 + 0.1·√300 ≈ 30.19 → X ≈ 88.4 → buy (75 < 88.4)"],
   "1%: max 9, don't buy. 10%: max 88.4, buy")])
recipe("r-redis", "Risk", "Moving money between people (diminishing MU)", short="Redistribution",
 spot=["Two people with the same U, different incomes, \"move 1 kr\""],
 goal="Does total utility rise?",
 steps=[("MU of money is higher for the poorer person (concave U)."),
        ("Moving 1 kr poor ← rich: the poor gain more than the rich lose → total rises."),
        ("Check with numbers: total U before vs after.")],
 examples=[("Retake 2023/24 · Q3 D–E", "U = 3√Y. Mark has 9, Linda 25. Move 1 kr from Linda to Mark.",
   ["Before: 3·3 + 3·5 = 24", "After: 3·√10 + 3·√24 ≈ 9.49 + 14.70 = 24.18"], "Total utility rises (24 → 24.18)")])

# ---- discussion
add_opt("disc", "Free entry experiment (cab drivers)", "\"how many drivers entered\", rounds of entry", "d-entry")
add_opt("disc", "Perfect-competition assumptions", "\"state the assumptions\", \"which assumption would you relax\"", "d-assumptions")
add_opt("disc", "Repeated prisoner's dilemma experiment", "\"played 4 rounds with a fixed partner\"", "g-repeated")
add_step("d-public", "Payoff check with numbers: endowment 10, each 1 put in pays 0.5 to everyone. Your payoff = 10 − c + 0.5·(all contributions). Putting in 1 more costs you 1 and returns 0.5 → free-riding pays.")
recipe("d-entry", "Explain in words", "Free entry experiment (cab drivers)", short="Entry experiment",
 spot=["Rounds where players choose to enter a market, long-run prediction given"],
 goal="Explain why entry goes up and down.",
 steps=[("Too many entered → losses → some leave next round."), ("Too few → profits → more enter."),
        ("Over the rounds it swings **around** the long-run number (zero profit). That's free entry at work.")])
recipe("d-assumptions", "Explain in words", "Perfect competition assumptions", short="PC assumptions",
 spot=["\"state the assumptions of perfect competition\"", "\"which assumption would you relax to explain …\""],
 goal="List them, then relax the right one.",
 steps=[("Many buyers & sellers (price takers) · same product · full information · free entry & exit · no transaction costs."),
        ("Prices differ between sellers (dentists)? Relax **same product** or **full information** (search costs)."),
        ("Tax: consumers pay more when it's on producers? Relax **full information** (they don't notice taxes in the price) or **price taking**.")])

N["edge-plan"]["next"] = [dict(label="Back to the start", to="start")]


# ============================================================ TREE v2 — few options per page, more levels
# (choice() overwrites the old menus; unreachable old menus are dropped below)
choice("start", "What is the question about?", short="Start", help=
"Look at what the question **gives** you. Pick the closest one.", options=[
 ("People choosing", "U(x, y) = … with a budget M · or a lottery: probabilities, √Y, Y², \"risk averse\"", "people"),
 ("Firms & markets", "TC = … · demand / supply curves · \"monopoly\" · a tax or subsidy · pollution", "firms"),
 ("Games & strategy", "a payoff table with two players · \"Nash\" · \"moves first\"", "games"),
 ("Explain in words", "\"In class we played…\" · \"use your economic intuition\" · no numbers", "disc"),
 ("Something else", "old topics (oligopoly, preference rules) · a type you've never seen", "edge"),
])

# ---------------- PEOPLE
choice("people", "What are they choosing?", short="People choosing", options=[
 ("Goods to buy", "U(x, y) = … and a budget / prices", "cc"),
 ("A risky gamble", "probabilities, a lottery, insurance, U(Y) = √Y or Y²", "risk"),
])
choice("cc", "Goods to buy: what do they ask you to find?", short="Buying goods", options=[
 ("The best bundle", "\"Find the optimal consumption of x and y\"", "cc-best"),
 ("MU, MRS, or checking a bundle", "\"Calculate the marginal utility\" · \"Is x = 12, y = 4 optimal?\"", "cc-margin"),
 ("Something about prices or income", "\"What price makes him switch?\" · \"find p_x and p_y\" · \"as a function of M\"", "cc-prices"),
 ("A graph or a theory question", "\"income and substitution effect\" · \"which property of preferences is violated\"", "cc-theory"),
])
choice("cc-best", "The best bundle: what does U look like?", short="Best bundle", help="Find U in the question.", options=[
 ("Multiplied with powers: U = x^{a}·y^{b}", "Cobb-Douglas — e.g. x^{1/4}·y^{3/4}, x²·y, 0.4·ln x + 0.6·ln y", "cc-cd"),
 ("Added, no powers: U = a·x + b·y", "Perfect substitutes — e.g. 4x + 2y, x + 3y", "cc-subs"),
 ("U = min{ … , … }", "Perfect complements — e.g. min{x, 4y}", "cc-comp"),
])
choice("cc-margin", "MU, MRS, or checking a bundle?", short="MU / MRS", options=[
 ("Find MU or MRS", "\"Calculate MU_x, MU_y and derive the MRS\" · \"how many bananas would she give up\"", "cc-mu"),
 ("Is this bundle affordable / optimal?", "They give you numbers for x and y", "cc-check"),
])
choice("cc-prices", "Prices or income: which one?", short="Prices / income", options=[
 ("The price that makes them switch good", "Perfect substitutes · \"minimum price … only consume x\"", "cc-switch"),
 ("The prices that make a given bundle optimal", "\"wants him to consume exactly x = 40, y = 5\"", "cc-inverse"),
 ("Demand written with M or p in it", "\"as a function of M\" · \"derive the demand curve\"", "cc-demandfn"),
])
choice("cc-theory", "Graph or theory: which one?", short="Theory", options=[
 ("Income & substitution effect", "\"explain with a graph\" a price change", "cc-incsub"),
 ("Preference rules (old exams)", "\"which property of preferences is violated?\"", "cc-axioms"),
])
choice("risk", "A risky gamble: what do they ask?", short="Risk", help=
"**EV** = average money. **EU** = average happiness. **CE** = sure money that feels as good as the gamble.", options=[
 ("What kind of person is this?", "\"attitude towards risk\" · risk averse / neutral / loving", "r-attitude"),
 ("What is the gamble worth?", "EV, EU, certainty equivalent, risk premium, buy or sell it", "risk-value"),
 ("Paying to avoid a risk", "insurance · a protection · \"maximum willingness to pay\"", "r-insurance"),
 ("Moving money between two people", "\"does total utility rise if 1 kr moves…\"", "r-redis"),
])
choice("risk-value", "What is the gamble worth: which number?", short="Value of a gamble", options=[
 ("EV, EU and U(EV)", "\"calculate the expected value and expected utility\"", "r-eu"),
 ("Certainty equivalent / risk premium / a price for it", "\"how much would she pay\" · \"minimum price to sell\" · \"accept 230?\"", "r-ce"),
])

# ---------------- FIRMS & MARKETS
choice("firms", "How many sellers are there?", short="Firms & markets", help=
"Read the words: \"perfectly competitive\" = many. \"monopoly\" = one. \"duopoly / Cournot\" = a few. Only demand + supply curves, no single firm = the whole market.", options=[
 ("Many small firms (price takers)", "\"perfectly competitive\" + one firm's TC · \"short run\", \"long run\", \"how many firms\"", "pc"),
 ("One seller (monopoly)", "\"monopoly\", \"monopolist\", \"price discriminate\"", "mono"),
 ("A whole market: demand + supply curves", "equilibrium · elasticity · tax · subsidy · pollution", "mkt"),
 ("A few firms (old exams)", "\"Cournot\", \"Stackelberg\", \"Bertrand\", \"duopoly\"", "olig"),
])
choice("pc", "Many small firms: what's the time frame?", short="Perfect competition", options=[
 ("Just the costs (no price yet)", "\"What are AC, FC, VC, AVC, MC?\" · production function K, L · supply curve", "pc-costgroup"),
 ("Short run (a price is given)", "\"the price in the short run is 10\" · produce or shut down · how many firms now", "pc-srgroup"),
 ("Long run", "\"in the long run\" · \"more or fewer firms\" · long-run price", "pc-lr"),
])
choice("pc-costgroup", "Costs: what are you given?", short="Costs", options=[
 ("TC = … and they want the cost formulas", "TC = q² + 4q + 16 → FC, VC, AC, AVC, MC", "pc-costs"),
 ("TC = … and they want the supply curve", "\"derive the firm's supply\" · cubic TC", "pc-supply"),
 ("Q = K^{a}·L^{b} (inputs)", "MRTS · returns to scale · cheapest K and L", "pc-production"),
])
choice("pc-srgroup", "Short run: what do they ask?", short="Short run", options=[
 ("How much to make, profit, shut down?", "\"optimal quantity and profit\" · \"produce or shut down\"", "pc-sr"),
 ("How many firms are in the market?", "market demand Q = … is given", "pc-nfirms"),
])
choice("mono", "One seller: how many markets?", short="Monopoly", help=
"A monopolist uses **MR = MC**, then reads the price off **demand**.", options=[
 ("One market", "one demand curve + TC", "mono-one"),
 ("Two markets / two groups", "Rural & Urban · Denmark & Sweden · two demand curves", "mono-two"),
 ("The government steps in", "a price cap · a tax · a subsidy to the monopolist", "mono-gov"),
])
choice("mono-one", "One market: what do they ask?", short="One market", options=[
 ("Quantity, price, profit", "\"find the optimal quantity and price and the profit\"", "mono-basic"),
 ("CS, PS, deadweight loss", "\"consumer surplus\" · \"deadweight loss from the market being monopolistic\"", "mono-welfare"),
 ("Market power or elasticity", "\"markup\" · \"Lerner\" · \"which consumers are more inelastic\"", "mono-power"),
 ("Just the cost formulas", "\"What is AC, MC, AVC, FC of the company?\"", "pc-costs"),
])
choice("mono-power", "Market power or elasticity?", short="Market power", options=[
 ("Markup / Lerner index", "\"price markup\" · \"a lot of or little market power\"", "mono-lerner"),
 ("Slopes / which group is more inelastic", "\"compute the slope ΔQ/ΔP\" · \"more inelastic\"", "mono-elast"),
])
choice("mono-two", "Two markets: can it charge different prices?", short="Two markets", options=[
 ("Yes — different price in each", "\"can price discriminate\"", "mono-pd"),
 ("No — one price for everyone", "\"not able to price discriminate\"", "mono-uniform"),
])
choice("mono-gov", "The government steps in: with what?", short="Government", options=[
 ("A price cap", "\"cannot charge more than …\"", "mono-cap"),
 ("A tax", "\"tax of … per unit\"", "mono-tax"),
 ("A subsidy", "\"subsidize the monopolist… as much as a perfectly competitive market\"", "mono-subsidy"),
])
choice("mkt", "A whole market: is anyone interfering?", short="Whole market", options=[
 ("No — just the market", "\"find the equilibrium\" · \"elasticity\" · two groups of buyers", "mkt-plain"),
 ("Yes — the government (tax, subsidy, price rule)", "τ = … · s = … · \"price ceiling\"", "mkt-gov"),
 ("Yes — side effects on others (externality)", "MC_E · MB_E · pollution · smoke · permits", "ext"),
])
choice("mkt-plain", "Just the market: what do they ask?", short="No interference", options=[
 ("Equilibrium price and quantity", "\"What is the equilibrium price and quantity?\"", "sd-eq"),
 ("Elasticity", "\"elasticity of demand / supply at the equilibrium\"", "sd-elast"),
 ("Two groups → one demand", "two demand curves · \"market / aggregate demand\"", "sd-aggregate"),
])
choice("mkt-gov", "The government: which tool?", short="Government tool", options=[
 ("A tax", "\"tax on consumers / producers\", τ = …", "mkt-tax"),
 ("A subsidy", "\"per-unit subsidy s = …\"", "sd-subsidy"),
 ("A maximum or minimum price", "\"price ceiling\" · \"price floor\"", "sd-ceiling"),
])
choice("mkt-tax", "A tax: what do they ask?", short="Tax", options=[
 ("New prices and quantity", "\"quantity, the price consumers pay and producers pocket\"", "sd-tax"),
 ("CS lost / deadweight loss", "\"how much consumer surplus is lost\" · \"DWL\"", "sd-welfare"),
 ("Who pays the tax?", "\"what % is paid by consumers\" · \"which consumers pay the larger share\"", "mkt-taxwho"),
 ("Which market should be taxed?", "two markets · \"maximise revenue\" · \"smallest loss\"", "sd-whichmarket"),
])
choice("mkt-taxwho", "Who pays: with numbers or in words?", short="Who pays", options=[
 ("With numbers (%)", "\"what percentage of the tax is paid by consumers\"", "sd-share"),
 ("In words (assumptions)", "tax on consumers in A vs producers in B · \"state the assumptions\"", "sd-incidence"),
])
choice("ext", "Side effects: is there a number for the effect?", short="Externalities", options=[
 ("Yes — a harm per unit (MC_E = …)", "pollution, sugar, \"damage of 480 per unit\"", "ext-neg"),
 ("Yes — a benefit per unit (MB_E = …)", "vaccines, \"benefit to others of 40\"", "ext-pos"),
 ("Two people can make a deal", "\"Greg smokes at the window\" · payoff table · \"private agreement\"", "ext-coase"),
 ("No numbers", "\"permits\" · \"explain the effect\" · \"tools the government could use\"", "ext-nonum"),
])
choice("ext-nonum", "No numbers: permits or explain?", short="No numbers", options=[
 ("Permits / quotas", "\"how many permits\" · \"how to allocate them\"", "ext-permits"),
 ("Explain the effect and the fixes", "\"effect on price and quantity\" · \"two tools\" · \"trade-offs\"", "ext-words"),
])

# ---------------- GAMES
choice("games", "How do the players move?", short="Games", options=[
 ("At the same time (a table)", "a payoff matrix, \"simultaneously\"", "game"),
 ("One after the other (a tree)", "\"moves first\", \"observes\", \"credible\"", "g-sequential"),
 ("The same game many times", "\"played 7 times\", \"cooperation sustained?\"", "g-repeated"),
])
choice("game", "A table: what do they ask?", short="Game table", options=[
 ("Find the equilibria", "\"Nash equilibria in pure strategies\" · \"mixed strategy\"", "game-eq"),
 ("Remove dominated strategies", "\"strictly dominated\" · \"iterated elimination\"", "g-ide"),
 ("Best reply to a given mix", "\"plays 50-50 and he knows it\"", "g-br"),
 ("Change the payoffs", "\"payoff = total surplus\" · \"commit to transfer\"", "g-change"),
])
choice("game-eq", "Equilibria: pure or mixed?", short="Equilibria", help="Always start with pure. If there are none, or they ask for mixed, go to mixed.", options=[
 ("Pure strategies", "\"Are there any Nash equilibria in pure strategies?\"", "g-pure"),
 ("Mixed strategies", "\"Find the mixed strategy Nash equilibrium\" · penalty kicks", "g-mixed"),
])

# ---------------- EXPLAIN IN WORDS
choice("disc", "Explain in words: what is it about?", short="Explain in words", options=[
 ("A game we played in class", "ultimatum · public goods · trading pit · cab drivers · prisoner's dilemma", "disc-exp"),
 ("A concept or a policy", "elasticity · externalities · competition assumptions · pros & cons", "disc-concept"),
 ("How to write any explain answer", "the 4-line formula", "d-howto"),
])
choice("disc-exp", "Which class game?", short="Class game", options=[
 ("Ultimatum game", "proposer / receiver split 100 dkk", "d-ultimatum"),
 ("Public goods game", "put money in a group pot · contributions fall", "d-public"),
 ("A market game", "trading pit (buyers & sellers) · cab drivers entering", "disc-market"),
 ("Prisoner's dilemma over rounds", "\"played 4 rounds with a fixed partner\"", "g-repeated"),
])
choice("disc-market", "Which market game?", short="Market game", options=[
 ("Trading pit", "buyers and sellers with secret max / min prices", "d-pit"),
 ("Cab drivers / entry", "rounds where players choose to enter", "d-entry"),
])
choice("disc-concept", "Which concept?", short="Concept", options=[
 ("Elasticity", "\"which parent faces a higher cost\" · sin taxes · habits", "d-elast"),
 ("Externalities", "\"effect on price and quantity\" · \"tools\"", "ext-words"),
 ("Perfect competition assumptions", "\"state the assumptions\" · \"which assumption to relax\"", "d-assumptions"),
 ("Pros & cons", "\"two arguments in favor and two against\"", "d-proscons"),
])

# ---------------- SOMETHING ELSE
choice("edge", "Something else: closest match?", short="Something else", help=
"Older papers (2011–2013) had a few topics that haven't come back. Some variants are **likely** but haven't shown up yet.", options=[
 ("Old topics", "oligopoly · preference rules · income & substitution graph", "edge-old"),
 ("Likely but not seen yet", "game trees · price floors · permits with numbers", "edge-likely"),
 ("Nothing fits", "use the general attack plan", "edge-plan"),
])
choice("edge-old", "Old topics: which?", short="Old topics", options=[
 ("A few firms competing", "Cournot · Stackelberg · Bertrand", "olig"),
 ("Preference rules", "\"which property is violated?\"", "cc-axioms"),
 ("Income & substitution graph", "\"explain with a graph\"", "cc-incsub"),
])
choice("edge-likely", "Likely but not seen yet: which?", short="Likely", options=[
 ("A game tree (someone moves first)", "backward induction · credible threats", "g-sequential"),
 ("Price ceiling or floor", "\"maximum / minimum price\"", "sd-ceiling"),
 ("Permits with numbers", "two people with different cutting costs", "ext-permits"),
 ("Elasticity & revenue", "\"should the firm raise its price?\"", "sd-elast"),
])

# drop menus that are no longer reachable
import collections as _c
_seen = {"start"}; _q = _c.deque(["start"])
while _q:
    _i = _q.popleft()
    for _o in (N[_i].get("options") or []) + (N[_i].get("next") or []):
        if _o["to"] in N and _o["to"] not in _seen: _seen.add(_o["to"]); _q.append(_o["to"])
for _k in [k for k in N if k not in _seen]:
    print("dropping unreachable:", _k, N[_k]["type"]); del N[_k]
_maxopt = max(len(n.get("options") or []) for n in N.values())
print("max options on a page:", _maxopt)


# ============================================================ TREE v3 — start = real topics; examples shown under each link
choice("start", "Which topic is the question about?", short="Start", help=
"Read the short description under each topic, then click the one that matches your question.", options=[
 ("Consumer choice", "", "cc"),
 ("Risk & expected utility", "", "risk"),
 ("Firm costs & perfect competition", "", "pc"),
 ("Monopoly & price discrimination", "", "mono"),
 ("Supply & demand, taxes & subsidies", "", "sd-topic"),
 ("Externalities", "", "ext"),
 ("Game theory", "", "game-topic"),
 ("Experiments & explain-in-words", "", "disc"),
 ("Other / old / never-seen types", "", "edge"),
])
choice("sd-topic", "Supply & demand, taxes & subsidies: which kind of question?", short="Supply & demand", options=[
 ("Equilibrium price and quantity", "", "sd-eq"),
 ("Elasticity", "", "sd-elast"),
 ("Two groups → one market demand", "", "sd-aggregate"),
 ("A tax", "", "mkt-tax"),
 ("A subsidy", "", "sd-subsidy"),
 ("A price ceiling or floor", "", "sd-ceiling"),
])
choice("game-topic", "Game theory: which kind of question?", short="Game theory", options=[
 ("Nash equilibrium in pure strategies", "", "g-pure"),
 ("Mixed-strategy equilibrium", "", "g-mixed"),
 ("Dominated strategies / iterated elimination", "", "g-ide"),
 ("Best reply to a given mix (e.g. 50-50)", "", "g-br"),
 ("Change the payoffs (surplus, transfers)", "", "g-change"),
 ("Someone moves first (game tree)", "", "g-sequential"),
 ("The same game played many times", "", "g-repeated"),
])
# topic pages: plain titles, examples come from the level below
for _id in ["cc","risk","pc","mono","ext","disc","edge"]:
    N[_id]["title"] = N[_id]["short"] + ": which kind of question?"
N["edge"]["short"] = "Other"; N["edge"]["title"] = "Other / old / never-seen types: which kind?"
N["pc"]["short"] = "Perfect competition"; N["mono"]["short"] = "Monopoly"
_seen = {"start"}; _q = _c.deque(["start"])
while _q:
    _i = _q.popleft()
    for _o in (N[_i].get("options") or []) + (N[_i].get("next") or []):
        if _o["to"] in N and _o["to"] not in _seen: _seen.add(_o["to"]); _q.append(_o["to"])
for _k in [k for k in N if k not in _seen]:
    print("dropping unreachable:", _k); del N[_k]


# clearer stand-alone labels (they're also shown as examples one level up)
_relabel = {
 ("ext","ext-neg"): "A harm per unit is given (MC_E = …)",
 ("ext","ext-pos"): "A benefit per unit is given (MB_E = …)",
 ("ext","ext-coase"): "Two people can make a deal (Coase)",
 ("ext","ext-nonum"): "No numbers: permits, or explain the effect",
 ("mono-two","mono-pd"): "Price discrimination (a different price in each)",
 ("mono-two","mono-uniform"): "One price for both markets",
 ("pc","pc-costgroup"): "Cost formulas from TC (no price yet)",
 ("pc","pc-srgroup"): "Short run: a price is given",
 ("pc","pc-lr"): "Long run: price, firm size, number of firms",
 ("risk","r-attitude"): "Risk averse, neutral or loving?",
 ("risk","risk-value"): "Value of a gamble (EV, EU, CE, risk premium)",
 ("risk","r-insurance"): "Paying to avoid a risk (insurance)",
 ("risk","r-redis"): "Moving money between two people",
 ("ext-nonum","ext-permits"): "Permits / quotas",
 ("ext-nonum","ext-words"): "Explain the effect and the fixes",
 ("mono","mono-one"): "One market",
 ("mono","mono-two"): "Two markets (e.g. Rural & Urban)",
 ("mono","mono-gov"): "The government steps in (cap, tax, subsidy)",
 ("edge","edge-plan"): "Nothing fits: general attack plan",
}
for (_n, _t), _l in _relabel.items():
    for _o in N[_n]["options"]:
        if _o["to"] == _t: _o["label"] = _l


# descriptions under each link (what it is + how you recognise it) — plain text, not links
_desc = {
 ("start","cc"): "A person splits a budget between two goods to be as happy as possible. You see a utility function U(x, y), a budget M and prices p_x, p_y.",
 ("start","risk"): "A person faces a gamble with chances. You see probabilities (20% / 80%), U(Y) like √Y or Y², and words like lottery, insurance, risk averse.",
 ("start","pc"): "Many small firms that just take the market price. You see TC = … for one firm, a price, and \"short run\", \"long run\" or \"how many firms\".",
 ("start","mono"): "One firm sets the price itself. You see \"monopoly\" or \"monopolist\", a demand curve and TC — sometimes two markets or a price cap.",
 ("start","sd-topic"): "A whole market with a demand curve and a supply curve. You find where they meet; then the government may add a tax, a subsidy or a price limit.",
 ("start","ext"): "Buying or producing hurts or helps people outside the deal. You see MC_E or MB_E, pollution, smoke, vaccines, \"socially optimal\", permits.",
 ("start","game-topic"): "Two players choose actions and each payoff depends on both. You see a payoff table (matrix) or someone moving first.",
 ("start","disc"): "No calculation — explain with economic intuition. You see \"In class we played…\", \"use your intuition\", \"motivate your answer\".",
 ("start","edge"): "Topics from the old exams (oligopoly, preference rules) and question types that haven't shown up yet but could.",
 ("sd-topic","sd-eq"): "Where demand meets supply. Watch out for Q = … vs p = … forms.",
 ("sd-topic","sd-elast"): "How strongly quantity reacts to price at one point: ε = (ΔQ/ΔP)·P/Q.",
 ("sd-topic","sd-aggregate"): "Two buyer groups added into one market demand — it usually has a kink.",
 ("sd-topic","mkt-tax"): "A per-unit tax τ or t: new prices, quantity, revenue, CS lost, DWL, who pays.",
 ("sd-topic","sd-subsidy"): "The government pays s per unit: buyers pay less, sellers get more.",
 ("sd-topic","sd-ceiling"): "A maximum price (ceiling) or minimum price (floor): shortage or surplus.",
 ("game-topic","g-pure"): "Find the cells where nobody wants to switch. Always do this first.",
 ("game-topic","g-mixed"): "Players randomise; each one's mix makes the other indifferent.",
 ("game-topic","g-ide"): "Cross out actions that are always worse, again and again.",
 ("game-topic","g-br"): "One player's mix is known (e.g. 50-50): what does the other do?",
 ("game-topic","g-change"): "Payoffs are rewritten (total surplus, transfers, promises): find the new equilibrium.",
 ("game-topic","g-sequential"): "One player moves first, the other sees it. Solve from the end.",
 ("game-topic","g-repeated"): "The same game is played several rounds. Can they keep cooperating?",
}
for (_n, _t), _d in _desc.items():
    for _o in N[_n]["options"]:
        if _o["to"] == _t: _o["cue"] = _d
_missing = [(k, o["to"]) for k, n in N.items() if n["type"] == "choice" for o in n["options"] if not o.get("cue")]
print("options without a description:", _missing)


# ============================================================ SYMBOLIC EQUATIONS
# (a) under each calculation step: the general equation in symbols
STEPM = {
 ("cc-cd",2): ["p_x·x* + p_y·y* = M"],
 ("cc-subs",2): ["a/p_x = b/p_y → any (x, y) with p_x·x + p_y·y = M"],
 ("cc-mu",0): ("set", ["MU_x = ∂U/∂x", "power rule: x^{a} → a·x^{a−1}"]),
 ("cc-mu",1): ["MU_y = ∂U/∂y"],
 ("cc-check",2): ["x* = [a/(a+b)]·M/p_x ,  y* = [b/(a+b)]·M/p_y"],
 ("cc-switch",1): ["a/p_x = b/p_y → solve for the unknown price"],
 ("cc-switch",2): ["only x: a/p_x > b/p_y (strict) → next integer"],
 ("pc-sr",2): ["shut down if p < min AVC", "min AVC: dAVC/dq = 0"],
 ("pc-nfirms",0): ["Q = Q_D(p̂)   (p̂ = the price given in the question)"],
 ("pc-lr",0): ["π_SR > 0 → enter ,  π_SR < 0 → leave"],
 ("pc-lr",2): ["p_LR = AC(q_LR)"],
 ("pc-lr",3): ["Q = Q_D(p_LR)", "n = Q / q_LR", "π = p_LR·q_LR − TC(q_LR) = 0"],
 ("mono-basic",2): ["MR(Q) = MC(Q) → Q*"],
 ("mono-basic",3): ["P* = P(Q*)   (the demand curve)"],
 ("mono-basic",4): ["π = P*·Q* − TC(Q*)"],
 ("mono-pd",0): ["P_1(Q_1) and P_2(Q_2): two separate demands"],
 ("mono-pd",2): ["π = π_1 + π_2"],
 ("mono-pd",3): ["|ε_1| < |ε_2| → P_1 > P_2"],
 ("mono-pd",4): ["MR_1(q_1) = MR_2(q_2) = MC(q_1 + q_2)", "q_i < 0 → set q_i = 0"],
 ("mono-cap",0): ["p ≤ p̄ → MR = p̄ for Q up to Q_D(p̄)"],
 ("mono-cap",1): ["p̄ < MC → Q = 0, CS = 0"],
 ("mono-cap",2): ["MC ≤ p̄ < P* → Q = Q_D(p̄)"],
 ("mono-cap",3): ["p̄ = MC → Q = Q_D(MC)", "CS = ½·(top − p̄)·Q"],
 ("mono-subsidy",0): ["P(Q_c) = MC → Q_c"],
 ("mono-subsidy",2): ["Cost = s·Q_c"],
 ("mono-subsidy",3): ["W = CS + PS − s·Q_c"],
 ("mono-elast",1): ["ε = (ΔQ/ΔP)·P/Q"],
 ("mono-elast",2): ["compare |ε_1(P)| and |ε_2(P)| at the same P"],
 ("sd-eq",0): ["Q_D(p) and Q_S(p)   (or P_D(Q) and P_S(Q))"],
 ("sd-eq",1): ["Q_D(p) = Q_S(p) → p*"],
 ("sd-eq",2): ["Q* = Q_D(p*)"],
 ("sd-elast",2): ["|ε| > 1 elastic · |ε| < 1 inelastic · |ε| = 1 unit elastic"],
 ("sd-elast",3): ["|ε| < 1: p↑ → revenue p·Q ↑"],
 ("sd-tax",0): ["p_b = p_s + t"],
 ("sd-tax",2): ["p_s → p_b = p_s + t → Q = Q_S(p_s)"],
 ("sd-tax",3): ["Revenue = t·Q"],
 ("sd-subsidy",0): ["p_s = p_b + s"],
 ("sd-subsidy",2): ["Cost = s·Q"],
 ("sd-subsidy",3): ["s = P_D(Q_target) − P_S(Q_target)"],
 ("sd-welfare",0): ["top = P_D(0)   (price where Q = 0)"],
 ("sd-welfare",1): ("set", ["CS = ½·(top − p_b)·Q", "CS lost = CS_before − CS_after"]),
 ("sd-welfare",2): ["DWL = ½·t·(Q_before − Q_after)"],
 ("ext-neg",1): ["P_D(Q) = P_S(Q) + MC_E → Q_social"],
 ("ext-neg",2): ["t* = MC_E"],
 ("ext-neg",3): ["MR(Q) = MC(Q) → Q_monopoly"],
 ("ext-pos",0): ("set", ["P_social(Q) = P_D(Q) + MB_E"]),
 ("ext-pos",1): ["P_social(Q) = P_S(Q) → Q_social"],
 ("ext-pos",2): ["s* = MB_E"],
 ("ext-pos",3): ["difference = s_old·Q_old − MB_E·Q_social"],
 ("ext-coase",0): ["W = U_A + U_B for each action → pick the biggest"],
 ("ext-coase",2): ["gain = ΔU_other − ΔU_actor > 0 → a deal exists"],
 ("ext-coase",3): ["ΔU_actor ≤ payment ≤ ΔU_other"],
 ("g-pure",2): ["NE: a* = BR(b*) and b* = BR(a*)"],
 ("g-ide",0): ["A strictly dominated by B: u(A, ·) < u(B, ·) in every case"],
 ("g-mixed",2): ["(Up: p, Down: 1 − p) ,  (Left: q, Right: 1 − q)"],
 ("g-br",0): ["E[u(Up)] = q·u(Up, L) + (1 − q)·u(Up, R)"],
 ("g-br",1): ["choose the action with the biggest E[u]"],
 ("g-change",0): ["surplus: new u_i(cell) = u_1 + u_2", "transfer: u_i ± T"],
 ("g-change",3): ["u_R(Out) + T > u_R(best other) → T"],
 ("cc-demandfn",1): ["∂x*/∂M > 0 → normal good"],
 ("cc-demandfn",2): ["x* = [a/(a+b)]·M/p_x → ε = (∂x*/∂p_x)·p_x/x* = −1"],
 ("cc-inverse",0): ["MRS(x_target, y_target) = p_x / p_y"],
 ("cc-inverse",1): ["p_y = p_x / MRS"],
 ("cc-inverse",2): ["p_x·x + p_y·y = M → p_x, p_y"],
 ("sd-aggregate",1): ["q_i = 0 if p ≥ top_i"],
 ("sd-aggregate",2): ["Q(p) = q_1(p) + q_2(p) for p below both tops"],
 ("sd-aggregate",3): ["kink at p = min(top_1, top_2)"],
 ("sd-share",0): ["Q_D(P*) = Q_S(P*) → P* ;  tax → p_b"],
 ("sd-share",1): ("set", ["consumer share = (p_b − P*) / t", "producer share = 1 − consumer share"]),
 ("sd-share",2): ["consumer share = ε_S / (ε_S + |ε_D|)"],
 ("sd-whichmarket",0): ["P_D(Q) − t = P_S(Q) in each market"],
 ("sd-whichmarket",1): ["Rev = t·Q_new ;  CS lost = CS_before − CS_after"],
 ("sd-whichmarket",2): ["|ε| small → Q falls little → revenue big"],
 ("sd-ceiling",0): ["p̄ < P* → Q = Q_S(p̄) ;  shortage = Q_D(p̄) − Q_S(p̄)"],
 ("sd-ceiling",1): ["p_floor > P* → Q = Q_D(p_floor) ;  surplus = Q_S − Q_D"],
 ("sd-ceiling",2): ["DWL = ½·(P_D(Q) − P_S(Q))·(Q* − Q)"],
 ("mono-uniform",0): ["Q(P) = Q_1(P) + Q_2(P)"],
 ("mono-uniform",1): ["P(Q) = inverse of Q(P)"],
 ("mono-uniform",2): ["MR(Q) = MC → Q* → P* = P(Q*)"],
 ("mono-uniform",3): ["P* < top_1 and P* < top_2"],
 ("mono-tax",1): ["MR = (a − t) − 2b·Q"],
 ("mono-tax",2): ["MR = MC → Q* ;  p_consumer = a − b·Q* ;  p_firm = p_consumer − t"],
 ("mono-lerner",0): ["MR(Q) = MC(Q) → Q*, P*, MC(Q*)"],
 ("mono-lerner",2): ["L → 1: lots of power · L → 0: like competition"],
 ("pc-supply",0): ["MC = dTC/dq"],
 ("pc-supply",1): ["dAVC/dq = 0 → q_min → min AVC"],
 ("pc-supply",2): ["p = MC(q) for p ≥ min AVC ;  q = 0 below"],
 ("pc-supply",3): ["Q_S(p) = n·q(p)"],
 ("pc-production",0): ["MP_L = ∂Q/∂L ,  MP_K = ∂Q/∂K"],
 ("pc-production",1): ["MRTS = MP_L / MP_K"],
 ("pc-production",2): ["MP_L / MP_K = w / r → K(L) → Q(K(L), L) = Q̄"],
 ("pc-production",3): ["a + b > 1 increasing · = 1 constant · < 1 decreasing"],
 ("pc-production",4): ["L(Q) → VC = w·L(Q) → MC = dVC/dQ → p = MC"],
 ("g-sequential",0): ["last mover: pick max u_last"],
 ("g-sequential",1): ["replace the node by its payoff ;  step back"],
 ("o-cournot",0): ["P = a − b(q_1 + q_2) → MR_1 = a − 2b·q_1 − b·q_2"],
 ("o-cournot",1): ["MR_1 = c → q_1 = (a − c − b·q_2) / (2b)"],
 ("o-cournot",2): ["q_1 = q_2 = (a − c) / (3b)"],
 ("o-stackelberg",0): ["q_2 = (a − c − b·q_1) / (2b)"],
 ("o-stackelberg",1): ["q_1 = (a − c) / (2b) ,  q_2 = q_1 / 2"],
 ("o-stackelberg",2): ["P = a − b(q_1 + q_2) ;  π_i = (P − c)·q_i − FC"],
 ("r-eu",0): ["EV = Σ p_i·Y_i"],
 ("r-eu",1): ["EU = Σ p_i·U(Y_i)"],
 ("r-eu",2): ["U(EV)"],
 ("r-eu",3): ["EU < U(EV) averse · EU = U(EV) neutral · EU > U(EV) loving"],
 ("r-ce",0): ["EU = Σ p_i·U(Y_i)"],
 ("r-ce",2): ["RP = EV − CE"],
 ("r-ce",3): ["sell if price ≥ CE ;  buy if price ≤ CE"],
 ("r-insurance",0): ["EU = Σ p_i·U(W_i)"],
 ("r-insurance",1): ["U(W − X)"],
 ("r-insurance",2): ["U(W − X) = EU → X_max"],
 ("r-insurance",3): ["buy if price ≤ X_max"],
 ("r-redis",0): ["MU(Y) = U′(Y) is bigger when Y is small"],
 ("r-redis",1): ["gain ≈ MU_poor − MU_rich > 0"],
 ("r-redis",2): ["U(Y_A + 1) + U(Y_B − 1)  vs  U(Y_A) + U(Y_B)"],
}
for (rid, i), lines in STEPM.items():
    st = N[rid]["steps"][i]
    if isinstance(lines, tuple): st["m"] = list(lines[1])
    else: st["m"] = st["m"] + list(lines)

# (b) above each worked example line: the equation it uses, in symbols
SYM = {
 "cc-cd": [["share_x = a/(a+b) ,  share_y = b/(a+b)", "x* = share_x·M / p_x", "y* = share_y·M / p_y", "p_x·x* + p_y·y* = M"],
           ["x* = share_x·M / p_x", "y* = share_y·M / p_y"],
           ["x* = [a/(a+b)]·M / p_x", "y* = [b/(a+b)]·M / p_y"],
           ["a + b", "share_X = a/(a+b) ,  share_Y = b/(a+b)", "X* = share_X·M / P_X", "Y* = share_Y·M / P_Y"],
           ["share_X = a/(a+b) ,  share_Y = b/(a+b)", "X* = share_X·M / P_X", "Y* = share_Y·M / P_Y", "U* = U(X*, Y*)"]],
 "cc-subs": [["MU_x / p_x", "MU_y / p_y", "y* = M / p_y ,  x* = 0"],
             ["MU_x / p_x", "MU_y / p_y", "y* = M / p_y ,  x* = 0"],
             ["MU_x/p_x vs MU_y/p_y → x* = M / p_x", "MU_x/p_x vs MU_y/p_y → x* = M / p_x"],
             ["MU_x / p_x", "MU_y / p_y", "MU_x/p_x = MU_y/p_y"]],
 "cc-comp": [["a·x = b·y", "p_x·(4y) + p_y·y = M", "p_x·(4y) + p_y·y = M"],
             ["a·x = b·y", "p_x·x + p_y·(2x) = M", "U = min{2x, y}"]],
 "cc-mu": [["MU_x = ∂U/∂x", "MU_y = ∂U/∂y", "MRS = MU_x / MU_y"],
           ["MU_x = ∂U/∂x", "MU_x(x = 25, y = 1)", "MU_x(x = 64, y = 1)"],
           ["MU_A = ∂U/∂A ,  MU_B = ∂U/∂B", "MRS = MU_A / MU_B", "MRS(A = 3, B = 9)", "MRS = P_A / P_B"]],
 "cc-check": [["p_x·x + p_y·y  vs  M", "MRS(x, y)", "p_x / p_y", "MRS  vs  p_x / p_y", "x* = [a/(a+b)]·M/p_x ,  y* = [b/(a+b)]·M/p_y"]],
 "cc-switch": [["a/p_x > b/p_y", "solve for p_y", "a/p_x = b/p_y"],
               ["b/p_y > a/p_x", "solve for p_x", "a/p_x = b/p_y", "y* = M / p_y"]],
 "pc-costs": [["FC = TC(0)", "VC = TC − FC", "AC = TC / q", "AVC = VC / q", "MC = dTC/dq"],
              ["FC = TC(0)", "AC = TC/Q ,  AVC = VC/Q", "MC = dTC/dQ"]],
 "pc-sr": [["p = MC(q) → q*", "π = p·q* − TC(q*)", "p  vs  min AVC"]],
 "pc-nfirms": [["Q = Q_D(p̂)   (p̂ = the price given in the question)", "n = Q / q"]],
 "pc-lr": [["π_SR < 0 → firms leave", "MC(q) = AC(q) → q_LR", "p_LR = AC(q_LR)", "Q = Q_D(p_LR) → n = Q / q_LR", "π = p_LR·q_LR − TC(q_LR)"],
           ["AC = TC / Q", "dAC/dQ = 0 → q_LR", "p_LR = AC(q_LR)"]],
 "mono-basic": [["MR = a − 2b·Q ,  MC = dTC/dQ", "MR(Q) = MC → Q*", "P* = P(Q*)", "π = P*·Q* − TC(Q*)"],
                ["MR = a − 2b·Q ,  MC = dTC/dQ", "MR(Q) = MC → Q*", "P* = P(Q*)", "π = P*·Q* − TC(Q*)"],
                ["q = 26 − p → p = P(q) → MR = a − 2b·q", "MC = dTC/dq", "MR(q) = MC(q) → q*", "p* = P(q*)"]],
 "mono-pd": [["MR_R(Q) = MC_R → Q* ;  P = P_R(Q*) ;  π = P·Q − TC_R", "MR_U(Q) = MC_U → Q* ;  P = P_U(Q*) ;  π = P·Q − TC_U"],
             ["MR_i = a_i − 2b_i·q_i", "MR_1 = MR_2 = MC(q_1 + q_2) → q_1 < 0", "q_1 = 0:  MR_2(q_2) = MC(q_2)", "MC(q_2)  vs  MR_1(0)"]],
 "mono-welfare": [["CS = ½·(top − P*)·Q*", "PS = (P* − MC)·Q*", "P(Q_c) = MC → Q_c", "DWL = ½·(P* − MC)·(Q_c − Q*)"],
                  ["CS = ½·(top − P*)·Q* ,  PS = (P* − MC)·Q*", "CS = ½·(top − P*)·Q* ,  PS = (P* − MC)·Q*"]],
 "mono-cap": [["p̄ < MC → Q = 0", "p̄ = MC → Q = Q_D(p̄)", "CS = ½·(top − p̄)·Q"]],
 "mono-subsidy": [["P(Q_c) = MC → Q_c", "MR(Q_c) + s = MC → s", "Cost = s·Q_c ;  p = P(Q_c)", "W = CS + PS − s·Q_c", "W = CS + PS   (no subsidy)"]],
 "mono-elast": [["Q_R(P) → ΔQ/ΔP", "Q_U(P) → ΔQ/ΔP", "|ε| = |ΔQ/ΔP|·P / Q(P)", "compare |ε_R(P)| and |ε_U(P)|"]],
 "sd-eq": [["Q_D(P) = Q_S(P)", "→ P*", "Q* = Q_D(P*)"],
           ["P_D(Q) = P_S(Q) → Q*", "p* = P_S(Q*)"]],
 "sd-elast": [["ε_D = (ΔQ_D/ΔP)·P*/Q*", "ε_S = (ΔQ_S/ΔP)·P*/Q*"]],
 "sd-tax": [["Q_D(p_s + t) = Q_S(p_s)", "(simplify)", "→ p_s", "p_b = p_s + t ,  Q = Q_S(p_s)"],
            ["Q_D(p_s + t) = Q_S(p_s)", "→ p_s", "p_b = p_s + t ,  Q = Q_D(p_b)", "Revenue = t·Q"],
            ["P_S(Q) = p_b − t", "P_D(Q) − t = P_S(Q)", "→ Q", "p_b = P_D(Q*) ,  p_s = p_b − t"]],
 "sd-subsidy": [["P_D(Q) = P_S(Q) − s → Q", "p_b = P_D(Q*) ,  p_s = p_b + s", "Cost = s·Q"]],
 "sd-welfare": [["CS_before = ½·(top − P*)·Q*", "CS_after = ½·(top − p_b)·Q_t", "CS lost = CS_before − CS_after", "DWL = ½·t·(Q* − Q_t)"],
                ["CS_before = ½·(top − P*)·Q*", "CS_after = ½·(top − p_b)·Q_t", "% fall = (CS_before − CS_after) / CS_before"]],
 "ext-neg": [["P_D(Q) − t = P_S(Q)", "MR(Q) = MC(Q)"],
             ["P_D(Q) = P_S(Q) → Q_market", "P_D(Q) = P_S(Q) + MC_E → Q_social", "DWL = ½·MC_E·(Q_market − Q_social)"]],
 "ext-pos": [["P_D(Q) + MB_E = P_S(Q) → Q_social", "Q_old > Q_social → s too high ;  s* = MB_E", "s_old·Q_old − s*·Q_social"]],
 "ext-coase": [["W = U_Greg + U_you", "Greg alone: max U_Greg", "ΔU_Greg ≤ payment ≤ ΔU_you"]],
 "g-pure": [["BR_Ron(Left) ,  BR_Ron(Right)", "BR_Chris(Up) ,  BR_Chris(Down)"],
            ["BR_Rita(each column)", "BR_Carl(each row)", "NE: both are best responses"],
            ["BR_Ralf(Left) ,  BR_Ralf(Right)", "BR_Camilla(Up) ,  BR_Camilla(Down)", "no cell is a best response for both"]],
 "g-ide": [["u_Carl(D, ·) < u_Carl(B, ·)", "u_Rita(Q, ·) < u_Rita(X, ·)", "u_Carl(A, ·) < u_Carl(B, ·)", "u_Rita(Z, ·) < u_Rita(X, ·)", "no strict dominance left"]],
 "g-mixed": [["E[u_Ralf(Up)] = q·u(Up,L) + (1 − q)·u(Up,R) ;  E[u_Ralf(Down)] = q·u(Down,L) + (1 − q)·u(Down,R)", "E[u(Up)] = E[u(Down)] → q",
              "E[u_Cam(L)] = p·u(Up,L) + (1 − p)·u(Down,L) ;  E[u_Cam(R)] = p·u(Up,R) + (1 − p)·u(Down,R)", "E[u(L)] = E[u(R)] → p"],
             ["E[u_Ron(Up)] = E[u_Ron(Down)] → q", "E[u_Chris(L)] = E[u_Chris(R)] → p"]],
 "g-br": [["E[u(Up)] = ½·u(Up,L) + ½·u(Up,R)", "E[u(Down)] = ½·u(Down,L) + ½·u(Down,R)", "pick the biggest E[u]", "BR_Camilla(Up)"]],
 "g-change": [["new u_i(cell) = u_R + u_C → find NE", "u_R(Out) + T > u_R(High) → T"]],
 "cc-demandfn": [["B* = [a/(a+b)]·M / P_B", "S* = [b/(a+b)]·M / P_S"]],
 "cc-inverse": [["MRS = (a/b)·(y/x)", "MRS = p_x / p_y", "p_x·x + p_y·y = M", "→ p_x , p_y"]],
 "sd-aggregate": [["q_1(p): flip P_1", "q_2(p): flip P_2", "Q = q_1 + q_2   (p below both tops)", "Q = q_2   (between the two tops)"]],
 "sd-share": [["P_D(Q) − t = P_S(Q) → Q, p_b ;  share = (p_b − P*) / t", "P_D(Q) − t = P_S(Q) → Q, p_b ;  share = (p_b − P*) / t"]],
 "sd-whichmarket": [["P_D(Q) = P_S(Q) → Q*, P*", "P_D(Q) − t = P_S(Q) → Q ;  Rev = t·Q ;  CS lost", "P_D(Q) − t = P_S(Q) → Q ;  Rev = t·Q ;  CS lost"]],
 "sd-ceiling": [["Q = Q_S(p̄) ;  shortage = Q_D(p̄) − Q_S(p̄)", "PS = ½·(p̄ − P_S(0))·Q", "CS = (P_D(Q) − p̄)·Q + ½·(top − P_D(Q))·Q", "DWL = ½·(P_D(Q) − p̄)·(Q* − Q)"]],
 "mono-uniform": [["Q_i(P): flip each P_i(Q)", "Q(P) = Q_DK(P) + Q_UK(P) → P(Q)", "MR(Q) = MC → Q*", "P* = P(Q*)  (check < both tops)"]],
 "mono-tax": [["p_firm = P(Q) − t → MR", "MC = dTC/dQ", "MR = MC → Q*", "p_consumer = P(Q*) ,  p_firm = P(Q*) − t", "no tax: MR(Q) = MC(Q)"]],
 "mono-lerner": [["MC(q*)", "L = (p* − MC) / p*", "ε = (dq/dp)·p*/q* → 1/|ε|"]],
 "pc-supply": [["MC = dTC/dQ ;  dMC/dQ = 0", "AVC = VC/Q ;  dAVC/dQ = 0 → min AVC", "p_LR = min AC ,  q = q_min", "Q = Q_D(p_LR) ,  n = Q / q"]],
 "pc-production": [["MRTS = MP_L / MP_K", "MRTS = w / r → K(L)", "Q(K(L), L) = 100", "L* ,  K* = K(L*)"],
                   ["Q = f(K̄, L) → L(Q)", "VC = w·L(Q) ,  MC = dVC/dQ", "p = MC(q) → q(p)", "Q_S = n·q(p)"],
                   ["a + b  vs  1"]],
 "g-sequential": [["incumbent: max u_I", "entrant: max u_E given the incumbent's reply"]],
 "o-cournot": [["q = (a − c)/(3b) ,  Q = 2q ,  P = a − b·Q", "monopoly: MR = MC · competition: P = MC"]],
 "o-stackelberg": [["q_1 = (a − c) / (2b)", "q_2 = (a − c − b·q_1) / (2b)", "P = a − b(q_1 + q_2)", "π_i = (P − c)·q_i − FC"]],
 "r-eu": [["EV = Σ p_i·Y_i", "EU = Σ p_i·U(Y_i)", "U(EV)"]],
 "r-ce": [["EV = Σ p_i·Y_i", "EU = Σ p_i·U(Y_i)", "U(CE) = EU → CE = EU²", "RP = EV − CE"],
          ["EU = Σ p_i·U(Y_i)", "U(CE) = EU → CE = √EU", "RP = EV − CE"]],
 "r-insurance": [["EU = Σ p_i·U(W_i) ;  U(W − X) = EU → X", "price  vs  X", "EU = Σ p_i·U(W_i) ;  U(W − X) = EU → X"]],
 "r-redis": [["U(Y_Mark) + U(Y_Linda)", "U(Y_Mark + 1) + U(Y_Linda − 1)"]],
}
# a clearer numeric line that matches the symbolic one
N["sd-ceiling"]["examples"][0]["lines"][2] = "CS = (60 − 40)·40 + ½·(100 − 60)·40 = 800 + 800 = 1600"
_bad = []
for rid, exs in SYM.items():
    E = N[rid]["examples"]
    if len(exs) != len(E): _bad.append((rid, "examples", len(exs), len(E))); continue
    for j, syms in enumerate(exs):
        L = E[j]["lines"]
        if len(syms) != len(L): _bad.append((rid, j, len(syms), len(L))); continue
        E[j]["lines"] = [dict(s=sy, n=ln) for sy, ln in zip(syms, L)]
print("SYM length mismatches:", _bad)


# ============================================================ DIAGRAMS (drawn by _figs.py into solver/fig/)
FIGS = {
 "g-mixed": ("g-mixed.png", "Left: which numbers go into which equation. Right: where Ralf's two lines cross is the q that makes him indifferent."),
 "g-br": ("g-br.png", "Put the given mix (q = ½) on the axis and read off the higher line."),
 "g-pure": ("g-pure.png", "Blue underline = row player's best reply, orange = column player's. Both underlined = Nash equilibrium."),
 "g-ide": ("g-ide.png", "Each red line is one round of crossing out. What's left (green) is the answer."),
 "g-sequential": ("g-sequential.png", "Start at the bottom: the incumbent's choice first, then the entrant's."),
}
for rid, (f, cap) in FIGS.items():
    N[rid]["fig"] = f; N[rid]["figCaption"] = cap
N["g-mixed"]["steps"][0]["m"] = ["Up: q·a + (1 − q)·b  =  Down: q·c + (1 − q)·d  → solve q"]
N["g-mixed"]["steps"][1]["m"] = ["Left: p·e + (1 − p)·g  =  Right: p·f + (1 − p)·h  → solve p"]


N["g-mixed"]["figBefore"] = "g-mixed-letters.png"
N["g-mixed"]["figBeforeCaption"] = "Every letter below comes from this table. Swap in the numbers from your exam matrix."
N["g-mixed"]["figCaption"] = "Ralf's two lines cross at the q that makes him indifferent — that's q*."
N["g-mixed"]["steps"].insert(0, dict(t="**Name the numbers.** Write the matrix with letters: the row player's payoffs are a, b, c, d; the column player's are e, f, g, h.",
    m=["(Up, Left) = (a, e)   (Up, Right) = (b, f)", "(Down, Left) = (c, g)   (Down, Right) = (d, h)"]))
N["g-mixed"]["steps"][1]["t"] = "Let the column player play Left with q. Make the **row player indifferent**: Up must pay the same as Down. Use only the row player's numbers (a, b, c, d)."
N["g-mixed"]["steps"][2]["t"] = "Let the row player play Up with p. Make the **column player indifferent**: Left must pay the same as Right. Use only the column player's numbers (e, f, g, h)."
# show the letters in the first exam example too
N["g-mixed"]["examples"][0]["lines"].insert(0, dict(s="a = 4, b = 2, c = 2, d = 3  ·  e = 1, f = 4, g = 4, h = 2", n="Read the letters off the Ralf/Camilla table"))


# mixed NE: show HOW to solve for q and p (multiply out → collect → divide)
N["g-mixed"]["steps"][1]["m"] = [
 "Up: q·a + (1 − q)·b  =  Down: q·c + (1 − q)·d",
 "① multiply out:  qa + b − qb = qc + d − qd",
 "② q's to the left, numbers to the right:  qa − qb − qc + qd = d − b",
 "③ take q out:  q·(a − b − c + d) = d − b",
 "④ divide:  q = (d − b) / (a − b − c + d)"]
N["g-mixed"]["steps"][2]["m"] = [
 "Left: p·e + (1 − p)·g  =  Right: p·f + (1 − p)·h",
 "① multiply out:  pe + g − pg = pf + h − ph",
 "② p's to the left, numbers to the right:  pe − pg − pf + ph = h − g",
 "③ take p out:  p·(e − f − g + h) = h − g",
 "④ divide:  p = (h − g) / (e − f − g + h)"]
N["g-mixed"]["traps"].append("Easiest in the exam: put the numbers in **first**, then multiply out. You get two short lines like 4 − 3p = 2 + 2p — much easier than the letter formula.")
N["g-mixed"]["examples"][0]["lines"] = [
 dict(s="a = 4, b = 2, c = 2, d = 3  ·  e = 1, f = 4, g = 4, h = 2", n="Read the letters off the Ralf/Camilla table"),
 dict(s="Up: q·a + (1 − q)·b", n="Up = 4q + 2(1 − q) = 4q + 2 − 2q = 2 + 2q"),
 dict(s="Down: q·c + (1 − q)·d", n="Down = 2q + 3(1 − q) = 2q + 3 − 3q = 3 − q"),
 dict(s="Up = Down → solve q", n="2 + 2q = 3 − q  →  2q + q = 3 − 2  →  3q = 1  →  q = 1/3"),
 dict(s="Left: p·e + (1 − p)·g", n="Left = 1p + 4(1 − p) = p + 4 − 4p = 4 − 3p"),
 dict(s="Right: p·f + (1 − p)·h", n="Right = 4p + 2(1 − p) = 4p + 2 − 2p = 2 + 2p"),
 dict(s="Left = Right → solve p", n="4 − 3p = 2 + 2p  →  4 − 2 = 2p + 3p  →  2 = 5p  →  p = 2/5"),
 dict(s="check: q = (d − b)/(a − b − c + d) ,  p = (h − g)/(e − f − g + h)", n="q = (3 − 2)/(4 − 2 − 2 + 3) = 1/3 ✓   p = (2 − 4)/(1 − 4 − 4 + 2) = 2/5 ✓"),
]
N["g-mixed"]["examples"][1]["lines"] = [
 dict(s="a = 9, b = 0, c = 7, d = 8  ·  e = 9, f = 7, g = 0, h = 8", n="Read the letters off the Ron/Chris table"),
 dict(s="Up: q·a + (1 − q)·b  =  Down: q·c + (1 − q)·d", n="9q + 0 = 7q + 8(1 − q)  →  9q = 7q + 8 − 8q  →  9q = 8 − q"),
 dict(s="solve q", n="9q + q = 8  →  10q = 8  →  q = 0.8"),
 dict(s="Left: p·e + (1 − p)·g  =  Right: p·f + (1 − p)·h", n="9p + 0 = 7p + 8(1 − p)  →  9p = 8 − p"),
 dict(s="solve p", n="10p = 8  →  p = 0.8"),
]


# ============================================================ BEYOND PAST EXAMS (from the lectures / course content)
PR = "Practice (not from an exam)"
def L(sym, num): return dict(s=sym, n=num)

# ---------------- CONSUMER CHOICE (L4–L5)
recipe("cc-slutsky", "Consumer choice", "Income & substitution effect with numbers", short="Income & substitution (numbers)",
 spot=["A price changes and they ask you to split the change into a **substitution effect** and an **income effect**"],
 goal="Three numbers: total effect = substitution effect + income effect.",
 steps=[("Old optimum: solve with the old prices.", "x_old, y_old, U_old = U(x_old, y_old)"),
        ("New optimum: solve with the new prices.", "x_new"),
        ("**Compensated point**: new prices, but keep the **old utility**. Set MRS = new price ratio and U(x, y) = U_old.", "MRS(x, y) = p_x' / p_y", "U(x, y) = U_old  → x_comp"),
        ("Split it.", "substitution effect = x_comp − x_old", "income effect = x_new − x_comp", "total = x_new − x_old")],
 traps=["Substitution effect is **always** opposite to the price change (price ↑ → buy less).",
        "Income effect: same sign as the substitution effect → **normal** good; opposite → **inferior**."],
 examples=[(PR, "U = x^{0.5}·y^{0.5}, M = 100, p_y = 1. p_x rises from 1 to 2.",
   [L("x_old = [a/(a+b)]·M / p_x", "x_old = 0.5·100 / 1 = 50, y_old = 50, U_old = √(50·50) = 50"),
    L("x_new = [a/(a+b)]·M / p_x'", "x_new = 0.5·100 / 2 = 25"),
    L("MRS = y/x = p_x'/p_y → y = 2x", "y = 2x"),
    L("U(x, y) = U_old", "√(x·2x) = 50 → x·√2 = 50 → x_comp ≈ 35.36"),
    L("SE = x_comp − x_old ,  IE = x_new − x_comp", "SE = 35.36 − 50 = −14.64 ,  IE = 25 − 35.36 = −10.36"),
    L("total = SE + IE", "−14.64 + (−10.36) = −25 ✓ (50 → 25)")],
   "Substitution −14.64, income −10.36, total −25. Both negative → normal good")],
 next=[("The graph version", "cc-incsub"), ("Normal, inferior or Giffen?", "cc-goodtype")])

recipe("cc-goodtype", "Consumer choice", "Normal, inferior or Giffen?", short="Normal / inferior / Giffen",
 spot=["\"Is x a normal or inferior good?\"", "income changes and the quantity changes", "\"Giffen\""],
 goal="Name the type of good, with a reason.",
 steps=[("Income ↑ and quantity ↑ → **normal**. Income ↑ and quantity ↓ → **inferior**.", "ε_I = %ΔQ / %ΔI :  > 0 normal · < 0 inferior · > 1 luxury"),
        ("Giffen: price ↑ and quantity ↑. Only possible for an inferior good whose income effect beats the substitution effect.", "Giffen: IE > 0 and |IE| > |SE|"),
        ("Real-world Giffen example: rice for poor households in China (Jensen & Miller 2008).")],
 traps=["Cobb-Douglas goods are always **normal** (ε_I = 1).", "Giffen ≠ just inferior. Inferior goods still have downward-sloping demand."],
 examples=[(PR, "Income rises from 100 to 120. Instant noodles go from 10 to 9 packs.",
   [L("%ΔI = ΔI / I", "%ΔI = 20/100 = +20%"), L("%ΔQ = ΔQ / Q", "%ΔQ = −1/10 = −10%"),
    L("ε_I = %ΔQ / %ΔI", "ε_I = −10% / 20% = −0.5 < 0")], "Inferior good")])

recipe("cc-labor", "Consumer choice", "Labour supply: work vs leisure", short="Labour supply",
 spot=["hours of **work** and **leisure**, a **wage** w, \"time endowment\" (e.g. 24 hours)", "\"does a wage rise make her work more or less?\"", "income tax on wages"],
 goal="Hours of leisure N and work H = T − N, and how they react to the wage.",
 steps=[("Leisure is a good. Its **price is the wage** (an hour off costs w).", "goods: C (consumption) and N (leisure)"),
        ("Budget: everything you could earn plus other income V.", "C + w·N = w·T + V"),
        ("Solve like any bundle. Cobb-Douglas shortcut works with **full income** w·T + V.", "N* = [b/(a+b)]·(w·T + V) / w ,  H* = T − N*"),
        ("Wage ↑: substitution effect → **less** leisure (work more). Income effect → **more** leisure (work less). Net = which is bigger."),
        ("Income tax: the take-home wage falls to w·(1 − t). Use that as the wage.", "w_net = w·(1 − t)")],
 traps=["With Cobb-Douglas and **no** other income (V = 0), hours don't change with the wage — the two effects cancel.",
        "Backward-bending labour supply: at high wages the income effect can win → work less."],
 examples=[(PR, "U = C^{0.5}·N^{0.5}, T = 24 hours, other income V = 60. Wage rises from 10 to 20.",
   [L("C + w·N = w·T + V", "w = 10: full income = 10·24 + 60 = 300"),
    L("N* = [b/(a+b)]·full income / w", "N* = 0.5·300 / 10 = 15 → H* = 24 − 15 = 9"),
    L("C + w·N = w·T + V", "w = 20: full income = 20·24 + 60 = 540"),
    L("N* = [b/(a+b)]·full income / w", "N* = 0.5·540 / 20 = 13.5 → H* = 24 − 13.5 = 10.5")],
   "Works more (9 → 10.5 hours): the substitution effect wins here")],
 next=[("Minimum wage (labour market)", "sd-ceiling")], fig="l5-is-labor.png", figCaption="A wage rise split into a substitution effect (work more) and an income effect (work less).")

recipe("cc-lagrange", "Consumer choice", "Show the method: substitution method or Lagrangian", short="Lagrangian",
 spot=["\"use the substitution method\"", "\"use the Lagrangian\", \"interpret λ\""],
 goal="The demand functions, with every step shown.",
 steps=[("**Substitution method**: solve the budget for y, put it into U, take the derivative w.r.t. x, set it to 0.", "y = (M − p_x·x) / p_y", "dU/dx = 0 → x*"),
        ("**Lagrangian**: add the budget to U with a λ.", "𝓛 = U(x, y) + λ·(M − p_x·x − p_y·y)"),
        ("Three conditions: derivative w.r.t. x, y and λ all = 0.", "∂𝓛/∂x = MU_x − λ·p_x = 0", "∂𝓛/∂y = MU_y − λ·p_y = 0", "∂𝓛/∂λ = M − p_x·x − p_y·y = 0"),
        ("Divide the first two → MRS = p_x/p_y. Put into the budget → x*, y*.", "MU_x / MU_y = p_x / p_y"),
        ("λ = MU_x / p_x = **marginal utility of one more euro** of income.", "λ = MU_x / p_x")],
 examples=[(PR, "U = x·y, M = 120, p_x = 4, p_y = 2. Use the Lagrangian and interpret λ.",
   [L("𝓛 = x·y + λ·(120 − 4x − 2y)", "𝓛 = xy + λ(120 − 4x − 2y)"),
    L("∂𝓛/∂x = MU_x − λp_x = 0 ,  ∂𝓛/∂y = MU_y − λp_y = 0", "y − 4λ = 0 ,  x − 2λ = 0"),
    L("divide: MU_x / MU_y = p_x / p_y", "y / x = 4 / 2 → y = 2x"),
    L("p_x·x + p_y·y = M", "4x + 2·2x = 120 → 8x = 120 → x* = 15, y* = 30"),
    L("λ = MU_x / p_x", "λ = 30 / 4 = 7.5")],
   "x* = 15, y* = 30, λ = 7.5: one more euro of budget adds about 7.5 utility")])

recipe("cc-expmin", "Consumer choice", "Cheapest way to reach a utility level (expenditure minimisation)", short="Expenditure minimisation",
 spot=["\"minimum expenditure to reach utility Ū\"", "\"expenditure function\", \"compensated (Hicksian) demand\""],
 goal="The cheapest bundle that reaches Ū, and its cost E.",
 steps=[("Same tangency as always.", "MRS = p_x / p_y → y in terms of x"),
        ("But now the constraint is the **utility level**, not the budget.", "U(x, y) = Ū → x, y"),
        ("Cost of that bundle.", "E = p_x·x + p_y·y")],
 examples=[(PR, "U = √(x·y), Ū = 20, p_x = 4, p_y = 1.",
   [L("MRS = y/x = p_x/p_y", "y/x = 4 → y = 4x"),
    L("U(x, y) = Ū", "√(x·4x) = 20 → 2x = 20 → x = 10, y = 40"),
    L("E = p_x·x + p_y·y", "E = 4·10 + 1·40 = 80")], "x = 10, y = 40, minimum spending E = 80")])

# ---------------- SUPPLY & DEMAND (L2–L3, L8/9)
recipe("sd-shift", "Supply & demand", "A shock: which curve moves, new equilibrium", short="Shifts",
 spot=["\"income rises\", \"input costs rise\", \"a bad harvest\", \"a new technology\"", "demand or supply with an extra letter (Y, p_other, wage) in it"],
 goal="Which curve shifts, which way, and the new P and Q.",
 steps=[("Ask: does it change **buyers'** plans (demand) or **sellers'** costs (supply)?"),
        ("Which way at a given price? Put the new value into the curve.", "Q_D(p; Y_new) or Q_S(p; cost_new)"),
        ("Solve the new equilibrium.", "Q_D(p) = Q_S(p) → p_new, Q_new"),
        ("Two shifts at once: one of P or Q is certain, the other **depends on which shift is bigger**.")],
 traps=["A shift is not a movement along the curve. Price ↑ and Q ↑ together does not break the law of demand.",
        "The **slope of the other curve** decides the size: steep supply → mostly price changes; flat supply → mostly quantity."],
 examples=[(PR, "Q_D = 60 − 2p + 0.1·Y, Q_S = 3p − 10. Income Y goes from 200 to 300.",
   [L("Q_D(p; Y = 200)", "Q_D = 60 − 2p + 20 = 80 − 2p"),
    L("Q_D = Q_S", "80 − 2p = 3p − 10 → p = 18, Q = 44"),
    L("Q_D(p; Y = 300)", "Q_D = 60 − 2p + 30 = 90 − 2p (demand shifts right)"),
    L("Q_D = Q_S", "90 − 2p = 3p − 10 → p = 20, Q = 50")], "Demand shifts out: price 18 → 20, quantity 44 → 50 (normal good)")],
 fig="l2-shift-demand-eq.png")

recipe("sd-otherelast", "Elasticity", "Cross-price and income elasticity", short="Cross & income elasticity",
 spot=["\"cross-price elasticity\", \"substitutes or complements?\"", "\"income elasticity\", \"normal / inferior / luxury\"", "a demand with p_B or Y in it, or % changes"],
 goal="The number and what its sign means.",
 steps=[("From % changes: just divide.", "ε_cross = %ΔQ_A / %Δp_B", "ε_I = %ΔQ / %ΔI"),
        ("From a demand function: number in front of the letter × (that letter / Q).", "ε_cross = (ΔQ_A/Δp_B)·p_B / Q_A", "ε_I = (ΔQ/ΔI)·I / Q"),
        ("Read the sign.", "ε_cross > 0 substitutes · < 0 complements · ≈ 0 unrelated", "ε_I > 0 normal (> 1 luxury) · < 0 inferior")],
 traps=["Cross-price elasticity is **not symmetric** (phone → case ≠ case → phone).", "Demand is usually **more elastic in the long run** (time to find substitutes)."],
 examples=[(PR, "Q_A = 100 − 2p_A + 0.5p_B + 0.1·I, with p_A = 10, p_B = 20, I = 500.",
   [L("Q_A at the point", "Q_A = 100 − 20 + 10 + 50 = 140"),
    L("ε_cross = (ΔQ_A/Δp_B)·p_B/Q_A", "ε_cross = 0.5·20/140 ≈ 0.07 > 0"),
    L("ε_I = (ΔQ/ΔI)·I/Q", "ε_I = 0.1·500/140 ≈ 0.36, between 0 and 1")],
   "Substitutes (weak). Normal good, a necessity"),
  ("Lecture 3 example", "Smartphones get 10% dearer and phone-case demand falls 6%.",
   [L("ε_cross = %ΔQ_A / %Δp_B", "ε_cross = −6% / 10% = −0.6 < 0")], "Complements")])

recipe("sd-revenue", "Elasticity", "Revenue & elasticity: should the price go up?", short="Revenue & elasticity",
 spot=["\"will raising the price increase revenue?\"", "\"revenue-maximising price\"", "\"where is MR = 0?\""],
 goal="Whether revenue rises with price, and the revenue-maximising point.",
 steps=[("Compute ε at the current point.", "ε = (ΔQ/ΔP)·P/Q"),
        ("|ε| < 1 (inelastic) → raising the price **raises** revenue. |ε| > 1 → it **lowers** revenue."),
        ("Revenue is highest where MR = 0, which is where |ε| = 1 — the **middle** of a straight demand line.", "p = a − bQ → MR = a − 2bQ = 0 → Q = a/(2b), p = a/2")],
 traps=["A monopolist never sits on the inelastic part: it could raise price and earn more."],
 examples=[(PR, "Demand p = 100 − 2Q. Current price 30. Raise the price? Where is revenue highest?",
   [L("Q at p = 30", "30 = 100 − 2Q → Q = 35"),
    L("ε = (ΔQ/ΔP)·P/Q", "ΔQ/ΔP = −½ → ε = −½·30/35 ≈ −0.43 → inelastic"),
    L("MR = a − 2bQ = 0", "100 − 4Q = 0 → Q = 25, p = 50, R = 1250")],
   "Inelastic → raise the price. Revenue peaks at p = 50 (R = 1250)")],
 fig="l10-mr-elasticity.png")

recipe("sd-quota", "Supply & demand", "A quota (limit on quantity)", short="Quota",
 spot=["\"quota\", \"only Q̄ units may be sold\", \"limit on the number of permits / licences\""],
 goal="The two prices, the quota rent, CS and the DWL.",
 steps=[("Quantity is fixed at the quota.", "Q = Q̄"),
        ("Buyers pay what demand says at Q̄; sellers' cost is what supply says.", "p_b = P_D(Q̄) ,  p_s = P_S(Q̄)"),
        ("The gap is the **quota rent** — it goes to whoever holds the licences.", "rent = (p_b − p_s)·Q̄"),
        ("DWL = triangle between Q̄ and Q*.", "DWL = ½·(p_b − p_s)·(Q* − Q̄)")],
 examples=[(PR, "Demand p = 100 − Q, supply p = 20 + Q. Quota of 30 units.",
   [L("P_D(Q) = P_S(Q)", "100 − Q = 20 + Q → Q* = 40, p* = 60"),
    L("p_b = P_D(Q̄) ,  p_s = P_S(Q̄)", "p_b = 70, p_s = 50"),
    L("rent = (p_b − p_s)·Q̄", "rent = 20·30 = 600"),
    L("DWL = ½·(p_b − p_s)·(Q* − Q̄)", "DWL = ½·20·10 = 100"),
    L("CS = ½·(top − p)·Q", "CS: 800 → 450")], "Q = 30, buyers pay 70, sellers' cost 50, rent 600, DWL 100")])

add_ex("sd-ceiling", "Practice: minimum wage (labour market)", "Labour demand L_D = 100 − 2w, labour supply L_S = 3w − 25. Minimum wage w = 30.",
 [L("L_D(w) = L_S(w)", "100 − 2w = 3w − 25 → w* = 25, L* = 50"),
  L("floor above w* → binding", "30 > 25 → binding"),
  L("L = L_D(w_min) ,  unemployment = L_S − L_D", "L_D = 40, L_S = 65 → unemployment = 25")],
 "Jobs fall 50 → 40; 25 people want work but can't find it")

# ---------------- FIRMS (L1, L6, L7)
recipe("pc-mp", "Firm costs", "Marginal product & diminishing returns", short="Marginal product",
 spot=["\"marginal product of labour\"", "\"diminishing marginal returns\"", "K is fixed in the short run"],
 goal="MP_L and whether it falls as L rises.",
 steps=[("Put the fixed K into Q.", "Q = f(K̄, L)"),
        ("MP_L = derivative w.r.t. L.", "MP_L = ∂Q/∂L"),
        ("Compare MP_L at two values of L. Falling → diminishing marginal returns.", "MP_L(L_2) < MP_L(L_1)"),
        ("Average product, if asked.", "AP_L = Q / L")],
 traps=["Diminishing **marginal** product ≠ falling output. Q still rises; each extra worker just adds less."],
 examples=[(PR, "Q = 4·√(K·L), K = 9. MP_L at L = 4 and L = 9?",
   [L("Q = f(K̄, L)", "Q = 4·√(9L) = 12·√L"), L("MP_L = ∂Q/∂L", "MP_L = 6 / √L"),
    L("MP_L(4), MP_L(9)", "MP_L(4) = 6/2 = 3 ,  MP_L(9) = 6/3 = 2")], "3 → 2: diminishing marginal returns")],
 fig="l6-marginal-product.png")

recipe("pc-lrsupply", "Perfect competition", "Long-run market supply & why one firm is a price taker", short="LR market supply",
 spot=["\"long-run supply curve\", \"increasing / decreasing-cost industry\"", "\"why does a firm face a flat demand?\", \"residual demand elasticity\""],
 goal="The shape of LR supply, or a single firm's demand elasticity.",
 steps=[("Identical firms, free entry, input prices constant → LR supply **flat** at min AC."),
        ("Upward-sloping if entry is limited, firms differ, or input prices rise with output (increasing-cost). Downward if input prices fall (decreasing-cost)."),
        ("One firm's demand elasticity:", "ε_A = n·ε − (n − 1)·η")],
 examples=[("Lecture 7 example (soybeans)", "Market demand elasticity ε = −1.1, other firms' supply elasticity η = 3.1, n = 78 farms.",
   [L("ε_A = n·ε − (n − 1)·η", "ε_A = 78·(−1.1) − 77·3.1 = −85.8 − 238.7 ≈ −324.5")],
   "One farm faces an almost flat demand → price taker")], fig="l7-lr-supply.png")

recipe("l1-oc", "Basics", "Opportunity cost & marginal thinking (MB = MC)", short="Opportunity cost",
 spot=["\"opportunity cost\", \"should she drive or fly?\"", "\"how many hours should he study?\", \"marginal benefit\""],
 goal="The real cost of a choice, or the best amount.",
 steps=[("Opportunity cost = what you give up by choosing it — **including time** (hours × wage).", "OC = money cost + hours × wage"),
        ("Compare options on the full cost."),
        ("How much? Keep going while the next unit's benefit beats its cost.", "MB = MC → optimum")],
 examples=[("Lecture 1 example", "Berlin: drive costs 1,280 DKK and 14 h; fly costs 1,930 DKK and 3 h. Wage 118 DKK/h.",
   [L("extra money for flying", "1,930 − 1,280 = 650"),
    L("time saved × wage", "11 h × 118 = 1,298"),
    L("OC(drive) = extra money saved − time value lost", "650 − 1,298 = −648")], "Driving is 648 DKK worse → fly")])

# ---------------- MONOPOLY (L10–L11)
recipe("mono-perfectpd", "Monopoly", "Perfect (first-degree) price discrimination", short="Perfect price discrimination",
 spot=["\"charges each consumer their maximum willingness to pay\"", "\"perfect / first-degree price discrimination\""],
 goal="Q, CS, PS, DWL.",
 steps=[("Every unit is sold at its WTP, so the firm keeps selling until demand = MC.", "P_D(Q) = MC → Q_PD (= competitive Q)"),
        ("CS = 0. All surplus is the firm's.", "PS = ½·(top − MC)·Q_PD   (flat MC)"),
        ("DWL = 0 — efficient, but consumers get nothing.")],
 examples=[(PR, "Demand p = 100 − Q, MC = 10 (Starfly numbers).",
   [L("P_D(Q) = MC", "100 − Q = 10 → Q = 90"), L("PS = ½·(top − MC)·Q", "PS = ½·90·90 = 4050"),
    L("compare: one-price monopoly", "Q = 45, CS = 1012.5, PS = 2025, DWL = 1012.5")],
   "Q = 90, CS = 0, PS = 4050, DWL = 0")], fig="l11-price-discrimination.png")

recipe("mono-twopart", "Monopoly", "Two-part pricing (fee + price per unit)", short="Two-part pricing",
 spot=["\"membership fee\", \"access fee + price per unit\", \"entry fee\""],
 goal="The best fee and unit price, and the profit.",
 steps=[("Set the unit price = MC (so each buyer buys the efficient amount).", "p = MC → q per buyer from demand"),
        ("Fee = each buyer's whole CS at that price.", "fee = ½·(top − MC)·q"),
        ("Profit = number of buyers × fee (unit sales only cover MC).", "π = n·fee")],
 traps=["Works best when buyers are similar. With very different buyers the fee must be set for the lower one."],
 examples=[(PR, "100 identical customers, each with demand p = 20 − q. MC = 4.",
   [L("p = MC → q", "q = 20 − 4 = 16"), L("fee = ½·(top − MC)·q", "fee = ½·16·16 = 128"),
    L("π = n·fee", "π = 100·128 = 12,800"),
    L("compare: one price, MR = MC", "20 − 2q = 4 → q = 8, p = 12 → π = 100·8·8 = 6,400")],
   "Unit price 4, fee 128, profit 12,800 (double the one-price profit)")])

recipe("mono-bundle", "Monopoly", "Bundling", short="Bundling",
 spot=["a table of how much each buyer would pay for two products", "\"sell separately or as a bundle?\""],
 goal="Revenue sold separately vs as a bundle.",
 steps=[("Separately: for each product try each buyer's WTP as the price; keep the best.", "R_sep = best price × buyers who pay it, per product"),
        ("Bundle: price = the **lowest** total WTP (so everyone buys).", "p_bundle = min(WTP_1 + WTP_2)"),
        ("Compare. Bundling wins when WTPs are **negatively correlated** (one loves A, the other loves B).", "R_bundle = p_bundle × buyers")],
 examples=[("Lecture 11 example", "John: Word 120, Excel 50. Maria: Word 90, Excel 70.",
   [L("R_sep", "Word at 90 → 180 ;  Excel at 50 → 100 ;  total 280"),
    L("p_bundle = min(WTP totals)", "John 170, Maria 160 → bundle at 160"),
    L("R_bundle = p × buyers", "160·2 = 320")], "Bundle earns 320 > 280")])

recipe("mono-second", "Monopoly", "Quantity discounts (second-degree) & when price discrimination works", short="2nd degree & conditions",
 spot=["\"bulk discount\", \"buy two get one free\", \"price depends on quantity\"", "\"what conditions are needed to price discriminate?\""],
 goal="Why it pays, or the 3 conditions.",
 steps=[("Three conditions: (1) market power, (2) the firm can tell groups / WTPs apart, (3) **no resale** (arbitrage)."),
        ("Second degree: a lower price for later units. The buyer picks the deal herself."),
        ("Profit with blocks = sum of (price − MC) over units, vs. the best single price.", "π = Σ (p_k − MC)")],
 examples=[(PR, "One buyer values unit 1 at 10, unit 2 at 7, unit 3 at 4. MC = 3.",
   [L("best single price", "p = 7 → sells 2 → (7 − 3)·2 = 8"),
    L("π = Σ (p_k − MC)", "(10 − 3) + (7 − 3) + (4 − 3) = 12")], "Pricing by unit earns 12 vs 8")])

recipe("mono-natural", "Monopoly", "Natural monopoly & how to regulate it", short="Natural monopoly",
 spot=["a big fixed cost: TC = F + c·Q", "\"natural monopoly\", \"regulate the price\", \"average-cost pricing\""],
 goal="Q, P and profit under: no rule, P = MC, P = AC.",
 steps=[("No rule: MR = MC.", "MR(Q) = MC → Q_m"),
        ("P = MC: efficient Q, but the firm loses its fixed cost.", "P_D(Q) = MC → profit = −F"),
        ("P = AC: zero profit, Q a bit below efficient.", "P_D(Q) = AC(Q) = c + F/Q → take the larger Q")],
 examples=[(PR, "TC = 500 + 10Q, demand p = 100 − Q.",
   [L("MR(Q) = MC", "100 − 2Q = 10 → Q = 45, p = 55, π = 2475 − 450 − 500 = 1525"),
    L("P = MC", "100 − Q = 10 → Q = 90, p = 10, π = −500"),
    L("P_D(Q) = AC(Q)", "100 − Q = 10 + 500/Q → Q² − 90Q + 500 = 0 → Q ≈ 84.05, p ≈ 15.95, π = 0")],
   "Unregulated (45, 55) · P = MC loses 500 · P = AC gives Q ≈ 84, p ≈ 16")])

# ---------------- GAME THEORY (L12)
recipe("g-classic", "Game theory", "Dominant strategies & the 3 classic games", short="Classic games",
 spot=["\"dominant strategy\"", "\"what kind of game is this?\"", "prisoner's dilemma, coordination, chicken / hawk-dove"],
 goal="Name the game and its equilibria.",
 steps=[("**Dominant strategy**: best no matter what the other does. If both have one, that's the equilibrium."),
        ("**Prisoner's dilemma**: both have a dominant strategy (defect), but both would be better off cooperating.", "unique NE (Defect, Defect), worse than (Cooperate, Cooperate)"),
        ("**Coordination**: two NE where both choose the **same** thing.", "NE on the diagonal"),
        ("**Chicken / hawk-dove**: two NE where they choose **different** things; both aggressive = worst.", "NE off the diagonal")],
 examples=[("Lecture 12 example", "| | Cooperate | Defect |\n|---|---|---|\n| Cooperate | 3, 3 | 1, 4 |\n| Defect | 4, 1 | 2, 2 |",
   [L("BR_row(each column)", "Defect: 4 > 3 and 2 > 1 → dominant"), L("BR_col(each row)", "Defect: 4 > 3 and 2 > 1 → dominant"),
    L("NE", "(Defect, Defect) = (2, 2), but (Cooperate, Cooperate) = (3, 3)")], "Prisoner's dilemma")])

recipe("g-auction", "Game theory", "Auctions", short="Auctions",
 spot=["\"English / Dutch / first-price / second-price auction\"", "\"how much should she bid?\", \"winner's curse\""],
 goal="Who wins, what they pay, and how to bid.",
 steps=[("**English** (rising) ≈ **second-price**: bid your true value. Winner pays the 2nd-highest bid.", "pay = 2nd highest bid"),
        ("**Dutch** (falling) ≈ **first-price**: bid **below** your value (bidding it gives zero gain).", "pay = own bid"),
        ("Winner's gain.", "gain = value − price paid"),
        ("**Winner's curse** (common value): the winner is the one who overestimated most → bid more carefully.")],
 examples=[(PR, "Second-price auction. Values (= bids): A 50, B 70, C 90.",
   [L("winner = highest bid", "C wins"), L("pay = 2nd highest bid", "C pays 70"), L("gain = value − price", "90 − 70 = 20")],
   "C wins, pays 70, gains 20")])

# ---------------- EXPLAIN IN WORDS
recipe("d-behav", "Explain in words", "Limits of the rational model (behavioural economics)", short="Limits of rationality",
 spot=["\"why do people deviate from the prediction?\"", "\"limits of the neoclassical model\"", "\"is the model realistic?\""],
 goal="Why real people don't act like the model — and why the model is still useful.",
 steps=[("People make **mistakes** and have **limited attention / cognition** (bounded rationality)."),
        ("People care about others: **fairness, reciprocity, inequity aversion** (ultimatum game)."),
        ("Few people think many steps ahead (\"I think that you think…\")."),
        ("Still: \"all models are wrong, some are useful\" — the model predicts the **direction** well.")])
N["d-howto"]["steps"].append(dict(t="**Positive vs normative**: say what **will** happen (positive), not what **should** happen (normative) — unless they ask for your opinion.", m=[]))
N["d-elast"]["steps"].append(dict(t="Time matters: demand is **more elastic in the long run** (people find substitutes).", m=[]))


# ============================================================ MENUS v4 (with the beyond-exam types)
choice("cc", "Consumer choice: which kind of question?", short="Consumer choice", options=[
 ("The best bundle", "Find how much x and y they buy. The shape of U decides the method.", "cc-best"),
 ("MU, MRS, or checking a bundle", "Derive MU / MRS, or check if a given bundle is affordable and optimal.", "cc-margin"),
 ("Something about prices or income", "A switch price, prices that make a bundle optimal, or demand written with M or p.", "cc-prices"),
 ("What a price change does", "Split it into substitution and income effects (numbers or graph), or name the good normal / inferior / Giffen.", "cc-effects"),
 ("Work vs leisure (labour supply)", "Hours, a wage and leisure: how much does she work, and what does a wage rise or a tax do?", "cc-labor"),
 ("Show the method", "\"Use the Lagrangian\", substitution method, minimum spending to reach a utility, or preference rules.", "cc-method"),
])
choice("cc-effects", "What a price change does: which one?", short="Price-change effects", options=[
 ("Income & substitution effect with numbers", "Old optimum, new optimum, and the compensated point in between.", "cc-slutsky"),
 ("Income & substitution effect as a graph", "\"Explain with a graph\": draw the helper budget line.", "cc-incsub"),
 ("Normal, inferior or Giffen?", "Classify the good from how quantity reacts to income or price.", "cc-goodtype"),
])
choice("cc-method", "Show the method: which one?", short="Methods", options=[
 ("Lagrangian / substitution method", "Solve the optimum step by step and interpret λ.", "cc-lagrange"),
 ("Cheapest way to reach a utility level", "\"Minimum expenditure\", \"expenditure function\", \"compensated demand\".", "cc-expmin"),
 ("Preference rules (old exams)", "\"Which property of preferences is violated?\"", "cc-axioms"),
])

choice("sd-topic", "Supply & demand, taxes & subsidies: which kind of question?", short="Supply & demand", options=[
 ("Equilibrium and shifts", "Where demand meets supply, what a shock does, or adding two groups of buyers.", "sd-eqgroup"),
 ("Elasticity", "Own-price, cross-price or income elasticity, and what it means for revenue.", "sd-elgroup"),
 ("A tax", "A per-unit tax τ or t: new prices, quantity, revenue, CS lost, DWL, who pays.", "mkt-tax"),
 ("A subsidy", "The government pays s per unit: buyers pay less, sellers get more.", "sd-subsidy"),
 ("A price limit or a quota", "Maximum price, minimum price (e.g. minimum wage), or a cap on quantity.", "sd-limits"),
])
choice("sd-eqgroup", "Equilibrium and shifts: which one?", short="Equilibrium", options=[
 ("Equilibrium price and quantity", "Set demand = supply. Watch out for Q = … vs p = … forms.", "sd-eq"),
 ("A shock shifts a curve", "Income, costs, weather, technology: which curve moves and where is the new equilibrium?", "sd-shift"),
 ("Two groups → one market demand", "Add two demand curves; it usually has a kink.", "sd-aggregate"),
])
choice("sd-elgroup", "Elasticity: which one?", short="Elasticity", options=[
 ("Own-price elasticity at a point", "ε = (ΔQ/ΔP)·P/Q for demand or supply.", "sd-elast"),
 ("Cross-price or income elasticity", "Substitutes vs complements, normal vs inferior.", "sd-otherelast"),
 ("Revenue & elasticity", "Should the price go up? Where is revenue highest (MR = 0)?", "sd-revenue"),
])
choice("sd-limits", "Price limit or quota: which one?", short="Limits", options=[
 ("Price ceiling or floor (incl. minimum wage)", "Shortage or surplus, CS, PS and DWL.", "sd-ceiling"),
 ("A quota", "A cap on how many units can be sold: two prices, quota rent, DWL.", "sd-quota"),
])

N["pc-costgroup"]["options"].append(dict(label="Marginal product & diminishing returns", cue="K is fixed: how much does one more worker add?", to="pc-mp"))
for o in N["pc"]["options"]:
    if o["to"] == "pc-lr": o.update(label="Long run", cue="Long-run price, firm size and number of firms — or the shape of long-run market supply.", to="pc-lrgroup")
choice("pc-lrgroup", "Long run: which one?", short="Long run", options=[
 ("Price, firm size, number of firms", "Price = min AC, profit = 0, n = Q / q.", "pc-lr"),
 ("Long-run market supply / price taker", "Flat, rising or falling LR supply; one firm's demand elasticity.", "pc-lrsupply"),
])

N["mono"]["options"].append(dict(label="Other pricing tricks", cue="Perfect price discrimination, two-part pricing (fee + price), bundling, quantity discounts.", to="mono-tricks"))
choice("mono-tricks", "Other pricing tricks: which one?", short="Pricing tricks", options=[
 ("Perfect (first-degree) price discrimination", "Each unit sold at the buyer's maximum WTP.", "mono-perfectpd"),
 ("Two-part pricing (fee + price per unit)", "A membership or access fee plus a price per unit.", "mono-twopart"),
 ("Bundling", "Sell two products together or separately?", "mono-bundle"),
 ("Quantity discounts & the 3 conditions", "Second-degree price discrimination, and when price discrimination is possible.", "mono-second"),
])
N["mono-gov"]["options"].append(dict(label="Regulate a natural monopoly", cue="A huge fixed cost: compare no rule, price = MC and price = AC.", to="mono-natural"))
N["mono-power"]["options"].append(dict(label="Revenue & elasticity", cue="Where MR = 0 and why a monopolist stays on the elastic part.", to="sd-revenue"))

choice("game-topic", "Game theory: which kind of question?", short="Game theory", options=[
 ("Find the equilibria", "Pure or mixed Nash equilibrium, or the best reply to a given mix.", "game-eqs"),
 ("Dominated strategies", "Cross out what is always worse; dominant strategies; prisoner's dilemma and the other classic games.", "game-dom"),
 ("Change the game", "Payoffs rewritten as total surplus, transfers or promises.", "g-change"),
 ("Timing: someone moves first, or play repeats", "A game tree solved from the end, or the same game over several rounds.", "game-time"),
 ("Auctions", "English, Dutch, first-price, second-price: who wins and what to bid.", "g-auction"),
])
choice("game-eqs", "Find the equilibria: which one?", short="Equilibria", options=[
 ("Pure strategies", "Underline best replies; cells with both underlined.", "g-pure"),
 ("Mixed strategies", "Each player's mix makes the other indifferent.", "g-mixed"),
 ("Best reply to a given mix", "One player's mix is known (e.g. 50-50).", "g-br"),
])
choice("game-dom", "Dominated strategies: which one?", short="Dominance", options=[
 ("Iterated elimination", "Cross out strictly dominated actions again and again.", "g-ide"),
 ("Dominant strategies & classic games", "Prisoner's dilemma, coordination, chicken.", "g-classic"),
])
choice("game-time", "Timing: which one?", short="Timing", options=[
 ("Someone moves first (game tree)", "Solve from the end; spot non-credible threats.", "g-sequential"),
 ("The same game many times", "Known last round → no cooperation; unknown end → maybe.", "g-repeated"),
])

N["disc-concept"]["options"].append(dict(label="Limits of the rational model", cue="Mistakes, fairness, limited thinking — and why models are still useful.", to="d-behav"))
N["edge"]["options"].insert(0, dict(label="Basics (Lecture 1)", cue="Opportunity cost (time is money) and marginal thinking: MB = MC.", to="l1-oc"))

# final checks
_seen = {"start"}; _q = _c.deque(["start"])
while _q:
    _i = _q.popleft()
    for _o in (N[_i].get("options") or []) + (N[_i].get("next") or []):
        if _o["to"] in N and _o["to"] not in _seen: _seen.add(_o["to"]); _q.append(_o["to"])
for _k in [k for k in N if k not in _seen]:
    print("dropping unreachable:", _k); del N[_k]
print("options without description:", [(k, o["to"]) for k, n in N.items() if n["type"] == "choice" for o in n["options"] if not o.get("cue")])
print("max options per page:", max((len(n["options"]), k) for k, n in N.items() if n["type"] == "choice"))
print("calc steps without an equation line:", sum(1 for n in N.values() if n["type"] == "recipe" for st in n["steps"] if not st["m"]))


for (rid, i), lines in {
 ("g-pure",0): ["BR_row(column j) = the row with the biggest u_row in column j"],
 ("g-pure",1): ["BR_col(row i) = the column with the biggest u_col in row i"],
 ("g-change",1): ["NE: a* = BR(b*) and b* = BR(a*)"],
 ("g-br",2): ["BR_other(your best action) ≠ the given mix → not an equilibrium"],
 ("ext-coase",1): ["actor picks max U_actor"],
 ("sd-revenue",1): ["|ε| < 1: p↑ → R = p·Q ↑   ·   |ε| > 1: p↑ → R ↓"],
 ("sd-shift",0): ["demand shifters: Y, p_other, tastes   ·   supply shifters: input costs, technology, weather"],
 ("cc-labor",3): ["w↑ → substitution: N↓ (H↑)   ·   income: N↑ (H↓)"],
 ("mono-perfectpd",2): ["CS = 0 ,  DWL = 0"],
 ("g-classic",0): ["s* dominant: u(s*, b) > u(s, b) for every b"],
 ("l1-oc",1): ["choose the option with the lowest full cost"],
 ("pc-lrsupply",0): ["p_LR = min AC for any Q → flat"],
}.items():
    N[rid]["steps"][i]["m"] = N[rid]["steps"][i]["m"] + lines


# ============================================================ LECTURE AUDIT (decks + whiteboards, L1–L12)
LEC = lambda n: f"Lecture {n} example"

# ---------- NEW: consumer choice
recipe("cc-budget", "Consumer choice", "Budget line: intercepts, slope, how it moves", short="Budget line",
 spot=["\"write the budget constraint\", \"draw the budget line\"", "\"what is the MRT?\"", "a price or income changes and they ask what happens to the line"],
 goal="The line, its two end points, its slope, and how it moves.",
 steps=[("Write the budget and solve for the good on the vertical axis.", "p_1·q_1 + p_2·q_2 = Y  →  q_2 = Y/p_2 − (p_1/p_2)·q_1"),
        ("End points: spend everything on one good.", "x-axis: Y/p_1   ·   y-axis: Y/p_2"),
        ("Slope = MRT = the rate the **market** lets you trade.", "MRT = −p_1/p_2"),
        ("A **price** change turns the line around the other end point. An **income** change moves it parallel.", "p_1↑ → Y/p_1 shrinks, Y/p_2 stays   ·   Y↑ → both end points grow")],
 examples=[(LEC(4), "p_1 = 1 (pizza), p_2 = 2 (burrito), Y = 50. Then p_1 → 2. Then instead Y → 100.",
   [L("q_2 = Y/p_2 − (p_1/p_2)·q_1", "q_2 = 25 − ½·q_1"), L("Y/p_1 ,  Y/p_2", "50 pizzas ,  25 burritos"),
    L("MRT = −p_1/p_2", "MRT = −½"), L("p_1 → 2: Y/p_1", "50/2 = 25 → line turns inward, 25 burritos stays"),
    L("Y → 100: Y/p_1, Y/p_2", "100 and 50 → parallel shift out")], "q_2 = 25 − ½q_1, MRT = −½")], fig="l4-budget-constraint.png")

recipe("cc-indiff", "Consumer choice", "Derive an indifference curve and check its shape", short="Indifference curve",
 spot=["\"draw the indifference curve for U = …\"", "\"are the indifference curves convex?\""],
 goal="q_2 as a formula of q_1 for a fixed utility, and its shape.",
 steps=[("Fix U at a number and solve for q_2.", "U(q_1, q_2) = Ū → q_2 = f(q_1)"),
        ("Slope: negative → slopes down (more is better).", "dq_2/dq_1 < 0"),
        ("Curvature: positive second derivative → convex (bowed in).", "d²q_2/dq_1² > 0 convex · = 0 straight · < 0 concave"),
        ("Bigger Ū → the curve lies further out → preferred.")],
 examples=[(LEC(4), "U = √(q_1·q_2). Draw U = 1. Then try U = q_1 + q_2.",
   [L("U = Ū → q_2 = f(q_1)", "√(q_1q_2) = 1 → q_2 = 1/q_1"),
    L("dq_2/dq_1", "−1/q_1² < 0 → slopes down"),
    L("d²q_2/dq_1²", "2/q_1³ > 0 → convex"),
    L("U = q_1 + q_2 = 1", "q_2 = 1 − q_1 → slope −1, second derivative 0 → straight line (substitutes)")],
   "U = √(q_1q_2): downward and convex. U = q_1 + q_2: straight line")], fig="l4-indifference-map.png")

recipe("cc-stamps", "Consumer choice", "Food stamps vs cash (a kinked budget line)", short="Food stamps vs cash",
 spot=["\"food stamps\", \"vouchers\", \"in-kind transfer vs cash\""],
 goal="Whether the person is worse off with stamps than with the same amount in cash.",
 steps=[("Cash: the budget grows by the full amount on both axes.", "p_F·F + p_G·G = M + S"),
        ("Stamps: can only be spent on food → the line is flat until F = S, then slopes down. Max G stays M.", "G ≤ M"),
        ("Find the optimum **with cash**. If it buys F ≥ S food anyway → stamps give the same result."),
        ("If cash-optimum F < S → with stamps she is stuck at the kink (F = S, G = M) → **cash is better**.")],
 examples=[(PR, "M = 300, stamps S = 100, p_F = p_G = 1. (a) U = F^{0.2}·G^{0.8}. (b) U = F^{0.5}·G^{0.5}.",
   [L("cash optimum: F = [a/(a+b)]·(M + S)/p_F", "(a) F = 0.2·400 = 80 < 100 → stamps bind"),
    L("compare U(cash) vs U(kink)", "(a) cash (80, 320) beats the kink (100, 300)"),
    L("cash optimum F", "(b) F = 0.5·400 = 200 ≥ 100 → stamps don't bind")],
   "(a) worse off with stamps. (b) indifferent")])

# ---------- NEW: supply & demand
recipe("sd-excess", "Supply & demand", "Excess demand or supply at a given price", short="Excess demand / supply",
 spot=["\"at a price of 40, is there a shortage or a surplus?\"", "\"why can't this be an equilibrium?\""],
 goal="Q_D and Q_S at that price, the gap, and which way the price moves.",
 steps=[("Put the price into both curves.", "Q_D(p̂) and Q_S(p̂)"),
        ("Q_D > Q_S → excess demand (shortage) → price rises. Q_S > Q_D → excess supply → price falls.", "gap = |Q_D(p̂) − Q_S(p̂)|"),
        ("It keeps moving until p* (where nobody wants to change).")],
 examples=[(LEC(2) + " (bananas at CBS)", "q_d = 100 − 2p, q_s = p. Prices 40 and 20?",
   [L("Q_D = Q_S", "100 − 2p = p → p* = 33.3"),
    L("p̂ = 40: Q_D, Q_S", "Q_D = 20, Q_S = 40 → excess supply 20 → price falls"),
    L("p̂ = 20: Q_D, Q_S", "Q_D = 60, Q_S = 20 → excess demand 40 → price rises")], "40: surplus 20. 20: shortage 40")],
 fig="l2-excess-supply.png")

recipe("sd-twopoint", "Elasticity", "Elasticity from two points (% changes)", short="Elasticity from 2 points",
 spot=["\"the price rises from 10 to 14 and quantity falls from 80 to 72\"", "\"by how many % does Q change if p rises 1%?\""],
 goal="ε from the two points, and what it means.",
 steps=[("% change in Q, using the **starting** values.", "%ΔQ = (Q_new − Q_old) / Q_old"),
        ("% change in P.", "%ΔP = (P_new − P_old) / P_old"),
        ("Divide.", "ε = %ΔQ / %ΔP = (ΔQ/ΔP)·(P_old/Q_old)"),
        ("Read it: \"a 1% price rise changes Q by ε%\".")],
 examples=[(LEC(3) + " (whiteboard)", "q = 100 − 2p. Price 1 → 2, and price 10 → 14.",
   [L("ε = (ΔQ/ΔP)·(P_old/Q_old)", "1 → 2: Q 98 → 96: ε = (−2/1)·(1/98) ≈ −0.02"),
    L("ε = (ΔQ/ΔP)·(P_old/Q_old)", "10 → 14: Q 80 → 72: ε = (−8/4)·(10/80) = −0.25")],
   "Same slope, different elasticity: −0.02 and −0.25")])

recipe("sd-advalorem", "Taxes", "A percentage (ad valorem) tax", short="Ad valorem tax",
 spot=["\"ad valorem tax\", \"VAT\", \"a tax of 25% of the price\""],
 goal="New prices, quantity and revenue.",
 steps=[("The seller keeps a fraction of what the buyer pays.", "p_s = (1 − α)·p_b"),
        ("Demand at p_b = supply at (1 − α)·p_b. Solve for p_b.", "Q_D(p_b) = Q_S((1 − α)·p_b)"),
        ("Revenue.", "R = α·p_b·Q = (p_b − p_s)·Q")],
 traps=["If the % is added **on top** of the seller's price (VAT style), use p_b = (1 + α)·p_s instead. Read which one they mean."],
 examples=[(PR, "q_d = 100 − 2p, q_s = p, α = 25% of the buyer's price.",
   [L("Q_D(p_b) = Q_S((1 − α)p_b)", "100 − 2p_b = 0.75·p_b → p_b ≈ 36.36"),
    L("p_s = (1 − α)·p_b ,  Q = Q_S(p_s)", "p_s ≈ 27.27 ,  Q ≈ 27.27"),
    L("R = α·p_b·Q", "R ≈ 0.25·36.36·27.27 ≈ 247.9")], "Buyers pay 36.36, sellers keep 27.27, Q = 27.27, revenue ≈ 248")])

recipe("sd-surplus", "Supply & demand", "Consumer & producer surplus in a free market", short="Surplus (no policy)",
 spot=["\"calculate consumer and producer surplus in equilibrium\"", "\"total welfare\"", "a table of willingness to pay / costs per unit"],
 goal="CS, PS and W = CS + PS at the equilibrium.",
 steps=[("Solve the equilibrium.", "P_D(Q) = P_S(Q) → P*, Q*"),
        ("CS = triangle under demand, above P*.", "CS = ½·(P_D(0) − P*)·Q*"),
        ("PS = triangle above supply, below P*. Supply may start above 0.", "PS = ½·(P* − P_S(0))·Q*"),
        ("Total welfare — the largest possible in competition.", "W = CS + PS"),
        ("Step (unit) tables: add up the gap for each unit bought / sold.", "CS = Σ (WTP_i − p) ,  PS = Σ (p − MC_i)")],
 examples=[(LEC(8), "Supply P = 10 + 3Q, demand P = 20 − Q.",
   [L("P_D = P_S", "20 − Q = 10 + 3Q → Q* = 2.5, P* = 17.5"),
    L("CS = ½·(P_D(0) − P*)·Q*", "CS = ½·(20 − 17.5)·2.5 = 3.125"),
    L("PS = ½·(P* − P_S(0))·Q*", "PS = ½·(17.5 − 10)·2.5 = 9.375"), L("W = CS + PS", "W = 12.5")], "CS 3.125, PS 9.375, W 12.5"),
  (LEC(8) + " (step demand)", "David values magazines at 5, 4, 3, 2, 1. Price 3. A firm's MC per unit is 1, 2, 3, 4; price 4.",
   [L("buy while WTP ≥ p ;  CS = Σ (WTP − p)", "buys 3 → CS = 2 + 1 + 0 = 3"),
    L("sell while MC ≤ p ;  PS = Σ (p − MC)", "sells 4 → PS = 3 + 2 + 1 + 0 = 6")], "CS = 3, PS = 6")],
 fig="l8-surplus.png")

recipe("sd-firmcap", "Supply & demand", "A limit on the number of firms", short="Limit on firms",
 spot=["\"the government limits the number of firms / licences\""],
 goal="New P, Q and the welfare loss.",
 steps=[("Market supply = number of firms × one firm's supply.", "Q_S(p) = n·q(p)"),
        ("Fewer firms → supply shifts left. Solve the new equilibrium.", "Q_D(p) = n_new·q(p)"),
        ("Welfare loss = W before − W after (it includes the higher cost of fewer, bigger firms).", "DWL = W_before − W_after")],
 examples=[(PR, "Q_D = 100 − P, each firm supplies q = P/10. 10 firms are cut to 5.",
   [L("Q_S = n·q(p)", "10 firms: Q_S = P → P = Q = 50, W = 2500"),
    L("Q_D(p) = n_new·q(p)", "5 firms: 100 − P = P/2 → P ≈ 66.7, Q ≈ 33.3"),
    L("CS, PS, W", "CS ≈ 555.6, PS ≈ 1111.1, W ≈ 1666.7"), L("DWL = W_before − W_after", "2500 − 1666.7 ≈ 833.3")],
   "Price 50 → 66.7, welfare loss ≈ 833")])

# ---------- NEW: firms
recipe("pc-costfn", "Firm costs", "Cost function from the production function (and λ = MC)", short="Cost function C(q)",
 spot=["\"derive the cost function\"", "Q = f(L, K) with wage w and rental rate r, both inputs flexible (long run)", "\"use the Lagrangian to minimise cost\""],
 goal="C(q), then MC, AC.",
 steps=[("Cheapest mix: MRTS = w/r → K in terms of L.", "MP_L / MP_K = w / r → K(L)"),
        ("Put it into Q = q → L(q), K(q).", "f(L, K(L)) = q → L(q), K(q)"),
        ("Cost.", "C(q) = w·L(q) + r·K(q) ,  MC = C′(q) ,  AC = C/q"),
        ("Lagrangian version: λ = w/MP_L = r/MP_K = MC.", "𝓛 = wL + rK + λ·(q − f(L, K))")],
 traps=["A fixed lump-sum tax/cost does **not** change L* or K* (w/r and MPs don't change).",
        "Increasing returns → AC keeps falling → one firm is cheapest (natural monopoly)."],
 examples=[(LEC(6), "Q = L^{0.25}·K^{0.25}, w = 4, r = 1.",
   [L("MP_L / MP_K = w / r", "K/L = 4 → K = 4L"), L("f(L, K(L)) = q", "(4L²)^{0.25} = q → L = q²/2, K = 2q²"),
    L("C(q) = wL + rK", "C = 4·q²/2 + 2q² = 4q²"), L("MC = C′(q) ,  AC = C/q", "MC = 8q ,  AC = 4q (rises → decreasing returns)")], "C(q) = 4q²"),
  (LEC(6) + " (exercise)", "Q = K^{2/3}·L^{2/3}, r = 1, w = 4. Cheapest way to make Q = 16?",
   [L("MP_L / MP_K = w / r", "K/L = 4 → K = 4L"), L("f(L, 4L) = 16", "(4L²)^{2/3} = 16 → 4L² = 64 → L = 4, K = 16"),
    L("C = wL + rK", "C = 16 + 16 = 32"), L("λ = w / MP_L", "λ = 1.5 = MC at q = 16")], "L = 4, K = 16, cost 32")])

recipe("pc-costtable", "Firm costs", "Fill in a cost table", short="Cost table",
 spot=["a table of workers / output / costs with gaps"],
 goal="All the cost columns, and what they show.",
 steps=[("Totals.", "TC = VC + FC"), ("Averages.", "ATC = TC/Q ,  AVC = VC/Q ,  AFC = FC/Q = ATC − AVC"),
        ("Marginal: change in TC per extra unit of output.", "MC = ΔTC / ΔQ = w / MP_L"),
        ("Read it: MC lowest where MP is highest. MC < ATC → ATC falling. Produce while MC ≤ p.")],
 examples=[(LEC(6), "FC = 200, each worker costs 72. Output with 1, 2, 3, … 8 workers: 100, 207, 321, 444, 558, 664, 762, 854.",
   [L("MC = ΔTC/ΔQ", "100 → 207: 72/107 ≈ 0.67 · lowest MC 0.585 at 444"),
    L("AVC = VC/Q", "lowest AVC ≈ 0.645 at 558"),
    L("ATC = TC/Q", "at 854: (576 + 200)/854 ≈ 0.91, still falling"),
    L("p = 0.75: produce while MC ≤ p ;  π = p·Q − TC", "up to 762 → π = 571.5 − 704 = −132.5 (> −200, so keep producing)")],
   "Make 762 at p = 0.75; loss 132.5 < FC 200 → produce")])

recipe("pc-graph", "Perfect competition", "Profit, loss and shutdown from a graph", short="Read the cost graph",
 spot=["a graph with p, MC, AC (ATC) and AVC and numbers on it"],
 goal="Profit/loss, fixed cost, produce or shut down.",
 steps=[("q where p = MC."), ("Profit (or loss) as a rectangle.", "π = (p − AC)·q"),
        ("Fixed cost from the two averages.", "FC = (AC − AVC)·q"),
        ("Shut down if the loss from producing > FC (i.e. p < AVC). Break-even price = min AC; shutdown price = min AVC.", "shut down if p < min AVC")],
 examples=[(LEC(6) + " (lime firm)", "p = 5.50, q = 100,000, AC = 6.12, AVC = 5.14.",
   [L("π = (p − AC)·q", "(5.50 − 6.12)·100,000 = −62,000"),
    L("FC = (AC − AVC)·q", "(6.12 − 5.14)·100,000 = 98,000"),
    L("loss if producing vs FC", "62,000 < 98,000 → keep producing (p > AVC)")], "Loss 62,000, keep producing")],
 fig="l6-profit-max.png")

recipe("pc-firmps", "Perfect competition", "One firm's producer surplus (vs profit)", short="Firm's producer surplus",
 spot=["\"compute the firm's producer surplus\"", "\"how does it differ from profit?\""],
 goal="PS and profit.",
 steps=[("q from p = MC.", "p = MC(q)"), ("PS = revenue − variable cost (area above MC, below p).", "PS = p·q − VC(q)"),
        ("Profit = PS − FC. In the long run FC = 0 → PS = profit.", "π = PS − FC")],
 examples=[(LEC(7), "TC = 2q² + 50q + 50, p = 100.",
   [L("p = MC(q)", "100 = 4q + 50 → q = 12.5"), L("PS = p·q − VC(q)", "1250 − (312.5 + 625) = 312.5"),
    L("π = PS − FC", "312.5 − 50 = 262.5")], "PS = 312.5, profit = 262.5")])

recipe("pc-shock", "Perfect competition", "Demand shock: short run, then long run", short="Shock: SR → LR",
 spot=["\"demand increases\" in a competitive industry", "\"what happens in the short run and in the long run?\""],
 goal="Short-run price and profit, then the long-run price and number of firms.",
 steps=[("Short run: n fixed. Market supply from p = MC.", "Q_S = n·q(p)"),
        ("New SR equilibrium with the new demand.", "Q_D,new(p) = n·q(p) → p_SR"),
        ("Profit > 0 → entry (< 0 → exit).", "π = (p_SR − AC)·q"),
        ("Long run: price back to min AC. New n.", "p_LR = min AC ,  n_new = Q_D,new(p_LR) / q_minAC")],
 examples=[(PR, "TC = 2q² + 50q + 50 (min AC 70 at q = 5), 28 firms. Demand moves from p = 210 − Q to p = 250 − Q.",
   [L("p = MC → q(p) ,  Q_S = n·q(p)", "q = (p − 50)/4 → Q_S = 7p − 350"),
    L("Q_D,new(p) = Q_S(p)", "250 − p = 7p − 350 → p_SR = 75, Q = 175"),
    L("π = (p_SR − AC)·q", "q = 6.25, AC = 70.5 → π ≈ 28 > 0 → entry"),
    L("n_new = Q_D,new(p_LR) / q", "p_LR = 70: Q = 180 → n = 36")], "SR p = 75 with profits; LR p = 70, 36 firms")])

# ---------- NEW: monopoly & games
recipe("mono-markup", "Monopoly", "Monopoly price from the elasticity (markup rule)", short="Markup rule",
 spot=["\"MC = 10 and the elasticity is −3: what price?\"", "\"how many times MC is the price?\""],
 goal="The price, the markup and the Lerner index.",
 steps=[("MR in elasticity form.", "MR = p·(1 + 1/ε)"), ("Set MR = MC and solve for p.", "p = MC / (1 + 1/ε)"),
        ("Lerner index.", "L = (p − MC)/p = −1/ε"),
        ("|ε| < 1 → MR < 0 → a monopolist never produces there. ε → −∞ → p = MC (competition).")],
 examples=[(LEC(10), "MC = 10, ε = −3.",
   [L("p = MC / (1 + 1/ε)", "p = 10 / (1 − 1/3) = 15"), L("L = −1/ε", "L = 1/3"),
    L("check (slide 16): p = 24 − Q, MC = 2Q", "Q = 6, p = 18, ε = −18/6 = −3 → p/MC = 18/12 = 1.5 ✓")], "p = 15 (1.5 × MC), Lerner 1/3")])

recipe("mono-groups", "Monopoly", "Groups with a fixed willingness to pay (one price vs group prices)", short="Groups with fixed WTP",
 spot=["\"10 students who'd pay $10 and 20 seniors who'd pay $5\"", "no demand curve, just groups and WTPs"],
 goal="Profit (and CS) with each single price and with group prices.",
 steps=[("Try each group's WTP as **the** single price. Who buys? Profit = (p − MC)·buyers.", "π(p) = (p − MC)·#buyers(p)"),
        ("Group prices: charge each group its WTP.", "π = Σ (WTP_g − MC)·n_g"),
        ("CS per group = (WTP − price paid)·n.", "CS_g = (WTP_g − p)·n_g")],
 examples=[(LEC(11), "10 students (WTP 10), 20 seniors (WTP 5), MC = 0.",
   [L("π(5) = 5·30", "single price 5: everyone buys → 150, students keep CS = 50"),
    L("π(10) = 10·10", "single price 10: only students → 100"),
    L("π = Σ WTP_g·n_g", "group prices: 100 + 100 = 200, CS = 0")],
   "Discrimination 200 vs best single price 150 — the extra 50 is taken from students' CS")])

recipe("g-hotelling", "Game theory", "Location game (vendors on a beach)", short="Location game",
 spot=["\"two ice-cream vendors on a beach\", \"customers buy from the closest one\""],
 goal="Where they end up, and why.",
 steps=[("Anyone not in the middle can move closer to the rival and steal customers."),
        ("So both move until they stand back to back **in the middle** — 50% each. That is the NE.", "NE: both at ½"),
        ("Socially better: at ¼ and ¾ (same 50/50 split, people walk less) — but each would deviate.")])

# ---------- NEW: definitions per lecture (explain-in-words)
def defs(id, short, title, items):
    recipe(id, "Definitions", title, short=short, spot=["\"define …\", \"explain what … means\", \"why …?\""],
           goal="The definition in one line, then one example.", steps=items)
defs("def-l1", "Basics (L1)", "Definitions: basics (Lecture 1)", [
 ("**Three principles**: optimisation (best choice given constraints), equilibrium (nobody gains by changing alone), empiricism (test with data)."),
 ("**Scarcity**: of goods and of means (money, time, attention, willpower)."),
 ("**Opportunity cost**: value of the best option given up.", "OC = benefit − best alternative"),
 ("**Positive vs normative**: what is vs what should be."),
 ("**Correlation ≠ causation** (ice cream and drowning). A good theory can be proven wrong."),
 ("**Models are simplifications** — e.g. warm glow explains giving that pure altruism can't.")])
defs("def-l23", "Supply & demand (L2–3)", "Definitions: supply, demand & elasticity (Lectures 2–3)", [
 ("**Law of demand**: price ↑ → quantity demanded ↓ (scarcity, diminishing MU)."),
 ("**Change in quantity demanded** (move along the curve) vs **change in demand** (the curve shifts)."),
 ("Demand shifters: income, other prices, tastes, taxes. Supply shifters: input costs, technology, weather."),
 ("**Prices carry information** — they tell buyers and sellers how scarce a good is."),
 ("**Elasticity**: % response, no units, negative for demand.", "ε = %ΔQ / %ΔP"),
 ("Vertical demand = perfectly inelastic (insulin). Horizontal = perfectly elastic."),
 ("**Specific tax** (amount per unit) vs **ad valorem tax** (% of the price)."),
 ("**Tax incidence**: the more inelastic side pays more, whoever is legally taxed.")])
defs("def-l45", "Consumer choice (L4–5)", "Definitions: consumer choice (Lectures 4–5)", [
 ("**Preference axioms**: completeness, transitivity (essential), more is better (convenient). Then a utility function exists."),
 ("**Ordinal utility**: only the ranking matters, not the size (9 > 1 means preferred, not 9× better)."),
 ("**MU**: extra utility from one more unit. **MRS**: how much of y you'd give up for one more x (your rate).", "MRS = −MU_x / MU_y"),
 ("**MRT**: the rate the market lets you trade.", "MRT = −p_x / p_y"),
 ("Indifference curves: further out = better, can't cross, slope down, not thick."),
 ("**Interior vs corner solution**: tangency (MRS = MRT) vs buying only one good."),
 ("**Substitution effect** (always opposite to the price change) and **income effect** (sign depends on normal/inferior)."),
 ("**Normal, inferior, Giffen, luxury** goods (ε_I > 0, < 0, demand slopes up, ε_I > 1).")])
defs("def-l69", "Firms & competition (L6–9)", "Definitions: production, costs & competition (Lectures 6–9)", [
 ("**Short run** (some inputs fixed, FC can't be avoided) vs **long run** (everything variable)."),
 ("**Diminishing marginal returns** (short run, one input) ≠ **decreasing returns to scale** (long run, all inputs)."),
 ("**Returns to scale** (production) vs **economies of scale** (costs)."),
 ("**Technological efficiency** (no waste) vs **economic efficiency** (cheapest of those)."),
 ("**Three output rules**: max profit ⇔ marginal profit = 0 ⇔ MR = MC. For a price taker MR = p.", "dπ/dq = MR − MC = 0"),
 ("**Shutdown**: short run if p < min AVC; long run (exit) if p < min AC."),
 ("**Perfect competition**: many firms, same product, full information, free entry/exit, no transaction costs."),
 ("**Economic profit** includes opportunity cost; accounting profit doesn't. Scarce inputs earn **economic rent**."),
 ("**CS, PS, W, DWL**; W is largest in competition. Policy either **shifts a curve** or **drives a wedge**.")])
defs("def-l1011", "Monopoly & PD (L10–11)", "Definitions: monopoly & price discrimination (Lectures 10–11)", [
 ("**Why monopolies exist**: cost advantage (key input, better technology), natural monopoly, government (licences, patents, rights)."),
 ("**Market power**: ability to price above MC.", "L = (p − MC)/p"),
 ("**Why MR < p**: to sell one more unit you must cut the price on **all** units."),
 ("**Reducing market power**: optimal price ceiling (= competitive price, no DWL), non-optimal ceiling, more competition (entry, end import bans)."),
 ("**Price discrimination** needs market power, telling buyers apart, no resale. Not every price difference is discrimination (cost differences)."),
 ("**Three degrees**: 1st (each unit at its WTP), 2nd (by quantity), 3rd (by group). Also **tie-in** (HP ink) and **bundling**.")])
defs("def-l12", "Game theory (L12)", "Definitions: game theory (Lecture 12)", [
 ("**Game**: players, actions/strategies, payoffs, rules. **Strategic interdependence**: my payoff depends on your choice."),
 ("**Best response**: the best action given what others do. **Nash equilibrium**: everyone plays a best response — no one wants to deviate alone."),
 ("**Dominant** strategy: best whatever others do (strictly vs weakly)."),
 ("**Mixed strategy**: a probability over actions; chosen to make the **other** player indifferent."),
 ("**Complete vs perfect information**; **common knowledge of rationality**."),
 ("**Auctions**: English, Dutch, first-price, second-price; **private vs common value**; **winner's curse**.")])

# ---------- PARTIAL coverage additions
add_step("mono-basic", "General MR rule (any demand).", "MR = p + (Δp/ΔQ)·Q")
add_step("mono-basic", "Show it is a **maximum**: the second derivative of profit is negative (MR cuts MC from above).", "π″(Q) = R″(Q) − C″(Q) < 0")
add_ex("mono-basic", LEC(10) + " (Retake 2008)", "P = 20 − 2Q, TC = 10 + 4Q + 2Q².",
 [L("MR = a − 2bQ ,  MC = dTC/dQ", "MR = 20 − 4Q ,  MC = 4 + 4Q"), L("MR = MC", "20 − 4Q = 4 + 4Q → Q = 2, P = 16"),
  L("π = P·Q − TC", "32 − 26 = 6"), L("π″ = R″ − C″", "−4 − 4 = −8 < 0 → maximum ✓")], "Q = 2, P = 16, profit 6")
add_trap("mono-welfare", "**Rising MC**: PS is not (P − MC)·Q. Use the area between P and the MC line (a trapezoid). DWL height = P* − MC(Q*). With FC: PS = profit + FC.")
add_ex("mono-welfare", LEC(10) + " (slide 16, rising MC)", "p = 24 − Q, MC = 2Q.",
 [L("MR = MC", "24 − 2Q = 2Q → Q = 6, p = 18"), L("P_D(Q) = MC → Q_c", "24 − Q = 2Q → Q_c = 8, p_c = 16"),
  L("CS = ½·(top − p)·Q", "CS: 32 → 18"), L("PS = area between p and MC", "PS: 64 → 72"),
  L("DWL = ½·(p* − MC(Q*))·(Q_c − Q*)", "½·(18 − 12)·2 = 6")], "CS 18, PS 72, DWL 6")
add_ex("mono-welfare", LEC(10) + " (Retake 2008)", "P = 20 − 2Q, TC = 10 + 4Q + 2Q². Monopoly Q = 2, P = 16.",
 [L("CS = ½·(top − P*)·Q*", "½·4·2 = 4"), L("PS = π + FC", "6 + 10 = 16"),
  L("P_D(Q) = MC → Q_c", "20 − 2Q = 4 + 4Q → Q_c = 8/3"), L("DWL = ½·(P* − MC(Q*))·(Q_c − Q*)", "½·(16 − 12)·(2/3) ≈ 1.33")], "CS 4, PS 16, DWL ≈ 1.33")
add_step("mono-perfectpd", "With perfect discrimination the **demand curve becomes the MR curve**.", "MR(Q) = P_D(Q)")
add_ex("mono-perfectpd", LEC(10) + " (Retake 2008)", "P = 20 − 2Q, TC = 10 + 4Q + 2Q².",
 [L("P_D(Q) = MC", "20 − 2Q = 4 + 4Q → Q = 8/3"), L("PS = area between demand and MC", "PS = ½·(20 − 4)·8/3 ≈ 21.33"),
  L("π = PS − FC", "21.33 − 10 ≈ 11.33 (vs 6 with one price)")], "Q = 8/3, CS = 0, DWL = 0, profit ≈ 11.33")
N["mono-cap"]["steps"][1] = dict(t="**Cap below the competitive price** → the firm makes Q where MC = cap (flat MC below the cap: nothing). Shortage, some DWL.", m=["Q = MC⁻¹(p̄) ,  shortage = Q_D(p̄) − Q"])
add_ex("mono-cap", LEC(10) + " (rising MC)", "p = 24 − Q, MC = 2Q. Unregulated: Q = 6, p = 18, DWL 6. Caps of 16 and 14?",
 [L("p̄ = p_c → Q = Q_c", "cap 16: Q = 8, DWL = 0 (optimal)"),
  L("Q = MC⁻¹(p̄) ,  shortage = Q_D(p̄) − Q", "cap 14: Q = 7, demand 10 → shortage 3"),
  L("DWL = ½·(P_D(Q) − p̄)·(Q_c − Q)", "½·(17 − 14)·1 = 1.5")], "Cap 16 removes the DWL; cap 14 leaves a shortage and DWL 1.5")
add_ex("mono-uniform", LEC(11) + " (compare with discrimination)", "P_1 = 15 − Q_1, P_2 = 25 − 2Q_2, TC = 5 + 3(Q_1 + Q_2).",
 [L("MR_i = MC in each market", "discriminate: Q_1 = 6, P_1 = 9 ;  Q_2 = 5.5, P_2 = 14 ;  π = 91.5"),
  L("Q(P) = Q_1(P) + Q_2(P) → P(Q)", "Q = 27.5 − 1.5P → P = 55/3 − (2/3)Q"),
  L("MR(Q) = MC", "55/3 − (4/3)Q = 3 → Q = 11.5, P ≈ 10.67 (< 15 ✓)"),
  L("π = P·Q − TC", "≈ 83.17 (FC counted once)")],
 "Uniform: P ≈ 10.67, π ≈ 83.17 vs 91.5 with discrimination. Same total Q (11.5)")
add_step("mono-natural", "**Prove** it's a natural monopoly: one firm is cheaper than several.", "C(Q) < C(q_1) + C(q_2) with q_1 + q_2 = Q")
N["mono-natural"]["examples"][0]["lines"].append(L("C(90) vs 2·C(45)", "500 + 900 = 1400 < 2·(500 + 450) = 1900 → natural monopoly"))
add_step("mono-second", "How firms stop resale: names on tickets, separate markets, different versions (airlines: Saturday stays, advance booking).")
N["g-mixed"]["spot"].append("Also asked when there are **several** pure NE (coordination, hawk-dove)")
add_ex("g-mixed", LEC(12) + " (Ronaldo)", "| | Jump L | Jump R |\n|---|---|---|\n| Kick L | 0, 1 | 2, 0 |\n| Kick R | 1, 0 | 0, 1 |",
 [L("Ronaldo indifferent (Carl jumps L with p)", "Kick L = 2(1 − p), Kick R = p → p = 2/3"),
  L("Carl indifferent (Ronaldo kicks L with q)", "Jump L = q, Jump R = 1 − q → q = ½")],
 "Carl jumps left 2/3; Ronaldo still kicks left ½ — his own preference changes Carl's mix")
add_ex("g-mixed", LEC(12) + " (hawk-dove)", "| | Hawk | Dove |\n|---|---|---|\n| Hawk | 0, 0 | 5, 1 |\n| Dove | 1, 5 | 3, 3 |",
 [L("E[Hawk] = E[Dove]", "0·q + 5(1 − q) = 1·q + 3(1 − q) → 5 − 5q = 3 − 2q → q = 2/3")], "Each plays Hawk 2/3 (two pure NE exist too)")
add_ex("g-br", LEC(12) + " (bad keeper)", "Ronaldo vs a keeper who jumps 50-50 (payoffs as on the Mixed NE page).",
 [L("E[u(Kick L)] = ½·0 + ½·2", "= 1"), L("E[u(Kick R)] = ½·1 + ½·0", "= 0.5"), L("pick the biggest", "always kick left")],
 "Kick left always → 50-50 is not an equilibrium")
add_ex("g-ide", LEC(12), "| | Left | Middle | Right |\n|---|---|---|---|\n| Up | 1, 0 | 1, 2 | 0, 1 |\n| Down | 0, 3 | 0, 1 | 2, 0 |",
 [L("u_col(Right, ·) < u_col(Middle, ·)", "1 < 2 and 0 < 1 → remove Right"),
  L("u_row(Down, ·) < u_row(Up, ·)", "0 < 1 and 0 < 1 → remove Down"),
  L("u_col(Left) < u_col(Middle) given Up", "0 < 2 → remove Left")], "(Up, Middle) = (1, 2)")
add_trap("g-classic", "Negative payoffs: −1 is **better** than −6.")
add_step("g-classic", "**Weakly dominant**: never worse, sometimes better.", "u(s*, b) ≥ u(s, b) for every b, > for some")
add_step("g-auction", "Why truth-telling in second-price: overbidding can make you pay more than it's worth; underbidding can lose a win you'd profit from.")
add_step("g-auction", "**Private value**: each values it differently. **Common value**: same true value, nobody knows it exactly.")
add_step("pc-production", "Total cheapest cost.", "C = w·L* + r·K*")
add_step("pc-production", "Not Cobb-Douglas? Doubling test.", "f(2L, 2K) vs 2·f(L, K)")
add_step("pc-production", "Isocost line.", "K = C/r − (w/r)·L   (end points C/r and C/w, slope −w/r)")
add_trap("pc-production", "Returns to scale decide the market: increasing → falling AC → one firm (natural monopoly); decreasing → many small firms.")
add_step("pc-sr", "Profit as a rectangle.", "π = (p − AC)·q")
add_ex("pc-sr", LEC(7), "TC = 2q² + 50q + 50, p = 100, market demand p = 210 − Q.",
 [L("p = MC(q)", "100 = 4q + 50 → q = 12.5"), L("π = p·q − TC(q)", "1250 − 987.5 = 262.5"),
  L("n = Q_D(p̂) / q", "Q = 110 → n = 110 / 12.5 = 8.8")], "q = 12.5, profit 262.5, 8.8 firms")
add_ex("pc-lr", LEC(7), "TC = 2q² + 50q + 50, demand p = 210 − Q.",
 [L("dAC/dq = 0", "2 − 50/q² = 0 → q = 5"), L("p_LR = AC(q_LR)", "10 + 50 + 10 = 70"),
  L("Q = Q_D(p_LR) → n = Q/q", "Q = 140 → n = 28")], "p = 70, q = 5, 28 firms")
add_step("sd-aggregate", "Many identical buyers: multiply quantities, not prices.", "Q = N·q_i(p)")
add_step("sd-aggregate", "Market **supply** of several firms: add quantities the same way.", "Q_S(p) = Σ q_j(p)")
add_ex("sd-aggregate", LEC(2) + " (Mike & Linda)", "Mike p = 100 − 2q_M, Linda p = 50 − ½q_L.",
 [L("q_i(p): flip each", "q_M = 50 − ½p ,  q_L = 100 − 2p"),
  L("Q = q_M + q_L (p below both tops)", "p ≤ 50: Q = 150 − 2.5p"), L("only Mike between the tops", "50 < p ≤ 100: Q = 50 − ½p")],
 "Kinked at p = 50")
add_ex("sd-aggregate", LEC(8) + " (eggs)", "50 people with P = 10 − 5Q and 50 with P = 10 − 10Q. Supply Q = 10P.",
 [L("Q = N_1·q_1(p) + N_2·q_2(p)", "50(2 − P/5) + 50(1 − P/10) = 150 − 15P (no kink: same top price)"),
  L("Q_D = Q_S", "150 − 15P = 10P → P = 6, Q = 60")], "Q = 150 − 15P; P = 6, Q = 60")
add_step("sd-welfare", "Check: what buyers and sellers lose = tax revenue + DWL.", "ΔCS + ΔPS = Revenue + DWL")
add_ex("sd-welfare", LEC(8) + " (eggs, tax 2 on buyers)", "Demand Q = 150 − 15P (top 10), supply Q = 10P. Before P = 6, Q = 60.",
 [L("Q_D(p_s + t) = Q_S(p_s)", "150 − 15(p_s + 2) = 10p_s → p_s = 4.8, p_b = 6.8, Q = 48"),
  L("CS lost = CS_before − CS_after", "120 − 76.8 = 43.2"), L("PS lost", "180 − 115.2 = 64.8"),
  L("Revenue + DWL", "96 + 12 = 108 = 43.2 + 64.8 ✓")], "CS −43.2, PS −64.8, revenue 96, DWL 12")
add_step("sd-ceiling", "A ceiling also **moves money** from sellers to buyers.", "transfer = (P* − p̄)·Q_new")
add_ex("sd-ceiling", "Textbook example (§7.5)", "Demand P = 23 − Q, supply P = 2 + 2Q. Ceiling at 12.",
 [L("P_D = P_S", "P* = 16, Q* = 7"), L("Q = Q_S(p̄)", "12 = 2 + 2Q → Q = 5"),
  L("transfer = (P* − p̄)·Q", "(16 − 12)·5 = 20"), L("DWL = ½·(P_D(Q) − p̄)·(Q* − Q)", "½·(18 − 12)·2 = 6")], "Transfer 20 to buyers, DWL 6")
add_step("pc-costs", "**AFC** and the link between the averages.", "AFC = FC/q ,  ATC = AVC + AFC")
add_step("pc-costs", "MC through labour.", "MC = w / MP_L")
add_step("sd-elast", "On a straight demand line elasticity changes: unit elastic in the **middle**, very elastic at the top, inelastic at the bottom.", "|ε| = 1 at p = a/(2b) for Q = a − b·p")
add_trap("sd-elast", "Supply through the origin (Q = b·p) has elasticity **1** at every point.")
add_ex("sd-elast", LEC(3) + " (pork)", "Q = 286 − 20p.",
 [L("|ε| = 1 at p = a/(2b)", "p = 286/40 = 7.15, Q = 143"), L("ε = (ΔQ/ΔP)·P/Q", "p = 11.44: Q = 57.2 → ε = −20·11.44/57.2 = −4"),
  L("ε = (ΔQ/ΔP)·P/Q", "p = 3.30: Q = 220 → ε = −0.3")], "Elastic at the top (−4), inelastic at the bottom (−0.3)")
add_trap("sd-shift", "Vertical (inelastic) demand: a supply shock only moves the **price**. Horizontal demand: only the **quantity**.")
add_ex("sd-share", LEC(3) + " (avocados, from the graph)", "Tax 0.55. Price 2.00 → buyers pay 2.15, sellers get 1.60. Q 80 → 74.",
 [L("consumer share = (p_b − P*)/t", "0.15/0.55 ≈ 27%"), L("producer share", "0.40/0.55 ≈ 73%"),
  L("Revenue = t·Q ,  DWL = ½·t·ΔQ", "0.55·74 = 40.7 ,  ½·0.55·6 = 1.65")], "Consumers 27%, producers 73%")
add_trap("cc-mu", "The lecture writes **MRS = −MU_x/MU_y** and puts the x-axis good on top (\"MRS_CS with Cola on the horizontal axis\").")
add_ex("cc-mu", LEC(4) + " (exam Dec 2012)", "Vitus: U = C·S. MRS with C on the horizontal axis?",
 [L("MU_C = ∂U/∂C ,  MU_S = ∂U/∂S", "MU_C = S ,  MU_S = C"), L("MRS = −MU_C / MU_S", "MRS = −S/C")], "MRS_CS = −S/C")
add_ex("cc-cd", LEC(4) + " (exam Dec 2012)", "Vitus: U = C·S, M = 160, p_C = 20, p_S = 40. Then a tax raises p_C to 40.",
 [L("C* = [a/(a+b)]·M/p_C", "C* = ½·160/20 = 4 ;  S* = ½·160/40 = 2"), L("p_C → 40", "C* = 80/40 = 2, S* = 2 (unchanged)")], "(4, 2) → (2, 2)")
add_ex("cc-comp", LEC(5) + " (exam Dec 2013)", "Peter: U = min{½B, F}, M = 400, P_B = 30, P_F = 100.",
 [L("a·B = b·F", "½B = F → B = 2F"), L("P_B·B + P_F·F = M", "30·2F + 100F = 400 → 160F = 400 → F = 2.5, B = 5")], "B = 5, F = 2.5")
add_ex("cc-slutsky", LEC(5) + " (read off the graph)", "Music tracks: optimum 24 → compensated point 16 → new optimum 12.",
 [L("SE = x_comp − x_old", "16 − 24 = −8"), L("IE = x_new − x_comp", "12 − 16 = −4"), L("total", "−12")], "SE −8, IE −4, total −12 (normal good)")
add_step("cc-demandfn", "Build the demand curve: solve the optimum at several prices and plot the (q, p) pairs.", "(p_1, q_1*) , (p_2, q_2*) , …")
add_step("cc-axioms", "Indifference curves: further out is better, every bundle is on one, they **can't cross** (breaks transitivity), slope down and aren't thick (more-is-better).")
add_ex("l1-oc", LEC(1) + " (study hours)", "Total benefit of 0–4 hours: 0, 10, 16, 20, 19. Total cost: 0, 0, 3, 7, 12.",
 [L("MB = ΔTB ,  MC = ΔTC", "MB: 10, 6, 4, −1 ;  MC: 0, 3, 4, 5"), L("study while MB ≥ MC", "hour 3: 4 ≥ 4 ✓, hour 4: −1 < 5 ✗")], "Study 3 hours")
add_step("d-elast", "Exception: **durables** (computers) can be more elastic in the short run (−2.74 vs −2.17 long run).")

# ---------- MENUS for the new types
N["cc-margin"]["title"] = "MU, MRS, budget line or indifference curve: which one?"
N["cc-margin"]["options"] += [dict(label="Budget line", cue="End points, slope (MRT), and what a price or income change does to it.", to="cc-budget"),
                               dict(label="Indifference curve", cue="Derive q_2 = f(q_1) for a fixed utility and check if it's convex.", to="cc-indiff")]
for o in N["cc"]["options"]:
    if o["to"] == "cc-margin": o.update(label="MU, MRS, budget line, indifference curve", cue="Derive MU / MRS, the budget line or an indifference curve — or check a given bundle.")
    if o["to"] == "cc-prices": o.update(label="Prices, income or a policy", cue="A switch price, prices for a target bundle, demand as a formula, or food stamps vs cash.")
N["cc-prices"]["options"].append(dict(label="Food stamps vs cash", cue="An in-kind transfer gives a kinked budget line. Is the person worse off?", to="cc-stamps"))
N["sd-eqgroup"]["options"] += [dict(label="Excess demand / supply", cue="At a price that isn't the equilibrium: shortage or surplus, and which way the price moves.", to="sd-excess")]
N["sd-elgroup"]["options"].insert(1, dict(label="Elasticity from two points", cue="Price and quantity before and after: use % changes from the starting point.", to="sd-twopoint"))
N["mkt-tax"]["options"].append(dict(label="A percentage (ad valorem) tax", cue="A tax as a % of the price (VAT): p_s = (1 − α)·p_b.", to="sd-advalorem"))
N["sd-topic"]["options"].insert(1, dict(label="Consumer & producer surplus (no policy)", cue="CS, PS and total welfare at the free-market equilibrium, also from step tables.", to="sd-surplus"))
N["sd-limits"]["options"].append(dict(label="A limit on the number of firms", cue="Fewer licences → supply shifts left → higher price and a welfare loss.", to="sd-firmcap"))
N["pc-costgroup"]["options"] += [dict(label="Cost function from Q = f(L, K)", cue="Cheapest inputs for every q → C(q), MC, AC; λ = MC.", to="pc-costfn"),
                                 dict(label="Fill in a cost table", cue="TC, VC, AVC, ATC, AFC, MC from a table of workers and output.", to="pc-costtable")]
N["pc-srgroup"]["options"] += [dict(label="Read profit / shutdown off a graph", cue="p, MC, AC and AVC on a graph: profit rectangle, fixed cost, produce or not.", to="pc-graph"),
                               dict(label="One firm's producer surplus", cue="PS = revenue − variable cost; how it differs from profit.", to="pc-firmps")]
N["pc-lrgroup"]["options"].append(dict(label="Demand shock: short run → long run", cue="Demand rises: short-run price and profit, then entry until price = min AC.", to="pc-shock"))
N["mono-power"]["options"].insert(0, dict(label="Price from the elasticity (markup rule)", cue="Given MC and ε: p = MC / (1 + 1/ε).", to="mono-markup"))
N["mono-two"]["options"].append(dict(label="Groups with a fixed WTP", cue="\"10 students pay $10, 20 seniors pay $5\": one price vs group prices.", to="mono-groups"))
N["game-eqs"]["options"].append(dict(label="Location game (vendors on a beach)", cue="Where do two sellers stand? Both end up in the middle.", to="g-hotelling"))
choice("d-defs", "Definitions: which lecture?", short="Definitions", options=[
 ("Basics (Lecture 1)", "Three principles, scarcity, opportunity cost, positive vs normative, models.", "def-l1"),
 ("Supply, demand & elasticity (Lectures 2–3)", "Law of demand, shifts vs movements, elasticity, specific vs ad valorem tax.", "def-l23"),
 ("Consumer choice (Lectures 4–5)", "Axioms, utility, MU, MRS, MRT, effects, types of goods.", "def-l45"),
 ("Firms & competition (Lectures 6–9)", "Short vs long run, returns to scale, output rules, shutdown, surplus.", "def-l69"),
 ("Monopoly & price discrimination (Lectures 10–11)", "Why monopolies exist, market power, MR < p, degrees of discrimination.", "def-l1011"),
 ("Game theory (Lecture 12)", "Best response, Nash equilibrium, dominance, mixed strategies, auctions.", "def-l12"),
])
N["disc"]["options"].insert(2, dict(label="Definitions (per lecture)", cue="\"Define …\" or \"explain what … means\": the key terms of every lecture in one line each.", to="d-defs"))

_seen = {"start"}; _q = _c.deque(["start"])
while _q:
    _i = _q.popleft()
    for _o in (N[_i].get("options") or []) + (N[_i].get("next") or []):
        if _o["to"] in N and _o["to"] not in _seen: _seen.add(_o["to"]); _q.append(_o["to"])
print("unreachable after audit:", [k for k in N if k not in _seen])
print("max options per page (excl. start):", max((len(n["options"]), k) for k, n in N.items() if n["type"] == "choice" and k != "start"))


# ============================================================ COPY-READY ANSWERS for explain-in-words types
W = {}
W["d-assumptions"] = """**Perfect competition assumes:**

1. **Many buyers and many sellers** — each one is too small to affect the price, so everyone is a **price taker**.
2. **Identical (homogeneous) product** — buyers see every firm's good as exactly the same.
3. **Full information** — everyone knows all prices and the quality of the good.
4. **Free entry and exit** — firms can join or leave the market at no cost.
5. **No transaction costs** — buying and selling costs nothing extra.

*(The lecture also adds: firms know the demand curve, and the government can collect a tax from either side at no cost.)*

**Which assumption to relax:**

| What you observe | Relax | Why |
|---|---|---|
| Prices differ between sellers (e.g. dentists) | identical product · full information | quality differs · customers don't know all prices (search costs) |
| Consumers pay more when the tax is on producers | full information · price taking | consumers don't notice a tax hidden in the price · firms have market power |
| Firms keep making profit in the long run | free entry and exit | new firms can't come in and compete it away |
| One firm sets the price | many sellers | a monopolist is not a price taker |"""
N["d-assumptions"]["steps"] = [
 dict(t="Write the **5 assumptions** as a numbered list (see the answer box below).", m=[]),
 dict(t="Match what the question describes to the assumption that breaks (table below).", m=[]),
 dict(t="Say **why** that assumption explains it, in one line.", m=[])]

W["sd-incidence"] = """Under perfect competition it **does not matter who is legally taxed**. A tax of 100 on consumers (country A) or on producers (country B) gives the **same** price paid by buyers, the same price kept by sellers and the same quantity — the tax just drives a wedge between the two prices (p_b = p_s + 100).

This relies on the assumptions: many price-taking buyers and sellers, an identical product, **full information** (everyone sees the full price including the tax), **no transaction costs**, and that the government can collect the tax from either side at no cost.

So consumers in A and B pay the **same share**. Who pays more depends only on the elasticities: the **more inelastic** side pays the larger share."""

W["ext-words"] = """1. **Effect:** with a negative externality, buyers ignore the harm to others, so demand only shows the private benefit. The market quantity is **too high** and the price **too low** compared with the social optimum, where the harm is counted.
2. **Tools:** (a) a **Pigouvian tax** per unit equal to the marginal external cost; (b) a **quota or tradable permits** that cap the quantity. (Also: regulation, information campaigns.)
3. **Trade-off:** cutting the quantity removes the external damage, but also removes the consumer and producer surplus on the units no longer traded, plus admin costs. It is worth it as long as the damage avoided is bigger than the surplus lost."""

W["d-ultimatum"] = """**Theory:** if players only care about their own money, the receiver accepts any offer above 0, so the proposer offers the smallest possible amount (1 dkk) and it is accepted.

**Data:** offers are usually around 40–50% and low offers are often rejected — this **disconfirms** the selfish prediction.

**Why:** **social preferences** — fairness / inequity aversion (receivers dislike unequal splits and will pay to punish them) and reciprocity. Proposers expect this, so they offer more (some are also simply altruistic).

**Twists:**
- *A computer sometimes sends 0:* a 0 may not be the proposer's fault, so receivers punish less → proposers can offer less.
- *Receiver can send a message:* cheap talk, the Nash equilibrium is unchanged; in practice proposers may offer more (fear of blame, guilt).
- *Roles from an ability test:* proposers feel they **earned** it (entitlement) → lower offers, and receivers accept them more. Nash equilibrium unchanged."""

W["d-public"] = """**Nash equilibrium:** contribute **0** in every round. Each 1 dkk I put in returns only 0.5 to me, so free-riding is always better for me (with a known last round, this unravels back to round 1).

**Social optimum:** everyone contributes **everything** — each 1 dkk becomes 2 for the group.

**Data:** contributions start around half and **fall** over the rounds, because conditional cooperators lower their contributions when they see others free-ride.

**Fixes (and why they can fail):**
- **Punishment** of free-riders → but punishing is costly and can trigger revenge.
- **Communication / promises** → but talk is cheap.
- **Smaller groups / same partners** → but the last round still collapses."""

W["ext-permits"] = """**Total permits:** the monthly water target ÷ the water used per laundry cycle.

**A rule to hand them out:** e.g. a number of permits per person living in the unit (or equal per unit, or based on past use).

**Why it may not be cheapest:** the manager doesn't know how much each household values a laundry cycle, or how cheaply it could cut back (fuller loads, washing less often). So some households get permits they value little, while others need more.

**Better system:** let residents **trade** permits. Those who value laundry most buy from those who value it least — the **same total water**, but a **lower total cost**."""

W["g-repeated"] = """With a **known last round**, theory predicts **defection in every round**: in the last round there is no future to protect, so both defect; knowing that, the round before is like a one-shot game too, and so on back to round 1 (backward induction).

Cooperation can only be sustained if there is **no known end** (the game may continue), using strategies like \"I cooperate as long as you do\" (tit-for-tat).

In experiments people **cooperate early and defect near the end**. Ways to raise cooperation: communication, punishment, reputation, an unknown end."""

W["d-pit"] = """Trades end up close to the **predicted equilibrium** (here price ≈ 0.98, 40 units): buyers whose WTP is below the going price and sellers whose cost is above it drop out, and bargaining pushes prices to where demand meets supply.

To cut output when buyers cause a negative externality: **charge buyers a fee per unit** equal to the damage (or cap the number of trades).

**Who reacts:** the **marginal buyers** — e.g. a buyer with a maximum WTP just above 0.98 no longer buys, while buyers with a high WTP still trade. The quantity falls below 40, closer to the social optimum."""

W["d-elast"] = """**Today's parent faces the higher cost.** Teenagers today have strong habits and network effects (all their friends are online) and few substitutes, so their demand for social-media hours is very **inelastic**: the parent needs a lot of effort and conflict to cut even a few hours. In the early days demand was more **elastic** (fewer friends online, more alternatives), so limits cost less.

**As a new parent:** keep the future demand **elastic** — delay the habit, build substitutes (sport, hobbies, offline friends) and set rules early, so cutting use later is cheap."""

W["d-entry"] = """When too many drivers enter, each makes a **loss**, so some leave next round; when too few enter, each makes a **profit**, so more come in. Entry therefore swings **around** the long-run number where profit is zero. That is free entry and exit at work: profits attract entry, losses cause exit."""

W["d-behav"] = """Real people deviate from the rational model because they (1) make **mistakes** and have limited attention, (2) have **other-regarding preferences** (fairness, reciprocity, inequity aversion), and (3) don't think many steps ahead (limited \"I think that you think…\" reasoning).

Still, \"all models are wrong, some are useful\": the model usually predicts the **direction** of behaviour correctly, and it can be extended (e.g. adding fairness to utility) to fit the data better."""

W["cc-incsub"] = """When the price of x rises, the change in x splits into two parts. The **substitution effect** (move along the original indifference curve to the new price ratio) always lowers x, because x is now relatively more expensive. The **income effect** (parallel shift from the compensated line to the new budget line) comes from being poorer: for a **normal** good it also lowers x, for an **inferior** good it raises x. Total effect = substitution effect + income effect."""

for k, v in W.items():
    N[k]["write"] = v


# ============================================================ EXPLAIN-IN-WORDS inside every topic
defs("def-risk", "Risk (definitions)", "Definitions: risk & expected utility", [
 ("**Expected value (EV)**: the average money outcome.", "EV = Σ p_i·Y_i"),
 ("**Expected utility (EU)**: the average happiness — apply U before averaging.", "EU = Σ p_i·U(Y_i)"),
 ("**Risk averse / neutral / loving**: U curves down / is straight / curves up.", "EU < U(EV) · EU = U(EV) · EU > U(EV)"),
 ("**Certainty equivalent (CE)**: the sure amount that feels as good as the gamble.", "U(CE) = EU"),
 ("**Risk premium**: what you'd give up to avoid the risk.", "RP = EV − CE"),
 ("**Insurance**: a risk-averse person pays more than the expected loss to remove the risk.")])
N["def-risk"]["write"] = """1. **Expected value** = the probability-weighted average of the money outcomes.
2. **Expected utility** = the probability-weighted average of the utility of each outcome.
3. A person is **risk averse** if EU < U(EV) (concave U, e.g. √Y), **risk neutral** if EU = U(EV) (linear U), **risk loving** if EU > U(EV) (convex U, e.g. Y²).
4. The **certainty equivalent** is the sure amount with the same utility as the gamble: U(CE) = EU.
5. The **risk premium** RP = EV − CE is what a person would give up to avoid the risk (positive if risk averse, negative if risk loving)."""

N["mono-second"]["write"] = """**A firm can price discriminate only if:**

1. It has **market power** (it can set its own price).
2. It can **tell buyers apart** — identify groups or how much each values the good.
3. Buyers **can't resell** the good (no arbitrage) — otherwise low-price buyers resell to high-price buyers.

**Why it pays:** it captures consumer surplus from high-WTP buyers and still sells to price-sensitive buyers who wouldn't buy at one high price."""

N["ext-coase"]["write"] = """**Socially best:** the action with the highest **total** payoff (add both people's payoffs).

**Without a deal** the person with the legal right does what's best for **himself**, which may not be socially best.

**Coase theorem:** if property rights are clear and **transaction costs are zero**, the two can bargain to the socially best outcome — **whoever** holds the right. The right only decides **who pays whom**. With high transaction costs (many people, hard to agree) the deal may not happen."""

N["g-hotelling"]["write"] = """Each vendor wants to be **closer to more customers**. A vendor who is not in the middle can move toward the rival and win the customers between them, so neither stays away from the centre. In equilibrium both stand **back to back in the middle** and split the beach 50/50 — this is the Nash equilibrium (minimum differentiation). It is not socially best: at ¼ and ¾ they would still split 50/50, but customers would walk less."""

choice("cc-words", "Consumer choice: explain in words & assumptions", short="Explain (consumer)", options=[
 ("Definitions (Lectures 4–5)", "Axioms, utility, MU, MRS, MRT, effects, types of goods.", "def-l45"),
 ("Preference assumptions (axioms)", "Completeness, transitivity, more is better, convexity — and which one is broken.", "cc-axioms"),
 ("Income & substitution effect (explain)", "Why a price change works through two effects.", "cc-incsub"),
 ("Limits of the rational model", "Mistakes, fairness, limited thinking.", "d-behav"),
])
choice("risk-words", "Risk: explain in words", short="Explain (risk)", options=[
 ("Definitions: risk & expected utility", "EV, EU, risk attitudes, certainty equivalent, risk premium, insurance.", "def-risk"),
 ("Risk averse, neutral or loving?", "Read it off the shape of U.", "r-attitude"),
])
choice("pc-words", "Firms & competition: explain in words & assumptions", short="Explain (firms)", options=[
 ("Perfect competition assumptions", "The 5 assumptions as a list, and which one to relax for what.", "d-assumptions"),
 ("Definitions (Lectures 6–9)", "Short vs long run, returns to scale, output rules, shutdown, surplus.", "def-l69"),
 ("Why one firm is a price taker / LR supply shape", "Residual demand elasticity; flat, rising or falling long-run supply.", "pc-lrsupply"),
 ("Free entry experiment (cab drivers)", "Why entry swings around the long-run number.", "d-entry"),
])
choice("mono-words", "Monopoly: explain in words", short="Explain (monopoly)", options=[
 ("Definitions (Lectures 10–11)", "Why monopolies exist, market power, MR < p, ways to reduce market power.", "def-l1011"),
 ("When can a firm price discriminate?", "The 3 conditions and why it pays.", "mono-second"),
 ("Natural monopoly", "Why one firm is cheapest, and how to regulate it.", "mono-natural"),
])
choice("sd-words", "Supply & demand: explain in words & assumptions", short="Explain (S&D)", options=[
 ("Definitions (Lectures 2–3)", "Law of demand, shifts vs movements, elasticity, specific vs ad valorem tax.", "def-l23"),
 ("Who really pays a tax? (assumptions)", "Tax on consumers vs producers gives the same result — and why.", "sd-incidence"),
 ("Elasticity intuition (policy, habits)", "Which side is more elastic and why it matters.", "d-elast"),
 ("Trading pit (market experiment)", "Why trades end near the equilibrium; who reacts to a fee.", "d-pit"),
])
choice("ext-words-menu", "Externalities: explain in words", short="Explain (externalities)", options=[
 ("Explain the effect and the fixes", "Too much quantity, tools (tax, permits), trade-offs.", "ext-words"),
 ("Permits / quotas", "How many, how to hand them out, why trading lowers cost.", "ext-permits"),
 ("Coase: a private deal", "Gains from trade and the Coase theorem.", "ext-coase"),
 ("Public goods game", "Why contributions fall and how to raise them.", "d-public"),
])
choice("game-words", "Game theory: explain in words", short="Explain (games)", options=[
 ("Definitions (Lecture 12)", "Best response, Nash equilibrium, dominance, mixed strategies, auctions.", "def-l12"),
 ("Ultimatum game", "Theory vs data, social preferences, the twists.", "d-ultimatum"),
 ("Repeated prisoner's dilemma", "Why theory says defect, and what people actually do.", "g-repeated"),
 ("Location game", "Why two sellers end up in the middle.", "g-hotelling"),
 ("Limits of the rational model", "Why real players deviate from Nash predictions.", "d-behav"),
])
_tw = {"cc": ("cc-words", "A definition, an assumption (axioms) or an \"explain why\" question about consumer choice."),
       "risk": ("risk-words", "Define EV, EU, risk attitudes, certainty equivalent, risk premium."),
       "pc": ("pc-words", "The perfect competition assumptions, key definitions, entry experiment."),
       "mono": ("mono-words", "Why monopolies exist, market power, conditions for price discrimination."),
       "sd-topic": ("sd-words", "Definitions, who really pays a tax (and the assumptions behind it), elasticity intuition."),
       "ext": ("ext-words-menu", "Explain the effect and the fixes, permits, Coase, public goods."),
       "game-topic": ("game-words", "Definitions, ultimatum game, repeated games, location game.")}
for topic, (menu, cue) in _tw.items():
    N[topic]["options"].append(dict(label="Explain in words & assumptions", cue=cue, to=menu))
# old ext-nonum entry is now covered by the explain menu
N["ext"]["options"] = [o for o in N["ext"]["options"] if o["to"] != "ext-nonum"]
N["def-l1"]["write"] = None
N.pop("ext-nonum", None)



# ============================================================ DISSOLVE the "Other" topic into the real topics
N["mono"]["options"].insert(3, dict(label="A few firms competing (oligopoly)", cue="Cournot (quantities), Stackelberg (leader/follower), Bertrand (prices) — old exams 2011–13.", to="olig"))
N["mono"]["title"] = "Monopoly, price discrimination & oligopoly: which kind of question?"
N["mono"]["short"] = "Monopoly & oligopoly"
N["disc-concept"]["options"].insert(0, dict(label="Opportunity cost & MB = MC (Lecture 1)", cue="Time is money; keep going while marginal benefit ≥ marginal cost.", to="l1-oc"))
for o in N["start"]["options"]:
    if o["to"] == "mono":
        o["label"] = "Monopoly, price discrimination & oligopoly"
        o["cue"] = "One firm (or a few) sets the price. You see \"monopoly\" / \"monopolist\", a demand curve and TC — maybe two markets, a price cap, or Cournot / Stackelberg firms."
    if o["to"] == "edge":
        o["label"] = "Can't find your question?"
        o["cue"] = "A general attack plan: what are you given, what do they want, who decides?"
        o["to"] = "edge-plan"
N["edge-plan"]["next"] = [dict(label="Back to the topics", to="start")]
_seen = {"start"}; _q = _c.deque(["start"])
while _q:
    _i = _q.popleft()
    for _o in (N[_i].get("options") or []) + (N[_i].get("next") or []):
        if _o["to"] in N and _o["to"] not in _seen: _seen.add(_o["to"]); _q.append(_o["to"])
for _k in [k for k in N if k not in _seen]:
    print("dropping (moved into topics):", _k); del N[_k]

# ============================================================ MODEL EXAM ANSWERS for every type (writeups/*.json)
import glob as _glob
_wdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "writeups")
for _f in sorted(_glob.glob(os.path.join(_wdir, "*.json"))):
    for _k, _v in json.load(open(_f)).items():
        if _k in N and not N[_k].get("write"): N[_k]["write"] = _v
print("recipes with a write-up:", sum(1 for n in N.values() if n["type"] == "recipe" and n.get("write")), "/", sum(1 for n in N.values() if n["type"] == "recipe"))




# ============================================================ SHORTCUT vs FULL METHOD (separate pages)
# --- Cobb-Douglas
N["cc-cd"]["title"] = "Cobb-Douglas — the shortcut (budget shares)"; N["cc-cd"]["short"] = "Cobb-Douglas shortcut"
N["cc-cd"]["spot"].append("The question **only** asks for the optimal bundle — it does **not** say \"show all steps\", \"derive the MRS\" or \"use the substitution method\"")
recipe("cc-cd-full", "Consumer choice", "Cobb-Douglas — the full method / \"substitution method\" (MRS = price ratio)", short="Cobb-Douglas full method",
 spot=["U = x^{a}·y^{b} **and** the question says \"show all steps\", \"derive the MRS\", \"use the tangency condition\" or \"use the substitution method\""],
 goal="The optimal bundle, with every step of the method shown.",
 steps=[("Find the marginal utilities by taking the derivative of U with respect to x, then with respect to y.", "MU_x = ∂U/∂x ,  MU_y = ∂U/∂y"),
        ("Find the MRS by dividing MU_x by MU_y and cancelling.", "MRS = MU_x / MU_y = (a·y) / (b·x)"),
        ("Set the MRS equal to the price ratio and solve for y in terms of x.", "MRS = p_x / p_y  →  y = (b/a)·(p_x/p_y)·x"),
        ("Put that y into the budget and solve for x*.", "p_x·x + p_y·y = M  →  x*"),
        ("Find y* by putting x* into the equation from step 3. Check with the shortcut: you should get the same numbers.", "y* = (b/a)·(p_x/p_y)·x*")],
 traps=["Some teachers mean another version by **\"substitution method\"**: write y = (M − p_x·x)/p_y, put it into U, set dU/dx = 0. Same answer. If the question asks for the MRS, use the steps above.",
        "If they say **\"Lagrangian\"**: use the Lagrangian page (λ = MU_x/p_x)."],
 examples=[("Retake 2025/26 · Q1 A (full method)", "U = x^{1/4}·y^{3/4}, M = 80, p_x = 4, p_y = 2.",
   [L("MU_x = ∂U/∂x ,  MU_y = ∂U/∂y", "MU_x = ¼·x^{−3/4}·y^{3/4} ,  MU_y = ¾·x^{1/4}·y^{−1/4}"),
    L("MRS = MU_x / MU_y = (a·y)/(b·x)", "MRS = (¼·y)/(¾·x) = y/(3x)"),
    L("MRS = p_x / p_y", "y/(3x) = 4/2 = 2  →  y = 6x"),
    L("p_x·x + p_y·y = M", "4x + 2·6x = 80  →  16x = 80  →  x* = 5"),
    L("y* = 6x*", "y* = 30")], "x* = 5, y* = 30 (same as the shortcut ✓)"),
  ("Regular 2023/24 · Q2 A (\"use the substitution method, show the MRS\")", "U = 12·x^{0.2}·y^{0.8}, M = 100, p_x = 1, p_y = 2.",
   [L("MRS = (a·y)/(b·x)", "MRS = (0.2·y)/(0.8·x) = y/(4x)"),
    L("MRS = p_x / p_y", "y/(4x) = 1/2  →  y = 2x"),
    L("p_x·x + p_y·y = M", "x + 2·2x = 100  →  5x = 100  →  x* = 20, y* = 40")], "x* = 20, y* = 40")],
 next=[("The shortcut instead", "cc-cd"), ("Lagrangian", "cc-lagrange")])
N["cc-cd-full"]["write"] = """**Find Anna's optimal bundle, showing all steps.**

1. Marginal utilities: MU_x = ¼·x^{−3/4}·y^{3/4} and MU_y = ¾·x^{1/4}·y^{−1/4}.
2. MRS = MU_x / MU_y = (¼·y)/(¾·x) = y/(3x).
3. At the optimum the MRS equals the price ratio: y/(3x) = p_x/p_y = 4/2 = 2, so y = 6x.
4. Put this into the budget 4x + 2y = 80: 4x + 12x = 80, so 16x = 80 and x* = 5.
5. Then y* = 6·5 = 30. Check: 4·5 + 2·30 = 80 ✓.

**Answer:** Anna buys x* = 5 and y* = 30. At this bundle the MRS equals the price ratio, so it is the optimum."""
choice("cc-cd-choose", "Cobb-Douglas: shortcut or full method?", short="Cobb-Douglas", help=
"**Rule:** use the shortcut unless the question tells you to show the method. If it says \"show\", \"derive\", \"tangency\", \"substitution method\" or \"Lagrangian\", use the full method — the shortcut alone won't get full marks.", options=[
 ("Shortcut (budget shares)", "The question just asks for the optimal bundle. Shares a/(a+b) → done in 3 lines.", "cc-cd"),
 ("Full method = \"substitution method\" (MRS = price ratio)", "\"Show all steps\", \"derive the MRS\", \"use the substitution method\" → show MU, MRS, tangency, budget.", "cc-cd-full"),
 ("Lagrangian", "\"Use the Lagrangian\" → set up 𝓛 and its three conditions.", "cc-lagrange"),
])
for o in N["cc-best"]["options"]:
    if o["to"] == "cc-cd": o["to"] = "cc-cd-choose"

# --- Monopoly: MR shortcut vs derive MR from TR
N["mono-basic"]["title"] = "Monopoly — the shortcut (MR = double the slope)"; N["mono-basic"]["short"] = "MR shortcut"
recipe("mono-basic-full", "Monopoly", "Monopoly — the full method (MR = dTR/dQ, check it's a maximum)", short="MR full method",
 spot=["\"monopolist\" **and** the question says \"derive marginal revenue\", \"show the profit function\" or \"show it is a maximum\"",
       "Demand is **not** a straight line (then the double-slope shortcut doesn't work)"],
 goal="Q*, P*, profit — with MR derived from total revenue.",
 steps=[("Write demand as p = P(Q) (flip it if it's Q = …).", "p = P(Q)"),
        ("Total revenue = price × quantity, as a formula of Q.", "TR(Q) = P(Q)·Q"),
        ("MR = derivative of TR. MC = derivative of TC.", "MR = dTR/dQ ,  MC = dTC/dQ"),
        ("Set MR = MC → Q*. Price from demand.", "MR(Q) = MC(Q) → Q* ,  P* = P(Q*)"),
        ("Profit, and check it's a maximum.", "π = TR − TC ,  π″ = R″ − C″ < 0")],
 traps=["The double-slope shortcut only works for a **straight-line** demand p = a − bQ."],
 examples=[(LEC(10) + " (Retake 2008)", "P = 20 − 2Q, TC = 10 + 4Q + 2Q².",
   [L("TR(Q) = P(Q)·Q", "TR = (20 − 2Q)·Q = 20Q − 2Q²"),
    L("MR = dTR/dQ ,  MC = dTC/dQ", "MR = 20 − 4Q ,  MC = 4 + 4Q"),
    L("MR = MC → Q*", "20 − 4Q = 4 + 4Q  →  8Q = 16  →  Q* = 2"),
    L("P* = P(Q*)", "P* = 20 − 4 = 16"),
    L("π = TR − TC ,  π″ = R″ − C″", "π = 32 − (10 + 8 + 8) = 6 ;  π″ = −4 − 4 = −8 < 0 ✓")], "Q* = 2, P* = 16, profit 6 — a maximum")],
 next=[("The shortcut instead", "mono-basic")])
N["mono-basic-full"]["write"] = """**Find the monopolist's quantity, price and profit, deriving MR.**

1. Total revenue: TR = P·Q = (20 − 2Q)·Q = 20Q − 2Q².
2. Marginal revenue: MR = dTR/dQ = 20 − 4Q. Marginal cost: MC = dTC/dQ = 4 + 4Q.
3. Profit is maximised where MR = MC: 20 − 4Q = 4 + 4Q, so Q* = 2.
4. Price from the demand curve: P* = 20 − 2·2 = 16.
5. Profit: π = 16·2 − (10 + 4·2 + 2·4) = 32 − 26 = 6.
6. Second-order check: π″ = −4 − 4 = −8 < 0, so this is a maximum.

**Answer:** Q* = 2, P* = 16 and profit = 6."""
choice("mono-basic-choose", "Monopoly Q, P, profit: shortcut or full method?", short="MR = MC", help=
"**Rule:** for a straight-line demand you may use the shortcut (MR has double the slope). Show the full method if the question says \"derive MR\", \"profit function\", \"show it's a maximum\" — or if demand isn't a straight line.", options=[
 ("Shortcut (MR = double the slope)", "Straight-line demand p = a − bQ and they just want Q, P, profit.", "mono-basic"),
 ("Full method (TR → MR = dTR/dQ)", "\"Derive MR\", \"write the profit function\", \"second-order condition\", or a curved demand.", "mono-basic-full"),
])
for o in N["mono-one"]["options"]:
    if o["to"] == "mono-basic": o["to"] = "mono-basic-choose"

# --- Cournot: formula shortcut vs best-response functions
add_step("o-cournot", "**Full method** (if they ask for best-response / reaction functions): write firm 1's profit, take the derivative w.r.t. q_1, solve for q_1(q_2); do the same for firm 2; solve the two together.", "π_1 = (a − b(q_1 + q_2))·q_1 − c·q_1 → ∂π_1/∂q_1 = 0 → q_1(q_2)")
add_ex("o-cournot", "Regular 2013 · Q4 (full method)", "P = 15 − (q_1 + q_2), TC = 5q each.",
 [L("MR_1 = MC", "15 − 2q_1 − q_2 = 5  →  q_1 = (10 − q_2)/2"),
  L("symmetric: q_1 = q_2 = q", "q = (10 − q)/2  →  3q = 10  →  q = 10/3 ≈ 3.33")], "Same as the shortcut: 3.33 each")


for k, t in {
 "g-mixed": "**Shortcut vs full:** the letter formulas q = (d − b)/(a − b − c + d) are only a **check**. In the exam write the indifference equations (Up = Down, Left = Right) — that's what gets the marks.",
 "sd-share": "**Shortcut vs full:** the formula ε_S/(ε_S + |ε_D|) is a quick check. If you have the curves, compute the prices with and without the tax and show (p_b − P*)/t.",
 "sd-revenue": "**Shortcut vs full:** \"revenue peaks at the middle of a straight demand\" is a shortcut. To show it: write TR = P·Q, set MR = dTR/dQ = 0.",
 "pc-lr": "**Shortcut vs full:** MC = AC is the quick way to find min AC. If they ask to show it, set dAC/dq = 0 — same answer.",
 "cc-demandfn": "**Shortcut vs full:** \"Cobb-Douglas demand has elasticity −1\" is a shortcut. To show it: ε = (∂x*/∂p_x)·p_x/x* and simplify.",
 "cc-subs": "**Shortcut vs full:** comparing bang per buck **is** the full method here (MRS = price ratio doesn't work for straight indifference curves) — write the two numbers and say which is bigger.",
}.items():
    N[k]["traps"].insert(0, t)


# ============================================================ HOW TO SOLVE: algebra shown wherever a step says "solve" / "→ result"
LIN_INV = "write demand as p = a − b·Q and supply as p = e + f·Q"
LIN_DIR = "or direct: Q_D = c − d·p and Q_S = g + h·p"
SOLVE = {
 ("cc-comp", 0): ["a·x = b·y  →  y = (a/b)·x"],
 ("cc-comp", 1): ["p_x·x + p_y·(a/b)·x = M", "x·(p_x + (a/b)·p_y) = M", "x* = M / (p_x + (a/b)·p_y) ,  y* = (a/b)·x*"],
 ("cc-switch", 1): ["tie:  a/p_x = b/p_y  →  p_y = b·p_x / a", "only x:  p_y > b·p_x / a  →  the next integer above"],
 ("pc-sr", 0): ["if MC = c + d·q:  p = c + d·q  →  q* = (p − c) / d"],
 ("pc-lr", 1): ["TC = f·q² + e·q + F  →  AC = f·q + e + F/q ,  MC = 2f·q + e",
                "MC = AC:  2f·q + e = f·q + e + F/q  →  f·q = F/q  →  q² = F/f  →  q_LR = √(F/f)"],
 ("mono-basic", 2): ["flat MC = c:  a − 2b·Q = c  →  2b·Q = a − c  →  Q* = (a − c) / (2b)",
                     "rising MC = c + d·Q:  a − 2b·Q = c + d·Q  →  Q* = (a − c) / (2b + d)"],
 ("mono-basic", 3): ["P* = a − b·Q*"],
 ("mono-subsidy", 1): ["s = MC − MR(Q_c) = c − (a − 2b·Q_c)"],
 ("sd-eq", 0): [LIN_INV, LIN_DIR],
 ("sd-eq", 1): ["inverse:  a − b·Q = e + f·Q  →  (b + f)·Q = a − e  →  Q* = (a − e)/(b + f) ,  p* = a − b·Q*",
                "direct:  c − d·p = g + h·p  →  (d + h)·p = c − g  →  p* = (c − g)/(d + h) ,  Q* = c − d·p*"],
 ("sd-tax", 2): ["inverse:  (a − b·Q) − t = e + f·Q  →  Q* = (a − e − t)/(b + f) ,  p_b = a − b·Q* ,  p_s = p_b − t",
                 "direct:  c − d·(p_s + t) = g + h·p_s  →  (d + h)·p_s = c − g − d·t  →  p_s = (c − g − d·t)/(d + h)"],
 ("sd-subsidy", 1): ["a − b·Q = (e + f·Q) − s  →  (b + f)·Q = a − e + s  →  Q* = (a − e + s)/(b + f)",
                     "p_b = a − b·Q* ,  p_s = p_b + s"],
 ("ext-neg", 1): ["a − b·Q = e + f·Q + MC_E  →  Q_social = (a − e − MC_E)/(b + f)"],
 ("ext-neg", 3): ["a − 2b·Q = MC(Q)  →  Q_monopoly  (see the monopoly page)"],
 ("ext-pos", 1): ["(a + MB_E) − b·Q = e + f·Q  →  Q_social = (a + MB_E − e)/(b + f) ,  p = e + f·Q_social"],
 ("cc-inverse", 2): ["p_y = p_x / MRS  →  p_x·x + (p_x / MRS)·y = M", "p_x·(x + y / MRS) = M  →  p_x = M / (x + y / MRS) ,  p_y = p_x / MRS"],
 ("mono-lerner", 0): ["linear demand, MC = c + d·Q:  Q* = (a − c)/(2b + d) ,  P* = a − b·Q*"],
 ("r-insurance", 2): ["U = √W:  √(W − X) = EU  →  W − X = EU²  →  X_max = W − EU²"],
 ("cc-slutsky", 0): ["Cobb-Douglas: x_old = [a/(a+b)]·M / p_x ,  y_old = [b/(a+b)]·M / p_y"],
 ("cc-slutsky", 1): ["x_new = [a/(a+b)]·M / p_x'"],
 ("cc-slutsky", 2): ["Cobb-Douglas: y = (b/a)·(p_x'/p_y)·x  →  put into U(x, y) = U_old  →  solve for x"],
 ("sd-shift", 2): ["same algebra as equilibrium:  c' − d·p = g + h·p  →  p_new = (c' − g)/(d + h)"],
 ("cc-indiff", 0): ["example:  √(q_1·q_2) = Ū  →  q_1·q_2 = Ū²  →  q_2 = Ū² / q_1"],
 ("sd-advalorem", 1): ["direct:  c − d·p_b = g + h·(1 − α)·p_b  →  p_b = (c − g) / (d + h·(1 − α))"],
 ("sd-surplus", 0): ["a − b·Q = e + f·Q  →  Q* = (a − e)/(b + f) ,  P* = a − b·Q*"],
 ("sd-firmcap", 1): ["if each firm supplies q = k·p:  c − d·p = n·k·p  →  p = c / (d + n·k) ,  Q = c − d·p"],
 ("mono-markup", 1): ["p·(1 + 1/ε) = MC  →  p = MC / (1 + 1/ε) = MC·ε / (ε + 1)"],
 ("cc-cd-full", 3): ["p_x·x + p_y·(b/a)·(p_x/p_y)·x = M", "p_x·x·(1 + b/a) = M  →  x* = [a/(a + b)]·M / p_x"],
 ("cc-cd", 3): ["into budget:  p_x·x·(1 + b/a) = M  →  x* = [a/(a+b)]·M/p_x  (= the shortcut)"],
 ("mono-cap", 3): ["p̄ = MC = c:  c = a − b·Q  →  Q = (a − c)/b"],
 ("sd-ceiling", 0): ["inverse supply p = e + f·Q:  p̄ = e + f·Q  →  Q = (p̄ − e)/f"],
 ("mono-natural", 2): ["a − b·Q = c + F/Q  →  ×Q:  a·Q − b·Q² = c·Q + F", "b·Q² − (a − c)·Q + F = 0  →  Q = [(a − c) + √((a − c)² − 4b·F)] / (2b)"],
 ("mono-pd", 1): ["each market:  a_i − 2b_i·Q_i = c_i  →  Q_i = (a_i − c_i)/(2b_i) ,  P_i = a_i − b_i·Q_i"],
 ("mono-uniform", 2): ["P = A − B·Q:  A − 2B·Q = c  →  Q* = (A − c)/(2B) ,  P* = A − B·Q*"],
}
for (rid, i), lines in SOLVE.items():
    N[rid]["steps"][i]["m"] = [x for x in N[rid]["steps"][i]["m"] if not any(l.startswith(x) for l in lines)] + lines


# ============================================================ BASIC TOOLS (algebra used everywhere)
def tool(id, title, short, spot, steps, examples, traps=()):
    recipe(id, "Basic tools", title, short=short, spot=spot, goal="The algebra move, done right.", steps=steps, examples=examples, traps=traps)
tool("tb-flip", "Flip demand or supply: Q = … ↔ p = …", "Flip Q ↔ p",
 ["The question gives Q = … but you need p = … (or the other way round)", "Monopoly needs p = … ; adding demands needs Q = …"],
 [("**Q = … → p = …** (direct → inverse): move the number to the other side, then divide by the number in front of p.", "Q = c − d·p  →  d·p = c − Q  →  p = c/d − (1/d)·Q"),
  ("**p = … → Q = …** (inverse → direct): same moves, the other way.", "p = a − b·Q  →  b·Q = a − p  →  Q = a/b − (1/b)·p"),
  ("Supply works the same (the sign in front of Q / p stays **+**).", "Q = g + h·p  →  p = −g/h + (1/h)·Q"),
  ("Check: put one point (p, Q) into both versions — they must agree.")],
 [("Regular 2025/26 · Q2", "Demand Q = 20 − ½P and supply Q = ½P − 2. Write both as P = ….",
   [L("Q = c − d·p → p = c/d − (1/d)·Q", "Q = 20 − ½P → ½P = 20 − Q → P = 40 − 2Q"),
    L("Q = g + h·p → p = −g/h + (1/h)·Q", "Q = ½P − 2 → ½P = Q + 2 → P = 4 + 2Q"),
    L("check at Q = 9", "40 − 18 = 22 and 4 + 18 = 22 ✓")], "Demand P = 40 − 2Q, supply P = 4 + 2Q"),
  ("Retake 2023/24 · Q2", "q = 26 − p (monopoly needs p = …).",
   [L("Q = c − d·p → p = c/d − (1/d)·Q", "q = 26 − p → p = 26 − q")], "p = 26 − q")],
 traps=["Dividing by ½ is multiplying by 2.", "Don't flip the slope's sign: Q = 20 − ½P gives P = 40 **− 2**Q."])
tool("tb-deriv", "Derivatives you need (MR, MC, MU, MP)", "Derivatives",
 ["MC from TC, MR from TR, MU from U, MP from Q = f(L, K), dAC/dq = 0"],
 [("**Power rule**: bring the power down, lower it by 1.", "d/dx (k·x^{n}) = k·n·x^{n−1}"),
  ("A number alone (fixed cost) → 0. A sum → take each part.", "d/dq (q² + 4q + 16) = 2q + 4"),
  ("Roots and fractions are powers too.", "√x = x^{1/2} → ½·x^{−1/2}   ·   16/q = 16·q^{−1} → −16/q²"),
  ("**Partial derivative** (∂): treat the other letter like a number.", "∂/∂x (x^{0.5}·y^{0.5}) = 0.5·x^{−0.5}·y^{0.5}"),
  ("Logs.", "d/dx (a·ln x) = a/x")],
 [("Retake 2025/26 · Q2", "TC = q² + 4q + 16. Find MC and the q where AC is lowest.",
   [L("MC = dTC/dq", "MC = 2q + 4"), L("AC = TC/q", "AC = q + 4 + 16/q"),
    L("dAC/dq = 0", "1 − 16/q² = 0 → q² = 16 → q = 4")], "MC = 2q + 4, lowest AC at q = 4")])
tool("tb-solve", "Solving equations (one or two unknowns)", "Solving equations",
 ["\"set equal and solve\" — demand = supply, MR = MC, MRS = price ratio + budget"],
 [("**One unknown**: letters to one side, numbers to the other, divide.", "a − b·x = c + d·x  →  a − c = (b + d)·x  →  x = (a − c)/(b + d)"),
  ("**Fractions**: multiply both sides by the bottom number first.", "½P = 11  →  P = 22"),
  ("**Two unknowns**: write one in terms of the other, put it into the second equation.", "y = 2x and x + 2y = 100  →  x + 4x = 100  →  x = 20, y = 40"),
  ("Check: put the answer back into **both** original equations.")],
 [("Regular 2025/26 · Q2 A", "20 − ½P = ½P − 2.",
   [L("letters left, numbers right", "20 + 2 = ½P + ½P"), L("collect", "22 = P"), L("check", "20 − 11 = 9 and 11 − 2 = 9 ✓")], "P = 22, Q = 9")])
tool("tb-quad", "Squares and quadratic equations", "Squares & quadratics",
 ["q = 16/q, q² = F/f (min AC)", "an equation with Q² and Q (natural monopoly, AC pricing)"],
 [("**x² = number**: take the square root. In economics keep the **positive** one.", "q² = 16  →  q = 4"),
  ("**x = k/x**: multiply by x first.", "q = 16/q  →  q² = 16  →  q = 4"),
  ("**a·x² + b·x + c = 0**: use the formula.", "x = [−b ± √(b² − 4ac)] / (2a)"),
  ("Two answers? Pick the one that makes sense (positive, inside the range, usually the larger Q).")],
 [("Natural monopoly (practice)", "Q² − 90Q + 500 = 0.",
   [L("x = [−b ± √(b² − 4ac)]/(2a)", "Q = [90 ± √(8100 − 2000)] / 2 = [90 ± 78.10] / 2"),
    L("two answers", "Q ≈ 84.05 or Q ≈ 5.95 → AC pricing uses the larger: 84.05")], "Q ≈ 84.05")])
tool("tb-areas", "Areas for surplus (CS, PS, DWL)", "Areas",
 ["consumer surplus, producer surplus, deadweight loss, tax revenue"],
 [("**Triangle** = ½ × base × height. (CS, DWL, PS with a straight supply from the origin.)", "A = ½·b·h"),
  ("**Rectangle** = base × height. (Tax revenue, PS with flat MC, quota rent.)", "A = b·h"),
  ("**Trapezoid** = big rectangle minus the triangle you don't want. (PS with rising MC.)", "A = p·Q − ½·Q·(MC(Q) − MC(0))"),
  ("Base is always a **quantity**, height a **price** gap. Draw it first.")],
 [("Lecture 10 (slide 16)", "p = 24 − Q, MC = 2Q, monopoly Q = 6, p = 18. CS and PS?",
   [L("CS = ½·(top − p)·Q", "½·(24 − 18)·6 = 18"), L("PS = p·Q − ½·Q·MC(Q)", "18·6 − ½·6·12 = 108 − 36 = 72")], "CS = 18, PS = 72")])
tool("tb-percent", "% changes, shares and elasticity numbers", "% changes",
 ["\"by how many %\", \"what share\", elasticity from two points"],
 [("% change: new minus old, divided by **old**.", "%Δ = (new − old) / old × 100%"),
  ("Elasticity from %: divide the two % changes.", "ε = %ΔQ / %ΔP   ·   %ΔQ = ε × %ΔP"),
  ("Share of a total.", "share = part / total"),
  ("Round at the **end**, not in between.")],
 [("Lecture 3 (whiteboard)", "Price 1 → 2, quantity 98 → 96.",
   [L("%ΔQ = (new − old)/old", "(96 − 98)/98 ≈ −2.04%"), L("%ΔP", "(2 − 1)/1 = +100%"),
    L("ε = %ΔQ / %ΔP", "−2.04% / 100% ≈ −0.02")], "ε ≈ −0.02")])
tool("tb-powers", "Rules for powers and roots", "Powers & roots",
 ["Cobb-Douglas, MRS, production functions: x^{0.25}, x^{−0.5}, (4L²)^{0.25}"],
 [("Multiply → **add** the powers. Divide → **subtract**.", "x^{a}·x^{b} = x^{a+b}   ·   x^{a} / x^{b} = x^{a−b}"),
  ("Power of a power → **multiply**.", "(x^{a})^{b} = x^{a·b}"),
  ("Negative power = 1 over it. Half = square root.", "x^{−a} = 1/x^{a}   ·   x^{1/2} = √x"),
  ("Power of a product → each part.", "(4L²)^{0.25} = 4^{0.25}·L^{0.5} = √2·√L")],
 [("MRS for Cobb-Douglas", "U = x^{0.75}·y^{0.25}. Simplify MU_x / MU_y.",
   [L("MU_x / MU_y", "(0.75·x^{−0.25}·y^{0.25}) / (0.25·x^{0.75}·y^{−0.75})"),
    L("x^{a} / x^{b} = x^{a−b}", "= 3·x^{−0.25−0.75}·y^{0.25+0.75} = 3·x^{−1}·y^{1} = 3y/x")], "MRS = 3y/x")])
choice("tools", "Basic tools: which algebra move?", short="Basic tools", help="The small maths moves that show up in almost every question.", options=[
 ("Flip demand or supply (Q = … ↔ p = …)", "Direct → inverse and back, with the sign kept right.", "tb-flip"),
 ("Derivatives (MR, MC, MU, MP)", "Power rule, partial derivatives, roots, 1/x, ln.", "tb-deriv"),
 ("Solving equations", "One unknown, fractions, two equations at once.", "tb-solve"),
 ("Squares and quadratic equations", "q = 16/q, q² = F/f, the quadratic formula.", "tb-quad"),
 ("Areas for CS, PS, DWL", "Triangle, rectangle, trapezoid — base = quantity, height = price gap.", "tb-areas"),
 ("% changes and shares", "% change from the old value, elasticity from two points.", "tb-percent"),
 ("Rules for powers and roots", "Add, subtract, multiply powers; x^{−a}, √x.", "tb-powers"),
])
N["start"]["options"].insert(len(N["start"]["options"]) - 1, dict(label="Basic tools (algebra you need everywhere)",
  cue="Flip Q = … ↔ p = …, derivatives, solving equations, areas of triangles, % changes, powers.", to="tools"))
for rid, tl in {"sd-eq": ["tb-flip", "tb-solve"], "mono-basic": ["tb-flip", "tb-deriv"], "mono-basic-full": ["tb-flip", "tb-deriv"],
                "sd-aggregate": ["tb-flip"], "sd-elast": ["tb-flip", "tb-percent"], "sd-twopoint": ["tb-percent"],
                "pc-costs": ["tb-deriv"], "pc-lr": ["tb-deriv", "tb-quad"], "cc-mu": ["tb-deriv", "tb-powers"], "cc-cd-full": ["tb-powers", "tb-solve"],
                "sd-welfare": ["tb-areas"], "mono-welfare": ["tb-areas"], "sd-surplus": ["tb-areas"], "mono-natural": ["tb-quad"],
                "sd-tax": ["tb-solve"], "g-mixed": ["tb-solve"], "pc-costfn": ["tb-powers"], "mono-uniform": ["tb-flip"], "mono-elast": ["tb-flip"]}.items():
    for t in tl: N[rid]["next"].append(dict(label="Tool: " + N[t]["short"], to=t))


# ============================================================ "Forgot how?" links on the step that needs a basic tool
import re as _re2
FORGOT = [  # (tool, question text, pattern on step text + equations)
 ("tb-flip",   "Forgot how to flip Q = … into p = … (or back)?", r"\bflip|\bdirect\b|\binverse\b|written as p|as Q = |Q = … vs p = …|p = … or both Q"),
 ("tb-deriv",  "Forgot how to take a derivative?", r"derivative|d/d|∂|dTC|dTR|dAC|dVC|dU/d|dπ|π″|C′|MC = 2q"),
 ("tb-quad",   "Forgot how to solve q² = … or a quadratic?", r"q² = |Q²|√\(F/f\)|quadratic|q = 16/q"),
 ("tb-areas",  "Forgot how to find the area (triangle / rectangle)?", r"½·\(|½ · \(|triangle|rectangle|\barea\b"),
 ("tb-percent","Forgot how to compute a % change?", r"%Δ|% change"),
 ("tb-powers", "Forgot the rules for powers?", r"MU_x / MU_y|x\^\{a\}|\^\{−|power rule|cancel"),
 ("tb-solve",  "Forgot how to solve the equation?", r"\bsolve|set them equal|set .* equal|→ Q\* = |→ x\* =|Q\* = \(a"),
]
_skip_tags = {"Basic tools", "Definitions", "Explain in words"}
for k, n in N.items():
    if n["type"] != "recipe" or n.get("tag") in _skip_tags: continue
    done = set()
    for st in n["steps"]:
        text = st["t"] + " " + " ".join(st["m"])
        for tool_id, q, pat in FORGOT:
            if tool_id in done or tool_id not in N: continue
            if _re2.search(pat, text, _re2.I):
                st.setdefault("tools", []).append(dict(to=tool_id, q=q)); done.add(tool_id)
    # manual additions where the move is clearly needed but not named in the step
    for (rid, i, tool_id) in [("mono-basic", 0, "tb-flip"), ("mono-basic-full", 0, "tb-flip"), ("g-mixed", 1, "tb-solve"),
                              ("sd-tax", 1, "tb-flip"), ("mono-pd", 1, "tb-deriv"), ("cc-mu", 2, "tb-powers"), ("sd-aggregate", 0, "tb-flip")]:
        if k == rid and tool_id not in done:
            q = next(q for t, q, _ in FORGOT if t == tool_id)
            n["steps"][i].setdefault("tools", []).append(dict(to=tool_id, q=q)); done.add(tool_id)
    # the old bottom "Tool:" links are now inline
    n["next"] = [x for x in n["next"] if not x["label"].startswith("Tool: ")]
print("steps with a 'forgot how' link:", sum(len(st.get("tools", [])) for n in N.values() if n["type"] == "recipe" for st in n["steps"]))


# ============================================================ BUTERA'S COURSE NOTES (Nov 2025) — gaps filled
BN = "Butera's course notes"
# ---- Externalities: the 4 cases (supply p = 10 + Q, demand p = 150 − 3Q, MC_E / MB_E = 20)
EXQ = "Supply p = 10 + Q, demand p = 150 − 3Q, external effect 20 per unit."
def ext_case(id, title, short, who, sign, shift_txt, shift_eq, opt_line, dwl_line, tax_lines, ans, write):
    recipe(id, "Externalities", title, short=short,
     spot=[f"The harm/benefit comes from **{who}**", f"{sign} per unit is given"],
     goal="Market Q vs socially best Q, the deadweight loss, and the tax / subsidy that fixes it.",
     steps=[("Market (externality ignored): demand = supply as usual.", "P_D(Q) = P_S(Q) → Q_market, p_market"),
            (shift_txt, shift_eq),
            ("Socially best Q: set the shifted curve equal to the other one.", "→ Q_social"),
            ("DWL = triangle between Q_social and Q_market. Height = gap between the shifted curve and the other curve at Q_market.", "DWL = ½·|Q_market − Q_social|·(height at Q_market)"),
            ("Fix: tax (harm) or subsidy (benefit) **= the external effect per unit**, on the same side that causes it.", "t* = MC_E   ·   s* = MB_E")],
     traps=["If the external cost/benefit is **not constant** (e.g. MC_E = Q), shift the curve by the whole expression: p = 150 − 3Q − Q = 150 − 4Q."],
     examples=[(BN, EXQ, [L("P_D(Q) = P_S(Q)", "150 − 3Q = 10 + Q → 4Q = 140 → Q_market = 35, p = 45")] + opt_line + dwl_line + tax_lines, ans)])
    N[id]["write"] = write
ext_case("ext-neg-cons", "Negative consumption externality (buyers cause harm)", "Negative, from buyers", "consumers (using it hurts others: flights, smoking, sugar)", "MC_E",
 "Buyers internalise the harm → **demand shifts down** by MC_E (the extra harm to other people from each unit).", "p = P_D(Q) − MC_E",
 [L("p = P_D(Q) − MC_E", "p = 150 − 3Q − 20 = 130 − 3Q"), L("130 − 3Q = 10 + Q", "4Q = 120 → Q_social = 30, p = 40")],
 [L("height: P_S(35) − (shifted demand at 35)", "45 − (130 − 105) = 45 − 25 = 20"), L("DWL = ½·(35 − 30)·20", "DWL = 50")],
 [L("tax t = 20 on consumers", "Q = 30, producers get 40, consumers pay 40 + 20 = 60")],
 "Market 35 vs social 30, DWL 50, a tax of 20 on buyers fixes it",
 """**Find the market and socially optimal quantities, the DWL and the optimal tax.**

1. Market: 150 − 3Q = 10 + Q, so Q = 35 and p = 45.
2. Buyers cause a harm of 20 per unit, so the social demand is p = 150 − 3Q − 20 = 130 − 3Q.
3. Social optimum: 130 − 3Q = 10 + Q, so Q = 30 and p = 40.
4. 5 units too many are traded. At Q = 35 the gap is 45 − 25 = 20, so DWL = ½·5·20 = 50.
5. A tax of 20 per unit on consumers gives Q = 30: producers get 40, consumers pay 60.

**Answer:** The market trades 35 units instead of 30, the DWL is 50, and a tax of 20 on consumers restores the social optimum.""")
ext_case("ext-neg-prod", "Negative production externality (producers cause harm)", "Negative, from producers", "producers (making it pollutes)", "MC_E",
 "Producers internalise the harm → **supply shifts up** by MC_E (the extra harm to other people from each unit).", "p = P_S(Q) + MC_E",
 [L("p = P_S(Q) + MC_E", "p = 10 + Q + 20 = 30 + Q"), L("150 − 3Q = 30 + Q", "4Q = 120 → Q_social = 30, p = 60")],
 [L("height: (shifted supply at 35) − P_D(35)", "(30 + 35) − 45 = 20"), L("DWL = ½·(35 − 30)·20", "DWL = 50")],
 [L("tax t = 20 on producers", "Q = 30, consumers pay 60, producers keep 60 − 20 = 40")],
 "Market 35 vs social 30, DWL 50, a tax of 20 on producers fixes it",
 """**Find the market and socially optimal quantities, the DWL and the optimal tax.**

1. Market: 150 − 3Q = 10 + Q, so Q = 35 and p = 45.
2. Producers cause a harm of 20 per unit, so the social supply is p = 10 + Q + 20 = 30 + Q.
3. Social optimum: 150 − 3Q = 30 + Q, so Q = 30 and p = 60.
4. At Q = 35 the gap is 65 − 45 = 20, so DWL = ½·5·20 = 50.
5. A tax of 20 per unit on producers gives Q = 30: consumers pay 60, producers keep 40.

**Answer:** Too much is produced (35 vs 30), DWL = 50; a tax of 20 on producers fixes it.""")
ext_case("ext-pos-cons", "Positive consumption externality (buyers create a benefit)", "Positive, from buyers", "consumers (vaccines, education)", "MB_E",
 "Buyers internalise the benefit → **demand shifts up** by MB_E (the extra benefit to other people from each unit).", "p = P_D(Q) + MB_E",
 [L("p = P_D(Q) + MB_E", "p = 150 − 3Q + 20 = 170 − 3Q"), L("170 − 3Q = 10 + Q", "4Q = 160 → Q_social = 40, p = 50")],
 [L("height: (shifted demand at 35) − P_S(35)", "(170 − 105) − 45 = 20"), L("DWL = ½·(40 − 35)·20", "DWL = 50")],
 [L("subsidy s = 20 to consumers", "Q = 40, producers get 50, consumers pay 50 − 20 = 30")],
 "Market 35 vs social 40 (too little), DWL 50, a subsidy of 20 fixes it",
 """**Find the market and socially optimal quantities, the DWL and the optimal subsidy.**

1. Market: 150 − 3Q = 10 + Q, so Q = 35 and p = 45.
2. Buyers create a benefit of 20 per unit for others, so the social demand is p = 170 − 3Q.
3. Social optimum: 170 − 3Q = 10 + Q, so Q = 40 and p = 50.
4. 5 units too few are traded. At Q = 35 the gap is 65 − 45 = 20, so DWL = ½·5·20 = 50.
5. A subsidy of 20 per unit to consumers gives Q = 40: producers get 50, consumers pay 30.

**Answer:** Too little is consumed (35 vs 40), DWL = 50; a subsidy of 20 to consumers fixes it.""")
ext_case("ext-pos-prod", "Positive production externality (producers create a benefit)", "Positive, from producers", "producers (e.g. research that others can use, beekeepers)", "MB_E",
 "Producers internalise the benefit → **supply shifts down** by MB_E (the extra benefit to other people from each unit).", "p = P_S(Q) − MB_E",
 [L("p = P_S(Q) − MB_E", "p = 10 + Q − 20 = −10 + Q"), L("150 − 3Q = −10 + Q", "4Q = 160 → Q_social = 40, p = 30")],
 [L("height: P_D(35) − (shifted supply at 35)", "45 − (−10 + 35) = 20"), L("DWL = ½·(40 − 35)·20", "DWL = 50")],
 [L("subsidy s = 20 to producers", "Q = 40, consumers pay 30, producers get 30 + 20 = 50")],
 "Market 35 vs social 40, DWL 50, a subsidy of 20 to producers fixes it",
 """**Find the market and socially optimal quantities, the DWL and the optimal subsidy.**

1. Market: 150 − 3Q = 10 + Q, so Q = 35 and p = 45.
2. Producers create a benefit of 20 per unit, so the social supply is p = −10 + Q.
3. Social optimum: 150 − 3Q = −10 + Q, so Q = 40 and p = 30.
4. At Q = 35 the gap is 45 − 25 = 20, so DWL = ½·5·20 = 50.
5. A subsidy of 20 per unit to producers gives Q = 40: consumers pay 30, producers get 50.

**Answer:** Too little is produced (35 vs 40), DWL = 50; a subsidy of 20 to producers fixes it.""")
choice("ext-neg-which", "Harm per unit: who causes it?", short="Negative externality", help="Shift the curve of whoever **causes** the harm.", options=[
 ("Buyers cause it (consumption)", "Using the good hurts others: flights, smoking, sugary drinks → demand shifts down.", "ext-neg-cons"),
 ("Producers cause it (production)", "Making the good pollutes → supply shifts up.", "ext-neg-prod"),
 ("Exam: tax vs monopoly (sugary drinks)", "Regular 2024/25: compare a tax of MC_E with turning the market into a monopoly.", "ext-neg"),
])
choice("ext-pos-which", "Benefit per unit: who creates it?", short="Positive externality", help="Shift the curve of whoever **creates** the benefit.", options=[
 ("Buyers create it (consumption)", "Vaccines, education → demand shifts up.", "ext-pos-cons"),
 ("Producers create it (production)", "Research others can use → supply shifts down.", "ext-pos-prod"),
 ("Exam: was the subsidy too high? (vaccines)", "Regular 2024/25: compare a given subsidy with the optimal one.", "ext-pos"),
])
for o in N["ext"]["options"]:
    if o["to"] == "ext-neg": o["to"] = "ext-neg-which"
    if o["to"] == "ext-pos": o["to"] = "ext-pos-which"

# ---- Lagrangian for minimisation (dual)
add_step("cc-expmin", "**Lagrangian version** (if asked): minimise spending with the utility level as the constraint.", "𝓛 = p_x·x + p_y·y + λ·(Ū − U(x, y))", "∂𝓛/∂x = 0 , ∂𝓛/∂y = 0 , ∂𝓛/∂λ = 0 → same tangency y(x), then U = Ū")
add_ex("cc-expmin", BN, "U = x^{0.5}·y^{0.5}, Ū = 4, p_x = 8, p_y = 2. Minimise spending.",
 [L("MRS = (a·y)/(b·x) = p_x/p_y", "y/x = 8/2 = 4 → y = 4x"),
  L("U(x, y) = Ū", "x^{0.5}·(4x)^{0.5} = 2x = 4 → x = 2, y = 8"),
  L("E = p_x·x + p_y·y", "E = 16 + 16 = 32")], "x = 2, y = 8, minimum spending 32 (same bundle as maximising U with a budget of 32)")
add_ex("cc-lagrange", BN, "U = x^{0.5}·y^{0.5}, budget 32, p_x = 8, p_y = 2.",
 [L("𝓛 = U + λ·(M − p_x·x − p_y·y)", "𝓛 = x^{0.5}y^{0.5} + λ(32 − 8x − 2y)"),
  L("∂𝓛/∂x = 0 ,  ∂𝓛/∂y = 0", "0.5x^{−0.5}y^{0.5} = 8λ ,  0.5x^{0.5}y^{−0.5} = 2λ"),
  L("divide → MRS = p_x/p_y", "y/x = 4 → y = 4x (the expansion path)"),
  L("budget", "8x + 2·4x = 32 → x = 2, y = 8")], "x* = 2, y* = 8")
add_trap("cc-cd", "**Expansion path**: the line y = (b/a)·(p_x/p_y)·x from the tangency — all optimal bundles as the budget changes.")

# ---- cost function: lecturer's example + expansion path
add_step("pc-costfn", "The line K(L) from step 1 is the firm's **expansion path** (cheapest mix for every output level).")
add_ex("pc-costfn", BN, "Q = L^{0.25}·K^{0.25}, w = 16, r = 1.",
 [L("MP_L / MP_K = w / r", "K/L = 16 → K = 16L"), L("f(L, K(L)) = Q", "(16L²)^{0.25} = 2√L = Q → L = Q²/4"),
  L("K(Q)", "K = 16·Q²/4 = 4Q²"), L("TC = wL + rK", "TC = 16·Q²/4 + 4Q² = 8Q²")], "TC(Q) = 8Q²")

# ---- monopoly worked example (rising MC, PS = triangle + rectangle) + group PD per market
add_ex("mono-welfare", BN + " (rising MC)", "TC = 2Q² + 50Q + 50 (MC = 4Q + 50), demand p = 210 − Q.",
 [L("MR = MC", "210 − 2Q = 4Q + 50 → Q* = 26.67, p* = 183.33, MC(Q*) = 156.67"),
  L("CS = ½·(top − p*)·Q*", "½·(210 − 183.33)·26.67 ≈ 355.6"),
  L("PS = triangle + rectangle", "½·26.67·(156.67 − 50) + 26.67·(183.33 − 156.67) ≈ 1422.2 + 711.1 = 2133.3"),
  L("competition: P_D = MC", "210 − Q = 4Q + 50 → Q = 32, p = 178 → CS 512, PS 2048"),
  L("DWL = ½·(p* − MC(Q*))·(Q_c − Q*)", "½·26.67·5.33 ≈ 71.1"),
  L("p/MC and Lerner", "183.33/156.67 ≈ 1.17 ;  L = 26.67/183.33 ≈ 0.15")], "CS 355.6, PS 2133.3, profit 2083.3, DWL 71.1")
add_ex("mono-pd", BN + " (MC per market)", "Groups A: Q_A = 100 − (2/3)p, B: Q_B = 110 − (1/3)p, MC = 4Q + 50 (the notes apply it market by market).",
 [L("flip", "A: p = 150 − 1.5Q_A ;  B: p = 330 − 3Q_B"),
  L("MR_A = MC", "150 − 3Q_A = 4Q_A + 50 → Q_A ≈ 14.3, p_A ≈ 128.6"),
  L("MR_B = MC", "330 − 6Q_B = 4Q_B + 50 → Q_B = 28, p_B = 246")],
 "A pays 128.6, B (more inelastic) pays 246. If MC depends on **total** output, use MR_A = MR_B = MC(Q_A + Q_B) instead — follow the exam's wording")

# ---- tax welfare accounting & share (lecturer's example), VAT, aggregate supply, general demand
add_ex("sd-welfare", BN, "Demand p = 7.5 − ½q, supply p = 0.5 + q/5, tax τ = 1.4.",
 [L("P_D = P_S", "q* = 10, p* = 2.5 → CS = ½·10·5 = 25, PS = ½·10·2 = 10, W = 35"),
  L("P_D(q) − τ = P_S(q)", "6.1 − ½q = 0.5 + q/5 → q = 8 ;  p_s = 2.1, p_b = 3.5"),
  L("CS, PS, revenue after", "CS = ½·8·4 = 16 ,  PS = ½·8·1.6 = 6.4 ,  revenue = 1.4·8 = 11.2"),
  L("DWL = W_before − W_after", "35 − (16 + 6.4 + 11.2) = 35 − 33.6 = 1.4"),
  L("consumer share = (p_b − p*)/τ", "(3.5 − 2.5)/1.4 ≈ 71%")], "DWL 1.4; consumers bear 71% of the tax")
add_step("sd-incidence", "Why real governments collect VAT from **sellers**: in real life collecting it from every consumer would be impossible (transaction costs) — the textbook equivalence assumes collecting is free on both sides.")
add_ex("sd-aggregate", BN + " (aggregate supply too)", "Buyers p = 100 − 2q_A and p = 50 − ½q_B. Firms p = 3q_C and p = 2 + ½q_E.",
 [L("Q_D = q_A + q_B", "(50 − ½p) + (100 − 2p) = 150 − 2.5p   (for p < 50)"),
  L("Q_S = q_C + q_E", "p/3 + (2p − 4) = 2.33p − 4"),
  L("Q_D = Q_S", "150 − 2.5p = 2.33p − 4 → 154 = 4.83p → p ≈ 31.86, Q ≈ 70.3")],
 "p ≈ 31.86, Q ≈ 70.3 (the notes use 100 − 2.5p here by mistake)")
add_step("sd-shift", "General demand: every factor except the own price sits in the intercept. Own price → move along; anything else → shift.", "Q_D = a − b·p + α·Y − β·p_c + γ·p_s − δ·τ")

# ---- game theory examples from the notes
add_ex("g-mixed", BN + " (pub or concert)", "| | Pub | Concert |\n|---|---|---|\n| Pub | 5, 5 | 0, 4 |\n| Concert | 4, 0 | 2, 2 |",
 [L("E[u_Rob(Pub)] = E[u_Rob(Concert)]", "5p = 4p + 2(1 − p) → 5p = 2p + 2 → p = 2/3"),
  L("symmetric for Carl", "θ = 2/3")], "Both go to the pub 2/3 of the time (and there are 2 pure NE too)")
add_ex("g-mixed", BN + " (Ron & Camilla, no pure NE)", "| | Left | Right |\n|---|---|---|\n| Up | 3, −3 | −2, 2 |\n| Down | −1, 1 | 0, 0 |",
 [L("E[u_Ron(Up)] = E[u_Ron(Down)]", "3p − 2(1 − p) = −p → 5p − 2 = −p → p = 1/3"),
  L("E[u_Cam(Left)] = E[u_Cam(Right)]", "−3θ + (1 − θ) = 2θ → 1 − 4θ = 2θ → θ = 1/6")], "Camilla plays Left 1/3; Ron plays Up 1/6")
add_trap("g-mixed", "If an action is **strictly dominated** (e.g. prisoner's dilemma), there is no real mix — the only 'mixed' NE is playing the dominant action with probability 1.")
add_ex("r-insurance", BN + " (David's car)", "U = √W, wealth 500,000 incl. a car worth 250,000. 10% chance of a crash (car worth 0). Insurance costs 25,000.",
 [L("EU = Σ p_i·U(W_i)", "0.9·√500,000 + 0.1·√250,000 ≈ 686.4"), L("U(W − price)", "√475,000 ≈ 689.2 > 686.4 → buy"),
  L("U(W − X) = EU → X", "500,000 − X = 686.4² → X ≈ 28,860"),
  L("WTP = expected loss + risk premium", "25,000 + 3,860 = 28,860")], "Buys; max WTP ≈ 28,860 (fair price 25,000 + risk premium 3,860)")


# second pass: "Forgot how?" links for pages added after the first pass
for k, n in N.items():
    if n["type"] != "recipe" or n.get("tag") in _skip_tags: continue
    if any(st.get("tools") for st in n["steps"]): continue
    done = set()
    for st in n["steps"]:
        text = st["t"] + " " + " ".join(st["m"])
        for tool_id, q, pat in FORGOT:
            if tool_id in done: continue
            if _re2.search(pat, text, _re2.I):
                st.setdefault("tools", []).append(dict(to=tool_id, q=q)); done.add(tool_id)


# ============================================================ CLASS EXPERIMENTS: debriefs + possible exam twists
TW = "Possible exam twist (practice)"
def twist(rid, q, ans): N[rid]["examples"].append(dict(src=TW, q=q, lines=[], ans=ans))

# ---- Demand experiment (candies)
recipe("d-demandexp", "Explain in words", "Demand experiment (candies)", short="Demand experiment",
 spot=["\"In class we ran a demand experiment\"", "a graph of how many students would buy candy at each price, split by hungry / not hungry or sweet / salty"],
 goal="What the experiment shows about demand, and how groups differ.",
 steps=[("**Law of demand**: the curve slopes down — fewer people buy as the price rises (≈ 50 students at 20 kr, only 2 at 70 kr)."),
        ("This was **aggregate demand**: the number of people willing to buy at each price (individual demand = how much one person buys)."),
        ("**Groups differ**: hungry students have a higher willingness to pay along the whole curve; sweet demand starts higher than salty but then becomes similar."),
        ("**Linear is an approximation**: drop the outliers at both ends and the data look quite linear — good enough for the course."),
        ("**Why groups matter**: elasticity changes **along** a curve and **across** curves — different groups react differently to the same price or policy (→ regulation, price discrimination).")])
N["d-demandexp"]["write"] = """1. The experiment confirms the **law of demand**: as the price rises, fewer students are willing to buy (around 50 at 20 kr, only 2 at 70 kr).
2. The curve is an **aggregate demand**: for each price it counts how many people would buy.
3. **Subgroups have different demand curves.** Students who could use a snack have a higher willingness to pay at almost every price. Sweet demand starts much higher than salty demand at the top, then the two become similar.
4. A **linear demand** is a simplification, but after removing outliers at both ends the data look close to linear, so the model does a decent job.
5. This matters because **elasticity differs across groups**: a price change or a tax affects groups differently, which governments (taxes) and firms (price discrimination) care about."""
twist("d-demandexp", "Why could the sweet demand start much higher than the salty demand, but then become very similar?",
 "A **few students love sweets** and have a very high willingness to pay — they create the high top of the sweet curve. For **most** students sweet and salty snacks are close **substitutes** with similar willingness to pay, so lower down the two curves look alike.")
twist("d-demandexp", "We repeat the experiment right after lunch. What happens to the demand curve?",
 "Fewer students are hungry, so willingness to pay falls at every price: the demand curve **shifts left/down**. This is a **shift** (taste/hunger changed), not a movement along the curve.")
twist("d-demandexp", "A seller could tell which students are hungry. What would it do, and why?",
 "Charge hungry students a **higher price** and others a lower one (third-degree **price discrimination**). Hungry students have a higher willingness to pay and react less to the price (more **inelastic**), so the seller captures more surplus. It needs market power and no resale.")
twist("d-demandexp", "Chips (a substitute) are sold next to the candy at half price. What happens to candy demand?",
 "Candy demand **shifts left**: when a substitute gets cheaper, people switch to it. Salty-lovers react most.")
twist("d-demandexp", "Why do economists use linear demand curves if real data are not perfectly linear?",
 "Linear curves are a **simple approximation** that is easy to work with. As long as the data are close to linear (here, once outliers are removed), the model predicts well enough; we only need non-linear curves if linearity is clearly rejected by the data.")

# ---- Trading pit: full debrief + twists
N["d-pit"]["steps"] = [
 dict(t="**Early trades** were often far from the predicted price — traders only knew their own value (e.g. nervous sellers sold cheap).", m=[]),
 dict(t="**Over time prices converged** to the predicted equilibrium without anyone knowing it — the \"invisible hand\": sellers learned they could ask more, buyers that low bids failed.", m=[]),
 dict(t="**Both sides gained**: buyers paid less than their max (consumer surplus), sellers got more than their min (producer surplus).", m=["CS = Σ (WTP − p) ,  PS = Σ (p − cost)"]),
 dict(t="**Some couldn't trade**: buyers with WTP below p*, sellers with costs above p* — like goods you find too expensive in real life.", m=[]),
 dict(t="It worked because the pit was **perfectly competitive**: same information, no externalities, same transaction costs. When those fail (information gaps, externalities, high transaction costs), markets can fail and regulation may help — if its benefits beat its costs.", m=[])]
N["d-pit"]["write"] = """1. **Early on**, many trades happened away from the predicted equilibrium price, because each trader only knew their own value (some sellers accepted low prices out of fear of not selling).
2. **Over time** most trades happened very close to the predicted equilibrium price, even though nobody knew it. Competition pushed prices there: sellers learned they could ask more, buyers learned that very low bids were refused.
3. **Both sides gained**: buyers paid less than their maximum willingness to pay (consumer surplus) and sellers received more than their minimum (producer surplus).
4. **Not everyone traded**: buyers whose willingness to pay was below the equilibrium price, and sellers whose costs were above it, found no partner.
5. The pit was a **perfectly competitive market** (same information, no externalities, same transaction costs), which is why it reached an efficient equilibrium without a government setting the price."""
twist("d-pit", "Sellers can talk to each other, buyers can't. Would trades still end near the equilibrium price?",
 "**Maybe not.** Sellers could **collude** on a higher price (like a cartel), so prices end above equilibrium and fewer units trade. **But** collusion can fail: each seller is tempted to undercut the agreed price to make a sale (a prisoner's dilemma), and buyers can refuse high asks — so prices might still drift toward equilibrium.")
twist("d-pit", "Sellers can't talk, but they know the demand curve before trading. What happens?",
 "Sellers know buyers' willingness to pay, so they can **hold out for higher prices** and target high-WTP buyers. Early prices are likely **above** equilibrium and sellers capture more surplus. Competition between sellers still pushes toward equilibrium over time, but **faster** (less guessing).")
twist("d-pit", "Buyers only see their own bid, sellers see all bids. Who benefits?",
 "**Sellers** — they have more information. They can see how much buyers are offering and accept only the highest bids, so prices tend to be **above** equilibrium and sellers capture more surplus. In the reverse case (buyers see all asks), **buyers** benefit and prices tend to be below equilibrium.")
twist("d-pit", "Each trade now pays a tax of 0.20 to the experimenter. What happens?",
 "The tax drives a **wedge**: buyers pay more and sellers keep less, so the **marginal** traders (buyers just above p*, sellers just below) drop out. **Fewer trades** happen (a deadweight loss), and the price paid by buyers rises by part of the tax — the more inelastic side pays more.")
twist("d-pit", "The experimenter forbids prices above 0.80 (equilibrium ≈ 0.98). What happens?",
 "A **binding price ceiling**: sellers with costs above 0.80 won't sell, while more buyers want to buy → a **shortage** (excess demand). Fewer trades happen than at equilibrium, so total surplus falls (deadweight loss), and some buyers can't buy despite being willing to pay more.")

# ---- Entry / exit game: actual results + twists
N["d-entry"]["steps"] = [
 dict(t="**Prediction**: in the long run 6 drivers enter (zero profit).", m=["entry until π = 0 → n* = 6"]),
 dict(t="**Result**: the average number of entrants was close to 6 but **consistently above** it → too many firms → **losses on average**.", m=[]),
 dict(t="**But** once in, most drivers chose their hours (the variable cost) **optimally**.", m=[]),
 dict(t="**Why over-entry**: you didn't know how many others would enter (costs depended on it), and people tend to be over-optimistic about their own chances.", m=[]),
 dict(t="**Over rounds**: losses push some to stay out, profits pull more in — entry swings **around** the long-run number.", m=[])]
N["d-entry"]["write"] = """1. Theory predicts that drivers enter until profits are zero: **6 drivers** in the long run.
2. In our game the average number of entrants was **close to 6 but consistently above it**, so there were too many firms and drivers made **losses on average**.
3. Over-entry happened because each player only knew their own costs, not how many others would enter (and costs depended on that), and people tend to be over-optimistic.
4. **Conditional on entering**, most players chose their hours (variable costs) **optimally** — the short-run decision was right, the entry decision was the hard part.
5. This is free entry and exit at work: losses push firms out, profits pull firms in, so entry moves **around** the long-run equilibrium."""
twist("d-entry", "Players can now talk before deciding to enter. What happens?",
 "Communication helps **coordinate**: players can agree who enters, so the number of entrants should get **closer to 6** and losses shrink. (Some might also try to keep others out to earn profits — but anyone can still enter, so free entry limits that.)")
twist("d-entry", "Before each round, players are told how many entered last round. What changes?",
 "With better information, players **adjust faster**: after a round with too many entrants (losses), some stay out; after too few (profits), more enter. Entry should **converge** toward 6 more quickly.")
twist("d-entry", "The cost of entering the market doubles. What happens to the number of drivers?",
 "Higher entry (fixed) costs mean each driver needs more customers to break even, so the **long-run number of drivers falls** (below 6) and the long-run price is higher.")
twist("d-entry", "Demand for cab rides increases. Short run vs long run?",
 "**Short run**: the existing drivers earn **profits** (price above average cost). **Long run**: profits attract **entry**, more drivers enter until profit is back to **zero**, ending with more drivers than before.")

N["disc-exp"]["options"].insert(0, dict(label="Demand experiment (candies)", cue="How many would buy candy at each price; hungry vs not hungry, sweet vs salty.", to="d-demandexp"))
N["sd-words"]["options"].append(dict(label="Demand experiment (candies)", cue="Law of demand, aggregate demand, different groups, linear approximation.", to="d-demandexp"))


for e in N["d-pit"]["examples"]:
    if e["q"].startswith("Sellers can talk to each other"): e["src"] = "Retake 2023/24 · Q2 E (asked before!)"
N["d-pit"]["examples"].insert(0, dict(src="Regular 2024/25 · Q3 D (asked before!)",
  q="Buyers now cause a negative externality by consuming oranges. Change the rules so less is traded. Which players react, and how?",
  lines=[], ans="Charge buyers a **fee per orange** equal to the external damage (or cap the number of trades). The **marginal buyers** react — e.g. a buyer whose max willingness to pay is just above 0.98 no longer buys, while high-WTP buyers still trade. Quantity falls below 40, toward the social optimum."))


# ---- more twists for the other class games
twist("d-public", "Each 1 dkk put in the pot now returns 1.2 dkk to **each** of the 4 players (instead of 0.5). What changes?",
 "Now putting in 1 dkk gives **you** 1.2 > 1 back, so contributing is **individually rational**: the Nash equilibrium becomes contributing **everything**, the same as the social optimum. Free-riding disappears because helping the group also helps you.")
twist("d-public", "Players see who contributed what, and can **reward** high contributors afterwards. Effect?",
 "Contributions likely **rise**: rewards and reputation make cooperating pay. Counter: rewarding costs money too, and in the **last round** there is no future to protect, so contributions may still fall at the end.")
twist("d-public", "The group only gets the pot if total contributions reach 20 dkk (a threshold). Effect?",
 "A threshold gives a clear **coordination target**: if others are close, my contribution can be decisive, so contributing is more attractive and groups often reach it. Risk: if people expect others to fail, nobody contributes (two equilibria, like a coordination game).")
twist("d-ultimatum", "We play a **dictator game** instead: the receiver cannot reject. What do theory and data say?",
 "Theory (selfish): the dictator keeps **everything** (gives 0). Data: many still give something (often 10–30%), which shows **altruism / fairness**. Offers are **lower** than in the ultimatum game, because there is no fear of rejection — so part of ultimatum offers is strategic, not pure kindness.")
twist("d-ultimatum", "We play for 10,000 dkk instead of 100 dkk. Would receivers still reject low offers?",
 "Rejection gets **more costly** (rejecting 10% means losing 1,000 dkk), so receivers are likely to accept **lower percentages**, and proposers may offer a bit less in %. Fairness still matters, but people trade it off against more money. Theory is unchanged: accept anything > 0.")
twist("g-repeated", "The prisoner's dilemma is played repeatedly, but after each round there is a 90% chance of another round (no known end). Prediction?",
 "With **no known last round**, backward induction doesn't start, so **cooperation can be an equilibrium**: \"I cooperate as long as you do\" (tit-for-tat / grim trigger) works because defecting today loses future cooperation. With a high continuation chance (90%), the future matters enough to sustain cooperation.")
twist("g-repeated", "Players can talk before each round of a finitely repeated prisoner's dilemma. Effect?",
 "Theory: talk is **cheap**, so the prediction (defect every round) doesn't change. Data: communication usually **raises cooperation** — promises create trust and guilt about breaking them — but defection still tends to rise near the end.")


for e in N["d-ultimatum"]["examples"]:
    if "dictator game" in e["q"]:
        e["src"] = "Possible twist (practice) — NOT taught in class; a common variation of the ultimatum game"


# ============================================================ "CHANGE THE GAME" in depth: 3 types, each its own page
R24M = "Robin (rows) vs Cecilia (columns):\n\n| | High | Low |\n|---|---|---|\n| High | 50, 50 | 20, 5 |\n| Low | 5, 20 | 20, 20 |\n| Stay out | 0, 200 | 0, 20 |"
R23M = "Rita (rows) vs Carla (columns):\n\n| | Dishes | No dishes |\n|---|---|---|\n| Dishes | 5, 5 | 0, 10 |\n| No dishes | 10, 0 | −10, −10 |"
recipe("g-surplus", "Game theory", "Payoffs become the total surplus (a social planner)", short="Total-surplus payoffs",
 spot=["\"the government would like to maximise the social surplus\"", "\"each player's payoff becomes the sum of both payoffs\"", "\"will the government succeed in making its preferred outcome the **only** NE?\""],
 goal="The planner's favourite cell, the new matrix, and whether that cell is the only Nash equilibrium.",
 steps=[("**Add the two payoffs** in every cell. That number is the total surplus W of that cell.", "W(cell) = u_row + u_col"),
        ("The planner's **preferred cell** is the one with the biggest W.", "planner's choice = the cell with max W"),
        ("**New matrix**: both players now get W in every cell (the same number twice).", "new payoffs in each cell: (W, W)"),
        ("**Find all NE of the new game** with underlining: each player picks the biggest W **given what the other does**.", "NE: no player can raise W by changing only their own action"),
        ("**Only NE?** If another cell is also a NE, the plan fails — players can get stuck in a worse cell because nobody can improve by moving **alone**.", "unique ⇔ no other cell is a best reply for both")],
 traps=["Both players now want the same thing, but that does **not** make the best cell the only NE — one player can't move the pair alone.",
        "Ties: if a player is indifferent, underline both — that can create extra NE."],
 examples=[("Regular 2024/25 · Q3 B", R24M,
   [L("W(cell) = u_row + u_col", "High-High 100 · High-Low 25 · Low-High 25 · Low-Low 40 · Out-High 200 · Out-Low 20"),
    L("planner's choice = max W", "(Stay out, High) with W = 200"),
    L("Robin's best reply in each column", "vs High: 100 / 25 / 200 → Stay out ;  vs Low: 25 / 40 / 20 → Low"),
    L("Cecilia's best reply in each row", "vs High: High (100) ;  vs Low: Low (40) ;  vs Stay out: High (200)"),
    L("cells underlined for both", "(Stay out, High) = 200 and (Low, Low) = 40")],
   "Two NE → the government does NOT make (Stay out, High) the only equilibrium; players can get stuck in (Low, Low)")],
 next=[("A promised transfer", "g-transfer"), ("A cost on yourself", "g-commit")])
N["g-surplus"]["write"] = """**Find the government's preferred outcome, write the new matrix and check whether it is the only NE.**

1. The total surplus of each cell is the sum of both payoffs. The biggest is (Stay out, High): 0 + 200 = **200**, so this is the government's preferred outcome.
2. With each player's payoff equal to the total surplus, the new matrix is:

| | High | Low |
|---|---|---|
| High | 100, 100 | 25, 25 |
| Low | 25, 25 | 40, 40 |
| Stay out | 200, 200 | 20, 20 |

3. Robin's best replies: against High → Stay out (200); against Low → Low (40). Cecilia's best replies: against High → High (100); against Low → Low (40); against Stay out → High (200).
4. Cells that are best replies for both: **(Stay out, High)** and **(Low, Low)**.

**Answer:** No. (Stay out, High) is a NE, but (Low, Low) is also a NE: from (Low, Low) neither player can raise the surplus by changing only their own action, so they can get stuck there."""

recipe("g-transfer", "Game theory", "A promised transfer (side payment)", short="Promised transfer",
 spot=["\"before the game, she can commit to transfer a sum to him\"", "\"for each possible action of the other player, she can promise …\"", "\"is there a promise that makes … the only NE?\""],
 goal="The promise (who pays, for which action, how much), the new matrix, and proof that the target cell is the only NE.",
 steps=[("**Pick the target cell**: usually the one with the highest total surplus that is also good for the player making the promise.", "target = (a*, b*)"),
        ("Look at the **other player**: when you play your part of the target, what does he get from his **best alternative** action?", "gap = u_other(best alternative) − u_other(target)"),
        ("**Promise a transfer T** paid only if he plays his target action — bigger than the gap (integer: gap + 1).", "T > gap"),
        ("**Rewrite the matrix**: add T to his payoffs in the cells where he plays the target action; subtract T from yours.", "u_other + T ,  u_you − T"),
        ("**Check it's the only NE**: his target action should now beat his other actions (ideally in every column), and your target action should be your best reply to it.", "check every other cell: someone wants to deviate"),
        ("Total surplus doesn't change — a transfer only moves money between the two.", "W = (u_1 + T) + (u_2 − T) = u_1 + u_2")],
 traps=["The transfer must be **conditional** on his action (\"if you play Out, I pay you T\") — otherwise it changes nothing.",
        "Pay **just** above the gap: more is wasted money for you."],
 examples=[("Regular 2024/25 · Q3 C", R24M,
   [L("target = max W and best for Cecilia", "(Stay out, High): W = 200, Cecilia gets 200 (her maximum)"),
    L("gap = u_Robin(best alternative vs High) − u_Robin(Stay out)", "50 − 0 = 50"),
    L("T > gap", "Cecilia promises T = 51 if Robin stays out"),
    L("new Stay-out row: (0 + 51, 200 − 51) and (0 + 51, 20 − 51)", "(51, 149) and (51, −31)"),
    L("Robin: Stay out vs High/Low in every column", "vs High: 51 > 50, 5 ;  vs Low: 51 > 20 → Stay out always best"),
    L("Cecilia's best reply to Stay out", "High: 149 > −31 → unique NE (Stay out, High)"),
    L("W = 51 + 149", "= 200 (the maximum)")], "Promise 51 if Robin stays out → (Stay out, High) is the only NE, W = 200, Cecilia keeps 149")],
 next=[("Total-surplus payoffs", "g-surplus"), ("A cost on yourself", "g-commit")])
N["g-transfer"]["write"] = """**Find a promise that makes one NE that maximises Cecilia's payoff and the total surplus, and show the new matrix.**

1. The cell with the highest total surplus is (Stay out, High) = 0 + 200 = 200, and it also gives Cecilia her highest payoff (200). So this is the target.
2. When Cecilia plays High, Robin's best alternative to Stay out is High with 50, while Stay out gives 0. The gap is 50.
3. Cecilia promises Robin a transfer of **51 if he stays out** (more than the gap of 50).
4. New matrix (only the Stay-out row changes: Robin + 51, Cecilia − 51):

| | High | Low |
|---|---|---|
| High | 50, 50 | 20, 5 |
| Low | 5, 20 | 20, 20 |
| Stay out | 51, 149 | 51, −31 |

5. Now Stay out is Robin's best action against both High (51 > 50) and Low (51 > 20). Given Stay out, Cecilia plays High (149 > −31). So **(Stay out, High) is the only NE**.
6. Total surplus is still 51 + 149 = 200, the maximum, because the transfer only moves money.

**Answer:** Cecilia promises 51 if Robin stays out. The unique NE is (Stay out, High), with payoffs (51, 149) and total surplus 200."""

recipe("g-commit", "Game theory", "A player puts a cost on herself (commitment)", short="Cost on yourself",
 spot=["\"she can impose on herself a cost C on her action …\"", "\"make it so costly that she never chooses …\"", "\"minimum (integer) cost\"", "\"both do the same\" (a war / race)"],
 goal="The smallest C, the new matrix and the NE — and what happens when both commit.",
 steps=[("**Goal**: make your unwanted action **strictly worse** than your other action **in every case**, so the other player knows you'll never play it.", "u_you(bad, b) − C < u_you(good, b) for every action b of the other player"),
        ("For each action b of the other player, compute the gap between your bad and good action.", "gap_b = u_you(bad, b) − u_you(good, b)"),
        ("C must beat the **largest** gap (strictly). Integer: the next whole number.", "C > max_b gap_b  →  C_min = max gap + 1"),
        ("**New matrix**: subtract C from all your payoffs of that action. The other player now best-responds to your committed action.", "u_you(bad, ·) − C"),
        ("**Both commit**: both 'bad' actions become dominated, so both play their other action — this can be the **worst** cell for both (a war). Raising C further changes nothing: the dominated action is never played anyway.")],
 traps=["Check the **strict** inequality: with C exactly equal to the largest gap you get a tie, and a second NE can survive.",
        "The cost only works if it's **credible** (the other player believes it) — that's the whole point of committing."],
 examples=[("Regular 2023/24 · Q3 B", R23M,
   [L("gap_b = u_Carla(Dishes, b) − u_Carla(No, b)", "Rita Dishes: 5 − 10 = −5 ;  Rita No: 0 − (−10) = 10"),
    L("C > max gap", "C > 10 → C_min = 11 (with 10: −10 vs −10 is a tie)"),
    L("new Carla payoffs on Dishes: −11", "(Dishes, Dishes) = (5, −6) ;  (No, Dishes) = (10, −11)"),
    L("Carla: No dishes always better", "10 > −6 and −10 > −11 → Carla never does dishes"),
    L("Rita's best reply to No dishes", "Dishes 0 > No −10 → Rita does the dishes")], "C = 11 → unique NE (Dishes, No dishes) = (0, 10)"),
  ("Regular 2023/24 · Q3 C (both commit: dish war)", "Rita also imposes C = 11 on her own Dishes action.",
   [L("new matrix", "(D, D) = (−6, −6) · (D, N) = (−11, 10) · (N, D) = (10, −11) · (N, N) = (−10, −10)"),
    L("Rita: No dishes always better", "10 > −6 and −10 > −11 ;  Carla the same"),
    L("NE", "(No dishes, No dishes) = (−10, −10)"),
    L("bigger C?", "No dishes is already dominant → same NE, nothing changes")], "Dish war: unique NE (No, No) = (−10, −10), the worst cell for both")],
 next=[("Total-surplus payoffs", "g-surplus"), ("A promised transfer", "g-transfer")])
N["g-commit"]["write"] = """**Find the minimum cost C, the new game and its NE.**

1. Carla wants Rita to do the dishes, so she must make Dishes strictly worse for herself than No dishes, **whatever Rita does**.
2. If Rita does the dishes: Carla gets 5 from Dishes and 10 from No dishes, so any C ≥ 0 works.
3. If Rita does not: Carla gets 0 from Dishes and −10 from No dishes, so she needs 0 − C < −10, i.e. **C > 10**. With C = 10 she is indifferent (a tie), so the minimum integer is **C = 11**.
4. New game:

| | Dishes | No dishes |
|---|---|---|
| Dishes | 5, −6 | 0, 10 |
| No dishes | 10, −11 | −10, −10 |

5. No dishes is now strictly dominant for Carla (10 > −6 and −10 > −11). Rita knows this, and her best reply to No dishes is Dishes (0 > −10).

**Answer:** C = 11. The unique NE is (Rita: Dishes, Carla: No dishes) with payoffs (0, 10). If Rita does the same, both end up in (No dishes, No dishes) = (−10, −10), the worst outcome for both, and a higher C changes nothing."""

# "Change the game" becomes a menu of the 3 types
N.pop("g-change", None)
choice("g-change", "Change the game: which kind of change?", short="Change the game", help=
"Three ways the exam changes a game. In all of them you **rewrite the matrix** and **find the NE again**.", options=[
 ("Payoffs become the total surplus", "\"The government makes each payoff equal to the sum of both payoffs\" — is its favourite cell the only NE?", "g-surplus"),
 ("A promised transfer (side payment)", "\"She can commit to transfer a sum to him if he plays …\" — find the promise that gives one NE.", "g-transfer"),
 ("A cost on yourself (commitment)", "\"She can impose a cost C on her own action\" — the minimum C, and what happens if both do it.", "g-commit"),
])


# ============================================================ GIFFEN GOODS (own page)
recipe("cc-giffen", "Consumer choice", "Giffen goods: when demand slopes up", short="Giffen goods",
 spot=["\"Giffen good\"", "\"the price rises and people buy MORE\"", "\"can demand slope upwards?\""],
 goal="What a Giffen good is, why it happens (income vs substitution effect), the conditions and an example.",
 steps=[("**Definition**: a good where a **price rise increases** the quantity bought → the demand curve slopes **up** (breaks the law of demand).", "p ↑ → x ↑"),
        ("Split the price rise into two effects. The **substitution effect** always lowers x (it's relatively dearer).", "SE < 0  (for a price rise)"),
        ("For an **inferior** good the **income effect** goes the other way: being poorer makes you buy **more** of it.", "inferior: IE > 0"),
        ("**Giffen** = the income effect is **bigger** than the substitution effect, so the total is positive.", "total = SE + IE > 0  ⇔  IE > |SE|"),
        ("**Three conditions** (why it's rare): (1) strongly **inferior**, (2) a **large share** of the budget, (3) **few substitutes**."),
        ("**Examples**: rice for poor households in China (Jensen & Miller 2008); potatoes in Ireland in the 1840s (contested).")],
 traps=["Every Giffen good is inferior, but most inferior goods are **not** Giffen — their demand still slopes down.",
        "A demand **shift** (e.g. income rises) that raises both price and quantity is not a Giffen good — Giffen is about a movement **along** demand."],
 next=[("Normal, inferior or Giffen? (classify)", "cc-goodtype"), ("Income & substitution with numbers", "cc-slutsky")])
N["cc-giffen"]["write"] = """1. A **Giffen good** is a good whose quantity demanded **rises when its price rises**, so its demand curve slopes upward. It breaks the law of demand.
2. A price rise has two effects. The **substitution effect** always lowers the quantity, because the good is now relatively more expensive.
3. The **income effect** comes from being poorer. For an **inferior** good, being poorer makes you buy **more** of it.
4. If this income effect is **larger** than the substitution effect, the total effect is an increase in quantity: that is a Giffen good.
5. This needs three things: the good is strongly **inferior**, it takes a **large share of the budget**, and it has **few substitutes**. That is why Giffen goods are very rare.
6. **Example:** when rice became more expensive for poor households in China, they could no longer afford meat and bought **more** rice to fill up (Jensen & Miller, 2008)."""
add_ex("cc-giffen", "Possible exam twist (practice)", "Poor households spend 70% of their budget on rice and the rest on meat. The rice price rises and they buy more rice. Explain.",
 [], "Rice is a **Giffen good** here. The price rise makes households much poorer because rice is a big share of their budget. Being poorer, they cut the expensive good (meat) and buy **more** of the cheap staple (rice) to get enough calories. This **income effect** (more rice) is bigger than the **substitution effect** (less rice), so total rice demand rises.")
add_ex("cc-giffen", "Possible exam twist (practice)", "Is every inferior good a Giffen good?",
 [], "**No.** For an inferior good the income effect works against the substitution effect, but usually it is **smaller**, so demand still falls when the price rises (just by less). Only when the income effect is **bigger** — strongly inferior, large budget share, few substitutes — is the good Giffen.")
N["cc-effects"]["options"].append(dict(label="Giffen goods (demand slopes up)", cue="Price up → quantity up: inferior good with an income effect bigger than the substitution effect.", to="cc-giffen"))
N["cc-words"]["options"].append(dict(label="Giffen goods", cue="Definition, why it happens, the 3 conditions, rice in China.", to="cc-giffen"))


# ============================================================ CLASS GAMES: same 5-part explanation everywhere
def five(rid, rules, theory, data, why, learn, extra=()):
    N[rid]["steps"] = [dict(t="**How the game works**: " + rules[0], m=list(rules[1:])),
                       dict(t="**What theory predicts** (selfish, rational players): " + theory[0], m=list(theory[1:])),
                       dict(t="**What actually happens**: " + data[0], m=list(data[1:])),
                       dict(t="**Why**: " + why[0], m=list(why[1:])),
                       dict(t="**What we learn**: " + learn[0], m=list(learn[1:]))] + [dict(t=x, m=[]) for x in extra]

five("d-ultimatum",
 ("A **proposer** splits a pot (e.g. 100 dkk) and offers part of it to a **receiver**. The receiver **accepts** (both get the split) or **rejects** (both get 0).",),
 ("the receiver accepts **any** offer above 0 (something beats nothing), so the proposer offers the **smallest possible amount** (1 dkk) and it is accepted.", "NE: offer 1, accept"),
 ("offers are usually **40–50%** (the most common offer is 50), and **low offers are often rejected** (class data: average offer ≈ 36, about half of offers rejected, rejected offers ≈ 28 on average).",),
 ("**social preferences** — receivers care about **fairness** (inequity aversion) and are willing to pay to **punish** an unfair proposer (reciprocity). Proposers expect this and offer more; some are also altruistic.",),
 ("people are not purely selfish; models can add fairness to utility. The selfish prediction gets the **direction** right but not the numbers.",),
 ["**Twists seen on exams**: a computer sometimes sends 0 (receivers punish less → lower offers) · the receiver can send a message (cheap talk, NE unchanged) · roles from an ability test (entitlement → lower offers accepted)."])

five("d-public",
 ("Groups of 4, each gets 10 dkk. Each player puts 0–10 in a **group pot**. Every 1 dkk in the pot pays **0.5 to every member** (so 1 dkk becomes 2 dkk for the group). Usually played several rounds.", "your payoff = 10 − c_you + 0.5·(c_1 + c_2 + c_3 + c_4)"),
 ("each 1 dkk you put in costs you 1 and returns only 0.5 to you, so **contribute 0** in every round (free-ride). With a known last round this holds in every round.", "NE: c = 0 for everyone  ·  social optimum: c = 10 for everyone"),
 ("people start around **half** their money and contributions **fall** over the rounds (class: the median group fell from ~47% to ~25%, the best group stayed ~85%, the worst fell to 0).",),
 ("many are **conditional cooperators** — they give if others give. When they see free-riders, they cut back, so cooperation unravels.",),
 ("individual incentives (free-riding) clash with what is best for the group. Fixes: punishment, communication, rewards, smaller groups, thresholds — each with a counterargument.",))

five("d-pit",
 ("Each student is a **buyer** (with a secret max willingness to pay) or a **seller** (with a secret minimum price). Everyone can make offers to buy and sell freely; a deal happens when a buyer and a seller agree on a price.",),
 ("trades happen at the **competitive equilibrium** where demand = supply (here ≈ 0.98, 40 units).", "P_D(Q) = P_S(Q) → p* ≈ 0.98, Q* ≈ 40"),
 ("early trades are spread out (some sellers sell too cheap), but over time prices **converge** very close to the predicted equilibrium.",),
 ("competition: sellers learn they can ask more, buyers learn that very low bids fail. Nobody needs to know the equilibrium — the \"**invisible hand**\".",),
 ("competitive markets reach an efficient result without a planner; both sides earn surplus; people whose value is on the wrong side of p* don't trade. Imperfections (information gaps, externalities, transaction costs) can break this.",))

five("d-entry",
 ("Students are cab drivers. Each round you decide whether to **enter** the market. Your profit depends on how many others enter (more drivers → fewer customers each). You only know your own costs.",),
 ("drivers enter until profit is **zero**: the long-run number of drivers (here **6**).", "enter while π > 0 → n* = 6"),
 ("the average number of entrants was close to 6 but **consistently above** → too many drivers → **losses** on average. Once in, most chose their hours (variable costs) optimally.",),
 ("nobody knows how many others will enter, and people tend to be **over-optimistic** about their own chances.",),
 ("free entry pushes the market toward zero profit; losses lead to exit, profits to entry, so the number of firms swings **around** the long-run level.",))

five("g-repeated",
 ("Two players play a **prisoner's dilemma** several times (e.g. 4 or 7 rounds) with the same partner. Each round both choose Cooperate or Defect.",),
 ("with a **known** last round, both defect in the last round (no future to protect); then the round before is like the last one… so they **defect in every round** (backward induction).", "known end → (Defect, Defect) every round"),
 ("people often **cooperate in the early rounds** and defect more as the end gets close.",),
 ("people use **conditional strategies** (\"I cooperate if you do\"), care about fairness and reputation, and don't reason backward many steps.",),
 ("with **no known end**, cooperation **can** be an equilibrium (tit-for-tat). Communication, punishment and reputation raise cooperation.",))

five("d-demandexp",
 ("Each student said whether they would buy candy at each price (and whether they were hungry, and liked sweet or salty). Counting buyers at each price gives a **demand curve**.",),
 ("demand **slopes down** (law of demand); groups with a higher willingness to pay have a higher curve.",),
 ("about 50 students would buy at 20 kr, only 2 at 70 kr. Hungry students had a higher willingness to pay; sweet demand started higher than salty, then became similar.",),
 ("scarcity and diminishing marginal utility; **tastes and hunger** shift demand.",),
 ("linear demand is a good approximation; elasticity differs **across groups**, which matters for taxes and price discrimination.",))

# ---- the dictator game (own page)
recipe("d-dictator", "Explain in words", "Dictator game", short="Dictator game", spot=["\"dictator game\"", "one player splits money and the other **cannot** reject"],
 goal="Theory vs data, why people give, and how it differs from the ultimatum game.", steps=[])
five("d-dictator",
 ("A **dictator** splits a pot (e.g. 100 dkk) between herself and a **receiver**. The receiver **cannot** do anything — the split just happens.",),
 ("a selfish dictator keeps **everything** and gives 0.", "NE: give 0"),
 ("many dictators still **give something** — on average around 20–30%; many give 0, some give half.",),
 ("**altruism / fairness**, \"**warm glow**\" (feeling good about giving — like the warm-glow model of charity in Lecture 1), and **social image** (not wanting to look greedy, even to the experimenter).",),
 ("giving is **lower than offers in the ultimatum game** — so part of ultimatum offers is **strategic** (fear of rejection), and part is real kindness.",))
N["d-dictator"]["note"] = "Not in the lectures, Butera's notes or past exams — included in case it was played in class or comes up as a variation of the ultimatum game."
N["d-dictator"]["write"] = """1. In the dictator game one player (the dictator) decides how to split a sum of money, and the receiver cannot reject.
2. **Theory** (selfish players): the dictator keeps everything and gives **0**.
3. **Data**: many dictators give a positive amount, on average around **20–30%** of the pot, so the selfish prediction is **disconfirmed**.
4. **Why**: people have **other-regarding preferences** — altruism, fairness and a \"warm glow\" from giving — and care about how they look to others.
5. **Compared with the ultimatum game**, offers are **lower**, because there is no risk of rejection. This shows that part of the generosity in the ultimatum game is **strategic** (fear of rejection), while part is genuine altruism."""
add_ex("d-dictator", "Possible exam twist (practice)", "The game is made fully anonymous: not even the experimenter can see who gave what. What happens to giving?",
 [], "Giving **falls**: part of the giving was driven by **social image** (not wanting to look greedy). When nobody can see you, that motive disappears, so only pure altruism remains. The selfish prediction (give 0) is still not fully reached.")
add_ex("d-dictator", "Possible exam twist (practice)", "The dictator first **earns** the money in a quiz. What happens to giving?",
 [], "Giving **falls**: people feel **entitled** to money they earned. (If instead the **receiver** earned the money, dictators give more.) Theory is unchanged: give 0.")
add_ex("d-dictator", "Possible exam twist (practice)", "The dictator can also **take** up to 50 dkk from the receiver's own money. What happens?",
 [], "Many people who gave a little before now give **0** or even **take**: the option to take changes what feels \"normal\". It shows giving depends on the **choice set**, not only on fixed altruism.")
N["disc-exp"]["options"].insert(2, dict(label="Dictator game", cue="One player splits, the other can't reject. (Not in the slides — in case it was played in class.)", to="d-dictator"))
N["game-words"]["options"].insert(2, dict(label="Dictator game", cue="Theory (give 0) vs data (~20–30%); compared with the ultimatum game.", to="d-dictator"))
for o in N["d-ultimatum"]["next"] if N["d-ultimatum"].get("next") else []: pass
N["d-ultimatum"]["next"] = N["d-ultimatum"].get("next", []) + [dict(label="Dictator game (compare)", to="d-dictator")]


# ---- make the vaccine subsidy (R24 Q2B) findable from the externality pages
WHO = "**Decide the case by who CREATES the benefit/harm, not by who gets the subsidy or pays the tax.** Vaccines: citizens getting vaccinated create the benefit → consumption externality, even if the subsidy is paid to producers. Like taxes, it doesn't matter who receives the subsidy — the result is the same."
N["ext-pos-which"]["help"] = WHO
N["ext-neg-which"]["help"] = WHO.replace("benefit/harm", "harm").replace("Vaccines: citizens getting vaccinated create the benefit → consumption externality, even if the subsidy is paid to producers. ", "Sugary drinks: drinking them causes the harm → consumption externality, even if the tax is collected from producers. ")
N["ext-pos-which"]["options"].insert(2, dict(label="Exam: a subsidy is paid to producers (vaccines)", cue="Regular 2024/25 Q2 B: \"subsidy s = 60 to vaccine producers\" — new Q, both prices, cost to the government.", to="sd-subsidy"))
for rid in ("ext-pos-cons", "ext-pos-prod"):
    N[rid]["traps"].insert(0, "Who **receives** the subsidy (buyers or producers) doesn't change Q or the prices — only who **creates** the benefit decides which curve shifts.")
    N[rid]["next"] = N[rid].get("next", []) + [dict(label="A subsidy paid to producers (vaccines, Q2 B)", to="sd-subsidy"), dict(label="Was the subsidy too high? (vaccines, Q2 C)", to="ext-pos")]
for rid in ("ext-neg-cons", "ext-neg-prod"):
    N[rid]["traps"].insert(0, "Who **pays** the tax (buyers or producers) doesn't change Q or the prices — only who **causes** the harm decides which curve shifts.")
N["sd-subsidy"]["spot"].append("A subsidy meant to fix a **positive externality** (e.g. vaccines) — it can be paid to producers or consumers")
N["sd-subsidy"]["next"] = N["sd-subsidy"].get("next", []) + [dict(label="Was the subsidy too high? (optimal subsidy = MB_E)", to="ext-pos")]


# ---- the vaccine exam questions as examples ON the positive-consumption page
VAC = "Vaccines: inverse demand p = 200 − 2Q, inverse supply p = 2Q."
N["ext-pos-cons"]["examples"].insert(0, dict(src="Regular 2024/25 · Q2 B (subsidy paid to producers)",
  q=VAC + " The government gives a subsidy s = 60 per vaccine **to producers**. New Q, price consumers pay, price producers pocket, cost?\n\n*(Our note: the benefit comes from citizens getting vaccinated → a consumption externality, even though producers get the subsidy.)*",
  lines=[L("P_D(Q) = P_S(Q) − s", "200 − 2Q = 2Q − 60 → 4Q = 260 → Q = 65"),
         L("p_b = P_D(Q*) ,  p_s = p_b + s", "consumers pay 200 − 2·65 = 70 ;  producers get 70 + 60 = 130"),
         L("cost = s·Q", "60 · 65 = 3,900")],
  ans="Q = 65, consumers pay 70, producers pocket 130, the subsidy costs 3,900. (Paying it to consumers instead would give the same Q and prices.)"))
N["ext-pos-cons"]["examples"].insert(1, dict(src="Regular 2024/25 · Q2 C (was the subsidy too high?)",
  q=VAC + " The true external benefit is MB_E = 40 per vaccine. Social optimum? Was s = 60 too high? How much would the government save with the optimal subsidy?",
  lines=[L("p = P_D(Q) + MB_E", "p = 200 − 2Q + 40 = 240 − 2Q"),
         L("240 − 2Q = 2Q", "4Q = 240 → Q_social = 60, p = 120"),
         L("Q with s = 60 vs Q_social", "65 > 60 → the subsidy was too high"),
         L("s* = MB_E ;  cost = s*·Q_social", "s* = 40 → cost 40 · 60 = 2,400"),
         L("saving = 3,900 − 2,400", "1,500")],
  ans="Social optimum Q = 60 (p = 120). The subsidy of 60 was too high (Q = 65); the optimal subsidy is 40, costing 2,400 — 1,500 less."))


# ---- crystal-clear "consumption vs production" test on both externality menus
def ext_help(kind):  # kind = "benefit" or "harm"
    ex_c = "vaccines, education" if kind == "benefit" else "smoking, sugary drinks, flights"
    ex_p = "research others can use, bees pollinating the neighbour's fields" if kind == "benefit" else "factory pollution, noise from a plant"
    fix = "subsidy" if kind == "benefit" else "tax"
    return f"""**Same thing, different words:** producer = supplier = firm = seller (the **supply** side). Consumer = buyer = citizen = user (the **demand** side).

**The test:** does the {kind} happen when the good is **used** or when it is **made**?

| | Consumption (buyers) | Production (producers) |
|---|---|---|
| When does it happen? | when someone **uses / consumes** the good | when a firm **makes / produces** the good |
| Words in the question | "consuming", "each unit consumed", "citizens / consumers don't take it into account", "getting vaccinated", "smoking", "drinking" | "producing", "each unit produced", "firms / producers don't take it into account", "factory", "pollution from production" |
| Which curve you move | **demand** | **supply** |
| Examples | {ex_c} | {ex_p} |

**Don't decide by who gets the {fix}** — that can be either side and gives the same result.

**Mixed wording?** (e.g. "sugar **consumption** harms … each unit **produced** causes 480 of damage") — relax: the **socially best Q is the same** whichever curve you shift. Only the price you read off differs (shift demand → you get the price sellers receive; shift supply → the price buyers pay)."""
N["ext-pos-which"]["help"] = ext_help("benefit")
N["ext-neg-which"]["help"] = ext_help("harm")
for o in N["ext-pos-which"]["options"]:
    if o["to"] == "ext-pos-cons": o["cue"] = "The benefit happens when the good is **used**: \"getting vaccinated\", \"consumers don't take into account\" → shift **demand up**."
    if o["to"] == "ext-pos-prod": o["cue"] = "The benefit happens when the good is **made**: \"each unit produced\", \"firms don't take into account\" → shift **supply down**."
for o in N["ext-neg-which"]["options"]:
    if o["to"] == "ext-neg-cons": o["cue"] = "The harm happens when the good is **used**: \"consumption\", \"smoking\", \"flying\" → shift **demand down**."
    if o["to"] == "ext-neg-prod": o["cue"] = "The harm happens when the good is **made**: \"production\", \"factory\", \"each unit produced\" → shift **supply up**."


# ---- which way round? p_b = p_s + t vs p_s = p_b + s
WAY = "**Which way round?** Ask who ends up with more money. **Tax**: the government takes money out → the **buyer pays more** than the seller keeps → **p_b = p_s + t**. **Subsidy**: the government adds money → the **seller gets more** than the buyer pays → **p_s = p_b + s**. Trick: the **bigger** price stands alone on the left."
N["sd-tax"]["traps"].insert(0, WAY)
N["sd-subsidy"]["traps"].insert(0, WAY)
N["sd-tax"]["steps"][0]["m"] = N["sd-tax"]["steps"][0]["m"] + ["tax: buyer pays more → p_b > p_s  (check: candies 26 = 18 + 8)"]
N["sd-subsidy"]["steps"][0]["m"] = N["sd-subsidy"]["steps"][0]["m"] + ["subsidy: seller gets more → p_s > p_b  (check: vaccines 130 = 70 + 60)"]
for rid in ("ext-pos-cons", "ext-pos-prod", "ext-neg-cons", "ext-neg-prod", "mono-subsidy", "sd-advalorem"):
    if rid in N: N[rid]["traps"].append(WAY)


# ============================================================ TOOL: reading the notation (P_D(Q), TC(q*) …)
tool("tb-notation", "Reading the symbols: P_D(Q), Q_D(p), TC(q*), U(x, y)", "Reading the symbols",
 ["P_D(Q), P_S(Q), Q_D(p), TC(q), MR(Q), U(x, y) in the steps"],
 [("**f(…)** means: take formula f and put what's in the brackets into it.", "P_D(Q) = the demand curve as p = …   ·   P_S(Q) = supply as p = …", "Q_D(p) = demand as Q = …   ·   TC(q) = total cost   ·   MR(Q) = marginal revenue"),
  ("**Plain letter inside** (Q, q, p, x) = still unknown → keep the formula and **solve**.", "P_D(Q) = P_S(Q)  →  200 − 2Q = 2Q  →  Q = 50"),
  ("**Letter with a mark** (Q*, Q_c, q_LR, p̄, p_LR …) = a number you already found → **put it in**.", "P* = P_D(Q*) with Q* = 65  →  200 − 2·65 = 70"),
  ("**A number inside** → put it in straight away.", "TC = q² + 4q + 16  →  TC(3) = 9 + 12 + 16 = 37"),
  ("**Value given in the question** (\"the price is 10\") → that's known too; the solver writes it as p̂ (a hat) — put it in.", "Q_D(p̂) with p̂ = 10:  Q = 40 − 10 = 30"),
  ("**Summary**: same letter on **both** sides of the = → solve for it. Letter with *, _c, _LR, ¯ or ^ → put the number in.", "P_D(Q) = P_S(Q) → solve   ·   P_D(Q*) → plug in"),
  ("Two letters: U(x, y) → put in both.", "U = x^{0.5}·y^{0.5}  →  U(4, 9) = 2·3 = 6")],
 [("Monopoly (Rural, 2025/26)", "Demand p = 22 − 2Q, so P_D(Q) = 22 − 2Q. MR = MC gave Q* = 2. Find P* = P_D(Q*).",
   [L("P_D(Q*)", "22 − 2·2 = 18")], "P* = 18")],
 traps=["P_D(Q) is **not** \"P times D times Q\" — it's the demand formula evaluated at Q.",
        "Subscripts are labels, not numbers: P_D = demand price, P_S = supply price, Q_c = competitive quantity."])
N["tools"]["options"].insert(0, dict(label="Reading the symbols (P_D(Q), TC(q*) …)", cue="What f(…) means, and when to put a number in vs keep the formula and solve.", to="tb-notation"))
_NOTQ = "Not sure what P_D(Q), Q_D(p) or TC(q*) means?"
for k, n in N.items():
    if n["type"] != "recipe" or n.get("tag") in ("Basic tools", "Definitions", "Explain in words"): continue
    for st in n["steps"]:
        if any(_re2.search(r"\b(P_D|P_S|Q_D|Q_S|TC|MR|MC|AC|U)\(", x) for x in st["m"]):
            st.setdefault("tools", []).append(dict(to="tb-notation", q=_NOTQ)); break


# ---- externality graphs
CAP = {"D": "demand", "S": "supply"}
for rid, f, cap in [
 ("ext-neg-cons", "ext-neg-cons.png", "Buyers ignore the harm → too much is traded (35 instead of 30). Counting the harm moves demand down by 20; the red triangle is the deadweight loss."),
 ("ext-neg-prod", "ext-neg-prod.png", "Producers ignore the harm → too much is produced (35 instead of 30). Counting the harm moves supply up by 20; the red triangle is the deadweight loss."),
 ("ext-pos-cons", "ext-pos-cons.png", "Buyers ignore the benefit to others → too little is traded (35 instead of 40). Counting the benefit moves demand up by 20; the red triangle is the deadweight loss."),
 ("ext-pos-prod", "ext-pos-prod.png", "Producers ignore the benefit to others → too little is produced (35 instead of 40). Counting the benefit moves supply down by 20; the red triangle is the deadweight loss."),
]:
    N[rid]["figBefore"] = f; N[rid]["figBeforeCaption"] = cap
N["ext-pos-cons"]["fig"] = "ext-pos-vaccines.png"; N["ext-pos-cons"]["figCaption"] = "The vaccine exam: market Q = 50, social optimum Q = 60; the subsidy of 60 pushes Q to 65 — too much."
N["ext-pos"]["fig"] = "ext-pos-vaccines.png"; N["ext-pos"]["figCaption"] = "Market Q = 50, social optimum Q = 60 (demand + 40); the subsidy of 60 gives Q = 65 — too much."
N["ext-neg-cons"]["fig"] = "ext-neg-sugar.png"; N["ext-neg-cons"]["figCaption"] = "The sugary-drinks exam: market Q = 200, social optimum Q = 120 (demand − 480)."
N["ext-neg"]["fig"] = "ext-neg-sugar.png"; N["ext-neg"]["figCaption"] = "Market Q = 200, social optimum Q = 120. A tax of 480 (or the monopoly) brings Q down to 120."


# ---- say where MB_E comes from and WHY the optimal subsidy = MB_E (vaccine Q2 C)
def _vax_fix(ex):
    L0 = L("MB_E is given in the question", "\"the marginal externality benefit … is actually MB_E = 40\" → the benefit to OTHER people per vaccine")
    idx = next(i for i, l in enumerate(ex["lines"]) if isinstance(l, dict) and l["s"].startswith("s* = MB_E"))
    why = L("why s* = MB_E: a subsidy s works like adding s to demand → to reach the social optimum, add exactly MB_E",
            "check with s = 40:  200 − 2Q = 2Q − 40 → 4Q = 240 → Q = 60 = Q_social ✓")
    ex["lines"] = [L0] + ex["lines"][:idx] + [why] + ex["lines"][idx:]
for rid in ("ext-pos-cons", "ext-pos"):
    for ex in N[rid]["examples"]:
        if "MB_E = 40" in ex["q"] or ex["src"].startswith("Regular 2024/25 · Q2 C"):
            if any(isinstance(l, dict) and l["s"].startswith("s* = MB_E") for l in ex["lines"]): _vax_fix(ex)
add_step("ext-pos", "**Why s* = MB_E**: a subsidy of s per unit moves the market exactly like adding s to demand. The social optimum adds MB_E to demand — so the subsidy that hits it is s = MB_E.", "P_D(Q) = P_S(Q) − s  with s = MB_E  ⇔  P_D(Q) + MB_E = P_S(Q)")
for rid in ("ext-pos-cons", "ext-pos-prod"):
    N[rid]["steps"][4]["m"] = N[rid]["steps"][4]["m"] + ["why: a subsidy s shifts the market like adding s to the curve → s = MB_E lands exactly on Q_social"]
for rid in ("ext-neg-cons", "ext-neg-prod"):
    N[rid]["steps"][4]["m"] = N[rid]["steps"][4]["m"] + ["why: a tax t shifts the market like subtracting t from the curve → t = MC_E lands exactly on Q_social"]


for ex in N["ext-pos"]["examples"]:
    if ex["src"].startswith("Regular 2024/25 · Q2 C") and not any(isinstance(l, dict) and l["s"].startswith("MB_E is given") for l in ex["lines"]):
        ex["lines"].insert(0, L("MB_E is given in the question", "\"the marginal externality benefit … is actually MB_E = 40\" → the benefit to OTHER people per vaccine"))
        ex["lines"].insert(2, L("why s* = MB_E: a subsidy s works like adding s to demand → to reach the social optimum, add exactly MB_E",
                                "check with s = 40:  200 − 2Q = 2Q − 40 → 4Q = 240 → Q = 60 = Q_social ✓"))


# ============================================================ COMPETITION ↔ MONOPOLY (switch between the two)
recipe("mono-vs-comp", "Monopoly", "Competition ↔ monopoly: switch between the two", short="Competition ↔ monopoly",
 spot=["\"transform this competitive market into a monopoly\"", "\"if the market were perfectly competitive instead\"", "\"compare with the competitive outcome\"", "\"if the monopolist behaved like a competitive market\""],
 goal="Q and p under both market types, and how they compare.",
 steps=[("**Key idea**: same costs, different rule. The competitive **supply curve is the monopolist's MC curve** (each firm supplies where p = MC).", "supply (competition)  =  MC (monopoly)"),
        ("**Competition**: demand meets supply (= MC). Price = MC.", "P_D(Q) = MC(Q) → Q_c ,  p_c = P_D(Q_c)"),
        ("**Monopoly**: the same MC, but MR = MC. Price read from demand.", "MR(Q) = MC(Q) → Q_m ,  p_m = P_D(Q_m)"),
        ("**Competition → monopoly** (you're given supply): use the inverse supply as MC, build MR from demand, set MR = MC.", "MC(Q) = P_S(Q)"),
        ("**Monopoly → competition** (you're given the monopolist's TC): MC = dTC/dQ is the supply curve; set demand = MC.", "MC = dTC/dQ → P_D(Q) = MC(Q)"),
        ("**Compare**: the monopoly sells **less** at a **higher** price; CS falls, PS rises, and the lost trades are the DWL.", "Q_m < Q_c ,  p_m > p_c ,  DWL = area between demand and MC from Q_m to Q_c")],
 traps=["**Many identical firms** with a U-shaped AC (e.g. TC = 3q² + q + 12): the competitive outcome is the **long-run** one — p = min AC with many firms — not one firm setting p = MC.",
        "Don't use MR in the competitive case: a price taker's MR is just p."],
 examples=[("Regular 2024/25 · Q2 D (competition → monopoly)", "Sugary drinks: demand p = 1200 − 4Q, competitive supply p = 2Q. Turn the market into a monopoly with MC = 2Q.",
   [L("P_D(Q) = P_S(Q)", "1200 − 4Q = 2Q → Q_c = 200, p_c = 400"),
    L("MR = a − 2b·Q ,  MC = P_S(Q)", "MR = 1200 − 8Q ,  MC = 2Q"),
    L("MR(Q) = MC(Q)", "1200 − 8Q = 2Q → Q_m = 120"),
    L("p_m = P_D(Q_m)", "1200 − 4·120 = 720")], "Competition Q = 200, p = 400; monopoly Q = 120, p = 720"),
  ("Retake 2024/25 · Q1 C (monopoly → competition)", "Starfly: p = 100 − Q, TC = 10Q (MC = 10).",
   [L("MR(Q) = MC", "100 − 2Q = 10 → Q_m = 45, p_m = 55"),
    L("P_D(Q) = MC", "100 − Q = 10 → Q_c = 90, p_c = 10"),
    L("DWL = ½·(p_m − MC)·(Q_c − Q_m)", "½·45·45 = 1012.5")], "Monopoly (45, 55) vs competition (90, 10), DWL 1012.5"),
  ("Retake 2020/21 · Q1 (many firms vs one monopolist)", "Each firm: TC = 3q² + q + 12. Market demand Q = 121 − p.",
   [L("competition, long run: dAC/dq = 0", "AC = 3q + 1 + 12/q → 3 = 12/q² → q = 2, p = AC(2) = 13"),
    L("Q = Q_D(p_LR) ,  n = Q/q", "Q = 121 − 13 = 108 → 54 firms"),
    L("monopoly with this TC: MR = MC", "p = 121 − Q → MR = 121 − 2Q ;  MC = 6Q + 1 → 121 − 2Q = 6Q + 1 → Q = 15"),
    L("p_m = P_D(Q_m)", "121 − 15 = 106")], "Competition: Q = 108 at p = 13 (54 firms). Monopoly: Q = 15 at p = 106")],
 fig="l10-monopoly.png", figCaption="Competition sells Qc at p = MC; the monopoly sells Qm < Qc at a higher price; the triangle between them is the DWL.")
N["mono-vs-comp"]["write"] = """**Compare the competitive outcome with the monopoly outcome.**

1. In a competitive market firms supply where price = marginal cost, so the supply curve is the MC curve: MC = 2Q.
2. Competition: demand = supply, 1200 − 4Q = 2Q, so Q_c = 200 and p_c = 400.
3. A monopolist with the same MC sets MR = MC. With demand p = 1200 − 4Q, MR = 1200 − 8Q.
4. 1200 − 8Q = 2Q gives Q_m = 120, and the price from demand is p_m = 1200 − 4·120 = 720.
5. The monopoly sells less (120 < 200) at a higher price (720 > 400); consumer surplus falls and there is a deadweight loss.

**Answer:** Competition: Q = 200, p = 400. Monopoly: Q = 120, p = 720."""
N["mono-one"]["options"].insert(1, dict(label="Compare with perfect competition", cue="\"If the market were competitive\" / \"turn it into a monopoly\": same MC, p = MC vs MR = MC.", to="mono-vs-comp"))
N["pc"]["options"].append(dict(label="What if it were a monopoly?", cue="Turn the competitive market into a monopoly (or the other way round): supply = the monopolist's MC.", to="mono-vs-comp"))


# ============================================================ "AFTER" MATRICES: show the new matrix whenever an example changes it
def after(rid, src_start, table, label="New matrix (NE in bold)"):
    for ex in N[rid]["examples"]:
        if ex["src"].startswith(src_start): ex["after"] = table; ex["afterLabel"] = label; return
    raise KeyError((rid, src_start))
after("g-surplus", "Regular 2024/25 · Q3 B",
 "| | High | Low |\n|---|---|---|\n| High | 100, 100 | 25, 25 |\n| Low | 25, 25 | **40, 40** |\n| Stay out | **200, 200** | 20, 20 |",
 "New matrix: every payoff = total surplus (NE in bold — two of them)")
after("g-transfer", "Regular 2024/25 · Q3 C",
 "| | High | Low |\n|---|---|---|\n| High | 50, 50 | 20, 5 |\n| Low | 5, 20 | 20, 20 |\n| Stay out | **51, 149** | 51, −31 |",
 "New matrix: Stay-out row with the transfer of 51 (the only NE in bold)")
after("g-commit", "Regular 2023/24 · Q3 B",
 "| | Dishes | No dishes |\n|---|---|---|\n| Dishes | 5, −6 | **0, 10** |\n| No dishes | 10, −11 | −10, −10 |",
 "New matrix: Carla's Dishes payoffs minus C = 11 (the only NE in bold)")
after("g-commit", "Regular 2023/24 · Q3 C",
 "| | Dishes | No dishes |\n|---|---|---|\n| Dishes | −6, −6 | −11, 10 |\n| No dishes | 10, −11 | **−10, −10** |",
 "New matrix: both pay C = 11 for Dishes — the dish war (the only NE in bold)")
after("g-ide", "Regular 2025/26 · Q3 B",
 "| | B | C |\n|---|---|---|\n| X | 2, 4 | **3, 4** |\n| Y | **3, 4** | 2, 4 |",
 "What's left after crossing out D, Q, A, Z (the two NE in bold)")


# ============================================================ DERIVE the long-run (aggregate) supply curve
n = N["pc-lrsupply"]
n["title"] = "Derive the long-run (aggregate) market supply curve — and why one firm is a price taker"
n["short"] = "Long-run supply curve"
n["spot"] = ["\"derive the long-run (aggregate / market) supply curve\"", "\"what does the long-run supply curve look like?\"",
             "\"increasing / decreasing-cost industry\"", "\"why does a firm face a flat demand?\", \"residual demand elasticity\""]
n["goal"] = "The long-run supply curve as an equation (usually p = min AC, a flat line) and the number of firms."
n["steps"] = [
 dict(t="**Find min AC** of one firm: set dAC/dq = 0 (or MC = AC).", m=["AC = TC/q ,  dAC/dq = 0 → q* ,  min AC = AC(q*)"]),
 dict(t="**Long run, identical firms, free entry**: firms enter or leave until p = min AC. At any higher price new firms enter; at a lower price firms leave. So the long-run supply curve is **flat** at that price — for **any** Q.", m=["long-run supply:  p = min AC   (a horizontal line)"]),
 dict(t="**Quantity and number of firms** come from demand: put p = min AC into demand, then divide by one firm's q*.", m=["Q = Q_D(min AC) ,  n = Q / q*"]),
 dict(t="**Compare with the short run**: short-run market supply adds the firms' MC curves (n fixed), so it slopes up.", m=["short run:  Q_S(p) = n·q(p)  with q(p) from p = MC(q)"]),
 dict(t="**When it is NOT flat**: firms differ, entry is limited, or input prices rise as the industry grows (increasing-cost) → slopes **up**; input prices fall (decreasing-cost) → slopes **down**."),
 dict(t="**Why one firm is a price taker**: its own demand is far more elastic than the market's.", m=["ε_A = n·ε − (n − 1)·η"])]
n["examples"].insert(0, dict(src="Regular 2019/20 · Q1 C–D", q="Each firm: TC = Q³ − 4Q² + 5Q (no fixed cost). Market demand Q = 15 − P. Derive the long-run market supply.",
  lines=[L("AC = TC/q", "AC = Q² − 4Q + 5"),
         L("dAC/dq = 0 → q*", "2Q − 4 = 0 → q* = 2 ;  min AC = 4 − 8 + 5 = 1"),
         L("long-run supply:  p = min AC", "p = 1 for any quantity (flat line)"),
         L("Q = Q_D(min AC) ,  n = Q / q*", "Q = 15 − 1 = 14 → n = 14 / 2 = 7 firms ;  PS = 0")],
  ans="Long-run supply is the horizontal line p = 1. In equilibrium Q = 14, produced by 7 firms making q = 2 each."))
n["examples"].insert(1, dict(src="Lecture 7 (short run vs long run)", q="TC = 2q² + 50q + 50 (min AC = 70 at q = 5), 28 firms.",
  lines=[L("short run: p = MC → q(p) ,  Q_S = n·q(p)", "p = 4q + 50 → q = (p − 50)/4 → Q_S = 28·(p − 50)/4 = 7p − 350 (slopes up)"),
         L("long run: p = min AC", "p = 70 for any Q (flat)"),
         L("check at p = 70", "short-run Q_S = 7·70 − 350 = 140 = 28·5 ✓")],
  ans="Short-run supply Q_S = 7p − 350 (upward); long-run supply p = 70 (flat)."))
n["write"] = """**Derive the long-run market supply curve.**

1. Average cost of one firm: AC = TC/q = Q² − 4Q + 5.
2. Minimum AC: dAC/dq = 2Q − 4 = 0, so q* = 2 and min AC = 1.
3. In the long run firms enter while p > min AC and leave while p < min AC, so the price ends at p = min AC = 1 whatever the quantity. The long-run supply curve is the **horizontal line p = 1**.
4. With demand Q = 15 − P, the market quantity is Q = 14, produced by n = 14/2 = **7 firms**, each making zero profit.

**Answer:** Long-run supply: p = 1 (flat). Equilibrium Q = 14 with 7 firms."""
for o in N["pc-lrgroup"]["options"]:
    if o["to"] == "pc-lrsupply": o.update(label="Derive the long-run (aggregate) supply curve", cue="\"Derive the long-run supply curve\": p = min AC → a flat line; Q and the number of firms from demand. Also: why one firm is a price taker.")


# ============================================================ SHORT RUN → LONG RUN (the whole transition)
recipe("pc-srlr", "Perfect competition", "From short run to long run (the whole story)", short="Short run → long run",
 spot=["The question first gives a **short-run price**, then asks \"what happens in the long run?\"", "\"more or fewer firms in the long run?\"", "parts B → E walk you from short run to long run"],
 goal="Short run (q, profit, number of firms) → direction (entry or exit) → long run (price, q, number of firms) → comparison.",
 steps=[("**Short run** (n fixed, price given): each firm sets p = MC.", "p_SR = MC(q) → q_SR"),
        ("Short-run profit — and keep producing only if p ≥ min AVC.", "π_SR = p_SR·q_SR − TC(q_SR)"),
        ("Short-run number of firms from market demand.", "n_SR = Q_D(p_SR) / q_SR"),
        ("**Direction**: profit > 0 → firms **enter** (price falls). Profit < 0 → firms **leave** (price rises). Profit = 0 → nothing changes.", "π_SR > 0 → entry ,  π_SR < 0 → exit"),
        ("**Long run**: entry/exit stops when profit = 0, i.e. at the bottom of AC.", "dAC/dq = 0 → q_LR ,  p_LR = min AC"),
        ("Long-run quantity and number of firms.", "Q_LR = Q_D(p_LR) ,  n_LR = Q_LR / q_LR ,  π_LR = 0"),
        ("**Compare** short vs long run: price moves toward min AC; each firm produces at the lowest AC; the number of firms adjusts.")],
 traps=["In the short run a firm can make a loss and still produce (if p ≥ min AVC) — in the long run it leaves.",
        "Don't keep the short-run number of firms in the long run — it changes.",
        "Each firm's q usually changes too (to the q at min AC)."],
 examples=[], fig="l7-lr-equilibrium.png", figCaption="Long run: price ends at the bottom of AC, where profit is zero.")
N["pc-srlr"]["examples"] = [
 dict(src="Retake 2025/26 · Q2 B–E (losses → exit)",
      given="Representative firm: TC = q² + 4q + 16. Short-run price p_SR = 10. Market demand Q = 40 − p.",
      asked="B: Optimal quantity and profit in the short run? Produce or shut down?\nC: How many firms operate in the short run?\nD: More or fewer firms in the long run? Long-run price and quantity per firm?\nE: How many firms in the long run, and their profit?",
      q="", lines=[L("p_SR = MC(q)", "10 = 2q + 4 → q_SR = 3"),
                   L("π_SR = p·q − TC(q)", "30 − (9 + 12 + 16) = −7 ;  min AVC = 4 < 10 → keep producing"),
                   L("n_SR = Q_D(p_SR) / q_SR", "Q = 40 − 10 = 30 → n = 30 / 3 = 10"),
                   L("π_SR < 0 → exit", "losses → firms leave → price rises"),
                   L("dAC/dq = 0 → q_LR ,  p_LR = AC(q_LR)", "AC = q + 4 + 16/q → 1 − 16/q² = 0 → q = 4 ;  p = 4 + 4 + 4 = 12"),
                   L("Q_LR = Q_D(p_LR) ,  n_LR = Q_LR/q_LR", "Q = 40 − 12 = 28 → n = 7 ;  π = 12·4 − 48 = 0")],
      ans="Short run: q = 3, loss 7, 10 firms. Long run: firms leave → p = 12, q = 4, 7 firms, profit 0."),
 dict(src="Lecture 7 example (profits → entry)",
      given="TC = 2q² + 50q + 50. Short-run price p = 100. Market demand p = 210 − Q.",
      asked="Short-run output, profit and number of firms? What happens in the long run (price, output per firm, number of firms)?",
      q="", lines=[L("p_SR = MC(q)", "100 = 4q + 50 → q = 12.5"),
                   L("π_SR", "1250 − 987.5 = 262.5 > 0"),
                   L("n_SR = Q_D(p_SR)/q", "Q = 210 − 100 = 110 → n = 8.8"),
                   L("π_SR > 0 → entry", "profits → firms enter → price falls"),
                   L("dAC/dq = 0", "2 − 50/q² = 0 → q = 5 ;  p = AC(5) = 70"),
                   L("Q_LR, n_LR", "Q = 210 − 70 = 140 → n = 28 ;  π = 0")],
      ans="Short run: q = 12.5, profit 262.5, 8.8 firms. Long run: p = 70, q = 5, 28 firms, profit 0."),
]
N["pc-srlr"]["write"] = """**From the short run to the long run.**

1. **Short run**: the firm sets p = MC: 10 = 2q + 4, so q = 3. Profit = 10·3 − (9 + 12 + 16) = −7. Since p = 10 is above min AVC = 4, it keeps producing in the short run.
2. Market quantity Q = 40 − 10 = 30, so there are n = 30/3 = **10 firms**.
3. **Direction**: firms make losses, so in the long run some **leave** the market and the price rises.
4. **Long run**: firms stop leaving when profit is zero, at min AC. AC = q + 4 + 16/q, so 1 − 16/q² = 0 gives q = 4 and p = AC(4) = **12**.
5. Market quantity Q = 40 − 12 = 28, so n = 28/4 = **7 firms**, each with zero profit.

| | Short run | Long run |
|---|---|---|
| Price | 10 | 12 |
| Output per firm | 3 | 4 |
| Number of firms | 10 | 7 |
| Profit per firm | −7 | 0 |

**Answer:** Losses make 3 firms leave; the price rises from 10 to 12 and each remaining firm produces at min AC."""
N["pc"]["options"].insert(2, dict(label="Short run → long run (the whole story)", cue="A short-run price is given, then \"what happens in the long run?\": profit sign → entry/exit → p = min AC → new number of firms.", to="pc-srlr"))


# ---- WHY the MC curve is the supply curve
WHYMC = "**Why MC = supply**: a price taker always produces where p = MC. So for any price, the MC curve tells you how much the firm makes — that is exactly what a supply curve is. (Below min AVC the firm shuts down, so supply is 0 there.) Market supply = all firms' MC curves added sideways."
N["pc-supply"]["steps"].insert(0, dict(t=WHYMC, m=["p = MC(q)  ⇔  q = q(p) = the supply curve   (for p ≥ min AVC)"]))
N["def-l69"]["steps"].append(dict(t="**MC = supply (perfect competition)**: a price taker produces where p = MC, so its MC curve above min AVC **is** its supply curve; the market supply adds them up.", m=[]))
N["mono-vs-comp"]["steps"][0]["t"] += " Why: each competitive firm produces where p = MC, so reading the MC curve at a price gives the quantity supplied."


# ---- equilibrium when you get costs instead of a supply curve
N["sd-eq"]["spot"].append("**No supply curve, only costs** (TC or MC) in a competitive market → MC **is** the supply")
N["sd-eq"]["steps"].insert(0, dict(t="**No supply curve given, only TC or MC?** In a competitive market the supply curve **is** MC (firms produce where p = MC). Get MC = dTC/dq; with n identical firms, market supply adds them up.",
  m=["MC = dTC/dq  →  supply: p = MC(q)", "n identical firms:  q(p) from p = MC  →  Q_S(p) = n·q(p)"]))
N["sd-eq"]["examples"].append(dict(src="Lecture 7 example (supply built from costs)",
  given="28 identical firms, each with TC = 2q² + 50q + 50. Market demand p = 210 − Q (so Q_D = 210 − p).",
  asked="Find the market supply curve and the equilibrium price and quantity.",
  q="", lines=[L("MC = dTC/dq ,  p = MC(q)", "MC = 4q + 50 → p = 4q + 50 → q(p) = (p − 50)/4"),
               L("Q_S(p) = n·q(p)", "Q_S = 28·(p − 50)/4 = 7p − 350"),
               L("Q_D(p) = Q_S(p)", "210 − p = 7p − 350 → 8p = 560 → p* = 70"),
               L("Q* = Q_D(p*)", "Q* = 210 − 70 = 140  (= 28 firms × 5)")],
  ans="Market supply Q_S = 7p − 350; equilibrium p* = 70, Q* = 140."))
N["sd-eq"]["examples"].append(dict(src="Butera's course notes (one cost curve, competitive outcome)",
  given="Cost TC = 2Q² + 50Q + 50 (so MC = 4Q + 50). Demand p = 210 − Q. The market behaves competitively.",
  asked="What are the competitive price and quantity?",
  q="", lines=[L("supply = MC:  P_D(Q) = MC(Q)", "210 − Q = 4Q + 50 → 5Q = 160 → Q* = 32"),
               L("p* = P_D(Q*)", "p* = 210 − 32 = 178")], ans="Q* = 32, p* = 178"))
N["sd-eq"]["next"] = N["sd-eq"].get("next", []) + [dict(label="Why MC = supply (the firm's supply curve)", to="pc-supply")]

# ============================================================ FREQUENCY: how often the type appeared in past exams
# (recent = the 15 papers 2016/17–2025/26, old = 2011–2013). Counted from the full exam catalogue.
FREQ = {
 "cc-cd": (9, 3), "cc-cd-full": (2, 2), "mono-basic-full": (6, 4), "cc-subs": (5, 0), "cc-comp": (4, 1), "cc-mu": (4, 3), "cc-check": (1, 1), "cc-switch": (2, 0),
 "cc-inverse": (1, 0), "cc-demandfn": (2, 0), "cc-axioms": (0, 2), "cc-incsub": (0, 1), "cc-budget": (2, 0), "cc-indiff": (1, 0),
 "r-attitude": (2, 2), "r-eu": (4, 2), "r-ce": (7, 0), "r-insurance": (1, 3), "r-redis": (1, 0),
 "pc-costs": (4, 0), "pc-sr": (6, 0), "pc-nfirms": (3, 0), "pc-lr": (7, 0), "pc-srlr": (6, 0), "pc-supply": (1, 0), "pc-lrsupply": (1, 0), "pc-production": (3, 1),
 "pc-costfn": (1, 0), "pc-mp": (1, 0),
 "mono-basic": (6, 4), "mono-vs-comp": (3, 0), "mono-pd": (4, 0), "mono-uniform": (2, 0), "mono-welfare": (4, 0), "mono-tax": (1, 0),
 "mono-subsidy": (1, 0), "mono-cap": (1, 0), "mono-lerner": (1, 0), "mono-elast": (1, 0),
 "o-cournot": (0, 2), "o-stackelberg": (0, 1), "o-bertrand": (0, 1),
 "sd-eq": (8, 2), "sd-aggregate": (1, 2), "sd-elast": (8, 1), "sd-tax": (8, 0), "sd-share": (3, 0), "sd-welfare": (7, 0),
 "sd-whichmarket": (1, 0), "sd-subsidy": (1, 0), "sd-incidence": (1, 0), "sd-ceiling": (0, 1), "sd-surplus": (5, 0),
 "ext-pos": (1, 0), "ext-neg": (1, 0), "ext-neg-cons": (1, 0), "ext-pos-cons": (1, 0), "ext-coase": (1, 0), "ext-permits": (1, 0), "ext-words": (1, 0),
 "g-pure": (12, 0), "g-ide": (5, 1), "g-mixed": (7, 0), "g-br": (4, 0), "g-surplus": (1, 0), "g-transfer": (1, 0), "g-commit": (1, 0), "g-repeated": (2, 0), "g-classic": (1, 0),
 "d-public": (3, 0), "d-ultimatum": (3, 0), "d-pit": (3, 0), "d-entry": (1, 0), "d-demandexp": (0, 0), "d-assumptions": (2, 0), "d-elast": (1, 0), "d-proscons": (1, 0),
}
NO_STARS = {"d-howto", "edge-plan"} | {k for k, n in N.items() if n.get("tag") in ("Definitions", "Basic tools")}
def _stars(r):
    return 5 if r >= 9 else 4 if r >= 6 else 3 if r >= 4 else 2 if r >= 2 else 1 if r >= 1 else 0
for k, n in N.items():
    if n["type"] != "recipe" or k in NO_STARS: continue
    r, o = FREQ.get(k, (0, 0))
    n["freq"] = dict(recent=r, old=o, stars=_stars(r))
# menu options: show the best (max) rating found below
def _best(k, seen=None):
    seen = seen or set()
    if k in seen or k not in N: return -1
    seen.add(k); n = N[k]
    if n["type"] == "recipe": return n.get("freq", {}).get("stars", -1)
    return max([_best(o["to"], seen) for o in n["options"]] + [-1])
for k, n in N.items():
    if n["type"] != "choice": continue
    for o in n["options"]:
        b = _best(o["to"])
        if b >= 0: o["stars"] = b


# ============================================================ "probably not on the exam" note (risk)
RISK_NOTE = "Will probably not be on the exam — not in this year's lectures and not in the last 4 exams (2024–2026)."
for k, n in N.items():
    if n["type"] == "recipe" and (n.get("tag") == "Risk" or k == "def-risk"):
        n["note"] = RISK_NOTE
N["risk"]["help"] = "⚠️ " + RISK_NOTE + "\n\n" + (N["risk"].get("help") or "")
for o in N["start"]["options"]:
    if o["to"] == "risk": o["note"] = "Will probably not be on the exam"

N["d-dictator"].pop("freq", None)
# ============================================================ PERFECT COMPLEMENTS: utility at the optimum + extra units of one good (R23/24 Q2 D)
add_step("cc-comp", "Find the utility at the optimum by putting x* and y* into U. Both parts inside min{ } are equal there, so either part gives U*.",
         "U* = min{a·x*, b·y*} = a·x* = b·y*")
add_step("cc-comp", "If they give extra units of only ONE good: put the new bundle into U and compare with U*. min{ } only counts the **smaller** part, so extra units of one good alone do not raise U.",
         "U_new = min{a·(x* + extra), b·y*} = b·y* = U*   (because a·(x* + extra) > b·y*)")
add_trap("cc-comp", "**Extra units of one good (free or not) → utility stays the same.** The extra units are useless without more of the other good (like a left shoe without a right shoe). To raise U you need more of **both**, in the ratio a·x = b·y.")
add_ex("cc-comp", "Regular 2023/24 · Q2 D", "U = min{2x, y}, optimum x* = 20, y* = 40; the government gives 20 extra veggies.",
   [L("U* = min{a·x*, b·y*}", "U* = min{2·20, 40} = min{40, 40} = 40"),
    L("U_new = min{a·(x* + 20), b·y*}", "U_new = min{2·40, 40} = min{80, 40} = 40"),
    L("U_new vs U*", "40 = 40 → no change")],
   "U* = 40. With 20 free veggies U stays 40: he has no extra candies to eat them with, so the extra veggies add nothing.")
N["cc-comp"]["examples"][-1].update(
    given="Mike: U(x, y) = min{2x, y}, budget 100, p_x = 1, p_y = 2. Optimal bundle (from C): x* = 20 veggies, y* = 40 candies.",
    asked="D: What is Mike's utility at his optimal consumption? Would his utility increase/decrease/stay the same if the government gave him 20 extra free units of veggies on top of his optimal consumption? Show your calculations and explain why.")
N["cc-comp"]["spot"].append("\"What is the utility at the optimum?\" or \"extra free units of one good\" with U = min{ }")

# ============================================================ STEP WORDING: every step starts with what you DO ("Find X by…", "Set A equal to B and solve for…")
_swdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "step_wording")
if os.environ.get("DUMP_STEPS"):
    json.dump({f"{k}#{i}": dict(title=n["title"], t=st["t"], m=st.get("m", [])) for k, n in N.items() if n["type"] == "recipe" for i, st in enumerate(n["steps"])},
              open(os.environ["DUMP_STEPS"], "w"), ensure_ascii=False, indent=1)
if os.path.isdir(_swdir):
    _sw = {}
    for f in sorted(os.listdir(_swdir)):
        if f.endswith(".json"): _sw.update(json.load(open(os.path.join(_swdir, f))))
    _miss = 0
    for key, txt in _sw.items():
        k, i = key.rsplit("#", 1); i = int(i)
        if k in N and i < len(N[k]["steps"]): N[k]["steps"][i]["t"] = txt
        else: _miss += 1
    print("step wording overrides:", len(_sw), "missing:", _miss)

# ============================================================ FULL COPY-READY THEORY ANSWERS (full_answers/*.json: page → write / ans#i)
_fadir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "full_answers")
if os.path.isdir(_fadir):
    _fa_n = 0
    for f in sorted(os.listdir(_fadir)):
        if not f.endswith(".json"): continue
        for k, d in json.load(open(os.path.join(_fadir, f))).items():
            if k not in N: print("full_answers: unknown page", k); continue
            for fld, txt in d.items():
                if fld == "write": N[k]["write"] = txt; _fa_n += 1
                elif fld.startswith("ans#"):
                    i = int(fld[4:])
                    if i < len(N[k]["examples"]): N[k]["examples"][i]["ans"] = txt; _fa_n += 1
                    else: print("full_answers: bad index", k, fld)
    print("full answers applied:", _fa_n)

# ============================================================ EXTERNALITIES: write the shifted curve explicitly (no "p = P_S(Q) + MC_E" shorthand)
_MKT = ["Demand p = a − b·Q ,  supply p = e + f·Q",
        "Set them equal:  a − b·Q = e + f·Q  →  (b + f)·Q = a − e  →  Q_market = (a − e)/(b + f)",
        "p_market = a − b·Q_market   (put Q_market into demand)"]
_EXT = {  # page: (curve, sign, E, new-curve line, set-equal line)
 "ext-neg-cons": ("demand", "−", "MC_E", "New demand:  p = (a − MC_E) − b·Q",
                  "(a − MC_E) − b·Q = e + f·Q  →  (b + f)·Q = a − MC_E − e  →  Q_social = (a − MC_E − e)/(b + f)"),
 "ext-neg-prod": ("supply", "+", "MC_E", "New supply:  p = (e + MC_E) + f·Q",
                  "a − b·Q = (e + MC_E) + f·Q  →  (b + f)·Q = a − e − MC_E  →  Q_social = (a − e − MC_E)/(b + f)"),
 "ext-pos-cons": ("demand", "+", "MB_E", "New demand:  p = (a + MB_E) − b·Q",
                  "(a + MB_E) − b·Q = e + f·Q  →  (b + f)·Q = a + MB_E − e  →  Q_social = (a + MB_E − e)/(b + f)"),
 "ext-pos-prod": ("supply", "−", "MB_E", "New supply:  p = (e − MB_E) + f·Q",
                  "a − b·Q = (e − MB_E) + f·Q  →  (b + f)·Q = a − e + MB_E  →  Q_social = (a − e + MB_E)/(b + f)"),
}
_EXAMPLE = {"demand": "e.g. demand p = 90 − 2Q", "supply": "e.g. supply p = 10 + 3Q"}
for k, (curve, sg, E, newl, eql) in _EXT.items():
    st = N[k]["steps"]
    st[0]["m"] = list(_MKT)
    old = "90 − 2Q" if curve == "demand" else "10 + 3Q"
    new = {("demand", "−"): "84 − 2Q", ("demand", "+"): "96 − 2Q", ("supply", "+"): "16 + 3Q", ("supply", "−"): "4 + 3Q"}[(curve, sg)]
    st[1]["t"] += (f" **You don't set anything equal and you don't solve here.** You just write a NEW {curve} formula: "
                   f"take the {curve} formula and {'add' if sg == '+' else 'subtract'} {E} to the number at the front.")
    st[1]["m"] = [f"Old {curve}:  p = " + ("a − b·Q" if curve == "demand" else "e + f·Q"), newl,
                  f"Example with {E} = 6:  {curve} p = {old}  →  new {curve} p = {new}"]
    st[2]["m"] = [eql, "p_social = " + ("a − b·Q_social   (put Q_social into demand)" if curve == "supply" else "e + f·Q_social   (put Q_social into supply)")]

_SHIFT_RE = [("p = P_S(Q) + MC_E", "New supply:  p = (e + MC_E) + f·Q"), ("p = P_D(Q) − MC_E", "New demand:  p = (a − MC_E) − b·Q"),
             ("p = P_D(Q) + MB_E", "New demand:  p = (a + MB_E) − b·Q"), ("p = P_S(Q) − MB_E", "New supply:  p = (e − MB_E) + f·Q"),
             ("P_social(Q) = P_D(Q) + MB_E", "New demand:  p = (a + MB_E) − b·Q"), ("P_D(Q) = P_S(Q) + MC_E → Q_social", "a − b·Q = (e + MC_E) + f·Q → Q_social"),
             ("P_D(Q) + MB_E = P_S(Q) → Q_social", "(a + MB_E) − b·Q = e + f·Q → Q_social")]
_nsh = 0
for k, n in N.items():
    if n["type"] != "recipe": continue
    for st in n["steps"]:
        for i, l in enumerate(st.get("m", [])):
            for a, b in _SHIFT_RE:
                if a in l: st["m"][i] = l = l.replace(a, b); _nsh += 1
    for ex in n["examples"]:
        for l in ex["lines"]:
            if isinstance(l, dict):
                for a, b in _SHIFT_RE:
                    if a in l["s"]: l["s"] = l["s"].replace(a, b); _nsh += 1
print("shift lines made explicit:", _nsh)

# ============================================================ MIN AVC explained (Jakob, Dec 8: "what is min AVC, it doesn't explain anything")
_MINAVC = ("**What is min AVC?** It is the **lowest value AVC can reach** — the bottom point of the AVC curve. How to find it:\n"
           "- If AVC only goes **up** as q grows (like AVC = q + 4): the lowest value is at **q = 0**. Put q = 0 into AVC: 0 + 4 = **4**.\n"
           "- If AVC is **U-shaped** (goes down, then up): set **AVC = MC** (or dAVC/dq = 0), solve for q, then put that q into AVC.")
N["pc-sr"]["steps"].insert(2, dict(t="Find **min AVC** = the **lowest value AVC can reach** (the bottom of the AVC curve). "
    "If AVC only goes up as q grows (like q + 4), the lowest value is at q = 0: put q = 0 into AVC → 0 + 4 = 4. "
    "If AVC is U-shaped, set AVC = MC, solve for q, and put that q into AVC.",
    m=["AVC = VC / q", "AVC only rising (e.g. q + 4):  min AVC = AVC(0) = 4",
       "AVC U-shaped:  AVC = MC → q_min → min AVC = AVC(q_min)"]))
N["pc-sr"]["steps"][3]["m"] = ["shut down if p < min AVC  (the step above gives min AVC)"]
N["pc-sr"]["write"] = N["pc-sr"]["write"].replace("3. Shut down only if p < min AVC. AVC = q + 4, so min AVC = 4.",
    "3. Shut down only if p < min AVC, the lowest value AVC can reach. AVC = VC/q = (q² + 4q)/q = q + 4. AVC only rises as q grows, so its lowest value is at q = 0: min AVC = 0 + 4 = 4.")
for k in ("pc-srlr", "pc-supply", "pc-graph"):
    N[k]["traps"].insert(0, _MINAVC)
N["pc-supply"]["steps"][2]["t"] = ("Find **min AVC** (the lowest value AVC can reach): set the derivative of AVC to 0 (or AVC = MC), solve for q, "
    "and put that q into AVC. If AVC only rises (like q + 4), min AVC is just AVC at q = 0.")

# ============================================================ MIN AC spelled out (Jakob, Dec 8: q* = 8 is NOT min AC)
_MINAC_STEPS = [
 dict(t="Find **q*** = the quantity where AC is lowest. Take the derivative of AC with respect to q, set it equal to 0 and solve for q. "
        "**q* is a quantity (the size of one firm), not a price.**",
      m=["AC = TC / q", "dAC/dq = 0  →  solve for q  →  q*",
         "Typical case: AC = f·q + e + F/q  →  dAC/dq = f − F/q² = 0  →  f = F/q²  →  q² = F/f  →  q* = √(F/f)",
         "Example: AC = q + 4 + 25/q  →  1 − 25/q² = 0  →  q² = 25  →  q* = 5"]),
 dict(t="Find **min AC** = how LOW average cost gets at q*. Put q* back into AC. **This number is a price** — it is NOT q*.",
      m=["min AC = AC(q*)", "Example: AC(5) = 5 + 4 + 25/5 = 5 + 4 + 5 = 14   (q* = 5, but min AC = 14)"]),
]
_st = N["pc-lrsupply"]["steps"]
N["pc-lrsupply"]["steps"] = _MINAC_STEPS + _st[1:]
N["pc-lrsupply"]["steps"][2]["m"] = ["long-run supply:  p = min AC = AC(q*)   (a horizontal line at that PRICE)", "Example: p = 14 for any Q"]
N["pc-lrsupply"]["traps"].insert(0, "**q* ≠ min AC.** Setting dAC/dq = 0 gives q* (a quantity). You still have to put q* into AC to get min AC (the price). The long-run supply line sits at min AC, not at q*.")
N["pc-lrsupply"]["write"] = N["pc-lrsupply"]["write"].replace("/q = Q² − 4Q + 5.", "/q = q² − 4q + 5.").replace(
    "2. Minimum AC: dAC/dq = 2Q − 4 = 0, so q* = 2 and min AC = 1.",
    "2. Where is AC lowest? dAC/dq = 2q − 4 = 0, so q* = 2 (a quantity).\n3. How low is it? Put q* = 2 into AC: min AC = 2² − 4·2 + 5 = 1 (a price).").replace(
    "3. In the long run", "4. In the long run").replace("4. With demand", "5. With demand")
_e = N["pc-lrsupply"]["examples"][0]["lines"]
_e[0]["n"] = "AC = q² − 4q + 5"
_e[1] = dict(s="dAC/dq = 0 → q*", n="2q − 4 = 0 → q* = 2   (a quantity)")
_e.insert(2, dict(s="min AC = AC(q*)", n="AC(2) = 2² − 4·2 + 5 = 4 − 8 + 5 = 1   (a price)"))
# short run -> long run page and the plain long-run page say the same thing
N["pc-srlr"]["steps"][4]["m"] = ["dAC/dq = 0 → q_LR   (a quantity: one firm's size)", "p_LR = min AC = AC(q_LR)   (put q_LR into AC → a price)"]
N["pc-srlr"]["steps"][4]["t"] += " First find q_LR (where AC is lowest), then put q_LR into AC to get the price p_LR. **q_LR and p_LR are two different numbers.**"
N["pc-lr"]["steps"][2]["t"] += " q_LR is a quantity; p_LR = AC(q_LR) is a price — don't mix them up."
N["pc-shock"]["steps"][3]["m"] = ["p_LR = min AC = AC(q*)   (q* from dAC/dq = 0; put it into AC)", "n_new = Q_D,new(p_LR) / q*"]

# ============================================================ ONE RESULT PER STEP (split_steps/*.json) — applied last, before the glossary
#   "page#s#i": [ {t, m}, ... ]   replaces step i with these steps
#   "page#e#j#k": [ {s, n}, ... ] replaces line k of example j with these lines
_spdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "split_steps")
if os.environ.get("DUMP_PAGES"):
    json.dump({k: dict(title=n["title"], steps=[dict(i=i, t=st["t"], m=st.get("m", [])) for i, st in enumerate(n["steps"])],
                       examples=[dict(j=j, src=e["src"], q=e.get("q"), lines=[dict(k=kk, s=l.get("s"), n=l.get("n")) if isinstance(l, dict) else dict(k=kk, raw=l)
                                 for kk, l in enumerate(e["lines"])]) for j, e in enumerate(n["examples"])])
               for k, n in N.items() if n["type"] == "recipe" and n.get("tag") not in ("Definitions",)},
              open(os.environ["DUMP_PAGES"], "w"), ensure_ascii=False, indent=1)
if os.path.isdir(_spdir):
    _sp = {}
    for f in sorted(os.listdir(_spdir)):
        if f.endswith(".json"): _sp.update(json.load(open(os.path.join(_spdir, f))))
    _steps = sorted([(k.split("#")[0], int(k.split("#")[2]), v) for k, v in _sp.items() if k.split("#")[1] == "s"], key=lambda x: -x[1])
    _exl = sorted([(k.split("#")[0], int(k.split("#")[2]), int(k.split("#")[3]), v) for k, v in _sp.items() if k.split("#")[1] == "e"], key=lambda x: -x[2])
    _bad = 0
    for pg, i, v in _steps:
        if pg in N and i < len(N[pg]["steps"]):
            N[pg]["steps"][i:i+1] = [dict(t=x["t"], m=list(x.get("m", []))) for x in v]
        else: _bad += 1
    for pg, j, kk, v in _exl:
        if pg in N and j < len(N[pg]["examples"]) and kk < len(N[pg]["examples"][j]["lines"]):
            N[pg]["examples"][j]["lines"][kk:kk+1] = [dict(s=x["s"], n=x["n"]) for x in v]
        else: _bad += 1
    print("split steps:", len(_steps), "example lines:", len(_exl), "bad:", _bad)
    # re-attach "Forgot how?" links on pages whose steps were split (each tool once per page)
    for pg in {x[0] for x in _steps}:
        if pg not in N or N[pg].get("tag") in _skip_tags: continue
        done = {t["to"] for st in N[pg]["steps"] for t in st.get("tools", [])}
        for st in N[pg]["steps"]:
            text = st["t"] + " " + " ".join(st.get("m", []))
            for tool_id, q, pat in FORGOT:
                if tool_id in done or tool_id not in N: continue
                if _re2.search(pat, text, _re2.I):
                    st.setdefault("tools", []).append(dict(to=tool_id, q=q)); done.add(tool_id)

# ============================================================ EXPLAIN MENUS: link the "why" parts of calculation pages (Jakob, Dec 8)
add_opt("pc-words", "Why the price moves from short run to long run", "Entry/exit, what happens to the price and to consumers", "pc-srlr", pos=2)
add_opt("sd-words", "Who pays more of a tax — without calculations", "Read it from the slopes of the curves", "sd-share", pos=2)
add_opt("mono-words", "Monopoly vs competition: why less Q and a DWL", "Explain the difference in words", "mono-vs-comp")
add_opt("game-words", "Mixed strategies in words (penalty kicks, hunting)", "Why you mix, and who sets your mix", "g-mixed")

# ============================================================ PATCHES (patches/*.json): fill gaps found by the past-exam audit
#   {"<page>": {"write": str, "add_spot": [str], "add_steps": [{t, m}], "add_traps": [str],
#               "add_examples": [{src, q, given, asked, lines: [{s, n}], ans}]}}
_pdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "patches")
if os.path.isdir(_pdir):
    _pc = _c.Counter(); _touched = set()
    for f in sorted(os.listdir(_pdir)):
        if not f.endswith(".json"): continue
        for k, d in json.load(open(os.path.join(_pdir, f))).items():
            if k not in N: print("patch: unknown page", k, f); continue
            n = N[k]; _touched.add(k)
            if d.get("write"): n["write"] = d["write"]; _pc["write"] += 1
            for x in d.get("add_spot", []): n["spot"].append(x); _pc["spot"] += 1
            for x in d.get("add_steps", []): n["steps"].append(dict(t=x["t"], m=list(x.get("m", [])))); _pc["steps"] += 1
            for x in d.get("add_traps", []): n["traps"].append(x); _pc["traps"] += 1
            for x in d.get("add_examples", []):
                e = dict(src=x["src"], q=x.get("q", ""), lines=[dict(s=l["s"], n=l["n"]) for l in x.get("lines", [])], ans=x.get("ans", ""))
                for fld in ("given", "asked"):
                    if x.get(fld): e[fld] = x[fld]
                n["examples"].append(e); _pc["examples"] += 1
    for pg in _touched:
        if N[pg].get("tag") in _skip_tags: continue
        done = {t["to"] for st in N[pg]["steps"] for t in st.get("tools", [])}
        for st in N[pg]["steps"]:
            text = st["t"] + " " + " ".join(st.get("m", []))
            for tool_id, q, pat in FORGOT:
                if tool_id in done or tool_id not in N: continue
                if _re2.search(pat, text, _re2.I):
                    st.setdefault("tools", []).append(dict(to=tool_id, q=q)); done.add(tool_id)
    print("patches applied:", dict(_pc), "pages:", len(_touched))

# ---- post-patch fixes
for _e in N["mono-lerner"]["examples"]:
    if (_e.get("ans") or "").startswith("Markup ≈ 13%"):
        _e["ans"] = "Lerner index (p − MC)/p ≈ 0.13 (markup p/MC = 23/20 = 1.15) — little market power (very elastic demand)"
N["ext-words"]["steps"][0]["t"] = ("Describe the effect: negative externality → market Q **too high** vs. the social optimum. "
    "The price depends on who causes it: harm from **producers** → market price **too low**; harm from **buyers** (consumption) → market price **too high**.")

# ============================================================ PHRASE BANK: words & sentences for explaining (Jakob, Dec 9)
recipe("d-phrases", "Explain in words", "Words & sentences for explaining (phrase bank)", short="Phrase bank",
 spot=["Any \"explain\", \"why\", \"intuition\", \"motivate\" or \"in words\" question — you know the idea but need the words"],
 goal="The right economics words and ready sentences, so your explanation sounds precise.")
N["d-phrases"]["write"] = """**How to build any explanation (3 parts)**

1. **Claim:** answer the question directly. "The price rises." / "Consumers in B pay more."
2. **Because:** give the mechanism, step by step. "…because firms make losses, so some leave the market. With fewer firms, market supply shifts left…"
3. **So / therefore:** connect back to the question. "Therefore consumers end up worse off."

**Useful connecting words**

- *because*, *since*, *due to* → giving a reason
- *so*, *therefore*, *as a result*, *this means that* → giving a consequence
- *compared with* / *relative to* → making a comparison (always say compared with WHAT)
- *in the short run* / *in the long run* → time matters in competition questions
- *at the margin* / *for one more unit* → marginal thinking
- *all else equal* → only one thing changes
- *however*, *on the other hand* → giving the other side (trade-offs, limits)

**Supply & demand, elasticity, taxes**

Key words: *shift* (the whole curve moves) vs *movement along* the curve · *elastic* (quantity reacts a lot) / *inelastic* (quantity barely reacts) · *substitutes* · *wedge* (the gap between p_b and p_s) · *tax incidence* (who really pays) · *deadweight loss* (surplus that nobody gets) · *price taker*.

- "Demand is **inelastic** because consumers have few substitutes, so they keep buying almost the same amount when the price rises."
- "The tax creates a **wedge** between the price buyers pay and the price sellers keep."
- "The **more inelastic** side pays the larger share of the tax, because it cannot easily escape by buying or selling less."
- "It does not matter who is legally taxed: the tax gives the same p_b, p_s and Q either way."
- "The tax reduces the quantity traded, so some trades that were good for both sides no longer happen. This lost surplus is the **deadweight loss**."

**Consumer choice**

Key words: *budget constraint* · *trade-off* · *marginal utility* · *MRS* (how much y you would give up for one more x) · *tangency* · *substitution effect* · *income effect* · *normal / inferior good* · *perfect substitutes / complements*.

- "At the optimum the consumer **cannot do better by moving money from one good to the other**: the MRS equals the price ratio (MU per krone is equal for both goods)."
- "When the price of x rises, the **substitution effect** makes x relatively more expensive, so she buys less x. The **income effect** makes her poorer, so she buys less of normal goods."
- "With perfect complements, extra units of only one good add **no utility**, because they are only useful together with the other good."

**Firms & perfect competition**

Key words: *price taker* · *marginal cost* · *fixed cost* (paid even with zero output) · *sunk* · *shut down* (short run, p < min AVC) · *exit / entry* (long run) · *free entry* · *zero (economic) profit* · *min AC* · *market supply shifts*.

- "Each firm is a **price taker**, so it produces where p = MC."
- "In the short run the firm keeps producing even with a loss, **because** it must pay the fixed cost anyway, and the price still covers its variable cost (p > min AVC)."
- Chain (losses): "Firms make **losses** → some firms **exit** → market supply **shifts left** → the price **rises** → exit stops when p = min AC and profit = 0."
- Chain (profits): "Firms make **profits** → new firms **enter** → market supply **shifts right** → the price **falls** → entry stops when p = min AC and profit = 0."
- "In the long run every firm produces at the **bottom of its AC curve**, which is the cheapest way to produce."

**Monopoly & price discrimination**

Key words: *market power* · *price maker* · *MR < p* (to sell one more unit it must lower the price on all units) · *markup* · *Lerner index* · *deadweight loss* · *price discrimination* · *arbitrage / resale* · *willingness to pay*.

- "The monopolist produces **less** and charges **more** than a competitive market, because selling one more unit lowers the price on all units (MR < p)."
- "Some trades that consumers value above the cost do not happen, which creates a **deadweight loss**."
- "Price discrimination works only if the firm has **market power**, can **tell the groups apart**, and can **stop resale** between them."
- "The firm charges the **higher price in the more inelastic market**, because those consumers react less to the price."

**Externalities & public goods**

Key words: *externality* (an effect on people outside the deal) · *private vs social cost/benefit* · *internalise* · *social optimum* · *Pigouvian tax/subsidy* · *free-rider* · *non-rival / non-excludable* · *transaction costs* · *property rights* (Coase).

- "Buyers/producers **ignore the harm** they cause to others, so the market produces **more than the social optimum**."
- "A **Pigouvian tax** equal to the external cost per unit makes them **internalise** the harm, so the market moves to the social optimum."
- "Each person has an incentive to **free-ride**: they enjoy the public good without paying for it, so too little is provided."
- "With clear property rights and **low transaction costs**, the two sides can bargain to the efficient outcome (Coase), whoever holds the right."

**Game theory & class experiments**

Key words: *Nash equilibrium* (nobody wants to change alone) · *best response* · *dominant strategy* · *incentive to deviate* · *prisoner's dilemma* · *mixed strategy* · *indifferent* · *backward induction* · *commitment / credible* · *reputation* · *conditional cooperator* · *fairness / reciprocity*.

- "This is a Nash equilibrium because **no player has an incentive to deviate**, given what the other player does."
- "Both players would be better off cooperating, but each has an **individual incentive to defect** — a prisoner's dilemma."
- "In a mixed equilibrium each player mixes so that **the other player is indifferent**; so my mix is set by the other player's payoffs."
- "Theory predicts selfish play, **but** in class people were more cooperative/fair, **because** many care about fairness and reciprocate (conditional cooperators)."
- "A threat only works if it is **credible**: the player must actually want to carry it out when the time comes."

**Risk**

Key words: *expected value* · *expected utility* · *certainty equivalent* · *risk premium* · *risk averse / neutral / loving* · *concave / convex utility* · *diminishing marginal utility*.

- "She is **risk averse** because her utility is concave: each extra krone adds less utility than the one before."
- "A risk-averse person prefers the **sure amount** to a gamble with the same expected value, so her certainty equivalent is **below** the expected value."
- "The **risk premium** is the most she would give up to avoid the risk: expected value − certainty equivalent."
"""
add_opt("disc", "Words & sentences for explaining (phrase bank)", "Key words, sentence starters and cause → effect chains for every topic", "d-phrases", pos=0)
for _wm in ("cc-words", "pc-words", "mono-words", "sd-words", "ext-words-menu", "game-words", "risk-words"):
    if _wm in N: add_opt(_wm, "Phrase bank: words & sentences for explaining", "Key words and ready sentences for any explain answer", "d-phrases")


# ============================================================ GLOSSARY: explain each term the first time it is used on a page
# Rendered as a small grey "(= …)" after the term. Marker syntax: ⟨= gloss⟩ (both renderers turn it into a span).
GLOSS = [
 # words / phrases (case-insensitive)
 (r"relax(?:ing)? (?:an |the |that |this )?assumptions?|relax", "say it no longer holds, and see what changes"),
 (r"assumptions?", "what the model takes as true"),
 (r"price takers?", "too small to change the price, takes it as given"),
 (r"price makers?", "can choose its own price"),
 (r"market power", "able to set a price above marginal cost"),
 (r"marginal revenue", "extra revenue from one more unit"),
 (r"marginal cost", "extra cost of one more unit"),
 (r"marginal utility", "extra happiness from one more unit"),
 (r"marginal product", "extra output from one more worker"),
 (r"marginal benefit", "extra benefit from one more unit"),
 (r"average cost", "cost per unit"),
 (r"fixed costs?", "cost that doesn't change with output"),
 (r"variable costs?", "cost that grows with output"),
 (r"elasticity", "% change in quantity when price changes 1%"),
 (r"inelastic", "quantity barely reacts to price"),
 (r"elastic", "quantity reacts a lot to price"),
 (r"consumer surplus", "what buyers would pay minus what they pay"),
 (r"producer surplus", "what sellers get minus their minimum"),
 (r"deadweight loss", "value of trades that no longer happen"),
 (r"welfare", "total surplus, CS + PS"),
 (r"equilibrium", "where nobody wants to change"),
 (r"nash equilibrium", "nobody gains by changing their own choice"),
 (r"best repl(?:y|ies)|best response", "the best move given what the other does"),
 (r"strictly dominated", "always worse than another action"),
 (r"dominant strategy", "best whatever the other does"),
 (r"mixed strateg(?:y|ies)", "choosing actions with probabilities"),
 (r"indifferent", "both options give the same"),
 (r"utility", "how happy a choice makes you"),
 (r"cobb-douglas", "U = x^a·y^b type utility"),
 (r"perfect substitutes", "goods you swap at a fixed rate"),
 (r"perfect complements", "goods you only use together"),
 (r"corner solution", "you buy only one of the goods"),
 (r"bang per buck", "extra utility per krone spent"),
 (r"budget line|budget constraint", "all bundles that cost exactly your money"),
 (r"indifference curves?", "bundles that make you equally happy"),
 (r"inverse demand", "written as p = …"),
 (r"direct demand", "written as Q = …"),
 (r"choke price|top of demand|top price", "price where nobody buys (Q = 0)"),
 (r"incidence", "who really pays"),
 (r"wedge", "gap between the buyer's and the seller's price"),
 (r"pigouvian", "a tax or subsidy equal to the external effect"),
 (r"externality", "an effect on people outside the deal"),
 (r"transaction costs?", "the cost of making a deal"),
 (r"arbitrage|resale", "buying cheap and reselling dear"),
 (r"price discrimination", "charging different prices for the same good"),
 (r"lerner index", "markup as a share of price"),
 (r"markup", "how far price is above marginal cost"),
 (r"shut down|shutdown", "stop producing"),
 (r"free entry", "firms can join the market freely"),
 (r"economic profit", "profit after all opportunity costs"),
 (r"opportunity cost", "the value of the best option you give up"),
 (r"homogeneous|identical product", "every firm's good is the same"),
 (r"full information", "everyone knows prices and quality"),
 (r"comparative statics", "what changes when one thing changes"),
 (r"quota rent", "extra money for whoever holds the quota"),
 (r"quota", "a cap on how much can be sold"),
 (r"certainty equivalent", "sure amount as good as the gamble"),
 (r"risk premium", "what you'd pay to avoid the risk"),
 (r"expected value", "probability-weighted average"),
 (r"expected utility", "probability-weighted average of utility"),
 (r"risk averse", "dislikes risk"),
 (r"risk loving", "likes risk"),
 (r"compensated", "given just enough money to stay as happy as before"),
 (r"lagrangian", "a way to maximise with a constraint"),
 (r"isoquants?", "input mixes that give the same output"),
 (r"isocost", "input mixes that cost the same"),
 (r"returns to scale", "what happens to output when all inputs double"),
 (r"diminishing (?:marginal )?returns", "each extra worker adds less"),
 (r"natural monopoly", "one firm can supply the market cheapest"),
 (r"ad valorem", "a % of the price"),
 (r"subsid(?:y|ies)", "the government pays per unit"),
 (r"shortage", "people want more than is sold"),
 (r"surplus(?= of goods)", "more is offered than bought"),
 (r"willingness to pay", "the most a buyer would pay"),
 (r"free-rid(?:e|ing|er)", "benefiting without paying"),
 (r"backward induction", "solve from the last move back"),
 (r"credible", "the player would really carry it out"),
 (r"winner's curse", "the winner overpaid"),
 (r"social optimum|socially optimal", "the amount that is best for society as a whole"),
 (r"normal good", "you buy more when richer"),
 (r"inferior good", "you buy less when richer"),
 (r"giffen", "you buy more when the price rises"),
 (r"aggregate demand|market demand", "everyone's demand added up"),
 (r"strategic interdependence", "your payoff depends on my choice"),
 (r"internali[sz]es?|internali[sz]ed|internali[sz]ing", "take it into account in their own decision"),
]
GLOSS_ABBR = [  # case-sensitive abbreviations, only when standing alone
 ("MRS", "marginal rate of substitution — how much y you'd give for one more x"),
 ("MRT", "the rate the market lets you swap goods (price ratio)"),
 ("MRTS", "how much K can replace one L"),
 ("min AVC", "the lowest value AVC can reach"), ("MR", "marginal revenue"), ("MC", "marginal cost"), ("MU", "marginal utility"),
 ("AC", "average cost"), ("ATC", "average total cost"), ("AVC", "average variable cost"),
 ("AFC", "average fixed cost"), ("FC", "fixed cost"), ("VC", "variable cost"), ("TC", "total cost"),
 ("CS", "consumer surplus"), ("PS", "producer surplus"), ("DWL", "deadweight loss"),
 ("NE", "Nash equilibrium"), ("WTP", "willingness to pay"), ("EV", "expected value"),
 ("EU", "expected utility"), ("CE", "certainty equivalent"), ("RP", "risk premium"),
 ("MB_E", "marginal external benefit — the extra benefit to OTHER people from one more unit"),
 ("MC_E", "marginal external cost — the extra harm to OTHER people from one more unit"),
 ("MU_x", "marginal utility of x — extra happiness from one more x"), ("MU_y", "marginal utility of y"),
 ("MP_L", "marginal product of labour — extra output from one more worker"), ("MP_K", "marginal product of capital"),
 ("ε_I", "income elasticity — % change in quantity when income rises 1%"),
 ("p_b", "price buyers pay"), ("p_s", "price sellers keep"), ("p_x", "price of good x"), ("p_y", "price of good y"),
 ("TR", "total revenue = p·Q"), ("π", "profit"), ("λ", "extra utility from one more krone of budget"), ("ε", "elasticity"),
]
import re as _re
GLOSS.sort(key=lambda tg: -len(tg[0].split("|")[0]))   # longest terms first ("nash equilibrium" before "equilibrium")
_gl_rx = [(_re.compile(r"(?<![\w-])(" + t + r")(?![\w-])(\*\*)?", _re.I), g) for t, g in GLOSS]
_gl_rx += [(_re.compile(r"(?<![\w-])(" + _re.escape(a) + r")(?=[\s,.;:!?)/]|\*\*|$)(\*\*)?"), g) for a, g in GLOSS_ABBR]
def _gloss_text(t, used):
    if not t: return t
    for rx, g in _gl_rx:
        if g in used: continue
        prot = [(a.start(), a.end()) for a in _re.finditer(r"⟨[^⟩]*⟩", t)]
        m_ = next((x for x in rx.finditer(t) if not any(a <= x.start() < b for a, b in prot)
                   and not t[x.end():].startswith(" ⟨")), None)
        if not m_: continue
        used.add(g)
        end = m_.end()
        if t[end:].lstrip().startswith(("—", "(", "=", ":")): continue   # already explained right after
        t = t[:end] + f" ⟨= {g}⟩" + t[end:]
    return t
for _k, _n in N.items():
    if _n.get("tag") == "Definitions" or _k == "d-phrases": continue
    used = set()
    if _n["type"] == "choice":
        _n["help"] = _gloss_text(_n.get("help"), used)
        for _o in _n["options"]: _o["cue"] = _gloss_text(_o.get("cue"), used)
    else:
        _n["spot"] = [_gloss_text(x, used) for x in _n["spot"]]
        _n["goal"] = _gloss_text(_n.get("goal"), used)
        for _st in _n["steps"]: _st["t"] = _gloss_text(_st["t"], used)
        if _n.get("write"): _n["write"] = _gloss_text(_n["write"], used)
        _n["traps"] = [_gloss_text(x, used) for x in _n["traps"]]
# explicit line on the assumptions page
N["d-assumptions"]["write"] = N["d-assumptions"]["write"].replace("**Which assumption to relax:**",
  "**Which assumption to relax** — to *relax* an assumption means: say it is **not true** in this case, and use that to explain what you see:", 1)


# ============================================================ GIVEN / ASKED for every example (given_asked/*.json, keyed "recipe#index")
_gadir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "given_asked")
_ga_n = 0
for _f in sorted(_glob.glob(os.path.join(_gadir, "*.json"))):
    for _key, _v in json.load(open(_f)).items():
        _rid, _i = _key.rsplit("#", 1); _i = int(_i)
        if _rid in N and _i < len(N[_rid]["examples"]):
            _ex = N[_rid]["examples"][_i]
            if not _ex.get("given") and _v.get("given"): _ex["given"] = _v["given"]
            if not _ex.get("asked") and _v.get("asked"): _ex["asked"] = _v["asked"]; _ga_n += 1
print("examples with Given/Asked:", sum(1 for n in N.values() if n["type"] == "recipe" for e in n["examples"] if e.get("asked")), "/", sum(len(n["examples"]) for n in N.values() if n["type"] == "recipe"))


# ============================================================ SYMBOL LEGEND per page ("Symbols on this page")
SYMS = [  # (symbol as written, meaning, only for these tags or None)
 ("Q*", "the optimal / equilibrium quantity (a number you find)", None), ("P*", "the optimal / equilibrium price", None),
 ("p*", "the equilibrium price", None), ("q*", "one firm's optimal output", None), ("x*", "optimal amount of good x", None), ("y*", "optimal amount of good y", None),
 ("Q_D", "quantity demanded (demand written as Q = …)", None), ("Q_S", "quantity supplied (supply written as Q = …)", None),
 ("P_D", "demand written as price: p = …", None), ("P_S", "supply written as price: p = …", None),
 ("q_SR", "one firm's output in the short run", None), ("q_LR", "one firm's output in the long run", None),
 ("p_SR", "the short-run price", None), ("p_LR", "the long-run price", None), ("n_SR", "number of firms in the short run", None), ("n_LR", "number of firms in the long run", None),
 ("Q_c", "the competitive quantity (where price = MC)", None), ("p_c", "the competitive price", None), ("Q_m", "the monopoly quantity", None), ("p_m", "the monopoly price", None),
 ("Q_social", "the quantity that is best for society", None), ("Q_market", "the quantity the market trades on its own", None),
 ("p_b", "the price buyers pay", None), ("p_s", "the price sellers keep", None), ("p̄", "a price cap / limit (given)", None), ("p̂", "a price given in the question", None),
 ("TC", "total cost", None), ("VC", "variable cost", None), ("FC", "fixed cost", None), ("AC", "average cost = TC / q", None), ("AVC", "average variable cost = VC / q", None),
 ("MC", "marginal cost = dTC/dq (extra cost of one more unit)", None), ("MR", "marginal revenue (extra revenue from one more unit)", None), ("TR", "total revenue = p·Q", None),
 ("π", "profit = revenue − total cost", None), ("n", "number of firms", ("Perfect competition", "Supply & demand", "Firm costs")),
 ("CS", "consumer surplus", None), ("PS", "producer surplus", None), ("DWL", "deadweight loss", None),
 ("W", "total welfare = CS + PS (+ tax revenue)", ("Supply & demand", "Taxes", "Monopoly", "Externalities", "Game theory", "Perfect competition")),
 ("W", "wealth (money)", ("Risk",)),
 ("t", "tax per unit", ("Taxes", "Supply & demand", "Externalities", "Monopoly")), ("τ", "tax per unit", None),
 ("s", "subsidy per unit", ("Taxes", "Supply & demand", "Externalities", "Monopoly", "Subsidies")),
 ("MC_E", "marginal external cost: harm to OTHER people per unit", None), ("MB_E", "marginal external benefit: benefit to OTHER people per unit", None),
 ("ε", "price elasticity (% change in Q when p rises 1%)", None), ("ε_D", "elasticity of demand", None), ("ε_S", "elasticity of supply", None),
 ("ε_I", "income elasticity", None), ("ε_A", "elasticity of demand for one single firm", None), ("η", "elasticity of supply of the other firms", None),
 ("U", "utility (happiness) — a formula of the goods", None), ("Ū", "a fixed utility level (given)", None),
 ("MU_x", "marginal utility of x (extra utility from one more x)", None), ("MU_y", "marginal utility of y", None),
 ("MRS", "marginal rate of substitution = MU_x / MU_y", None), ("MRT", "the market's trade-off = price ratio", None),
 ("M", "the budget (money to spend)", None), ("Y", "income / budget", ("Consumer choice",)), ("Y", "income / money", ("Risk",)),
 ("p_x", "price of good x", None), ("p_y", "price of good y", None), ("p_x'", "the NEW price of good x", None),
 ("a", "power on x in Cobb-Douglas, or the weight on x (a·x)", ("Consumer choice",)), ("b", "power on y in Cobb-Douglas, or the weight on y (b·y)", ("Consumer choice",)),
 ("a", "where demand hits the price axis (p = a − b·Q)", ("Supply & demand", "Taxes", "Subsidies", "Monopoly", "Externalities", "Elasticity", "Oligopoly")),
 ("b", "slope of demand (p = a − b·Q)", ("Supply & demand", "Taxes", "Subsidies", "Monopoly", "Externalities", "Elasticity", "Oligopoly")),
 ("e", "where supply hits the price axis (p = e + f·Q)", ("Supply & demand", "Taxes", "Subsidies", "Externalities")),
 ("f", "slope of supply (p = e + f·Q)", ("Supply & demand", "Taxes", "Subsidies", "Externalities")),
 ("f", "the number in front of q² in TC (TC = f·q² + e·q + F)", ("Perfect competition",)),
 ("e", "the number in front of q in TC", ("Perfect competition",)),
 ("c", "constant marginal cost (MC = c)", ("Monopoly", "Oligopoly")), ("d", "how fast MC rises (MC = c + d·Q)", ("Monopoly",)),
 ("F", "fixed cost", ("Perfect competition", "Monopoly", "Firm costs")),
 ("L", "labour (workers / hours)", ("Firm costs",)), ("K", "capital (machines)", ("Firm costs",)),
 ("w", "the wage (price of labour)", ("Firm costs", "Consumer choice")), ("r", "the rental price of capital", ("Firm costs",)),
 ("MP_L", "marginal product of labour (extra output from one more worker)", None), ("MP_K", "marginal product of capital", None),
 ("MRTS", "how much K can replace one L = MP_L / MP_K", None), ("λ", "extra utility (or cost) from one more krone of budget", None), ("𝓛", "the Lagrangian function", None),
 ("N", "hours of leisure", ("Consumer choice",)), ("H", "hours of work", ("Consumer choice",)), ("T", "total hours available", ("Consumer choice",)),
 ("V", "income not from work", ("Consumer choice",)), ("C", "consumption (money spent on goods)", ("Consumer choice",)),
 ("C", "the cost a player puts on her own action", ("Game theory",)), ("T", "the transfer (side payment)", ("Game theory",)),
 ("EV", "expected value (average money)", None), ("EU", "expected utility (average happiness)", None), ("CE", "certainty equivalent", None), ("RP", "risk premium = EV − CE", None),
 ("X", "the most you would pay (willingness to pay)", ("Risk",)),
 ("BR", "best response (best reply)", None), ("u", "a player's payoff", ("Game theory",)), ("NE", "Nash equilibrium", None),
 ("q", "probability the column player plays the first column (Left)", ("Game theory",)), ("p", "probability the row player plays the first row (Up)", ("Game theory",)),
 ("Q", "quantity (whole market)", ("Supply & demand", "Taxes", "Subsidies", "Monopoly", "Externalities", "Elasticity", "Perfect competition", "Oligopoly", "Firm costs")),
 ("q", "quantity of ONE firm", ("Perfect competition", "Firm costs", "Monopoly", "Oligopoly")),
 ("p", "price", ("Supply & demand", "Taxes", "Subsidies", "Monopoly", "Externalities", "Elasticity", "Perfect competition", "Oligopoly", "Firm costs")),
]
_sym_rx = [(sym, mean, tags, _re.compile(r"(?<![A-Za-z0-9_'*̄̂])" + _re.escape(sym) + r"(?![A-Za-z0-9_'̄̂])")) for sym, mean, tags in SYMS]
for k, n in N.items():
    if n["type"] != "recipe" or n.get("tag") in ("Definitions", "Explain in words"): continue
    texts = []
    for st in n["steps"]: texts += [_re.sub(r"⟨[^⟩]*⟩", "", st["t"])] + st.get("m", [])
    for ex in n["examples"]:
        texts += [(l["s"] if isinstance(l, dict) else "") for l in ex["lines"]]
    blob = "\n".join(texts)
    found, seen = [], set()
    for sym, mean, tags, rx in _sym_rx:
        if sym in seen: continue
        if tags and n.get("tag") not in tags: continue
        mm = rx.search(blob)
        if mm: found.append((mm.start(), sym, mean)); seen.add(sym)
    found.sort()
    if found: n["symbols"] = [dict(s=sy, m=me) for _, sy, me in found]
print("pages with a symbol legend:", sum(1 for n in N.values() if n.get("symbols")))

# ---- "substitution method" naming (Jakob agreed, Dec 8)
add_trap("cc-cd-full", "**Also called the \"substitution method\".** On past exams (e.g. Regular 2023/24 Q2 A) \"use the substitution method, show the MRS\" means THIS page: MRS = price ratio, solve for y, then substitute that y into the budget.")
add_trap("cc-lagrange", "**Two meanings of \"substitution method\".** If the question also says \"derive the MRS\" / \"show the MRS\", use the page **Cobb-Douglas — the full method** instead (Consumer choice → Cobb-Douglas) (MRS = price ratio, then substitute into the budget). This page's version puts the budget into U.")

out = dict(title="Exam question solver", start="start", nodes=N)
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "solver.json")
json.dump(out, open(p, "w"), ensure_ascii=False, indent=1)
print("wrote", p, "-", sum(1 for n in N.values() if n["type"] == "recipe"), "recipes,", sum(1 for n in N.values() if n["type"] == "choice"), "choices")
# sanity: every link target exists
bad = [(k, o["to"]) for k, n in N.items() for o in (n.get("options") or []) + (n.get("next") or []) if o["to"] not in N]
print("broken links:", bad)
