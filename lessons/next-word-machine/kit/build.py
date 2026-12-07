"""Build the print sheets P1-P9 for The next-word machine: python3 build.py -> sheets.html.

Every table, slip, count and Hexapawn card is computed here from the story and the game rules. The sheets printed
 are frozen by hash (printed-sheets.sha256): the build fails if one of them changes."""
from collections import Counter, defaultdict
from html import escape
import hashlib
from pathlib import Path
import hexapawn as hx

HERE = Path(__file__).parent

# ---------- the story and its tables (same tokenisation as the prototype) ----------
STORY = ("Mowgli ran to the river. Baloo ran to the river. Bagheera ran to the trees. Mowgli climbed the trees. "
         "Baloo sat by the river. The river ran fast. Shere Khan sat in the trees. Mowgli saw Shere Khan. "
         "Bagheera slept in the trees.")
SENTENCES = [s.strip() + "." for s in STORY.split(".") if s.strip()]
END = "(end)"


def tokens(sentence):
    words = sentence.replace("Shere Khan", "Shere_Khan").rstrip(".").split()
    return [w.replace("_", " ") for w in words] + [END]


def key(word):
    return "the" if word == "The" else word


ORDER, ONE, TWO, STARTS = [], defaultdict(Counter), defaultdict(Counter), Counter()
for s in SENTENCES:
    ws = [key(w) for w in tokens(s)]
    STARTS[ws[0]] += 1
    for i, w in enumerate(ws[:-1]):
        if w not in ORDER:
            ORDER.append(w)
        ONE[w][ws[i + 1]] += 1
        if i >= 1:
            TWO[(ws[i - 1], w)][ws[i + 1]] += 1
BAGS = [w for w in ORDER if len(ONE[w]) > 1]          # rows with a real choice need a bag
WORDS = len(ORDER)

# facts the session cards state; fail the build if the story ever changes under them
assert ONE["the"] == Counter(river=4, trees=4)
assert ONE["river"] == Counter({END: 3, "ran": 1})
assert ONE["ran"] == Counter(to=3, fast=1)
assert ONE["Baloo"] == Counter(ran=1, sat=1) and "climbed" not in ONE["Baloo"]
assert TWO[("river", "ran")] == Counter(fast=1)
assert TWO[("the", "river")] == Counter({END: 3, "ran": 1})
assert all(ONE[a][b] for a, b in [("Bagheera", "slept"), ("slept", "in"), ("in", "the"), ("the", "river")])
assert WORDS == 16

# ---------- Hexapawn: 19 boxes, each card shows the position and its mirror ----------
def mirror(board):
    return tuple(tuple(row[::-1]) for row in board)


def all_positions():
    found = {}
    def walk(board, side, turn):
        legal = hx.moves(board, side)
        if side == hx.B and legal:
            found.setdefault(board, turn)
        for m in legal:
            after = hx.play(board, m)
            if not hx.wins(after, side):
                walk(after, hx.B if side == hx.W else hx.W, turn + 1)
    walk(hx.START, hx.W, 1)
    return found


COLOURS = [("red", "#d4322c", "R"), ("blue", "#1f6fd1", "B"), ("yellow", "#e0a800", "Y"), ("green", "#1f9a46", "G")]
CARDS = []
for board, turn in sorted(all_positions().items(), key=lambda kv: (kv[1], str(max(kv[0], mirror(kv[0]))))):
    canon = max(board, mirror(board))
    if any(c["board"] == canon for c in CARDS):
        continue
    CARDS.append({"board": canon, "turn": turn, "moves": hx.moves(canon, hx.B)})
assert len(CARDS[1]["moves"]) >= 2  # session 5 check: "blue from cup 2"
assert len(CARDS) == 19 and Counter(c["turn"] for c in CARDS) == Counter({2: 2, 4: 10, 6: 7})
assert max(len(c["moves"]) for c in CARDS) <= 4
BRICKS = Counter(COLOURS[i][0] for c in CARDS for i in range(len(c["moves"])))


def board_svg(board, moves, size=104):
    cell = size / 3
    parts = [f'<svg viewBox="-2 -2 {size + 4} {size + 4}" width="{size}" height="{size}" class="mini">']
    for r in range(3):
        for c in range(3):
            parts.append(f'<rect x="{c * cell}" y="{r * cell}" width="{cell}" height="{cell}" fill="#fff" stroke="#333" stroke-width="1"/>')
            x, y = c * cell + cell / 2, r * cell + cell / 2
            if board[r][c] == hx.B:
                parts.append(f'<circle cx="{x}" cy="{y}" r="{cell * .3}" fill="#222"/>')
            elif board[r][c] == hx.W:
                parts.append(f'<circle cx="{x}" cy="{y}" r="{cell * .3}" fill="#fff" stroke="#222" stroke-width="1.6"/>')
    for i, (r, c, nr, nc) in enumerate(moves):
        name, hexc, letter = COLOURS[i]
        x1, y1 = c * cell + cell / 2, r * cell + cell / 2
        x2, y2 = nc * cell + cell / 2, nr * cell + cell / 2
        dx, dy = x2 - x1, y2 - y1
        n = (dx * dx + dy * dy) ** .5
        ex, ey = x2 - dx / n * cell * .18, y2 - dy / n * cell * .18
        sx, sy = x1 + dx / n * cell * .22, y1 + dy / n * cell * .22
        px, py = -dy / n, dx / n
        head = f"{ex},{ey} {ex - dx / n * 9 + px * 5},{ey - dy / n * 9 + py * 5} {ex - dx / n * 9 - px * 5},{ey - dy / n * 9 - py * 5}"
        parts.append(f'<line x1="{sx}" y1="{sy}" x2="{ex - dx / n * 6}" y2="{ey - dy / n * 6}" stroke="{hexc}" stroke-width="4" stroke-linecap="round"/>'
                     f'<polygon points="{head}" fill="{hexc}"/>'
                     f'<text x="{ex + px * 11}" y="{ey + py * 11 + 4}" font-size="11" font-weight="800" fill="{hexc}" text-anchor="middle">{letter}</text>')
    parts.append("</svg>")
    return "".join(parts)


def mirror_moves(moves):
    return [(r, 2 - c, nr, 2 - nc) for r, c, nr, nc in moves]


def card_html(n, card):
    b, m = card["board"], card["moves"]
    pics = board_svg(b, m)
    if mirror(b) != b:
        pics += '<span class="or">or</span>' + board_svg(mirror(b), mirror_moves(m))
    bricks = " ".join(f'<i style="background:{COLOURS[i][1]}"></i>' for i in range(len(m)))
    her_move = {2: "1st", 4: "2nd", 6: "3rd"}[card["turn"]]
    return (f'<div class="hcard"><div class="hhead"><b>Cup {n}</b><span>HER\'s {her_move} move</span></div>'
            f'<div class="pics">{pics}</div><div class="bricks">Put in: {bricks} ({len(m)})</div></div>')


# ---------- small HTML helpers ----------
def tally(n):
    return "<span class=tl>" + "".join("<i></i>" for _ in range(n)) + "</span>"


def nexts(counter):
    return " &nbsp; ".join(f"<b>{escape(w)}</b> {tally(k)}" for w, k in counter.most_common())


def sheet(pid, title, body, note=""):
    return (f'<section class="sheet" id="{pid}"><div class="eyebrow">Print sheet {pid.upper()}</div><h2>{title}</h2>'
            f'{f"<p class=note>{note}</p>" if note else ""}{body}</section>')


# ---------- print sheets ----------
P1 = sheet("p1", "The story", '<div class="story">' + "".join(f"<p>{escape(s)}</p>" for s in SENTENCES) + "</div>")
P2 = sheet("p2", "What came next? (empty table)",
    "<table class=tt><tr><th>Word</th><th>What came next, with a mark each time</th></tr>"
    + "".join(f"<tr><td>{escape(w)}</td><td></td></tr>" for w in ORDER) + "</table>",
    "Rules: “The” counts as “the”. “Shere Khan” is one word. A full stop is the word (end).")
P3 = sheet("p3", "Answer key for P2 (for the parent)",
    "<table class=tt><tr><th>Word</th><th>What came next</th></tr>"
    + "".join(f"<tr><td>{escape(w)}</td><td>{nexts(ONE[w])}</td></tr>" for w in ORDER) + "</table>"
    + f"<p>Sentence starts (for the start cup): {nexts(STARTS)}</p>")
slips = [("start", w) for w, k in STARTS.items() for _ in range(k)] + [(row, w) for row in BAGS for w, k in ONE[row].items() for _ in range(k)]
P4 = sheet("p4", f"Slips to cut ({len(slips)})",
    '<div class="slips">' + "".join(f'<div class="slip"><small>cup: {escape(r)}</small>{escape(w)}</div>' for r, w in slips) + "</div>",
    "Cut along the dashed lines. The small word says which cup the slip goes in.")
P5 = sheet("p5", "The rule card",
    '<ol class="rules"><li>Shake the <b>start</b> cup and draw a slip without looking. Write the word. Put the slip back.</li>'
    "<li>Look at the last word you wrote. Does it have a cup?</li>"
    "<li>If it has a cup: shake it, draw a slip without looking, read the new word, and put the slip back. "
    "If it has no cup: its row on sheet P2 has only one next word. That is the new word.</li>"
    "<li>If the new word is <b>(end)</b>, do not write it. Put a full stop. The sentence is finished.</li>"
    "<li>If not, write the new word and go back to step 2.</li></ol>")
blank_pairs = [("the", "river"), ("river", "ran"), ("ran", "to"), ("sat", "in")]
assert all(p in TWO for p in blank_pairs)
P6 = sheet("p6", "Two words back",
    "<p>Fill these rows from the story:</p><table class=tt><tr><th>Last two words</th><th>What came next</th></tr>"
    + "".join(f"<tr><td>{escape(a)} {escape(b)}</td><td></td></tr>" for a, b in blank_pairs) + "</table>"
    + "<h3>Key (fold this part under)</h3><table class=tt><tr><th>Last two words</th><th>What came next</th></tr>"
    + "".join(f"<tr><td>{escape(a)} {escape(b)}</td><td>{nexts(c)}</td></tr>" for (a, b), c in TWO.items()) + "</table>")
pawns = "".join('<div class="pawn b"></div>' for _ in range(3)) + "".join('<div class="pawn w"></div>' for _ in range(3))
P7 = sheet("p7", "Hexapawn: board, pawns and rules",
    '<div class="bigboard">' + "".join("<div></div>" for _ in range(9)) + "</div>"
    + f'<div class="pawns">{pawns}</div>'
    + '<ol class="rules"><li>White (you) starts at the bottom, black (HER) at the top. White moves first; then take turns.</li>'
      "<li>A pawn moves one square straight forward, only to an empty square.</li><li>A pawn takes an enemy pawn one square diagonally forward. The taken pawn leaves the board.</li>"
      "<li>You win if: a pawn reaches the far row, <i>or</i> you take all enemy pawns, <i>or</i> it is the enemy’s turn and they cannot move.</li></ol>")
P8 = sheet("p8", "The 19 cup cards for HER",
    '<div class="cards">' + "".join(card_html(i + 1, c) for i, c in enumerate(CARDS)) + "</div>",
    "Black = HER, white = you, as on the board seen from your side. If the board matches either picture, use that cup and play the arrow on <i>that</i> picture. Letters on the arrows: R red, B blue, Y yellow, G green.")
P9 = sheet("p9", "HER’s learning chart",
    '<div class="chart">' + "".join(f"<span>{i}</span>" for i in range(5, 55, 5)) + "</div>",
    "Start at the middle line on the left. After each game draw one step right: up if HER won, down if she lost.")

CSS = """
:root{--ink:#1d2a22;--soft:#5b6b60;--leaf:#2e8b4f;--sun:#f6c945;--paper:#fffdf7;--line:#d9d4c3}
*{box-sizing:border-box}body{margin:0;background:#efeadb;color:var(--ink);font:17px/1.55 "Avenir Next","Nunito","Segoe UI",sans-serif}
header{background:var(--leaf);color:#fff;padding:22px max(4vw,16px)}header h1{margin:0;font-size:30px}header p{margin:4px 0 0;opacity:.9}.dl a{color:#fff;font-weight:700}
nav{position:sticky;top:0;z-index:2;background:#f7f3e6;border-bottom:1px solid var(--line);padding:8px max(4vw,16px);display:flex;flex-wrap:wrap;gap:6px}
nav a{font-size:13px;text-decoration:none;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:99px;padding:3px 10px}
main{max-width:860px;margin:0 auto;padding:20px 16px 60px}
section{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:26px 30px;margin:18px 0}
.eyebrow{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--leaf);font-weight:700}
h2{margin:4px 0 12px;font-size:26px}h3{margin:22px 0 6px;font-size:18px}
.need{background:#f3f7f1;border-radius:10px;padding:10px 16px}.need ul{margin:4px 0}
.say{border-left:4px solid var(--sun);padding:4px 12px;font-style:italic;background:#fffbea}
.check{border:2px solid var(--leaf);border-radius:10px;padding:10px 16px;margin:12px 0}.ck{font-weight:800;color:var(--leaf);font-size:14px}
.check ol{margin:4px 0}details summary{cursor:pointer;color:var(--soft)}
.llm{margin-top:18px;font-size:14px;color:var(--soft);border-top:1px dashed var(--line);padding-top:10px}
.note{color:var(--soft);font-size:14px}.printans{display:none;font-size:13px;color:var(--soft)}
.intro li{margin:4px 0}
.story p{font-size:28px;line-height:1.6;margin:0 0 8px}
table.tt{border-collapse:collapse;width:100%}.tt th,.tt td{border:1px solid #999;padding:6px 10px;text-align:left;vertical-align:middle}.tt td:first-child{width:28%;font-weight:700}
#p2 .tt td{height:46px;font-size:20px}
.tl{display:inline-flex;gap:3px;vertical-align:middle;margin-right:6px}.tl i{width:3px;height:16px;background:var(--ink);display:inline-block}
.slips{display:grid;grid-template-columns:repeat(4,1fr);gap:0}.slip{border:1.5px dashed #888;padding:12px 6px 10px;text-align:center;font-size:22px;font-weight:700}
.slip small{display:block;font-size:10px;font-weight:400;color:var(--soft)}
.rules li{margin:8px 0;font-size:19px}
.bigboard{display:grid;grid-template-columns:repeat(3,1fr);width:min(100%,420px);aspect-ratio:1;border:3px solid #222;margin:6px auto}
.bigboard div{border:1.5px solid #222}.bigboard div:nth-child(odd){background:#f1e7cc}
.pawns{display:flex;gap:16px;justify-content:center;margin:14px 0}.pawn{width:70px;height:70px;border-radius:50%;border:2px dashed #888}
.pawn.b{background:#222}.pawn.w{background:#fff;box-shadow:inset 0 0 0 4px #222}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.hcard{border:1.5px dashed #888;border-radius:8px;padding:8px;break-inside:avoid}
.hhead{display:flex;justify-content:space-between;font-size:13px}.hhead b{font-size:16px}
.pics{display:flex;align-items:center;justify-content:center;gap:4px;margin:6px 0}.or{font-size:12px;color:var(--soft)}
.bricks{font-size:12px;display:flex;align-items:center;gap:4px}.bricks i{width:14px;height:14px;border-radius:3px;display:inline-block}
.chart{height:340px;border:1.5px solid #222;position:relative;display:flex;justify-content:space-between;align-items:flex-end;padding:0 4px;
 background:linear-gradient(#999,#999) 0 50%/100% 1.5px no-repeat,repeating-linear-gradient(90deg,transparent 0 calc(2% - 1px),#ddd calc(2% - 1px) 2%)}
.chart span{font-size:11px;color:var(--soft);transform:translateY(16px)}
@media(max-width:620px){section{padding:18px}.cards{grid-template-columns:repeat(2,1fr)}.slips{grid-template-columns:repeat(3,1fr)}}
@media print{body{background:#fff}nav,header p{display:none}header{background:none;color:#000;padding:0}main{max-width:none;padding:0}
 section{border:0;border-radius:0;padding:0;margin:0;break-before:page}section:first-of-type{break-before:auto}details{display:none}.printans{display:block}
 .cards{grid-template-columns:repeat(3,1fr)}}
"""

SHEETS = {"p1": P1, "p2": P2, "p3": P3, "p4": P4, "p5": P5, "p6": P6, "p7": P7, "p8": P8, "p9": P9}

# Sheets already printed (next-word-machine-to-print.pdf). Changing one makes the paper wrong.
PRINTED = {"p1", "p2", "p4", "p6", "p7", "p8", "p9"}
FROZEN = HERE / "printed-sheets.sha256"
digest = {k: hashlib.sha256(v.encode()).hexdigest() for k, v in SHEETS.items() if k in PRINTED}
if FROZEN.exists():
    frozen = dict(line.split() for line in FROZEN.read_text().splitlines())
    changed = [k for k in PRINTED if frozen[k] != digest[k]]
    assert not changed, f"printed sheets changed: {changed}"
else:
    FROZEN.write_text("".join(f"{k} {digest[k]}\n" for k in sorted(digest)))

html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>The next-word machine: sheets</title><style>{CSS}</style></head>
<body><main>{"".join(SHEETS.values())}</main></body></html>"""
(HERE / "sheets.html").write_text(html)
print(f"words {WORDS}, bags {len(BAGS)}, slips {len(slips)}, two-word rows {len(TWO)}, cards {len(CARDS)}, bricks {dict(BRICKS)}")
