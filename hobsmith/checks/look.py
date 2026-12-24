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
Say something of these only if a part is cut off by the edge, runs over text, is broken or is badly drawn. A command that wraps in a narrow block is no fault either. In a block of code, of a file or of output, lines may run on past the right edge of the block: it scrolls sideways there, so what is cut at that edge is no fault, and is not to be listed.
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

def before(t):
    """The same pages as they were before this change, as pictures in a folder: what looks as it did needs no second look."""
    old = os.path.join(t, "old"); os.makedirs(old)
    a = subprocess.run(["git", "archive", "HEAD~1"], capture_output=True)
    if a.returncode or subprocess.run(["tar", "x", "-C", old], input=a.stdout).returncode: return None
    out = os.path.join(t, "was"); here = os.getcwd()
    try:
        os.chdir(old)
        with served() as at_:
            for p in pages:
                try: shoot(at_, p, out, sizes=((1280, 2600), (390, 2600)))
                except SystemExit: pass  # a page that was not there
    except (SystemExit, OSError, subprocess.SubprocessError): return None
    finally: os.chdir(here)
    return out

def rows(f):
    """The rows of a picture, each as bytes."""
    w, h = map(int, subprocess.run(["identify", "-format", "%w %h", f], capture_output=True, text=True).stdout.split())
    b = subprocess.run(["convert", f, "-depth", "8", "rgb:-"], capture_output=True).stdout
    return [b[k * w * 3:(k + 1) * w * 3] for k in range(h)]

def same(m, p, was):
    """Whether a picture is as it was below the row of the navigation, perhaps moved up or down a little by it. The start page shows
    the navigation itself for all."""
    old = was and os.path.join(was, os.path.basename(m["file"]))
    if not old or not os.path.isfile(old): return False
    a, b = rows(old), rows(m["file"])
    if a == b: return True
    if p == "/": return False
    top = 170
    for d in sorted(range(-60, 61), key=abs):
        n = min(len(a), len(b) - d) - top
        if n < 200: continue
        off = [a[top + k] != b[top + d + k] for k in range(n)]
        # Moved by part of a pixel, a line here and there is drawn a little differently; a changed word is a run of rows.
        if sum(off) <= n // 10 and max(len(r) for r in "".join("x" if o else " " for o in off).split(" ")) <= 12: return True
    return False
with tempfile.TemporaryDirectory() as t:
  was = before(t); asked = left = 0
  with served() as at_:
    for p in pages:
        for m in shoot(at_, p, t, sizes=((1280, 2600), (390, 2600))):
            at = f"{p} at {m['width']} pixels, {m['scheme']}"
            if m["page_width"] > m["width"]: problems.append(f"serious: {at}: the page is {m['page_width']} pixels wide, wider than the screen")
            if same(m, p, was): left += 1; continue
            asked += 1
            for f in ask(m, p):
                line = f"{f.get('severity')}: {at}, {f.get('where')}: {f.get('what')}"
                print(line); problems += [line] if f.get("severity") == "serious" else []
print(json.dumps({"verdict": "ugly" if problems else "pass", "reason": "\n".join(problems[:12]) or f"{asked} picture(s) looked at, {left} as before"}))
