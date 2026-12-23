"""Pictures of a page as a visitor sees it: on a computer and a phone, light and dark.

python3 hobsmith/checks/shoot.py / [--part TOP HEIGHT] [--out FOLDER]      a page of the site, as `/` or `/about/`; Zola builds it first
python3 hobsmith/checks/shoot.py design/a.html ...                          any HTML file
Writes FOLDER/<page>-<1280|390>-<light|dark>.png, by default into .hobsmith/shots/. Without --part the whole page, up to 5000 pixels.
"""
import argparse, contextlib, functools, http.server, json, os, re, subprocess, sys, tempfile, threading

@contextlib.contextmanager
def served():
    """The built site and this repository (under /_repo/) on a port of this machine. Gives the address and a folder that is served, too."""
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def end_headers(self): self.send_header("Cache-Control", "no-store"); super().end_headers()
    with tempfile.TemporaryDirectory() as t:
        s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=t))
        base = f"http://127.0.0.1:{s.server_port}"
        if any(f.endswith(".md") for _, _, fs in os.walk("site/content") for f in fs):
            b = subprocess.run(["zola", "--root", "site", "build", "--base-url", base, "--output-dir", t, "--force"], capture_output=True, text=True)
            if b.returncode: sys.exit("Zola cannot build the site: " + b.stdout[-1500:] + b.stderr[-1500:])
        os.symlink(os.getcwd(), os.path.join(t, "_repo"))
        threading.Thread(target=s.serve_forever, daemon=True).start()
        try: yield base, t
        finally: s.shutdown()

def shoot(at, page, out, part=None, sizes=((1280, 5000), (390, 5000)), schemes=("light", "dark")):
    os.makedirs(out, exist_ok=True); made = []; n = [0]
    base, root = at
    url = "/_repo/" + os.path.relpath(page) if os.path.isfile(page) else "/" + page.strip("/") + ("/" if page.strip("/") and "." not in page else "")
    if not os.path.isfile(page) and not os.path.isfile(root + url + ("index.html" if url.endswith("/") else "")): sys.exit(f"the site has no page {url}")
    name = re.sub(r"\W+", "-", os.path.splitext(page)[0]).strip("-") or "start"
    with tempfile.TemporaryDirectory() as t:
        def chrome(*a):
            return subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={t}/chrome", "--hide-scrollbars", "--virtual-time-budget=3000", *a], capture_output=True, text=True, timeout=90)
        for w, most in sizes:
            for scheme in schemes:
                # The page in a frame of just this width: a window of Chrome cannot be as narrow as a phone.
                def frame(h, top=0, tell=False):
                    n[0] += 1; f = os.path.join(root, f"_frame{n[0]}.html")  # a name of its own: Chrome keeps what it has seen
                    say = "<script>onload=()=>{const d=document.querySelector('iframe').contentDocument.documentElement;document.title='H'+d.scrollHeight+'W'+d.scrollWidth}</script>" if tell else ""
                    open(f, "w").write(f'<!doctype html><meta name="color-scheme" content="{scheme}"><body style="margin:0;overflow:hidden"><iframe src="{url}" style="border:0;display:block;width:{w}px;height:{h}px;margin-top:-{top}px;color-scheme:{scheme}"></iframe>{say}')
                    return f"{base}/_frame{n[0]}.html"
                dark = ["--blink-settings=preferredColorScheme=" + ("0" if scheme == "dark" else "1")]
                m = re.search(r"<title>H(\d+)W(\d+)", chrome(*dark, "--dump-dom", f"--window-size={max(w, 520)},900", frame(900, tell=True)).stdout)
                full, wide = (int(m[1]), int(m[2])) if m else (most, w)
                top, h = part if part else (0, min(full, most))
                png = os.path.join(out, f"{name}-{w}-{scheme}" + (f"-from{top}" if part else "") + ".png")
                r = chrome(*dark, f"--window-size={max(w, 520)},{h}", f"--screenshot={os.path.abspath(png)}", frame(max(full, top + h), top))
                if not os.path.isfile(png): sys.exit(f"no picture of {page}: {r.stderr[-300:]}")
                made.append({"file": png, "width": w, "scheme": scheme, "page_height": full, "page_width": wide})
    return made

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("page"); a.add_argument("--part", nargs=2, type=int); a.add_argument("--out", default=".hobsmith/shots"); a = a.parse_args()
    with served() as at: made = shoot(at, a.page, a.out, a.part)
    for m in made:
        print(f"{m['file']}: the page is {m['page_height']} pixels high" + (f" and {m['page_width']} WIDE, wider than the screen of {m['width']}" if m["page_width"] > m["width"] else ""))
