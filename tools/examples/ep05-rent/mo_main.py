"""Episode 5: Why Is Rent So Expensive? - motion-graphics scene plan (Episode 1-2 house style). Narration: out/thecostnerd-ep05-main-lines.json"""
import os
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep05-main-lines.json")

CHAPTERS = {1: "The $1,600 renewal notice", 11: "How bad is it?", 21: "The software that priced apartments", 31: "The lawsuit",
            41: "The money: $359.9M for renters", 51: "The bans", 61: "The bigger reasons rent is high", 71: "The supply twist",
            81: "Junk fees in your rent", 91: "The one number", 101: "What to do: 5 moves", 111: "Next: bank fees"}

SRT = {
 1: "This is a rent renewal notice from an apartment complex in Seattle. One tenant's one-bedroom was set to jump by about $400, to $1,600 a month. 33%, in one year.",
 3: "According to former employees of the company that made it, landlords accepted as many as 90% of its price recommendations.",
 11: "First, how bad is it? Harvard's Joint Center for Housing Studies counts renters who spend more than 30% of their income on housing. They call them cost burdened.",
 12: "In 2024, that was a record 22.7 million households. Almost half of all renters.",
 13: "Since 2001, after inflation, rents rose 30%. Renters' incomes rose 9.",
 14: "For renters earning under $30,000 a year, 83% are cost burdened. After rent, the typical one has $210 left for everything else, each month. In 2019, it was $410.",
 15: "Zillow puts it another way. A typical new rental now takes about 26% of the median household income, more than before the pandemic. And the median hides the people at the bottom, whose incomes barely moved.",
 24: "The government says RealPage held about 80% of the market for this kind of software. And it pushed landlords to follow its numbers, with an auto-accept feature, and advisors who checked whether they did.",
 25: "In RealPage's own words, quoted in the lawsuit, the goal was \"driving every possible opportunity to increase price\", and avoiding \"the race to the bottom in down markets\".",
 26: "One RealPage executive put it plainly: \"there is greater good in everybody succeeding versus essentially trying to compete against one another.\"",
 27: "And the rival data could show a landlord when it might take a $50 increase, instead of a $10 one.",
 31: "In August 2024, the Justice Department and 8 states sued RealPage. Two more states joined later.",
 32: "In January 2025, the case added six big landlords, including Greystar, the largest in the country. Together they run more than 1.3 million apartments.",
 33: "As the Justice Department put it: \"Training a machine to break the law is still breaking the law.\"",
 34: "In November 2025, RealPage settled with the government. No more real-time data from competitors. Only data at least a year old, and never from active leases. No pricing by neighborhood, only by state.",
 42: "Greystar agreed to pay $50 million. Equity Residential, $56 million. Camden and MAA, $53 million each.",
 43: "In total, landlords agreed to pay $359.9 million, across 37 settlements. A judge gave final approval in October.",
 51: "Cities didn't wait for the courts. San Francisco banned rent-setting algorithms that use competitors' private data in October 2024.",
 52: "Philadelphia, Minneapolis, Seattle and Jersey City followed. Then whole states. New York in October 2025. California's law took effect this January. New Jersey's was signed in July.",
 62: "The tightness comes from a shortage. Freddie Mac estimates the US is short about 3.7 million homes. Zillow puts it at 4.7 million.",
 63: "Building got more expensive too. From 2020 to the end of 2025, construction materials rose 42%, and labor costs 24%.",
 64: "And buying a home got so expensive that people keep renting. The monthly payment on a typical home went from about $1,700 in early 2020, to about $3,100.",
 65: "The median first-time buyer is now 40 years old, tied for the oldest ever. And mortgage rates this week are back above 7%.",
 66: "Meanwhile the cheap end is disappearing. In 2014, 8.3 million homes rented for under $1,000 a month. By 2024, 5.8 million.",
 71: "But here's the twist. In 2021, rents jumped almost 18% in a single year. Then builders finished the most apartments since 1986.",
 72: "And when the apartments showed up, prices stopped climbing. The national median rent is now about $1,384, roughly flat from last year, and about 4% below its 2022 peak.",
 73: "Vacancy is the highest in years, around 7%. In October, 4 in 10 rentals on Zillow offered a concession, like a free month.",
 75: "Look at Austin, where builders went fastest. In 2025, vacancy there hit 15%, and rents fell more than 4% in a year. In Phoenix, rents fell almost 3%.",
 82: "In 2024, the Federal Trade Commission said the country's biggest single-family landlord, Invitation Homes, hid mandatory fees: smart home tech, utility management, even air filter delivery. Up to $1,700 a year. It paid $48 million.",
 83: "In December 2025, Greystar agreed to pay $24 million, after the FTC and Colorado said its advertised rents left out fees for packages, trash and technology.",
 85: "Colorado's law goes further. A landlord can't charge a fee for paying rent online unless there's a free way to pay, and fees can't rise more than 2% during a lease.",
 91: "So here's the number to remember. $210.",
 92: "$210. That's what the typical renter earning under $30,000 has left each month, after rent. For food, transport, medicine, everything. Five years ago, it was almost twice that.",
 101: "Here's what you can do. 1. Negotiate at renewal. Vacancy is up, and 4 in 10 listings offer concessions. Ask for a smaller increase, or a free month, and bring a competing listing.",
 102: "2. Check the RealPage settlement. If you rented at a property that licensed its software between October 2018 and November 2025, you can file a claim at RealPageRentalSettlement.com. The deadline is January 29, 2027.",
 103: "3. Ask for the all-in monthly price, in writing. Every mandatory fee: tech, trash, packages, amenities. Then compare apartments by that number.",
 104: "4. Know your local rules. Some cities ban rent-setting algorithms, and some states ban hidden fees in rental ads. If a fee was hidden, report it to your state attorney general.",
 105: "And 5. Compare the real cost of a lease, not the sticker. A free month on a 12-month lease is like an 8% discount. Divide the total by 12.",
 111: "Next Sunday: the fees hiding in your bank account. Why some banks can still charge $35 for a $5 coffee.",
}

def art(f, x, y, s, at=0, d=0.15, **kw):
    e = {"t": "art", "f": f, "x": x, "y": y, "s": s, "at": at, "d": d}
    for k in ("anim", "rot", "bob", "out", "od"):
        if k in kw: e[k] = kw.pop(k)
    e["args"] = kw; return e
def pill(txt, x, y, at=0, d=0.15, style="card", size=30, **kw): return dict({"t": "pill", "txt": txt, "x": x, "y": y, "at": at, "d": d, "style": style, "size": size}, **kw)
def text(txt, x, y, at=0, d=0.15, size=40, font="bold", color="white", **kw): return dict({"t": "text", "txt": txt, "x": x, "y": y, "at": at, "d": d, "size": size, "font": font, "color": color}, **kw)
def mono(txt, x, y, at=0, d=0.15, color="grey", size=20, anchor="mm"): return {"t": "text", "txt": txt, "x": x, "y": y, "at": at, "d": d, "size": size, "font": "mono", "color": color, "spaced": True, "anchor": anchor}

PRO = "ProPublica, Oct 15, 2022"
JCHS = "Harvard JCHS, America's Rental Housing 2026 · State of the Nation's Housing 2026"
DOJ = "US DOJ v. RealPage: complaint (Aug 23, 2024), amended (Jan 7, 2025)"
DOJS = "US DOJ–RealPage proposed final judgment, Nov 24, 2025; approved by May 2026"
CLASS = "In re RealPage (M.D. Tenn.): class counsel, Jul 21, 2026; final approval Oct 2026"
BANS = "SF.gov · Multifamily Dive · KSTP · NY Governor (Oct 16, 2025) · Davis Polk · NJ Governor (Jul 20, 2026)"
RENT = "Apartment List national rent report, Oct 2026 · Zillow rent report, Oct 2026"
FTCIH = "FTC v. Invitation Homes, Sept 24, 2024 · FTC & Colorado v. Greystar, Dec 2, 2025"
STEPS = [[1, "Squeeze"], [2, "Software"], [3, "Supply"]]

SCENES = [
 # ---------------- cold open ----------------
 {"ids": [1, 1], "k": ("SEATTLE · ONE-BEDROOM", "The renewal notice"), "src": PRO, "els": [
   art("price_tag", 560, 520, 480, d=0.05, anim="swing", txt="$1,600", small="NEW RENT"),
   {"t": "count", "from": 0, "to": 33, "fmt": "+{:.0f}%", "x": 1340, "y": 430, "size": 240, "at": 0.4, "d": 0, "sub": "IN ONE YEAR", "subfont": "mono", "subsize": 26, "subcolor": "grey"},
 ]},
 {"ids": [2, 3], "k": ("WHO PICKED THAT NUMBER?", "Pricing software"), "src": PRO, "els": [
   art("phone", 560, 520, 500, d=0.05, anim="pop", screen="RENT ↑", sub="SUGGESTED"),
   {"t": "dots", "n": 100, "cols": 10, "r": 15, "gap": 42, "x": 1340, "y": 500, "hit": 90, "at": 1, "d": 0, "hit_at": 0.3, "fill_dur": 1.2, "base_dur": 0.6},
   mono("AS MANY AS 90% OF RECOMMENDATIONS ACCEPTED", 1340, 820, at=1, d=0.5, size=20, color="red2"),
 ]},
 {"ids": [4, 5], "k": ("TODAY", ""), "els": [
   {"t": "cards", "items": [["01", "Who sets\nyour rent"], ["02", "Inside the\nsoftware"], ["03", "The bigger\nstory"]], "x": 960, "y": 480, "w": 340, "h": 320, "fs": 34, "at": 0, "d": 0.05, "stagger": 0.35},
   pill("+ 5 moves, incl. a claim deadline", 960, 860, at=1, d=0.1, style="red", size=34),
 ]},
 {"brand": True, "dur": 2.6, "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
 # ---------------- the squeeze ----------------
 {"ids": [11, 12], "k": ("COST BURDENED", "Renters paying 30%+ of income on housing"), "src": JCHS, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 15, "gap": 42, "x": 560, "y": 520, "hit": 49, "at": 0, "d": 0.05, "hit_at": 1.2, "fill_dur": 1.0, "base_dur": 0.6},
   {"t": "count", "from": 0, "to": 22.7, "fmt": "{:.1f}M", "x": 1340, "y": 430, "size": 200, "at": 1, "d": 0.1, "sub": "HOUSEHOLDS · 2024 · A RECORD", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [13, 13], "k": ("SINCE 2001", "After inflation"), "src": JCHS, "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 34, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "RENTS", "v": 30, "txt": "+30%", "color": "red"}, {"label": "RENTERS' INCOMES", "v": 9, "txt": "+9%", "color": "dim"}]},
 ]},
 {"ids": [14, 15], "k": ("RENTERS UNDER $30K A YEAR", "Left each month after rent"), "src": JCHS + " · Zillow", "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 13, "gap": 36, "x": 420, "y": 500, "hit": 83, "at": 0, "d": 0.05, "hit_at": 0.1, "fill_dur": 0.9},
   mono("83% COST BURDENED", 420, 720, at=0, d=0.4, size=22, color="red2"),
   {"t": "bars", "x": 1300, "y": 820, "h": 440, "vmax": 450, "bw": 200, "gap": 120, "at": 0.4, "d": 0, "stagger": 0.5,
    "items": [{"label": "2019", "v": 410, "txt": "$410", "color": "dim"}, {"label": "2024", "v": 210, "txt": "$210", "color": "red"}]},
 ]},
 # ---------------- the software ----------------
 {"ids": [21, 22], "k": ("REALPAGE", "YieldStar · AI Revenue Management"), "src": DOJ, "els": [
   {"t": "cards", "items": [["A", "Landlord\nA"], ["B", "Landlord\nB"], ["C", "Landlord\nC"]], "x": 960, "y": 330, "w": 280, "h": 220, "fs": 30, "at": 0, "d": 0.05, "stagger": 0.25},
   {"t": "rows", "x": 560, "y": 560, "w": 800, "title": "PRIVATE DATA SHARED", "rows": [["Applications", "✓"], ["Signed leases", "✓"], ["Renewal offers", "✓"], ["Future occupancy", "✓", "red"]], "at": 1, "d": 0, "stagger": 0.3, "fs": 26},
 ]},
 {"ids": [23, 23], "k": ("ONE SOURCE", "Rivals get prices from the same place"), "src": DOJ, "els": [
   art("phone", 960, 420, 360, d=0.05, anim="pop", screen="RENT", sub="$$$"),
   art("arrow", 520, 760, 220, at=0.5, d=0, anim="pop"), art("arrow", 960, 800, 220, at=0.6, d=0, anim="pop"), art("arrow", 1400, 760, 220, at=0.7, d=0, anim="pop"),
 ]},
 {"ids": [24, 24], "k": ("THE MARKET", "Revenue-management software, per DOJ"), "src": DOJ, "els": [
   {"t": "count", "from": 0, "to": 80, "fmt": "{:.0f}%", "x": 620, "y": 430, "size": 260, "at": 0, "d": 0.05, "sub": "MARKET SHARE", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
   {"t": "check", "x": 1060, "y": 300, "w": 700, "title": "KEEPING LANDLORDS IN LINE", "items": [["v", "Auto-accept feature"], ["v", "Pricing advisors checked"]], "at": 0.5, "d": 0, "stagger": 0.4},
 ]},
 {"ids": [25, 26], "k": ("IN THEIR OWN WORDS", "Quoted in the DOJ complaint"), "src": DOJ, "els": [
   text("“driving every possible\nopportunity to increase price”", 960, 360, at=0, d=0.05, size=64, font="xb", color="white"),
   text("“the race to the bottom\nin down markets”", 960, 600, at=0.6, d=0, size=50, font="xb", color="red2"),
   pill("“greater good in everybody succeeding”", 960, 860, at=1, d=0.1, style="cream", size=32),
 ]},
 {"ids": [27, 27], "k": ("THE RIVAL DATA", "What it could show a landlord"), "src": DOJ, "ex": True, "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 55, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "WITHOUT IT", "v": 10, "txt": "+$10", "color": "dim"}, {"label": "WITH IT", "v": 50, "txt": "+$50", "color": "red"}]},
 ]},
 {"ids": [28, 29], "k": ("CONCESSIONS", "The free month, held back"), "src": DOJ, "els": [
   art("calendar", 520, 520, 440, d=0.05, anim="drop", top="MONTH 1", big="FREE"),
   {"t": "stamp", "txt": "LIMITED", "x": 520, "y": 560, "size": 70, "rot": -10, "at": 0.4, "d": 0},
   {"t": "rows", "x": 960, "y": 330, "w": 800, "title": "WHEN UNITS SIT EMPTY", "rows": [["Cut the price", "no"], ["Hold the line", "yes", "red"]], "at": 1, "d": 0, "stagger": 0.45},
 ]},
 # ---------------- the lawsuit ----------------
 {"ids": [31, 32], "k": ("AUGUST 2024", "DOJ + states sue RealPage"), "src": DOJ, "els": [
   art("gavel", 480, 520, 420, d=0.05, anim="drop"),
   {"t": "days", "items": [["AUG 2024", "DOJ + 8"], ["LATER", "+2 STATES"], ["JAN 2025", "+6 LANDLORDS", "red"]], "x": 1300, "y": 360, "w": 220, "h": 140, "at": 0, "d": 0.3, "stagger": 0.4, "fs": 24},
   {"t": "count", "from": 0, "to": 1.3, "fmt": "{:.1f}M+", "x": 1300, "y": 680, "size": 160, "at": 1, "d": 0.2, "sub": "APARTMENTS RUN BY THOSE 6", "subfont": "mono", "subsize": 22, "subcolor": "grey"},
 ]},
 {"ids": [33, 33], "k": ("THE JUSTICE DEPARTMENT", ""), "src": DOJ, "els": [
   text("“Training a machine to break the law\nis still breaking the law.”", 960, 500, at=0, d=0.05, size=66, font="xb", color="white"),
 ]},
 {"ids": [34, 35], "k": ("NOVEMBER 2025", "RealPage settles with the government"), "src": DOJS, "els": [
   {"t": "check", "x": 360, "y": 230, "w": 1200, "title": "THE SETTLEMENT", "items": [["x", "Real-time competitor data"], ["v", "Only data 12+ months old, no active leases"], ["v", "State-level pricing, not neighborhood"], ["v", "Auto-accept: each landlord opts in"], ["v", "Court-appointed monitor"]], "at": 0, "d": 0.05, "stagger": 0.45},
 ]},
 {"ids": [36, 37], "k": ("WHAT IT DIDN'T INCLUDE", ""), "src": DOJS + " · NC/CA AGs, Oct 2, 2026", "els": [
   pill("$0 paid", 620, 340, at=0, d=0.05, style="red", size=60), pill("No admission", 1300, 340, at=0.2, d=0, style="red", size=60),
   {"t": "days", "items": [["MAY 2026", "APPROVED"], ["SEP 30", "STATES' CASE ON", "red"], ["NOW", "DISCOVERY"]], "x": 960, "y": 680, "w": 260, "h": 140, "at": 1, "d": 0, "stagger": 0.35, "fs": 24},
 ]},
 # ---------------- the money ----------------
 {"ids": [41, 42], "k": ("RENTERS' CLASS ACTION", "Landlord settlements"), "src": CLASS, "els": [
   {"t": "bars", "x": 960, "y": 860, "h": 500, "vmax": 60, "bw": 200, "gap": 90, "at": 1, "d": 0.05, "stagger": 0.35,
    "items": [{"label": "EQUITY RES.", "v": 56, "txt": "$56M", "color": "red"}, {"label": "CAMDEN", "v": 53, "txt": "$53M", "color": "cream"}, {"label": "MAA", "v": 53, "txt": "$53M", "color": "cream"}, {"label": "GREYSTAR", "v": 50, "txt": "$50M", "color": "red"}]},
 ]},
 {"ids": [43, 44], "k": ("THE TOTAL", "37 settlements"), "src": CLASS, "els": [
   art("money_stack", 520, 520, 440, d=0.05, anim="drop", label="$360M"),
   {"t": "rows", "x": 960, "y": 330, "w": 800, "title": "STATUS", "rows": [["Final approval", "Oct 2026"], ["RealPage itself", "not settled", "red"], ["Claim deadline", "Jan 29, 2027"]], "at": 0.3, "d": 0, "stagger": 0.45},
 ]},
 # ---------------- the bans ----------------
 {"ids": [51, 52], "k": ("THE BANS", "Rent-setting algorithms"), "src": BANS, "els": [
   {"t": "days", "items": [["OCT 2024", "SAN FRANCISCO"], ["2024–25", "PHILLY · MPLS"], ["2025", "SEATTLE · JC"], ["OCT 2025", "NEW YORK", "red"], ["JAN 2026", "CALIFORNIA", "red"], ["JUL 2026", "NEW JERSEY", "red"]], "x": 960, "y": 520, "w": 240, "h": 150, "at": 0, "d": 0.05, "stagger": 0.3, "fs": 22},
 ]},
 {"ids": [53, 53], "k": ("NOT EVERYWHERE", "Colorado: statewide ban vetoed"), "src": "Planetizen, Jun 11, 2025", "els": [
   {"t": "stamp", "txt": "VETOED", "x": 960, "y": 460, "size": 120, "rot": -8, "at": 0, "d": 0.05},
   pill("Depends where you live", 960, 760, at=0.5, d=0, style="cream", size=40),
 ]},
 # ---------------- the bigger reasons ----------------
 {"ids": [61, 62], "k": ("THE BIGGER REASONS", "Software made a tight market tighter"), "src": "Freddie Mac (Q3 2024) · Zillow (Jul 9, 2025), via CRS Dec 2025", "els": [
   {"t": "cards", "items": STEPS, "x": 960, "y": 540, "w": 300, "h": 300, "fs": 30, "at": 0, "d": 0, "stagger": 0, "hl": 0, "hl_t": 0.2, "out": 1},
   {"t": "bars", "x": 960, "y": 850, "h": 460, "vmax": 5.2, "bw": 240, "gap": 160, "at": 1, "d": 0.1, "stagger": 0.5,
    "items": [{"label": "FREDDIE MAC", "v": 3.7, "txt": "3.7M", "color": "cream"}, {"label": "ZILLOW", "v": 4.7, "txt": "4.7M", "color": "red"}]},
   mono("HOMES SHORT", 960, 960, at=1, d=0.4, size=22),
 ]},
 {"ids": [63, 63], "k": ("BUILDING COSTS", "Jan 2020 → Dec 2025"), "src": JCHS, "els": [
   {"t": "count", "from": 0, "to": 42, "fmt": "+{:.0f}%", "x": 560, "y": 430, "size": 200, "at": 0, "d": 0.05, "sub": "MATERIALS", "subfont": "mono", "subsize": 26, "subcolor": "grey"},
   {"t": "count", "from": 0, "to": 24, "fmt": "+{:.0f}%", "x": 1360, "y": 430, "size": 200, "color": "white", "at": 0.5, "d": 0, "sub": "LABOR", "subfont": "mono", "subsize": 26, "subcolor": "grey"},
 ]},
 {"ids": [64, 65], "k": ("WHY PEOPLE KEEP RENTING", "Monthly payment on a typical home"), "src": JCHS + " · NAR (Nov 5, 2026) · Freddie Mac PMMS (Nov 19, 2026)", "els": [
   {"t": "bars", "x": 700, "y": 850, "h": 480, "vmax": 3300, "bw": 200, "gap": 120, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "EARLY 2020", "v": 1700, "txt": "$1,700", "color": "dim"}, {"label": "LATE 2025", "v": 3100, "txt": "$3,100", "color": "red"}]},
   {"t": "rows", "x": 1180, "y": 360, "w": 620, "title": "THIS YEAR", "rows": [["First-time buyer age", "40"], ["30-yr mortgage", "7.28%", "red"]], "at": 1, "d": 0, "stagger": 0.45},
 ]},
 {"ids": [66, 66], "k": ("THE CHEAP END", "Homes renting under $1,000 a month"), "src": "Harvard JCHS 2026, via NLIHC", "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 9, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "2014", "v": 8.3, "txt": "8.3M", "color": "cream"}, {"label": "2024", "v": 5.8, "txt": "5.8M", "color": "red"}]},
 ]},
 # ---------------- the supply twist ----------------
 {"ids": [71, 71], "k": ("THE TWIST", "2021, then a building boom"), "src": "Apartment List · Harvard JCHS 2026", "els": [
   {"t": "cards", "items": STEPS, "x": 960, "y": 540, "w": 300, "h": 300, "fs": 30, "at": 0, "d": 0, "stagger": 0, "hl": 2, "hl_t": 0.2, "out": 0.5},
   {"t": "count", "from": 0, "to": 17.8, "fmt": "+{:.1f}%", "x": 620, "y": 430, "size": 200, "at": 0.5, "d": 0.1, "sub": "RENT, 2021 ALONE", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
   {"t": "count", "from": 0, "to": 608, "fmt": "{:.0f}K", "x": 1300, "y": 430, "size": 200, "color": "white", "at": 0.8, "d": 0, "sub": "APARTMENTS FINISHED, 2024", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [72, 72], "k": ("NATIONAL MEDIAN RENT", "October 2026"), "src": RENT, "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 1500, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "PEAK · MID-2022", "v": 1442, "txt": "$1,442", "color": "dim"}, {"label": "OCT 2026", "v": 1384, "txt": "$1,384", "color": "red"}],
    "delta": {"txt": "−$58", "sub": "ABOUT 4% BELOW PEAK", "pair": [0, 1]}, "delta_at": 0.7},
 ]},
 {"ids": [73, 74], "k": ("PRICE CUTS ARE BACK", "Concessions, Oct 2026"), "src": RENT, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 15, "gap": 42, "x": 560, "y": 520, "hit": 40, "at": 0, "d": 0.05, "hit_at": 0.5, "fill_dur": 1.0},
   mono("40.4% OF ZILLOW RENTALS · VACANCY ~7%", 560, 800, at=0.5, d=0.2, size=20, color="red2"),
   art("calendar", 1360, 500, 400, at=1, d=0, anim="drop", top="MONTH 1", big="FREE"),
 ]},
 {"ids": [75, 75], "k": ("WHERE BUILDERS WENT FASTEST", "Rent change, year over year, Q2 2025"), "src": "CoStar via NMHC, Oct 23, 2025", "els": [
   {"t": "bars", "x": 960, "y": 500, "h": 300, "vmax": 5, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.5,
    "items": [{"label": "AUSTIN", "v": 4.3, "txt": "−4.3%", "color": "cream"}, {"label": "PHOENIX", "v": 2.7, "txt": "−2.7%", "color": "cream"}]},
   pill("Austin vacancy: 15.4%", 960, 760, at=0.6, d=0, style="red", size=36),
 ]},
 # ---------------- junk fees ----------------
 {"ids": [81, 82], "k": ("THE RENT YOU DON'T SEE", "FTC v. Invitation Homes, 2024"), "src": FTCIH, "ex": False, "els": [
   {"t": "rows", "x": 220, "y": 250, "w": 800, "title": "MANDATORY FEES", "rows": [["Smart-home tech", "fee"], ["Utility management", "fee"], ["Air-filter delivery", "fee", "red"]], "total": ["UP TO / YEAR", "$1,700"], "at": 0.5, "d": 0, "stagger": 0.4},
   {"t": "count", "from": 0, "to": 48, "fmt": "${:.0f}M", "x": 1460, "y": 460, "size": 200, "at": 1.4, "d": 0, "sub": "PAID", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [83, 84], "k": ("DECEMBER 2025", "FTC & Colorado v. Greystar"), "src": FTCIH, "els": [
   {"t": "count", "from": 0, "to": 24, "fmt": "${:.0f}M", "x": 560, "y": 400, "size": 220, "at": 0, "d": 0.05, "sub": "PACKAGES · TRASH · TECH FEES", "subfont": "mono", "subsize": 22, "subcolor": "grey"},
   {"t": "check", "x": 1060, "y": 300, "w": 700, "title": "FTC FEES RULE COVERS", "items": [["v", "Tickets"], ["v", "Hotels"], ["x", "Apartments"]], "at": 1, "d": 0, "stagger": 0.35},
 ]},
 {"ids": [85, 85], "k": ("COLORADO, SINCE JAN 2026", "HB25-1090"), "src": "Otten Johnson summary of Colorado HB25-1090", "els": [
   {"t": "check", "x": 360, "y": 260, "w": 1200, "title": "THE LAW", "items": [["v", "One all-in rent in every ad"], ["v", "No online-payment fee without a free option"], ["v", "Fees can't rise 2%+ during a lease"]], "at": 0, "d": 0.05, "stagger": 0.45},
 ]},
 # ---------------- the one number ----------------
 {"ids": [91, 91], "k": ("THE ONE NUMBER", ""), "src": JCHS, "els": [
   {"t": "count", "from": 0, "to": 210, "fmt": "${:.0f}", "x": 960, "y": 470, "size": 340, "at": 0.3, "d": 0},
 ]},
 {"ids": [92, 92], "k": ("THE ONE NUMBER", "Left each month after rent, renters under $30K"), "src": JCHS, "els": [
   {"t": "count", "from": 210, "to": 210, "fmt": "${:.0f}", "x": 960, "y": 380, "size": 280, "at": 0, "d": 0.05},
   {"t": "days", "items": [["FOOD", "?"], ["TRANSPORT", "?"], ["MEDICINE", "?"], ["2019", "$410", "red"]], "x": 960, "y": 780, "w": 240, "h": 140, "at": 0.4, "d": 0, "stagger": 0.3},
 ]},
 # ---------------- what to do ----------------
 {"ids": [101, 101], "k": ("MOVE 1 OF 5", "Negotiate at renewal"), "src": RENT, "els": [
   art("calendar", 520, 520, 420, d=0.05, anim="drop", top="RENEWAL", big="ASK"),
   {"t": "rows", "x": 960, "y": 330, "w": 800, "title": "BRING", "rows": [["A competing listing", "✓"], ["Ask: smaller raise", "✓"], ["Or: a free month", "✓", "red"]], "at": 0.3, "d": 0, "stagger": 0.4},
 ]},
 {"ids": [102, 102], "k": ("MOVE 2 OF 5", "Check the RealPage settlement"), "src": CLASS, "els": [
   art("money_stack", 480, 520, 400, d=0.05, anim="drop", label="CLAIM"),
   {"t": "rows", "x": 900, "y": 300, "w": 880, "title": "ELIGIBLE IF YOU RENTED", "rows": [["At a RealPage-licensed property", "✓"], ["Oct 2018 – Nov 2025", "✓"]], "at": 0.2, "d": 0, "stagger": 0.4},
   pill("Deadline: Jan 29, 2027", 1340, 640, at=0.7, d=0, style="red", size=40),
   mono("REALPAGERENTALSETTLEMENT.COM", 1340, 740, at=0.7, d=0.2, size=22),
 ]},
 {"ids": [103, 103], "k": ("MOVE 3 OF 5", "Ask for the all-in monthly price"), "ex": True, "els": [
   {"t": "rows", "x": 560, "y": 230, "w": 800, "title": "APARTMENT · EXAMPLE", "rows": [["Rent", "$1,400"], ["Tech package", "+$45", "redval"], ["Trash + packages", "+$35", "redval"]], "total": ["ALL-IN", "$1,480"], "at": 0, "d": 0.05, "stagger": 0.4},
 ]},
 {"ids": [104, 104], "k": ("MOVE 4 OF 5", "Know your local rules"), "els": [
   art("magnifier", 520, 520, 420, d=0.05, anim="pop", txt="LAW"),
   {"t": "check", "x": 960, "y": 300, "w": 800, "title": "CHECK", "items": [["v", "City algorithm ban?"], ["v", "State all-in rent law?"], ["v", "Report hidden fees: state AG"]], "at": 0.2, "d": 0, "stagger": 0.4},
 ]},
 {"ids": [105, 105], "k": ("MOVE 5 OF 5", "Compare the real cost"), "ex": True, "els": [
   {"t": "days", "items": [["M1", "FREE", "red"], ["M2", "$"], ["M3", "$"], ["M4", "$"], ["M5", "$"], ["M6", "$"], ["M7", "$"], ["M8", "$"], ["M9", "$"], ["M10", "$"], ["M11", "$"], ["M12", "$"]], "x": 960, "y": 380, "w": 120, "h": 120, "at": 0, "d": 0.05, "stagger": 0.08, "fs": 22},
   {"t": "count", "from": 0, "to": 8.3, "fmt": "≈{:.0f}% off", "x": 960, "y": 720, "size": 150, "at": 0.6, "d": 0},
 ]},
 # ---------------- next ----------------
 {"ids": [111, 111], "k": ("NEXT SUNDAY", "Episode 6"), "els": [
   {"t": "title", "txt": "The fees hiding in your bank account", "y": 380, "size": 84, "at": 0.2, "d": 0, "sub": "$35 for a $5 coffee", "sub_t": 0.8},
   art("card_statement", 960, 780, 300, at=0.5, d=0, anim="drop"),
 ]},
 {"ids": [112, 112], "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
]

END = {"hold": 14, "els": [
  {"t": "logo", "x": 190, "y": 250, "r": 80, "at": 0, "d": 0.1},
  mono("WATCH NEXT", 110, 760, at=0, d=0.5, color="red2", size=22, anchor="lm"),
  text("Hidden fees:\nthe price you see", 110, 800, at=0, d=0.6, size=46, font="xb", anchor="la", align="left"),
  {"t": "box", "x0": 1040, "y0": 180, "x1": 1820, "y1": 620, "at": 0, "d": 0.3},
  {"t": "box", "x0": 1040, "y0": 680, "x1": 1820, "y1": 960, "at": 0, "d": 0.4},
]}
