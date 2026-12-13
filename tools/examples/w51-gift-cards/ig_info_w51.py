"""W51 daily IG images (v3 template). Mon Dec 14 - Sun Dec 20, 2026.
New: Mon (FSA forfeits), Tue (holiday debt payoff), Fri (unclaimed money).
Re-used from W50 (never approved or posted, still timely): Wed 13th month, Thu 2027 401(k), Sat MP2, Sun year-end reset."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "w48-hidden-fees")); sys.path.insert(0, os.path.join(H, "..", "w49-rent")); sys.path.insert(0, os.path.join(H, "..", "w50-bank-fees"))
from ig_info3 import card, ctr, tagbox, F, BK, XB, SB, T, W, INK, CREAM, YEL, RED, GREEN, BLUE, GREY, TILE
from ig_info_w49 import bars
import ig_info_w50 as P
def v_mon(im, d, P_, y0, y1):
    tagbox(d, 60, y0 + 10, 460, 330, "FORFEITED", "40%", "in 2024", False)
    tagbox(d, 560, y0 + 10, 460, 330, "AVERAGE LOST", "$404", "per account", True)
    ctr(d, 540, y0 + 352, "SPEND IT OR CHECK YOUR CARRYOVER BEFORE DEC 31", F(BK, 30), YEL)
def mon():
    return card(T.PALS["specs"], "MONEY FACT · MON", ["40% of FSA holders", "lost money last year"], ["lost money last year"], v_mon,
        [("$404", "average forfeited per account, 2024", RED), ("$680", "most a plan can carry into 2027", YEL),
         ("Or 2½ months", "a grace period instead; your plan picks", BLUE), ("Spend it", "glasses, prescriptions, first-aid kits", GREEN)],
        "EBRI (Oct 2026) via PSCA · IRS Rev. Proc. 2025-32 via Mercer · health FSAs; check your plan", vis_h=400)
def tue():
    return card(T.PALS["paper"], "MONEY FACT · TUE", ["$1,223 holiday debt", "at minimum payments"], ["at minimum payments"],
        lambda im, d, P_, y0, y1: bars(d, y0, y1, (("$100 A MONTH", 178, "$178", GREEN), ("MINIMUM ONLY", 1203, "$1,203", RED)), 1203),
        [("37%", "of shoppers took on holiday debt (2025)", RED), ("91 months", "to clear $1,223 paying the minimum (our math)", YEL),
         ("15 months", "if you pay $100 a month instead", GREEN), ("22.36%", "average APR on cards charging interest", BLUE)],
        "LendingTree (Dec 22, 2025) · Fed G.19 (Dec 7, 2026) · our math (1% + interest), interest paid")
def v_fri(im, d, P_, y0, y1):
    rows = (("1. Go to MissingMoney.com", "free"), ("2. Search every state you lived in", "2 min"), ("3. Try old names + addresses", "1 min"), ("4. Never pay a finder fee", "$0"))
    yy = y0 + 5
    for s, t in rows:
        d.rounded_rectangle([60, yy, W - 60, yy + 88], 16, fill=TILE, outline=INK, width=4)
        d.text((90, yy + 24), s, font=F(BK, 34), fill=INK); tw = d.textlength(t, font=F(XB, 34)); d.text((W - 90 - tw, yy + 24), t, font=F(XB, 34), fill=RED)
        yy += 100
def fri():
    return card(T.PALS["yellow"], "MONEY FACT · FRI", ["States are holding", "money with your name"], ["money with your name"], v_fri,
        [("$4.49B", "returned to owners by states in FY2024", GREEN), ("Free", "searching and claiming from the state", BLUE),
         ("Old jobs", "final paychecks, deposits, refunds", INK), ("Gift cards?", "often exempt; spend those yourself", RED)],
        "NAUPA via Fox5 NY (Mar 13, 2026) · unclaimed.org · rules vary by state", vis_h=400)
IMGS = (("mon-fsa-forfeit", mon), ("tue-holiday-debt", tue), ("wed-13th-month-deadline", P.wed), ("thu-401k-2027", P.thu), ("fri-unclaimed-money", fri), ("sat-mp2-dividend", P.sat), ("sun-year-end-reset", P.sun))
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for i, (nm, fn) in enumerate(IMGS, 1): fn().convert("RGB").save(f"{out}/w51-img-{i}-{nm}.jpg", quality=93)
    print("ok")
