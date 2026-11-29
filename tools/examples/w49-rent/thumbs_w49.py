"""W49 YouTube Short thumbnails (3 colourways) + TikTok covers (3:4-safe): brand name biggest, one object, circular logo."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w48-hidden-fees"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from thumbs_w48 import make, make_tt, LT
import thumbs as T, art as A
D = {
 1: ("realpage-told-landlords-50-not-10", [("REALPAGE", 220), ("+$50,", 230), ("NOT +$10", 170)], {1}, lambda: A.phone(620, screen="+$50", sub="SUGGESTED")),
 2: ("greystar-hid-rent-fees", [("GREYSTAR", 230), ("HID THE", 150), ("FEES", 240)], {2}, lambda: A.lease(620, title="AD vs LEASE", rows=(("Ad rent", "$1,400"), ("Tech", "+$45"), ("Trash/pkgs", "+$35")))),
 3: ("landlord-vs-meralco-rate", [("MERALCO", 230), ("₱15.55", 220), ("NOT ₱22", 190)], {1}, lambda: A.meter(620, reading="₱22", label="SUBMETER")),
 4: ("zillow-4-in-10-free-deal", [("ZILLOW", 240), ("4 IN 10", 210), ("GET A DEAL", 150)], {1}, lambda: A.lease(620, title="LEASE", rows=(("Rent", "$1,930"), ("Month 1", "$0")), stamp="FREE")),
 5: ("ph-rent-cap-1-percent", [("DHSUD", 240), ("RENT CAP", 180), ("1%", 280)], {2}, lambda: A.lease(620, title="UPA 2026", rows=(("Rent", "₱8,000"), ("Max hike", "+₱80")))),
 6: ("invitation-homes-air-filter-fees", [("INVITATION", 180), ("HOMES", 220), ("$1,700 FEES", 150)], {2}, lambda: A.money_stack(620, label="$1,700")),
 7: ("landlords-owe-renters-360m", [("REALPAGE", 220), ("$360M", 260), ("CLAIM", 200)], {1}, lambda: A.calendar(620, top="CLAIM BY", big="JAN 29")),
}
SHORT_DAYS = (1, 2, 3, 4, 5, 6)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, (slug, lines, hl, objf) in D.items():
        def o():
            x = objf(); return x.convert("RGBA") if x.mode != "RGBA" else x
        make_tt(T.PALS["red"], lines, hl, o(), seed=n).convert("RGB").save(f"{out}/w49-{n}-{slug}-tiktok-cover.jpg", quality=92)
        if n in SHORT_DAYS:
            for k, pk in enumerate(("yellow", "specs", "red"), 1):
                make(T.PALS[pk], lines, hl, o(), seed=n * 10 + k).convert("RGB").save(f"{out}/w49-{n}-{slug}-short-thumbnail-{k}-{pk}.jpg", quality=92)
    print("ok")
