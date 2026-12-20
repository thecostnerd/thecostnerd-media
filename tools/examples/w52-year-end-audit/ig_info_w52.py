"""W52 daily IG images (v3 template). Mon Dec 21 - Sun Dec 27, 2026.
New: Mon (free weekly credit reports), Tue (22.36% APR), Wed 🇵🇭 (MP2, re-tagged from W50 Sat), Fri (gym annual fees, leads into Ep 9), Sat 🇵🇭 (gift checks can't expire).
Re-used from W50 (never posted, still timely): Thu 2027 401(k), Sun year-end reset."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, "..", "w48-hidden-fees")); sys.path.insert(0, os.path.join(H, "..", "w49-rent")); sys.path.insert(0, os.path.join(H, "..", "w50-bank-fees"))
from ig_info3 import card, ctr, tagbox, F, BK, XB, SB, T, W, INK, CREAM, YEL, RED, GREEN, BLUE, GREY, TILE
from ig_info_w49 import bars
import ig_info_w50 as P
def rows4(d, y0, rows, val_font=34):
    yy = y0 + 5
    for s, t in rows:
        d.rounded_rectangle([60, yy, W - 60, yy + 88], 16, fill=TILE, outline=INK, width=4)
        d.text((90, yy + 24), s, font=F(BK, 34), fill=INK); tw = d.textlength(t, font=F(XB, val_font)); d.text((W - 90 - tw, yy + 24), t, font=F(XB, val_font), fill=RED)
        yy += 100
def mon():
    return card(T.PALS["paper"], "MONEY FACT · MON", ["Your credit report:", "free every week"], ["free every week"],
        lambda im, d, P_, y0, y1: rows4(d, y0, (("1. AnnualCreditReport.com", "free"), ("2. Equifax, Experian, TransUnion", "all 3"), ("3. Look for accounts you don't know", "5 min"), ("4. Dispute any mistake", "free"))),
        [("Weekly", "free reports, now permanent (FTC, 2023)", GREEN), ("3 bureaus", "check each one; they can differ", BLUE),
         ("Not a score", "the report is free; scores often aren't", YEL), ("Fraud?", "freeze your credit free at each bureau", RED)],
        "FTC consumer alert (Oct 13, 2023) · AnnualCreditReport.com is the official site", vis_h=400)
def tue():
    return card(T.PALS["specs"], "MONEY FACT · TUE", ["Card interest hit", "22.36% a year"], ["22.36% a year"],
        lambda im, d, P_, y0, y1: bars(d, y0, y1, (("Q2 2026", 22.15, "22.15%", GREY), ("Q3 2026", 22.36, "22.36%", RED)), 22.36, lab_col=CREAM),
        [("$224", "a year in interest per $1,000 carried (our math)", RED), ("21.19%", "average across all card accounts", YEL),
         ("Pay it first", "paying it down beats most safe savings", GREEN), ("Call & ask", "a lower APR is worth one phone call", BLUE)],
        "Fed G.19 (Dec 7, 2026), accounts charged interest · our math · not advice")
def wed():
    return card(T.PALS["yellow"], "PERA TIP · WED", ["Pag-IBIG MP2 paid", "7.12% for 2025"], ["7.12% for 2025"],
        lambda im, d, P_, y0, y1: bars(d, y0, y1, (("BIG-BANK SAVINGS", 0.0625, "0.06%", GREY), ("MP2 · 2025", 7.12, "7.12%", GREEN)), 7.12),
        [("₱500", "minimum per remittance", GREEN), ("5 years", "the term; early exit only for set reasons", RED),
         ("Tax-free", "MP2 dividends aren't taxed", BLUE), ("Not fixed", "the rate is declared yearly; past ≠ future", INK)],
        "Pag-IBIG via GMA (Feb 27, 2026) · Globe MP2 guide · not advice")
def fri():
    return card(T.PALS["red"], "MONEY FACT · FRI", ["Your gym bills you", "once more a year"], ["once more a year"],
        lambda im, d, P_, y0, y1: rows4(d, y0, (("Planet Fitness annual fee", "$49"), ("LA Fitness annual fee", "$69"), ("Crunch annual fee, up to", "$89"), ("Cancel before it bills", "7 days"))),
        [("$49", "Planet Fitness bills it once a year, on your sign-up cycle", YEL), ("7 days", "PF: cancel at least 7 days before the fee date", CREAM),
         ("Check the date", "it's in your contract or member app", BLUE), ("Jan rush", "gyms sign up the most members in January", GREEN)],
        "Planet Fitness 10-K + FAQ · LA Fitness offers · NerdWallet (2025) · fees vary", vis_h=400)
def v_sat(im, d, P_, y0, y1):
    tagbox(d, 60, y0 + 10, 460, 330, "EXPIRY DATE", "NONE", "allowed on GCs", True)
    tagbox(d, 560, y0 + 10, 460, 330, "FINE UP TO", "₱1M", "per violation", False)
    ctr(d, 540, y0 + 352, "SINCE 2017 · OLD GCs ARE COVERED TOO", F(BK, 30), INK)
def sat():
    return card(T.PALS["paper"], "PERA TIP · SAT", ["Christmas GC says", "\"expired\"? Illegal."], ["\"expired\"? Illegal."], v_sat,
        [("RA 10962", "Gift Check Act of 2017: no expiry dates", BLUE), ("Balances too", "unused value can't expire either", GREEN),
         ("Exempt", "promo, loyalty and rewards vouchers", YEL), ("Refused?", "file a complaint with DTI", RED)],
        "RA 10962 · GMA News (Dec 29, 2017) · DTI · not legal advice", vis_h=400)
IMGS = (("mon-free-credit-reports", mon), ("tue-card-apr-2236", tue), ("wed-mp2-dividend", wed), ("thu-401k-2027", P.thu), ("fri-gym-annual-fees", fri), ("sat-gift-checks-no-expiry", sat), ("sun-year-end-reset", P.sun))
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for i, (nm, fn) in enumerate(IMGS, 1): fn().convert("RGB").save(f"{out}/w52-img-{i}-{nm}.jpg", quality=93)
    print("ok")
