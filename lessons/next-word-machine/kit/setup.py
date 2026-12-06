"""Draw HER's table set-up to scale: python3 setup.py -> setup.html.
Uses the same 19 cards as build.py, so brick counts per cup are the real ones."""
import contextlib, io
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
    import build
from build import CARDS, COLOURS, BRICKS, board_svg

PX = 16                     # pixels per centimetre in the drawings
CELL, CUP = 5.0, 4.4        # egg-tray cell pitch and cup opening (cm, typical 30-egg pulp tray)
B1, BH = 0.8, 0.96          # LEGO stud pitch and brick height (cm)
MAXB = max(len(c["moves"]) for c in CARDS)
assert MAXB == 4 and sum(BRICKS.values()) == 47

# tray layout: 6 columns x 5 rows; row 1 = HER's 1st move + jail, rows 2-3 = 2nd move, rows 4-5 = 3rd move
SLOTS = {}
SLOTS.update({1: (0, 0), 2: (1, 0)})
for i, n in enumerate(range(3, 13)):
    SLOTS[n] = (i % 6, 1 + i // 6)
for i, n in enumerate(range(13, 20)):
    SLOTS[n] = (i % 6, 3 + i // 6)
JAIL = (5, 0)


def brick(x, y, w, d, colour, s=PX):
    """Top view of a w x d brick at (x, y) cm."""
    out = [f'<rect x="{x * s}" y="{y * s}" width="{w * B1 * s}" height="{d * B1 * s}" rx="2" fill="{colour}" stroke="#0004"/>']
    for i in range(w):
        for j in range(d):
            out.append(f'<circle cx="{(x + (i + .5) * B1) * s}" cy="{(y + (j + .5) * B1) * s}" r="{.24 * s}" fill="#fff3" stroke="#0002"/>')
    return "".join(out)


def tray():
    W = 6 * CELL
    H = 5 * CELL
    g = [f'<rect x="0" y="0" width="{W * PX}" height="{H * PX}" rx="10" fill="#cdbfa6"/>']
    band = ["HER’s 1st move", "HER’s 2nd move", "", "HER’s 3rd move", ""]
    for r in range(5):
        for c in range(6):
            cx, cy = (c + .5) * CELL, (r + .5) * CELL
            g.append(f'<circle cx="{cx * PX}" cy="{cy * PX}" r="{CUP / 2 * PX}" fill="#b9a988" stroke="#a8977a" stroke-width="2"/>')
    for n, (c, r) in SLOTS.items():
        cx, cy = (c + .5) * CELL, (r + .5) * CELL
        k = len(CARDS[n - 1]["moves"])
        pos = [(-1.65, -1.65), (.05, -1.65), (-1.65, .05), (.05, .05)]
        for i in range(k):
            g.append(brick(cx + pos[i][0], cy + pos[i][1], 2, 2, COLOURS[i][1]))
        g.append(f'<g class="cup" data-n="{n}"><circle cx="{cx * PX}" cy="{cy * PX}" r="{CUP / 2 * PX}" fill="transparent" stroke="transparent" stroke-width="4"/>'
                 f'<text x="{(cx - CUP / 2 + .1) * PX}" y="{(cy - CUP / 2 + .55) * PX}" class="num">{n}</text></g>')
    jc, jr = JAIL
    g.append(f'<text x="{(jc + .5) * CELL * PX}" y="{(jr + .5) * CELL * PX + 5}" text-anchor="middle" class="jail">jail</text>')
    for r, label in enumerate(band):
        if label:
            g.append(f'<text x="{-8}" y="{(r + .5) * CELL * PX}" text-anchor="end" class="band">{label}</text>')
    return W, H, "".join(g)


def big_cup(kind, w, d, count, title):
    """Top view of one cup (opening CUP cm) with `count` bricks of w x d studs, packed in rows."""
    s = 26
    R = CUP / 2
    g = [f'<circle cx="{R * s}" cy="{R * s}" r="{R * s}" fill="#b9a988" stroke="#a8977a" stroke-width="3"/>',
         f'<circle cx="{R * s}" cy="{R * s}" r="{1.5 * s}" fill="#a99877"/>']
    bw, bd = w * B1, d * B1
    per_row = max(1, int((CUP - .6) // bw))
    rows = (count + per_row - 1) // per_row
    x0 = R - per_row * bw / 2
    y0 = R - rows * bd / 2
    for i in range(count):
        x = x0 + (i % per_row) * bw
        y = y0 + (i // per_row) * bd
        g.append(brick(x, y, w, d, COLOURS[i % 4][1], s))
    return (f'<figure class="cupfig"><svg viewBox="-4 -4 {CUP * s + 8} {CUP * s + 8}" width="{CUP * s * .9}">{"".join(g)}</svg>'
            f'<figcaption><b>{title}</b><br>{kind}</figcaption></figure>')


tw, th, tray_svg = tray()
cards_mini = "".join(
    f'<div class="mc" data-n="{i + 1}"><b>{i + 1}</b>{board_svg(c["board"], c["moves"], 46)}</div>' for i, c in enumerate(CARDS))
example = build.card_html(7, CARDS[6])
order = sorted(BRICKS.items(), key=lambda kv: [c[0] for c in COLOURS].index(kv[0]))
bricks_line = ", ".join(f"<b>{k} {name}</b>" for name, k in order)

html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>HER on the table: set-up</title><style>
:root{{--ink:#1d2a22;--soft:#5b6b60;--leaf:#2e8b4f;--paper:#fffdf7;--line:#d9d4c3}}
*{{box-sizing:border-box}}body{{margin:0;background:#efeadb;color:var(--ink);font:16px/1.5 "Avenir Next","Segoe UI",sans-serif}}
header{{background:var(--leaf);color:#fff;padding:20px max(4vw,16px)}}header h1{{margin:0;font-size:28px}}header p{{margin:4px 0 0;opacity:.92}}
main{{max-width:1100px;margin:0 auto;padding:18px 16px 60px}}
section{{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:22px 26px;margin:16px 0}}
h2{{margin:0 0 10px;font-size:22px}}.soft{{color:var(--soft);font-size:14px}}
.table{{display:flex;gap:28px;flex-wrap:wrap;align-items:flex-start;justify-content:center;background:#8b6a4a;border-radius:12px;padding:26px 20px 26px 130px}}
.num{{font:700 13px sans-serif;fill:#3b2f1f}}.jail{{font:700 14px sans-serif;fill:#3b2f1f}}.band{{font:700 12px sans-serif;fill:#f4ead7}}
.cup{{cursor:pointer}}.cup:hover circle,.cup.on circle{{stroke:#ffd23f}}
.sheet{{background:#fff;width:{21 * PX * .62}px;padding:8px;border-radius:2px;box-shadow:0 2px 6px #0005}}
.sheet h4{{margin:0 0 4px;font-size:11px;color:var(--soft)}}
.mcards{{display:grid;grid-template-columns:repeat(3,1fr);gap:3px}}.mc{{border:1px dashed #aaa;padding:2px;font-size:9px;text-align:center}}.mc b{{display:block}}
.mc.on{{outline:3px solid #ffd23f}}
.boardwrap{{background:#fff;padding:8px;border-radius:2px;box-shadow:0 2px 6px #0005;text-align:center;font-size:11px;color:var(--soft)}}
.cupfigs{{display:flex;gap:18px;flex-wrap:wrap}}.cupfig{{margin:0;text-align:center;font-size:13px;max-width:150px}}
.steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}.steps div{{background:#f3f7f1;border-radius:10px;padding:10px 12px}}
.steps b{{color:var(--leaf)}}
.hcard{{border:1.5px dashed #888;border-radius:8px;padding:8px;background:#fff;max-width:300px}}.hhead{{display:flex;justify-content:space-between;font-size:13px}}
.pics{{display:flex;align-items:center;gap:4px;margin:6px 0}}.or{{font-size:12px;color:var(--soft)}}.bricks{{font-size:12px;display:flex;gap:4px;align-items:center}}.bricks i{{width:14px;height:14px;border-radius:3px;display:inline-block}}
ul li{{margin:4px 0}}
</style></head><body>
<header><h1>HER on the table: how the pieces fit</h1><p>Weekends 7–8. Drawn to scale from the real 19 cards: a 30-egg tray, 2×2 LEGO bricks, the printed pages.</p></header>
<main>
<section><h2>The whole table</h2>
<p class="soft">Tap a cup to see its card. Each cup shows the bricks it starts with. The tray is 6 × 5 cells (about 30 × 25 cm here); 19 cells are cups, one is the jail for punished bricks, 10 stay empty.</p>
<div class="table">
<svg viewBox="-120 -6 {tw * PX + 126} {th * PX + 12}" width="{tw * PX + 126}" style="max-width:100%">{tray_svg}</svg>
<div class="sheet"><h4>Printed pages 6–7: the 19 cup cards (lie flat next to the tray)</h4><div class="mcards">{cards_mini}</div></div>
<div class="boardwrap">{board_svg(((("B",) * 3), (".",) * 3, ("W",) * 3), [], 150)}<br>Page 5: the board. Coins or paper pawns.</div>
</div></section>

<section><h2>One cup up close: what fits</h2>
<p><b>At most {MAXB} bricks go in one cup</b>, one for each move HER can make there, and never more: with Gardner’s rule bricks are only taken out (to the jail), never added. Most cups start with 2 or 3.</p>
<div class="cupfigs">
{big_cup("best: easy to grab with eyes closed, colour easy to see", 2, 2, 4, "2×2 bricks ✓")}
{big_cup("also fine", 1, 2, 4, "1×2 bricks ✓")}
{big_cup("works, but tiny: easy to drop and lose", 1, 1, 4, "1×1 bricks")}
{big_cup("too long: 4 will not lie flat", 2, 4, 2, "2×4 bricks ✗")}
</div>
<p class="soft">Sizes: a LEGO stud is 0.8 cm apart, so a 2×2 brick is 1.6 × 1.6 cm and a 2×4 is 3.2 × 1.6 cm. A pulp egg cell is about 4–4.5 cm across at the top and narrower at the bottom (typical size; measure yours). Four 2×2 bricks make a 3.2 cm square: they fit.</p>
<p><b>Shopping list:</b> {bricks_line} 2×2 bricks (47 in all), plus 3–4 spares of each colour.</p></section>

<section><h2>Card and cup work together</h2>
<div style="display:flex;gap:24px;flex-wrap:wrap;align-items:center">{example}
<p style="flex:1;min-width:240px">Cup 7 starts with 4 bricks: red, blue, yellow, green, one for each arrow. When the board looks like <i>either</i> picture, HER uses cup 7. If Eric draws yellow, HER plays the yellow arrow <b>on the picture that matches the board</b>.</p></div></section>

<section><h2>Glue, scissors, tape?</h2>
<ul><li><b>No glue.</b> Write the cup number on the rim of each cell with a crayon or marker. The cards stay on their printed page next to the tray: the number on each card matches the number on the cell.</li>
<li><b>Scissors: only for page 3 (the slips, weekend 2) and the paper pawns on page 5</b> (or use coins and skip cutting).</li>
<li><b>Tape:</b> optional, to hold the two card pages flat on the table.</li></ul></section>

<section><h2>One turn of HER</h2><div class="steps">
<div><b>1 · Find the cup.</b> Look at the board. Find the card that shows the same picture (or its mirror). Read its number.</div>
<div><b>2 · Draw.</b> Eyes closed, take one brick from that cup.</div>
<div><b>3 · Move.</b> Play the arrow of that colour on the matching picture. Put the brick on the tray rim next to its cup.</div>
<div><b>4 · After the game.</b> HER won: all bricks back in their cups. HER lost: only the brick of her <b>last</b> move goes to the jail.</div>
</div></section>
</main>
<script>
document.querySelectorAll('.cup').forEach(c=>c.addEventListener('click',()=>{{const n=c.dataset.n;
document.querySelectorAll('.cup,.mc').forEach(e=>e.classList.toggle('on',e.dataset.n===n));}}));
</script></body></html>"""
(Path(__file__).parent / "setup.html").write_text(html)
print("max bricks per cup", MAXB, "bricks", dict(BRICKS))
