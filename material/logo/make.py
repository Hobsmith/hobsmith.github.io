"""Draws the hob, the logo of Hobsmith, in all its versions: `python3 make.py`. The PNG files need google-chrome."""
import math, os, subprocess, tempfile
INK, RED, PAPER = "#17306d", "#d01d21", "#f9fafc"
LIGHT = dict(B=INK, R=RED, P=PAPER); DARK = dict(B="#e8edf8", R="#ff6b6b", P="#101a33"); MASK = dict(B="#fff", R="#fff", P="#000")
BOX = (-30, -16, 246, 242); SMALL = (0, -4, 200, 200)

def ribbon(d, w0, w1, color, n=14):
    """A stroke of a pen along cubic curves, w0 wide at its start and w1 at its end."""
    at = lambda p, t: tuple((1-t)**3*p[0][i] + 3*(1-t)**2*t*p[1][i] + 3*(1-t)*t*t*p[2][i] + t**3*p[3][i] for i in (0, 1))
    pts = [at(s, k/n) for s in d for k in range(n+1) if k or s is d[0]]; left, right = [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i-1)], pts[min(len(pts)-1, i+1)]; dx, dy = b[0]-a[0], b[1]-a[1]; l = math.hypot(dx, dy)
        w = (w0 + (w1-w0)*min(1, 1.15*i/(len(pts)-1)))/2
        left.append((x-dy/l*w, y+dx/l*w)); right.append((x+dy/l*w, y-dx/l*w))
    x, y = pts[-1]; line = "L".join(f"{a:.1f} {b:.1f}" for a, b in left + right[::-1])
    return f'<path d="M{line}Z" fill="{color}"/><circle cx="{x:g}" cy="{y:g}" r="{w1/2:g}" fill="{color}"/>'

def hob(eyes="big", hammer=True, B=INK, R=RED, P=PAPER):
    line = f'stroke="{B}" stroke-linecap="round" stroke-linejoin="round"'
    out = ""
    if hammer:
        out += f'<path d="M172 208L20 62" {line} stroke-width="10"/><g transform="translate(20 62) rotate(-46.2) scale(.94)" fill="{B}" {line} stroke-width="5"><path d="M-13-13H25V13H-13C-24 13-34 9-42 1C-34-8-24-13-13-13Z"/><path d="M27-17H37V17H27Z"/></g>'
    out += f'<g fill="{P}" {line} stroke-width="8"><path d="M52 138C36 128 16 104 10 108C4 116 24 156 54 160"/><path d="M148 138C164 128 184 104 190 108C196 116 176 156 146 160"/><path d="M46 122C42 168 68 190 100 190C132 190 158 168 154 122Z"/></g>'
    dot = lambda x, r, c: f'<circle cx="{x}" cy="{149 if c == B else 145.5}" r="{r}" fill="{c}"/>'
    if eyes == "big": out += dot(79, 10, B) + dot(121, 10, B) + dot(82.5, 3.4, P) + dot(124.5, 3.4, P)
    if eyes == "wink": out += dot(80, 7.5, B) + f'<path d="M111 151Q120 142 129 151" fill="none" {line} stroke-width="6"/>'
    if eyes == "asleep": out += f'<path d="M71 148Q80 157 89 148M111 148Q120 157 129 148" fill="none" {line} stroke-width="6"/>'
    out += f'<path d="{"M88 166Q103 177 114 163" if hammer else "M90 166Q100 176 110 166"}" fill="none" {line} stroke-width="6"/>'
    out += ribbon([[(131.5,39),(138,24),(150,9),(168,10)], [(168,10),(193,12),(196,49),(172,51)], [(172,51),(150,52),(147,30),(159,15)], [(159,15),(167,5),(178,-3),(193,-5)]], 13, 7.5, R)
    return out + f'<path d="M40 126C31 92 54 62 90 54C107 50 119 45 127 34L137.500 41.500C133 50 134 56 141 64C155 80 164 100 160 126Q100 112 40 126Z" fill="{B}" {line} stroke-width="3"/>'

def small(B=INK, R=RED, P=PAPER):
    """For less than 32 pixels: thick lines, two dots, and the loop as a ring."""
    line = f'stroke="{B}" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<g fill="{P}" {line} stroke-width="14"><path d="M36 128L10 98C6 128 20 156 44 164"/><path d="M164 128L190 98C194 128 180 156 156 164"/><path d="M38 118C34 164 64 186 100 186C136 186 166 164 162 118Z"/></g>'
            f'<g fill="none" stroke="{R}" stroke-width="15" stroke-linecap="round"><path d="M126 54C129 42 134 34 141 28"/><circle cx="156" cy="27" r="19"/></g>'
            f'<path d="M32 124C26 86 54 62 92 56C106 53 114 50 122 42L138 52C140 60 146 62 152 70C166 86 172 102 168 124Z" fill="{B}" {line} stroke-width="8"/><circle cx="74" cy="149" r="12.500" fill="{B}"/><circle cx="126" cy="149" r="12.500" fill="{B}"/>')

def svg(body, box=BOX, more=""): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, box))}" role="img" aria-label="Hobsmith">{more}{body}</svg>\n'
def one_colour(body, box=BOX):
    x, y, w, h = box; r = f'x="{x}" y="{y}" width="{w}" height="{h}"'
    return svg(f'<mask id="hob" maskUnits="userSpaceOnUse" {r}><rect {r} fill="#000"/>{body}</mask><rect {r} fill="currentColor" mask="url(#hob)"/>', box)
def tab():
    """The browser tab: its colours follow the browser, light or dark."""
    b = small("var(--b)", "var(--r)", "var(--p)"); v = lambda c: ";".join(f"--{k.lower()}:{x}" for k, x in c.items())
    for k in ("fill", "stroke"):
        for n in "brp": b = b.replace(f'{k}="var(--{n})"', f'class="{k[0]}{n}"')
    # two classes on one element become one attribute
    import re
    b = re.sub(r'<[^>]+>', lambda m: (lambda t, c: t if len(c) < 2 else re.sub(r'\s*class="[^"]*"', "", t).replace(" ", f' class="{" ".join(c)}" ', 1))(m[0], re.findall(r'class="([^"]*)"', m[0])), b)
    css = f'svg{{{v(LIGHT)}}}@media(prefers-color-scheme:dark){{svg{{{v(DARK)}}}}}' + "".join(f'.f{n}{{fill:var(--{n})}}.s{n}{{stroke:var(--{n})}}' for n in "brp")
    return svg(b, SMALL, f"<style>{css}</style>")

files = {"hob.svg": svg(hob()), "hob-dark.svg": svg(hob(**DARK)), "hob-one-colour.svg": one_colour(hob(**MASK)), "hob-plain.svg": svg(hob(hammer=False)), "hob-plain-dark.svg": svg(hob(hammer=False, **DARK)),
         "hob-passed.svg": svg(hob("wink")), "hob-passed-dark.svg": svg(hob("wink", **DARK)), "hob-idle.svg": svg(hob("asleep", False)), "hob-idle-dark.svg": svg(hob("asleep", False, **DARK)), "hob-small.svg": tab(), "hob-small-one-colour.svg": one_colour(small(**MASK), SMALL)}
sq = (-67, -53, 316, 316)
files["profile.svg"] = svg(f'<rect x="-67" y="-53" width="316" height="316" fill="#e4eaf6"/>' + hob(P="#fff"), sq)
here = os.path.dirname(os.path.abspath(__file__))
for n, t in files.items(): open(os.path.join(here, n), "w").write(t)
def png(name, size, to, bg="00000000"):
    with tempfile.TemporaryDirectory() as t:
        open(t + "/p.html", "w").write(f'<style>body{{margin:0}}img{{display:block;width:{size}px;height:{size}px}}</style><img src="file://{here}/{name}">')
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", f"--user-data-dir={t}/c", "--hide-scrollbars", "--allow-file-access-from-files", f"--default-background-color={bg}", f"--window-size={size},{max(size, 500)}", f"--screenshot={t}/o.png", f"file://{t}/p.html"], check=True, capture_output=True)
        subprocess.run(["convert", t + "/o.png", "-crop", f"{size}x{size}+0+0", "+repage", "-strip", os.path.join(here, to)], check=True)
png("profile.svg", 1024, "profile.png"); png("profile.svg", 180, "touch-icon.png"); png("hob.svg", 1024, "hob.png")
