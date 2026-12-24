"""What must hold for every public page and text, whoever wrote it. Exit status 1 and one line for each fault."""
import html.parser, os, re, subprocess, sys, tempfile, tomllib

# The site is built by Zola, and what is checked is what a visitor gets.
BASE = "https://hobsmith.work"
OUT = tempfile.TemporaryDirectory()
SITE = os.path.join(OUT.name, "site")

bad = []
def fault(where, what): bad.append(f"{where}: {what}")
read = lambda p: open(p, encoding="utf-8").read()
def walk(top, *ends):
    return sorted(os.path.join(d, f) for d, _, fs in os.walk(top) for f in fs if f.endswith(ends))
squash = lambda t: re.sub(r"\s+", " ", t).strip()

# Facts: each one quotes a file of material/, word for word.
facts = {}
for p in walk("facts", ".toml"):
    try: data = tomllib.loads(read(p))
    except tomllib.TOMLDecodeError as e: fault(p, f"is not TOML: {e}"); continue
    for f in data.get("fact", []):
        i = f.get("id", "?")
        if not re.fullmatch(r"F-\d{3}", i): fault(p, f"fact id `{i}` is not like F-001")
        if i in facts: fault(p, f"fact {i} is there twice")
        facts[i] = f
        src = f.get("source", "")
        if not (src.startswith(("material/", "hobsmith/", "record/")) and ".." not in src and os.path.isfile(src)): fault(p, f"{i}: source `{src}` is no file of material/, hobsmith/ or record/"); continue
        if len(squash(f.get("quote", ""))) < 12: fault(p, f"{i}: the quote is missing or too short"); continue
        if squash(f["quote"]) not in squash(read(src)): fault(p, f"{i}: its quote does not stand in {src} word for word")
        if not f.get("claim"): fault(p, f"{i}: has no claim")

# Names that are not public stand on this machine only, one regular expression a line: a list here would give them away.
own = os.path.expanduser(os.environ.get("PRIVATE_NAMES", "~/.config/hobsmith/private-names"))
private = [l.strip() for l in read(own).split("\n") if l.strip() and not l.startswith("#")] if os.path.isfile(own) else []
NEVER = [(n, "names something that is not public") for n in private] + [(r"/home/\w+|[\w.]+@(?!example)[\w-]+\.\w{2,}", "has a private path or an e-mail address"),
    (r"\b(revolutionary|game.?chang\w+|cutting.edge|seamless\w*|effortless\w*|unleash\w*|supercharg\w+|next.gen\w*|world.class|unparalleled|empower\w*|leverag\w+|elevate|delve|robust)\b", "is an advertising word; say what it does"),
    (r"\b(certified|guarantee[sd]?|bug.free|error.free|100 ?%)", "promises what nobody can promise"), (r"lorem ipsum|\bTODO\b|\bTBD\b|placeholder", "is unfinished text")]
def words(where, text):
    for rx, why in NEVER:
        for m in re.finditer(rx, text, re.I):
            if re.search(r"(\bno|\bnot|n't|never|nothing|certifies nothing)\W+(\w+\W+){0,4}$", text[max(0, m.start() - 60):m.start()], re.I) and "promises" in why: continue
            fault(where, f"`{m.group(0)}` {why}")
manual = read("material/manual.md") if os.path.isfile("material/manual.md") else ""
def commands(where, text):
    for c in re.findall(r"^\s*(?:\$ )?hobsmith ([a-z][a-z-]*)", text, re.M):
        if not re.search(rf"hobsmith {re.escape(c)}\b", manual): fault(where, f"`hobsmith {c}` is not a command in material/manual.md")

class Page(html.parser.HTMLParser):
    VOID = {"meta", "link", "img", "br", "hr", "input", "source", "col", "wbr", "path", "circle", "rect", "line", "use", "polyline", "polygon", "ellipse", "stop"}
    def __init__(s, p):
        super().__init__(); s.p = "the built page /" + os.path.relpath(p, SITE).removesuffix("index.html"); s.file = p; s.stack, s.ids, s.links, s.count, s.text, s.code, s.has = [], set(), [], {}, [], [], {}
    def handle_starttag(s, t, a):
        a = dict(a); at = f"{s.p}:{s.getpos()[0]}"; s.count[t] = s.count.get(t, 0) + 1
        if t not in s.VOID: s.stack.append((t, a, at))
        if a.get("id"):
            if a["id"] in s.ids: fault(at, f"id `{a['id']}` is there twice")
            s.ids.add(a["id"])
        if t == "html" and not a.get("lang"): fault(at, "<html> has no lang")
        if t == "meta" and a.get("name"): s.has[a["name"]] = a.get("content", "")
        if t == "img" and "alt" not in a: fault(at, "an image without alt")
        # One script of our own, which the page does without: the copy button (allowed for PI-HS-018 on 24 December 2026).
        if t == "script" and not (re.fullmatch(re.escape(BASE) + r"/copy\.js(\?h=\w+)?", a.get("src") or "") and "defer" in a): fault(at, "scripts are not used here, but for site/static/copy.js, loaded with `defer`")
        for k in ("src", "href", "poster", "srcset"):
            v = a.get(k)
            if v is None: continue
            if t in ("a",) : s.links.append((v, at))
            elif re.match(r"(https?:)?//", v) and not (v + "/").startswith(BASE + "/"): fault(at, f"loads `{v}` from elsewhere; the pages load nothing from other sites")
            else: s.links.append((v, at))
        for f in (a.get("data-fact") or "").split():
            if f not in facts: fault(at, f"names fact {f}, which is not in facts/")
    def handle_endtag(s, t):
        if t in s.VOID: return
        if not s.stack or s.stack[-1][0] != t: fault(f"{s.p}:{s.getpos()[0]}", f"</{t}> closes " + (f"<{s.stack[-1][0]}> of {s.stack[-1][2]}" if s.stack else "nothing"))
        while s.stack and s.stack.pop()[0] != t: pass
    def handle_startendtag(s, t, a):
        s.handle_starttag(t, a)
        if t not in s.VOID: s.handle_endtag(t)
    def handle_data(s, d):
        tags = {t for t, _, _ in s.stack}; at = f"{s.p}:{s.getpos()[0]}"
        if tags & {"style"}: return
        if tags & {"pre", "code"}: s.code.append(d); commands(at, d); words(at, d); return
        s.text.append(d); words(at, d)
        if re.search(r"\d", re.sub(r"\b404\b", "", d)) and not tags & {"title", "time", "footer", "svg", "ol"} and not any("data-fact" in a for _, a, _ in s.stack):
            fault(at, f"a number without a fact: `{squash(d)[:70]}`; in Markdown write {{{{ <fact id=\"F-...\" text=\"...\" /> }}}}, in a template data-fact=\"F-...\"")

if walk("site/content", ".md"):
    b = subprocess.run(["zola", "--root", "site", "build", "--base-url", BASE, "--output-dir", SITE, "--force"], capture_output=True, text=True)
    if b.returncode: fault("site", "Zola cannot build it: " + squash(b.stdout + b.stderr)[:1500])
pages = [p for p in walk(SITE, ".html") if os.path.basename(p) != "404.html" or os.path.isfile("site/templates/404.html")]; seen = {}
for p in pages:
    g = Page(p); g.feed(read(p)); g.close(); seen[p] = g
    for t, _, at in g.stack: fault(at, f"<{t}> is never closed")
    p = g.p
    if g.count.get("h1") != 1: fault(p, "needs exactly one <h1>")
    if not g.count.get("title"): fault(p, "has no <title>")
    if not g.has.get("description"): fault(p, "has no description for search engines")
    if "width=device-width" not in g.has.get("viewport", ""): fault(p, "has no viewport line for phones")
for p, g in seen.items():
    for v, at in g.links:
        if (v + "/").startswith(BASE + "/"): v = v[len(BASE):] or "/"
        if re.match(r"(https?:|mailto:)", v):
            if not re.match(r"https://(github\.com/(Hobsmith|sjames/syscribe|sjames)\b|sjames\.github\.io/syscribe|hobsmith\.(work|github\.io)|www\.apache\.org|opencode\.ai|rustup\.rs|git-scm\.com|www\.getzola\.org|arxiv\.org/abs/\d{4}\.\d{5}$|github\.com/steveyegge/beads$)", v): fault(at, f"links to `{v}`; ask for it if the page needs it")
            continue
        f, _, frag = v.partition("#"); f = f.split("?")[0]
        if f.startswith("/"): target = SITE + f
        else: target = os.path.normpath(os.path.join(os.path.dirname(p), f)) if f else p
        if os.path.isdir(target): target = os.path.join(target, "index.html")
        if not os.path.isfile(target): fault(at, f"`{v}` leads nowhere"); continue
        if frag and target in seen and frag not in seen[target].ids: fault(at, f"`{v}`: that page has no id `{frag}`")
for p in walk("site/static", ".css"):
    for m in re.finditer(r"@import|url\(\s*['\"]?(https?:)?//[^)]*", read(p)): fault(p, f"`{m.group(0)}` loads from elsewhere")
for p in walk("site/static", ".png", ".jpg", ".webp", ".gif", ".svg"):
    if os.path.getsize(p) > 600_000: fault(p, "is larger than 600 kB")

# Other texts: a paragraph with a number names its fact in a comment: <!-- F-001 -->
for p in walk("press", ".md") + walk("strategy", ".md"):
    t = read(p); fenced = "".join(re.findall(r"```.*?```", t, re.S)); commands(p, fenced)
    words(p, "\n".join(l for l in t.split("\n") if not l.startswith("> Never:")))
    for f in re.findall(r"\bF-\d{3}\b", t):
        if f not in facts: fault(p, f"names fact {f}, which is not in facts/")
    if p.startswith("press"):
        for para in re.sub(r"```.*?```", "", t, flags=re.S).split("\n\n"):
            plain = re.sub(r"<!--.*?-->|\]\([^)]*\)|`[^`]*`|^\s*\d+\.|^#+.*$|https?://\S+|Apache(?: License)?,? (?:Version )?2\.0", "", para, flags=re.M | re.S)
            if re.search(r"\d", plain) and not re.search(r"<!--[^>]*F-\d{3}", para): fault(p, f"a number without a fact: `{squash(plain)[:70]}`; add <!-- F-... --> to the paragraph")
print("\n".join(bad) if bad else f"{len(pages)} page(s), {len(facts)} fact(s): nothing wrong")
sys.exit(bool(bad))
