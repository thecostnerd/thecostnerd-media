"""Episode 9 thumbnails: 3 long-form colourways + Test & Compare set + 3 per Short (Promo A, Promo B, Ep 10 teaser)."""
import os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."); sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, "examples/ep05-rent"))
from thumbs import PALS, F, BLACK, bg, txt, mark, short
from thumbs_ep05 import compare_sheet, ring
import art as A
def a_17(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "$17.27", F(BLACK, 170), hl=True, seed=91); txt(im, P, (60, 300), "A WORKOUT", F(BLACK, 115)); txt(im, P, (60, 480), "YOU SKIPPED", F(BLACK, 110))
    g = A.member_card(380); im.paste(g, (880, 200), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
def b_7000(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "7,000", F(BLACK, 170)); txt(im, P, (60, 280), "MEMBERS", F(BLACK, 130)); txt(im, P, (60, 470), "300 FIT", F(BLACK, 150), hl=True, seed=92)
    g = A.exit_door(440); im.paste(g, (820, 150), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
def c_maze(P, W=1280, H=720):
    im = bg(W, H, P)
    txt(im, P, (60, 70), "GYMS", F(BLACK, 170)); txt(im, P, (60, 280), "WANT YOU", F(BLACK, 140)); txt(im, P, (60, 470), "TO SKIP", F(BLACK, 150), hl=True, seed=93)
    g = A.maze(440); im.paste(g, (820, 150), g)
    mark(im, W - 90, H - 90, ring=ring(P)); return im
TITLES = {"A": "You Paid $17 for a Workout You Skipped", "B": "Your Gym Has 7,000 Members and Room for 300", "C": "Gyms Make Money When You Don't Show Up"}
STEMS = {"A": "You Paid 17 Dollars for a Workout You Skipped [Thumbnail A - Red].png", "B": "Your Gym Has 7000 Members and Room for 300 [Thumbnail B - Paper].png", "C": "Gyms Make Money When You Do Not Show Up [Thumbnail C - Specs].png"}
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    ims = a_17(PALS["red"]), b_7000(PALS["paper"]), c_maze(PALS["specs"])
    for k, im in zip("ABC", ims): im.save(f"{out}/{STEMS[k]}", optimize=True)
    compare_sheet([(k, im, TITLES[k]) for k, im in zip("ABC", ims)], f"{out}/Episode 9 Gyms [Test and Compare Set].png", "EPISODE 9 · YOUTUBE STUDIO TEST & COMPARE (A/B BY WATCH TIME)")
    sh = {
     "Gym Members Paid 17 Dollars a Workout [Short - Promo A]": [
      (PALS["yellow"], [("$17.27", 280), ("A WORKOUT", 170)], {0}, A.member_card(600)),
      (PALS["specs"], [("$75/MONTH", 165), ("4 VISITS", 220)], {1}, A.member_card(600, color=A.RED)),
      (PALS["red"], [("PAYING", 220), ("NOT TO GO", 190)], {1}, A.receipt(600, rows=(("10 visits", "$100"),), total=("PER VISIT", "$10"), title="PASS"))],
     "The FTC Says LA Fitness Made Cancelling Almost Impossible [Short - Promo B]": [
      (PALS["yellow"], [("LA FITNESS", 170), ("CANCEL?", 220)], {1}, A.maze(600)),
      (PALS["specs"], [("FTC VS", 230), ("LA FITNESS", 170)], {0}, A.gavel(600)),
      (PALS["red"], [("CANCEL?", 230), ("GOOD LUCK", 180)], {1}, A.cancel_button(600))],
     "Your Free App Made 17 Dollars Off You [Short - Episode 10 Teaser]": [
      (PALS["yellow"], [("FREE APP", 220), ("$17.75", 260)], {1}, A.phone(600, screen="FREE", sub="$17.75")),
      (PALS["specs"], [("META", 300), ("$64.6B", 230)], {1}, A.money_stack(600, label="$64.6B")),
      (PALS["red"], [("WHO PAYS", 200), ("FOR FREE?", 190)], {1}, A.phone(600, screen="FREE", sub="?"))],
    }
    for name, opts in sh.items():
        base = name[:name.index(" [")]
        for k, (P, lines, hl, obj) in enumerate(opts, 1):
            pk = [kk for kk, v in PALS.items() if v is P][0].title()
            short(P, lines, hl, obj.convert("RGBA"), seed=len(name) + k).save(f"{out}/{base} [Short Thumbnail {k} - {pk}].png", optimize=True)
    print("ok")
