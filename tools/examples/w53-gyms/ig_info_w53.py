"""W53 daily IG images (v3 template). Mon Dec 28, 2026 - Sun Jan 3, 2027.
New: Wed 🇵🇭 (PDIC ₱1M deposit insurance), Thu (FSA deadline today, built on W51's FSA visual), Sun (new-year money reset).
Re-used, never posted (re-tagged where the day moved): Mon 2027 401(k) (W50 Thu), Tue 22.36% APR (W52), Fri gym annual fees (W52), Sat 🇵🇭 gift checks can't expire (W52)."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
for p in ("w48-hidden-fees", "w49-rent", "w50-bank-fees", "w51-gift-cards", "w52-year-end-audit"): sys.path.insert(0, os.path.join(H, "..", p))
import ig_info3
from ig_info3 import card, ctr, tagbox, F, BK, XB, SB, T, W, INK, CREAM, YEL, RED, GREEN, BLUE, GREY, TILE
import ig_info_w50 as P50, ig_info_w51 as P51, ig_info_w52 as P52
def retag(mod, fn, tag):
    orig = mod.card
    def c(P, _tag, *a, **k): return orig(P, tag, *a, **k)
    mod.card = c
    try: return fn()
    finally: mod.card = orig
def mon(): return retag(P50, P50.thu, "MONEY FACT · MON")
def tue(): return P52.tue()
def v_wed(im, d, P_, y0, y1):
    tagbox(d, 60, y0 + 10, 460, 330, "BEFORE", "₱500K", "until Mar 2025", False)
    tagbox(d, 560, y0 + 10, 460, 330, "NOW", "₱1M", "per bank", True)
    ctr(d, 540, y0 + 352, "ONLY IF THE BANK IS CLOSED · NOT E-WALLETS", F(BK, 30), INK)
def wed():
    return card(T.PALS["yellow"], "PERA TIP · WED", ["Bank deposits insured", "up to ₱1 million"], ["up to ₱1 million"], v_wed,
        [("Per bank", "all your accounts there are added together", BLUE), ("98.6%", "of deposit accounts fully covered (PDIC)", GREEN),
         ("Not covered", "e-wallets, investments, fraud losses", RED), ("Over ₱1M?", "spread it across different banks", INK)],
        "PDIC via Inquirer (Mar 2025) · general information, not financial advice", vis_h=400)
def thu():
    return card(T.PALS["specs"], "MONEY FACT · THU", ["Today: last day for", "many FSA balances"], ["many FSA balances"], P51.v_mon,
        [("$404", "average forfeited per account, 2024", RED), ("$680", "most a plan can carry into 2027", YEL),
         ("Grace period?", "some plans give until mid-March; check", BLUE), ("Tonight", "glasses, prescriptions, first-aid kits", GREEN)],
        "EBRI (Oct 2026) via PSCA · IRS Rev. Proc. 2025-32 via Mercer · health FSAs; check your plan", vis_h=400)
def fri(): return P52.fri()
def sat(): return P52.sat()
def sun():
    return card(T.PALS["paper"], "SUNDAY RESET", ["Your first money", "week of 2027"], ["week of 2027"],
        lambda im, d, P_, y0, y1: P52.rows4(d, y0, (("1. Raise your 401(k) to the new limit", "$25.5K"), ("2. Gym: put Quitter's Day in the calendar", "Jan 12"), ("3. Last holiday returns at Amazon", "Jan 31"), ("4. Pull your free credit reports", "weekly"))),
        [("$25,500", "2027 401(k) limit (IRS)", GREEN), ("Jan 12", "Strava's Quitter's Day: decide on the gym", RED),
         ("Jan 31", "most Amazon holiday returns are due", BLUE), ("Free", "weekly reports at AnnualCreditReport.com", YEL)],
        "IRS IR-2026-136 · Strava x Runna (Dec 2026) · aboutamazon.com · FTC", vis_h=420)
IMGS = (("mon-401k-2027", mon), ("tue-card-apr-2236", tue), ("wed-pdic-1-million", wed), ("thu-fsa-last-day", thu), ("fri-gym-annual-fees", fri), ("sat-gift-checks-no-expiry", sat), ("sun-new-year-reset", sun))
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for i, (nm, fn) in enumerate(IMGS, 1): fn().convert("RGB").save(f"{out}/w53-img-{i}-{nm}.jpg", quality=93)
    print("ok")
