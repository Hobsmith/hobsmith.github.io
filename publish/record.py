"""Writes `record/`: what became of each work item, step by step, with every review in full. From Hobsmith's journal on
this machine. Usage: python3 publish/record.py [FOLDER OF THE JOURNAL]"""
import json, os, sqlite3, sys, datetime
D = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/.local/state/hobsmith/hobsmith-site")
db = sqlite3.connect(f"file:{D}/journal.sqlite?mode=ro", uri=True)
home = os.path.expanduser("~")
clean = lambda t: (t or "").replace(D + "/work/", "").replace(home, "~")
local = lambda t: datetime.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone().strftime("%d %B, %H:%M")
names = {}
for f in sorted(os.listdir("model/Plan")):
    for l in open(f"model/Plan/{f}", encoding="utf-8"):
        if l.startswith("name:"): names[f[:-3]] = l[5:].strip().strip("'\""); break
steps, reviews = {}, {}
for l in open(f"{D}/events.jsonl", encoding="utf-8"):
    e = json.loads(l)
    if e["type"] == "node_exit" and e.get("item"): steps.setdefault(e["item"], []).append(e)
for item, at, name, sort, verdict, ev in db.execute("select item, at, check_name, sort, verdict, evidence from verdict where sort='agent' or check_name in ('look','pages','plan-proposal') order by id"):
    reviews.setdefault(item, []).append((datetime.datetime.fromisoformat(at + "+00:00"), name, sort, verdict, ev))
os.makedirs("record", exist_ok=True)
index = ["# The record", "", "What became of each work item: who did what, how long it took, what the next one said to it, and what was sent back. Written by `publish/record.py` from Hobsmith's journal; private paths are left out, nothing else.", ""]
for item in sorted(steps):
    out = [f"# {item}: {names.get(item, '')}", ""]
    back = 0
    for s in steps[item]:
        took = s.get("duration_ms", 0) / 60000
        v = s["verdict"]; back += v in ("revise", "ugly", "fail", "breach")
        out += [f"## {local(s['at'])}: `{s['node']}` said `{v}`" + (f", after {took:.0f} min" if took >= 1 else ""), ""]
        if s.get("reason"): out += [clean(s["reason"]).strip(), ""]
        t = datetime.datetime.fromisoformat(s["at"].replace("Z", "+00:00"))
        for r in [r for r in reviews.get(item, []) if abs((r[0] - t).total_seconds()) <= 5 and r[4] and r[3] == (v if r[2] == "agent" else r[3])]:
            if r[2] == "agent":
                for f in json.loads(r[4]):
                    out += [f"- **{f.get('severity')}**, `{clean(f.get('where'))}`: {clean(f.get('what'))}", f"  *Because:* {clean(f.get('because'))}", f"  *Check:* {clean(f.get('check'))}"]
            elif s["node"] in (r[1], "gate", "plan"):
                out += ["```", clean(r[4]).strip()[:6000], "```"]
            out += [""]
    open(f"record/{item}.md", "w", encoding="utf-8").write("\n".join(out).rstrip() + "\n")
    index.append(f"- [{item}]({item}.md): {names.get(item, '')} ({len(steps[item])} steps, sent back {back} times)")
open("record/README.md", "w", encoding="utf-8").write("\n".join(index) + "\n")
print(len(steps), "item(s)")
