"""Episode 10 thumbnails: 3 long-form colourways + Test & Compare set + 3 per Short (Promo A, Promo B, Ep 11 teaser)."""
import os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, "examples/ep05-rent"))
from thumbs import PALS, F, BLACK, bg, txt, mark, short
from thumbs_ep05 import compare_sheet, ring
import art as A
def a_meta(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "FREE APP.", F(BLACK, 130)); txt(im, P, (60, 250), "$17.72", F(BLACK, 190), hl=True, seed=101); txt(im, P, (60, 480), "OFF YOU", F(BLACK, 130))
    g = A.phone(440, screen="FREE", sub="$0"); im.paste(g, (820, 140), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
def b_product(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "YOU ARE", F(BLACK, 160)); txt(im, P, (60, 280), "THE", F(BLACK, 160)); txt(im, P, (60, 470), "PRODUCT", F(BLACK, 150), hl=True, seed=102)
    g = A.price_tag(440, txt="$0"); im.paste(g, (820, 150), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
def c_whales(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "5% PAY", F(BLACK, 170)); txt(im, P, (60, 280), "FOR", F(BLACK, 150)); txt(im, P, (60, 460), "EVERYONE", F(BLACK, 140), hl=True, seed=103)
    g = A.phone(440, screen="PLAY", sub="FREE"); im.paste(g, (820, 140), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
TITLES = {"A": "Your Free App Made $17.72 Off You", "B": "How Free Apps Make Money From You", "C": "5% of Players Pay for Your Free Game"}
STEMS = {"A": "Your Free App Made 17 Dollars Off You [Thumbnail A - Red].png", "B": "How Free Apps Make Money From You [Thumbnail B - Paper].png", "C": "5 Percent of Players Pay for Your Free Game [Thumbnail C - Specs].png"}
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    ims = a_meta(PALS["red"]), b_product(PALS["paper"]), c_whales(PALS["specs"])
    for k, im in zip("ABC", ims): im.save(f"{out}/{STEMS[k]}", optimize=True)
    compare_sheet([(k, im, TITLES[k]) for k, im in zip("ABC", ims)], f"{out}/Episode 10 Free Apps [Test and Compare Set].png", "EPISODE 10 · YOUTUBE STUDIO TEST & COMPARE (A/B BY WATCH TIME)")
    sh = {
     "Meta Made 17 Dollars Off Every User in 3 Months [Short - Promo A]": [
      (PALS["yellow"], [("META", 300), ("$17.72", 260)], {1}, A.phone(600, screen="FREE", sub="$0")),
      (PALS["specs"], [("FREE APP", 190), ("$17.72", 250)], {1}, A.phone(600, screen="FREE", sub="$17.72")),
      (PALS["red"], [("$64.6B", 260), ("IN 3 MONTHS", 160)], {0}, A.money_stack(600, label="$64.6B"))],
     "5 Percent of Players Pay for Half of Every Free Game [Short - Promo B]": [
      (PALS["yellow"], [("5% PAY", 230), ("FOR HALF", 190)], {0}, A.phone(600, screen="PLAY", sub="FREE")),
      (PALS["specs"], [("FREE GAME", 165), ("48%", 300)], {1}, A.countdown(600, txt="00:59:41", label="OFFER ENDS")),
      (PALS["red"], [("WHALES", 215), ("PAY FOR YOU", 145)], {0}, A.phone(600, screen="BUY", sub="$99.99"))],
     "Same Hospital Same Scan Up to 10 Times the Price [Short - Episode 11 Teaser]": [
      (PALS["yellow"], [("SAME SCAN", 160), ("UP TO 10×", 170)], {1}, A.receipt(600, rows=(("MRI", "$?"), ("Same MRI", "$?")), total=("PRICE", "?"), title="SAME HOSPITAL")),
      (PALS["specs"], [("HOSPITAL", 175), ("BILLS", 260)], {1}, A.receipt(600, rows=(("Scan", "$?"),), total=("TOTAL", "?"), title="BILL")),
      (PALS["red"], [("WHY 10×", 210), ("THE PRICE?", 165)], {0}, A.question(600))],
    }
    for name, opts in sh.items():
        base = name[:name.index(" [")]
        for k, (P, lines, hl, obj) in enumerate(opts, 1):
            pk = [kk for kk, v in PALS.items() if v is P][0].title()
            short(P, lines, hl, obj.convert("RGBA"), seed=len(name) + k).save(f"{out}/{base} [Short Thumbnail {k} - {pk}].png", optimize=True)
    print("ok")
