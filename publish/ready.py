"""Whether what is merged would change the pages that are online, and how. For the task `publish`: its last line is the verdict, and
the differences are in .hobsmith/out/changes.md. SITE_REMOTE says where the public repository is."""
import difflib, html, json, os, re, subprocess, sys, tempfile
REMOTE = os.environ.get("SITE_REMOTE", "https://github.com/Hobsmith/hobsmith.github.io.git")
run = lambda *a, **k: subprocess.run(a, capture_output=True, text=True, **k)
def end(verdict, reason): print(json.dumps({"verdict": verdict, "reason": reason})); sys.exit()
def words(t):
    t = re.sub(r"(?s)<(style|script|head)\b.*?</\1>", "", t); t = re.sub(r"</(p|h\d|li|div|figcaption|tr|text|title)>", "\n", t)
    return [l for l in (re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", l))).strip() for l in t.split("\n")) if l]
def tree(d): return {os.path.relpath(os.path.join(p, f), d): os.path.join(p, f) for p, dirs, fs in os.walk(d) for f in fs if ".git" not in p.split(os.sep)}
commit = run("git", "rev-parse", "HEAD").stdout.strip()
with tempfile.TemporaryDirectory() as t:
    r = run("git", "clone", "-q", "--depth", "1", "-b", "gh-pages", REMOTE, t + "/online")
    if r.returncode: end("failed", "what is online cannot be read: " + r.stderr[-300:])
    r = run("sh", "publish/publish.sh", "--build", t + "/new")
    if r.returncode: end("faulty", (r.stdout + r.stderr)[-1500:])
    old, new = tree(t + "/online"), tree(t + "/new"); out = [f"Commit: {commit}", ""]; n = 0
    for f in sorted(set(old) | set(new)):
        a, b = (open(x[f], "rb").read() if f in x else None for x in (old, new))
        if a == b: continue
        n += 1; what = "new" if a is None else "gone" if b is None else "changed"; out.append(f"## {f}: {what}\n")
        if f.endswith(".html"):
            d = list(difflib.unified_diff(words((a or b"").decode()), words((b or b"").decode()), lineterm="", n=0))[2:]
            out += ["```diff", *[l for l in d if not l.startswith("@@")], "```"] if d else ["Only its form, no words."]
            out.append("")
    os.makedirs(".hobsmith/out", exist_ok=True); open(".hobsmith/out/changes.md", "w").write("\n".join(out)[:60000])
end("changed" if n else "nothing", f"{n} file(s) of the site differ from what is online, at {commit[:7]}")
