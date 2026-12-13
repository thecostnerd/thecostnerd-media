"""W51 YouTube Short thumbnails (3 colourways, Mon-Sat) + TikTok covers (3:4-safe): brand name biggest, one object, circular logo."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w48-hidden-fees"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from thumbs_w48 import make, make_tt
import thumbs as T, art as A
D = {
 1: ("27-billion-nobody-spent", [("GIFT CARDS", 170), ("$27 BILLION", 190), ("UNSPENT", 200)], {1}, lambda: A.gift_card(620, amount="$50", bal="$23.40")),
 2: ("starbucks-222m-breakage", [("STARBUCKS", 170), ("$222M", 260), ("NOBODY USED", 150)], {1}, lambda: A.gift_card(620, amount="$222M", label="BREAKAGE", color=A.GREEN)),
 3: ("gift-check-cant-expire", [("GIFT CHECK", 180), ("NO EXPIRY", 190), ("IT'S THE LAW", 150)], {1}, lambda: A.gift_card(620, amount="₱1,000", label="GIFT CHECK", color=A.BLUE)),
 4: ("vanilla-card-drained", [("VANILLA VISA", 150), ("DRAINED", 230), ("BEFORE YOU BUY", 130)], {1}, lambda: A.gift_card(620, amount="$50", bal="$0.00", color=A.BLUE)),
 5: ("gift-card-scam-121b", [("GIFT CARD?", 190), ("= SCAM", 240), ("₱121.8B LOST", 150)], {1}, lambda: A.phone(620, screen="GIFT CARD?", sub="= SCAM")),
 6: ("joann-gift-cards-died", [("JOANN", 230), ("GIFT CARDS", 170), ("DIED", 240)], {2}, lambda: A.gift_card(620, amount="$40", bal="$0.00")),
 7: ("california-15-cash-out", [("CALIFORNIA", 170), ("UNDER $15", 210), ("= CASH", 230)], {2}, lambda: A.gift_card(620, amount="$50", bal="$14.20", color=A.GREEN)),
}
SHORT_DAYS = (1, 2, 3, 4, 5, 6)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, (slug, lines, hl, objf) in D.items():
        def o():
            x = objf(); return x.convert("RGBA") if x.mode != "RGBA" else x
        make_tt(T.PALS["red"], lines, hl, o(), seed=n).convert("RGB").save(f"{out}/w51-{n}-{slug}-tiktok-cover.jpg", quality=92)
        if n in SHORT_DAYS:
            for k, pk in enumerate(("yellow", "specs", "red"), 1):
                make(T.PALS[pk], lines, hl, o(), seed=n * 10 + k).convert("RGB").save(f"{out}/w51-{n}-{slug}-short-thumbnail-{k}-{pk}.jpg", quality=92)
    print("ok")
