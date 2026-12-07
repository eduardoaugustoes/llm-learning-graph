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
for name, ok in claims:
    print("ok " if ok else "BAD", name)
assert all(ok for _, ok in claims)
print("answer key matches the story")
