"""Build the printable kit for The next-word machine: python3 build.py -> index.html.

Every table, slip, count and Hexapawn card is computed here from the story and the game rules, and the
answers quoted in the session cards are asserted against that data, so the text cannot drift from it."""
from collections import Counter, defaultdict
from html import escape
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


def check(title, question, options, answer, why):
    opts = "".join(f"<li>{escape(o)}</li>" for o in options)
    return (f'<div class="check"><div class="ck">Check · {escape(title)}</div><p>{question}</p><ol type="A">{opts}</ol>'
            f'<details><summary>Answer</summary><p><b>{"ABCD"[answer]}.</b> {why}</p></details>'
            f'<p class="printans">Answer: <b>{"ABCD"[answer]}.</b> {why}</p></div>')


def say(text):
    return f'<p class="say">“{text}”</p>'


def session(n, title, minutes, need, body, llm):
    return (f'<section class="sess" id="s{n}"><div class="eyebrow">Session {n} · about {minutes} minutes</div><h2>{title}</h2>'
            f'<div class="need"><b>You need</b><ul>{"".join(f"<li>{x}</li>" for x in need)}</ul></div>{body}'
            f'<div class="llm"><b>For you, the LLM version:</b> {llm}</div></section>')


def sheet(pid, title, body, note=""):
    return (f'<section class="sheet" id="{pid}"><div class="eyebrow">Print sheet {pid.upper()}</div><h2>{title}</h2>'
            f'{f"<p class=note>{note}</p>" if note else ""}{body}</section>')


# ---------- sessions ----------
S1 = session(1, "Guessing what comes next", 60,
    ["Sheet P1 (the story) and P2 (the empty table)", "A pencil and a coloured pencil", "About 10 LEGO bricks in two colours"],
    "<h3>1 · Patterns (10 min)</h3><p>Lay out bricks: red, blue, red, blue, red. Ask what comes next. Then a harder one: red, red, blue, red, red, blue, red.</p>"
    + say("When there is a pattern, you can guess what comes next.")
    + check("patterns", "Yellow, green, green, yellow, green, green, yellow, … What comes next?",
            ["yellow", "green", "red", "nothing"], 1,
            "After each yellow come two greens. If he says yellow, point to the repeating block “yellow, green, green” with your finger.")
    + "<h3>2 · Guess my word (10 min)</h3><p>Say sentences and stop before the last word: “Baloo is a big brown …”, “At night the sky is …”, “Mowgli was afraid of Shere …”. After each guess ask: <i>how did you know?</i> Steer him to: <i>because I have heard it before.</i></p>"
    + check("next word", "“Shere Khan has sharp …” Which word is most likely next?",
            ["teeth", "spoons", "Tuesdays", "books"], 0,
            "He has heard “sharp teeth” many times. The others are possible words but nobody says them after “sharp”, so they are very unlikely.")
    + "<h3>3 · Read the story (5 min)</h3><p>Read sheet P1 together. He reads alone if he can.</p>"
    + "<h3>4 · Fill the table (25 min)</h3><p>For each word, look at the word right after it and make a mark in that word’s row on P2. Use a finger on each word. Three rules: “The” counts as “the”; “Shere Khan” is one word; a full stop is the word <b>(end)</b>. You keep the answer key (P3).</p>"
    + say("The table remembers what came after each word.")
    + check("reading a table (test early, do not trust)", "Kaa’s table: after <b>big</b> came <b>snake</b> |||| and <b>tree</b> |. After <b>big</b>, which word came most often, and how many times did <b>tree</b> come?",
            ["snake, and tree came once", "tree, and tree came 4 times", "snake, and tree came 4 times", "big, and tree came once"], 0,
            "Snake has 4 marks, tree has 1. If he struggles, the next sessions need you to read the rows with him: this was the early test from the plan.")
    + "<h3>5 · Close (5 min)</h3>" + say("Next time we turn this table into a machine that writes."),
    "this is next-word prediction. The table is a <i>bigram</i> model: the chance of each word given the one word before it. Counting it from text needs no teacher: the text is its own answer key (self-supervised learning).")

bag_rows = ", ".join(f"<b>{escape(w)}</b>" for w in BAGS)
S2 = session(2, "Building the next-word machine", 60,
    ["His filled table from session 1", "Sheet P4 (slips) cut out, or scrap paper", f"{len(BAGS) + 1} cups, bowls or envelopes (one per bag)", "Sheet P5 (the rule card)"],
    f"<h3>1 · One bag (10 min)</h3><p>A <b>slip</b> is a small piece of paper with one word on it. The <b>the</b> row says river 4 and trees 4, so put 4 “river” and 4 “trees” slips in a cup. He draws without looking, writes what came out, puts it back. Ten times.</p>"
    + say("More slips in the bag means more likely to come out.")
    + check("more slips, more likely", "A bag has 3 “jungle” slips and 1 “river” slip. Which comes out more often?",
            ["river, it is shorter", "jungle, it has more slips", "both the same", "nobody can say"], 1,
            "Three slips against one. If he says “both the same”, draw 12 times and count.")
    + "<h3>2 · Chance is a part of the bag (10 min)</h3><p>3 jungle slips out of 4 slips: jungle comes out 3/4 of the time. He knows 1/2 and 1/4, so connect it: 2 of 4 is a half.</p>"
    + check("comparing chances (test early, do not trust)", "Bag A has 2 “Kaa” slips out of 5. Bag B has 1 “Kaa” slip out of 3. Which bag gives Kaa more often?",
            ["Bag B, 3 is smaller", "Bag A, 2/5 is more than 1/3", "the same, both have Kaa", "Bag B, it has fewer slips"], 1,
            "2/5 is 40 in 100; 1/3 is about 33 in 100. This compares fractions with different bottoms, which the plan did not assume. If he cannot do it, skip the fraction and test it: draw 30 times from each bag and count the Kaas.")
    + f"<h3>3 · The rule book (25 min)</h3><p>Make one cup for each row with more than one next word: {bag_rows}, plus a <b>start</b> cup for the first word of a sentence. Rows with only one next word need no cup: just write that word. Follow card P5 to write 3 sentences.</p>"
    + check("what the machine can write", "Can the machine write “Baloo climbed the river.”?",
            ["yes, every word is in the story", "no, Baloo is never followed by climbed", "yes, if we are lucky", "no, the story has no rivers"], 1,
            "The Baloo row has only “ran” and “sat”. Each step must be a slip in the bag of the word before.")
    + "<h3>4 · The big reveal (10 min)</h3>" + say("You built a language model. A chatbot does the same: look at the words so far, get the chance of each next word, pick one, again and again.")
    + check("what a chatbot does", "How does a chatbot choose its next word?",
            ["it copies a whole answer from a book", "it guesses from the chances of each next word", "a person types it", "it picks any word at all"], 1,
            "One word at a time, by chance, from what usually comes next."),
    "drawing a slip is sampling from a categorical distribution. A real model computes the chances with a neural network instead of a table, and the start cup is the beginning of the text.")

S3 = session(3, "Why the machine says silly things", 60,
    ["The sentences he made in session 2", "Sheet P6 (two-word table)", "The cups from session 2"],
    "<h3>1 · Find the silly one (15 min)</h3><p>Run the machine until it writes something like “Baloo ran to the river ran fast.” (the river cup has one “ran” slip, from “The river ran fast”).</p>"
    + say("When it looks in the river cup, it has already forgotten Baloo. It only remembers one word back.")
    + check("one word back", "The machine wrote “Bagheera slept in the river.” The story never says that. How could it write it?",
            ["it made a mistake in the cups", "each step only checks the last word, and every step is in the story", "it read another book", "Bagheera told it"], 1,
            "slept→in, in→the, the→river are all in the story. Each step is fine; only the whole sentence is new.")
    + "<h3>2 · Remember two words back (25 min)</h3><p>Now each row is a pair of words. With him, fill the empty rows on P6, then compare with the key.</p>"
    + check("two words back", "With two-word rows, the machine has written “… river ran”. What can come next?",
            ["only “fast”", "“to” or “fast”", "“the”", "(end)"], 0,
            "The pair “river ran” appears once in the story, followed by “fast”. With one word back, “ran” also allowed “to”.")
    + f"<h3>3 · The table explodes (15 min)</h3><p>The story has {WORDS} different words, so the one-word table has up to {WORDS} rows. Two words back could have {WORDS} × {WORDS} = {WORDS * WORDS} rows; our story only fills {len(TWO)} of them, so most rows would be empty.</p>"
    + say("More memory makes better sentences, but needs a much bigger table and much more reading. Real chatbots remember thousands of words, so they use a cleverer memory than a table.")
    + check("rows grow fast", "With 5 different words, how many two-word rows could there be?",
            ["10", "25", "5", "7"], 1,
            "5 first words × 5 second words = 25."),
    "this is the context window. N-gram tables explode, so transformers replace the table with attention, which can look back over the whole text and reuse what you wrote earlier (even a name it never saw: induction heads).")

S4 = session(4, "The game and the bead machine", 60,
    ["Sheet P7 (board, rules, paper pawns) or 3 + 3 coins in two kinds", "Sheet P8 (19 cup cards), scissors, tape",
     "19 cups: two egg cartons work", "LEGO bricks: " + ", ".join(f"{k} {name}" for name, k in sorted(BRICKS.items(), key=lambda kv: [c[0] for c in COLOURS].index(kv[0]))) + " (plus a few spares)"],
    "<h3>1 · Learn Hexapawn (20 min)</h3><p>Read the rules on P7 and play 5 games against each other. Let him find out that the game is short.</p>"
    + check("the rules", "A white pawn has a black pawn straight in front of it and nothing on its diagonals. What can it do?",
            ["move forward and push it", "nothing: pawns move straight only to an empty square and take only on the diagonal", "jump over it", "take it"], 1,
            "Straight moves need an empty square; captures are diagonal only.")
    + "<h3>2 · Build HER (30 min)</h3><p>HER is the Hexapawn Educable Robot (Martin Gardner, 1962). Cut the 19 cards, tape each to a cup, and put in one brick for each arrow, in the arrow’s colour. Each card shows the position and its mirror picture: either picture uses that cup.</p>"
    + say("Each cup is like a bag of slips. HER has no strategy at all: she just draws a brick and moves its arrow.")
    + check("cups are bags", "A cup has 1 red and 1 blue brick. What is the chance HER plays the red arrow?",
            ["1/4", "1/2", "all the time", "never"], 1,
            "One red out of two bricks: half the time. The same as the slip bags."),
    "each cup is a policy for one state: a probability for each action. Gardner’s machine had 24 boxes because it kept some mirror images separately; we merge every mirror onto one card, which gives his stated minimum of 19.")

S5 = session(5, "Teaching HER by punishment", 60,
    ["HER (the 19 cups)", "The board and pawns", "Sheet P9 (score chart)", "A small dish: the brick jail"],
    "<h3>1 · The rules for training (5 min)</h3><ol><li>He plays white and always moves first.</li><li>On HER’s turn: find the card whose picture matches the board, shake the cup, draw a brick without looking, put it on top of the cup, and play that colour’s arrow on the matching picture.</li>"
    "<li>If HER wins: put all her bricks back in their cups.</li><li>If HER loses: put only the brick of her <b>last</b> move in the jail. Put the others back.</li><li>If HER’s cup is empty, she gives up the game: jail the brick of her move before.</li></ol>"
    + check("punishment", "HER lost. Her moves were: blue from cup 2, red from cup 8. What goes to the jail?",
            ["both bricks", "the red brick from cup 8", "the blue brick from cup 2", "nothing"], 1,
            "Only the last move is punished. The other moves might be good; they get their chance to be blamed later.")
    + "<h3>2 · Play and chart (45 min)</h3><p>Play game after game. On P9, draw a line one step up for each HER win, one step down for each loss. Gardner reports that after 36 games (11 lost by HER) she played perfectly, and that a better opponent teaches her faster. With perfect play the second player always wins Hexapawn, so in the end he cannot beat her.</p>"
    + say("Nobody told HER how to play. She only learned what <b>not</b> to do, from losing.")
    + "<h3>3 · Both kinds of learning (10 min)</h3>" + say("Chatbots learn both ways. First they read, like our table. Then they practise and get feedback, like HER.")
    + check("two kinds of learning", "Which part of a chatbot’s learning is like HER?",
            ["reading lots of text", "practising and getting a score", "a person typing every answer", "drawing pictures"], 1,
            "Reading is the table (sessions 1–3). Practising with a score is the bead machine."),
    "this is reinforcement learning: a policy updated from outcomes only. Gardner’s rule only punishes; Michie’s MENACE (1961, 304 boxes, tic-tac-toe) also rewarded: +3 beads per open box for a win, +1 for a draw. Today’s reasoning models learn maths and code the same way, rewarded when the answer checks out.")

S6 = session(6, "On a screen (optional)", 60,
    ["A computer with Scratch", "Machine Learning for Kids (machinelearningforkids.co.uk), free"],
    "<p>Two options; pick one per session.</p><ol><li><b>The slip bag in Scratch.</b> One list per word, “pick random item”, a loop that stops at (end). He programs the machine he already built by hand.</li>"
    "<li><b>Teach with examples.</b> In Machine Learning for Kids, he gives labelled examples, the computer learns, and his Scratch game uses it. Then he tests it on examples it never saw.</li></ol>"
    + check("test on new examples", "Why test the model on examples it never saw?",
            ["to make it faster", "to see if it learned the idea, not just the examples", "because old examples are wrong", "to use less memory"], 1,
            "A model can remember its examples and still fail on new ones."),
    "labelled examples are supervised learning, the middle stage of a chatbot (fine-tuning on good answers), between reading and practising.")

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
    '<ol class="rules"><li>Draw a slip from the <b>start</b> cup. Write the word.</li><li>Find the row of the last word you wrote.</li>'
    "<li>If the row has one next word, write it. If it has a cup, shake the cup and draw a slip without looking. Write the word. Put the slip back.</li>"
    "<li>Go back to step 2.</li><li>If you write <b>(end)</b>, put a full stop. The sentence is finished.</li></ol>")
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

TOC = [("s1", "1 Guessing what comes next"), ("s2", "2 Building the machine"), ("s3", "3 Why silly"), ("s4", "4 Game and bead machine"),
       ("s5", "5 Teaching HER"), ("s6", "6 On a screen"), ("p1", "P1 Story"), ("p2", "P2 Empty table"), ("p3", "P3 Table key"), ("p4", "P4 Slips"),
       ("p5", "P5 Rule card"), ("p6", "P6 Two words"), ("p7", "P7 Board"), ("p8", "P8 Cup cards"), ("p9", "P9 Chart")]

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

INTRO = f"""<section id="start"><div class="eyebrow">Before you start</div><h2>How to use this kit</h2>
<ul class="intro"><li>Six sessions of about an hour, one per week or whenever he is fresh. Stop when he is tired; the next session can repeat the last step.</li>
<li>Each session card says what to prepare, what to do, words to say (in yellow), and a <b>check</b> after each idea. Open “Answer” only after he answers.</li>
<li>Two checks are marked <b>test early, do not trust</b>: reading a table and comparing fractions with different bottoms. The plan did not assume these; if he struggles, slow down there.</li>
<li>Print the sheets P1–P9 at the end (each starts on a new page). The on-screen prototype (sessions 1–3) is a warm-up, not a replacement: the paper is the lesson.</li></ul>
<h3>Shopping and gathering</h3><ul class="intro"><li>Pencils, coloured pencils, scissors, tape</li><li>{len(BAGS) + 1} cups or envelopes for the slip bags (sessions 2–3)</li>
<li>19 cups for HER: two egg cartons (sessions 4–5)</li><li>LEGO bricks in four colours: {", ".join(f"{k} {name}" for name, k in BRICKS.items())}, plus a few spares; beans or buttons work too</li>
<li>3 + 3 pawns: coins of two kinds, or cut the paper pawns on P7</li></ul></section>"""

html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The next-word machine: session kit</title><style>{CSS}</style></head><body>
<header><h1>The next-word machine: session kit</h1><p>Six guided sessions for a parent and an 8-year-old, with every sheet to print.</p></header>
<nav>{"".join(f'<a href="#{i}">{escape(t)}</a>' for i, t in TOC)}</nav>
<main>{INTRO}{S1}{S2}{S3}{S4}{S5}{S6}{P1}{P2}{P3}{P4}{P5}{P6}{P7}{P8}{P9}</main></body></html>"""

(HERE / "index.html").write_text(html)
print(f"words {WORDS}, bags {len(BAGS)}, slips {len(slips)}, two-word rows {len(TWO)}, cards {len(CARDS)}, bricks {dict(BRICKS)}")
