"""Build the public site (GitHub Pages) from the repo: python3 tools/build_site.py <out dir>.

  <out>/index.html      start here: the book, who it is for, the weekends, the map, the method
  <out>/book/           the book to read on screen, and the PDF (text plus the sheets to print)
  <out>/map/            the graph viewer; nodes taught in the book carry a ring

The weekends come from lessons/next-word-machine/stamps.json (stamped ones only) and the outline at the top of each
weekend file, so a newly stamped weekend appears without editing this script. No learner progress is read or written.
"""
import html, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COURSE = ROOT / "lessons" / "next-word-machine"
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "_site").resolve()
REPO = "https://github.com/eduardoaugustoes/llm-learning-graph"

S = json.loads((COURSE / "stamps.json").read_text())
G = json.loads((ROOT / "graph.json").read_text())
name = {n["id"]: n.get("name") or n["id"] for n in G["nodes"]}
esc = html.escape


# what each weekend teaches, as the path tool reads it (a teaches list, or taught_in records for older weekends)
status = json.loads(subprocess.run([sys.executable, str(ROOT / "tools" / "lesson_path.py"), "status", "--json"], capture_output=True, text=True, check=True).stdout)
taught_by = {s["file"]: s["nodes"] for s in status["snapshots"]}


def weekend(s):
    src = (COURSE / "book" / "src" / s["file"]).read_text()
    title = re.search(r"<h2>(.*?)</h2>", src).group(1)
    title = re.sub(r"^Weekend \d+\s*[—-]\s*", "", title)
    goals = re.findall(r"<li>(.*?)</li>", re.search(r'<aside class="outline">(.*?)</aside>', src, re.S).group(1))
    nodes = [name.get(x, x) for x in taught_by.get(s["file"], [])]
    return dict(n=s["weekend"], title=title, goals=goals, nodes=nodes)


weeks = [weekend(s) for s in sorted(S["snapshots"], key=lambda s: s["weekend"]) if s.get("stamped")]
taught = sum(len(w["nodes"]) for w in weeks)

cards = "\n".join(f"""<article class="wk"><p class="num">Weekend {w['n']}</p><h3>{w['title']}</h3>
<ol>{''.join(f'<li>{g}</li>' for g in w['goals'])}</ol>
<p class="nodes"><span>On the map:</span> {esc(', '.join(w['nodes'])) or 'see the book'}</p></article>""" for w in weeks)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Next-Word Machine: a read-together book on how chatbots work, for kids 8 to 10</title>
<meta name="description" content="A free book a grown-up and a child of 8 to 10 read together, one weekend at a time: from a tally table of a story to how a chatbot picks its next word. Every idea is a dot on a map of the science behind large language models.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Fraunces:opsz,wght@9..144,600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fbf7ee,#14170f);--ink:light-dark(#1d2a1a,#e9ecdf);--mute:light-dark(#5b6656,#a7b0a0);--acc:light-dark(#b4540f,#f0a05c);--field:light-dark(#f1ead9,#1f241a);--rule:light-dark(#ddd3bd,#343b2c);--ring:light-dark(#c2189f,#f05fd0)}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.55 "Atkinson Hyperlegible",system-ui,sans-serif}}
.wrap{{max-width:980px;margin:0 auto;padding:0 24px}}h1,h2,h3{{font-family:Fraunces,Georgia,serif;font-weight:600;line-height:1.15;text-wrap:balance}}
header{{padding:72px 0 40px;border-bottom:1px solid var(--rule)}}h1{{font-size:clamp(40px,6vw,64px);margin:0 0 16px}}
.lede{{font-size:22px;max-width:40em;margin:0 0 28px;text-wrap:pretty}}.who{{color:var(--mute);margin:0 0 28px}}
.cta{{display:flex;gap:12px;flex-wrap:wrap}}.cta a{{display:inline-block;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:700;border:2px solid var(--acc);color:var(--acc)}}
.cta a.main{{background:var(--acc);color:var(--bg)}}.cta a:hover{{filter:brightness(1.08)}}
section{{padding:48px 0;border-bottom:1px solid var(--rule)}}h2{{font-size:32px;margin:0 0 12px}}section>.wrap>p{{max-width:42em}}
.steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;margin-top:20px;padding:0;list-style:none;counter-reset:s}}
.steps li{{background:var(--field);border-radius:10px;padding:18px 20px;counter-increment:s}}.steps li::before{{content:counter(s);display:block;font:600 28px Fraunces,serif;color:var(--acc)}}
.weeks{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin-top:20px}}
.wk{{border:1px solid var(--rule);border-radius:10px;padding:20px 22px;background:var(--field)}}.wk h3{{font-size:24px;margin:2px 0 10px}}
.num{{margin:0;color:var(--acc);font-weight:700;font-size:15px;letter-spacing:.04em;text-transform:uppercase}}.wk ol{{padding-left:1.2em;margin:0 0 12px}}
.nodes{{font-size:15px;color:var(--mute);margin:0}}.nodes span{{font-weight:700}}
.ring{{display:inline-block;width:14px;height:14px;border-radius:50%;box-shadow:inset 0 0 0 2.5px var(--ring);vertical-align:-2px}}
a{{color:var(--acc)}}footer{{padding:32px 0 56px;color:var(--mute);font-size:15px}}
</style></head><body>
<header><div class="wrap">
<h1>The Next-Word Machine</h1>
<p class="lede">A free book a grown-up and a child read together, one weekend at a time. It starts with a tally table of a short story and climbs, one small idea at a time, to how a chatbot picks its next word.</p>
<p class="who">For children of about 8 to 10, with a grown-up. Paper, pencils, cups and toy bricks. No screen needed for the child.</p>
<div class="cta"><a class="main" href="book/">Read the book</a><a href="book/next-word-machine.pdf">Download the PDF to print</a><a href="map/">See the map</a></div>
</div></header>

<section><div class="wrap">
<h2>How to use it</h2>
<ol class="steps">
<li>Print the PDF. The sheets to fill in, cut and play with are at the back.</li>
<li>Saturday: read the new ideas together, taking turns. After each idea, the child answers a short check.</li>
<li>Sunday: make or play something with your hands. That thing is the idea.</li>
<li>Each weekend starts with a check on the weekend before, so you can stop and pick up again any time.</li>
</ol>
</div></section>

<section><div class="wrap">
<h2>The weekends so far</h2>
<p>{len(weeks)} weekends, {taught} ideas. New weekends are added as they pass their checks.</p>
<div class="weeks">
{cards}
</div>
</div></section>

<section><div class="wrap">
<h2>Where this is going: the map</h2>
<p>The book is one path through a much larger map: a graph of the science behind today's large language models, from counting and fractions up to the research frontier. Each idea is a dot, and every arrow says what must come first. The ideas this book teaches carry a <span class="ring"></span> ring. You can see how far the path still goes, and that every step on it is small.</p>
<div class="cta"><a href="map/">Open the map</a></div>
</div></section>

<section><div class="wrap">
<h2>How the book is made</h2>
<p>The map comes first, and the book follows it. Each weekend is a snapshot of one section of the map, cut to a size a child can take in.</p>
<ol class="steps">
<li><b>Look ahead.</b> Several routes for the next weekends are proposed and ranked by how far each moves up the path.</li>
<li><b>Break it down.</b> An idea too big for one sitting is split into smaller ideas. Each must be placed at ages 5 to 9 by a school curriculum, or the gap is written down.</li>
<li><b>Design the hands-on part.</b> Three projects are designed and one is chosen: the child's hands do the idea, and a check on paper proves it.</li>
<li><b>Write and check.</b> Fresh readers who see only the pages so far look for any word used before it is taught. Every claim is checked against the map. A weekend is published only when all the checks pass.</li>
</ol>
<p>The steps are AI agent workflows, and their scripts, research notes and run logs are all in the <a href="{REPO}">repository</a>. Start with <a href="{REPO}/blob/main/docs/workflows/README.md">docs/workflows/README.md</a>. To make a course on another part of the map, or for another age, see <a href="{REPO}/tree/main/lessons/next-word-machine">lessons/next-word-machine</a>.</p>
</div></section>

<footer><div class="wrap">
The book and the map are free to share and adapt under <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>; the code is MIT. Source: <a href="{REPO}">{REPO.split('//')[1]}</a>. The story's characters come from Rudyard Kipling's <i>The Jungle Book</i> (1894).
</div></footer>
</body></html>
"""

if OUT.exists(): sys.exit(f"{OUT} exists: give an empty or new directory")
(OUT / "book").mkdir(parents=True)
(OUT / "index.html").write_text(page)
for f in ("index.html", "next-word-machine.pdf"):
    shutil.copy2(COURSE / "book" / f, OUT / "book" / f)
(OUT / "map" / "data").mkdir(parents=True)
shutil.copy2(ROOT / "viewer" / "index.html", OUT / "map" / "index.html")
shutil.copy2(ROOT / "viewer" / "data" / "live.json", OUT / "map" / "data" / "live.json")  # no progress.json: none is published
print(f"site -> {OUT}: {len(weeks)} weekends, {taught} ideas")
