"""Episode 6 thumbnails: 3 long-form colourways + Test & Compare set + 3 per Short (Promo A, Promo B, Ep 7 teaser)."""
import os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, "examples/ep05-rent"))
from thumbs import PALS, F, BLACK, bg, txt, mark, short, PAPER, INK
from thumbs_ep05 import compare_sheet, ring
import art as A
LT = (255, 252, 244, 255)
def a_coffee(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 60), "$5 COFFEE", F(BLACK, 150)); txt(im, P, (60, 250), "$102", F(BLACK, 230), hl=True, seed=41); txt(im, P, (60, 500), "IN FEES", F(BLACK, 140))
    t = A.price_tag(500, txt="$34", small="× 3"); im.paste(t, (760, 140), t)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
def b_cap(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 80), "THE $5 CAP", F(BLACK, 150)); txt(im, P, (60, 300), "VANISHED", F(BLACK, 150), hl=True, seed=42)
    s = A.stamp(400, txt="GONE"); im.paste(s, (860, 320), s)
    mark(im, 110, H - 100, ring=ring(P)); return im
def c_zero(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (50, 50), "$34", F(BLACK, 240)); txt(im, P, (60, 330), "OR $0?", F(BLACK, 220), hl=True, seed=43)
    a = A.atm(460, screen="$0", sub="FEE"); im.paste(a, (800, 160), a)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
TITLES = {"A": "Your Bank Charged $102 for a $5 Coffee", "B": "The $5 Overdraft Cap Vanished. Here's Why.", "C": "Same Coffee: $34 Fee at One Bank, $0 at Another"}
STEMS = {"A": "Your Bank Charged 102 for a 5 Coffee [Thumbnail A - Red].png", "B": "The 5 Dollar Overdraft Cap Vanished [Thumbnail B - Paper].png", "C": "34 Fee or 0 - Your Bank Decides [Thumbnail C - Specs].png"}
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    ims = a_coffee(PALS["red"]), b_cap(PALS["paper"]), c_zero(PALS["specs"])
    for k, im in zip("ABC", ims): im.save(f"{out}/{STEMS[k]}", optimize=True)
    compare_sheet([(k, im, TITLES[k]) for k, im in zip("ABC", ims)], f"{out}/Episode 6 Bank Fees [Test and Compare Set].png", "EPISODE 6 · YOUTUBE STUDIO TEST & COMPARE (A/B BY WATCH TIME)")
    sh = {
     "One Coffee 102 in Bank Fees [Short - Promo A]": [
      (PALS["yellow"], [("$5 COFFEE", 170), ("$102", 280), ("IN FEES", 170)], {1}, A.price_tag(560, txt="$34", small="× 3")),
      (PALS["specs"], [("$34", 280), ("× 3 A DAY", 170)], {0}, A.phone(600, screen="DECLINED?", sub="NO: +$34")),
      (PALS["red"], [("TURN THIS", 170), ("OFF", 280)], {1}, A.phone(600, screen="OVERDRAFT", sub="OFF"))],
     "The 5 Dollar Overdraft Cap Was Thrown Out [Short - Promo B]": [
      (PALS["yellow"], [("$5 CAP", 240), ("THROWN", 190), ("OUT", 240)], {0}, A.stamp(600, txt="GONE")),
      (PALS["specs"], [("$225", 280), ("A YEAR", 190)], {0}, A.money_stack(600, label="$225")),
      (PALS["red"], [("$0 AT", 220), ("CAPITAL ONE", 130)], {0}, A.atm(600, screen="$0", sub="FEE"))],
     "21 Billion in Gift Cards Nobody Spent [Short - Episode 7 Teaser]": [
      (PALS["yellow"], [("$21B", 300), ("UNSPENT", 190)], {0}, A.member_card(600)),
      (PALS["specs"], [("43%", 300), ("FORGOT ONE", 160)], {0}, A.member_card(600, color=A.RED)),
      (PALS["red"], [("WHO KEEPS", 170), ("THE MONEY?", 160)], {0}, A.money_stack(600, label="$21B"))],
    }
    for name, opts in sh.items():
        base = name[:name.index(" [")]
        for k, (P, lines, hl, obj) in enumerate(opts, 1):
            pk = [kk for kk, v in PALS.items() if v is P][0].title()
            short(P, lines, hl, obj.convert("RGBA"), seed=len(name) + k).save(f"{out}/{base} [Short Thumbnail {k} - {pk}].png", optimize=True)
    print("ok")
