"""Episode 8 thumbnails: 3 long-form colourways + Test & Compare set + 3 per Short (Promo A, Promo B, Ep 9 teaser)."""
import os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, "examples/ep05-rent"))
from thumbs import PALS, F, BLACK, bg, txt, mark, short, PAPER, INK
from thumbs_ep05 import compare_sheet, ring
import art as A
def a_dec31(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "DEC 31:", F(BLACK, 150)); txt(im, P, (60, 270), "$404", F(BLACK, 200), hl=True, seed=81); txt(im, P, (60, 500), "GONE", F(BLACK, 150))
    g = A.calendar(420, top="DECEMBER", big="31"); im.paste(g, (820, 160), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
def b_checklist(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "DO THIS", F(BLACK, 150)); txt(im, P, (60, 270), "BEFORE", F(BLACK, 150)); txt(im, P, (60, 460), "DEC 31", F(BLACK, 160), hl=True, seed=82)
    g = A.checklist(460, rows=("FSA", "401(K)", "DONATE"), title="YEAR-END"); im.paste(g, (780, 160), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
def c_fsa(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (50, 60), "YOUR FSA", F(BLACK, 140)); txt(im, P, (60, 250), "EXPIRES", F(BLACK, 150), hl=True, seed=83); txt(im, P, (60, 450), "THURSDAY", F(BLACK, 130))
    g = A.phone(440, screen="$404", sub="EXPIRES THU"); im.paste(g, (860, 180), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
TITLES = {"A": "$404 Disappears From Your Account on Dec 31", "B": "Do These 10 Money Checks Before December 31", "C": "Your FSA Money Expires Thursday. Check It Now."}
STEMS = {"A": "404 Dollars Disappears on December 31 [Thumbnail A - Red].png", "B": "Do These 10 Money Checks Before December 31 [Thumbnail B - Paper].png", "C": "Your FSA Money Expires Thursday [Thumbnail C - Specs].png"}
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    ims = a_dec31(PALS["red"]), b_checklist(PALS["paper"]), c_fsa(PALS["specs"])
    for k, im in zip("ABC", ims): im.save(f"{out}/{STEMS[k]}", optimize=True)
    compare_sheet([(k, im, TITLES[k]) for k, im in zip("ABC", ims)], f"{out}/Episode 8 Year-End Money Audit [Test and Compare Set].png", "EPISODE 8 · YOUTUBE STUDIO TEST & COMPARE (A/B BY WATCH TIME)")
    sh = {
     "40 Percent Lost FSA Money - Average 404 Dollars [Short - Promo A]": [
      (PALS["yellow"], [("$404", 300), ("JUST GONE", 170)], {0}, A.calendar(600, top="DECEMBER", big="31")),
      (PALS["specs"], [("FSA", 300), ("USE IT OR", 170), ("LOSE IT", 190)], {2}, A.money_stack(600, label="$680")),
      (PALS["red"], [("40% LOST", 175), ("THEIR FSA", 170)], {0}, A.phone(600, screen="$404", sub="FORFEITED"))],
     "Do Not Itemize - Your Donations Now Cut Your Taxes [Short - Promo B]": [
      (PALS["yellow"], [("DONATIONS", 160), ("NOW COUNT", 160)], {1}, A.receipt(600, rows=(("Cash gift", "$200"),), total=("DEDUCT", "YES"), title="RECEIPT")),
      (PALS["specs"], [("$1,000", 260), ("TAX BREAK", 180)], {0}, A.money_stack(600, label="$1,000")),
      (PALS["red"], [("GIVE BY", 220), ("DEC 31", 260)], {1}, A.calendar(600, top="GIVE BY DEC", big="31"))],
     "Gym Members Paid 17 Dollars a Visit [Short - Episode 9 Teaser]": [
      (PALS["yellow"], [("GYM", 300), ("$17 A VISIT", 170)], {1}, A.member_card(600)),
      (PALS["specs"], [("$70/MONTH", 165), ("4 VISITS", 220)], {1}, A.member_card(600, color=A.RED)),
      (PALS["red"], [("PAYING", 220), ("NOT TO GO", 190)], {1}, A.calendar(600, top="JANUARY", big="1"))],
    }
    for name, opts in sh.items():
        base = name[:name.index(" [")]
        for k, (P, lines, hl, obj) in enumerate(opts, 1):
            pk = [kk for kk, v in PALS.items() if v is P][0].title()
            short(P, lines, hl, obj.convert("RGBA"), seed=len(name) + k).save(f"{out}/{base} [Short Thumbnail {k} - {pk}].png", optimize=True)
    print("ok")
