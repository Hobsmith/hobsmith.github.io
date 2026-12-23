"""Puts the pages of one commit online. Works on a clone of its own, so that only what is committed goes out."""
import json, os, re, subprocess, sys, tempfile
r = json.load(sys.stdin); commit = r["input"]["commit"].strip()
root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
remote = r["settings"].get("remote") or "https://github.com/Hobsmith/hobsmith.github.io.git"
def no(why): print(json.dumps({"ok": False, "message": why[-1500:]})); sys.exit()
def do(*a, cwd=root, env=None):
    x = subprocess.run(a, cwd=cwd, capture_output=True, text=True, env={**os.environ, "GIT_TERMINAL_PROMPT": "0", **(env or {})})
    if x.returncode: no(f"`{' '.join(a[:3])}`: {x.stdout[-700:]} {x.stderr[-700:]}")
    return x.stdout.strip()
if not re.fullmatch(r"[0-9a-f]{7,40}", commit): no(f"`{commit}` is no commit")
commit = do("git", "rev-parse", "--verify", commit + "^{commit}")
if subprocess.run(["git", "merge-base", "--is-ancestor", commit, "HEAD"], cwd=root).returncode: no("that commit is not part of what is merged")
public = (do("git", "ls-remote", remote, "refs/heads/main").split() or [""])[0]
if public and subprocess.run(["git", "merge-base", "--is-ancestor", public, commit], cwd=root, capture_output=True).returncode: no("what is public has something that is not here, or is newer already; nothing was changed")
with tempfile.TemporaryDirectory() as t:
    do("git", "clone", "-q", root, t + "/r"); w = t + "/r"; do("git", "checkout", "-q", "--detach", commit, cwd=w)
    do("python3", "publish/private.py", commit, *([public] if public else []), cwd=w)
    said = do("sh", "publish/publish.sh", cwd=w, env={"SITE_REMOTE": remote})
    do("git", "push", "-q", remote, f"{commit}:refs/heads/main", cwd=w)
print(json.dumps({"ok": True, "message": said.split("\n")[-1]}))
