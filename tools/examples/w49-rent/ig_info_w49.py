"""W49 daily IG images (v3 template: headline + one visual + 4 fact tiles). Mon Nov 30 - Sun Dec 6, 2026."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "w48-hidden-fees"))
from ig_info3 import card, ctr, tagbox, F, BK, XB, SB, T, W, INK, CREAM, YEL, RED, GREEN, BLUE, GREY, TILE
def bars(d, y0, y1, items, vmax, lab_col=INK):
    bot = y1 - 40; hmax = y1 - y0 - 150; n = len(items); bw = 300; gap = (W - 120 - n * bw) // (n + 1)
    for i, (lab, v, txt, col) in enumerate(items):
        x0 = 60 + gap + i * (bw + gap); h = max(14, int(hmax * v / vmax))
        d.rounded_rectangle([x0, bot - h, x0 + bw, bot], 18, fill=col)
        ctr(d, x0 + bw / 2, bot - h - 76, txt, F(BK, 62), lab_col); ctr(d, x0 + bw / 2, bot + 8, lab, F(XB, 30), lab_col)
    d.line([(100, bot), (W - 100, bot)], fill=lab_col, width=5)
def formula(d, y0, boxes, foot, sub):
    x = 60; bw = (W - 120 - 3 * 16) // 4; yy = y0 + 30
    for i, (a, b) in enumerate(boxes):
        col = GREEN if i == 3 else TILE
        d.rounded_rectangle([x, yy, x + bw, yy + 190], 18, fill=col, outline=INK, width=4)
        ctr(d, x + bw / 2, yy + 46, a, F(BK, 44), CREAM if i == 3 else INK); ctr(d, x + bw / 2, yy + 120, b, F(SB, 24), CREAM if i == 3 else INK)
        x += bw + 16
    d.text((60, yy + 230), foot, font=F(XB, 34), fill=INK); d.text((60, yy + 282), sub, font=F(SB, 30), fill=INK)
def mon():
    return card(T.PALS["paper"], "MONEY FACT · MON", ["$10,000 in savings.", "$39 or $420?"], ["$39 or $420?"],
        lambda im, d, P, y0, y1: bars(d, y0, y1, (("AVERAGE · 0.39%", 39, "$39", GREY), ("HIGH-YIELD · 4.2%", 420, "$420", GREEN)), 420),
        [("0.39%", "US average savings rate (FDIC, Nov 2026)", RED), ("4%+", "what some online banks pay now", GREEN),
         ("$381", "a year left on the table on $10K (our math)", YEL), ("Same cover", "FDIC-insured up to $250K per bank", BLUE)],
        "FDIC national rate (FRED SNDR, Nov 2026) · online APYs Nov 28, 2026 · our math")
def v_tue(im, d, P, y0, y1):
    rows = (("ATM owner's fee", 3.22, "$3.22", YEL), ("Your bank's fee", 1.64, "$1.64", BLUE), ("You pay", 4.86, "$4.86", RED))
    yy = y0 + 30
    for lab, v, s, col in rows:
        d.text((60, yy), lab, font=F(XB, 38), fill=CREAM); yy += 50
        w = int((W - 120) * v / 4.86); d.rounded_rectangle([60, yy, 60 + w, yy + 76], 14, fill=col)
        d.text((80, yy + 10), s, font=F(BK, 50), fill=INK if col != RED else CREAM); yy += 100
def tue():
    return card(T.PALS["specs"], "MONEY FACT · TUE", ["Your ATM fee is", "really TWO fees"], ["really TWO fees"], v_tue,
        [("$4.86", "average out-of-network withdrawal, a record", RED), ("$117", "a year at twice a month (our math)", YEL),
         ("$0", "at your own bank's ATMs", GREEN), ("Cash back", "at a store checkout is usually free", BLUE)],
        "Bankrate Checking Account & ATM Fee Study (Sept 2025) · our math", vis_h=450)
def wed():
    return card(T.PALS["yellow"], "PERA TIP · WED", ["Your 13th month:", "split it first"], ["split it first"],
        lambda im, d, P, y0, y1: formula(d, y0, (("₱20,000", "13th month"), ("50%", "₱10,000 needs"), ("30%", "₱6,000 wants"), ("20%", "₱4,000 ipon")),
                                         "Decide the split BEFORE it hits your account", "Example: ₱20,000 · the 50/30/20 rule"),
        [("Ipon first", "move the 20% the day it arrives", GREEN), ("Utang", "high-interest debt beats \"wants\"", RED),
         ("Noche Buena", "set the handaan budget inside the 30%", BLUE), ("₱90,000", "tax-free cap with your other bonuses", INK)],
        "A Cost Nerd rule of thumb · TRAIN Law (RA 10963) · Example amounts", vis_h=360)
def thu():
    return card(T.PALS["red"], "MONEY FACT · THU", ["The 30% rent rule", "(and who breaks it)"], ["The 30% rent rule"],
        lambda im, d, P, y0, y1: formula(d, y0, (("$4,000", "monthly income"), ("× 30%", ""), ("=", ""), ("$1,200", "max rent")),
                                         "Rent + mandatory fees ≤ 30% of gross income", "Example income. Count the all-in rent, not the ad."),
        [("22.7M", "US renter households above 30% (2024)", YEL), ("49%", "of all renters, a record", INK),
         ("All-in", "add tech, trash and package fees", BLUE), ("Over?", "negotiate at renewal: 4 in 10 listings have deals", GREEN)],
        "Harvard JCHS, America's Rental Housing 2026 · Zillow (Oct 2026) · example income", vis_h=360)
def v_fri(im, d, P, y0, y1):
    tagbox(d, 60, y0 + 10, 460, 330, "OVERDRAFT ON", "$34", "card works", False)
    tagbox(d, 560, y0 + 10, 460, 330, "OVERDRAFT OFF", "$0", "declined", True)
    ctr(d, 790, y0 + 352, "✓ NO FEE ON A $5 COFFEE", F(BK, 36), YEL)
def fri():
    return card(T.PALS["specs"], "MONEY FACT · FRI", ["Turn off this", "bank setting"], ["bank setting"], v_fri,
        [("$26.77", "average overdraft fee (Bankrate)", RED), ("Opt out", "debit & ATM overdraft needs your OK", YEL),
         ("$0", "Capital One, Citi, Ally: no overdraft fees", GREEN), ("$16.82", "average NSF fee where still charged", BLUE)],
        "Bankrate (Sept 2025) · Chase $34 terms · NCLC (Jun 2026) · Reg E (2010)", vis_h=400)
def sat():
    return card(T.PALS["yellow"], "PERA TIP · SAT", ["How big should your", "emergency fund be?"], ["emergency fund be?"],
        lambda im, d, P, y0, y1: formula(d, y0, (("₱25,000", "monthly gastos"), ("× 3", "₱75K minimum"), ("× 6", "₱150K safer"), ("₱150K", "6-month goal")),
                                             "3 to 6 months of expenses, kept liquid", "Example: ₱25,000 a month in expenses"),
        [("₱1,000", "start small: auto-save every sahod", GREEN), ("Separate", "its own account, not your spending one", BLUE),
         ("Liquid", "withdraw in a day; MP2 locks for 5 years", RED), ("Refill", "top it back up after you use it", INK)],
        "A Cost Nerd rule of thumb · Pag-IBIG MP2 FAQ · example amounts", vis_h=360)
def v_sun(im, d, P, y0, y1):
    items = (("Turn off debit overdraft", "1 min"), ("Rented 2018–25? Check the claim", "2 min"), ("Set one gift budget total", "1 min"), ("Cancel 1 unused subscription", "1 min"))
    yy = y0 + 5
    for s, t in items:
        d.rounded_rectangle([60, yy, W - 60, yy + 96], 16, fill=TILE, outline=INK, width=4)
        d.rounded_rectangle([82, yy + 22, 134, yy + 74], 10, outline=INK, width=5); d.line([(92, yy + 48), (106, yy + 64), (128, yy + 30)], fill=GREEN, width=9)
        d.text((158, yy + 26), s, font=F(BK, 36), fill=INK); tw = d.textlength(t, font=F(XB, 32)); d.text((W - 86 - tw, yy + 30), t, font=F(XB, 32), fill=RED)
        yy += 110
def sun():
    return card(T.PALS["paper"], "SUNDAY RESET", ["Your December", "money check"], ["money check"], v_sun,
        [("$0", "overdraft fees once it's off", GREEN), ("Jan 29", "RealPage claim deadline, 2027", RED),
         ("1 number", "a total gift budget beats per-gift guesses", YEL), ("Subs", "the ones you forgot still bill you", BLUE)],
        "RealPageRentalSettlement.com · The Cost Nerd weekly checklist", vis_h=450)
IMGS = (("mon-savings-rate", mon), ("tue-atm-two-fees", tue), ("wed-13th-month-split", wed), ("thu-30-percent-rent", thu), ("fri-overdraft-off", fri), ("sat-emergency-fund", sat), ("sun-december-reset", sun))
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for i, (nm, fn) in enumerate(IMGS, 1): fn().convert("RGB").save(f"{out}/w49-img-{i}-{nm}.jpg", quality=93)
    print("ok")
