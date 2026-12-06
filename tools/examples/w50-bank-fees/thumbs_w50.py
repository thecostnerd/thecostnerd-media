"""W50 YouTube Short thumbnails (3 colourways, Mon-Sat) + TikTok covers (3:4-safe): brand name biggest, one object, circular logo."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w48-hidden-fees"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from thumbs_w48 import make, make_tt
import thumbs as T, art as A
D = {
 1: ("wells-fargo-35-on-a-5-coffee", [("WELLS FARGO", 160), ("$5 COFFEE", 170), ("$35 FEE", 230)], {2}, lambda: A.coffee(620, price="$5", fee="+$35")),
 2: ("capital-one-030-vs-435", [("CAPITAL ONE", 160), ("0.30%", 230), ("VS 4.35%", 190)], {2}, lambda: A.bars2(620, a="0.30%", b="4.35%", la="OLD", lb="NEW", ha=0.07, hb=1.0)),
 3: ("bdo-bpi-300-peso-fee", [("BDO · BPI", 200), ("−₱300", 260), ("FEE", 200)], {1}, lambda: A.stamp(620, txt="−₱300", color=A.INK)),
 4: ("atm-fee-486-own-cash", [("ATM FEE", 220), ("$4.86", 260), ("YOUR CASH", 150)], {1}, lambda: A.atm(620, screen="$4.86", sub="FEES")),
 5: ("big-bank-100k-earns-50", [("BDO · BPI", 200), ("₱100K", 230), ("EARNS ₱50", 170)], {2}, lambda: A.money_stack(620, label="₱50")),
 6: ("wells-fargo-fee-10-to-15", [("WELLS FARGO", 160), ("$10 → $15", 200), ("A MONTH", 190)], {1}, lambda: A.price_tag(620, txt="$15", small="WAS $10")),
 7: ("five-dollar-overdraft-cap-gone", [("OVERDRAFT", 190), ("$5 CAP", 250), ("GONE", 230)], {2}, lambda: A.stamp(620, txt="VOID", color=A.INK)),
}
SHORT_DAYS = (1, 2, 3, 4, 5, 6)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, (slug, lines, hl, objf) in D.items():
        def o():
            x = objf(); return x.convert("RGBA") if x.mode != "RGBA" else x
        make_tt(T.PALS["red"], lines, hl, o(), seed=n).convert("RGB").save(f"{out}/w50-{n}-{slug}-tiktok-cover.jpg", quality=92)
        if n in SHORT_DAYS:
            for k, pk in enumerate(("yellow", "specs", "red"), 1):
                make(T.PALS[pk], lines, hl, o(), seed=n * 10 + k).convert("RGB").save(f"{out}/w50-{n}-{slug}-short-thumbnail-{k}-{pk}.jpg", quality=92)
    print("ok")
