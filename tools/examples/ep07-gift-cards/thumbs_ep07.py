"""Episode 7 thumbnails: 3 long-form colourways + Test & Compare set + 3 per Short (Promo A, Promo B, Ep 8 teaser)."""
import os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, "examples/ep05-rent"))
from thumbs import PALS, F, BLACK, bg, txt, mark, short, PAPER, INK
from thumbs_ep05 import compare_sheet, ring
import art as A
def a_drawer(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "$27 BILLION", F(BLACK, 140)); txt(im, P, (60, 260), "NOBODY", F(BLACK, 170), hl=True, seed=71); txt(im, P, (60, 470), "SPENT", F(BLACK, 150))
    g = A.gift_card(440, amount="$50", bal="$23.40"); im.paste(g, (820, 200), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
def b_starbucks(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "STARBUCKS", F(BLACK, 130)); txt(im, P, (60, 250), "KEPT $222M", F(BLACK, 130), hl=True, seed=72)
    g = A.gift_card(440, amount="$222M", label="UNSPENT", color=A.GREEN); im.paste(g, (800, 300), g)
    mark(im, 110, H - 100, ring=ring(P)); return im
def c_zero(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (50, 60), "YOUR GIFT", F(BLACK, 150)); txt(im, P, (60, 260), "CARD: $0", F(BLACK, 170), hl=True, seed=73)
    s = A.stamp(360, txt="DRAINED"); im.paste(s, (560, 420), s)
    g = A.gift_card(400, amount="$100", bal="$0.00", color=A.BLUE); im.paste(g, (860, 120), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
TITLES = {"A": "$27 Billion in Gift Cards Nobody Spent", "B": "Starbucks Kept $222M of Gift Card Money", "C": "Why Your Gift Card Can Suddenly Be Worth $0"}
STEMS = {"A": "27 Billion in Gift Cards Nobody Spent [Thumbnail A - Red].png", "B": "Starbucks Kept 222 Million of Gift Card Money [Thumbnail B - Paper].png", "C": "Your Gift Card Can Hit Zero Overnight [Thumbnail C - Specs].png"}
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    ims = a_drawer(PALS["red"]), b_starbucks(PALS["paper"]), c_zero(PALS["specs"])
    for k, im in zip("ABC", ims): im.save(f"{out}/{STEMS[k]}", optimize=True)
    compare_sheet([(k, im, TITLES[k]) for k, im in zip("ABC", ims)], f"{out}/Episode 7 Gift Cards [Test and Compare Set].png", "EPISODE 7 · YOUTUBE STUDIO TEST & COMPARE (A/B BY WATCH TIME)")
    sh = {
     "27 Billion in Gift Cards Sitting in Drawers [Short - Promo A]": [
      (PALS["yellow"], [("$27B", 300), ("IN DRAWERS", 160)], {0}, A.gift_card(600, amount="$50", bal="$23.40")),
      (PALS["specs"], [("$244", 300), ("EACH", 220)], {0}, A.gift_card(600, amount="$244", color=A.BLUE)),
      (PALS["red"], [("CHECK", 220), ("THE DRAWER", 150)], {0}, A.phone(600, screen="BALANCE?", sub="SITE ON CARD"))],
     "Starbucks Made 222 Million From Cards Nobody Used [Short - Promo B]": [
      (PALS["yellow"], [("STARBUCKS", 160), ("$222M", 280)], {1}, A.gift_card(600, amount="$222M", label="UNSPENT", color=A.GREEN)),
      (PALS["specs"], [("BREAKAGE", 170), ("IS LEGAL", 170)], {0}, A.stamp(600, txt="KEPT")),
      (PALS["red"], [("$1.75B", 280), ("OWED TO YOU", 150)], {0}, A.money_stack(600, label="$1.75B"))],
     "On December 31 Some of Your Money Disappears [Short - Episode 8 Teaser]": [
      (PALS["yellow"], [("DEC 31", 280), ("USE IT", 200)], {0}, A.calendar(600, top="USE BY DEC", big="31")),
      (PALS["specs"], [("$680", 300), ("MAX ROLLS", 170)], {0}, A.money_stack(600, label="$680")),
      (PALS["red"], [("YEAR-END", 200), ("AUDIT", 260)], {1}, A.checklist(600, rows=("FSA", "401(K)", "SUBSCRIPTIONS"), title="BEFORE DEC 31"))],
    }
    for name, opts in sh.items():
        base = name[:name.index(" [")]
        for k, (P, lines, hl, obj) in enumerate(opts, 1):
            pk = [kk for kk, v in PALS.items() if v is P][0].title()
            short(P, lines, hl, obj.convert("RGBA"), seed=len(name) + k).save(f"{out}/{base} [Short Thumbnail {k} - {pk}].png", optimize=True)
    print("ok")
