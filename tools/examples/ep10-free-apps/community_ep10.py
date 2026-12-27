"""Episode 10 Community post (1080x1080, one per episode, 'learn more', no poll)."""
import os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T); os.chdir(T)
import community as Cm, motion as M
im, d = Cm.base("FREE APP.", "$17.72 PER PERSON.", hl_line=2, size=104)
base = 800; hmax = 380
for x, v, lab, col, txt in ((340, 14.46, "Q3 2025", (70, 70, 74), "$14.46"), (740, 17.72, "Q3 2026", Cm.RED, "$17.72")):
    h = max(30, hmax * v / 19); d.rectangle([x - 110, base - h, x + 110, base], fill=col)
    d.text((x, base - h - 40), txt, font=M.F("black", 56), fill=Cm.CREAM, anchor="mm")
    M.spaced(d, (x, base + 30), lab, M.F("monob", 20), (200, 196, 188), 2, "mm")
d.line([(160, base), (920, base)], fill=(138, 135, 130), width=3)
M.spaced(d, (540, 875), "META · AVERAGE REVENUE PER PERSON, PER QUARTER · Q3 2026 RESULTS", M.F("mono", 14), (110, 108, 104), 1, "mm")
Cm.footer(im, d, "How free apps make money", "New video on the channel now")
out = sys.argv[1]; im.save(os.path.join(out, "Free App 17 Dollars Per Person [Community Post].png")); print("ok")
