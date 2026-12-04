"""MCM slide kit: approved layouts for text carousels and reel covers, skinned by her look.

Approved by Rica, 2026-11-30 (7 rounds on Lu's look). The layouts carry no colors, fonts or logo of their own:
they all come from the spec's "look" (taken from departments/content/look.md, else about-me/brand.md).

Usage:  python3 slides.py <spec.json> <outdir>          (writes one HTML page per slide)
        node check.js <outdir>/*.html                    (renders PNGs next to them and runs the hard rules)
Fonts:  npm install --prefix <kit-cache> @fontsource/<font-slug>   then  FONTS_DIR=<kit-cache>/node_modules/@fontsource

spec.json:
{
  "look": {"bg": "#2A1846", "heading": "#FFFFFF", "accent": "#C8A962", "body": "#FFFFFF", "muted": "#C9B8E8",
           "font_heading": "Lora", "font_body": "Poppins", "logo": "logo-light.png", "name": "Her Name"},
  "slides": [ {"layout": "cover", ...}, {"layout": "text", ...}, ... ],      (layouts and fields: README.md)
  "reel_cover": {"kicker": "...", "title": "..."},                          (optional, no photo)
  "reel_cover_photo": {"photo": "cover-photo.jpg", "title": "..."}          (optional, her photo)
  "reel_cover_split": {"photo": "frame.jpg", "top": "...", "bottom": "..."}  (optional, her photo or a reel frame:
                       the hook's first part on top, its turn below her face; Rica 2026-12-04)
}
Paths in the spec are relative to the spec file. In copy: *word* = accent color; a new line = a new statement;
a body line starting with "!" = the punch line (bold, bigger).
"""
import json, os, sys, html, re

FONTS = os.environ.get("FONTS_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "node_modules/@fontsource"))
LOOK = {}
SIDE = 72  # side margin: no closer, the profile grid crops ~34px off each side of slide 1
TOP = 150  # the content area starts here; slides center their text in it

def lighten(hexc, f=0.10):
    h = hexc.lstrip("#"); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % tuple(int(c + (255 - c) * f) for c in (r, g, b))

def rgba(hexc, a):
    h = hexc.lstrip("#"); return "rgba(%d,%d,%d,%s)" % (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def slug(fam):
    return fam.strip().lower().replace(" ", "-")

def fontface():
    out = []
    for fam in {LOOK["font_heading"], LOOK["font_body"]}:
        for w in ("400", "500", "600", "700"):
            for s in ("normal", "italic"):
                f = f"{FONTS}/{slug(fam)}/files/{slug(fam)}-latin-{w}-{s}.woff2"
                if os.path.exists(f):
                    out.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{s};src:url('file://{f}') format('woff2');}}")
    if not out:
        sys.stderr.write(f"fonts not found in {FONTS}: install @fontsource/{slug(LOOK['font_heading'])} and @fontsource/{slug(LOOK['font_body'])}\n")
    return "\n".join(out)

def acc(t):
    """*word* -> accent span; punctuation right after the accent word takes the accent color too."""
    t = html.escape(t)
    return re.sub(r"\*([^*]+)\*([.,!?;:…]*)", r'<span class="acc">\1\2</span>', t)

def tl(t, gap=0.32):
    """Title: every sentence is its own block, with space between (a double space on covers)."""
    parts = [x for x in (t.split("\n") if "\n" in t else re.split(r"(?<=[.!?])\s+|(?<=[.!?]\*)\s+", t)) if x.strip()]
    return "".join(f'<div style="margin-top:{0 if k == 0 else gap}em">{acc(x.strip())}</div>' for k, x in enumerate(parts))

def bl(t):
    """Body: one statement per line (split on newlines in the copy), with space between."""
    out = []
    for k, x in enumerate([y.strip() for y in t.split("\n") if y.strip()]):
        punch = x.startswith("!") or (x.startswith("*") and x.endswith(("*", "*.", "*!", "*?")) and x.count("*") == 2)
        x = x.lstrip("! ")
        style = "font-weight:700;font-size:54px;line-height:1.2" if punch else ""
        out.append(f'<div data-statement style="margin-top:{0 if k == 0 else (52 if punch else 28)}px;{style}">{acc(x)}</div>')
    return "".join(out)

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:#000}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;
  background:radial-gradient(120% 80% at 85% 0%, var(--bg2) 0%, var(--bg) 60%);
  color:var(--body);font-family:var(--fb),sans-serif}}
.slide.reel{{height:1920px}}
.acc{{color:var(--accent)}}
.kicker{{font-family:var(--fb);font-weight:600;font-size:32px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}}
.title{{font-family:var(--fh);font-weight:700;color:var(--heading);letter-spacing:-.015em}}
.body{{font-size:46px;line-height:1.42;color:var(--body)}}
.title,.body{{text-wrap:pretty}}
.body.muted{{color:var(--muted)}}
.rule{{width:96px;height:5px;background:var(--accent);border-radius:3px;flex:none}}
.footer{{position:absolute;left:{SIDE}px;right:{SIDE}px;bottom:60px;height:72px;display:flex;align-items:center;justify-content:space-between}}
.footer img{{opacity:.95}}
.footer .name{{font-family:var(--fb);font-size:30px;color:var(--muted)}}
.dots{{display:flex;gap:12px}}.dots i{{width:10px;height:10px;border-radius:50%;background:var(--muted);opacity:.45}}
.dots i.on{{opacity:1;background:var(--accent)}}
.arrow{{font-family:var(--fb);font-size:56px;color:var(--accent);width:320px;text-align:right}}
.content{{position:absolute;left:{SIDE}px;right:{SIDE}px;top:{TOP}px;bottom:200px;display:flex;flex-direction:column;justify-content:flex-start}}
"""

def brand_html(h):
    return f'<img src="file://{LOOK["logo"]}" style="height:{h}px">' if LOOK.get("logo") else f'<span class="name" style="font-size:{max(30, round(h * 0.5))}px">{html.escape(LOOK["name"])}</span>'

def footer(i, n, arrow=True):
    arrow = arrow and i < n - 1  # no swipe arrow on the last slide, whatever its layout
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(n)) if n > 1 else ""  # one slide: no page dots
    return f'<div class="footer"><div style="width:320px">{brand_html(LOOK.get("logo_size", 104))}</div><div class="dots">{dots}</div><div class="arrow">{"→" if arrow else ""}</div></div>'

def cover(d, i, n):
    return f'''<div class="content" style="gap:52px;justify-content:center">
<div class="kicker" data-role="kicker">{html.escape(d["kicker"])}</div>
<div class="title" data-role="title" style="font-size:{d.get("size",116)}px;line-height:1.06">{tl(d["title"], 0.75)}</div>
<div class="rule"></div>
<div class="body muted" data-role="body">{acc(d.get("sub",""))}</div>
</div>{footer(i,n)}'''

def text(d, i, n):
    return f'''<div class="content" style="gap:64px;justify-content:center">
<div class="title" data-role="title" style="font-size:{d.get("size",92)}px;line-height:1.1">{tl(d["title"])}</div>
<div class="rule"></div>
<div class="body" data-role="body">{bl(d["body"])}</div>
</div>{footer(i,n)}'''

def listing(d, i, n):
    # Title full width and big; the list sits indented below it, numbers the same size as their text, on its first baseline.
    items = "".join(f'''<div style="display:flex;gap:28px;align-items:baseline">
<span class="acc" data-role="body" style="font-family:var(--fb);font-weight:700;font-size:42px;line-height:1.42;min-width:40px">{k+1}.</span>
<span class="body" data-role="body" style="font-size:42px">{acc(t)}</span></div>''' for k, t in enumerate(d["items"]))
    return f'''<div class="content" style="gap:72px;justify-content:center">
<div class="title" data-role="title" style="font-size:{d.get("size",96)}px;line-height:1.08">{tl(d["title"])}</div>
<div style="display:flex;flex-direction:column;gap:40px;padding:0 40px 0 8px">{items}</div>
</div>{footer(i,n)}'''

def quote(d, i, n):
    return f'''<div class="content" style="gap:56px;justify-content:center">
<div class="title acc" style="font-size:240px;line-height:.6;height:84px;margin-bottom:-40px">“</div>
<div class="title" data-role="quote" style="font-family:var(--fh);font-style:italic;font-weight:700;font-size:{d.get("size", 100 if len(d["quote"]) <= 60 else 76)}px;line-height:1.28;color:var(--heading)">{acc(d["quote"])}<span style="font-style:normal">”</span></div>
<div class="rule"></div>
<div class="body muted" data-role="label" style="font-size:34px;letter-spacing:.08em;text-transform:uppercase">{html.escape(d["author"])}</div>
</div>{footer(i,n)}'''

def closing(d, i, n):
    return f'''<div class="content" style="gap:64px;justify-content:center">
<div class="title" data-role="title" style="font-size:{d.get("size",88)}px;line-height:1.12">{tl(d["question"])}</div>
<div class="rule"></div>
<div class="title acc" data-role="title" style="font-size:140px;line-height:1">{html.escape(d["cta"])}</div>
<div class="body muted" data-role="body">{acc(d["save"])}</div>
</div>{footer(i,n,arrow=False)}'''

def reel_cover(d):
    # 1080x1920; the profile grid shows the center 3:4 (1080x1440): y 240..1680. All text stays in y 300..1620.
    return f'''<div class="slide reel"><div style="position:absolute;left:{SIDE}px;right:{SIDE}px;top:300px;bottom:300px;display:flex;flex-direction:column;justify-content:center;gap:56px">
<div class="kicker" data-role="kicker" style="font-size:40px">{html.escape(d["kicker"])}</div>
<div class="title" data-role="title" style="font-size:{d.get("size",150)}px;line-height:1.05">{acc(d["title"])}</div>
<div class="rule" style="margin-top:40px"></div>
<div>{brand_html(88)}</div>
</div></div>'''

def reel_cover_photo(d):
    # Her face in the top part, her background color fading in from below; title, rule and logo in the lower part of the 3:4 crop, clear of her face.
    return f'''<div class="slide reel" style="background:var(--bg)">
<img src="file://{d["photo"]}" style="position:absolute;left:0;top:0;width:1080px;height:1250px;object-fit:cover;object-position:50% 15%">
<div style="position:absolute;left:0;right:0;top:820px;height:480px;background:linear-gradient(180deg, {rgba(LOOK['bg'], 0)} 0%, var(--bg) 90%)"></div>
<div style="position:absolute;left:{SIDE}px;right:{SIDE}px;top:1150px;bottom:250px;display:flex;flex-direction:column;justify-content:flex-start;gap:36px">
<div class="title" data-role="title" style="font-size:{d.get("size",104)}px;line-height:1.06">{acc(d["title"])}</div>
<div class="rule" style="margin-top:28px"></div>
</div>
<div style="position:absolute;right:{SIDE}px;bottom:244px">{brand_html(104)}</div></div>'''

def reel_cover_split(d):
    # Her photo (or a reel frame) fills the cover; the hook's first part on a see-through card above her head,
    # its turn in the accent color on a card below her face. Both cards stay inside the grid's 3:4 crop (y 300..1620).
    card = (f'display:inline-block;background:{rgba(LOOK["bg"], .9)};border-radius:28px;padding:36px 48px 40px;'
            f'font-family:var(--fh);font-weight:800;font-size:{d.get("size",96)}px;line-height:1.04;letter-spacing:-0.01em')
    return f'''<div class="slide reel">
<img src="file://{d["photo"]}" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;object-position:{d.get("focus","50% 50%")}">
<div style="position:absolute;left:100px;width:880px;top:{d.get("top_y",300)}px"><span data-role="title" style="{card};color:var(--heading)">{html.escape(d["top"])}</span></div>
<div style="position:absolute;left:100px;width:880px;bottom:{d.get("bottom_y",300)}px"><span data-role="title" style="{card};color:var(--accent)">{html.escape(d["bottom"])}</span></div>
</div>'''

def photo_cover(d, i, n):
    # Slide 1 with a real photo ("lift": px to move the photo up when the fade covers the subject): the photo fills the slide, her background color fades in from below, the hook sits at the bottom above the footer.
    return f'''<img src="file://{d["photo"]}" style="position:absolute;left:0;top:-{d.get("lift",0)}px;width:1080px;height:{1350 + d.get("lift",0)}px;object-fit:cover;object-position:{d.get("focus","50% 30%")}">
<div style="position:absolute;left:0;right:0;top:360px;bottom:0;background:linear-gradient(180deg, {rgba(LOOK['bg'], 0)} 0%, {rgba(LOOK['bg'], .92)} 36%, var(--bg) 62%)"></div>
<div class="content" style="top:640px;gap:32px;justify-content:flex-end">
<div class="kicker" data-role="kicker">{html.escape(d["kicker"])}</div>
<div class="title" data-role="title" style="font-size:{d.get("size",92)}px;line-height:1.06">{tl(d["title"], 0.4)}</div>
<div class="rule"></div>
</div>{footer(i,n)}'''

def photo_text(d, i, n):
    # A real photo on the top part, her background color fading in below it; title and a short body under it (30 words at most).
    return f'''<img src="file://{d["photo"]}" style="position:absolute;left:0;top:0;width:1080px;height:760px;object-fit:cover;object-position:{d.get("focus","50% 50%")}">
<div style="position:absolute;left:0;right:0;top:470px;height:300px;background:linear-gradient(180deg, {rgba(LOOK['bg'], 0)} 0%, var(--bg) 96%)"></div>
<div class="content" data-max-words="30" style="top:700px;gap:36px;justify-content:center">
<div class="title" data-role="title" style="font-size:{d.get("size",80)}px;line-height:1.1">{tl(d["title"])}</div>
<div class="body" data-role="body" style="font-size:44px">{bl(d.get("body",""))}</div>
</div>{footer(i,n)}'''

LAYOUTS = {"cover": cover, "text": text, "list": listing, "quote": quote, "closing": closing, "photo_cover": photo_cover, "photo_text": photo_text}

def page(inner):
    vars_ = (f'--bg:{LOOK["bg"]};--bg2:{LOOK["bg2"]};--heading:{LOOK["heading"]};--accent:{LOOK["accent"]};'
             f'--body:{LOOK["body"]};--muted:{LOOK["muted"]};--fh:"{LOOK["font_heading"]}";--fb:"{LOOK["font_body"]}"')
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{fontface()}{CSS}:root{{{vars_}}}</style></head><body>{inner}</body></html>'

def build(spec, outdir, base):
    LOOK.clear(); LOOK.update(spec["look"])
    LOOK.setdefault("bg2", lighten(LOOK["bg"]))
    if LOOK.get("logo"): LOOK["logo"] = os.path.join(base, LOOK["logo"])
    os.makedirs(outdir, exist_ok=True)
    files, n = [], len(spec.get("slides", []))
    for i, s in enumerate(spec.get("slides", [])):
        if s.get("photo"): s = dict(s); s["photo"] = os.path.join(base, s["photo"])
        p = os.path.join(outdir, f"{i+1:02d}-{s['layout']}.html")
        open(p, "w").write(page(f'<div class="slide">{LAYOUTS[s["layout"]](s, i, n)}</div>')); files.append(p)
    if spec.get("reel_cover"):
        p = os.path.join(outdir, "reel-cover.html"); open(p, "w").write(page(reel_cover(spec["reel_cover"]))); files.append(p)
    if spec.get("reel_cover_photo"):
        d = dict(spec["reel_cover_photo"]); d["photo"] = os.path.join(base, d["photo"])
        p = os.path.join(outdir, "reel-cover-photo.html"); open(p, "w").write(page(reel_cover_photo(d))); files.append(p)
    if spec.get("reel_cover_split"):
        d = dict(spec["reel_cover_split"]); d["photo"] = os.path.join(base, d["photo"])
        p = os.path.join(outdir, "reel-cover-split.html"); open(p, "w").write(page(reel_cover_split(d))); files.append(p)
    return files

if __name__ == "__main__":
    spec_path = os.path.abspath(sys.argv[1])
    for f in build(json.load(open(spec_path)), os.path.abspath(sys.argv[2]), os.path.dirname(spec_path)): print(f)
