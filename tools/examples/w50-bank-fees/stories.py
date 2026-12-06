"""Week of Mon Dec 7 - Sun Dec 13, 2026 (W50), "The fees hiding in your bank account" (Episode 6 week). Built by the Sun Dec 6 run.
Mon = Wells Fargo $35 overdraft on a $5 coffee (W49 Day 7 TikTok promised "the $35 fee your bank charges on a $5 coffee").
🇵🇭 Wed BDO/BPI maintaining balance, Fri big-bank 0.0625% savings vs digital banks.
7 stories x (IG Reel hook A, IG trial hook B, TikTok hook C, YouTube Short hook D). Hook E is a spare."""
import os
D = os.path.dirname(os.path.abspath(__file__))
WK = "w50"; SERIES = "BANK FEE FILES"
def A(f, s=0.6, x=0.5, y=0.5, delay=None, **kw):
    d = dict(f=f, s=s, x=x, y=y)
    if kw: d["args"] = kw
    if delay is not None: d["delay"] = delay
    return d
def H(bg, head, hl, art, sub, say): return dict(bg=bg, head=head, hl=hl, hsize=128, art=art, sub=sub, dur=5, say=say)
def B(bg, head, hl, art, sub, say, dur=6): return dict(bg=bg, head=head, hl=hl, art=art, sub=sub, dur=dur, say=say)
def END(ig, tt, yt, src, say_ig, say_tt, say_yt):
    return dict(bg="ink", cta=True, end=ig, tt_end=tt, yt_end=yt, src=src, say=say_ig, tt_say=say_tt, yt_say=say_yt)
YT_END = "Every fee in your bank account: full episode Sunday."
YT_SAY = "Every fee hiding in your bank account. The full episode drops Sunday."
WF = "Wells Fargo fee summary (eff. Jul 28, 2026)"
S = []

# 1. Mon Dec 7 - Wells Fargo $35 overdraft on a $5 coffee
S.append(dict(n=1, date="2026-12-07", slug="wells-fargo-35-overdraft-coffee", file="Wells Fargo Can Charge 35 Dollars for a 5 Dollar Coffee",
 hooks=[("outrage", "$5 coffee. $35 bank fee.", "Five dollar coffee. Thirty-five dollar bank fee."),
        ("surprise", "Wells Fargo: $105 for being $5 short.", "Be five dollars short at Wells Fargo, and it can cost you a hundred and five."),
        ("fear", "Your card said yes. That cost $35.", "Your card said yes. That yes cost thirty-five dollars."),
        ("desire", "One setting makes this fee $0.", "One setting turns this fee into zero."),
        ("ego", "Chase won't charge this. Wells Fargo will.", "Chase won't charge you for this coffee. Wells Fargo will.")],
 A=H("cream", "$5 coffee. $35 bank FEE.", ["FEE."], [A("coffee", 0.62, price="$5", fee="+$35")], "Wells Fargo overdraft fee, per item. " + WF + ".", "Five dollar coffee. Thirty-five dollar bank fee."),
 B=H("ink", "$5 short. $105 in FEES.", ["FEES."], [A("coffee", 0.6, price="$5", fee="×3")], "Wells Fargo: $35 per item, up to 3 a business day.", "Be five dollars short at Wells Fargo, and it can cost you a hundred and five."),
 C=H("yellow", "Your card said YES. That cost $35.", ["YES."], [A("phone", 0.6, screen="APPROVED", sub="+$35 FEE")], WF + ".", "Your card said yes. That yes cost thirty-five dollars."),
 D=H("red", "One setting makes this fee $0.", ["$0."], [A("phone", 0.6, screen="OVERDRAFT", sub="OFF")], "Debit & ATM overdraft needs your opt-in (Reg E, 2010).", "One setting turns this fee into zero."),
 body=[B("ink", "Wells Fargo: $35 per OVERDRAFT.", ["OVERDRAFT."], [A("price_tag", 0.6, txt="$35", small="PER ITEM")], WF + ".", "At Wells Fargo, every purchase that overdraws your account can cost thirty-five dollars."),
       B("cream", "Up to 3 a day = $105.", ["$105."], [A("receipt", 0.62, rows=(("Coffee", "$35"), ("Lunch", "$35"), ("Gas", "$35")), total=("FEES", "$105"), title="ONE DAY")], "Max 3 fees per business day. Example purchases.", "Up to three a day. Coffee, lunch, gas: a hundred and five dollars in fees."),
       B("yellow", "Average fee: $26.77.", ["$26.77."], [A("bars2", 0.6, a="$35", b="$26.77", la="WELLS", lb="AVERAGE", ha=1.0, hb=0.76)], "Bankrate Checking Account & ATM Fee Study, Sept 2025.", "The average overdraft fee in America is twenty-six seventy-seven. Wells is above it."),
       B("red", "Twist: Chase skips a $5 coffee.", ["$5"], [A("coffee", 0.6, price="$5", fee="$0")], "Chase: no fee on items of $5 or less, or if overdrawn $50 or less.", "The twist: Chase skips purchases of five dollars or less. Same coffee, no fee."),
       B("ink", "You probably said YES to this.", ["YES"], [A("checklist", 0.62, rows=("DEBIT OVERDRAFT", "ATM OVERDRAFT", "OPTED IN?"), title="ACCOUNT OPENING")], "Banks need your opt-in for debit & ATM overdraft fees (Reg E, 2010).", "And for debit cards, the bank needs your yes. Many people gave it at account opening."),
       B("cream", "Turn it OFF. Get declined, not fined.", ["OFF."], [A("phone", 0.6, screen="OVERDRAFT", sub="OFF")], "In your bank app, or one phone call.", "The fix: turn off debit overdraft. Your card gets declined instead of fined."),
       END("Save this + send it to a friend who banks with Wells.", "Part 2 tomorrow: the savings account that paid 0.3% while its twin paid 4.35%.", YT_END,
           "Sources: Wells Fargo fee summary (Jul 2026) · Chase fee page (Dec 2026) · Bankrate (Sept 2025) · Reg E", "Save this, and send it to a friend who banks with Wells Fargo.", "Part two tomorrow: the savings account that paid point three percent while its twin paid four point three five.", YT_SAY)],
 ig="$5 coffee. $35 bank fee. ☕\n\nAt Wells Fargo, every purchase that overdraws your account can cost $35, up to 3 times a business day. Coffee, lunch, gas: $105 in fees in one day.\n\nThe average overdraft fee in the US is $26.77 (Bankrate, 2025). The twist: Chase doesn't charge on items of $5 or less, or if you're overdrawn by $50 or less. Same coffee, no fee.\n\nFor debit cards and ATMs, the bank needs your opt-in before it can charge overdraft fees. Many people said yes at account opening without noticing.\n\nThe fix: turn off debit overdraft in your bank app (or one phone call). Your card gets declined instead of fined.\n\nOverdraft: on or off on your card right now? 👇 Send this to a friend who banks with Wells.\n\nSources: Wells Fargo Everyday Checking fee summary (effective Jul 28, 2026), Chase Total Checking fees (Dec 2026), Bankrate (Sept 10, 2025), Regulation E (2010). Example purchases.\n\n#overdraft #bankfees #wellsfargo #moneytips #thecostnerd",
 tt="Wells Fargo overdraft fee $35 on a $5 coffee, up to 3 a day ☕ Overdraft on or off on your card? 👇 #overdraft #bankfees #moneytok #wellsfargo",
 yt=("Wells Fargo Can Charge $35 for a $5 Coffee", "$5 Short at Your Bank? That's $105", "Turn Off This Setting Before Your Next Coffee")))

# 2. Tue Dec 8 - Capital One 360 Savings vs 360 Performance Savings
S.append(dict(n=2, date="2026-12-08", slug="capital-one-savings-twin", file="Same Bank Two Savings Accounts - One Paid 14x More",
 hooks=[("outrage", "Same bank: 0.30% vs 4.35%.", "Same bank. One savings account paid point three percent. Its twin paid four thirty-five."),
        ("surprise", "Capital One paid $425M over THIS.", "Capital One paid four hundred twenty-five million over this savings account."),
        ("fear", "Your 'high-yield' savings may not be.", "Your high-yield savings account may not be high-yield anymore."),
        ("desire", "$10,000 earned $30. Its twin: $435.", "Ten thousand dollars earned thirty. In the twin account, four thirty-five."),
        ("urgency", "Check your savings rate TONIGHT.", "Check your savings rate tonight. Here's why.")],
 A=H("cream", "Same bank: 0.30% vs 4.35%.", ["4.35%."], [A("bars2", 0.62, a="0.30%", b="4.35%", la="OLD", lb="NEW", ha=0.07, hb=1.0)], "Capital One rates, Dec 2023 (Fast Company, Apr 2026).", "Same bank. One savings account paid point three percent. Its twin paid four thirty-five."),
 B=H("ink", "Capital One paid $425M over THIS.", ["THIS."], [A("money_stack", 0.6, label="$425M")], "Class settlement, final approval Apr 20, 2026.", "Capital One paid four hundred twenty-five million over this savings account."),
 C=H("yellow", "Your 'high-yield' savings may NOT be.", ["NOT"], [A("phone", 0.6, screen="0.30%", sub="APY")], "Capital One 360 Savings, Dec 2023.", "Your high-yield savings account may not be high-yield anymore."),
 D=H("red", "$10,000 earned $30. Its twin: $435.", ["$435."], [A("money_stack", 0.6, label="$435")], "One year at 0.30% vs 4.35%. Our math.", "Ten thousand dollars earned thirty. In the twin account, four thirty-five."),
 body=[B("ink", "Capital One had TWO savings accounts.", ["TWO"], [A("bars2", 0.6, a="360", b="PERF.", la="OLD", lb="NEW", ha=1.0, hb=1.0)], "360 Savings and 360 Performance Savings.", "Capital One had two online savings accounts. Same bank, same insurance."),
       B("cream", "Old one: 0.30%. New one: 4.35%.", ["4.35%."], [A("bars2", 0.6, a="0.30%", b="4.35%", la="OLD", lb="NEW", ha=0.07, hb=1.0)], "Rates in Dec 2023, per Fast Company (Apr 2026).", "As rates rose, the new one paid four thirty-five. The old one stayed at point three."),
       B("yellow", "$10K: $30 vs $435 a YEAR.", ["YEAR."], [A("receipt", 0.62, rows=(("At 0.30%", "$30"), ("At 4.35%", "$435")), total=("MISSED", "$405"), title="$10,000 · 1 YEAR")], "Our math, simple interest.", "On ten thousand dollars, that's thirty a year versus four thirty-five."),
       B("red", "Regulators said: $2B in lost interest.", ["$2B"], [A("gavel", 0.6)], "CFPB lawsuit (Jan 2025, later dropped) · NY AG suit (May 2025).", "Regulators said customers lost more than two billion dollars in interest."),
       B("ink", "Twist: $425M back, AUTOMATICALLY.", ["AUTOMATICALLY."], [A("money_stack", 0.6, label="$425M")], "Final approval Apr 20, 2026; both accounts now pay the same rate.", "The twist: a four hundred twenty-five million settlement, paid automatically, and now both accounts pay the same."),
       B("cream", "Check your APY. Under 3%? MOVE it.", ["MOVE"], [A("magnifier", 0.6, txt="APY?")], "Look up your rate in the app. Many online banks pay ~3–4% (Dec 2026).", "The fix: open your app, find your savings rate. Under three percent? Move it."),
       END("Save this + send it to someone with savings at a big bank.", "Part 2 tomorrow: 🇵🇭 the ₱300 fee for having too little in your account.", YT_END,
           "Sources: Fast Company (Apr 24, 2026) · NY AG (Jan 12, 2026) · NBC Washington (Apr 27, 2026) · our math", "Save this, and send it to someone with savings at a big bank.", "Part two tomorrow: in the Philippines, the three hundred peso fee for having too little in your account.", YT_SAY)],
 ig="Same bank. One savings account paid 0.30%. Its twin paid 4.35%. 🏦\n\nCapital One ran two online savings accounts: the older 360 Savings and the newer 360 Performance Savings. In Dec 2023 the new one paid 4.35% and the old one 0.30%. On $10,000, that's about $30 a year vs $435 (our math).\n\nRegulators said customers lost more than $2 billion in interest. The CFPB sued in Jan 2025 and dropped the case; New York's attorney general sued in May 2025. A class settlement of $425 million got final approval on Apr 20, 2026, paid automatically to eligible customers, and both accounts now pay the same rate.\n\nThe fix: open your banking app and look up your savings APY. Under 3%? Many online banks pay more, with the same FDIC insurance.\n\nWhat does your savings account pay: under 1%, 1–3%, or over 3%? 👇 Send this to someone with savings at a big bank.\n\nSources: Fast Company (Apr 24, 2026), NY Attorney General (Jan 12, 2026), NBC Washington (Apr 27, 2026). Our math.\n\n#savings #highyieldsavings #capitalone #moneytips #thecostnerd",
 tt="Capital One 360 Savings 0.30% vs Performance 4.35%: $425M settlement 🏦 What does your savings pay? 👇 #savings #capitalone #moneytok #banktok",
 yt=("Same Bank, Two Savings Accounts: 0.30% vs 4.35%", "Capital One Paid $425M Over This Savings Account", "$10,000 Earned $30. Its Twin Earned $435")))

# 3. Wed Dec 9 - 🇵🇭 BDO/BPI maintaining balance fee vs basic deposit account
S.append(dict(n=3, date="2026-12-09", slug="bdo-bpi-maintaining-balance", file="Your Bank Charges 300 Pesos for Having Too Little Money", ph=True,
 hooks=[("outrage", "Too little money? That's ₱300.", "Too little money in your account? Your bank charges three hundred pesos."),
        ("surprise", "BDO wants ₱2,000. The BSP says ₱100 is enough.", "Your bank wants two thousand pesos. The central bank says a hundred is enough."),
        ("fear", "Your old account is eating itself.", "That old account you forgot? It may be eating itself."),
        ("desire", "A bank account with NO maintaining balance.", "There's a bank account with no maintaining balance at all."),
        ("ego", "Ask for this account. Most people don't know it.", "Ask for this account by name. Most people don't know it exists.")],
 A=H("cream", "Too little money? That's ₱300.", ["₱300."], [A("stamp", 0.6, txt="−₱300")], "BDO ATM Savings (bdo.com.ph, Dec 2026) · BPI Regular Savings.", "Too little money in your account? Your bank charges three hundred pesos."),
 B=H("ink", "Bank wants ₱2,000. BSP says ₱100.", ["₱100."], [A("bars2", 0.6, a="₱2,000", b="₱100", la="BDO ADB", lb="BASIC ACCT", ha=1.0, hb=0.05)], "BDO ATM Savings · BSP Circular 992 (2018).", "Your bank wants two thousand pesos. The central bank says a hundred is enough."),
 C=H("yellow", "Your old account is EATING itself.", ["EATING"], [A("phone", 0.6, screen="₱1,700", sub="−₱300")], "Below-minimum fee after 2 months in a row. Example balance.", "That old account you forgot? It may be eating itself."),
 D=H("red", "An account with NO maintaining balance.", ["NO"], [A("stamp", 0.6, txt="₱0 ADB")], "BSP Circular 992: basic deposit account.", "There's a bank account with no maintaining balance at all."),
 body=[B("ink", "BDO: keep ₱2,000. BPI: ₱3,000.", ["₱3,000."], [A("bars2", 0.6, a="₱2,000", b="₱3,000", la="BDO", lb="BPI", ha=0.67, hb=1.0)], "Minimum monthly ADB, regular savings (bank sites, Dec 2026).", "BDO wants an average daily balance of two thousand pesos. BPI, three thousand."),
       B("cream", "2 months below? −₱300.", ["−₱300."], [A("calendar", 0.6, top="2 MONTHS", big="₱300")], "BDO ATM Savings fee terms.", "Fall below it two months in a row, and the bank takes three hundred pesos."),
       B("yellow", "₱1,700 → ₱1,400 → ₱1,100…", ["₱1,100…"], [A("receipt", 0.62, rows=(("Balance", "₱1,700"), ("Fee", "−₱300")), total=("LEFT", "₱1,400"), title="BELOW ADB")], "Example balance. A low balance can keep shrinking.", "So a small balance can keep shrinking, fee after fee."),
       B("red", "Twist: a ₱100 account EXISTS.", ["EXISTS."], [A("stamp", 0.6, txt="₱100")], "BSP Circular 992 (2018): ₱100 or less to open.", "The twist: the central bank created a basic deposit account. A hundred pesos or less to open."),
       B("ink", "No maintaining balance. No dormancy fee.", ["No"], [A("checklist", 0.62, rows=("₱0 MAINTAINING", "NO DORMANCY FEE", "UP TO ₱50,000"), title="BASIC DEPOSIT")], "BSP Circular 992; balance cap ₱50,000.", "No maintaining balance, no dormancy fee, for balances up to fifty thousand."),
       B("cream", "Ask: 'Basic Deposit Account, please.'", ["Basic"], [A("magnifier", 0.6, txt="BASIC")], "Ask your bank which account it offers under Circular 992.", "The fix: at your bank, ask for a basic deposit account by name."),
       END("Save this + send it sa kaibigang laging may ₱300 na bawas.", "Part 2 tomorrow: the $4.86 it costs to get your own cash.", YT_END,
           "Sources: BDO & BPI savings pages (Dec 2026) · BSP Circ. 992 (2018) & 928 (2016)", "Save this, and send it to the friend who keeps losing three hundred pesos.", "Part two tomorrow: the four eighty-six it costs to get your own cash.", YT_SAY)],
 ig="Too little money in your account? Your bank charges ₱300 🏦🇵🇭\n\nBDO's ATM Savings needs an average daily balance of ₱2,000; BPI's Regular Savings, ₱3,000. Stay below the minimum for 2 months in a row and the bank deducts ₱300. On a small balance, that can keep shrinking it, fee after fee. After 5 years with no activity and a balance below the minimum, banks may also charge a dormancy fee of up to ₱30 a month (BSP Circular 928).\n\nThe twist: the BSP created a \"basic deposit account\" (Circular 992, 2018): ₱100 or less to open, no maintaining balance, no dormancy fee, for balances up to ₱50,000.\n\nThe fix: ask your bank for a basic deposit account by name.\n\nNa-bawasan ka na ba ng ₱300: oo, hindi, o hindi ko alam? 👇 Send this sa kaibigang laging may bawas.\n\nSources: BDO ATM Savings and BPI Regular Savings pages (Dec 2026); BSP Circular 992 (2018) and 928 (2016). Example balance. General information, not financial advice.\n\n#bdo #bpi #pinoymoney #ipon #thecostnerd",
 tt="Maintaining balance fee ₱300 BDO BPI: ask for a basic deposit account (₱100) 🏦 Na-bawasan ka na ba? 👇 #pinoymoney #bdo #bpi #ipon",
 yt=("Your Bank Charges ₱300 for Having Too Little", "Bank Wants ₱2,000. The BSP Says ₱100", "The Bank Account With No Maintaining Balance")))

# 4. Thu Dec 10 - ATM fees ($4.86, Chase/Wells $3)
S.append(dict(n=4, date="2026-12-10", slug="atm-fee-486-record", file="It Costs 4.86 to Get Your Own Cash - A Record",
 hooks=[("outrage", "$4.86 to get your OWN cash.", "Four eighty-six. To get your own cash."),
        ("surprise", "One ATM. TWO fees.", "One ATM withdrawal. Two separate fees."),
        ("fear", "Twice a month = $116 a year.", "Twice a month, that's a hundred sixteen dollars a year."),
        ("desire", "Get cash for $0. Here's where.", "Get your cash for zero dollars. Here's where."),
        ("ego", "Chase and Wells charge $3 FIRST.", "Chase and Wells Fargo charge three dollars before the ATM even does.")],
 A=H("cream", "$4.86 to get your OWN cash.", ["OWN"], [A("atm", 0.62, screen="$4.86", sub="FEES")], "Average out-of-network ATM fee, a record (Bankrate, Sept 2025).", "Four eighty-six. To get your own cash."),
 B=H("ink", "One ATM. TWO fees.", ["TWO"], [A("atm", 0.6, screen="2 FEES", sub="$3.22 + $1.64")], "Bankrate, Sept 2025.", "One ATM withdrawal. Two separate fees."),
 C=H("yellow", "Twice a month = $116 a YEAR.", ["YEAR."], [A("money_stack", 0.6, label="$116")], "$4.86 × 24. Our math.", "Twice a month, that's a hundred sixteen dollars a year."),
 D=H("red", "Get cash for $0. Here's WHERE.", ["WHERE."], [A("atm", 0.6, screen="$0", sub="FEE")], "Bankrate, Sept 2025.", "Get your cash for zero dollars. Here's where."),
 body=[B("ink", "Fee 1: the ATM owner, $3.22.", ["$3.22."], [A("atm", 0.6, screen="$3.22", sub="SURCHARGE")], "Average ATM-owner surcharge (Bankrate, Sept 2025).", "Fee one: the ATM's owner charges you about three twenty-two."),
       B("cream", "Fee 2: YOUR bank, $1.64.", ["YOUR"], [A("phone", 0.6, screen="−$1.64", sub="YOUR BANK")], "Average fee from your own bank (Bankrate, Sept 2025).", "Fee two: your own bank charges you for using someone else's machine."),
       B("yellow", "Chase & Wells Fargo: $3.", ["$3."], [A("bars2", 0.6, a="$3", b="$1.64", la="CHASE/WELLS", lb="AVERAGE", ha=1.0, hb=0.55)], "Chase fee page (Dec 2026) · Wells Fargo fee summary (Jul 2026).", "At Chase and Wells Fargo, that second fee is three dollars. Abroad, five."),
       B("red", "Record high, 3 YEARS running.", ["YEARS"], [A("calendar", 0.6, top="RECORD", big="3 YRS")], "Bankrate: highest ever for the 3rd year in a row.", "And it's a record high, three years in a row."),
       B("ink", "Twist: cash back at checkout is FREE.", ["FREE."], [A("receipt", 0.62, rows=(("Groceries", "$32"), ("Cash back", "$40")), total=("FEE", "$0"), title="CHECKOUT")], "Most big grocery & drug stores. Some charge for small amounts.", "The twist: cash back at a store checkout is usually free."),
       B("cream", "Use YOUR bank's ATM or cash back.", ["YOUR"], [A("atm", 0.6, screen="$0", sub="IN-NETWORK")], "Your bank app's ATM finder shows free machines.", "The fix: use your bank's own ATMs, or get cash back with your groceries."),
       END("Save this + send it to the friend who always uses the bar ATM.", "Part 2 tomorrow: 🇵🇭 why ₱100,000 at a big bank earns ₱50 a year.", YT_END,
           "Sources: Bankrate ATM Fee Study (Sept 10, 2025) · Chase (Dec 2026) · Wells Fargo (Jul 2026) · our math", "Save this, and send it to the friend who always uses the bar ATM.", "Part two tomorrow: in the Philippines, why a hundred thousand pesos at a big bank earns fifty pesos a year.", YT_SAY)],
 ig="It costs $4.86 to get your own cash 🏧\n\nUsing an ATM outside your bank's network now costs $4.86 on average, a record for the third year in a row (Bankrate, Sept 2025). It's two fees: about $3.22 to the ATM's owner and $1.64 to your own bank. At Chase and Wells Fargo, your bank's part is $3 in the US and $5 abroad.\n\nTwice a month, that's about $116 a year (our math).\n\nThe twist: cash back at a store checkout is usually free.\n\nThe fix: use your own bank's ATMs (the app's ATM finder shows them) or ask for cash back with your groceries.\n\nWhere do you get cash: your bank's ATM, any ATM, or cash back? 👇 Send this to the friend who always uses the bar ATM.\n\nSources: Bankrate Checking Account & ATM Fee Study (Sept 10, 2025); Chase Total Checking fees (Dec 2026); Wells Fargo Everyday Checking fee summary (Jul 2026).\n\n#atmfees #bankfees #moneytips #personalfinance #thecostnerd",
 tt="ATM fees 2026: $4.86 average, a record. Two fees per withdrawal 🏧 Where do you get cash? 👇 #atm #bankfees #moneytok #personalfinance",
 yt=("It Costs $4.86 to Get Your Own Cash", "One ATM Withdrawal. Two Fees.", "Get Cash for $0: Here's Where")))

# 5. Fri Dec 11 - 🇵🇭 Big-bank savings 0.0625% vs digital banks
S.append(dict(n=5, date="2026-12-11", slug="ph-bank-interest-0625", file="100000 Pesos at a Big Bank Earns 50 Pesos a Year", ph=True,
 hooks=[("outrage", "₱100,000 in BDO earns ₱50 a year.", "A hundred thousand pesos in a big bank savings account earns fifty pesos a year."),
        ("surprise", "0.0625% vs 3%: 48 times more.", "Point zero six two five percent, versus three. That's forty-eight times more."),
        ("fear", "Inflation eats your ipon faster.", "Your ipon is losing to inflation, every single month."),
        ("desire", "Same ₱100,000. ₱2,400 a year.", "Same hundred thousand. Two thousand four hundred pesos a year."),
        ("ego", "Your bank pays less than a bottle of water.", "Your bank pays you less than a bottle of water a month.")],
 A=H("cream", "₱100,000 in a big bank: ₱50 a YEAR.", ["YEAR."], [A("money_stack", 0.6, label="₱50")], "BDO & BPI regular savings 0.0625% (Dec 2026), after 20% tax. Our math.", "A hundred thousand pesos in a big bank savings account earns fifty pesos a year."),
 B=H("ink", "0.0625% vs 3%: 48× MORE.", ["MORE."], [A("bars2", 0.6, a="0.0625%", b="3%", la="BIG BANK", lb="DIGITAL", ha=0.03, hb=1.0)], "BDO/BPI pages · PesoHub digital bank rates (Nov 4, 2026).", "Point zero six two five percent, versus three. That's forty-eight times more."),
 C=H("yellow", "Inflation eats your IPON.", ["IPON."], [A("money_stack", 0.6, label="0.06%")], "BDO/BPI regular savings rate, Dec 2026.", "Your ipon is losing to inflation, every single month."),
 D=H("red", "Same ₱100,000: ₱2,400 a year.", ["₱2,400"], [A("money_stack", 0.6, label="₱2,400")], "3% digital bank rate, after 20% tax. Our math.", "Same hundred thousand. Two thousand four hundred pesos a year."),
 body=[B("ink", "BDO & BPI pay 0.0625%.", ["0.0625%."], [A("phone", 0.6, screen="0.0625%", sub="PER YEAR")], "Regular savings, balances ₱5,000+ (bank sites, Dec 2026).", "BDO and BPI regular savings pay point zero six two five percent a year."),
       B("cream", "₱100,000 → ₱62.50. Minus TAX.", ["TAX."], [A("receipt", 0.62, rows=(("Interest", "₱62.50"), ("20% tax", "−₱12.50")), total=("YOU GET", "₱50"), title="1 YEAR")], "20% final withholding tax on deposit interest. Our math.", "On a hundred thousand, that's sixty-two fifty. Then a twenty percent tax. Fifty pesos."),
       B("yellow", "Digital banks: ~3% to 3.8%.", ["3.8%."], [A("bars2", 0.6, a="3%", b="3.8%", la="MAYA/GOTYME", lb="TOP RATE", ha=0.79, hb=1.0)], "Base rates: OwnBank up to 3.80%, MariBank & Tonik 3.25%, Maya & GoTyme 3% (PesoHub, Nov 4, 2026).", "Licensed digital banks pay about three to three point eight percent."),
       B("red", "Same ₱100K: ₱2,400 after tax.", ["₱2,400"], [A("bars2", 0.6, a="₱50", b="₱2,400", la="BIG BANK", lb="AT 3%", ha=0.02, hb=1.0)], "Our math, after 20% tax.", "Same hundred thousand: two thousand four hundred pesos, after tax."),
       B("ink", "Twist: SAME ₱1M PDIC cover.", ["SAME"], [A("stamp", 0.6, txt="₱1M")], "PDIC coverage raised to ₱1M per depositor per bank, Mar 15, 2025.", "The twist: licensed digital banks have the same deposit insurance. Up to one million pesos."),
       B("cream", "Keep bills money. MOVE the ipon.", ["MOVE"], [A("magnifier", 0.6, txt="3%+")], "Keep a spending account; move savings you won't touch.", "The fix: keep your bills money where it is, and move the ipon you won't touch."),
       END("Save this + send it sa kaibigang nag-iipon sa big bank.", "Part 2 tomorrow: the checking fee Wells Fargo just raised 50%.", YT_END,
           "Sources: BDO & BPI pages (Dec 2026) · PesoHub (Nov 4, 2026) · PDIC/Inquirer (Mar 2025) · PwC PH · our math", "Save this, and send it to the friend saving at a big bank.", "Part two tomorrow: the checking fee Wells Fargo just raised fifty percent.", YT_SAY)],
 ig="₱100,000 in a big bank savings account earns about ₱50 a year 🏦🇵🇭\n\nBDO and BPI regular savings pay 0.0625% a year (on balances of ₱5,000+). On ₱100,000 that's ₱62.50, and after the 20% final tax on deposit interest, ₱50 (our math).\n\nLicensed digital banks pay about 3% to 3.8% base (Nov 2026): OwnBank up to 3.80%, MariBank and Tonik 3.25%, Maya and GoTyme 3%. Same ₱100,000 at 3% = about ₱2,400 a year after tax. Promo rates are higher but capped and temporary.\n\nThe twist: since Mar 15, 2025, PDIC insures up to ₱1 million per depositor per bank, licensed digital banks included.\n\nThe fix: keep your bills money in your regular account, and move the ipon you won't touch to a higher-rate account.\n\nSaan ang ipon mo: big bank, digital bank, o alkansya? 👇 Send this sa kaibigang nag-iipon sa big bank.\n\nSources: BDO and BPI savings pages (Dec 2026); PesoHub digital bank rates (Nov 4, 2026); PDIC via Inquirer (Mar 2025); PwC Philippines (Jul 2025). Our math. General information, not investment advice.\n\n#ipon #pinoymoney #digitalbank #savings #thecostnerd",
 tt="Savings interest Philippines: BDO BPI 0.0625% vs digital banks 3% 🏦 Saan ang ipon mo? 👇 #ipon #pinoymoney #digitalbank #savings",
 yt=("₱100,000 at a Big Bank Earns ₱50 a Year", "0.0625% vs 3%: Your Bank Pays 48× Less", "Same ₱1M Insurance, 48× the Interest")))

# 6. Sat Dec 12 - Wells Fargo monthly fee $10 -> $15
S.append(dict(n=6, date="2026-12-12", slug="wells-fargo-monthly-fee-15", file="Wells Fargo Raised Its Checking Fee 50 Percent",
 hooks=[("outrage", "Wells Fargo: $10 → $15 a MONTH.", "Wells Fargo raised its checking fee from ten dollars to fifteen."),
        ("surprise", "Your checking account costs $180 a year.", "Your checking account can cost a hundred eighty dollars a year."),
        ("fear", "The waiver just got 3× HARDER.", "The way to skip the fee just got three times harder."),
        ("desire", "Half of checking accounts are FREE.", "Almost half of basic checking accounts are free."),
        ("urgency", "Check your statement for THIS line.", "Check your statement for this one line.")],
 A=H("cream", "Wells Fargo: $10 → $15 a MONTH.", ["MONTH."], [A("price_tag", 0.6, txt="$15", small="WAS $10")], "Everyday Checking, effective Nov 29, 2025 (WTOP · Wells Fargo).", "Wells Fargo raised its checking fee from ten dollars to fifteen."),
 B=H("ink", "Your checking costs $180 a YEAR.", ["YEAR."], [A("money_stack", 0.6, label="$180")], "$15 × 12. Our math.", "Your checking account can cost a hundred eighty dollars a year."),
 C=H("yellow", "The waiver just got 3× HARDER.", ["HARDER."], [A("bars2", 0.6, a="$500", b="$1,500", la="OLD MIN", lb="NEW MIN", ha=0.33, hb=1.0)], "Minimum daily balance waiver, Nov 2025.", "The way to skip the fee just got three times harder."),
 D=H("red", "Half of checking accounts are FREE.", ["FREE."], [A("pie", 0.6, frac=0.47, label="47%")], "Bankrate checking survey, Sept 2025.", "Almost half of basic checking accounts are free."),
 body=[B("ink", "Everyday Checking: now $15.", ["$15."], [A("price_tag", 0.6, txt="$15", small="PER MONTH")], WF + ".", "Wells Fargo's Everyday Checking fee is now fifteen dollars a month."),
       B("cream", "Was $10. Up 50%.", ["50%."], [A("bars2", 0.6, a="$10", b="$15", la="BEFORE", lb="NOW", ha=0.67, hb=1.0)], "Effective Nov 29, 2025 (WTOP, Oct 2025).", "It was ten. That's a fifty percent raise."),
       B("yellow", "Balance waiver: $500 → $1,500.", ["$1,500."], [A("calendar", 0.6, top="MIN BALANCE", big="$1,500")], "Minimum daily balance to skip the fee.", "And the minimum balance to skip it tripled, from five hundred to fifteen hundred."),
       B("red", "Chase charges $15 too.", ["$15"], [A("bars2", 0.6, a="$15", b="$15", la="WELLS", lb="CHASE", ha=1.0, hb=1.0)], "Chase Total Checking (Dec 2026).", "Chase Total Checking is fifteen too."),
       B("ink", "Twist: $500 in deposits = $0 fee.", ["$0"], [A("phone", 0.6, screen="$500 IN", sub="FEE $0")], "Both banks waive it with $500+ in monthly deposits.", "The twist: at both banks, five hundred dollars of deposits a month waives it."),
       B("cream", "Direct deposit, or a FREE account.", ["FREE"], [A("magnifier", 0.6, txt="$0/MO")], "47% of basic checking accounts are free (Bankrate, Sept 2025).", "The fix: route your paycheck there, or switch to a free account."),
       END("Save this + check your last statement tonight.", "Part 2 tomorrow: the $5 cap on overdraft fees that vanished.", YT_END,
           "Sources: Wells Fargo fee summary (Jul 2026) · WTOP (Oct 2025) · Chase (Dec 2026) · Bankrate (Sept 2025)", "Save this, and check your last statement tonight.", "Part two tomorrow: the five dollar cap on overdraft fees that vanished.", YT_SAY)],
 ig="Wells Fargo raised its checking fee 50% 💳\n\nWells Fargo's Everyday Checking monthly fee went from $10 to $15 on Nov 29, 2025, and the minimum daily balance to skip it tripled, from $500 to $1,500. That's up to $180 a year (our math). Chase Total Checking is $15 a month too.\n\nThe twist: both waive it if you get $500 or more in deposits a month, and 47% of basic checking accounts don't charge a monthly fee at all (Bankrate, 2025).\n\nThe fix: route your paycheck to the account, or switch to free checking.\n\nDo you pay a monthly checking fee: yes, no, or no idea? 👇 Check your last statement tonight.\n\nSources: Wells Fargo Everyday Checking fee summary (effective Jul 28, 2026); WTOP (Oct 2025); Chase Total Checking fees (Dec 2026); Bankrate checking survey (Sept 10, 2025).\n\n#bankfees #wellsfargo #checkingaccount #moneytips #thecostnerd",
 tt="Wells Fargo monthly fee $15 (was $10): how to waive it 💳 Do you pay a checking fee? 👇 #bankfees #wellsfargo #moneytok #personalfinance",
 yt=("Wells Fargo Raised Its Checking Fee 50%", "Your Checking Account Costs $180 a Year", "Half of Checking Accounts Are Free. Is Yours?")))

# 7. Sun Dec 13 - the $5 overdraft cap (Episode 6 day)
S.append(dict(n=7, date="2026-12-13", slug="five-dollar-overdraft-cap-gone", file="The 5 Dollar Overdraft Cap That Vanished",
 hooks=[("outrage", "A $5 cap on overdraft fees. GONE.", "There was a five dollar cap on overdraft fees. It's gone."),
        ("surprise", "Overdraft fees: a 4-year HIGH.", "Overdraft fees just hit a four-year high."),
        ("fear", "$1.6 BILLION in 3 months.", "One point six billion dollars in overdraft fees, in three months."),
        ("desire", "$225 a year back. Without the rule.", "Get the two hundred twenty-five dollars back yourself."),
        ("ego", "Capital One charges $0. Why does yours?", "Capital One charges zero. Why does your bank charge thirty-five?")],
 A=H("cream", "A $5 cap on overdraft fees. GONE.", ["GONE."], [A("stamp", 0.6, txt="VOID")], "CFPB rule Dec 12, 2024 · repealed, signed May 9, 2025.", "There was a five dollar cap on overdraft fees. It's gone."),
 B=H("ink", "Overdraft fees: a 4-year HIGH.", ["HIGH."], [A("calendar", 0.6, top="4-YEAR", big="HIGH")], "Reuters/KBRA via IBTimes, Nov 13, 2026.", "Overdraft fees just hit a four-year high."),
 C=H("yellow", "$1.6 BILLION in 3 months.", ["BILLION"], [A("money_stack", 0.6, label="$1.6B")], "US bank overdraft fees, Q3 2026 (Reuters/KBRA).", "One point six billion dollars in overdraft fees, in three months."),
 D=H("red", "Capital One: $0. Why does YOURS charge?", ["YOURS"], [A("atm", 0.6, screen="$0", sub="OVERDRAFT")], "NCLC issue brief, Jun 2026.", "Capital One charges zero. Why does your bank charge thirty-five?"),
 body=[B("ink", "Dec 2024: a $5 CAP.", ["CAP."], [A("price_tag", 0.6, txt="$5", small="MAX FEE")], "CFPB final rule, Dec 12, 2024: banks over $10B in assets.", "In December twenty twenty-four, the CFPB capped overdraft fees at big banks at five dollars."),
       B("cream", "Families saved: $225 a YEAR.", ["YEAR."], [A("money_stack", 0.6, label="$225")], "CFPB estimate per household that pays overdraft fees.", "It estimated families who pay these fees would save two hundred twenty-five dollars a year."),
       B("yellow", "May 2025: thrown OUT.", ["OUT."], [A("calendar", 0.6, top="REPEALED", big="MAY 9")], "Congressional Review Act; Senate 54–48, House 217–211; signed May 9, 2025.", "In May twenty twenty-five, Congress threw it out before it ever started."),
       B("red", "Q3 2026: $1.6B. 4-year HIGH.", ["HIGH."], [A("money_stack", 0.6, label="$1.6B")], "Reuters/KBRA via IBTimes (Nov 13, 2026): +9.4% on the quarter.", "Now overdraft fees are at a four-year high. One point six billion in a quarter."),
       B("ink", "Twist: Capital One, Citi, Ally: $0.", ["$0."], [A("checklist", 0.62, rows=("CAPITAL ONE", "CITI", "ALLY"), title="$0 OVERDRAFT")], "NCLC issue brief, Jun 2026.", "The twist: Capital One, Citi and Ally already charge zero. The fee is a choice."),
       B("cream", "Turn it off, or SWITCH banks.", ["SWITCH"], [A("phone", 0.6, screen="OVERDRAFT", sub="OFF")], "Debit & ATM overdraft is opt-in (Reg E).", "The fix: turn off debit overdraft today, or switch to a bank that charges zero."),
       END("Full story on our YouTube today. Save this + send it on.", "Part 2 tomorrow: $27 billion in gift cards nobody spent.", "Full episode: the fees hiding in your bank account.",
           "Sources: CFPB (Dec 12, 2024) · Holland & Knight (May 2025) · Reuters/KBRA (Nov 2026) · NCLC (Jun 2026)", "The full story is on our YouTube today. Save this, and send it on.", "Part two tomorrow: twenty-seven billion dollars in gift cards nobody spent.", "Every fee hiding in your bank account. The full episode is on the channel now.")],
 ig="There was a $5 cap on overdraft fees. It's gone. 🏦\n\nIn Dec 2024 the CFPB finalized a rule: banks with more than $10 billion in assets could charge $5 for an overdraft (or their real cost, or treat it as a loan). It estimated families who pay overdraft fees would save about $225 a year. It was due to start Oct 1, 2025.\n\nIt never did. Congress repealed it under the Congressional Review Act (Senate 54–48, House 217–211), signed May 9, 2025.\n\nNow overdraft fees are at a four-year high: $1.6 billion in Q3 2026, per Reuters/KBRA.\n\nThe twist: Capital One, Citi and Ally already charge $0. The fee is a choice.\n\nThe fix: turn off debit overdraft today, or move to a bank that charges $0.\n\nNew on our YouTube today: every fee hiding in your bank account.\n\nWhat does your bank charge for an overdraft: $0, $10–$25, or $30+? 👇\n\nSources: CFPB (Dec 12, 2024), Holland & Knight (May 2025), Reuters/KBRA via IBTimes (Nov 13, 2026), NCLC (Jun 2026).\n\n#overdraft #bankfees #cfpb #moneytips #thecostnerd",
 tt="Overdraft fee cap $5 repealed; fees hit 4-year high $1.6B 🏦 What does your bank charge? 👇 #overdraft #bankfees #moneytok #cfpb",
 yt=("The $5 Overdraft Cap That Vanished", "Overdraft Fees Just Hit a 4-Year High", "Capital One Charges $0. Why Does Your Bank?")))

# Slots: (Reel ET, PT, PHT, TikTok, trial, YouTube Short or None). US standard time: ET = PHT - 13 h.
SLOTS = {
 "2026-12-07": ("Mon 12:00 PM ET", "9:00 AM PT", "Tue Dec 8, 1:00 AM PHT", "Mon 3:00 PM ET / Tue Dec 8, 4:00 AM PHT", "Mon 6:00 PM ET / Tue Dec 8, 7:00 AM PHT", "Mon 5:00 PM ET / Tue Dec 8, 6:00 AM PHT (moved: Ep 5 Promo B at noon)"),
 "2026-12-08": ("Tue 12:00 PM ET", "9:00 AM PT", "Wed Dec 9, 1:00 AM PHT", "Tue 3:00 PM ET / Wed Dec 9, 4:00 AM PHT", "Tue 6:00 PM ET / Wed Dec 9, 7:00 AM PHT", "Tue 12:00 PM ET / Wed Dec 9, 1:00 AM PHT"),
 "2026-12-09": ("Wed 7:00 AM ET", "4:00 AM PT", "Wed Dec 9, 8:00 PM PHT", "Wed Dec 9, 7:00 PM PHT / 6:00 AM ET", "Wed Dec 9, 9:00 PM PHT / 8:00 AM ET", "Wed Dec 9, 6:00 PM PHT / 5:00 AM ET (Ep 6 teaser keeps 12 PM ET)"),
 "2026-12-10": ("Thu 12:00 PM ET", "9:00 AM PT", "Fri Dec 11, 1:00 AM PHT", "Thu 3:00 PM ET / Fri Dec 11, 4:00 AM PHT", "Thu 6:00 PM ET / Fri Dec 11, 7:00 AM PHT", "Thu 12:00 PM ET / Fri Dec 11, 1:00 AM PHT"),
 "2026-12-11": ("Fri 7:00 AM ET", "4:00 AM PT", "Fri Dec 11, 8:00 PM PHT", "Fri Dec 11, 7:00 PM PHT / 6:00 AM ET", "Fri Dec 11, 9:00 PM PHT / 8:00 AM ET", "Fri Dec 11, 6:00 PM PHT / 5:00 AM ET"),
 "2026-12-12": ("Sat 10:00 AM ET", "7:00 AM PT", "Sat Dec 12, 11:00 PM PHT", "Sat 10:00 AM ET / Sat Dec 12, 11:00 PM PHT", "Sat 6:00 PM ET / Sun Dec 13, 7:00 AM PHT", "Sat 12:00 PM ET / Sun Dec 13, 1:00 AM PHT"),
 "2026-12-13": ("Sun 10:00 AM ET", "7:00 AM PT", "Sun Dec 13, 11:00 PM PHT", "Sun 10:00 AM ET / Sun Dec 13, 11:00 PM PHT", "Sun 6:00 PM ET / Mon Dec 14, 7:00 AM PHT", None),
}
