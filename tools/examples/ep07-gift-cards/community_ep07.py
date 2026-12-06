"""Episode 7 Community post (1080x1080, one per episode, 'learn more', no poll)."""
import os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T); os.chdir(T)
import community as Cm, motion as M
im, d = Cm.base("$27 BILLION", "NOBODY SPENT.", hl_line=2, size=120)
base = 800; hmax = 380
for x, v, lab, col, txt in ((340, 116, "2021", (70, 70, 74), "$116"), (740, 244, "2024", Cm.RED, "$244")):
    h = max(30, hmax * v / 250); d.rectangle([x - 110, base - h, x + 110, base], fill=col)
    d.text((x, base - h - 40), txt, font=M.F("black", 56), fill=Cm.CREAM, anchor="mm")
    M.spaced(d, (x, base + 30), lab, M.F("monob", 20), (200, 196, 188), 2, "mm")
d.line([(160, base), (920, base)], fill=(138, 135, 130), width=3)
M.spaced(d, (540, 875), "AVERAGE UNUSED GIFT CARD BALANCE PER US ADULT · BANKRATE SURVEY (AUG 2024)", M.F("mono", 14), (110, 108, 104), 1, "mm")
Cm.footer(im, d, "Learn where unspent gift card money goes", "New video on the channel now")
out = sys.argv[1]; im.save(os.path.join(out, "27 Billion Nobody Spent [Community Post].png")); print("ok")
