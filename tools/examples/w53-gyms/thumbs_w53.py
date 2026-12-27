"""W53 YouTube Short thumbnails (3 colourways, Mon-Sat) + TikTok covers (3:4-safe): brand name biggest, one object, circular logo."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w48-hidden-fees"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from thumbs_w48 import make, make_tt
import thumbs as T, art as A
D = {
 1: ("gym-17-a-visit", [("YOUR GYM", 190), ("$17.27", 260), ("A VISIT", 210)], {1}, lambda: A.member_card(620)),
 2: ("planet-fitness-7200", [("PLANET FITNESS", 120), ("7,200 MEMBERS", 150), ("ROOM: 300", 220)], {2}, lambda: A.exit_door(620)),
 3: ("anytime-fitness-30000-pesos", [("ANYTIME FITNESS", 110), ("₱30,000", 240), ("TO QUIT?", 210)], {1}, lambda: A.scroll_paper(620, title="12 MONTHS")),
 4: ("la-fitness-cancel", [("LA FITNESS", 190), ("CANCEL?", 230), ("KEY TAG + CARD", 130)], {1}, lambda: A.maze(620)),
 5: ("strava-jan-12", [("STRAVA", 230), ("JAN 12", 260), ("QUIT DAY", 200)], {1}, lambda: A.calendar(620, top="QUITTER'S DAY", big="12")),
 6: ("fitness-first-notice", [("FITNESS FIRST", 130), ("+1 MONTH", 220), ("TO QUIT", 210)], {1}, lambda: A.calendar(620, top="NOTICE", big="+1")),
 7: ("equinox-600k", [("EQUINOX", 220), ("$600,000", 220), ("TO CANCEL?", 170)], {1}, lambda: A.money_stack(620, label="$600K")),
}
SHORT_DAYS = (1, 2, 3, 4, 5, 6)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, (slug, lines, hl, objf) in D.items():
        def o():
            x = objf(); return x.convert("RGBA") if x.mode != "RGBA" else x
        make_tt(T.PALS["red"], lines, hl, o(), seed=n).convert("RGB").save(f"{out}/w53-{n}-{slug}-tiktok-cover.jpg", quality=92)
        if n in SHORT_DAYS:
            for k, pk in enumerate(("yellow", "specs", "red"), 1):
                make(T.PALS[pk], lines, hl, o(), seed=n * 10 + k).convert("RGB").save(f"{out}/w53-{n}-{slug}-short-thumbnail-{k}-{pk}.jpg", quality=92)
    print("ok")
