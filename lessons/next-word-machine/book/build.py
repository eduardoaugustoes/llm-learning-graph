"""Join src/*.html into book.blocks.html, then render index.html: a page to read together, with clickable checks."""
import contextlib
import io
import re
import sys
from pathlib import Path

root = Path(__file__).parent
parts = sorted((root / "src").glob("*.html"))
sys.path.insert(0, str(root.parent / "kit"))
with contextlib.redirect_stdout(io.StringIO()):
    import build as kit  # the sheets P1-P10 and the story live in kit/build.py, once
story = "<p>" + "<br>".join(kit.SENTENCES) + "</p>"
text = "\n<!-- ¶ -->\n".join(p.read_text().strip() for p in parts).replace("<!-- story from kit/build.py -->", story)
(root / "book.blocks.html").write_text(text + "\n")
blocks = [b.strip() for b in (root / "book.blocks.html").read_text().split("<!-- ¶ -->") if b.strip()]

labels = {"outline": "This weekend", "do": "Do it", "remember": "Remember", "story": "The story", "grownup": "For the grown-up", "rule": "The machine’s steps"}
weekends, body = [], []
for block in blocks:
    if block.startswith("<h2>"):
        anchor = f"w{len(weekends) + 1}"
        weekends.append((anchor, re.match(r"<h2>(.*?)</h2>", block).group(1)))
        block = block.replace("<h2>", f'<h2 id="{anchor}">', 1)
    aside = re.match(r'<aside class="(\w+)">(.*)</aside>', block, re.S)
    if aside:
        block = f'<aside class="box {aside.group(1)}"><div class="lab">{labels[aside.group(1)]}</div>{aside.group(2)}</aside>'
    body.append(block)
toc = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in weekends)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Next-Word Machine</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Fraunces:opsz,wght@9..144,600&display=swap" rel="stylesheet">
<style>
/* VOICE: a picture-book-sized chapter book read aloud on the sofa; warm, plain, never cute.
   COLOUR and TYPE: cream paper, deep green ink like the jungle, one orange accent; Atkinson Hyperlegible for easy reading, Fraunces for headings.
   LAYOUT: one wide-margin column, big type for two people reading one screen, checks as cards. */
:root{{color-scheme:light dark;--bg:light-dark(#fbf7ee,#14170f);--ink:light-dark(#1d2a1a,#e9ecdf);--mute:light-dark(#5b6656,#a7b0a0);--acc:light-dark(#b4540f,#f0a05c);--field:light-dark(#f1ead9,#1f241a);--rule:light-dark(#ddd3bd,#343b2c);--ok:light-dark(#2b6e35,#7fd18a);--bad:light-dark(#a3361a,#f0866a)}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:21px/1.6 "Atkinson Hyperlegible",Verdana,sans-serif}}
main,header{{max-width:40rem;margin:0 auto;padding:0 max(5vw,18px)}}
header{{padding-top:clamp(32px,7vw,80px)}}
h1{{font:600 clamp(40px,7vw,60px)/1.05 Fraunces,Georgia,serif;margin:0 0 .25em;text-wrap:balance}}
.sub{{color:var(--mute);margin:0 0 1.2em}}
h2{{font:600 clamp(28px,4.5vw,38px)/1.15 Fraunces,Georgia,serif;margin:2.6em 0 .6em;padding-top:.6em;border-top:3px solid var(--ink);text-wrap:balance}}
h3{{font:600 24px Fraunces,Georgia,serif;color:var(--acc);margin:2em 0 .5em}}
p{{margin:0 0 1em}}b{{font-weight:700}}a{{color:var(--acc)}}
details.toc{{margin:0 0 1.5em}}details summary{{cursor:pointer;font-weight:700;min-height:44px;display:flex;align-items:center;color:var(--acc)}}
.tt{{border-collapse:collapse;margin:0 0 1.2em;font-size:19px;background:var(--bg)}}.tt th,.tt td{{border:2px solid var(--rule);padding:6px 14px;text-align:left;vertical-align:top}}.tt th{{background:var(--field)}}
.quiz{{background:var(--field);border-radius:10px;padding:18px 20px;margin:1.6em 0;font-size:19px}}
.q{{font-weight:700;margin-bottom:12px}}.q::before{{content:"Check. ";color:var(--acc)}}
.opt{{display:block;width:100%;text-align:left;font:inherit;color:var(--ink);background:var(--bg);border:2px solid var(--rule);border-radius:8px;padding:10px 14px;margin:8px 0;min-height:48px;cursor:pointer}}
.opt:hover{{border-color:var(--ink)}}.opt:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
.opt.right{{border-color:var(--ok);box-shadow:inset 6px 0 0 var(--ok)}}.opt.wrong{{border-color:var(--bad);box-shadow:inset 6px 0 0 var(--bad)}}
.why{{font-size:18px;margin:-2px 0 10px 14px;color:var(--bad)}}.why.r{{color:var(--ok)}}
.box{{border-radius:10px;padding:14px 20px;margin:1.4em 0;background:var(--field)}}.box p{{margin:.3em 0}}.box ol{{margin:.3em 0;padding-left:1.3em}}
.lab{{font-weight:700;font-size:15px;letter-spacing:.04em;text-transform:uppercase;color:var(--acc);margin-bottom:4px}}
.box.rule{{border:2px solid var(--acc);background:none}}.box.do{{border-left:6px solid var(--acc)}}
.box.outline{{background:none;border:2px solid var(--rule)}}
.box.story{{background:none;border:2px dashed var(--rule);font:600 23px/1.7 Fraunces,Georgia,serif}}
.box.remember{{background:var(--acc);color:#fff}}.box.remember .lab{{color:#fff}}.box.remember p{{font:600 24px/1.35 Fraunces,Georgia,serif}}
.box.grownup{{background:none;border-top:2px solid var(--rule);border-radius:0;font-size:17px;color:var(--mute)}}
footer{{padding:48px 0 80px}}
@media print{{.opt{{break-inside:avoid}}.quiz,.box,.tt{{break-inside:avoid}}h2{{break-before:page}}details{{display:block}}}}
</style></head><body>
<header>{body[0]}{body[1]}<details class="toc"><summary>Contents</summary><ol>{toc}</ol></details></header>
<main>
{chr(10).join(body[2:])}
</main><footer></footer>
<script>
for(const q of document.querySelectorAll('.quiz'))q.addEventListener('click',e=>{{const b=e.target.closest('.opt');if(!b||b.dataset.done)return;b.dataset.done=1;
const ok=b.hasAttribute('data-correct');b.classList.add(ok?'right':'wrong');const w=document.createElement('p');w.className='why'+(ok?' r':'');w.textContent=b.dataset.why;b.after(w)}});
</script></body></html>"""
(root / "index.html").write_text(page)
print(f"{len(blocks)} blocks, {len(weekends)} weekend(s) -> {root / 'index.html'}")

# ---------- print edition: same blocks; checks lettered A-D, answers at the end of each weekend ----------
def plain(text):
    return re.sub(r"<[^>]+>", "", text)


printed, answers, weekend, check = [], [], 0, 0


def flush():
    if answers:
        printed.append(f'<section class="key"><h3>Answers · Weekend {weekend}</h3>{"".join(answers)}</section>')
        answers.clear()


for block in body[2:]:
    if block.startswith("<h2"):
        flush()
        weekend, check = weekend + 1, 0
    if "data-quiz" in block:
        check += 1
        q = re.search(r'<p class="q">(.*?)</p>', block, re.S).group(1)
        opts = re.findall(r'<button class="opt"([^>]*)data-why="([^"]*)">(.*?)</button>', block, re.S)
        items = "".join(f"<li>{label}</li>" for _, _, label in opts)
        right = next(i for i, (attrs, _, _) in enumerate(opts) if "data-correct" in attrs)
        printed.append(f'<div class="quiz"><p class="q">{weekend}.{check} {q}</p><ol type="A">{items}</ol>'
                       f'<p class="see">Answer at the end of this weekend.</p></div>')
        answers.append(f'<p><b>{weekend}.{check} — {"ABCD"[right]}.</b> {opts[right][1].removeprefix("Right! ")}</p>')
        continue
    key = re.search(r"<details><summary>(.*?)</summary>(.*?)</details>", block, re.S)
    if key:
        block = block.replace(key.group(0), '<p class="see">The answer key is at the end of this weekend.</p>')
        answers.append(f'<div class="keytable"><p><b>{plain(key.group(1)).split(" (")[0]}</b></p>{key.group(2)}</div>')
    printed.append(block)
flush()

css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
print_page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>The Next-Word Machine</title>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Fraunces:opsz,wght@9..144,600&display=swap" rel="stylesheet">
<style>{css}
:root{{color-scheme:light}}@page{{size:letter;margin:18mm 18mm 20mm}}body{{font-size:15pt;background:#fff}}main,header{{max-width:none;padding:0}}
header{{padding-top:30mm;break-after:page}}details.toc{{display:none}}
h2{{break-before:page;margin-top:0}}.quiz{{font-size:14pt}}.quiz ol{{margin:.2em 0;padding-left:1.6em}}.quiz li{{margin:.2em 0}}
.see{{font-size:12pt;color:var(--mute);margin:.4em 0 0}}.key{{break-before:page}}.key p{{font-size:13pt;margin:.5em 0}}
.key h3{{margin-top:0}}.keytable{{break-inside:avoid;margin-top:1em}}
</style></head><body><header>{body[0]}{body[1]}<p>The sheets P1–P{len(kit.SHEETS)} are at the back of this book.</p></header>
<main>{chr(10).join(printed)}</main></body></html>"""
(root / "print.html").write_text(print_page)
print(f"print edition: {weekend} weekend(s) -> {root / 'print.html'}")
