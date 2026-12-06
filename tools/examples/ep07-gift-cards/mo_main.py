"""Episode 7: Gift Cards - The Billions Nobody Spends. Motion-graphics scene plan (Episode 1-2 house style). Narration: out/thecostnerd-ep07-main-lines.json"""
import os
def art(f, x, y, s, at=0, d=0.15, **kw):
    e = {"t": "art", "f": f, "x": x, "y": y, "s": s, "at": at, "d": d}
    for k in ("anim", "rot", "bob", "out", "od"):
        if k in kw: e[k] = kw.pop(k)
    e["args"] = kw; return e
def pill(txt, x, y, at=0, d=0.15, style="card", size=30, **kw): return dict({"t": "pill", "txt": txt, "x": x, "y": y, "at": at, "d": d, "style": style, "size": size}, **kw)
def text(txt, x, y, at=0, d=0.15, size=40, font="bold", color="white", **kw): return dict({"t": "text", "txt": txt, "x": x, "y": y, "at": at, "d": d, "size": size, "font": font, "color": color}, **kw)
def mono(txt, x, y, at=0, d=0.15, color="grey", size=20, anchor="mm"): return {"t": "text", "txt": txt, "x": x, "y": y, "at": at, "d": d, "size": size, "font": "mono", "color": color, "spaced": True, "anchor": anchor}
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep07-main-lines.json")

CHAPTERS = {1: "$27 billion in a drawer", 11: "The drawer", 21: "Breakage: how forgotten cards become profit", 31: "Why stores love gift cards",
            41: "The rules that protect you", 51: "When the store dies", 61: "Scams and card draining", 71: "Where the money goes",
            81: "The one number", 91: "What to do: 5 moves", 101: "Next: the year-end money audit"}

BR = "Bankrate gift card survey (YouGov, Aug 2024), Sept 23, 2024"
SB = "Starbucks Form 10-K, fiscal year ended Sept 28, 2025"
TG = "Target Form 10-K, fiscal 2025 (Jan 31, 2026)"
MKT = "Research and Markets via GlobeNewswire, Mar 12, 2025 (estimate)"
NRF = "NRF holiday survey, Oct 20, 2026 · NRF, Dec 11, 2025"
VISA = "Vanilla Visa $50 gift box, $5.95 purchase fee (BJ's, Dec 2026)"
REG = "Reg E, 12 CFR 1005.20 (Credit CARD Act of 2009)"
CA = "California SB 22 / Civil Code 1749.5 via Morgan Lewis, Mar 23, 2026"
BK = "CBS (Mar 2025) · 6abc (Jun 2025) · KSL (Apr 2025)"
FTC = "FTC Protecting Older Consumers report, Oct 19, 2026"
FR = "Money Talks News (Dec 2025) · ICSC (Dec 18, 2025)"
INC = "People v. InComm settlement via Top Class Actions, Nov 20, 2026"
ESC = "State unclaimed-property rules vary; many exempt gift cards (Kroll, 2015)"
RESALE = "The Penny Hoarder, gift card resale rates (2026)"

SRT = {
 1: "This is a $50 gift card. There's a good chance you have one like it in a drawer right now. Half spent, or never touched.",
 2: "Add up every card like it, and Americans are sitting on about $27 billion in gift cards, vouchers and store credit they haven't used.",
 3: "Meanwhile, Starbucks is holding about $1.75 billion of its customers' money on cards and in its app. And last year, it counted $222 million of it as pure revenue. Money it expects nobody will ever spend.",
 11: "Let's start with the drawer. In a 2024 Bankrate survey, 43% of American adults said they had at least one gift card, voucher or store credit they hadn't used.",
 12: "The average amount was $244 per person. Three years earlier, it was $116. So the pile more than doubled.",
 13: "Millennials were sitting on the most: $332 on average. And across everyone, that adds up to roughly $27 billion.",
 14: "And it's not just sitting there safely. 34% of people said they'd lost money on a gift card. 20% let one expire. 17% lost the card. 12% had the store close before they used it.",
 24: "Starbucks is the textbook case. At the end of September 2025, it was holding about $1.75 billion in stored value cards and loyalty balances.",
 25: "In its last fiscal year, Starbucks recorded about $222 million of breakage revenue. The year before, about $208 million. That's money people loaded onto cards, and never used.",
 26: "Target was holding about $1.2 billion in gift card balances at the start of 2026. It doesn't publish a breakage number. It just says a small and relatively stable percentage of gift cards will never be redeemed.",
 27: "And until you do spend it, all of that money works for the company. It's cash in hand, with no interest owed to you. A loan from customers, at 0%.",
 31: "So it's no surprise gift cards are everywhere. One industry estimate puts the US gift and incentive card market at about $234 billion a year.",
 32: "And people genuinely want them. This holiday season, the National Retail Federation says 47% of shoppers want gift cards. That's the top item on wish lists.",
 33: "Last year, holiday shoppers were expected to spend about $29 billion on gift cards alone.",
 34: "Then there are the Visa and Mastercard gift cards that work anywhere. Those often come with a fee just to buy them. A $50 card can cost $5.95 extra at the register. That's almost 12% before anyone spends a cent.",
 35: "And watch the bonus cards. Buy a $50 gift card, get a $10 card free. That free card is a promotional card, so the federal 5-year rule we'll get to in a minute doesn't cover it. Read the back: many expire within weeks.",
 36: "So the bonus has a job. It brings you back into the store in January, with a deadline. And if you miss the deadline, the store keeps the $10, and the $50.",
 41: "So what protects you? In the US, there's a federal floor, from the 2009 Credit CARD Act.",
 42: "Store gift cards and general purpose prepaid gift cards can't expire for at least 5 years from the day they were issued, or the last time money was loaded on them.",
 43: "And a card can only charge an inactivity fee after 12 months with no use. One fee a month at most, and it has to be printed on the card. Promotional cards, the free $25 card with a purchase, aren't covered.",
 44: "Some states go further. In California, if a card has less than $15 left, you can ask for it in cash. That threshold went up from $10 in April 2026.",
 45: "And companies do get caught on this. In October 2025, Chipotle agreed to a $246,000 settlement in California over cashing out small gift card balances.",
 52: "In 2025 alone, Joann stopped taking gift cards in February. Forever 21 and Big Lots stopped as they shut down. Rite Aid stopped honoring them in June.",
 62: "Scammers love them, because they're fast and hard to trace. In 2025, people aged 60 and older reported losing $139 million that they paid with gift cards. Up 12% in a year.",
 65: "In Texas, police arrested three men over a card cloning scheme that took an estimated $14 million. 11 states passed new gift card fraud laws in 2025.",
 66: "And in November, San Francisco's city attorney settled with InComm, the company behind Vanilla gift cards, over drained cards. Californians whose cards were drained can claim refunds until February 19, 2027.",
 81: "So here's the number to remember. $244.",
 82: "$244. That's the average unused gift card balance per American adult in Bankrate's survey. For a lot of people, that's a grocery bill, sitting in a drawer.",
 91: "Here's how to get it back. 1. Tonight, empty the drawer. Check every card's balance on the website printed on the card itself, not a search result. Then add the ones you'll use to your phone's wallet or the store's app, so they come with you.",
 92: "2. Spend the small balances first. If you're in California and a card has under $15, ask the cashier for it in cash. Other states have their own rules, so ask.",
 93: "3. Don't want it? Sell it. Gift card exchange sites typically pay around 70 to 90% of the balance. 80 cents on the dollar beats zero.",
 94: "4. When you buy one, take it from behind the counter or buy it online from the brand itself. Check the packaging, keep the receipt, and register the card if you can. And skip the fee-loaded Visa cards. Cash or a direct transfer is the gift that never expires.",
 95: "And 5. Never, ever pay a bill, a fine, or a stranger with a gift card. If anyone asks you to, it's a scam. Report it at ReportFraud.ftc.gov.",
 101: "Next Sunday: the year-end money audit. 10 minutes, before December 31, to find the money your accounts, benefits and subscriptions are about to keep.",
}

def C(to, fmt, x, y, size, sub="", at=0, d=0.05, color=None, subcolor="grey", frm=0):
    e = {"t": "count", "from": frm, "to": to, "fmt": fmt, "x": x, "y": y, "size": size, "at": at, "d": d}
    if sub: e.update(sub=sub, subfont="mono", subsize=24, subcolor=subcolor)
    if color: e["color"] = color
    return e
def BARS(items, vmax, at=0, stagger=0.6, **kw):
    return dict({"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": vmax, "bw": 240, "gap": 160, "at": at, "d": 0.05, "stagger": stagger,
                 "items": [{"label": l, "v": v, "txt": t, "color": c} for l, v, t, c in items]}, **kw)

SCENES = [
 # ---------------- cold open ----------------
 {"ids": [1, 1], "k": ("ONE GIFT CARD", "In a drawer near you"), "els": [
   art("gift_card", 620, 520, 520, d=0.05, anim="drop", amount="$50"),
   art("gift_card", 1380, 540, 380, at=0.6, d=0, anim="pop", amount="$50", bal="$23.40", color=(64, 110, 214, 255)),
 ]},
 {"ids": [2, 2], "k": ("UNUSED", "Gift cards, vouchers, store credit · US adults"), "src": BR, "els": [
   C(27, "${:.0f}B", 960, 430, 300, "SITTING IN DRAWERS", at=0.3),
 ]},
 {"ids": [3, 3], "k": ("STARBUCKS", "Fiscal 2025"), "src": SB, "els": [
   C(1.75, "${:.2f}B", 620, 430, 220, "CUSTOMERS' MONEY IT HOLDS"),
   C(222, "${:.0f}M", 1340, 430, 220, "BOOKED AS REVENUE · NEVER SPENT", at=0.55, color="white", subcolor="red2"),
 ]},
 {"ids": [4, 5], "k": ("TODAY", ""), "els": [
   {"t": "cards", "items": [["01", "How much is\nin our drawers"], ["02", "How stores profit\nfrom forgetting"], ["03", "Two ways a card\nhits $0"]], "x": 960, "y": 480, "w": 340, "h": 320, "fs": 32, "at": 0, "d": 0.05, "stagger": 0.35},
   pill("+ 5 moves to get every dollar back", 960, 860, at=1, d=0.1, style="red", size=34),
 ]},
 {"brand": True, "dur": 2.6, "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
 # ---------------- the drawer ----------------
 {"ids": [11, 11], "k": ("THE DRAWER", "Adults with at least one unused card"), "src": BR, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 18, "gap": 50, "x": 960, "y": 500, "hit": 43, "at": 0, "d": 0.05, "hit_at": 0.5, "fill_dur": 1.0},
   mono("43% OF US ADULTS", 960, 800, at=0, d=0.8, size=24, color="red2"),
 ]},
 {"ids": [12, 13], "k": ("AVERAGE UNUSED", "Per person"), "src": BR, "els": [
   BARS((("2021", 116, "$116", "dim"), ("2022", 175, "$175", "dim"), ("2023", 187, "$187", "dim"), ("2024", 244, "$244", "red")), 260, stagger=0.3, bw=200, gap=80),
   pill("Millennials: $332", 1600, 300, at=1, d=0.2, style="cream", size=30),
 ]},
 {"ids": [14, 14], "k": ("LOST MONEY ON ONE", "34% of people"), "src": BR, "els": [
   {"t": "rows", "x": 560, "y": 280, "w": 800, "title": "HOW", "rows": [["Card expired", "20%"], ["Lost the card", "17%"], ["Store closed", "12%", "redval"]], "at": 0.2, "d": 0.05, "stagger": 0.5},
 ]},
 {"ids": [15, 15], "k": ("WHY", "It doesn't feel like money"), "els": [
   art("gift_card", 960, 520, 480, d=0.05, anim="pop", amount="LATER"),
 ]},
 # ---------------- breakage ----------------
 {"ids": [21, 22], "k": ("ON THE BOOKS", "Unspent card = a debt"), "els": [
   {"t": "days", "items": [["YOU BUY", "CASH IN"], ["UNSPENT", "LIABILITY"], ["YOU SPEND", "REVENUE", "red"]], "x": 960, "y": 460, "w": 320, "h": 180, "at": 0, "d": 0.05, "stagger": 0.6, "fs": 28},
 ]},
 {"ids": [23, 23], "k": ("BREAKAGE", "The share expected never to be spent"), "els": [
   {"t": "stamp", "txt": "BREAKAGE", "x": 960, "y": 460, "size": 120, "rot": -6, "at": 0.6, "d": 0},
   mono("ESTIMATED FROM HISTORY · BOOKED AS REVENUE", 960, 720, at=0.6, d=0.4, size=22, color="red2"),
 ]},
 {"ids": [24, 24], "k": ("STARBUCKS", "Stored value cards + loyalty, Sept 28, 2025"), "src": SB, "els": [
   art("gift_card", 560, 520, 440, d=0.05, anim="drop", amount="$1.75B", label="STORED VALUE", color=(46, 150, 92, 255)),
   C(1.75, "${:.2f}B", 1360, 430, 200, "OWED TO CUSTOMERS", at=0.3),
 ]},
 {"ids": [25, 25], "k": ("STARBUCKS BREAKAGE", "Revenue from cards never used"), "src": SB, "els": [
   BARS((("FY2023", 215.0, "$215M", "dim"), ("FY2024", 207.6, "$208M", "dim"), ("FY2025", 222.4, "$222M", "red")), 240, stagger=0.4),
 ]},
 {"ids": [26, 26], "k": ("TARGET", "Gift card liability, Jan 31, 2026"), "src": TG, "els": [
   C(1.2, "${:.1f}B", 620, 430, 220, "UNSPENT GIFT CARDS"),
   pill("Breakage: \"small and relatively stable\"", 1340, 470, at=0.6, d=0, style="cream", size=30),
 ]},
 {"ids": [27, 27], "k": ("THE FLOAT", "Cash now, no interest owed"), "els": [
   C(0, "{:.0f}%", 960, 430, 300, "A LOAN FROM CUSTOMERS", at=0.5, frm=0),
 ]},
 # ---------------- why stores love them ----------------
 {"ids": [31, 31], "k": ("THE MARKET", "US gift & incentive cards, 2025"), "src": MKT, "els": [
   C(234, "${:.0f}B", 960, 430, 280, "A YEAR · INDUSTRY ESTIMATE"),
 ]},
 {"ids": [32, 33], "k": ("WISH LISTS", "Holiday 2026"), "src": NRF, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 15, "gap": 42, "x": 620, "y": 520, "hit": 47, "at": 0, "d": 0.05, "hit_at": 0.5, "fill_dur": 1.0},
   mono("47% WANT GIFT CARDS · #1 ITEM", 620, 800, at=0, d=0.8, size=20, color="red2"),
   C(29, "${:.0f}B", 1400, 430, 200, "ON GIFT CARDS · HOLIDAY 2025", at=1),
 ]},
 {"ids": [34, 34], "k": ("VISA / MASTERCARD GIFT CARDS", "Fee to buy"), "src": VISA, "els": [
   {"t": "rows", "x": 560, "y": 300, "w": 800, "title": "AT THE REGISTER", "rows": [["Card value", "$50"], ["Purchase fee", "+$5.95", "redval"]], "total": ["FEE AS %", "11.9%"], "at": 0, "d": 0.05, "stagger": 0.5},
 ]},
 {"ids": [35, 36], "k": ("THE BONUS CARD", "Promotional: not covered by the 5-year rule"), "src": REG, "ex": True, "els": [
   art("gift_card", 560, 520, 420, d=0.05, anim="drop", amount="$50"),
   art("gift_card", 1340, 520, 360, at=0.3, d=0, anim="pop", amount="$10", label="BONUS", color=(247, 196, 49, 255)),
   {"t": "stamp", "txt": "EXPIRES JAN", "x": 1340, "y": 820, "size": 60, "rot": -6, "at": 0.8, "d": 0},
 ]},
 # ---------------- the rules ----------------
 {"ids": [41, 42], "k": ("CREDIT CARD ACT, 2009", "Federal floor for gift cards"), "src": REG, "els": [
   art("calendar", 560, 520, 420, d=0.05, anim="drop", top="EXPIRES", big="5 YRS"),
   pill("From issue or last load", 1340, 470, at=1, d=0, style="cream", size=34),
 ]},
 {"ids": [43, 43], "k": ("INACTIVITY FEES", "Only if all of these"), "src": REG, "els": [
   {"t": "check", "x": 360, "y": 260, "w": 1200, "title": "A FEE IS ALLOWED ONLY", "items": [["v", "After 12 months with no use"], ["v", "One per month, max"], ["v", "Printed on the card"]], "at": 0, "d": 0.05, "stagger": 0.5},
 ]},
 {"ids": [44, 44], "k": ("CALIFORNIA", "Cash back on small balances"), "src": CA, "els": [
   BARS((("BEFORE", 10, "UNDER $10", "dim"), ("SINCE APR 2026", 15, "UNDER $15", "red")), 17),
 ]},
 {"ids": [45, 45], "k": ("OCTOBER 2025", "Chipotle, California"), "src": CA, "els": [
   art("gavel", 520, 520, 420, d=0.05, anim="drop"),
   C(246, "${:.0f}K", 1340, 430, 220, "SETTLEMENT", at=0.4),
 ]},
 # ---------------- when the store dies ----------------
 {"ids": [51, 52], "k": ("WAY 1 TO $0", "The store closes"), "src": BK, "els": [
   {"t": "days", "items": [["JOANN", "FEB 2025"], ["FOREVER 21", "2025"], ["BIG LOTS", "2025"], ["RITE AID", "JUN 2025", "red"]], "x": 960, "y": 460, "w": 300, "h": 180, "at": 0.5, "d": 0.05, "stagger": 0.4, "fs": 26},
 ]},
 {"ids": [53, 54], "k": ("BANKRUPTCY", "Who gets paid first"), "src": "KSL, Apr 25, 2025", "els": [
   {"t": "rows", "x": 560, "y": 280, "w": 800, "title": "THE LINE", "rows": [["Secured lenders", "1st"], ["Suppliers", "later"], ["Gift card holders", "last", "redval"]], "at": 0, "d": 0.05, "stagger": 0.5},
 ]},
 # ---------------- scams ----------------
 {"ids": [61, 62], "k": ("WAY 2 TO $0", "Fraud · ages 60+, paid by gift card, 2025"), "src": FTC, "els": [
   C(139, "${:.0f}M", 620, 430, 240, "REPORTED LOSSES", at=0.4),
   C(12, "+{:.0f}%", 1340, 430, 200, "IN ONE YEAR", at=0.8, color="white"),
 ]},
 {"ids": [63, 63], "k": ("THE SCRIPT", "\"Buy cards, read me the numbers\""), "src": FTC, "els": [
   {"t": "check", "x": 360, "y": 260, "w": 1200, "title": "NEVER ASKS FOR GIFT CARDS", "items": [["x", "The government"], ["x", "Tech support"], ["x", "Your bank"]], "at": 0.3, "d": 0.05, "stagger": 0.4},
 ]},
 {"ids": [64, 64], "k": ("CARD DRAINING", "Tampered on the rack"), "ex": True, "els": [
   {"t": "days", "items": [["COPY NUMBER", "ON RACK"], ["YOU LOAD", "$100"], ["THEY SPEND", "$0 LEFT", "red"]], "x": 960, "y": 460, "w": 320, "h": 180, "at": 0, "d": 0.05, "stagger": 0.6, "fs": 28},
 ]},
 {"ids": [65, 65], "k": ("TEXAS", "Card cloning scheme"), "src": FR, "els": [
   C(14, "${:.0f}M", 620, 430, 240, "ESTIMATED STOLEN"),
   C(11, "{:.0f}", 1340, 430, 220, "STATES PASSED FRAUD LAWS · 2025", at=0.6, color="white"),
 ]},
 {"ids": [66, 66], "k": ("NOVEMBER 2026", "San Francisco v. InComm (Vanilla)"), "src": INC, "els": [
   art("calendar", 560, 520, 420, d=0.05, anim="drop", top="CLAIM BY", big="FEB 19"),
   pill("California residents · drained Vanilla cards", 1340, 470, at=0.6, d=0, style="cream", size=28),
 ]},
 # ---------------- where the money goes ----------------
 {"ids": [71, 73], "k": ("WHERE IT GOES", "Unspent balances"), "src": ESC, "els": [
   {"t": "cards", "items": [["01", "Mostly: the\ncompany"], ["02", "Sometimes:\nthe state"], ["03", "Rarely:\nback to you"]], "x": 960, "y": 480, "w": 360, "h": 300, "fs": 32, "at": 0, "d": 0.05, "stagger": 0.6, "hl": 2, "hl_t": 2},
 ]},
 # ---------------- one number ----------------
 {"ids": [81, 81], "k": ("THE ONE NUMBER", ""), "src": BR, "els": [C(244, "${:.0f}", 960, 470, 340, at=0.3, d=0)]},
 {"ids": [82, 82], "k": ("THE ONE NUMBER", "Average unused balance per adult"), "src": BR, "els": [
   C(244, "${:.0f}", 960, 380, 280, frm=244),
   pill("A grocery bill, in a drawer", 960, 760, at=0.6, d=0, style="red", size=40),
 ]},
 # ---------------- what to do ----------------
 {"ids": [91, 91], "k": ("MOVE 1 OF 5", "Empty the drawer tonight"), "els": [
   art("phone", 520, 520, 460, d=0.05, anim="pop", screen="BALANCE?", sub="SITE ON CARD"),
   {"t": "check", "x": 960, "y": 300, "w": 800, "title": "DO", "items": [["v", "Check on the card's own site"], ["v", "Add to wallet / store app"]], "at": 0.3, "d": 0, "stagger": 0.4},
 ]},
 {"ids": [92, 92], "k": ("MOVE 2 OF 5", "Small balances first"), "src": CA, "els": [
   C(15, "UNDER ${:.0f}", 960, 430, 220, "CALIFORNIA: ASK FOR CASH"),
 ]},
 {"ids": [93, 93], "k": ("MOVE 3 OF 5", "Sell what you won't use"), "src": RESALE, "els": [
   BARS((("UNUSED", 0, "$0", "dim"), ("SOLD", 80, "~$80", "red")), 100),
   mono("PER $100 CARD · TYPICAL 70–90%", 960, 960, at=0.6, d=0.2, size=20),
 ]},
 {"ids": [94, 94], "k": ("MOVE 4 OF 5", "Buy it safely"), "src": VISA, "els": [
   {"t": "check", "x": 360, "y": 240, "w": 1200, "title": "WHEN YOU BUY", "items": [["v", "Behind the counter or the brand's own site"], ["v", "Check packaging · keep receipt"], ["x", "Fee-loaded Visa cards"]], "at": 0, "d": 0.05, "stagger": 0.5},
 ]},
 {"ids": [95, 95], "k": ("MOVE 5 OF 5", "Gift cards are never a payment"), "src": FTC, "els": [
   {"t": "stamp", "txt": "SCAM", "x": 620, "y": 470, "size": 140, "rot": -8, "at": 0, "d": 0.05},
   pill("ReportFraud.ftc.gov", 1340, 470, at=0.6, d=0, style="cream", size=40),
 ]},
 # ---------------- next ----------------
 {"ids": [101, 101], "k": ("NEXT SUNDAY", "Episode 8"), "els": [
   {"t": "title", "txt": "The year-end money audit", "y": 380, "size": 84, "at": 0.2, "d": 0, "sub": "10 minutes before Dec 31", "sub_t": 0.8},
   art("calendar", 960, 780, 300, at=0.5, d=0, anim="drop", top="BEFORE DEC", big="31"),
 ]},
 {"ids": [102, 102], "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
]

END = {"hold": 14, "els": [
  {"t": "logo", "x": 190, "y": 250, "r": 80, "at": 0, "d": 0.1},
  mono("WATCH NEXT", 110, 760, at=0, d=0.5, color="red2", size=22, anchor="lm"),
  text("The fees hiding in\nyour bank account", 110, 800, at=0, d=0.6, size=46, font="xb", anchor="la", align="left"),
  {"t": "box", "x0": 1040, "y0": 180, "x1": 1820, "y1": 620, "at": 0, "d": 0.3},
  {"t": "box", "x0": 1040, "y0": 680, "x1": 1820, "y1": 960, "at": 0, "d": 0.4},
]}
