"""Episode 8: The Year-End Money Audit. Motion-graphics scene plan (Episode 1-2 house style). Narration: out/thecostnerd-ep08-main-lines.json"""
import os
def art(f, x, y, s, at=0, d=0.15, **kw):
    e = {"t": "art", "f": f, "x": x, "y": y, "s": s, "at": at, "d": d}
    for k in ("anim", "rot", "bob", "out", "od"):
        if k in kw: e[k] = kw.pop(k)
    e["args"] = kw; return e
def pill(txt, x, y, at=0, d=0.15, style="card", size=30, **kw): return dict({"t": "pill", "txt": txt, "x": x, "y": y, "at": at, "d": d, "style": style, "size": size}, **kw)
def text(txt, x, y, at=0, d=0.15, size=40, font="bold", color="white", **kw): return dict({"t": "text", "txt": txt, "x": x, "y": y, "at": at, "d": d, "size": size, "font": font, "color": color}, **kw)
def mono(txt, x, y, at=0, d=0.15, color="grey", size=20, anchor="mm"): return {"t": "text", "txt": txt, "x": x, "y": y, "at": at, "d": d, "size": size, "font": "mono", "color": color, "spaced": True, "anchor": anchor}
def C(to, fmt, x, y, size, sub="", at=0, d=0.05, color=None, subcolor="grey", frm=0):
    e = {"t": "count", "from": frm, "to": to, "fmt": fmt, "x": x, "y": y, "size": size, "at": at, "d": d}
    if sub: e.update(sub=sub, subfont="mono", subsize=24, subcolor=subcolor)
    if color: e["color"] = color
    return e
def BARS(items, vmax, at=0, stagger=0.6, **kw):
    return dict({"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": vmax, "bw": 240, "gap": 160, "at": at, "d": 0.05, "stagger": stagger,
                 "items": [{"label": l, "v": v, "txt": t, "color": c} for l, v, t, c in items]}, **kw)
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep08-main-lines.json")

CHAPTERS = {1: "Dec 31: the money that disappears", 11: "Check 1: the FSA cliff", 21: "Check 2: your last paycheck", 31: "Check 3: the new donation break",
            41: "Check 4: investments and RMDs", 51: "Check 5: subscriptions", 61: "Check 6: the gift card drawer", 71: "Check 7: holiday debt",
            81: "Checks 8-10: money that's already yours", 91: "The one number", 101: "What to do: the 10-minute audit", 111: "Next: how gyms profit"}

FSA = "IRS Rev. Proc. 2025-32 via Mercer (Oct 13, 2025) · IRS IR-2019-184"
EBRI = "EBRI FSA study (Oct 15, 2026) via PSCA, Oct 22, 2026 · 3.3M+ accounts"
K401 = "IRS IR-2025-111 (Nov 13, 2025) · IR-2026-136 / Notice 2026-66 (Nov 12, 2026)"
HSA = "IRS IR-2025-111 · Rev. Proc. 2025-19 via Journal of Accountancy (May 2025)"
OBBB = "One Big Beautiful Bill Act (Jul 4, 2025) via Fidelity Charitable · Thomson Reuters (Nov 2025)"
TLH = "IRS Topic 409 (reviewed Nov 2026) · IRS Pub 590-B"
SUBS = "C+R Research survey (Apr–May 2022) · CNET survey via WFSB (Jul 16, 2026)"
CTC = "8th Circuit (Jul 2025) · FTC ANPRM (Mar 2026) via Jones Day (May 2026)"
BR = "Bankrate gift card survey (Aug 2024), Sept 23, 2024"
LT = "LendingTree holiday debt survey (Dec 10–15, 2025), Dec 22, 2025"
G19 = "Federal Reserve G.19, Q3 2026 (Dec 7, 2026)"
NAUPA = "NAUPA via Fox5 NY (Mar 13, 2026) · unclaimed.org"
FTCCR = "FTC consumer alert (Oct 13, 2023): free weekly credit reports"

SRT = {
 2: "Last year, about 40% of people with a health FSA lost money that way. The average loss was $404. Money they put aside themselves, from their own paychecks.",
 11: "Check one: your flexible spending account. If your job offers a health FSA, you put money in before tax, and you spend it on medical costs. For 2026, you could put in up to $3,400.",
 13: "Your employer can soften that in one of two ways, but never both. A carryover, where up to $680 rolls into 2027. Or a grace period of two and a half months, into mid-March. Or it can offer neither.",
 14: "And people do lose it. A study of more than 3 million accounts by the Employee Benefit Research Institute found about 40% of FSA holders forfeited money in 2024. On average, $404 each.",
 16: "Why does this keep happening? Because the money doesn't feel urgent until it's gone. The account sits in a benefits portal most people open once a year, and nobody sends a text that says: $404 of yours expires Thursday.",
 17: "The good news: people are getting better at this. 44% forfeited in 2019. 40% in 2024. You can be in the 60% who don't lose a cent.",
 21: "Check two: your retirement plan. For 2026, you can put up to $24,500 into a 401(k). $8,000 more if you're 50 or older. And if you're 60 to 63, a bigger catch-up, $11,250.",
 24: "And for 2027, the limit goes up to $25,500. So update the percentage now, while you're thinking about it.",
 25: "Now, some good news. Not everything ends on the 31st. You can still fund an IRA for 2026 until April 15, 2027, up to $7,500. Same deadline for a health savings account. So those can wait. The paycheck ones can't.",
 32: "Under the tax law passed in July 2025, even if you take the standard deduction, you can deduct cash gifts to qualifying charities. Up to $1,000 if you're single, $2,000 if you're married filing jointly.",
 42: "Losses first cancel out your gains. Then up to $3,000 a year can come off your regular income, and anything left carries forward to future years. The trade has to happen by December 31.",
 43: "And if you or a parent is 73 or older, check the required minimum distribution from retirement accounts. Miss it, and the penalty is 25% of what you should have taken. 10%, if you fix it quickly. This is the one to ask a tax pro about.",
 52: "In a 2022 survey, people guessed they spent $86 a month on subscriptions. When they listed them out, it was $219. That's a gap of over $130 a month.",
 53: "And 42% had forgotten about a subscription they were still paying for. A newer survey this year put the average at about $111 a month, with roughly $250 a year going to things people don't even use.",
 61: "Check six: the drawer. As we covered last week, the average American adult has about $244 in unused gift cards and store credit.",
 71: "Check seven: the holiday bill. In LendingTree's last survey, 37% of holiday shoppers took on debt. The average was $1,223.",
 72: "Credit cards that charge interest now average about 22% a year, according to the Federal Reserve.",
 73: "So we ran the numbers. $1,223 at that rate, paying only a typical minimum, takes about 91 months to clear. And costs about $1,200 in interest. The gifts cost twice.",
 74: "Pay $100 a month instead, and it's gone in 15 months, with about $178 of interest. So pick a fixed payment now, and set it to automatic before the first bill even arrives.",
 75: "And if you have savings earning 4% while a card charges 22, paying down the card is like a guaranteed 22% return. Few investments reliably beat that.",
 81: "Check eight: money that's already yours. Every state holds unclaimed property. Old paychecks, deposits, refunds, forgotten accounts. States returned about $4.5 billion to owners in a single year.",
 82: "Search for free at MissingMoney.com, and the site for every state you've lived in. Try old addresses and your maiden name. And never pay a finder fee. Claiming is free.",
 83: "Check nine: your credit reports. You can now get them free every week from all three bureaus at AnnualCreditReport.com. Look for accounts you don't recognize, and dispute mistakes.",
 91: "So here's the number to remember. $404.",
 92: "$404. That's the average amount an FSA holder forfeited last year. Not spent on something they didn't need. Just gone, because a deadline passed. Every check on this list is about not letting that happen to you.",
 102: "Two: ask payroll about one last 401(k) contribution, and set next year's percentage for the new $25,500 limit.",
 103: "Three: if you give to charity, give cash to a public charity by December 31, and keep the receipt. Even without itemizing, that's up to $1,000, or $2,000 for couples.",
 105: "And five: set a fixed automatic payment on any holiday debt, then search MissingMoney.com. Ten minutes, maybe a few hundred dollars.",
}

SCENES = [
 # ---------------- cold open ----------------
 {"ids": [1, 1], "k": ("THURSDAY, DECEMBER 31", "Plan-year deadlines"), "els": [
   art("calendar", 620, 540, 520, d=0.05, anim="drop", top="DECEMBER", big="31"),
   art("money_stack", 1360, 560, 380, at=0.6, d=0, anim="pop", label="$404", out=0.98, od=0.3),
 ]},
 {"ids": [2, 2], "k": ("HEALTH FSA", "Holders who forfeited money, 2024"), "src": EBRI, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 16, "gap": 44, "x": 620, "y": 520, "hit": 40, "at": 0, "d": 0.05, "hit_at": 0.1, "fill_dur": 0.9},
   C(404, "${:.0f}", 1360, 440, 240, "AVERAGE LOST · OWN PAYCHECK MONEY", at=0.4),
 ]},
 {"ids": [3, 3], "k": ("THE LEAKS", "This week"), "els": [
   {"t": "cards", "items": [["01", "FSA\nrollover cap"], ["02", "Last\npaycheck"], ["03", "New donation\nbreak"], ["04", "Debt that\ncosts twice"]], "x": 960, "y": 500, "w": 330, "h": 300, "fs": 28, "at": 0, "d": 0.05, "stagger": 0.45},
 ]},
 {"ids": [4, 4], "k": ("TODAY", "10 checks · about 10 minutes"), "els": [
   art("checklist", 960, 520, 520, d=0.05, anim="pop", rows=("FSA", "401(K)", "DONATIONS"), title="YEAR-END AUDIT"),
   pill("In order of what expires first", 960, 900, at=0.6, d=0, style="red", size=34),
 ]},
 {"brand": True, "dur": 2.6, "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
 # ---------------- FSA ----------------
 {"ids": [11, 11], "k": ("CHECK 1 OF 10", "Health flexible spending account"), "src": FSA, "els": [
   C(3400, "${:,.0f}", 960, 430, 260, "2026 CONTRIBUTION LIMIT · PRE-TAX"),
 ]},
 {"ids": [12, 12], "k": ("USE IT OR LOSE IT", "End of the plan year"), "src": FSA, "els": [
   {"t": "days", "items": [["JAN", "PUT IN"], ["ALL YEAR", "SPEND"], ["DEC 31", "LEFTOVER?", "red"]], "x": 960, "y": 460, "w": 320, "h": 180, "at": 0, "d": 0.05, "stagger": 0.5, "fs": 30},
   {"t": "stamp", "txt": "FORFEITED", "x": 960, "y": 780, "size": 100, "rot": -6, "at": 0.7, "d": 0},
 ]},
 {"ids": [13, 13], "k": ("YOUR PLAN PICKS ONE", "Never both"), "src": FSA, "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "OPTIONS", "rows": [["Carryover into 2027", "≤ $680"], ["Grace period", "to mid-March"], ["Neither", "$0", "redval"]], "at": 0.1, "d": 0.05, "stagger": 0.55},
 ]},
 {"ids": [14, 14], "k": ("WHO LOSES IT", "FSA holders, 2024"), "src": EBRI, "els": [
   BARS((("FORFEITED", 40, "40%", "red"), ("KEPT IT ALL", 60, "60%", "dim")), 70, stagger=0.4),
   pill("Average lost: $404", 1600, 300, at=0.8, d=0, style="cream", size=32),
 ]},
 {"ids": [15, 15], "k": ("SPEND IT", "Usually eligible"), "els": [
   {"t": "check", "x": 560, "y": 220, "w": 800, "title": "BEFORE THE DEADLINE", "items": [["v", "Glasses & contacts"], ["v", "Prescriptions"], ["v", "First-aid kit · sunscreen"], ["v", "Check your plan's list"]], "at": 0, "d": 0.05, "stagger": 0.4},
 ]},
 {"ids": [16, 16], "k": ("WHY IT HAPPENS", "Out of sight"), "els": [
   art("phone", 960, 520, 460, d=0.05, anim="pop", screen="$404", sub="EXPIRES THU"),
   mono("NOBODY SENDS THIS TEXT", 960, 900, at=0.6, d=0.2, size=24, color="red2"),
 ]},
 {"ids": [17, 17], "k": ("FORFEIT RATE", "Getting better"), "src": EBRI, "els": [
   BARS((("2019", 44, "44%", "dim"), ("2024", 40, "40%", "red")), 50, stagger=0.5),
 ]},
 # ---------------- 401(k) ----------------
 {"ids": [21, 21], "k": ("CHECK 2 OF 10", "401(k) limits, 2026"), "src": K401, "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "2026", "rows": [["Employee limit", "$24,500"], ["Catch-up, 50+", "+$8,000"], ["Ages 60–63", "+$11,250", "redval"]], "at": 0, "d": 0.05, "stagger": 0.6},
 ]},
 {"ids": [22, 22], "k": ("THE REAL DEADLINE", "Not Dec 31"), "els": [
   {"t": "days", "items": [["DEC 18", "PAYDAY"], ["DEC 31", "TOO LATE", "red"]], "x": 960, "y": 470, "w": 360, "h": 200, "at": 0, "d": 0.05, "stagger": 0.6, "fs": 34},
   mono("YOUR LAST PAYROLL OF THE YEAR · EXAMPLE DATES", 960, 720, at=0.6, d=0.2, size=22, color="red2"),
 ]},
 {"ids": [23, 23], "k": ("THE MATCH", "Free money"), "els": [
   art("money_stack", 960, 520, 460, d=0.05, anim="drop", label="MATCH"),
   pill("Ask HR: raise it for the last paycheck", 960, 900, at=0.5, d=0, style="red", size=34),
 ]},
 {"ids": [24, 24], "k": ("2027 LIMIT", "Employee deferral"), "src": K401, "els": [
   BARS((("2026", 24500, "$24.5K", "dim"), ("2027", 25500, "$25.5K", "red")), 27000, stagger=0.5),
 ]},
 {"ids": [25, 25], "k": ("CAN WAIT", "Deadline Apr 15, 2027"), "src": HSA, "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "FOR TAX YEAR 2026", "rows": [["IRA", "$7,500"], ["HSA, self-only", "$4,400"], ["HSA, family", "$8,750"]], "at": 0.1, "d": 0.05, "stagger": 0.5},
   pill("Until April 15, 2027", 960, 860, at=0.6, d=0, style="cream", size=34),
 ]},
 # ---------------- donations ----------------
 {"ids": [31, 31], "k": ("CHECK 3 OF 10", "New for tax year 2026"), "src": OBBB, "els": [
   {"t": "title", "txt": "A donation break", "y": 420, "size": 92, "at": 0, "d": 0.05, "sub": "for people who don't itemize", "sub_t": 0.5},
 ]},
 {"ids": [32, 32], "k": ("STANDARD DEDUCTION? STILL COUNTS", "Cash to qualifying charities"), "src": OBBB, "els": [
   C(1000, "${:,.0f}", 560, 440, 180, "SINGLE"),
   C(2000, "${:,.0f}", 1380, 440, 180, "MARRIED FILING JOINTLY", at=0.6, color="white", subcolor="red2"),
 ]},
 {"ids": [33, 33], "k": ("BEFORE vs NOW", "Who gets a tax break for giving"), "src": OBBB, "els": [
   {"t": "rows", "x": 520, "y": 280, "w": 880, "title": "", "rows": [["Before: itemizers only", "most got $0"], ["2026: non-itemizers too", "≤ $1K / $2K", "redval"]], "at": 0, "d": 0.05, "stagger": 0.7},
   art("calendar", 1640, 780, 240, at=0.7, d=0, anim="drop", top="GIVE BY DEC", big="31"),
 ]},
 {"ids": [34, 34], "k": ("THE CATCHES", "Read before you give"), "src": OBBB, "els": [
   {"t": "check", "x": 560, "y": 200, "w": 800, "title": "COUNTS?", "items": [["v", "Cash to a public charity"], ["x", "Donor-advised fund"], ["x", "Old clothes"], ["v", "Keep the receipt"]], "at": 0, "d": 0.05, "stagger": 0.45},
   pill("Itemizers: new 0.5% of AGI floor", 960, 900, at=0.9, d=0, style="red", size=30),
 ]},
 # ---------------- investments ----------------
 {"ids": [41, 41], "k": ("CHECK 4 OF 10", "Taxable investments"), "src": TLH, "els": [
   art("stamp", 960, 500, 520, d=0.05, anim="pop", txt="LOSS"),
   mono("WORTH LESS THAN YOU PAID? · GENERAL INFO, NOT ADVICE", 960, 900, at=0.4, d=0.2, size=22),
 ]},
 {"ids": [42, 42], "k": ("TAX-LOSS HARVESTING", "Trade by Dec 31"), "src": TLH, "els": [
   {"t": "days", "items": [["STEP 1", "OFFSET GAINS"], ["STEP 2", "≤ $3,000", "red"], ["STEP 3", "CARRY FORWARD"]], "x": 960, "y": 470, "w": 380, "h": 200, "at": 0, "d": 0.05, "stagger": 0.6, "fs": 30},
 ]},
 {"ids": [43, 43], "k": ("AGE 73+", "Required minimum distribution"), "src": TLH, "els": [
   C(25, "{:.0f}%", 620, 440, 260, "PENALTY IF MISSED"),
   C(10, "{:.0f}%", 1340, 440, 220, "IF FIXED QUICKLY", at=0.55, color="white", subcolor="grey"),
 ]},
 # ---------------- subscriptions ----------------
 {"ids": [51, 51], "k": ("CHECK 5 OF 10", "No deadline. That's the problem."), "els": [
   art("phone", 960, 520, 460, d=0.05, anim="pop", screen="RENEWS", sub="EVERY MONTH"),
 ]},
 {"ids": [52, 52], "k": ("GUESS vs REALITY", "Monthly subscriptions, 2022 survey"), "src": SUBS, "els": [
   BARS((("GUESSED", 86, "$86", "dim"), ("ACTUAL", 219, "$219", "red")), 240, stagger=0.7),
 ]},
 {"ids": [53, 53], "k": ("FORGOTTEN", "Still paying"), "src": SUBS, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 16, "gap": 44, "x": 620, "y": 520, "hit": 42, "at": 0, "d": 0.05, "hit_at": 0.1, "fill_dur": 0.9},
   C(252, "${:.0f}", 1360, 440, 220, "A YEAR ON UNUSED SUBS (2026)", at=0.55),
 ]},
 {"ids": [54, 54], "k": ("CLICK TO CANCEL", "FTC rule"), "src": CTC, "els": [
   {"t": "stamp", "txt": "VACATED", "x": 760, "y": 480, "size": 120, "rot": -8, "at": 0.15, "d": 0},
   pill("Jul 2025 · new rule not out yet", 1400, 480, at=0.6, d=0, style="cream", size=30),
 ]},
 {"ids": [55, 55], "k": ("THE 5-MINUTE FIX", "Tonight"), "els": [
   {"t": "check", "x": 560, "y": 220, "w": 800, "title": "SUBSCRIPTION SWEEP", "items": [["v", "Search statements for repeats"], ["v", "Phone: Settings → Subscriptions"], ["x", "Didn't use it this month? Cancel"]], "at": 0, "d": 0.05, "stagger": 0.5},
 ]},
 # ---------------- gift cards ----------------
 {"ids": [61, 62], "k": ("CHECK 6 OF 10", "From last week's episode"), "src": BR, "els": [
   art("gift_card", 620, 520, 440, d=0.05, anim="drop", amount="$244", color=(46, 150, 92, 255)),
   {"t": "check", "x": 1060, "y": 300, "w": 720, "title": "BEFORE YOU FORGET", "items": [["v", "Gift cards"], ["v", "Airline credits"], ["v", "Expiring points"]], "at": 1, "d": 0.05, "stagger": 0.4},
 ]},
 # ---------------- holiday debt ----------------
 {"ids": [71, 71], "k": ("CHECK 7 OF 10", "Holiday debt, 2025"), "src": LT, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 16, "gap": 44, "x": 620, "y": 520, "hit": 37, "at": 0, "d": 0.05, "hit_at": 0.2, "fill_dur": 0.9},
   C(1223, "${:,.0f}", 1360, 440, 220, "AVERAGE HOLIDAY DEBT", at=0.55),
 ]},
 {"ids": [72, 72], "k": ("CARD APR", "Accounts charged interest"), "src": G19, "els": [
   C(22.36, "{:.2f}%", 960, 430, 280, "FEDERAL RESERVE, Q3 2026"),
 ]},
 {"ids": [73, 74], "k": ("$1,223 AT 22.36%", "Interest paid · our math"), "src": "Our math: minimum = 1% + interest, $25 floor", "els": [
   BARS((("$100/MONTH", 178, "$178", "dim"), ("MINIMUM ONLY", 1203, "$1,203", "red")), 1300, stagger=0.8),
   pill("91 months vs 15", 1600, 300, at=0.6, d=0, style="cream", size=32),
 ]},
 {"ids": [75, 75], "k": ("PAY THE CARD FIRST", "A guaranteed return"), "els": [
   BARS((("SAVINGS", 4, "4%", "dim"), ("CARD", 22, "22%", "red")), 25, stagger=0.6),
 ]},
 # ---------------- free money checks ----------------
 {"ids": [81, 82], "k": ("CHECK 8 OF 10", "Unclaimed property"), "src": NAUPA, "els": [
   C(4.49, "${:.2f}B", 620, 430, 220, "RETURNED BY STATES · FY2024"),
   {"t": "check", "x": 1080, "y": 280, "w": 700, "title": "MISSINGMONEY.COM", "items": [["v", "Every state you lived in"], ["v", "Old names, old addresses"], ["x", "Never pay a finder fee"]], "at": 1, "d": 0.05, "stagger": 0.4},
 ]},
 {"ids": [83, 83], "k": ("CHECK 9 OF 10", "Free, every week"), "src": FTCCR, "els": [
   art("magnifier", 760, 520, 420, d=0.05, anim="pop", txt="REPORT"),
   pill("AnnualCreditReport.com", 1360, 520, at=0.5, d=0, style="cream", size=38),
 ]},
 {"ids": [84, 84], "k": ("CHECK 10 OF 10", "Return deadlines"), "els": [
   art("receipt", 960, 520, 460, d=0.05, anim="drop", rows=(("Gift", "$60"), ("Return by", "JAN")), total=("KEEP", "RECEIPT"), title="HOLIDAY"),
 ]},
 # ---------------- one number ----------------
 {"ids": [91, 92], "k": ("THE ONE NUMBER", "Average FSA forfeit, 2024"), "src": EBRI, "els": [
   C(404, "${:.0f}", 960, 420, 320, "GONE BECAUSE A DEADLINE PASSED", at=0.1),
 ]},
 # ---------------- what to do ----------------
 {"ids": [101, 101], "k": ("MOVE 1 OF 5", "Before Thursday"), "src": FSA, "els": [
   art("phone", 960, 520, 460, d=0.05, anim="pop", screen="FSA", sub="CHECK RULE")]},
 {"ids": [102, 102], "k": ("MOVE 2 OF 5", "Payroll"), "src": K401, "els": [
   C(25500, "${:,.0f}", 960, 430, 240, "SET YOUR 2027 PERCENTAGE")]},
 {"ids": [103, 103], "k": ("MOVE 3 OF 5", "Give by Dec 31"), "src": OBBB, "els": [
   {"t": "rows", "x": 520, "y": 300, "w": 880, "title": "NON-ITEMIZERS, 2026", "rows": [["Single", "$1,000"], ["Married filing jointly", "$2,000"]], "at": 0, "d": 0.05, "stagger": 0.5}]},
 {"ids": [104, 104], "k": ("MOVE 4 OF 5", "Tonight"), "els": [
   art("phone", 620, 520, 420, d=0.05, anim="pop", screen="CANCEL", sub="1 SUB"),
   art("gift_card", 1340, 520, 380, at=0.5, d=0, anim="drop", amount="$244", label="TO WALLET")]},
 {"ids": [105, 105], "k": ("MOVE 5 OF 5", "Automate it"), "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "10 MINUTES", "items": [["v", "Fixed auto-payment on card debt"], ["v", "MissingMoney.com search"]], "at": 0, "d": 0.05, "stagger": 0.6}]},
 # ---------------- next ----------------
 {"ids": [111, 111], "k": ("NEXT SUNDAY", "Episode 9"), "els": [
   {"t": "title", "txt": "How gyms profit", "y": 380, "size": 92, "at": 0.2, "d": 0, "sub": "from members who never show up", "sub_t": 0.8},
   art("member_card", 960, 780, 300, at=0.5, d=0, anim="drop")]},
 {"ids": [112, 112], "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
]

END = {"hold": 14, "els": [
  {"t": "logo", "x": 190, "y": 250, "r": 80, "at": 0, "d": 0.1},
  mono("WATCH NEXT", 110, 760, at=0, d=0.5, color="red2", size=22, anchor="lm"),
  text("$27 billion in gift\ncards nobody spent", 110, 800, at=0, d=0.6, size=46, font="xb", anchor="la", align="left"),
  {"t": "box", "x0": 1040, "y0": 180, "x1": 1820, "y1": 620, "at": 0, "d": 0.3},
  {"t": "box", "x0": 1040, "y0": 680, "x1": 1820, "y1": 960, "at": 0, "d": 0.4},
]}
