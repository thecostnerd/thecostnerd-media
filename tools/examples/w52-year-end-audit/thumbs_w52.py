"""W52 YouTube Short thumbnails (3 colourways, Mon-Sat) + TikTok covers (3:4-safe): brand name biggest, one object, circular logo."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w48-hidden-fees"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from thumbs_w48 import make, make_tt
import thumbs as T, art as A
D = {
 1: ("fsa-404-dec-31", [("YOUR FSA", 180), ("$404 GONE", 200), ("DEC 31", 220)], {1}, lambda: A.calendar(620, top="DECEMBER", big="31")),
 2: ("13th-month-dec-24", [("13TH MONTH", 170), ("BY DEC 24", 200), ("TAX-FREE", 200)], {1}, lambda: A.money_stack(620, label="₱90K")),
 3: ("holiday-debt-1240", [("HOLIDAY DEBT", 150), ("$1,240", 260), ("AVERAGE", 200)], {1}, lambda: A.card_statement(620)),
 4: ("netflix-spotify-price-hikes", [("NETFLIX", 220), ("ALL UP", 240), ("+$90 A YEAR", 160)], {1}, lambda: A.tv(620, txt="$19.99", sub="WAS $17.99")),
 5: ("dormant-account-30-pesos", [("OLD ACCOUNT?", 160), ("₱30", 300), ("A MONTH", 200)], {1}, lambda: A.atm(620, screen="₱30", sub="DORMANCY FEE")),
 6: ("best-buy-15-percent-return", [("BEST BUY", 200), ("KEEPS 15%", 200), ("OF RETURNS", 160)], {1}, lambda: A.receipt(620, rows=(("Camera", "$600"), ("Restock", "-$90")), total=("REFUND", "$510"), title="RETURN")),
 7: ("california-15-billion", [("CALIFORNIA", 170), ("$15 BILLION", 190), ("UNCLAIMED", 180)], {1}, lambda: A.money_stack(620, label="$15B")),
}
SHORT_DAYS = (1, 2, 3, 4, 5, 6)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, (slug, lines, hl, objf) in D.items():
        def o():
            x = objf(); return x.convert("RGBA") if x.mode != "RGBA" else x
        make_tt(T.PALS["red"], lines, hl, o(), seed=n).convert("RGB").save(f"{out}/w52-{n}-{slug}-tiktok-cover.jpg", quality=92)
        if n in SHORT_DAYS:
            for k, pk in enumerate(("yellow", "specs", "red"), 1):
                make(T.PALS[pk], lines, hl, o(), seed=n * 10 + k).convert("RGB").save(f"{out}/w52-{n}-{slug}-short-thumbnail-{k}-{pk}.jpg", quality=92)
    print("ok")
