"""W50 daily IG images (v3 template: headline + one visual + 4 fact tiles). Mon Dec 7 - Sun Dec 13, 2026."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w48-hidden-fees"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w49-rent"))
from ig_info3 import card, ctr, tagbox, F, BK, XB, SB, T, W, INK, CREAM, YEL, RED, GREEN, BLUE, GREY, TILE
from ig_info_w49 import bars, formula
def mon():
    return card(T.PALS["paper"], "MONEY FACT · MON", ["$1,000 on a card at", "minimum payments"], ["minimum payments"],
        lambda im, d, P, y0, y1: bars(d, y0, y1, (("$100 A MONTH", 117, "$117", GREEN), ("MINIMUM ONLY", 788, "$788", RED)), 788),
        [("22.36%", "average APR on cards charging interest (Fed, Q3 2026)", RED), ("71 months", "to clear $1,000 paying the minimum (our math)", YEL),
         ("12 months", "if you pay $100 a month instead", GREEN), ("1% + interest", "a common minimum formula; check your card terms", BLUE)],
        "Fed G.19 (Nov 6, 2026) · Experian · our math: 1% + interest, $25 floor")
def v_tue(im, d, P, y0, y1):
    tagbox(d, 60, y0 + 10, 460, 330, "CARRY OVER", "$680", "max into 2027", True)
    tagbox(d, 560, y0 + 10, 460, 330, "THE REST", "$0", "if unspent", False)
    ctr(d, 540, y0 + 352, "SPEND IT BY DEC 31 (CALENDAR-YEAR PLANS)", F(BK, 32), YEL)
def tue():
    return card(T.PALS["specs"], "MONEY FACT · TUE", ["Your FSA money", "expires Dec 31"], ["expires Dec 31"], v_tue,
        [("$680", "most a plan can let you carry into 2027", YEL), ("OR 2½ months", "a grace period instead, never both", BLUE),
         ("Maybe neither", "your employer picks; check your plan", RED), ("Spend it", "glasses, prescriptions, first-aid kits", GREEN)],
        "IRS Rev. Proc. 2025-32 via Mercer (Oct 2025) · OPM FSA FAQ · health FSAs only", vis_h=400)
def wed():
    return card(T.PALS["yellow"], "PERA TIP · WED", ["13th month: paid by", "Dec 24, tax-free"], ["Dec 24, tax-free"],
        lambda im, d, P, y0, y1: formula(d, y0, (("₱264,000", "basic pay 2026"), ("÷ 12", ""), ("=", ""), ("₱22,000", "13th month")),
                                         "Total basic salary for the year ÷ 12", "Example salary: ₱22,000 a month"),
        [("Dec 24", "deadline; no deferments (DOLE LA 21-2026)", RED), ("₱90,000", "tax-free cap with your other bonuses", GREEN),
         ("Resigned?", "you still get a prorated share", BLUE), ("₱120,000", "proposed new cap, still pending (HB 3784)", INK)],
        "DOLE via Tribune (Nov 9, 2026) · RA 10963 · HB 3784 · example salary", vis_h=360)
def thu():
    return card(T.PALS["red"], "MONEY FACT · THU", ["2027 401(k) limit:", "$25,500"], ["$25,500"],
        lambda im, d, P, y0, y1: bars(d, y0, y1, (("2026", 24500, "$24.5K", GREY), ("2027", 25500, "$25.5K", YEL)), 25500, lab_col=CREAM),
        [("$34,000", "total at 50+ with the $8,500 catch-up", YEL), ("$11,750", "super catch-up at ages 60–63", INK),
         ("$7,500", "IRA limit, unchanged for 2027", BLUE), ("Last paycheck", "2026 deferrals must come out of 2026 pay", GREEN)],
        "IRS IR-2026-136 / Notice 2026-66 (Nov 12, 2026) · general information, not investment advice")
def v_fri(im, d, P, y0, y1):
    rows = (("Amazon", "Jan 31"), ("Walmart", "Jan 31"), ("Best Buy", "Jan 15"), ("Target electronics", "Jan 24"))
    yy = y0 + 5
    for s, t in rows:
        d.rounded_rectangle([60, yy, W - 60, yy + 88], 16, fill=TILE, outline=INK, width=4)
        d.text((90, yy + 22), s, font=F(BK, 38), fill=INK); tw = d.textlength(t, font=F(BK, 38)); d.text((W - 90 - tw, yy + 22), t, font=F(BK, 38), fill=RED)
        yy += 100
def fri():
    return card(T.PALS["paper"], "MONEY FACT · FRI", ["Holiday gift return", "deadlines, 2027"], ["deadlines, 2027"], v_fri,
        [("Nov 1–Dec 31", "Amazon purchase window for Jan 31", BLUE), ("Jan 15", "Apple items bought on Amazon", RED),
         ("Keep it sealed", "opened phones can cost a restocking fee", YEL), ("Receipt", "gift receipts get you the price paid", GREEN)],
        "aboutamazon.com (Dec 4, 2026) · DigitalCitizen (Nov 25, 2026)", vis_h=400)
def sat():
    return card(T.PALS["yellow"], "PERA TIP · SAT", ["Pag-IBIG MP2 paid", "7.12% for 2025"], ["7.12% for 2025"],
        lambda im, d, P, y0, y1: bars(d, y0, y1, (("BIG-BANK SAVINGS", 0.0625, "0.06%", GREY), ("MP2 · 2025", 7.12, "7.12%", GREEN)), 7.12),
        [("₱500", "minimum per remittance", GREEN), ("5 years", "the term; early exit only for set reasons", RED),
         ("Tax-free", "MP2 dividends aren't taxed", BLUE), ("Not fixed", "the rate is declared yearly; past ≠ future", INK)],
        "Pag-IBIG via GMA (Feb 27, 2026) · Globe MP2 guide · not advice")
def v_sun(im, d, P, y0, y1):
    items = (("Spend your FSA balance", "Dec 31"), ("Raise 401(k) % for last paycheck", "2 min"), ("Write down return deadlines", "1 min"), ("Free credit report, weekly", "5 min"))
    yy = y0 + 5
    for s, t in items:
        d.rounded_rectangle([60, yy, W - 60, yy + 96], 16, fill=TILE, outline=INK, width=4)
        d.rounded_rectangle([82, yy + 22, 134, yy + 74], 10, outline=INK, width=5); d.line([(92, yy + 48), (106, yy + 64), (128, yy + 30)], fill=GREEN, width=9)
        d.text((158, yy + 26), s, font=F(BK, 34), fill=INK); tw = d.textlength(t, font=F(XB, 32)); d.text((W - 86 - tw, yy + 30), t, font=F(XB, 32), fill=RED)
        yy += 110
def sun():
    return card(T.PALS["specs"], "SUNDAY RESET", ["Before the year", "runs out"], ["runs out"], v_sun,
        [("$680", "max FSA carryover; the rest can vanish", YEL), ("$24,500", "2026 401(k) limit", GREEN),
         ("Jan 31", "Amazon holiday return deadline", BLUE), ("Weekly", "free reports at AnnualCreditReport.com", RED)],
        "Mercer/IRS · IRS · aboutamazon.com · FTC (Nov 2026) · The Cost Nerd weekly checklist", vis_h=450)
IMGS = (("mon-card-minimum-payments", mon), ("tue-fsa-expires", tue), ("wed-13th-month-deadline", wed), ("thu-401k-2027", thu), ("fri-return-deadlines", fri), ("sat-mp2-dividend", sat), ("sun-year-end-reset", sun))
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for i, (nm, fn) in enumerate(IMGS, 1): fn().convert("RGB").save(f"{out}/w50-img-{i}-{nm}.jpg", quality=93)
    print("ok")
