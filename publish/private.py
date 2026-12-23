"""Stops what must not become public: names that are not public (on this machine, in ~/.config/hobsmith/private-names), private
paths, addresses and keys, in every file of a commit and in the messages since what is public already.
python3 publish/private.py COMMIT [WHAT IS PUBLIC]"""
import os, re, subprocess, sys
g = lambda *a: subprocess.run(["git", *a], capture_output=True, check=True).stdout.decode("utf-8", "replace")
commit, public = sys.argv[1], (sys.argv[2:] or [""])[0]
own = os.path.expanduser(os.environ.get("PRIVATE_NAMES", "~/.config/hobsmith/private-names"))
if not os.path.isfile(own): sys.exit(f"{own} is missing: without the list of names nothing goes out from here")
rules = [(l.strip(), "a name that is not public") for l in open(own) if l.strip() and not l.startswith("#")] + [
    (r"/home/(?!\w*\bexample)[a-z]\w+/", "a private path"), (r"[\w.+-]+@(?!example|localhost|users\.noreply)[\w-]+\.(?:com|org|net|io|de|in)\b", "an e-mail address"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY|\bgh[pousr]_[A-Za-z0-9]{20,}|\bsk-[A-Za-z0-9_-]{20,}", "a key")]
bad = []
def look(where, text):
    for rx, why in rules:
        for m in re.finditer(rx, text, re.I): bad.append(f"{where}: {why}" + ("" if "name" in why or "key" in why else f": {m.group(0)}"))
for f in g("ls-tree", "-r", "--name-only", commit).splitlines():
    if not f.endswith((".png", ".woff2", ".jpg")): look(f, g("show", f"{commit}:{f}"))
look("a commit message", g("log", "--format=%an %ae%n%cn %ce%n%B", *( [f"{public}..{commit}"] if public else [commit])))
print("\n".join(sorted(set(bad))[:40]) or "nothing private")
sys.exit(bool(bad))
