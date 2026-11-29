"""Episode 6 Community post (1080x1080, one per episode, 'learn more', no poll)."""
import os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T); os.chdir(T)
import community as Cm, motion as M
im, d = Cm.base("$5 COFFEE.", "$102 IN FEES.", hl_line=2, size=130)
base = 800; hmax = 380
for x, v, lab, col, txt in ((340, 5, "THE COFFEE", (70, 70, 74), "$5"), (740, 102, "3 OVERDRAFTS · CHASE", Cm.RED, "$102")):
    h = max(30, hmax * v / 105); d.rectangle([x - 110, base - h, x + 110, base], fill=col)
    d.text((x, base - h - 40), txt, font=M.F("black", 56), fill=Cm.CREAM, anchor="mm")
    M.spaced(d, (x, base + 30), lab, M.F("monob", 20), (200, 196, 188), 2, "mm")
d.line([(160, base), (920, base)], fill=(138, 135, 130), width=3)
M.spaced(d, (540, 875), "CHASE: $34 PER OVERDRAFT, UP TO 3 A DAY · EXAMPLE: A $5 COFFEE + 2 MORE SMALL CHARGES, SAME DAY, $0 BALANCE", M.F("mono", 13), (110, 108, 104), 1, "mm")
Cm.footer(im, d, "Learn how to kill your bank fees", "New video on the channel now")
out = sys.argv[1]; im.save(os.path.join(out, "5 Coffee 102 in Fees [Community Post].png")); print("ok")
