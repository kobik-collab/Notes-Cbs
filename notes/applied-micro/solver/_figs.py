"""Draw the solver's own diagrams (game theory) into solver/fig/.  Run: python3 notes/applied-micro/solver/_figs.py"""
import os, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig"); os.makedirs(OUT, exist_ok=True)
BLUE, ORANGE, GREEN, GREY, INK = "#2c6aa8", "#c26a00", "#2f9e5b", "#9aa5b1", "#1a1a1a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13})

def matrix(ax, rows, cols, cells, rowname, colname, under=(), green=(), strike=None, faded=(), title=None):
    """cells[r][c] = (u_row, u_col) as strings. under = {(r,c,0|1)}; green = {(r,c)}; strike = {('r',i)|('c',j): step}"""
    R, C = len(rows), len(cols); w, h = 1.6, 0.9
    ax.set_xlim(-1.6, C * w + 0.2); ax.set_ylim(-0.5, R * h + 1.25); ax.axis("off"); ax.set_aspect("equal")
    ax.text(C * w / 2, R * h + 1.0, colname, ha="center", va="center", fontsize=13, color=ORANGE, weight="bold")
    ax.text(-1.45, R * h / 2, rowname, ha="center", va="center", rotation=90, fontsize=13, color=BLUE, weight="bold")
    for j, c in enumerate(cols): ax.text(j * w + w / 2, R * h + 0.35, c, ha="center", va="center", fontsize=13, weight="bold", color=ORANGE)
    for i, r in enumerate(rows): ax.text(-0.45, (R - 1 - i) * h + h / 2, r, ha="center", va="center", fontsize=13, weight="bold", color=BLUE)
    for i in range(R):
        for j in range(C):
            x, y = j * w, (R - 1 - i) * h
            fc = "#e3f5ea" if (i, j) in green else ("#f1f3f5" if (i, j) in faded else "white")
            ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec="#9aa5b1", lw=1.4))
            u1, u2 = cells[i][j]
            ax.text(x + w / 2 - 0.12, y + h / 2, u1, ha="right", va="center", color=BLUE, fontsize=14, weight="bold")
            ax.text(x + w / 2, y + h / 2, ",", ha="center", va="center", color=INK, fontsize=14)
            ax.text(x + w / 2 + 0.12, y + h / 2, u2, ha="left", va="center", color=ORANGE, fontsize=14, weight="bold")
            if (i, j, 0) in under: ax.plot([x + w / 2 - 0.12 - 0.11 * len(u1) - 0.05, x + w / 2 - 0.1], [y + h / 2 - 0.22] * 2, color=BLUE, lw=2.4)
            if (i, j, 1) in under: ax.plot([x + w / 2 + 0.1, x + w / 2 + 0.12 + 0.11 * len(u2) + 0.05], [y + h / 2 - 0.22] * 2, color=ORANGE, lw=2.4)
    for (kind, k), step in (strike or {}).items():
        if kind == "r":
            y = (R - 1 - k) * h + h / 2; ax.plot([-0.2, C * w + 0.05], [y, y], color="#d64545", lw=3, alpha=.85)
            ax.text(C * w + 0.12, y, f"{step}", ha="left", va="center", color="white", fontsize=11, weight="bold",
                    bbox=dict(boxstyle="circle,pad=0.25", fc="#d64545", ec="none"))
        else:
            x = k * w + w / 2; ax.plot([x, x], [-0.1, R * h + 0.08], color="#d64545", lw=3, alpha=.85)
            ax.text(x, -0.32, f"{step}", ha="center", va="center", color="white", fontsize=11, weight="bold",
                    bbox=dict(boxstyle="circle,pad=0.25", fc="#d64545", ec="none"))
    if title: ax.set_title(title, fontsize=13, color=INK, pad=4)

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=170, bbox_inches="tight", facecolor="white"); plt.close(fig); print("wrote", name)

# ---------- g-mixed (a): the letters matrix, shown BEFORE the steps
fig, a1 = plt.subplots(figsize=(7.2, 3.9))
matrix(a1, ["Up (p)", "Down (1−p)"], ["Left (q)", "Right (1−q)"], [[("a", "e"), ("b", "f")], [("c", "g"), ("d", "h")]],
       "Row player", "Column player", title="Give every payoff a letter")
a1.text(1.6, -0.75, "Blue = row player's payoffs (a, b, c, d)   ·   Orange = column player's (e, f, g, h)", ha="center", va="top", fontsize=11, color=INK)
save(fig, "g-mixed-letters.png")

# ---------- g-mixed (b): the payoff-lines graph (Ralf vs Camilla), shown AFTER the steps
q = [0, 1]; up = [2, 4]; down = [3, 2]   # Up: 4q + 2(1−q) = 2 + 2q ; Down: 2q + 3(1−q) = 3 − q
fig, a2 = plt.subplots(figsize=(7.6, 4.4))
a2.plot(q, up, color=BLUE, lw=3, label="Ralf plays Up:  2 + 2q"); a2.plot(q, down, color=ORANGE, lw=3, label="Ralf plays Down:  3 − q")
a2.plot([1/3], [8/3], "o", color=INK, ms=9); a2.axvline(1/3, color=GREY, ls="--", lw=1.4)
a2.annotate("lines cross: Ralf is indifferent\n→ q* = 1/3", xy=(1/3, 8/3), xytext=(0.40, 1.72), fontsize=11.5, arrowprops=dict(arrowstyle="->", color=INK))
a2.text(0.08, 2.15, "Down better", color=ORANGE, fontsize=11); a2.text(0.72, 3.15, "Up better", color=BLUE, fontsize=11)
a2.set_xlabel("q = chance Camilla plays Left"); a2.set_ylabel("Ralf's expected payoff"); a2.set_xlim(0, 1); a2.set_ylim(1.5, 4.2)
a2.set_xticks([0, 1/3, 0.5, 1]); a2.set_xticklabels(["0", "1/3", "½", "1"]); a2.legend(loc="upper left", fontsize=10.5, frameon=False)
a2.set_title("Exam example (Retake 2024/25): the q where the lines cross", fontsize=12.5); a2.spines[["top", "right"]].set_visible(False)
save(fig, "g-mixed.png")

# ---------- g-br: same lines, marker at q = ½
fig, ax = plt.subplots(figsize=(7.5, 4.4))
ax.plot(q, up, color=BLUE, lw=3, label="Up:  2 + 2q"); ax.plot(q, down, color=ORANGE, lw=3, label="Down:  3 − q")
ax.axvline(0.5, color=INK, lw=1.6, ls=":"); ax.plot([0.5, 0.5], [3, 2.5], "o", color=INK, ms=8)
ax.annotate("at q = ½:  Up = 3 > Down = 2.5\n→ Ralf plays Up", xy=(0.5, 3), xytext=(0.56, 3.7), fontsize=11.5, arrowprops=dict(arrowstyle="->", color=INK))
ax.set_xlabel("q = chance Camilla plays Left"); ax.set_ylabel("Ralf's expected payoff"); ax.set_xlim(0, 1); ax.set_ylim(1.5, 4.2)
ax.set_xticks([0, 1/3, 0.5, 1]); ax.set_xticklabels(["0", "1/3", "½", "1"]); ax.legend(loc="upper left", frameon=False)
ax.set_title("Best reply to a 50-50 mix: read off the higher line", fontsize=13); ax.spines[["top", "right"]].set_visible(False)
save(fig, "g-br.png")

# ---------- g-pure: Retake 2025/26 with underlined best responses
fig, ax = plt.subplots(figsize=(6.6, 3.6))
matrix(ax, ["Up", "Down"], ["Left", "Right"], [[("9", "9"), ("0", "7")], [("7", "0"), ("8", "8")]], "Ron", "Chris",
       under={(0, 0, 0), (1, 1, 0), (0, 0, 1), (1, 1, 1)}, green={(0, 0), (1, 1)},
       title="Underline each player's best reply → both underlined = NE")
ax.text(1.6, -0.75, "Green cells = Nash equilibria: (Up, Left) and (Down, Right)", ha="center", fontsize=11.5, color=GREEN, weight="bold")
save(fig, "g-pure.png")

# ---------- g-ide: Regular 2025/26 4x4, crossed out in order
cells = [[("2", "2"), ("2", "4"), ("3", "4"), ("1", "2")], [("0", "2"), ("3", "4"), ("2", "4"), ("2", "0")],
         [("4", "1"), ("0", "5"), ("0", "2"), ("2", "0")], [("1", "5"), ("1", "4"), ("0", "0"), ("4", "2")]]
fig, ax = plt.subplots(figsize=(8, 5.4))
matrix(ax, ["X", "Y", "Z", "Q"], ["A", "B", "C", "D"], cells, "Rita", "Carl",
       strike={("c", 3): 1, ("r", 3): 2, ("c", 0): 3, ("r", 2): 4}, green={(0, 1), (0, 2), (1, 1), (1, 2)},
       title="Cross out in order ①–④; the green block survives")
ax.text(3.2, -0.9, "① D < B for Carl   ② Q < X for Rita   ③ A < B for Carl   ④ Z < X for Rita", ha="center", fontsize=11, color="#d64545")
save(fig, "g-ide.png")

# ---------- g-sequential: entry game tree
fig, ax = plt.subplots(figsize=(8, 5.4)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(-1.3, 6)
def node(x, y, label, c=INK): ax.add_patch(FancyBboxPatch((x - 0.85, y - 0.32), 1.7, 0.64, boxstyle="round,pad=0.05", fc="white", ec=c, lw=2)); ax.text(x, y, label, ha="center", va="center", fontsize=12, weight="bold", color=c)
def edge(x0, y0, x1, y1, label, chosen):
    ax.plot([x0, x1], [y0, y1], color=GREEN if chosen else GREY, lw=4 if chosen else 1.8, ls="-" if chosen else "--", zorder=0)
    ax.text((x0 + x1) / 2 + (0.15 if x1 > x0 else -0.15), (y0 + y1) / 2 + 0.15, label, ha="left" if x1 > x0 else "right", fontsize=12, color=GREEN if chosen else GREY, weight="bold" if chosen else "normal")
node(5, 5.3, "Entrant", BLUE); node(7.5, 3.2, "Incumbent", ORANGE)
edge(5, 5.0, 2.5, 3.2, "Out", False); edge(5, 5.0, 7.5, 3.5, "In", True)
edge(7.5, 2.9, 6.0, 1.0, "Fight", False); edge(7.5, 2.9, 9.0, 1.0, "Accommodate", True)
ax.text(2.5, 2.9, "(0, 10)", ha="center", fontsize=13); ax.text(6.0, 0.6, "(−2, 2)", ha="center", fontsize=13); ax.text(9.0, 0.6, "(3, 5)", ha="center", fontsize=13, weight="bold", color=GREEN)
ax.text(0.2, -0.15, "① Last mover first: Incumbent picks 5 > 2 → Accommodate\n② Entrant then compares In (3) vs Out (0) → In", fontsize=11.5, va="top")
ax.set_title("Solve from the end (backward induction)", fontsize=13)
save(fig, "g-sequential.png")

# ---------- externality graphs: D, S, shifted curve, market vs social point, DWL triangle
from matplotlib.patches import Polygon
def ext_graph(name, a, b, e, f, which, delta, title, qmax, ymin=0, ymax=None, extra=None):
    """demand p = a − bQ, supply p = e + fQ; which = 'D' or 'S' curve shifted by delta (+ up, − down)."""
    D = lambda q: a - b * q; S = lambda q: e + f * q
    if which == "D": Dn = lambda q: a + delta - b * q; Sn = S
    else: Dn = D; Sn = lambda q: e + delta + f * q
    qm = (a - e) / (b + f); pm = D(qm)
    if which == "D": qs = (a + delta - e) / (b + f); ps = S(qs)
    else: qs = (a - e - delta) / (b + f); ps = D(qs)
    fig, ax = plt.subplots(figsize=(7.4, 5.1)); q = [0, qmax]
    ax.plot(q, [D(x) for x in q], color=BLUE, lw=2.6, label="Demand (private)")
    ax.plot(q, [S(x) for x in q], color=ORANGE, lw=2.6, label="Supply (private)")
    if which == "D": ax.plot(q, [Dn(x) for x in q], color=BLUE, lw=2.2, ls="--", label=f"Demand incl. external effect ({'+' if delta > 0 else '−'}{abs(delta):g})")
    else: ax.plot(q, [Sn(x) for x in q], color=ORANGE, lw=2.2, ls="--", label=f"Supply incl. external effect ({'+' if delta > 0 else '−'}{abs(delta):g})")
    top, bot = (Dn(qm), Sn(qm))
    ax.add_patch(Polygon([(qs, ps), (qm, top), (qm, bot)], closed=True, fc="#e05252", alpha=.28, ec="#c03030", lw=1.2))
    yr = (ymax or a * 1.12) - ymin; cx, cy = (2 * qm + qs) / 3, (top + bot + ps) / 3
    over = qm > qs   # negative externality: too much traded
    base, height = abs(qm - qs), abs(top - bot); dwl = 0.5 * base * height
    fmt = lambda v: f"{v:g}" if v >= 0 else f"(−{abs(v):g})"
    # height: vertical side at Q_market
    hx = qm + (0.015 if over else -0.015) * qmax
    ax.annotate("", xy=(hx, top), xytext=(hx, bot), arrowprops=dict(arrowstyle="<->", color="#7a1f1f", lw=1.6))
    ax.text(hx + (0.012 if over else -0.012) * qmax, (top + bot) / 2, f"height = {fmt(max(top, bot))} − {fmt(min(top, bot))} = {fmt(height)}",
            ha="left" if over else "right", va="center", fontsize=9.5, color="#7a1f1f", weight="bold")
    # base: horizontal width from Q_social to Q_market, drawn just below the triangle
    by = min(top, bot, ps) - 0.05 * yr
    ax.annotate("", xy=(qs, by), xytext=(qm, by), arrowprops=dict(arrowstyle="<->", color="#7a1f1f", lw=1.6))
    ax.text((qs + qm) / 2, by - 0.035 * yr, f"base = {fmt(max(qm, qs))} − {fmt(min(qm, qs))} = {fmt(base)}", ha="center", va="top", fontsize=9.5, color="#7a1f1f", weight="bold")
    ax.annotate("DWL", xy=(cx, cy),
                xytext=(qs - 0.20 * qmax, min(top, bot, ps) - 0.04 * yr) if over else (qs + 0.06 * qmax, max(top, bot) + 0.10 * yr),
                color="#a02020", weight="bold", fontsize=11.5, arrowprops=dict(arrowstyle="->", color="#a02020"))
    title = title + f"\nDWL = ½ · base · height = ½ · {fmt(base)} · {fmt(height)} = {fmt(dwl)}"
    ax.plot([qm], [pm], "o", color=INK, ms=7); ax.plot([qs], [ps], "o", color=GREEN, ms=8)
    ax.annotate(f"market: Q = {qm:g}", xy=(qm, pm), xytext=(14, 22) if over else (-150, 18), textcoords="offset points", fontsize=10.5)
    ax.annotate(f"social optimum: Q = {qs:g}", xy=(qs, ps), xytext=(-185, 14) if over else (10, -20), textcoords="offset points", fontsize=10.5, color=GREEN, weight="bold")
    ax.axvline(qm, color=GREY, ls=":", lw=1); ax.axvline(qs, color=GREEN, ls=":", lw=1)
    if extra: extra(ax)
    ax.set_xlim(0, qmax); ax.set_ylim(ymin, ymax or a * 1.12); ax.set_xlabel("Q"); ax.set_ylabel("p")
    ax.set_title(title, fontsize=12.5); ax.legend(loc="upper right", fontsize=9.5, frameon=False); ax.spines[["top", "right"]].set_visible(False)
    save(fig, name)

ext_graph("ext-neg-cons.png", 150, 3, 10, 1, "D", -20, "Negative consumption externality: demand shifts DOWN by MC_E = 20", 50)
ext_graph("ext-neg-prod.png", 150, 3, 10, 1, "S", +20, "Negative production externality: supply shifts UP by MC_E = 20", 50)
ext_graph("ext-pos-cons.png", 150, 3, 10, 1, "D", +20, "Positive consumption externality: demand shifts UP by MB_E = 20", 50, ymax=190)
ext_graph("ext-pos-prod.png", 150, 3, 10, 1, "S", -20, "Positive production externality: supply shifts DOWN by MB_E = 20", 50, ymin=-15)
def _vac(ax):
    ax.axvline(65, color="#7a3db8", ls="--", lw=1.4); ax.text(65.5, 20, "subsidy of 60 → Q = 65\n(too much)", color="#7a3db8", fontsize=10)
ext_graph("ext-pos-vaccines.png", 200, 2, 0, 2, "D", +40, "Vaccines (exam 2024/25): demand + MB_E = 40", 100, ymax=260, extra=_vac)
ext_graph("ext-neg-sugar.png", 1200, 4, 0, 2, "D", -480, "Sugary drinks (exam 2024/25): demand − MC_E = 480", 300, ymin=-320)
