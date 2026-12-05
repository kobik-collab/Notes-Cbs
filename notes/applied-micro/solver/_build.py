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
    "consumers pay 200 − 130 = 70, producers get 70 + 60 = 130",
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

out = dict(title="Exam question solver", start="start", nodes=N)
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "solver.json")
json.dump(out, open(p, "w"), ensure_ascii=False, indent=1)
print("wrote", p, "-", sum(1 for n in N.values() if n["type"] == "recipe"), "recipes,", sum(1 for n in N.values() if n["type"] == "choice"), "choices")
# sanity: every link target exists
bad = [(k, o["to"]) for k, n in N.items() for o in (n.get("options") or []) + (n.get("next") or []) if o["to"] not in N]
print("broken links:", bad)
