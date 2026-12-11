"""Check every count the book states against the story itself. Run after every edit."""
import re
from collections import Counter, defaultdict
from pathlib import Path

src = Path(__file__).parent / "book.blocks.html"
text = src.read_text()
story = re.search(r'<aside class="story"><p>(.*?)</p></aside>', text, re.S).group(1).split("<br>")
table = defaultdict(Counter)
for sentence in story:
    words = sentence.strip().rstrip(".").replace("Shere Khan", "Shere_Khan").split()
    words = [w.replace("_", " ") for w in words] + ["(end)"]
    words[0] = "the" if words[0] == "The" else words[0]
    for a, b in zip(words, words[1:]):
        table[a][b] += 1

key = re.search(r'<table class="tt key">(.*?)</table>', text, re.S).group(1)
book = {}
for word, cell in re.findall(r"<tr><td>(.*?)</td><td>(.*?)</td></tr>", key):
    book[word] = {w.strip(): len(m) for w, m in re.findall(r"([^|]+?)\s*(\|+)", cell.replace("&nbsp;", " "))}
assert book == {w: dict(c) for w, c in table.items()}, (book, table)

claims = [
    ("first sentence fills Mowgli, ran, to, the, river once", all(w in table for w in ["Mowgli", "ran", "to", "the", "river"])),
    ("after two sentences, ran: to || (first two sentences)", story[1].strip() == "Baloo ran to the river."),
    ("sentence 3 is Bagheera ran to the trees, so the row 'the' gains trees", story[2].strip() == "Bagheera ran to the trees."),
    ("Shere Khan: sat 1, (end) 1", table["Shere Khan"] == Counter({"sat": 1, "(end)": 1})),
    ("nine sentences", len(story) == 9),
    ("sixth sentence is The river ran fast", story[5].strip() == "The river ran fast."),
    ("ran has two rows-worth of meaning but one row: ran -> to 3, fast 1", table["ran"] == Counter({"to": 3, "fast": 1})),
]
kaa = "The big snake hissed. The big snake slept. A big snake swam. The big tree fell. A small bird sang. The small bird flew.".split()
after = defaultdict(Counter)
for a, b in zip(kaa, kaa[1:]):
    after[a][b.rstrip(".")] += 1
claims += [("Kaa: big -> snake 3, tree 1; small -> bird 2", after["big"] == Counter(snake=3, tree=1) and after["small"] == Counter(bird=2)),
           ("eighth sentence is Mowgli saw Shere Khan, so saw -> Shere Khan", story[7].strip() == "Mowgli saw Shere Khan." and table["saw"] == Counter({"Shere Khan": 1}))]
# Weekend 2: the cups are the kit's own data (kit/build.py), which also printed the slips on P4
import contextlib, io, sys
sys.path.insert(0, str(Path(__file__).parent.parent / "kit"))
with contextlib.redirect_stdout(io.StringIO()):
    import build as kit
cups = {"start": dict(kit.STARTS), **{b: dict(kit.ONE[b]) for b in kit.BAGS}}
def can_write(sentence):
    w = sentence.rstrip(".").replace("Shere Khan", "Shere_Khan").split()
    w = [x.replace("_", " ") for x in w] + ["(end)"]
    if cups["start"].get(w[0] if w[0] != "The" else "the", 0) == 0:
        return False
    return all(b in table[a] for a, b in zip(w, w[1:]))
claims += [
    ("the cup: river 4, trees 4 (8 slips)", cups["the"] == {"river": 4, "trees": 4}),
    ("ran cup: to 3, fast 1", cups["ran"] == {"to": 3, "fast": 1}),
    ("river cup: (end) 3, ran 1", cups["river"] == {"(end)": 3, "ran": 1}),
    ("Baloo cup: ran 1, sat 1", cups["Baloo"] == {"ran": 1, "sat": 1}),
    ("Mowgli row: ran, climbed, saw", set(cups["Mowgli"]) == {"ran", "climbed", "saw"}),
    ("in has no cup; its row is only the ||", "in" not in kit.BAGS and dict(table["in"]) == {"the": 2}),
    ("to has no cup; its row is only the", "to" not in kit.BAGS and set(table["to"]) == {"the"}),
    ("start cup: Mowgli 3, Baloo 2, Bagheera 2, the 1, Shere Khan 1", cups["start"] == {"Mowgli": 3, "Baloo": 2, "Bagheera": 2, "the": 1, "Shere Khan": 1}),
    ("nine cups named in the book", set(cups) == {"start", "Mowgli", "ran", "the", "river", "Baloo", "Bagheera", "sat", "Shere Khan"}),
    ("eight slips say cup: the", sum(1 for r, _ in kit.slips if r == "the") == 8),
    ("Baloo sat in the river. can be written", can_write("Baloo sat in the river.")),
    ("... and is not in the story", "Baloo sat in the river." not in [x.strip() for x in story]),
    ("Baloo sat by the river is in the story", "Baloo sat by the river." in [x.strip() for x in story]),
    ("Baloo climbed the river. cannot be written", not can_write("Baloo climbed the river.")),
    ("fourth sentence is Mowgli climbed the trees; trees -> (end)", story[3].strip() == "Mowgli climbed the trees." and set(table["trees"]) == {"(end)"}),
    ("Shere Khan cup: sat 1, (end) 1", cups["Shere Khan"] == {"sat": 1, "(end)": 1}),
    ("the rule in the book is word for word the rule card P5", re.search(r'<aside class="rule">(<ol>.*?</ol>)</aside>', text, re.S).group(1) in kit.P5.replace("<ol class=\"rules\">", "<ol>")),
    ("Mowgli ran to the river is in the story", "Mowgli ran to the river." in [x.strip() for x in story]),
]
# Weekend 3: every number is computed from the cups (kit.ONE) and from kit's P10 data, then looked up in the text
from math import comb
w3 = re.sub(r"<[^>]+>", " ", text.split("<h2>Weekend 3", 1)[1].split("<h2>", 1)[0].replace('data-why="', '> '))
w3 = re.sub(r"\s+", " ", w3)
size = lambda cup: sum(cups[cup].values())
laid = lambda cup: ", ".join(w for w, k in cups[cup].items() for _ in range(k))
small, big, runs = kit.ROAD_SMALL, kit.ROAD_BIG, kit.RUNS
a_cup, first, second = kit.ROAD
row = lambda ns: ", ".join(map(str, ns))
says = lambda *lines: all(line in w3 for line in lines)
chance = lambda k: comb(runs, k) * (big[-1] / runs) ** k * (1 - big[-1] / runs) ** (runs - k)
claims += [
    ("W3 recall: ran cup has 3 to and 1 fast, chance of to is 3/4",
     says(f"has {cups['ran']['to']} “to” slips and {cups['ran']['fast']} “fast” slip", f"{cups['ran']['to']}/{size('ran')}")),
    ("W3: Baloo sat in starts a sentence the machine wrote last weekend", can_write("Baloo sat in the river.") and says("It began “Baloo sat in”")),
    ("W3: the five cups asked for are cups of the kit", {"Baloo", "sat", "ran", "Mowgli", "Shere Khan"} <= set(kit.BAGS) and says("Five cups from last weekend: Baloo, sat, ran, Mowgli and Shere Khan")),
    ("W3: 12 bricks is the most any activity uses", max([a for a, _, _ in kit.DEALS] + [b for _, b, _ in kit.PARTS] + big) == 12 and says("12 LEGO bricks of one colour")),
    ("W3: a coin has 2 results and a die has 6, as on P10", len(kit.COIN) == 2 and len(kit.DIE) == 6 and says(
        "heads, tails. That is 2 results", f"{row(kit.DIE)}. That is 6 results", "A die has six sides", "They show 1, 2, 3, 4, 5 and 6 dots", "A coin has 2 results, and a die has 6")),
    ("W3: the game Not on the list is 10 tosses and 12 rolls", says(f"tosses the coin {kit.TOSSES} times", f"rolls the die {kit.ROLLS} times", f"In {kit.ROLLS} rolls")),
    ("W3: the Baloo cup lists ran, sat (2 results), one slip a word", list(cups[a_cup]) == ["ran", "sat"] and set(cups[a_cup].values()) == {1}
     and says(f"The list of the “{a_cup}” cup is: {laid(a_cup)}. That is {len(cups[a_cup])} results")),
    ("W3: the sat row is by |, in |, and the lists by, in", dict(table["sat"]) == {"by": 1, "in": 1} and "the" not in cups["sat"] and says("says “by |” and “in |”")),
    ("W3: the plates are three names of the story", all(n in cups["start"] for n in ["Mowgli", "Baloo", "Bagheera"]) and kit.DEALS[0][:2] == (12, 3)),
    ("W3: the four deals on P10 and their lines", says(*[f"{a} ÷ {b} = {a // b}" for a, b, _ in kit.DEALS], "Each plate has 4 bricks", "Deal 12 bricks onto 2 plates", "deal 12 bricks onto 4 places", "Use the 3 plates and a piece of paper")
     and [(a, b) for a, b, _ in kit.DEALS] == [(12, 3), (12, 2), (12, 4), (8, 4)] and all(a % b == 0 for a, b, _ in kit.DEALS)),
    ("W3 check: 6 ÷ 2 = 3, and the three wrong lines are wrong", 6 // 2 == 3 and says("6 ÷ 2 = 3", "2 ÷ 6 = 3", "6 ÷ 3 = 2", "3 ÷ 2 = 6") and 2 / 6 != 3 and 3 / 2 != 6),
    ("W3: the ran cup laid out is to, to, to, fast; 8 bricks give 2 a slip", says(f"Lay its {size('ran')} slips in a row: {laid('ran')}", "Deal 8 bricks onto the slips", "8 ÷ 4 = 2. So each slip has 2 bricks", "Each slip has 2 bricks")),
    ("W3 check: 10 bricks onto 2 plates is 5 each; 12 is 10 + 2", 10 // 2 == 5 and 10 % 2 == 0 and 10 + 2 == 12 and says("10 bricks onto 2 plates", "10 ÷ 2 = 5", "That adds 10 and 2")),
    ("W3 checks: tails up is the result tails; 5 dots on top is the result 5; a bag of 3 bricks has 3 results", 5 in kit.DIE and "tails" in kit.COIN
     and says("It lands with tails up", "The side on top shows 5 dots", "a red brick, a blue brick and a green brick", "The list is red, blue, green. That is three results")),
    ("W3: 3/4 of 8 is 6 and 1/4 of 8 is 2", 8 // size("ran") * cups["ran"]["to"] == 6 and 8 // size("ran") * cups["ran"]["fast"] == 2
     and says("You counted 6 bricks", "The 8 bricks were in 4 equal groups", "You took 3 of the groups", "3/4 of 8 is 6", "1/4 of 8 is 2", "three “to” slips")),
    ("W3: Mowgli cup: 3 slips, 12 bricks, 4 a slip; 1/3 of 12 is 4, 2/3 is 8", says(f"Lay its {size('Mowgli')} slips in a row: {laid('Mowgli')}", "Each slip has 4 bricks", "1/3 of 12 is 4", "Two slips have 8 bricks", "2/3 of 12 is 8")
     and 12 // size("Mowgli") == 4 and 2 * 4 == 8),
    ("W3 check: 3/4 of 12 is 9; 3 is 1/4 of 12; 8 is 2/3 of 12", 12 // 4 * 3 == 9 and 12 // 4 == 3 and 12 // 3 * 2 == 8 and says("12 ÷ 4 = 3 in each group. Three groups hold 9")),
    ("W3: Baloo cup: 2 slips, 4 bricks, a half of 4 is 2", says(f"Lay its {size(a_cup)} slips in a row: {laid(a_cup)}", "Deal 4 bricks onto them", "a half of 4 is 2") and 4 // size(a_cup) == 2),
    ("W3 check: a half of 12 is 6; 4 is 1/3 of 12", 12 // 2 == 6 and 12 // 3 == 4 and says("12 ÷ 2 = 6")),
    ("W3: the P10 table 'A part of the bricks' is ran 8 3/4, Mowgli 12 2/3, Baloo 4 1/2", kit.PARTS == [("ran", 8, 3), ("Mowgli", 12, 2), ("Baloo", 4, 1)]),
    ("W3: part B is 12 sweets, 3 children; part C is 12 dots, 3 groups, 2 coloured", (kit.SWEETS, kit.CHILDREN, kit.DOTS, kit.DOT_GROUPS, kit.DOT_TAKEN) == (12, 3, 12, 3, 2)
     and says("Make 12 dots with your pencil. Put a ring round each group, for 3 equal groups. Colour 2 groups", "it is 2/3 of 12") and 12 // 3 * 2 == 8),
    ("W3: 1, 2, 3 folds give 2, 4, 8 equal parts", [2 ** n for n in kit.FOLDS] == [2, 4, 8] and says("Count the equal parts: there are 2", "You counted 4 equal parts", "Fold it in half 3 times", "Three folds make 8 equal parts", "the parts go 2, 4, 8", "1 out of 8")),
    ("W3 checks: a square folded 2 times has 4 parts; 4 parts folded once more are 8; the cake is in 3 pieces", 2 ** 2 == 4 and 4 * 2 == 8 and 1 + 2 == 3
     and says("Two folds make 4 parts", "Each of the 4 parts becomes two parts. That is 8", "The cake has three pieces now")),
    ("W3: 4 bricks halved two times go 4, 2, 1", kit.HALVED == [4, 2, 1] and says(f"The bricks went {row(kit.HALVED)}", "the last brick is 1 out of 4")),
    ("W3: three strips are cut and three are used", says("cut three strips", "Take strip 1", "Take strip 2", "Take strip 3") and "strip 4" not in w3),
    ("W3: the road Baloo sat in with 4 bricks is 4, 2, 1: 1 out of 4", small == [4, 2, 1] and cups[a_cup] == {"ran": 1, "sat": 1} and cups[first] == {"by": 1, "in": 1}
     and says(f"Read your road: {row(small)}", "A half of them, 2 bricks, went to “sat”", "A half of those, 1 brick, went to “in”", f"is {small[-1]} out of {small[0]}", "The 2 bricks left on “ran” count too")),
    ("W3 checks: the 3 bricks that do not reach in are 2 on ran and 1 on by; sat by is 1 out of 4 too", small[0] - small[-1] == 3
     and small[0] // size(a_cup) * cups[a_cup]["ran"] == 2 and small[1] // size(first) * cups[first]["by"] == 1 and kit.road(4, a_cup, first, "by") == [4, 2, 1]
     and says("Three of them did not reach “in”", "2 on “ran”, 1 on “by”", "that makes all 4", "One brick is on “by”, out of four at the start")),
    ("W3: 3 out of 12 is 1/4 of 12; with 8 bricks the road is 8, 4, 2 and 2 is 1/4 of 8", 12 // 4 * 1 == big[-1] == 3 and kit.road(8, *kit.ROAD) == [8, 4, 2] and 8 // 4 == 2 and 8 // 2 == 4
     and says("Share 12 into 4 equal groups: 3 in each", "those 3 bricks are 1/4 of the 12. The part is the same: 1 out of 4", "the road goes 8, 4, 2", "8 ÷ 4 = 2. So 2 bricks are 1/4 of 8", "A half of 8 is 4")),
    ("W3 summary: 1 out of 4 is the chance of sat in after Baloo, not of a whole sentence from the start cup", says("For “sat in” after “Baloo”, that is 1 out of 4") and "For “Baloo sat in”, that is" not in w3),
    ("W3: the road with 12 bricks is 12, 6, 3: 3 out of 12", big == [12, 6, 3] and says(f"goes {row(big)}", f"{big[-1]} out of {big[0]}", "12 at the start, then 6 on “sat”, then 3 on “in”")),
    ("W3: 12 runs; 2, 3 or 4 times 'sat in' is the usual result (more than half the time), 3 the most often", runs == 12 and sum(chance(k) for k in (2, 3, 4)) > 0.5
     and max(range(runs + 1), key=chance) == big[-1] and chance(5) > 0.05 and says("runs the machine 12 times", "about 3 runs out of 12", "2, 3 or 4 times")),
    ("W3: the road Shere Khan sat in is 4, 2, 1 too", kit.road(4, *kit.EXTRA_ROAD) == [4, 2, 1] and set(cups["Shere Khan"]) == {"sat", "(end)"} and says("Its slips say “sat” and “(end)”", "goes 4, 2, 1 too")),
    ("W3 grown-up: 1/2 × 1/2 = 1/4 is the two chances of the road multiplied", (cups[a_cup][first] / size(a_cup)) * (cups[first][second] / size(first)) == small[-1] / small[0] == big[-1] / big[0] == 1 / 4),
    ("W3: four new ideas on Saturday, a break after the second", says("Today has four new ideas", "The second idea", "The third idea", "The fourth idea", "Yesterday you learned four ideas")),
    ("W3: the weekend uses sheets P2 and P10 only, and P10 is the last sheet of the kit", list(kit.SHEETS)[-1] == "p10" and "p10" not in kit.PRINTED and set(re.findall(r"sheet (P\d+)", w3)) == {"P2", "P10"}),
    ("W3: every part and table the book names is on sheet P10", all(name in kit.P10 for name in ["What can happen?", "Deal them out", "A part of the bricks", "Fold and count", "The brick road", "The Brick bet", "Part A", "Part B", "Part C", "Part D", "Part E", "Bricks on the slips"])
     and says("“What can happen?”", "“Deal them out”", "“A part of the bricks”", "“Fold and count”", "“The brick road”", "the Brick bet", "part A", "part B", "part C", "part D", "part E")),
]
for name, ok in claims:
    print("ok " if ok else "BAD", name)
assert all(ok for _, ok in claims)
print("answer key matches the story")
