"""Daily IG image v3: hook headline + one visual + 4 fact tiles (the useful details live IN the image). 1080x1350."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from PIL import Image, ImageDraw
import thumbs as T
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = Image.open(os.path.join(HERE, "..", "..", "..", "assets", "logo-circle.png")).convert("RGBA")
FD = "/usr/share/fonts/opentype/inter/"; SB = FD + "Inter-SemiBold.otf"; XB = FD + "Inter-ExtraBold.otf"; BK = T.BLACK
INK, CREAM, YEL, RED = T.INK, T.CREAM, (247, 196, 49), T.RED
GREEN = (46, 160, 90); BLUE = (52, 110, 220); GREY = (150, 145, 138); TILE = (255, 252, 244)
W, H = 1080, 1350
F = lambda p, s: T.F(p, s)
def ctr(d, x, y, s, f, fill): d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)
def wrap(d, s, f, w):
    out, cur = [], ""
    for t in s.split():
        c = (cur + " " + t).strip()
        if d.textlength(c, font=f) <= w: cur = c
        else: out.append(cur); cur = t
    return out + [cur]
def card(P, tag, head, hl, visual, facts, src, vis_h=430):
    im = T.bg(W, H, P); d = ImageDraw.Draw(im); dark = P["bg"] == (22, 21, 20)
    ft = F(XB, 30); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle([60, 52, 60 + tw + 36, 102], 12, fill=YEL if dark else INK); d.text((78, 59), tag, font=ft, fill=INK if dark else YEL)
    y = 128; fh = F(BK, 78)
    for ln in head: T.txt(im, P, (60, y), ln, fh, hl=(ln in hl), seed=len(ln)); y += 90
    d = ImageDraw.Draw(im); visual(im, d, P, y + 20, y + 20 + vis_h)
    ty = y + 40 + vis_h; tw2 = (W - 120 - 24) // 2; th = min(230, (H - 100 - ty - 20) // 2)
    for i, (big, small, col) in enumerate(facts):
        x = 60 + (i % 2) * (tw2 + 24); yy = ty + (i // 2) * (th + 20)
        d.rounded_rectangle([x, yy, x + tw2, yy + th], 18, fill=TILE, outline=INK, width=4)
        d.rectangle([x + 4, yy + 4, x + 16, yy + th - 4], fill=col)
        d.text((x + 34, yy + 18), big, font=F(BK, 58), fill=INK)
        for j, ln in enumerate(wrap(d, small, F(SB, 31), tw2 - 54)[:3]): d.text((x + 34, yy + 94 + j * 38), ln, font=F(SB, 31), fill=INK)
    d.text((60, H - 62), src, font=F(SB, 22), fill=P["fg"])
    r = 62; lg = LOGO.resize((2 * r, 2 * r)); im.paste(lg, (W - 60 - 2 * r, 40), lg)
    return im

def v_mon(im, d, P, y0, y1):
    pts = ((2000, 100), (2010, 127), (2020, 150), (2026, 196)); x0, x1 = 120, W - 120
    X = lambda yr: x0 + (x1 - x0) * (yr - 2000) / 26; Y = lambda v: y1 - 40 - (y1 - y0 - 110) * (v - 80) / 116
    d.line([(x0, y1 - 40), (x1, y1 - 40)], fill=INK, width=4)
    d.line([(X(a), Y(b)) for a, b in pts], fill=RED, width=12)
    for a, b in pts:
        d.ellipse([X(a) - 16, Y(b) - 16, X(a) + 16, Y(b) + 16], fill=RED, outline=INK, width=4)
        ctr(d, X(a), Y(b) - 74, f"${b}", F(BK, 50), INK); ctr(d, X(a), y1 - 30, str(a), F(XB, 30), INK)
def mon():
    return card(T.PALS["paper"], "MONEY FACT · MON", ["What $100 of stuff", "costs now"], ["costs now"], v_mon,
        [("3.7%", "yearly inflation, latest (Sept 2026)", RED), ("~19 yrs", "for prices to double at 3.7% (rule of 72)", BLUE),
         ("$51", "what $100 cash from 2000 buys today", YEL), ("Beat it", "keep savings where they earn more than inflation", GREEN)],
        "BLS CPI-U: annual averages, Oct 2026 index; inflation Sept 2026")

def v_tue(im, d, P, y0, y1):
    rows = (("Minimum only", 23 * 12, "23 years", RED), ("$200/month", 33, "33 months", YEL), ("$300/month", 20, "20 months", GREEN))
    yy = y0 + 30; mx = 23 * 12
    for lab, m, s, col in rows:
        d.text((60, yy), lab, font=F(XB, 38), fill=CREAM); yy += 50
        w = max(60, int((W - 120) * m / mx)); d.rounded_rectangle([60, yy, 60 + w, yy + 76], 14, fill=col)
        d.text((80 if w > 400 else 60 + w + 20, yy + 10), s, font=F(BK, 50), fill=INK if (w > 400 and col != RED) else CREAM); yy += 100
def tue():
    return card(T.PALS["specs"], "MONEY FACT · TUE", ["$5,000 card debt.", "How long to pay?"], ["How long to pay?"], v_tue,
        [("$7,723", "interest if you pay only the minimum", RED), ("$1,522", "interest at $200 a month", YEL),
         ("$907", "interest at $300 a month", GREEN), ("19.71%", "average US card rate now", BLUE)],
        "At 20% APR · Bankrate (minimum example, avg rate) · $200/$300: our math", vis_h=450)

def v_wed(im, d, P, y0, y1):
    boxes = (("₱20,000", "monthly basic"), ("× 12", "months worked"), ("÷ 12", ""), ("₱20,000", "your 13th month"))
    x = 60; bw = (W - 120 - 3 * 16) // 4; yy = y0 + 30
    for i, (a, b) in enumerate(boxes):
        col = GREEN if i == 3 else TILE
        d.rounded_rectangle([x, yy, x + bw, yy + 190], 18, fill=col, outline=INK, width=4)
        ctr(d, x + bw / 2, yy + 46, a, F(BK, 46), CREAM if i == 3 else INK); ctr(d, x + bw / 2, yy + 120, b, F(SB, 24), CREAM if i == 3 else INK)
        x += bw + 16
    yy += 230; d.text((60, yy), "13th month = total basic salary for the year ÷ 12", font=F(XB, 34), fill=INK)
    d.text((60, yy + 52), "Example: ₱20,000/month all year", font=F(SB, 30), fill=INK)
def wed():
    return card(T.PALS["yellow"], "PERA TIP · WED", ["How much is your", "13th month pay?"], ["13th month pay?"], v_wed,
        [("Dec 24", "deadline for your employer to pay it", RED), ("₱90,000", "tax-free cap, with your other bonuses", GREEN),
         ("1 month", "worked this year? You're covered (rank-and-file)", BLUE), ("Prorated", "if you joined or left mid-year", INK)],
        "PD 851 · DOLE · TRAIN Law (RA 10963), ceiling unchanged as of Oct 2026", vis_h=360)

def tagbox(d, x, y, w, h, top, big, small, win):
    d.rounded_rectangle([x, y, x + w, y + h], 20, fill=TILE, outline=GREEN if win else INK, width=10 if win else 5)
    ctr(d, x + w / 2, y + 22, top, F(XB, 36), INK); ctr(d, x + w / 2, y + 74, big, F(BK, 92), INK)
    d.rectangle([x + 26, y + h - 106, x + w - 26, y + h - 26], fill=YEL if win else (230, 225, 214)); ctr(d, x + w / 2, y + h - 94, small, F(BK, 48), INK)
def v_thu(im, d, P, y0, y1):
    tagbox(d, 60, y0 + 10, 460, 330, "24-PACK", "$12.99", "$0.54/can", False)
    tagbox(d, 560, y0 + 10, 460, 330, "12-PACK", "$5.99", "$0.50/can", True)
    ctr(d, 790, y0 + 352, "✓ CHEAPER PER CAN", F(BK, 40), YEL)
def thu():
    return card(T.PALS["red"], "MONEY FACT · THU", ["Bigger pack,", "worse deal?"], ["worse deal?"], v_thu,
        [("÷", "unit price = price ÷ how many you get", YEL), ("Small print", "it's on the shelf tag, under the price", INK),
         ("Same unit", "compare per oz with per oz, not per pack", BLUE), ("Sales flip it", "check again when one is on sale", GREEN)],
        "Example prices", vis_h=400)

def v_fri(im, d, P, y0, y1):
    steps = (("1", "Add to cart", YEL), ("2", "Close the app. Wait 24 hours.", BLUE), ("3", "Still want it? Buy it.", GREEN))
    yy = y0 + 10
    for i, (n, s, c) in enumerate(steps):
        d.ellipse([60, yy, 170, yy + 110], fill=c); ctr(d, 115, yy + 12, n, F(BK, 74), INK)
        d.text((200, yy + 28), s, font=F(BK, 46), fill=CREAM)
        if i < 2: d.line([(115, yy + 116), (115, yy + 140)], fill=GREY, width=8)
        yy += 145
def fri():
    return card(T.PALS["specs"], "MONEY FACT · FRI", ["The 24-hour rule", "for sale days"], ["The 24-hour rule"], v_fri,
        [("Full price?", "would you buy it without the discount?", RED), ("Price history", "check if the \"sale\" price is new", YEL),
         ("Set a cap", "decide your total before you shop", BLUE), ("1 day", "real deals rarely vanish that fast", GREEN)],
        "A Cost Nerd rule of thumb · Black Friday, 11.11, 12.12", vis_h=430)

def v_sat(im, d, P, y0, y1):
    bot = y1 - 40; hmax = y1 - y0 - 150
    for i, (lab, pct, earn, col) in enumerate((("REGULAR", 6.62, "₱662", BLUE), ("MP2", 7.12, "₱712", RED))):
        x0 = 170 + i * 420; h = int(hmax * pct / 7.12)
        d.rounded_rectangle([x0, bot - h, x0 + 300, bot], 18, fill=col)
        ctr(d, x0 + 150, bot - h - 104, f"{pct}%", F(BK, 62), INK); ctr(d, x0 + 150, bot - h - 40, f"{earn} per ₱10K", F(XB, 30), INK)
        ctr(d, x0 + 150, bot + 8, lab, F(XB, 32), INK)
    d.line([(120, bot), (W - 120, bot)], fill=INK, width=5)
def sat():
    return card(T.PALS["yellow"], "PERA TIP · SAT", ["Pag-IBIG MP2 beat", "regular savings"], ["Pag-IBIG MP2 beat"], v_sat,
        [("₱500", "minimum per deposit, no maximum", GREEN), ("5 years", "maturity per MP2 account", BLUE),
         ("Tax-free", "dividends, unlike bank interest", RED), ("You pick", "yearly payout or compounded", INK)],
        "Pag-IBIG Fund 2025 rates (Feb 27, 2026) · MP2 FAQ")

def v_sun(im, d, P, y0, y1):
    items = (("Bank app → search \"fee\"", "1 min"), ("Cancel 1 unused subscription", "2 min"), ("Auto-move savings on payday", "1 min"), ("List last week's top 3 spends", "1 min"))
    yy = y0 + 5
    for s, t in items:
        d.rounded_rectangle([60, yy, W - 60, yy + 96], 16, fill=TILE, outline=INK, width=4)
        d.rounded_rectangle([82, yy + 22, 134, yy + 74], 10, outline=INK, width=5); d.line([(92, yy + 48), (106, yy + 64), (128, yy + 30)], fill=GREEN, width=9)
        d.text((158, yy + 26), s, font=F(BK, 38), fill=INK); tw = d.textlength(t, font=F(XB, 32)); d.text((W - 86 - tw, yy + 30), t, font=F(XB, 32), fill=RED)
        yy += 110
def sun():
    return card(T.PALS["paper"], "SUNDAY RESET", ["Your 5-minute", "money check"], ["Your 5-minute"], v_sun,
        [("Fees", "bank, wallet and card fees add up fast", RED), ("Subs", "the ones you forgot still bill you", YEL),
         ("Pay you first", "savings move before you can spend them", GREEN), ("Top 3", "know where most of your money went", BLUE)],
        "The Cost Nerd weekly checklist", vis_h=450)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for i, (nm, fn) in enumerate((("mon-inflation", mon), ("tue-minimum-payment", tue), ("wed-13th-month", wed), ("thu-unit-price", thu), ("fri-24-hour-rule", fri), ("sat-mp2", sat), ("sun-reset", sun)), 1):
        fn().convert("RGB").save(f"{out}/ig-image-{i}-{nm}.jpg", quality=93)
    print("ok")
