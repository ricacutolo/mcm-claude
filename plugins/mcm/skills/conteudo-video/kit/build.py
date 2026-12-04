#!/usr/bin/env python3
"""Build the HyperFrames composition for one talking-head reel.
Usage: python3 build.py <kit-dir> <post-folder-in-workspace> <comp-dir>
Reads <post>/edit/edl.json, <post>/edit/durations.json, <post>/reel.json.
Writes <comp-dir>/index.html (copy gsap.min.js, hyperframes.json, assets/aroll.mp4, assets/logo.png there).

reel.json:
{
  "brand": {"dark": "#0E2D36", "light": "#FBFAF7", "accent": "#E7963D",
            "font_display": "Archivo Display", "font_body": "Source Sans 3", "logo": "assets/logo.png",
            "font_files": [{"family": "Archivo Display", "file": "assets/fonts/archivo-latin-800-normal.woff2"},
                           {"family": "Source Sans 3", "weight": 900, "file": "assets/fonts/source-sans-3-latin-900-normal.woff2"}]},
  "hook": "A missed call doesn't <span class=\\"or\\">ring twice.</span>",
  "hook_bottom": "You only have to bring one.",   # optional: the hook's turn on a second card below her face, accent color;
                                           # no captions under a split hook (the cards say her words)
  "hook_segment": 0,                       # segment shown with the hook title, no captions
  "diagram": "leak",                       # file in diagrams/, or null for no cutaways
  "labels": {"[STEP 1]": "Someone needs you", ...},
  "windows": {"path": [["seg", 1], ["word", 2, "hands"]], ...},
  "events": {"box1": ["word", 1, "Someone"], "box3": ["plus", "box2", 0.45], ...},
  "emphasis": [["rings", "out."], ["next", "number"]],
  "cta": ["Agende uma conversa.", "Link na bio."],
  "callouts": [{"lines": [["I *ask.*", ["word", 2, "ask"]], ["It *drafts.*", ["word", 2, "drafts"]]], "until": ["segend", 2],
                "pos": "tl|tr|tc|mc", "in": "pop|left|right|down", "out": "left|right|up|down", "size": 104, "style": "accent"}],
                                           # key phrases as brand cards; *word* = accent; each line pops on its word;
                                           # pos/in/out rotate by themselves when left out; "mc" + "size": 150 + "style": "accent"
                                           # is the big center card for the one line that matters most;
                                           # "style": "light" = light card, dark text; "style": "list" = see-through block,
                                           # accent bullets, no captions while it's up; ^words^ = light text inside a card
  "speed": 1.1,                            # optional: taken from edit/speed.json (encode.sh) when left out
  "caption_hook": true,                    # captions under the hook too (default: on, people watch with sound off)
  "end_card": 2.6,
  "max_words": 8
}
Time references: number (film s) | ["seg", i] start of segment i | ["segend", i] |
["word", i, "text", nth=1] start of that word in segment i | ["plus", ref-or-event, s].
"""
import json, os, re, sys, html

kit, post, comp = sys.argv[1:4]
E = os.path.join(post, "edit")
segs = json.load(open(os.path.join(E, "edl.json")))
dur = json.load(open(os.path.join(E, "durations.json")))
cfg = json.load(open(os.path.join(post, "reel.json")))
SP = cfg.get("speed") or (json.load(open(os.path.join(E, "speed.json")))["speed"] if os.path.exists(os.path.join(E, "speed.json")) else 1)
for s in segs:
    s["in"] /= SP; s["out"] /= SP
    for w in s["words"]: w["s"] /= SP; w["e"] /= SP
assert len(dur) == len(segs), "durations.json and edl.json disagree: re-run encode.sh"

t = 0
for s, d in zip(segs, dur):
    s["t0"], s["d"] = t, d
    t += d
AEND = round(t, 3)
TOTAL = round(AEND + cfg.get("end_card", 2.6), 2)
EVS = {}

def clean(w): return re.sub(r"[^\w']", "", w).lower()

def ref(r):
    if isinstance(r, (int, float)): return float(r)
    if isinstance(r, str): return EVS[r]
    k = r[0]
    if k == "seg": return segs[r[1]]["t0"]
    if k == "segend": return segs[r[1]]["t0"] + segs[r[1]]["d"]
    if k == "word":
        i, word = r[1], r[2].lower(); nth = r[3] if len(r) > 3 else 1; c = 0
        for w in segs[i]["words"]:
            if clean(w["t"]) == clean(word):
                c += 1
                if c == nth: return segs[i]["t0"] + w["s"] - segs[i]["in"]
        sys.exit(f"word '{word}' (#{nth}) not in segment {i}: " + " ".join(w["t"] for w in segs[i]["words"]))
    if k == "plus": return ref(r[1]) + r[2]
    sys.exit(f"bad time reference {r}")

for name, r in cfg.get("events", {}).items():
    EVS[name] = round(ref(r), 3)
WIN = {k: [round(ref(a), 3), round(ref(b), 3)] for k, (a, b) in cfg.get("windows", {}).items()}

# Captions: phrases split on punctuation, merged up to 7 words, split above max_words
hs = cfg.get("hook_segment", 0)
MAXW = cfg.get("max_words", 8)
caps = []
for i, s in enumerate(segs):
    if i == hs and (cfg.get("caption_hook") is False or cfg.get("hook_bottom")): continue  # captions all the time by default (sound off); a split hook already says what she says
    phrases, cur = [], []
    for w in s["words"]:
        cur.append(w)
        if w["t"][-1] in ".,?!": phrases.append(cur); cur = []
    if cur: phrases.append(cur)
    merged = []
    for ph in phrases:
        if merged and len(merged[-1]) + len(ph) <= 7: merged[-1] += ph
        else: merged.append(ph)
    for ph in merged:
        n = len(ph)
        if n <= MAXW: parts = [ph]
        else:
            BRK = {"that", "and", "but", "because", "so", "if", "when", "what"}
            cands = [j for j in range(3, n - 2) if clean(ph[j]["t"]) in BRK or ph[j - 1]["t"][-1] in ",.?!"]
            j = min(cands, key=lambda j: abs(j - n / 2)) if cands else (n + 1) // 2
            parts = [ph[:j], ph[j:]]
        for chunk in parts:
            caps.append({"words": [x["t"] for x in chunk], "s": round(s["t0"] + chunk[0]["s"] - s["in"], 3)})
for a, b in zip(caps, caps[1:]): a["e"] = b["s"]
if caps: caps[-1]["e"] = AEND

# A list callout takes the spotlight: no captions while it's up
LISTWIN = [(ref(c["lines"][0][1]), ref(c["until"])) for c in cfg.get("callouts", []) if c.get("style") == "list"]
caps = [c for c in caps if not any(a - 0.6 <= c["s"] < e - 0.25 for a, e in LISTWIN)]

EMPH = [[w.lower() for w in p] for p in cfg.get("emphasis", [])]
def mark(words):
    lw = [w.lower() for w in words]; flag = [False] * len(words)
    for ph in EMPH:
        for j in range(len(lw) - len(ph) + 1):
            if lw[j:j + len(ph)] == ph:
                for q in range(j, j + len(ph)): flag[q] = True
    return " ".join(f'<span class="or">{html.escape(w)}</span>' if f else html.escape(w) for w, f in zip(words, flag))

cap_html, cap_js = [], []
for n, c in enumerate(caps, 1):
    cap_html.append(f'      <div id="cap{n}" class="cap clip" data-start="{c["s"]}" data-duration="{round(c["e"] - c["s"], 3)}" data-track-index="3"><span class="chip">{mark(c["words"])}</span></div>')
    cap_js.append(f'tl.fromTo("#cap{n} .chip",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.12,ease:"power2.out"}},{c["s"]});')

co_html, co_js = [], []
if cfg.get("hook_bottom"): co_js.append('tl.from("#hook2 .chip", { scale: 0.96, duration: 0.3, ease: "power2.out" }, 0);')
def acc(s): return re.sub(r"\^(.+?)\^", r'<span class="lt">\1</span>', re.sub(r"\*(.+?)\*", r'<span class="or">\1</span>', html.escape(s)))
POS = {"tl": "co-l", "tr": "co-r", "tc": "co-c", "mc": "co-m"}
IN = {"pop": "{opacity:0,scale:0.6}", "left": "{x:-1100}", "right": "{x:1100}", "down": "{y:-420,opacity:0}"}
OUT = {"left": "{x:-1100}", "right": "{x:1100}", "up": "{y:-520,opacity:0}", "down": "{y:160,opacity:0}"}
for n, c in enumerate(cfg.get("callouts", []), 1):
    times = [round(ref(r), 3) for _, r in c["lines"]]
    a, e = times[0], round(ref(c["until"]), 3)
    if e - times[-1] < 1.0: sys.exit(f"callout {n}: last line up {e - times[-1]:.2f} s, hold it 1 s or more")
    ROT = [("tl", "left", "left"), ("tr", "right", "up"), ("tc", "pop", "down"), ("tl", "pop", "right"), ("tr", "right", "right"), ("tc", "down", "up")]
    dp, di, do = ROT[(n - 1) % len(ROT)]
    pos, tin, tout = c.get("pos", dp), c.get("in", di), c.get("out", do)
    tilt = c.get("tilt", 0)
    style = f'transform:rotate({tilt}deg);--fs:{c.get("size", 104)}px' 
    lines = "".join(f'<span class="ln" id="co{n}l{k}">{acc(txt)}</span>' for k, (txt, _) in enumerate(c["lines"]))
    co_html.append(f'      <div id="co{n}" class="co {POS[pos]}{' list' if c.get('style') == 'list' else ''} clip" data-start="{a}" data-duration="{round(e - a, 3)}" data-track-index="5"><span class="chip{(' ' + c['style']) if c.get('style') in ('accent', 'light', 'list') else ''}" style="{style.strip()}">{lines}</span></div>')
    sel = f'"#co{n} .chip"'
    co_js.append(f'tl.fromTo({sel},{IN[tin]},{{opacity:1,scale:1,x:0,y:0,duration:{0.22 if tin == "pop" else 0.3},ease:"{"back.out(2.2)" if tin == "pop" else "power3.out"}"}},{a});')
    co_js.append(f'tl.to({sel},{{...{OUT[tout]},duration:0.25,ease:"power2.in"}},{round(e - 0.25, 3)});')
    for k, tk in enumerate(times[1:], 1):
        if tk <= a + 0.05: continue  # a line set for the card's own time shows with it
        co_js.append(f'gsap.set("#co{n}l{k}",{{display:"none"}}); tl.set("#co{n}l{k}",{{display:"block"}},{tk}); tl.fromTo("#co{n}l{k}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:0.16,ease:"power2.out"}},{tk});')

dcss = dhtml = djs = ""
if cfg.get("diagram"):
    src = open(os.path.join(kit, "diagrams", cfg["diagram"] + ".html")).read()
    dcss = src.split("<!--CSS-->")[1].split("<!--HTML-->")[0]
    dhtml = src.split("<!--HTML-->")[1].split("<!--JS-->")[0]
    djs = src.split("<!--JS-->")[1]
    for tok, val in cfg.get("labels", {}).items(): dhtml = dhtml.replace(tok, html.escape(val))
    left = re.findall(r"\[[A-Z0-9 ]+\]", dhtml)
    if left: sys.exit(f"diagram labels not filled: {left}")

b = cfg["brand"]
logo = f'<img id="logo" src="{b["logo"]}" alt="">' if b.get("logo") and os.path.exists(os.path.join(comp, b["logo"])) else ""
cta = cfg.get("cta", ["Agende uma conversa.", "Link na bio."])
CARDIN = round(AEND - 0.1, 3)
out = open(os.path.join(kit, "template.html")).read()
for k, v in {
    "%DARK%": b["dark"], "%LIGHT%": b["light"], "%ACCENT%": b["accent"],
    "%FONT_DISPLAY%": b["font_display"], "%FONT_BODY%": b["font_body"],
    "%DIAGRAM_CSS%": dcss, "%DIAGRAM_HTML%": dhtml, "%DIAGRAM_JS%": djs,
    "%CAPS%": "\n".join(cap_html), "%CAPJS%": "\n      ".join(cap_js),
    "%FONTFACE%": "\n".join(f"      @font-face {{ font-family: '{f['family']}'; font-weight: {f.get('weight', 400)}; src: url('{f['file']}') format('woff2'); }}" for f in b.get("font_files", [])),
    "%CALLOUTS%": "\n".join(co_html), "%COJS%": "\n      ".join(co_js),
    "%HOOK%": cfg["hook"], "%HOOK2%": (f'\n      <div id="hook2" class="clip" data-start="0" data-duration="{round(segs[hs]["t0"] + segs[hs]["d"], 3)}" data-track-index="2"><span class="chip">{cfg["hook_bottom"]}</span></div>' if cfg.get("hook_bottom") else ""), "%HOOKEND%": str(round(segs[hs]["t0"] + segs[hs]["d"], 3)),
    "%CTA1%": html.escape(cta[0]) if cta else "", "%CTA2%": html.escape(cta[1]) if len(cta) > 1 else "", "%LOGO%": logo,
    "%EV%": json.dumps(EVS), "%WINDOWS%": json.dumps(WIN),
    "%TOTAL%": str(TOTAL), "%AEND%": str(AEND), "%CARDIN%": str(CARDIN), "%CARDDUR%": str(round(TOTAL - CARDIN, 3)),
}.items():
    out = out.replace(k, v)
open(os.path.join(comp, "index.html"), "w").write(out)
print("film", AEND, "s + end card =", TOTAL, "s | windows", WIN, "| events", EVS)
print("logo:", "yes" if logo else "MISSING")
for c in caps: print(f'{c["s"]:6.2f}-{c["e"]:6.2f} {" ".join(c["words"])}')
