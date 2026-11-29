"""Episode 6: The Fees Hiding in Your Bank Account - motion-graphics scene plan (Episode 1-2 house style). Narration: out/thecostnerd-ep06-main-lines.json"""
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
LINES = os.path.join(D, "out/thecostnerd-ep06-main-lines.json")

CHAPTERS = {1: "A $5 coffee, $102 in fees", 11: "How overdraft works", 21: "Who really pays", 31: "Surprise fees",
            41: "The $5 rule", 51: "The comeback", 61: "The banks that quit", 71: "ATM and monthly fees",
            81: "The invisible fee", 91: "The one number", 101: "What to do: 5 moves", 111: "Next: gift cards"}

CHASE = "Chase overdraft terms ($34/item, max 3/day), via Motley Fool Money (Sept 2026)"
BR = "Bankrate Checking Account & ATM Fee Study, Sept 10, 2025"
Q3 = "Reuters/KBRA via IBTimes, Nov 13, 2026"
NCLC = "NCLC issue brief, Jun 2026 (FFIEC call reports)"
FFIEC = "FFIEC call reports via Motley Fool Money (Sept 2026) · NCLC (Jun 2026)"
CFPB_R = "CFPB v. Regions Bank, Sept 28, 2022 · CFPB v. Wells Fargo, Dec 20, 2022 (AP)"
RULE = "CFPB overdraft final rule (Dec 2024) · CRA resolution signed May 2025 (Ballard Spahr, Senate Banking)"
FDIC = "FDIC national savings rate, Nov 2026 (FRED SNDR) · online-bank APYs, Nov 28, 2026 (SwitchWize)"
REGE = "Federal Reserve Regulation E opt-in rule, effective Jul 1, 2010"

SRT = {
 1: "This is a $5 coffee. If your checking account is a few dollars short when you tap your card, a big bank like Chase can charge you $34 for it. Up to 3 times in one day.",
 2: "That's $102 in fees, for being a little short on a Tuesday.",
 3: "And this year, the fee is coming back. In the third quarter of 2026, US banks collected $1.6 billion in overdraft fees. The most in 4 years.",
 12: "Bankrate's latest survey puts the average overdraft fee at $26.77. 94% of checking accounts it tracks charge one.",
 13: "Think about what that means as a loan. A $5 shortfall, a $34 fee, paid back when your next paycheck lands a few days later. As interest, that's thousands of percent a year.",
 14: "Then there's the cousin: the nonsufficient funds fee, when the bank declines a payment and charges you anyway. It averages about $17, at the banks that still charge it.",
 15: "And here's the quiet part. Since 2010, federal rules say a bank can only charge overdraft fees on debit card swipes and ATM withdrawals if you opted in. Many people opted in at account opening without noticing.",
 16: "Let's walk through one week. Example prices. Payday is Friday, and on Tuesday you have $40. Gas costs $38. Then a $5 coffee. Then a $12 subscription renews overnight.",
 17: "The gas clears. The coffee puts you $3 under. The subscription takes you to $15 under. At $34 a fee, that's $68 in fees, for being $15 short.",
 24: "Across all banks and credit unions, overdraft and bounced payment fees added up to over $12 billion in 2024, according to the Financial Health Network.",
 25: "At the very top, Chase collected about $1.1 billion in overdraft and NSF fees last year. Wells Fargo, about $928 million.",
 26: "The National Consumer Law Center also divided each bank's overdraft revenue by its number of accounts. At Regions, it worked out to about $30 per account in 2025. At Wells Fargo, $15.",
 27: "At one smaller bank, Woodforest National, it was $94 per account. Same kind of fee, a very different business model.",
 32: "In 2022, the CFPB ordered Regions Bank to pay $191 million over what it called surprise overdraft fees. Fees on purchases that looked fine when you made them.",
 34: "Later that year, Wells Fargo agreed to pay $3.7 billion over a long list of problems, including overdraft fees charged incorrectly. $2 billion went back to customers.",
 41: "Then, in December 2024, the CFPB finalized a rule. Banks with more than $10 billion in assets would have to cap overdraft fees at $5, or charge only what overdrafts actually cost them, or treat it like a loan, with the full disclosures.",
 42: "The CFPB estimated it would save households about $5 billion a year. For families that pay overdraft fees, about $225 each.",
 43: "It was set to take effect in October 2025. It never did.",
 44: "In May 2025, Congress used the Congressional Review Act to throw the rule out, and the President signed it. Supporters said a cap would push banks to stop offering overdraft coverage, and leave more people with declined payments.",
 52: "For a while, the pressure had worked. The CFPB found that by 2023, overdraft and bounced payment revenue at banks with over $1 billion in assets had fallen to about $5.8 billion. Less than half of what it was before the pandemic.",
 53: "Overdraft collections hit an all-time low in early 2025. By the third quarter of 2026, they were $1.6 billion a quarter. JPMorgan Chase and Wells Fargo alone took in $590 million of that.",
 54: "The National Consumer Law Center found the 20 biggest banks made $4 billion from overdraft in 2025. Up 6% from 2023.",
 56: "Some banks that had cut their fees raised them again. BMO cut its fee from $36 to $15. This year it went back up to $20.",
 62: "Capital One, Citibank, Ally and American Express don't charge overdraft fees. None of the 20 largest banks charges bounced payment fees anymore.",
 63: "And Bank of America cut its overdraft fee from $35 to $10, back in 2022, and limits it to 2 a day.",
 64: "So the fee isn't a law of nature. It's a choice. Which means the bank you pick decides whether that coffee costs $5, or $40.",
 72: "Using an ATM outside your bank's network costs $4.86 on average. That's two fees: about $3.22 to the ATM's owner, and $1.64 to your own bank. Both are record highs.",
 73: "Twice a month, that's over $100 a year, just to get your own cash.",
 74: "Then there are monthly maintenance fees. On interest checking accounts, they average $15.65 a month. To avoid it, you'd need an average balance of over $10,000.",
 75: "The good news: 47% of basic checking accounts are free, and almost all the rest waive the fee if you set up direct deposit.",
 82: "The average savings account in the US pays about 0.39%. Some online banks pay over 4% on the same insured savings.",
 83: "On $10,000, that's about $39 a year, versus about $420. Nearly $400, gone, for leaving your money where it is.",
 91: "So here's the number to remember. $225.",
 92: "$225. That's what the government estimated a family that pays overdraft fees would save each year under the $5 cap. The cap is gone. But you can still get that money back yourself.",
 101: "Here's how. 1. Turn off overdraft coverage for debit cards and ATMs. It's in your bank's app or one phone call. Your card gets declined instead of costing you $34.",
 102: "2. Set a low balance alert, and link your savings account for automatic transfers. Many big banks do that transfer for free, or far cheaper than an overdraft.",
 103: "3. If your bank still charges overdraft fees, look at the ones that don't. Capital One, Citi, Ally, and many credit unions and online banks.",
 104: "4. Stop paying for cash. Use your bank's ATMs, or get cash back at a store checkout. And kill the monthly fee: switch to free checking, or set up direct deposit to waive it.",
 105: "And 5. Move the savings you don't touch to a high-yield account. Same deposit insurance, about 10 times the interest. Then if you were charged a fee recently, call and ask for a refund. The worst they can say is no.",
}

SCENES = [
 # ---------------- cold open ----------------
 {"ids": [1, 1], "k": ("ONE COFFEE", "Account a few dollars short"), "src": CHASE, "ex": True, "els": [
   art("price_tag", 520, 520, 460, d=0.05, anim="swing", txt="$5", small="COFFEE"),
   {"t": "count", "from": 0, "to": 34, "fmt": "${:.0f}", "x": 1340, "y": 430, "size": 260, "at": 0.35, "d": 0, "sub": "OVERDRAFT FEE · CHASE", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [2, 2], "k": ("UP TO 3 A DAY", ""), "src": CHASE, "els": [
   {"t": "days", "items": [["FEE 1", "$34"], ["FEE 2", "$34"], ["FEE 3", "$34", "red"]], "x": 960, "y": 380, "w": 260, "h": 160, "at": 0, "d": 0.05, "stagger": 0.3, "fs": 30},
   {"t": "count", "from": 0, "to": 102, "fmt": "${:.0f}", "x": 960, "y": 720, "size": 200, "at": 0.5, "d": 0, "sub": "IN ONE DAY", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [3, 3], "k": ("Q3 2026", "US bank overdraft fees, one quarter"), "src": Q3, "els": [
   {"t": "count", "from": 0, "to": 1.6, "fmt": "${:.1f}B", "x": 960, "y": 430, "size": 260, "at": 0.2, "d": 0.05, "sub": "MOST IN 4 YEARS", "subfont": "mono", "subsize": 26, "subcolor": "red2"},
 ]},
 {"ids": [4, 5], "k": ("TODAY", ""), "els": [
   {"t": "cards", "items": [["01", "Every fee\nin your account"], ["02", "The $5 rule\nthat vanished"], ["03", "Banks that\ncharge $0"]], "x": 960, "y": 480, "w": 340, "h": 320, "fs": 32, "at": 0, "d": 0.05, "stagger": 0.35},
   pill("+ 5 moves, about 10 minutes", 960, 860, at=1, d=0.1, style="red", size=34),
 ]},
 {"brand": True, "dur": 2.6, "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
 # ---------------- how overdraft works ----------------
 {"ids": [11, 11], "k": ("OVERDRAFT", "You spend more than you have"), "els": [
   {"t": "rows", "x": 560, "y": 300, "w": 800, "title": "WHAT HAPPENS", "rows": [["Balance", "$2"], ["Coffee", "−$5"], ["Bank covers gap", "✓"], ["Fee", "+$34", "redval"]], "at": 0, "d": 0.05, "stagger": 0.4},
 ]},
 {"ids": [12, 12], "k": ("THE AVERAGE FEE", "Bankrate survey, 2025"), "src": BR, "els": [
   {"t": "count", "from": 0, "to": 26.77, "fmt": "${:.2f}", "x": 620, "y": 430, "size": 220, "at": 0, "d": 0.05, "sub": "AVERAGE OVERDRAFT FEE", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
   {"t": "dots", "n": 100, "cols": 10, "r": 15, "gap": 42, "x": 1400, "y": 520, "hit": 94, "at": 0.5, "d": 0, "hit_at": 0.6, "fill_dur": 1.0},
   mono("94% OF ACCOUNTS CHARGE IT", 1400, 800, at=0.5, d=0.6, size=20, color="red2"),
 ]},
 {"ids": [13, 13], "k": ("AS A LOAN", "Example: $5 short, repaid in 3 days"), "ex": True, "els": [
   {"t": "rows", "x": 560, "y": 300, "w": 800, "title": "THE \"LOAN\"", "rows": [["Borrowed", "$5"], ["Fee", "$34", "redval"], ["Repaid", "3 days"]], "total": ["AS APR", "1000s of %"], "at": 0, "d": 0.05, "stagger": 0.4},
 ]},
 {"ids": [14, 14], "k": ("THE COUSIN", "Nonsufficient funds (NSF) fee"), "src": BR, "els": [
   {"t": "stamp", "txt": "DECLINED", "x": 620, "y": 460, "size": 100, "rot": -8, "at": 0, "d": 0.05},
   {"t": "count", "from": 0, "to": 16.82, "fmt": "${:.2f}", "x": 1360, "y": 430, "size": 180, "at": 0.4, "d": 0, "sub": "AVERAGE NSF FEE", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [15, 15], "k": ("SINCE 2010", "Debit & ATM overdraft needs your opt-in"), "src": REGE, "els": [
   art("phone", 560, 520, 480, d=0.05, anim="pop", screen="OPT IN?", sub="OVERDRAFT"),
   {"t": "check", "x": 1000, "y": 320, "w": 760, "title": "OPT-IN NEEDED FOR", "items": [["v", "Debit card swipes"], ["v", "ATM withdrawals"]], "at": 0.3, "d": 0, "stagger": 0.4},
 ]},
 {"ids": [16, 17], "k": ("ONE WEEK", "Payday Friday"), "ex": True, "els": [
   {"t": "rows", "x": 220, "y": 230, "w": 820, "title": "TUESDAY · START $40", "rows": [["Gas", "−$38"], ["Coffee", "−$5 → −$3", "redval"], ["Subscription", "−$12 → −$15", "redval"]], "at": 0, "d": 0.05, "stagger": 0.5},
   {"t": "count", "from": 0, "to": 68, "fmt": "${:.0f}", "x": 1480, "y": 430, "size": 220, "at": 1, "d": 0.1, "sub": "FEES · $15 SHORT", "subfont": "mono", "subsize": 22, "subcolor": "grey"},
 ]},
 # ---------------- who pays ----------------
 {"ids": [21, 23], "k": ("WHO PAYS", "Mostly low-balance accounts"), "src": "CFPB Data Point: Checking Account Overdraft (2014)", "els": [
   {"t": "cards", "items": [["MOST", "Accounts:\nrarely pay"], ["FEW", "Low balances:\npay most fees"]], "x": 960, "y": 480, "w": 420, "h": 300, "fs": 34, "at": 0.5, "d": 0.05, "stagger": 0.5, "hl": 1, "hl_t": 1.2},
 ]},
 {"ids": [24, 24], "k": ("ALL BANKS + CREDIT UNIONS", "Overdraft + NSF fees, 2024"), "src": "Financial Health Network via NCLC (Jun 2026)", "els": [
   art("money_stack", 560, 520, 440, d=0.05, anim="drop", label="$12B+"),
   {"t": "count", "from": 0, "to": 12.1, "fmt": "${:.1f}B", "x": 1360, "y": 430, "size": 200, "at": 0.3, "d": 0, "sub": "IN ONE YEAR", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [25, 25], "k": ("THE TOP TWO", "Overdraft + NSF revenue, 2025"), "src": FFIEC, "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 1.2, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "CHASE", "v": 1.11, "txt": "$1.11B", "color": "red"}, {"label": "WELLS FARGO", "v": 0.928, "txt": "$928M", "color": "cream"}]},
 ]},
 {"ids": [26, 27], "k": ("PER ACCOUNT", "Overdraft revenue ÷ accounts, 2025"), "src": NCLC, "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 100, "bw": 200, "gap": 120, "at": 0, "d": 0.05, "stagger": 0.4,
    "items": [{"label": "WELLS FARGO", "v": 15, "txt": "$15", "color": "dim"}, {"label": "REGIONS", "v": 30, "txt": "$30", "color": "cream"}, {"label": "WOODFOREST", "v": 94, "txt": "$94", "color": "red"}], "at": 0.6},
 ]},
 # ---------------- surprise fees ----------------
 {"ids": [31, 32], "k": ("SEPTEMBER 2022", "CFPB v. Regions Bank"), "src": CFPB_R, "els": [
   art("gavel", 480, 520, 420, d=0.05, anim="drop"),
   {"t": "count", "from": 0, "to": 191, "fmt": "${:.0f}M", "x": 1340, "y": 430, "size": 220, "at": 1, "d": 0, "sub": "$141M REFUNDS + $50M PENALTY", "subfont": "mono", "subsize": 22, "subcolor": "grey"},
 ]},
 {"ids": [33, 33], "k": ("SURPRISE OVERDRAFT", "Authorize positive, settle negative"), "ex": True, "els": [
   {"t": "days", "items": [["BUY", "BAL +$10"], ["OTHERS CLEAR", "BAL −$4", "red"], ["SETTLES", "+FEE", "red"]], "x": 960, "y": 460, "w": 320, "h": 180, "at": 0, "d": 0.05, "stagger": 0.6, "fs": 28},
 ]},
 {"ids": [34, 34], "k": ("DECEMBER 2022", "CFPB v. Wells Fargo"), "src": CFPB_R, "els": [
   {"t": "count", "from": 0, "to": 3.7, "fmt": "${:.1f}B", "x": 620, "y": 430, "size": 240, "at": 0, "d": 0.05, "sub": "TOTAL", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
   {"t": "rows", "x": 1040, "y": 330, "w": 720, "title": "SPLIT", "rows": [["To customers", "$2.0B"], ["Penalty", "$1.7B", "red"]], "at": 0.4, "d": 0, "stagger": 0.4},
 ]},
 # ---------------- the $5 rule ----------------
 {"ids": [41, 41], "k": ("DECEMBER 2024", "CFPB overdraft rule · banks over $10B"), "src": RULE, "els": [
   {"t": "check", "x": 360, "y": 260, "w": 1200, "title": "BANKS COULD CHOOSE", "items": [["v", "Cap the fee at $5"], ["v", "Or charge only what it costs them"], ["v", "Or treat it as a loan, with full disclosures"]], "at": 0, "d": 0.05, "stagger": 0.5},
 ]},
 {"ids": [42, 42], "k": ("THE ESTIMATE", "CFPB"), "src": RULE + " · NCLC", "els": [
   {"t": "count", "from": 0, "to": 5, "fmt": "${:.0f}B", "x": 620, "y": 430, "size": 240, "at": 0, "d": 0.05, "sub": "SAVED A YEAR", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
   {"t": "count", "from": 0, "to": 225, "fmt": "${:.0f}", "x": 1340, "y": 430, "size": 240, "color": "white", "at": 0.5, "d": 0, "sub": "PER FAMILY THAT PAYS", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [43, 44], "k": ("MAY 2025", "Congressional Review Act"), "src": RULE, "els": [
   art("calendar", 520, 520, 420, d=0.05, anim="drop", top="START", big="OCT 1"),
   {"t": "stamp", "txt": "REPEALED", "x": 1340, "y": 480, "size": 110, "rot": -8, "at": 0.6, "d": 0},
   pill("Signed into law, May 2025", 1340, 760, at=1, d=0.2, style="cream", size=34),
 ]},
 {"ids": [45, 45], "k": ("AND IT CAN'T COME BACK", "Not in a similar form, without Congress"), "src": "Congressional Review Act, 5 U.S.C. § 801(b)(2)", "els": [
   {"t": "stamp", "txt": "LOCKED", "x": 960, "y": 480, "size": 130, "rot": -6, "at": 0, "d": 0.05},
 ]},
 # ---------------- the comeback ----------------
 {"ids": [51, 52], "k": ("THE LOW POINT", "Banks over $1B in assets, 2023"), "src": "CFPB data spotlight, Apr 2024", "els": [
   {"t": "count", "from": 0, "to": 5.8, "fmt": "${:.1f}B", "x": 960, "y": 430, "size": 240, "at": 0, "d": 0.05, "sub": "LESS THAN HALF OF PRE-PANDEMIC", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [53, 53], "k": ("THE COMEBACK", "Overdraft fees per quarter"), "src": Q3, "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 1.8, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "Q2 2026", "v": 1.46, "txt": "$1.46B", "color": "dim"}, {"label": "Q3 2026", "v": 1.6, "txt": "$1.6B", "color": "red"}]},
   mono("Q2 = Q3 ÷ 1.094 (OUR MATH) · Q1 2025 WAS THE ALL-TIME LOW", 960, 960, at=0.6, d=0.2, size=18),
   pill("Chase + Wells: $590M", 1560, 300, at=0.6, d=0, style="red", size=30),
 ]},
 {"ids": [54, 54], "k": ("TOP 20 BANKS", "Overdraft revenue, 2025"), "src": NCLC, "els": [
   {"t": "count", "from": 0, "to": 4, "fmt": "${:.0f}B", "x": 620, "y": 430, "size": 260, "at": 0, "d": 0.05, "sub": "IN 2025", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
   {"t": "count", "from": 0, "to": 6.2, "fmt": "+{:.1f}%", "x": 1340, "y": 430, "size": 200, "color": "white", "at": 0.5, "d": 0, "sub": "VS 2023", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [56, 56], "k": ("BMO", "Overdraft fee"), "src": NCLC, "els": [
   {"t": "days", "items": [["BEFORE", "$36"], ["CUT", "$15"], ["2026", "$20", "red"]], "x": 960, "y": 460, "w": 300, "h": 180, "at": 0, "d": 0.05, "stagger": 0.5, "fs": 30},
 ]},
 # ---------------- the banks that quit ----------------
 {"ids": [61, 62], "k": ("THE TWIST", "Overdraft fee: $0"), "src": NCLC, "els": [
   {"t": "check", "x": 360, "y": 260, "w": 1200, "title": "NO OVERDRAFT FEES", "items": [["v", "Capital One"], ["v", "Citibank"], ["v", "Ally"], ["v", "American Express"]], "at": 0.6, "d": 0.05, "stagger": 0.35},
   pill("Top 20 banks: no NSF fees", 960, 900, at=1.3, d=0, style="cream", size=32),
 ]},
 {"ids": [63, 63], "k": ("BANK OF AMERICA", "Since 2022"), "src": "Bank of America overdraft terms, via Motley Fool Money (Sept 2026)", "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 38, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "BEFORE", "v": 35, "txt": "$35", "color": "dim"}, {"label": "NOW · MAX 2/DAY", "v": 10, "txt": "$10", "color": "red"}]},
 ]},
 {"ids": [64, 64], "k": ("IT'S A CHOICE", "Same coffee, different bank"), "ex": True, "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 42, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "NO-FEE BANK", "v": 5, "txt": "$5", "color": "cream"}, {"label": "$34-FEE BANK", "v": 39, "txt": "$39", "color": "red"}]},
 ]},
 # ---------------- other fees ----------------
 {"ids": [71, 72], "k": ("OUT-OF-NETWORK ATM", "Two fees, one withdrawal"), "src": BR, "els": [
   art("atm", 520, 520, 460, d=0.05, anim="pop", screen="$4.86", sub="FEE"),
   {"t": "rows", "x": 1000, "y": 330, "w": 760, "title": "WHO GETS IT", "rows": [["ATM owner", "$3.22"], ["Your bank", "$1.64", "red"]], "total": ["TOTAL · RECORD", "$4.86"], "at": 1, "d": 0, "stagger": 0.4},
 ]},
 {"ids": [73, 73], "k": ("TWICE A MONTH", "Our math"), "els": [
   {"t": "count", "from": 0, "to": 116.64, "fmt": "${:.0f}", "x": 960, "y": 430, "size": 260, "at": 0, "d": 0.05, "sub": "A YEAR · TO GET YOUR OWN CASH", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
 ]},
 {"ids": [74, 75], "k": ("MONTHLY FEES", "Bankrate, 2025"), "src": BR, "els": [
   {"t": "rows", "x": 220, "y": 260, "w": 800, "title": "INTEREST CHECKING", "rows": [["Monthly fee", "$15.65", "redval"], ["Balance to avoid it", "$10,705"]], "at": 0, "d": 0.05, "stagger": 0.4},
   {"t": "dots", "n": 100, "cols": 10, "r": 13, "gap": 36, "x": 1460, "y": 500, "hit": 47, "at": 1, "d": 0, "hit_at": 0.2, "fill_dur": 0.9},
   mono("47% OF BASIC CHECKING: FREE", 1460, 720, at=1, d=0.4, size=20, color="red2"),
 ]},
 # ---------------- the invisible fee ----------------
 {"ids": [81, 82], "k": ("THE INVISIBLE FEE", "Savings rates, Nov 2026"), "src": FDIC, "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 4.6, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 1.2,
    "items": [{"label": "NATIONAL AVERAGE", "v": 0.39, "txt": "0.39%", "color": "dim"}, {"label": "TOP ONLINE BANKS", "v": 4.2, "txt": "4%+", "color": "red"}]},
 ]},
 {"ids": [83, 83], "k": ("ON $10,000", "One year · our math at 0.39% vs 4.2%"), "src": FDIC, "els": [
   {"t": "bars", "x": 960, "y": 850, "h": 480, "vmax": 450, "bw": 240, "gap": 160, "at": 0, "d": 0.05, "stagger": 0.6,
    "items": [{"label": "AVERAGE", "v": 39, "txt": "$39", "color": "dim"}, {"label": "HIGH-YIELD", "v": 420, "txt": "$420", "color": "red"}],
    "delta": {"txt": "−$381", "sub": "LEFT ON THE TABLE", "pair": [0, 1]}, "delta_at": 0.6},
 ]},
 # ---------------- one number ----------------
 {"ids": [91, 91], "k": ("THE ONE NUMBER", ""), "src": RULE, "els": [
   {"t": "count", "from": 0, "to": 225, "fmt": "${:.0f}", "x": 960, "y": 470, "size": 340, "at": 0.3, "d": 0},
 ]},
 {"ids": [92, 92], "k": ("THE ONE NUMBER", "Per family that pays overdraft fees, per year"), "src": RULE, "els": [
   {"t": "count", "from": 225, "to": 225, "fmt": "${:.0f}", "x": 960, "y": 380, "size": 280, "at": 0, "d": 0.05},
   pill("The cap is gone. The moves aren't.", 960, 760, at=0.6, d=0, style="red", size=40),
 ]},
 # ---------------- what to do ----------------
 {"ids": [101, 101], "k": ("MOVE 1 OF 5", "Turn off debit & ATM overdraft"), "src": REGE, "els": [
   art("phone", 520, 520, 460, d=0.05, anim="pop", screen="OVERDRAFT", sub="OFF"),
   {"t": "rows", "x": 960, "y": 330, "w": 800, "title": "RESULT", "rows": [["Card short?", "declined"], ["Fee", "$0", "red"]], "at": 0.3, "d": 0, "stagger": 0.4},
 ]},
 {"ids": [102, 102], "k": ("MOVE 2 OF 5", "Alert + linked savings"), "els": [
   {"t": "check", "x": 360, "y": 300, "w": 1200, "title": "SET UP", "items": [["v", "Low-balance alert (e.g. under $50)"], ["v", "Link savings for overdraft transfers"]], "at": 0, "d": 0.05, "stagger": 0.5},
 ]},
 {"ids": [103, 103], "k": ("MOVE 3 OF 5", "Pick a no-overdraft-fee bank"), "src": NCLC, "els": [
   {"t": "check", "x": 360, "y": 260, "w": 1200, "title": "$0 OVERDRAFT FEES", "items": [["v", "Capital One · Citi · Ally"], ["v", "Many credit unions & online banks"]], "at": 0, "d": 0.05, "stagger": 0.5},
 ]},
 {"ids": [104, 104], "k": ("MOVE 4 OF 5", "Stop paying for cash and for the account"), "src": BR, "els": [
   art("atm", 520, 520, 420, d=0.05, anim="pop", screen="$0", sub="IN-NETWORK"),
   {"t": "check", "x": 960, "y": 300, "w": 800, "title": "CHECK", "items": [["v", "Your bank's ATMs / cash back"], ["v", "Free checking or direct deposit waiver"]], "at": 0.3, "d": 0, "stagger": 0.4},
 ]},
 {"ids": [105, 105], "k": ("MOVE 5 OF 5", "Move idle savings · ask for refunds"), "src": FDIC, "els": [
   {"t": "count", "from": 0, "to": 10, "fmt": "~{:.0f}×", "x": 620, "y": 430, "size": 240, "at": 0, "d": 0.05, "sub": "THE INTEREST", "subfont": "mono", "subsize": 24, "subcolor": "grey"},
   pill("Recent fee? Call and ask for a refund.", 1340, 520, at=0.6, d=0, style="cream", size=34),
 ]},
 # ---------------- next ----------------
 {"ids": [111, 111], "k": ("NEXT SUNDAY", "Episode 7"), "els": [
   {"t": "title", "txt": "The billions nobody spends", "y": 380, "size": 84, "at": 0.2, "d": 0, "sub": "Gift cards: who keeps the money?", "sub_t": 0.8},
   art("member_card", 960, 780, 300, at=0.5, d=0, anim="drop"),
 ]},
 {"ids": [112, 112], "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
]

END = {"hold": 14, "els": [
  {"t": "logo", "x": 190, "y": 250, "r": 80, "at": 0, "d": 0.1},
  mono("WATCH NEXT", 110, 760, at=0, d=0.5, color="red2", size=22, anchor="lm"),
  text("Why is rent\nso expensive?", 110, 800, at=0, d=0.6, size=46, font="xb", anchor="la", align="left"),
  {"t": "box", "x0": 1040, "y0": 180, "x1": 1820, "y1": 620, "at": 0, "d": 0.3},
  {"t": "box", "x0": 1040, "y0": 680, "x1": 1820, "y1": 960, "at": 0, "d": 0.4},
]}
