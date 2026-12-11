"""Build the print sheets P1-P10 for The next-word machine: python3 build.py -> sheets.html.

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
# Weekend 3 (sheet P10 and the brick roads) uses these three rows too
assert ONE["sat"] == Counter(by=1) + Counter({"in": 1})
assert ONE["Mowgli"] == Counter(ran=1, climbed=1, saw=1)
assert ONE["Shere Khan"] == Counter({"sat": 1, END: 1})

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


# ---------- Weekend 3: sheet P10, the child's record of the bricks (not printed yet, so not frozen) ----------
def road(bricks, cup, *words):
    """Deal the bricks equally onto the cup's slips, carry the bricks of the next word to its cup, deal again."""
    numbers = [bricks]
    for word in words:
        slips_in_cup = sum(ONE[cup].values())
        assert numbers[-1] % slips_in_cup == 0, (cup, numbers)
        numbers.append(numbers[-1] // slips_in_cup * ONE[cup][word])
        cup = word
    return numbers


def size(cup):
    return sum(ONE[cup].values())


ROAD = ("Baloo", "sat", "in")
ROAD_SMALL, ROAD_BIG = road(4, *ROAD), road(12, *ROAD)
EXTRA_ROAD = ("Shere Khan", "sat", "in")
assert ROAD_SMALL == [4, 2, 1] and ROAD_BIG == [12, 6, 3] and road(4, *EXTRA_ROAD) == [4, 2, 1]
RUNS = ROAD_BIG[0]                                     # the machine is run as many times as the big road has bricks
TOSSES, ROLLS, COIN, DIE = 10, 12, ["heads", "tails"], [1, 2, 3, 4, 5, 6]
DEALS = [(12, 3, "plates"), (12, 2, "plates"), (12, 4, "places"), (2 * size("ran"), size("ran"), "slips")]
assert all(a % b == 0 for a, b, _ in DEALS)
# a part of the bricks: cup, all the bricks, how many slips are taken
PARTS = [("ran", 2 * size("ran"), ONE["ran"]["to"]), ("Mowgli", 4 * size("Mowgli"), 2), ("Baloo", 2 * size("Baloo"), ONE["Baloo"]["sat"])]
assert [(b, size(c), b // size(c), k, b // size(c) * k) for c, b, k in PARTS] == [(8, 4, 2, 3, 6), (12, 3, 4, 2, 8), (4, 2, 2, 1, 2)]
SWEETS, CHILDREN, DOTS, DOT_GROUPS, DOT_TAKEN = 12, 3, 12, 3, 2
FOLDS = [1, 2, 3]
HALVED = [4, 2, 1]
assert [2 ** n for n in FOLDS] == [2, 4, 8] and all(a == 2 * b for a, b in zip(HALVED, HALVED[1:]))

gap = '<span class="gap"></span>'


def list_table(name, rows):
    return (f'<div><p><b>{name}.</b> Every result, each one once. How many results? {gap}</p>'
            f'<table class="tt cols"><tr><th>Result</th>{"<td></td>" * rows}</tr><tr><th>Marks</th>{"<td></td>" * rows}</tr></table></div>')


def road_boxes(words, start=None):
    steps = '<span class="arrow">&rarr;</span>'.join(f'<span class="stop"><b>{escape(w)}</b><span class="gap"></span></span>' for w in words)
    return f'<div class="road">{f"<span class=from>Start with {start} bricks:</span>" if start else ""}{steps}</div>'


def face(n):
    return "".join('<span class="kid"><i></i></span>' for _ in range(n))


P10 = (sheet("p10", "Bricks on the slips",
    "<h3>What can happen?</h3>"
    f'{list_table("The coin", len(COIN))}{list_table("The die", len(DIE))}'
    f'<p><b>The {ROAD[0]} cup.</b> Every result: <span class="gap long"></span> How many results? {gap}</p>'
    f'<div class="part"><b>Part A.</b><div class="two"><div class="draw low">Write every result of one coin toss. How many?</div>'
    '<div class="draw low">Write every result of one roll of a die. How many?</div></div></div>'
    "<h3>Deal them out</h3>"
    "<table class=tt><tr><th>All the bricks</th><th>Shared into</th><th>Each gets</th><th>Write it with ÷</th></tr>"
    + "".join(f"<tr><td>{a}</td><td>{b} {what}</td><td></td><td></td></tr>" for a, b, what in DEALS) + "</table>"
    f'<div class="part"><b>Part B.</b> Deal the {SWEETS} sweets to the {CHILDREN} children, one at a time. Cross out a sweet, and make a small ring under a child.'
    f'<div class="sweets">{"<i></i>" * SWEETS}</div><div class="kids">{face(CHILDREN)}</div>'
    f"<p>{SWEETS} ÷ {CHILDREN} = {gap} &nbsp; Each child gets {gap}</p></div>"
    "<h3>A part of the bricks</h3>"
    "<table class=tt><tr><th>Cup</th><th>All the bricks</th><th>Slips</th><th>Bricks on one slip</th><th>The part</th><th>Bricks in the part</th></tr>"
    + "".join(f"<tr><td>{escape(c)}</td><td>{b}</td><td></td><td></td><td>{k}/{size(c)}</td><td></td></tr>" for c, b, k in PARTS) + "</table>"
    f'<div class="part"><b>Part C.</b> Make {DOTS} dots. Put a ring round each of {DOT_GROUPS} equal groups. Colour {DOT_TAKEN} groups.'
    f'<div class="draw"></div><p>{DOT_TAKEN}/{DOT_GROUPS} of {DOTS} is {gap}</p></div>',
    "Weekend 3. Write on this sheet as the book tells you.")
    + '<section class="sheet" id="p10-back"><div class="eyebrow">Print sheet P10, other side</div><h2>Bricks on the slips: the road</h2>'
    "<h3>Fold and count</h3>"
    '<div class="two"><table class=tt><tr><th>Times folded</th><th>Equal parts</th></tr>'
    + "".join(f"<tr><td>{n}</td><td></td></tr>" for n in FOLDS) + "</table>"
    f'<div class="part"><b>Part D, the bricks.</b> Cross out half, {len(HALVED) - 1} times. Write the bricks left each time.'
    f'<div class="bricksrow">{"<i></i>" * HALVED[0]}</div><p>{(gap + " ") * len(HALVED)} &nbsp; The last brick is 1 out of {gap}</p></div></div>'
    '<div class="part"><b>Part D, the strips.</b><div class="glue">Glue strip 1 here</div>'
    f"<p>Half of a half is 1 out of {gap} &nbsp; Strip 2: one part is 1 out of {gap}</p></div>"
    "<h3>The brick road</h3>"
    + f'<div class="two">{road_boxes(ROAD, ROAD_SMALL[0])}{road_boxes(ROAD, ROAD_BIG[0])}</div>'
    + f"<p>With {ROAD_BIG[0]} bricks, the bricks say: {gap} out of {ROAD_BIG[0]}</p>"
    f'<div class="part"><b>Part E.</b> The chance that {ROAD[0]}’s next two words are “{ROAD[1]} {ROAD[2]}”: {gap} out of {gap}'
    f'<div class="two"><p>Once more, with the bricks put away. Start with {ROAD_SMALL[0]} bricks. Then write the chance: {gap} out of {gap}</p>{road_boxes(ROAD)}</div></div>'
    "<h3>The Brick bet</h3>"
    f"<p>My guess: {gap} of {RUNS} runs. &nbsp; The grown-up’s guess: {gap} of {RUNS} runs.</p>"
    f"<table class=tt><tr><th>Run the machine {RUNS} times</th><th>Marks</th><th>How many</th></tr>"
    f"<tr><td>{ROAD[1]} {ROAD[2]}</td><td></td><td></td></tr><tr><td>something else</td><td></td><td></td></tr></table>"
    f"<p>The bricks said {ROAD_BIG[-1]} out of {RUNS}. The machine gave {gap} out of {RUNS}.</p>"
    f'<div class="two"><h3>If there is time</h3>{road_boxes(EXTRA_ROAD, 4)}</div></section>')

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
#p10,#p10-back{font-size:15px;line-height:1.35}#p10 h2,#p10-back h2{margin:2px 0 4px;font-size:22px}#p10 .note{margin:0}
#p10 h3,#p10-back h3{margin:9px 0 3px;font-size:16px}#p10 p,#p10-back p{margin:4px 0}#p10 .tt td,#p10-back .tt td{height:25px;padding:1px 10px}
#p10 .tt th,#p10-back .tt th{font-size:13px;padding:2px 10px}#p10 .tt td:first-child,#p10-back .tt td:first-child{width:auto}
#p10 .tt.cols th{width:90px}#p10 .tt.cols td{height:26px;font-weight:400}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}.two>*{min-width:0}
.gap{display:inline-block;width:40px;height:24px;border:1.5px solid #555;border-radius:4px;vertical-align:middle;margin:0 3px}.gap.long{width:200px}
.part{border:2px solid var(--leaf);border-radius:10px;padding:4px 12px;margin:6px 0;break-inside:avoid}
.draw{border:1.5px dashed #888;border-radius:6px;height:76px;margin:4px 0;padding:3px 8px;font-size:13px;color:var(--soft)}.draw.low{height:40px}
.sweets{display:flex;gap:12px;justify-content:center;margin:6px 0}.sweets i{width:20px;height:20px;border-radius:50%;border:2px solid #222;display:inline-block}
.kids{display:flex;justify-content:space-around;margin:2px 0}.kid{width:150px;height:50px;border-bottom:1.5px dashed #888;text-align:center}
.kid i{display:inline-block;width:26px;height:26px;border-radius:50%;border:2px solid #222;background:radial-gradient(circle at 35% 40%,#222 2px,transparent 3px),radial-gradient(circle at 65% 40%,#222 2px,transparent 3px)}
.bricksrow{display:flex;gap:10px;margin:6px 0}.bricksrow i{width:44px;height:22px;border:2px solid #222;border-radius:3px;display:inline-block}
.glue{border:1.5px dashed #888;height:100px;display:flex;align-items:center;justify-content:center;color:var(--soft);font-size:13px;margin:4px 0}
.road{display:flex;align-items:flex-start;gap:6px;margin:6px 0}.road .from{font-size:13px;padding-top:2px;width:76px}
.stop{display:inline-flex;flex-direction:column;align-items:center;gap:3px;min-width:54px;white-space:nowrap}.arrow{font-size:18px}
@media(max-width:620px){section{padding:18px}.cards{grid-template-columns:repeat(2,1fr)}.slips{grid-template-columns:repeat(3,1fr)}}
@media print{body{background:#fff}nav,header p{display:none}header{background:none;color:#000;padding:0}main{max-width:none;padding:0}
 section{border:0;border-radius:0;padding:0;margin:0;break-before:page}section:first-of-type{break-before:auto}details{display:none}.printans{display:block}
 .cards{grid-template-columns:repeat(3,1fr)}}
"""

SHEETS = {"p1": P1, "p2": P2, "p3": P3, "p4": P4, "p5": P5, "p6": P6, "p7": P7, "p8": P8, "p9": P9, "p10": P10}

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
