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
for name, ok in claims:
    print("ok " if ok else "BAD", name)
assert all(ok for _, ok in claims)
print("answer key matches the story")
