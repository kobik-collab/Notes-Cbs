# Applied Micro — Exam Solutions

**Worked solutions to the past Applied Microeconomics exams — in plain language, step by step.**

How to use this: each exam is its own PDF. Inside, every question is written out **word-for-word** (so you can **Cmd+F / Ctrl+F** any phrase from the real paper and jump straight to it), followed by a plain-English "*what it's asking*", the **steps**, and a bold **✅ Answer** line. Numbers are rounded to 2 decimals where they don't come out clean.

---

# Exam: Regular 2024/25 (Dec 12, 2024)

<p class="tag">Topics: consumer choice (substitutes · Leontief · Cobb-Douglas) · marginal utility · market equilibrium · elasticity · positive & negative externalities · Pigouvian subsidy/tax · monopoly vs tax · Nash equilibrium · public-goods & trading-pit games.</p>

The paper has **three questions (Q1–Q3)**, each with parts **A–E**. Work through them in order; later parts reuse earlier results.

---

## Question 1 — Consumer choice (Anna, Claire, Mark, and the siblings)

---

### Q1 A — Anna's optimal bundle

> **A.** Anna's preferences for junk food (*x*) and healthy food (*y*) can be characterized by the following utility function: *U(x, y) = 4x + 2y*. Anna faces the following budget constraint *100 = x + y*. That is, the price of junk food is *p<sub>x</sub> = 1* and the price of healthy food is *p<sub>y</sub> = 1*. What is Anna's optimal consumption of the two goods?

**What it's asking:** with this utility, how much junk food and healthy food does Anna buy?

**Spot the type first.** *U = 4x + 2y* is a straight line in *x* and *y* → the two goods are **perfect substitutes**. For perfect substitutes you **do not** set MRS = price ratio; instead you compare **"bang for the buck"** — the marginal utility you get **per dollar** on each good — and spend everything on the winner.

**Steps.**

1. Marginal utilities: MU<sub>x</sub> = 4, MU<sub>y</sub> = 2.

2. Bang for the buck:
   - junk food: MU<sub>x</sub> / p<sub>x</sub> = 4 / 1 = **4**
   - healthy food: MU<sub>y</sub> / p<sub>y</sub> = 2 / 1 = **2**

3. 4 > 2, so every dollar does more work on junk food → spend the whole budget on *x*.

4. Budget = 100, p<sub>x</sub> = 1 → x = 100, y = 0.

**✅ Answer:** Anna buys **x = 100, y = 0** (all junk food). This is a **corner solution** — normal for perfect substitutes.

---

### Q1 B — Does the price rise work on Anna?

> **B.** Due to a recent policy designed to promote healthier eating, the price of junk food has increased to *p<sub>x</sub> = 1.5*, while *p<sub>y</sub>* remains equal to 1. Is the government succeeding in reducing Anna's junk food consumption? Is the government succeeding in increasing her consumption of healthy food? Please motivate your answers numerically.

**What it's asking:** redo the bang-for-the-buck comparison at the new price, then compare to part A.

**Steps.**

1. New bang for the buck:
   - junk food: MU<sub>x</sub> / p<sub>x</sub> = 4 / 1.5 ≈ **2.67**
   - healthy food: MU<sub>y</sub> / p<sub>y</sub> = 2 / 1 = **2**

2. 2.67 > 2 → junk food **still** wins. Anna still spends everything on *x*.

3. Quantity of junk food: x = 100 / 1.5 ≈ **66.67**, y = 0.

4. Compare to A: junk food fell **100 → 66.67**; healthy food stayed **0 → 0**.

**✅ Answer:**
- **Reducing junk food? Partly yes.** She still buys only junk food, but the higher price means her 100 kr now buys fewer units (66.67 instead of 100). So consumption falls — but *not* because she switched to healthy food, just because junk is more expensive (a pure income effect).
- **Increasing healthy food? No.** Healthy food stays at **0**. The price gap wasn't big enough to flip the winner, so she never touches *y*.

---

### Q1 C — Claire (a different substitutes case)

> **C.** Claire has different preferences for junk food (*x*) and healthy food (*y*), characterized by the following utility function: *U(x, y) = 4x + 4y*. She faces the same budget constraint of 100 as Anna. Will Claire consume more, less, or the same amount of junk food than Anna under each of the two different price regimes from point A and B? Motivate your answer numerically.

**What it's asking:** Claire's goods are also perfect substitutes, but now MU<sub>x</sub> = MU<sub>y</sub> = 4. Compare her junk-food choice to Anna's in **both** price regimes.

**Steps.**

1. **Regime A** (p<sub>x</sub> = 1, p<sub>y</sub> = 1):
   - junk: 4 / 1 = 4; healthy: 4 / 1 = 4 → **a tie**.
   - When bang-for-the-buck is equal, Claire is **indifferent** between all bundles on her budget line: anything from (x = 100, y = 0) to (x = 0, y = 100) is optimal.
   - So vs Anna (who had x = 100): Claire consumes **the same or less** junk food — her choice isn't pinned down.

2. **Regime B** (p<sub>x</sub> = 1.5, p<sub>y</sub> = 1):
   - junk: 4 / 1.5 ≈ 2.67; healthy: 4 / 1 = 4 → **healthy wins**.
   - Claire spends everything on *y*: x = 0, y = 100.
   - vs Anna (who had x ≈ 66.67): Claire consumes **less** junk food (0 < 66.67).

**✅ Answer:**
- **Regime A:** Claire is indifferent (any mix is optimal), so she consumes **the same or less** junk food than Anna — can't say exactly.
- **Regime B:** Claire consumes **less** junk food than Anna (she switches fully to healthy food, x = 0).

---

### Q1 D — Mark (perfect complements / Leontief)

> **D.** Finally, Mark has preferences for junk food (*x*) and healthy food (*y*), characterized by the following utility function: *U(x, y) = min{x, 4y}*. He faces the same budget constraint of 100. If the government implemented the same price increase from *p<sub>x</sub> = 1* (point A) to *p<sub>x</sub> = 1.5* (point B), would it succeed in reducing Mark's junk food consumption? And would it succeed in increasing his consumption of healthy food? You can either provide an answer based on intuition, on calculations, or both.

**What it's asking:** Mark's *min{·}* utility means the two goods are **perfect complements** — he consumes them in a **fixed ratio**. Find that ratio, then solve his budget at both prices.

**Spot the type.** With *U = min{x, 4y}*, Mark never wastes money, so he sits exactly at the corner of the L where the two terms are equal: **x = 4y**. (He wants 4 units of junk for every 1 unit of healthy.)

**Steps.**

1. **Regime A** (p<sub>x</sub> = 1, p<sub>y</sub> = 1): budget x + y = 100, with x = 4y.
   - Substitute: 4y + y = 100 → 5y = 100 → **y = 20**, **x = 80**.

2. **Regime B** (p<sub>x</sub> = 1.5, p<sub>y</sub> = 1): budget 1.5x + y = 100, with x = 4y.
   - Substitute: 1.5(4y) + y = 100 → 6y + y = 100 → 7y = 100 → **y ≈ 14.29**, **x ≈ 57.14**.

3. Compare: junk food 80 → 57.14 (**down**); healthy food 20 → 14.29 (**down**).

**✅ Answer:**
- **Reducing junk food? Yes** (80 → 57.14).
- **Increasing healthy food? No — it actually falls** (20 → 14.29).
- **Intuition:** because the goods are complements, Mark buys them together. Making junk more expensive shrinks his whole "meal", so he buys **less of both**. You can never raise healthy-food consumption by taxing its complement.

---

### Q1 E — Marginal utility of the siblings

> **E.** Siblings Amalia and Lone both have preferences over junk (*x*) and healthy food (*y*) as follows: *U(x, y) = x<sup>0.5</sup> · y<sup>0.5</sup>*. Calculate the marginal utility with respect to *x* (i.e. MU<sub>x</sub>), and use your own words to explain what the MU<sub>x</sub> tells us. Now imagine that Amalia has 25 units of *x* while Lone has 64 units of *x*, and each have 1 unit of *y*. What are the marginal utilities with respect to *x* (i.e. MU<sub>x</sub>) of Amalia and Lone at these two consumption bundles? Use your intuition to explain why these two numbers differ/are the same.

**What it's asking:** differentiate the Cobb-Douglas utility w.r.t. *x*, explain it in words, then plug in each sibling's bundle.

**Steps.**

1. **Find MU<sub>x</sub>** = ∂U/∂x. Treat *y* as a constant and use the power rule on *x<sup>0.5</sup>*:

   MU<sub>x</sub> = 0.5 · x<sup>−0.5</sup> · y<sup>0.5</sup> = **0.5 · √y / √x**

2. **What it means (plain words):** MU<sub>x</sub> is the **extra utility (happiness) from one more unit of junk food**, holding healthy food fixed. Notice *x* is in the denominator → as you get **more** junk food, each additional unit adds **less** utility. That's **diminishing marginal utility**.

3. **Plug in** (both have y = 1, so √y = 1):
   - **Amalia** (x = 25): MU<sub>x</sub> = 0.5 · 1 / √25 = 0.5 / 5 = **0.10**
   - **Lone** (x = 64): MU<sub>x</sub> = 0.5 · 1 / √64 = 0.5 / 8 = **0.0625**

**✅ Answer:** MU<sub>x</sub> = 0.5·√y/√x. Amalia's MU<sub>x</sub> = **0.10**, Lone's MU<sub>x</sub> = **0.0625**.
They **differ** because of **diminishing marginal utility**: Lone already has far more junk food (64 vs 25), so one extra unit does less for her than it does for Amalia, who has less. The hungrier you are for a good, the more an extra unit is worth.

---

## Question 2 — Danesia: vaccines, externalities, and sugary drinks

---

### Q2 A — Vaccine market equilibrium + elasticities

> In the state of Danesia there is a perfectly competitive market for vaccines. The (inverse) demand for flu vaccines can be characterized by *p = 200 − 2Q* and the (inverse) supply equal to *p = 2Q*.
>
> **A.** Calculate the equilibrium price and quantity for this market. Then calculate the elasticity of demand and the elasticity of supply at the equilibrium.

**What it's asking:** set demand = supply for the equilibrium, then compute both point-elasticities there.

**Steps.**

1. **Equilibrium:** set the two prices equal.
   200 − 2Q = 2Q → 200 = 4Q → **Q = 50**.
   Price: p = 2Q = 2(50) = **100**.

2. **Elasticity of demand**, ε<sub>D</sub> = (dQ/dp)·(p/Q). Flip demand to get Q as a function of p:
   p = 200 − 2Q → Q = 100 − p/2 → dQ/dp = −1/2.
   ε<sub>D</sub> = (−1/2)·(100/50) = (−1/2)·2 = **−1** (unit elastic).

3. **Elasticity of supply**, ε<sub>S</sub> = (dQ/dp)·(p/Q). Flip supply:
   p = 2Q → Q = p/2 → dQ/dp = 1/2.
   ε<sub>S</sub> = (1/2)·(100/50) = (1/2)·2 = **+1**.

**✅ Answer:** **Q = 50, p = 100.** Elasticity of demand = **−1** (unit elastic); elasticity of supply = **+1**.

---

### Q2 B — A per-unit subsidy to producers

> **B.** The government believes that vaccines generate a positive externality that citizens are not taking into account when deciding to get vaccinated, but have no precise data to calculate such externality. Using its best judgement, the government decides to provide a per-unit subsidy *s = 60* to vaccine producers with the goal of increasing vaccinations. Calculate the new equilibrium quantity, the price that consumers pay, the price that producers pocket, and how much the subsidy is costing to the government.

**What it's asking:** a subsidy to producers lowers their effective cost, so the supply curve shifts **down** by *s*. Find the new quantity and the two prices (consumers pay less, producers receive more — they differ by exactly *s*).

**Steps.**

1. With a subsidy *s* to producers, a producer who sells at consumer price p<sub>c</sub> actually **pockets** p<sub>c</sub> + 60. They supply up to where what they pocket equals their marginal cost (the original supply):
   p<sub>c</sub> + 60 = 2Q → p<sub>c</sub> = 2Q − 60.

2. Set this equal to demand:
   200 − 2Q = 2Q − 60 → 260 = 4Q → **Q = 65**.

3. **Price consumers pay:** p<sub>c</sub> = 200 − 2(65) = 200 − 130 = **70**.

4. **Price producers pocket:** 70 + 60 = **130** (check: 2Q = 2·65 = 130 ✓).

5. **Cost to government:** subsidy × quantity = 60 × 65 = **3,900**.

**✅ Answer:** **Q = 65**, consumers pay **70**, producers pocket **130**, government spends **3,900**.

---

### Q2 C — The optimal subsidy (Pigouvian)

> **C.** A former IBP student, now a renowned economist, collects data and finds out that the marginal externality benefit from each person getting vaccinated is actually *MB<sub>E</sub> = 40*. What would be the optimal social quantity and price of vaccines if citizens fully internalized this positive externality of 40 per vaccine in their demand, and no subsidies were provided? Based on your answer, do you think that the government subsidy at point B was too high or too low? How much more (or less) would the government spend in subsidies relative to what you found at point B if it adjusted the subsidy to its optimal level?

**What it's asking:** a **positive** externality means true social benefit sits **above** private demand by MB<sub>E</sub> = 40. Add 40 to demand (the "social demand"), find the socially optimal quantity, then compare to part B.

**Steps.**

1. **Social (internalized) demand** = private demand + external benefit:
   p = (200 − 2Q) + 40 = 240 − 2Q.

2. Set equal to supply:
   240 − 2Q = 2Q → 240 = 4Q → **Q\* = 60**. Price = 2(60) = **120**.

3. **Was B too high or too low?** Part B's subsidy of 60 produced Q = 65. The optimal quantity is only **60**. Since 65 > 60, the subsidy **overshot → it was too HIGH.**

4. **Optimal subsidy size:** the right Pigouvian subsidy just equals the externality, **s\* = MB<sub>E</sub> = 40** (check: p<sub>c</sub> = 2Q − 40, set 200 − 2Q = 2Q − 40 → Q = 60 ✓).

5. **Spending comparison:**
   - At B: 60 × 65 = 3,900.
   - Optimal: 40 × 60 = 2,400.
   - Difference: 3,900 − 2,400 = **1,500 less**.

**✅ Answer:** Optimal **Q = 60, price = 120**. The point-B subsidy was **too high** (it pushed quantity to 65 instead of 60). At the optimal subsidy (s = 40) the government would spend **2,400 — i.e. 1,500 less** than the 3,900 it spent at B.

---

### Q2 D — Negative externality: tax vs monopoly

> **D.** In Danesia there is another perfectly competitive market, this time for sugary beverages. The inverse demand is *p = 1200 − 4Q* and the inverse supply is *p = 2Q*. Sugar consumption imposes a negative externality on society, and the marginal cost of this externality for society is estimated to be *MC<sub>E</sub> = 480* (e.g. each unit produced generates a damage of 480). The government is considering two alternative options to correct the negative externality: First, imposing a tax of *τ = 480* on consumers to correct this negative externality. Second, transforming this market into a monopoly, where the monopolist would still have the same marginal cost curve *MC = p = 2Q*. Which of the two options would generate the lowest amount of sugary beverages (please provide numerical answers)?

**What it's asking:** compute the quantity under (1) a τ = 480 consumer tax and (2) a profit-maximizing monopoly, then compare.

**Steps.**

1. **Option 1 — tax of 480 on consumers.** Consumers' willingness to pay is p = 1200 − 4Q, but producers only receive price minus the tax. Producers supply where what they receive equals marginal cost:
   (1200 − 4Q) − 480 = 2Q → 720 = 6Q → **Q = 120**.

2. **Option 2 — monopoly.** Monopolist sets MR = MC.
   - TR = p·Q = (1200 − 4Q)Q = 1200Q − 4Q² → MR = 1200 − 8Q.
   - MC = 2Q.
   - Set equal: 1200 − 8Q = 2Q → 1200 = 10Q → **Q = 120**.

3. **Compare:** both give exactly **Q = 120**.

**✅ Answer:** Both options cut output to the **same level, Q = 120** — neither produces less than the other. (Nice result: a correctly-sized tax and the monopoly's own markup happen to restrict quantity by the same amount here.)

---

### Q2 E — Public-goods game: improving contributions

> *(After the public-goods experiment, Figure 1.)* **E.** First, provide two examples of your choice that we discussed in class of how we could modify this game to improve contributions to the public good. Then for each example, concisely provide a counterargument for why such modification could fail to improve cooperation.

**What it's asking:** a short discussion — two realistic design changes and why each might not work.

**Model answer (pick any two):**

1. **Allow peer punishment** (let players pay a small cost to punish free-riders).
   - *Why it helps:* fear of punishment raises contributions, as seen in Fehr–Gächter experiments.
   - *Counterargument:* punishment is itself costly (a "second-order free-rider problem" — who pays to punish?), and can trigger **retaliation / anti-social punishment**, destroying the welfare gains.

2. **Allow communication / non-binding pledges before each round.**
   - *Why it helps:* talking builds trust and coordinates on high contributions.
   - *Counterargument:* talk is **cheap** — pledges aren't enforceable, so players can promise high and then free-ride, especially in the **last round**.

*(Other valid pairs: smaller groups — but may not scale; repeated play with reputation — but endgame effect means defection in the final round; raising the multiplier — but free-riding stays individually rational as long as the private return per dollar is below 1.)*

---

## Question 3 — Game theory (Robin & Cecilia) + experiments

The payoff matrix (first number = Robin, the row player; second = Cecilia, the column player):

| Robin ↓ / Cecilia → | **HIGH** | **LOW** |
|---|---|---|
| **HIGH** | 50, 50 | 20, 5 |
| **LOW** | 5, 20 | 20, 20 |
| **STAY OUT** | 0, 200 | 0, 20 |

---

### Q3 A — Pure-strategy Nash equilibria

> **A.** Are there any Nash equilibria in pure strategies? If so, find them.

**What it's asking:** find every cell where **neither player wants to switch** given what the other does. Method: underline each player's best response, a cell with both underlined is a Nash equilibrium.

**Steps.**

1. **Robin's best response** (look down each of Cecilia's columns, pick Robin's highest first-number):
   - If Cecilia = HIGH: Robin gets 50 / 5 / 0 → best is **HIGH**.
   - If Cecilia = LOW: Robin gets 20 / 20 / 0 → best is **HIGH or LOW** (tie).

2. **Cecilia's best response** (look across each of Robin's rows, pick her highest second-number):
   - If Robin = HIGH: 50 / 5 → best is **HIGH**.
   - If Robin = LOW: 20 / 20 → best is **HIGH or LOW** (tie).
   - If Robin = STAY OUT: 200 / 20 → best is **HIGH**.

3. **Match them up** (both playing a best response):
   - **(HIGH, HIGH):** Robin's best to HIGH is HIGH ✓, Cecilia's best to HIGH is HIGH ✓ → **Nash**.
   - **(LOW, LOW):** Robin's best to LOW includes LOW ✓, Cecilia's best to LOW includes LOW ✓ → **Nash**.
   - All other cells fail at least one side.

**✅ Answer:** Two pure-strategy Nash equilibria: **(HIGH, HIGH) = (50, 50)** and **(LOW, LOW) = (20, 20)**.

---

### Q3 B — The government rewrites the payoffs to the social surplus

> **B.** The government would like to maximize the social surplus (the sum of both their payoffs). What would be the government preferred combination of actions of Robin and Cecilia? Now imagine that for each possible combination of actions, the government can induce both players to value outcomes by the sum of their individual payoffs, effectively making each player's payoff equal to the total surplus for that outcome (For example, when (HIGH, HIGH), their respective payoffs would become (100, 100)). Represent the new matrix. Will the government succeed in making his preferred outcome the only Nash equilibrium? Motivate your answer.

**What it's asking:** replace every payoff with the **sum** of the two original payoffs, find which cell gives the biggest surplus (the government's goal), then check whether it's the *only* Nash equilibrium of the new game.

**Steps.**

1. **Surplus in each cell** (add the two original numbers):

| Robin ↓ / Cecilia → | **HIGH** | **LOW** |
|---|---|---|
| **HIGH** | 100, 100 | 25, 25 |
| **LOW** | 25, 25 | 40, 40 |
| **STAY OUT** | 200, 200 | 20, 20 |

2. **Government's preferred outcome** = highest surplus = **(STAY OUT, HIGH) = 200**.

3. **Find the Nash equilibria of the new game** (same best-response method):
   - Robin, if Cecilia = HIGH: 100 / 25 / 200 → best **STAY OUT**. If Cecilia = LOW: 25 / 40 / 20 → best **LOW**.
   - Cecilia, if Robin = HIGH: best HIGH; if Robin = LOW: best LOW; if Robin = STAY OUT: best HIGH.
   - Matching: **(STAY OUT, HIGH) = 200** ✓ and **(LOW, LOW) = 40** ✓ are both Nash.

**✅ Answer:** The government prefers **(STAY OUT, HIGH)**, surplus 200. But even after rewriting the payoffs there are **still two Nash equilibria** — (STAY OUT, HIGH) *and* (LOW, LOW). So the government does **NOT** succeed in making its preferred outcome the *only* equilibrium; players could still get stuck in (LOW, LOW).

---

### Q3 C — Cecilia's credible transfers

> **C.** The government plan is abandoned, so both Robin and Cecilia are back to caring only to their own payoff. But Cecilia decides to take matters in her own hands. Before the game is played, for each possible action of Robin, Cecilia can now commit to transfer a sum to Robin from her own payoff. [...] Is there any promise(s) that she could make to Robin that would ensure that there is only one Nash equilibrium, and that such NE maximizes both her own payoffs and the social surplus? Show the new matrix.

**What it's asking:** can Cecilia, by promising to pay Robin for choosing a particular action, engineer a **unique** equilibrium that is best for her **and** maximises total surplus?

**Key observation.** Look back at the original payoffs. The outcome that gives the **highest social surplus (200)** is **(STAY OUT, HIGH)** — and that same cell also gives **Cecilia her personal maximum (200)**. So her selfish interest and the social optimum point to the *same* cell. She just has to make Robin willing to stay out.

**Steps.**

1. Right now, if Cecilia plays HIGH, Robin prefers HIGH (50) over STAY OUT (0). So he won't stay out on his own.

2. Cecilia **promises: "If you stay out, I transfer 51 to you from my payoff."** That makes STAY OUT worth 51 to Robin — more than HIGH (50) or LOW (anything ≤ 20). The new matrix (transfer applied only in the STAY OUT row):

| Robin ↓ / Cecilia → | **HIGH** | **LOW** |
|---|---|---|
| **HIGH** | 50, 50 | 20, 5 |
| **LOW** | 5, 20 | 20, 20 |
| **STAY OUT** | **51, 149** | **51, −31** |

3. Now **STAY OUT is Robin's best response no matter what Cecilia does** (51 beats everything in his column). Given Robin stays out, Cecilia prefers HIGH (149 > −31). → the **unique** Nash equilibrium is **(STAY OUT, HIGH)**.

4. Check the two goals: **social surplus** = 51 + 149 = **200** (the maximum — transfers just move money between them, they don't destroy surplus). **Cecilia's payoff** = 149, the best she can secure, since she only has to hand Robin a hair over his next-best option (50).

**✅ Answer:** **Yes.** By credibly promising to transfer just over 50 to Robin if he stays out, Cecilia makes **(STAY OUT, HIGH)** the **only** Nash equilibrium. It maximises the **social surplus (200)** and gives Cecilia the **highest payoff she can realistically keep (149)** — she captures the monopoly outcome by paying Robin just enough to step aside.

---

### Q3 D — Trading-pit game and a negative externality

> *(After the trading-pit experiment, Figure 2; predicted equilibrium price ≈ 0.98, quantity ≈ 40.)* **D.** Imagine that we modified this game by introducing a negative externality generated by buyers from consuming oranges. [...] Can you think of one example of how you could modify the rules of the game we played to ensure that less output is generated [...]? Describe in your own words which players do you think would react and how in practice.

**What it's asking:** a short discussion — one rule change that cuts quantity below 40, and who reacts.

**Model answer.** Add a **per-unit charge (a tax) on each orange a buyer buys**, equal to the external damage. This raises each buyer's effective cost of buying.

- **Who reacts and how:** the **marginal buyers** — those whose maximum willingness to pay sat **just above** the old equilibrium price of 0.98 — are the ones who drop out, because once the charge is added, oranges are no longer worth it to them. High-value buyers (willingness well above 0.98) still trade. The result is **fewer trades → quantity falls below 40**, closer to the socially efficient amount.
- *(Other valid rule changes: a hard cap on the number of trades allowed, or paying buyers a subsidy to **not** buy.)*

---

### Q3 E — Where to open the restaurant

> **E.** Imagine that you are a skilled chef who wants to open his restaurant. You can open it in Copenhagen, or a bit outside in smaller city between Copenhagen and Odense. What economic arguments would you make in favor and against opening in Copenhagen? Provide at least two in favor and two against.

**What it's asking:** a short economics discussion — two pros, two cons of the big-city location.

**Model answer.**

**In favour of Copenhagen:**
1. **Bigger market / higher demand** — more residents and tourists means more potential customers and higher willingness to pay.
2. **Agglomeration benefits** — easy access to skilled chefs and waiters, specialised suppliers, and a food-scene reputation that attracts diners.

**Against Copenhagen:**
1. **Higher costs** — rent and wages are far higher, squeezing profit margins.
2. **Tougher competition** — many established restaurants means it's harder to stand out and easier to be undercut; a smaller city might let you be the only quality option (local market power).

**✅ Answer:** At least two of each, as above — the trade-off is **bigger demand & agglomeration** vs **higher costs & fiercer competition.**
