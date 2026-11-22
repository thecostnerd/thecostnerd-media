"""Episode 5 Community post (1080x1080, one per episode, 'learn more', no poll)."""
import os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T); os.chdir(T)
import community as Cm, motion as M
im, d = Cm.base("RENT +30%.", "PAY +9%.", hl_line=1, size=150)
base = 800; hmax = 380
for x, v, lab, col, txt in ((340, 30, "RENTS", Cm.RED, "+30%"), (740, 9, "RENTERS' INCOMES", (70, 70, 74), "+9%")):
    h = hmax * v / 32; d.rectangle([x - 110, base - h, x + 110, base], fill=col)
    d.text((x, base - h - 40), txt, font=M.F("black", 56), fill=Cm.CREAM, anchor="mm")
    M.spaced(d, (x, base + 30), lab, M.F("monob", 20), (200, 196, 188), 2, "mm")
d.line([(160, base), (920, base)], fill=(138, 135, 130), width=3)
M.spaced(d, (540, 875), "SOURCE · HARVARD JCHS, AMERICA'S RENTAL HOUSING 2026 · 2001–2024, INFLATION-ADJUSTED", M.F("mono", 13), (110, 108, 104), 1, "mm")
Cm.footer(im, d, "Learn why rent got so expensive", "New video on the channel now")
out = sys.argv[1]; im.save(os.path.join(out, "Rent Up 30 Percent Pay Up 9 Percent [Community Post].png")); print("ok")
