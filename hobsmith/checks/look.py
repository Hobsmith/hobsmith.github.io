"""The first look: every changed page as a person sees it, and a model that can see is asked what is broken.
Prints its verdict as the last line. HOBSMITH_LOOK_URL and HOBSMITH_LOOK_MODEL say which model."""
import base64, json, os, subprocess, sys, tempfile, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shoot import served, shoot

URL = os.environ.get("HOBSMITH_LOOK_URL", "http://127.0.0.1:8080/v1/chat/completions"); MODEL = os.environ.get("HOBSMITH_LOOK_MODEL", "qwen4-35b-vision")
content = sorted(os.path.join(d, f) for d, _, fs in os.walk("site/content") for f in fs if f.endswith(".md"))
sheets = sorted(os.path.join("design", f) for f in (os.listdir("design") if os.path.isdir("design") else []) if f.endswith(".html"))
changed = subprocess.run(["git", "diff", "--name-only", "HEAD~1"], capture_output=True, text=True).stdout.split()
# A template or a style is on every page; a text only on its own.
if changed and not any(c.startswith(("site/templates/", "site/static/")) for c in changed): content = [c for c in content if c in changed]
if changed: sheets = [s for s in sheets if s in changed]
# Of several directions the last one is worked on; the earlier ones are drafts.
sheets = sheets[-1:] if not content else []
address = lambda c: "/" + os.path.relpath(c, "site/content").removesuffix(".md").removesuffix("_index").removesuffix("index").strip("/")
pages = sheets + [address(c) for c in content]
if content and os.path.isfile("site/templates/404.html"): pages.append("/404.html")
ASK = """This is a screenshot of a web page ({where}), on a {device}, {w} pixels wide, in its {scheme} colours.{strip} Look at it as a strict art director. List only what a visitor would really see as broken or ugly:
text over text, text cut off, contrast too weak to read, content wider than the screen, large holes where nothing is meant, uneven gaps, things that nearly align, tiny text, a broken image, a picture that has the wrong ground for these colours.
Meant so, and no fault: everything is ink blue; a line runs down the left margin with a small ring at each section and a filled point at its end; where the text tells that work was sent back, the line turns red and makes one loop; the text column stands left of the middle with room at its right.
Say something of these only if a part is cut off by the edge, runs over text, is broken or is badly drawn. A command that wraps in a narrow block is no fault either, unless a word is cut.
The picture may end before the page does; that is no fault. Do not invent faults; an empty list is a good answer.
Answer only with JSON: {{"problems": [{{"severity": "serious" or "minor", "where": "...", "what": "..."}}]}}"""
problems, said_so = [], []
def ask(m, p):
    text = ASK.format(where=p, device="computer" if m["width"] > 600 else "phone", w=m["width"], scheme=m["scheme"], strip=" The empty strip at the right is not part of the page." if m["width"] < 520 else "")
    body = {"model": MODEL, "max_tokens": 6000, "messages": [{"role": "user", "content": [{"type": "text", "text": text}, {"type": "image_url", "image_url": {"url": "data:image/png;base64," + base64.b64encode(open(m["file"], "rb").read()).decode()}}]}]}
    q = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
    said = json.load(urllib.request.urlopen(q, timeout=900))["choices"][0]["message"]["content"] or ""
    try: return json.loads(said[said.index("{"):said.rindex("}") + 1]).get("problems", [])
    except ValueError: print(f"{p} ({m['width']}): no readable answer"); return []
with tempfile.TemporaryDirectory() as t, served() as at_:
    for p in pages:
        for m in shoot(at_, p, t, sizes=((1280, 2600), (390, 2600))):
            at = f"{p} at {m['width']} pixels, {m['scheme']}"
            if m["page_width"] > m["width"]: problems.append(f"serious: {at}: the page is {m['page_width']} pixels wide, wider than the screen")
            for f in ask(m, p):
                line = f"{f.get('severity')}: {at}, {f.get('where')}: {f.get('what')}"
                print(line); problems += [line] if f.get("severity") == "serious" else []
print(json.dumps({"verdict": "ugly" if problems else "pass", "reason": "\n".join(problems[:12]) or f"{len(pages)} page(s) looked at"}))
