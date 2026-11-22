"""Episode 5 thumbnails: 3 long-form colourways + Test & Compare set + 3 per Short (Ep 5 Shorts and the W48 Reel-cut Shorts)."""
import os, sys, json
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T)
from thumbs import PALS, F, BLACK, bg, txt, mark, strike, short, PAPER, INK, CREAM
import art as A
from PIL import Image, ImageDraw
LT = (255, 252, 244, 255)
def ring(P): return P["fg"] if P["bg"] != PAPER else INK

def a_software(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "SOFTWARE", F(BLACK, 150), hl=True, seed=31); txt(im, P, (60, 250), "SET YOUR", F(BLACK, 150)); txt(im, P, (60, 430), "RENT", F(BLACK, 190))
    ph = A.phone(520, screen="RENT ↑", sub="+33%"); im.paste(ph, (760, 120), ph)
    mark(im, W - 90, H - 90, ring=ring(P)); return im

def b_30_9(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 90), "RENT +30%", F(BLACK, 150), hl=True, seed=32); txt(im, P, (60, 300), "PAY +9%", F(BLACK, 150))
    b = A.bars2(500, a="+30%", b="+9%", la="RENT", lb="PAY", ha=1.0, hb=0.3); im.paste(b, (760, 200), b)
    mark(im, 110, H - 100, ring=ring(P)); return im

def c_360(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (50, 40), "$360M", F(BLACK, 260), hl=True, seed=33); txt(im, P, (60, 400), "TO RENTERS", F(BLACK, 120))
    m = A.money_stack(440, label="PAID"); im.paste(m, (820, 220), m)
    mark(im, W - 90, H - 90, ring=ring(P)); return im

def compare_sheet(items, out, label):
    W = 1920; H = 330 * len(items) + 120
    s = Image.new("RGB", (W, H), (19, 19, 20)); d = ImageDraw.Draw(s)
    d.text((40, 40), label, font=F(BLACK, 34), fill=CREAM)
    for i, (lab, im, title) in enumerate(items):
        y = 110 + i * 330
        s.paste(im.resize((512, 288)), (40, y)); s.paste(im.resize((168, 94)), (580, y + 194))
        d.text((580, y + 10), f"PAIR {lab}", font=F(BLACK, 30), fill=(236, 74, 62))
        d.text((580, y + 60), title, font=F(BLACK, 46), fill=CREAM)
        d.text((770, y + 230), "← phone size", font=F(BLACK, 22), fill=(138, 135, 130))
    s.save(out)

TITLES = {"A": "Your Landlord Didn't Pick Your Rent. Software Did.", "B": "Rent Is Up 30%. Paychecks Are Up 9%. Why?", "C": "Landlords Paid $360 Million Over This Rent Software"}
STEMS = {"A": "Software Set Your Rent [Thumbnail A - Red].png", "B": "Rent Up 30 Percent Pay Up 9 Percent [Thumbnail B - Paper].png", "C": "Landlords Paid 360 Million to Renters [Thumbnail C - Specs].png"}
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    A_, B_, C_ = a_software(PALS["red"]), b_30_9(PALS["paper"]), c_360(PALS["specs"])
    for k, im in zip("ABC", (A_, B_, C_)): im.save(f"{out}/{STEMS[k]}", optimize=True)
    compare_sheet([(k, im, TITLES[k]) for k, im in zip("ABC", (A_, B_, C_))], f"{out}/Episode 5 Why Rent Is So Expensive [Test and Compare Set].png", "EPISODE 5 · YOUTUBE STUDIO TEST & COMPARE (A/B BY WATCH TIME)")
    sh = {
     "Software Told Landlords Take 50 Not 10 [Short - Promo A]": [
      (PALS["yellow"], [("+$50,", 240), ("NOT +$10", 180)], {0}, A.phone(640, screen="RENT ↑")),
      (PALS["specs"], [("RENT BY", 170), ("ALGORITHM", 125)], {1}, A.price_tag(620, txt="+$50", color=LT, small="RENT", rot=-6)),
      (PALS["red"], [("90%", 280), ("ACCEPTED", 150)], {0}, A.stamp(620, txt="YES"))],
     "Landlords Owe Renters 360 Million [Short - Promo B]": [
      (PALS["yellow"], [("$360M", 260), ("FOR", 170), ("RENTERS", 170)], {0}, A.money_stack(620, label="CLAIM")),
      (PALS["paper"], [("CLAIM BY", 170), ("JAN 29", 200)], {1}, A.calendar(620, top="DEADLINE", big="2027")),
      (PALS["red"], [("RENTED", 170), ("SINCE", 170), ("2018?", 220)], {2}, A.money_stack(620, label="$360M"))],
     "Your Bank Charges 35 for a 5 Coffee [Short - Episode 6 Teaser]": [
      (PALS["yellow"], [("$35 FEE", 220), ("$5 COFFEE", 170)], {0}, A.coffee_cups(640) if hasattr(A, "coffee_cups") else A.card_statement(640)),
      (PALS["specs"], [("$5.8B", 260), ("IN FEES", 170)], {0}, A.card_statement(640)),
      (PALS["red"], [("$5 CAP", 220), ("THROWN", 170), ("OUT", 200)], {0}, A.stamp(620, txt="VOID"))],
    }
    # W48 Reel-cut YouTube Shorts (hook D cover art) - 3 options each
    W48 = os.path.join(T, "examples/hidden-fees-w48/out/meta.json")
    for m in json.load(open(W48)):
        if m["slot"][5] is None: continue
        stem = f"{m['file']} [Short - Reel Cut]"
        t = m["yt"]
        objs = {"verizon-fee": lambda: A.phone(640, screen="$4.69", sub="PER LINE"), "southwest-bags": lambda: A.suitcase(640, tag="$45"),
                "rental-toll-box": lambda: A.toll_box(660, fee="$6.95"), "dollar-general-shelf": lambda: A.price_tag(640, txt="$3.00", color=LT, small="SHELF"),
                "amazon-prime-200": lambda: A.box(620)}[m["slug"]]
        words = {"verizon-fee": [[("NOT A", 200), ("TAX", 260)], [("$4.69", 260), ("A LINE", 180)], [("PRICE LOCK", 118), ("FAIL", 240)]],
                 "southwest-bags": [[("FREE BAG?", 170), ("$45", 280)], [("BAGS FLY", 150), ("FREE: DEAD", 125)], [("1 NUMBER", 140), ("= FREE BAG", 125)]],
                 "rental-toll-box": [[("$6.95", 260), ("A DAY", 200)], [("1 TOLL", 220), ("+ A FEE", 200)], [("HIGHEST", 150), ("TOLL RATE", 135)]],
                 "dollar-general-shelf": [[("SHELF", 220), ("WRONG", 220)], [("76%", 300), ("WRONG", 200)], [("WATCH THE", 130), ("SCREEN", 200)]],
                 "amazon-prime-200": [[("AMAZON", 190), ("OWES YOU", 160), ("$200?", 220)], [("$51 →", 220), ("$200", 260)], [("CHECK", 220), ("YOUR EMAIL", 150)]]}[m["slug"]]
        sh[stem] = [(PALS["yellow"], words[0], {len(words[0]) - 1}, objs()), (PALS["specs"], words[1], {0}, objs()), (PALS["red"], words[2], {0}, objs())]
    for name, opts in sh.items():
        base = name[:name.index(" [")]
        for k, (P, lines, hl, obj) in enumerate(opts, 1):
            pk = [kk for kk, v in PALS.items() if v is P][0].title()
            short(P, lines, hl, obj.convert("RGBA"), seed=len(name) + k).save(f"{out}/{base} [Short Thumbnail {k} - {pk}].png", optimize=True)
    print("ok", len(sh))
