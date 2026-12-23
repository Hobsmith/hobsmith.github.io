"""Makes site/static/share.png, the picture for shared links, of site/static/share.svg: `python3 publish/share.py`. Needs google-chrome."""
import os, subprocess, tempfile
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); s = root + "/site/static/"; f = "file://" + s + "fonts/"
face = lambda name, file, more="": f'@font-face{{font-family:"{name}";src:url("{f}{file}");{more}}}'
style = face("Alegreya", "alegreya/alegreya-latin-wght-normal.woff2", "font-weight:400 900") + face("Alegreya Sans", "alegreya-sans/alegreya-sans-latin-400-normal.woff2") + face("Commit Mono", "commit-mono/commit-mono-latin-400-normal.woff2")
with tempfile.TemporaryDirectory() as t:
    open(t + "/p.html", "w").write(f"<style>{style}body{{margin:0}}svg{{display:block;width:1200px;height:630px}}</style>" + open(s + "share.svg").read())
    subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", f"--user-data-dir={t}/c", "--hide-scrollbars", "--window-size=1200,630", "--allow-file-access-from-files", "--virtual-time-budget=3000", f"--screenshot={s}share.png", f"file://{t}/p.html"], check=True, capture_output=True)
print("site/static/share.png")
