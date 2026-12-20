"""Week of Mon Dec 21 - Sun Dec 27, 2026 (W52), "Year-end audit: the money that slips away" (Episode 8 week). Built by the Sun Dec 20 run.
Mon keeps W51 Day 7's TikTok promise ("Part 2 tomorrow: on December 31, some of your money just disappears").
🇵🇭 Tue: 13th month pay by Dec 24, tax-free to ₱90,000. 🇵🇭 Fri: dormant accounts (BPI ₱30/month, 10-year unclaimed balances law).
Sun = Episode 8 day; its TikTok points to Episode 9 week (gyms).
7 stories x (IG Reel hook A, IG trial hook B, TikTok hook C, YouTube Short hook D). Hook E is a spare. Sources: sources.md."""
import os
D = os.path.dirname(os.path.abspath(__file__))
WK = "w52"; SERIES = "YEAR-END AUDIT"
def A(f, s=0.6, x=0.5, y=0.5, delay=None, **kw):
    d = dict(f=f, s=s, x=x, y=y)
    if kw: d["args"] = kw
    if delay is not None: d["delay"] = delay
    return d
def H(bg, head, hl, art, sub, say): return dict(bg=bg, head=head, hl=hl, hsize=128, art=art, sub=sub, dur=5, say=say)
def B(bg, head, hl, art, sub, say, dur=6): return dict(bg=bg, head=head, hl=hl, art=art, sub=sub, dur=dur, say=say)
def END(ig, tt, yt, src, say_ig, say_tt, say_yt):
    return dict(bg="ink", cta=True, end=ig, tt_end=tt, yt_end=yt, src=src, say=say_ig, tt_say=say_tt, yt_say=say_yt)
YT_END = "The 10-minute year-end audit: full episode Sunday."
YT_SAY = "The full ten-minute year-end audit drops Sunday."
EBRI = "EBRI FSA study (Oct 15, 2026) via PSCA, Oct 22, 2026"
FSA = "IRS Rev. Proc. 2025-32 via Mercer · IRS IR-2019-184"
LT = "LendingTree holiday debt survey (Dec 9–13, 2026), Dec 17, 2026"
G19 = "Federal Reserve G.19, Q3 2026 (Dec 7, 2026)"
S = []

# 1. Mon Dec 21 - FSA: $404 disappears on Dec 31 (keeps the W51 TikTok promise)
S.append(dict(n=1, date="2026-12-21", slug="fsa-404-disappears-dec-31", file="On December 31 Your FSA Money Disappears - 404 Dollars on Average",
 hooks=[("fear", "Dec 31: $404 of yours disappears.", "On December thirty-first, four hundred four dollars of yours could disappear."),
        ("surprise", "40% lost their own paycheck money.", "Forty percent of people lost money they set aside from their own paychecks."),
        ("urgency", "Your FSA has 10 days left.", "Your FSA money has ten days left. Check it tonight."),
        ("desire", "Free glasses, paid with YOUR money.", "Free glasses, paid for with money that's already yours."),
        ("ego", "Smart people lose $404 this way.", "Smart, organized people lose four hundred four dollars this way every year.")],
 A=H("cream", "Dec 31: $404 of yours DISAPPEARS.", ["DISAPPEARS."], [A("calendar", 0.62, top="DECEMBER", big="31")], EBRI + ": average forfeit, 2024.", "On December thirty-first, four hundred four dollars of yours could disappear."),
 B=H("ink", "40% lost their OWN paycheck money.", ["OWN"], [A("money_stack", 0.6, label="$404")], EBRI + ".", "Forty percent of people lost money they set aside from their own paychecks."),
 C=H("yellow", "Your FSA has 10 days LEFT.", ["LEFT."], [A("phone", 0.6, screen="FSA", sub="10 DAYS")], "Plan years ending Dec 31. Check your plan.", "Your FSA money has ten days left. Check it tonight."),
 D=H("red", "Free glasses, paid with YOUR money.", ["YOUR"], [A("receipt", 0.62, rows=(("Glasses", "$180"), ("Paid by", "FSA")), total=("OUT OF POCKET", "$0"), title="RECEIPT")], "Example prices. Eligible items vary by plan.", "Free glasses, paid for with money that's already yours."),
 body=[B("ink", "Health FSA: use it or LOSE it.", ["LOSE"], [A("calendar", 0.6, top="PLAN YEAR ENDS", big="31")], FSA + ".", "A health FSA is pre-tax money for medical costs. And it's use it or lose it."),
       B("cream", "40% forfeited. Average: $404.", ["$404."], [A("bars2", 0.6, a="44%", b="40%", la="2019", lb="2024", ha=1.0, hb=0.91)], EBRI + ".", "In twenty twenty-four, forty percent of FSA holders forfeited money. Four hundred four dollars, on average."),
       B("yellow", "Carryover: max $680. Or NOTHING.", ["NOTHING."], [A("checklist", 0.62, rows=("CARRYOVER ≤ $680", "GRACE TO MID-MARCH", "OR NEITHER"), title="YOUR PLAN PICKS")], FSA + ": carryover or grace period, never both.", "Your plan might carry over up to six hundred eighty dollars, or give you until March. Or neither."),
       B("red", "Under 25? 66% lost money.", ["66%"], [A("stamp", 0.6, txt="FORFEITED")], EBRI + ": holders under 25.", "And for people under twenty-five, sixty-six percent lost money."),
       B("ink", "Twist: the money goes to your EMPLOYER'S plan.", ["EMPLOYER'S"], [A("receipt", 0.62, rows=(("You put in", "$1,431"), ("Unspent", "$404")), total=("BACK TO", "PLAN"), title="FSA 2024")], EBRI + ": average contribution $1,431.", "The twist: forfeited money doesn't vanish. It stays with your employer's plan."),
       B("cream", "Tonight: check the balance. Spend it.", ["Spend"], [A("phone", 0.6, screen="$404", sub="SPEND BY 12/31")], "Glasses, contacts, prescriptions, first-aid kits. Check your plan's list.", "The fix: check your balance tonight. Glasses, contacts, prescriptions, a first-aid kit."),
       END("Save this + send it to the coworker who never checks their FSA.", "Part 2 tomorrow: in the Philippines, your 13th month pay is due by Dec 24. Tax-free.", YT_END,
           "Sources: EBRI via PSCA (Oct 2026) · IRS Rev. Proc. 2025-32", "Save this, and send it to the coworker who never checks their FSA.", "Part two tomorrow: in the Philippines, your thirteenth month pay is due by December twenty-fourth. Tax-free.", YT_SAY)],
 ig="On Dec 31, $404 of yours could disappear 📅\n\nA health FSA is pre-tax money you set aside for medical costs. It's use it or lose it: what you don't spend by the end of the plan year can be forfeited.\n\nIn 2024, 40% of FSA holders forfeited money, $404 on average (EBRI, 3.3M+ accounts). For holders under 25, it was 66%.\n\nSome plans let up to $680 carry over into 2027. Others give a grace period into mid-March. Some offer neither, and no plan can offer both.\n\nThe fix: check your balance tonight. Glasses, contacts, prescriptions and first-aid kits usually count. Check your plan's list.\n\nWhat would you spend $404 on: glasses, a dentist visit, or a first-aid restock? 👇 Send this to the coworker who never checks their FSA.\n\nSources: EBRI FSA study (Oct 15, 2026) via PSCA; IRS Rev. Proc. 2025-32 via Mercer; IRS IR-2019-184. General information, not tax advice.\n\n#fsa #yearend #moneytips #personalfinance #thecostnerd",
 tt="FSA use it or lose it: 40% forfeited, $404 average. Dec 31 deadline 📅 What would you spend it on? 👇 #fsa #moneytok #yearend #benefits",
 yt=("$404 of Your Money Disappears Dec 31", "40% Lost Their FSA Money Last Year", "Your FSA Has 10 Days Left")))

# 2. 🇵🇭 Tue Dec 22 - 13th month pay: due Dec 24, tax-free to ₱90,000
S.append(dict(n=2, date="2026-12-22", slug="ph-13th-month-due-dec-24", file="Your 13th Month Pay Is Due by December 24 - Tax-Free Up to 90000 Pesos", ph=True,
 hooks=[("urgency", "No 13th month yet? Dec 24 is the law.", "No thirteenth month pay yet? December twenty-fourth is the law."),
        ("surprise", "₱90,000 of your bonus: zero tax.", "Up to ninety thousand pesos of your bonuses: zero tax."),
        ("outrage", "\"No 13th month for probationary\"? Wrong.", "Your boss says no thirteenth month for probationary staff? Wrong."),
        ("desire", "Your 13th month is bigger than you think.", "Your thirteenth month might be bigger than you think."),
        ("fear", "Resigned in June? They still owe you.", "Resigned in June? They still owe you.")],
 A=H("cream", "No 13th month yet? Dec 24 is the LAW.", ["LAW."], [A("calendar", 0.62, top="DEADLINE", big="24")], "DOLE Labor Advisory No. 21, s. 2026, via Tribune (Nov 9, 2026).", "No thirteenth month pay yet? December twenty-fourth is the law."),
 B=H("ink", "₱90,000 of your bonus: ZERO tax.", ["ZERO"], [A("money_stack", 0.6, label="₱90K")], "TRAIN law (RA 10963), from 2018.", "Up to ninety thousand pesos of your bonuses: zero tax."),
 C=H("yellow", "\"No 13th month for probationary\"? WRONG.", ["WRONG."], [A("stamp", 0.6, txt="WRONG", color="red")], "DOLE: all rank-and-file who worked at least 1 month.", "Your boss says no thirteenth month for probationary staff? Wrong."),
 D=H("red", "Resigned in June? They still OWE you.", ["OWE"], [A("receipt", 0.62, rows=(("Jan–Jun pay", "₱132,000"), ("÷ 12", "")), total=("OWED", "₱11,000"), title="PRORATED")], "Example salary ₱22,000/month. DOLE rules.", "Resigned in June? They still owe you."),
 body=[B("ink", "Deadline: Dec 24. No EXCEPTIONS.", ["EXCEPTIONS."], [A("calendar", 0.6, top="ON OR BEFORE", big="24")], "DOLE Labor Advisory No. 21, s. 2026 (signed Nov 6, 2026).", "By law, private employers must pay it on or before December twenty-fourth."),
       B("cream", "Worked 1 month? You QUALIFY.", ["QUALIFY."], [A("checklist", 0.62, rows=("PROBATIONARY", "CONTRACTUAL", "RESIGNED"), title="STILL COVERED")], "DOLE: rank-and-file employees, any status, at least 1 month.", "Rank-and-file and worked at least one month? You qualify. Probationary, contractual, even resigned."),
       B("yellow", "Formula: basic pay ÷ 12.", ["÷ 12."], [A("receipt", 0.62, rows=(("Basic pay 2026", "₱264,000"), ("÷ 12", "")), total=("13TH MONTH", "₱22,000"), title="EXAMPLE")], "Example salary ₱22,000/month. Basic salary only.", "The formula: your total basic salary for the year, divided by twelve."),
       B("red", "Tax-free up to ₱90,000.", ["₱90,000."], [A("money_stack", 0.6, label="₱90K")], "TRAIN law (RA 10963): 13th month + other benefits.", "And it's tax-free, together with your other bonuses, up to ninety thousand pesos."),
       B("ink", "Twist: ₱150,000 is only a BILL.", ["BILL."], [A("gavel", 0.6)], "HB 7661, filed Feb 10, 2026 (Diskurso). Not law.", "The twist: that viral one hundred fifty thousand cap? Still just a bill."),
       B("cream", "Not paid by Dec 24? Report it.", ["Report"], [A("phone", 0.6, screen="DOLE", sub="REPORT")], "DOLE regional offices / hotline 1349.", "The fix: if it's not in by December twenty-fourth, compute what you're owed and report it to DOLE."),
       END("Save this + send it to the officemate still waiting.", "Part 2 tomorrow: 1 in 4 Americans took on holiday debt. Average: $1,240.", YT_END,
           "Sources: DOLE LA 21-2026 via Tribune (Nov 2026) · RA 10963 · HB 7661", "Save this, and send it to the officemate who's still waiting.", "Part two tomorrow: one in four Americans took on holiday debt. The average? Twelve hundred forty dollars.", YT_SAY)],
 ig="No 13th month pay yet? Dec 24 is the law 🇵🇭\n\nDOLE's 2026 advisory: private employers must pay 13th month pay on or before December 24. No deferments.\n\nWho gets it: all rank-and-file employees who worked at least one month this year, probationary, contractual or already resigned (prorated).\n\nThe formula: total basic salary for the year ÷ 12. Example: ₱22,000 a month → ₱264,000 ÷ 12 = ₱22,000.\n\nTax: your 13th month plus other bonuses is tax-free up to ₱90,000 (TRAIN law). The ₱150,000 cap you've seen online is a House bill filed in February, not law.\n\nThe fix: compute what you're owed. Not paid by Dec 24? Report it to DOLE (hotline 1349).\n\nNatanggap mo na ba: buo, kulang, o wala pa? 👇 Send this to the officemate still waiting.\n\nSources: DOLE Labor Advisory No. 21, s. 2026, via Daily Tribune (Nov 9, 2026); RA 10963 (TRAIN); HB 7661 via Diskurso (Feb 10, 2026). Example salary. General information, not legal or tax advice.\n\n#13thmonthpay #DOLE #perapinoy #moneytips #thecostnerd",
 tt="13th month pay Philippines 2026: due Dec 24, tax-free up to ₱90,000 🇵🇭 Natanggap mo na? 👇 #13thmonthpay #DOLE #perapinoy #moneytok",
 yt=("Your 13th Month Is Due by Dec 24. It's the Law", "₱90,000 of Your Bonus Is Tax-Free", "Resigned in June? They Still Owe You")))

# 3. Wed Dec 23 - holiday debt: 26%, $1,240, BNPL
S.append(dict(n=3, date="2026-12-23", slug="holiday-debt-1240-bnpl", file="1 in 4 Took On Holiday Debt - Average 1240 Dollars and a Third Used Pay Later",
 hooks=[("fear", "$1,240 of holiday debt. Average.", "Twelve hundred forty dollars of holiday debt. That's the average."),
        ("surprise", "1 in 3 still paying LAST Christmas.", "One in three people are still paying off last Christmas."),
        ("outrage", "Your gifts can cost you twice.", "Your gifts can end up costing you twice."),
        ("urgency", "First bill lands in January. Plan now.", "The first bill lands in January. Plan for it now."),
        ("ego", "56% didn't plan this debt.", "Fifty-six percent didn't plan to borrow. They just did.")],
 A=H("cream", "$1,240 of holiday debt. AVERAGE.", ["AVERAGE."], [A("card_statement", 0.62)], LT + ".", "Twelve hundred forty dollars of holiday debt. That's the average."),
 B=H("ink", "1 in 3 still paying LAST Christmas.", ["LAST"], [A("calendar", 0.6, top="STILL PAYING", big="2025")], LT + ": 33% still paying off last year.", "One in three people are still paying off last Christmas."),
 C=H("yellow", "Your gifts can cost you TWICE.", ["TWICE."], [A("bag", 0.6, txt="×2")], LT + " · " + G19 + ".", "Your gifts can end up costing you twice."),
 D=H("red", "First bill lands in JANUARY.", ["JANUARY."], [A("calendar", 0.6, top="FIRST BILL", big="JAN")], "Statement timing varies by card.", "The first bill lands in January. Plan for it now."),
 body=[B("ink", "26% took on holiday debt.", ["26%"], [A("money_stack", 0.6, label="$1,240")], LT + ".", "This year, twenty-six percent took on holiday debt. Average: twelve hundred forty dollars."),
       B("cream", "34% of them used pay-later.", ["pay-later."], [A("pay4", 0.6, amt="$310")], LT + ": among borrowers, 58% cards, 34% BNPL. Example split.", "A third of them used buy now, pay later. Payments that land in January."),
       B("yellow", "Cards charging interest: 22.36%.", ["22.36%."], [A("credit_gauge", 0.6, val=0.78, label="APR", note="22.36%")], G19 + ": accounts assessed interest.", "And cards that charge interest now average about twenty-two percent a year."),
       B("red", "56% say it wasn't PLANNED.", ["PLANNED."], [A("stamp", 0.6, txt="UNPLANNED")], LT + ".", "Fifty-six percent never planned to borrow. It just happened."),
       B("ink", "Twist: 1 in 3 still owe LAST year's.", ["LAST"], [A("calendar", 0.6, top="STILL OWED", big="2025")], LT + ": 33%.", "The twist: a third of them are still paying off last Christmas. The debt stacks."),
       B("cream", "Pick one payment. Make it AUTOMATIC.", ["AUTOMATIC."], [A("phone", 0.6, screen="AUTOPAY", sub="$100/MO")], "Example payment. Pay-later: write every due date down.", "The fix: list every balance and due date tonight, then set one fixed automatic payment."),
       END("Save this + send it to the friend who said \"I'll pay it in January\".", "Part 2 tomorrow: Netflix, Spotify, Disney+, YouTube all raised prices in 2026.", YT_END,
           "Sources: LendingTree (Dec 17, 2026) · Fed G.19 (Dec 7, 2026)", "Save this, and send it to the friend who said I'll pay it in January.", "Part two tomorrow: Netflix, Spotify, Disney plus and YouTube all raised their prices this year.", YT_SAY)],
 ig="$1,240 of holiday debt. That's the average 💳\n\nLendingTree's new survey (Dec 2026): 26% of holiday shoppers took on debt this season, averaging $1,240.\n\nMost used credit cards (58%), but 34% used buy now, pay later, and 24% store cards. 56% say the debt wasn't planned. And 33% are still paying off last year's holidays.\n\nCards that charge interest averaged 22.36% APR in Q3 2026 (Federal Reserve).\n\nThe fix: tonight, list every balance and due date (pay-later plans too), then set one fixed automatic payment before the first January bill.\n\nWhich one do you have this year: a card balance, pay-later, or none? 👇 Send this to the friend who said \"I'll pay it in January.\"\n\nSources: LendingTree holiday debt survey (Dec 17, 2026); Federal Reserve G.19 (Dec 7, 2026). General information, not financial advice.\n\n#holidaydebt #buynowpaylater #creditcards #moneytips #thecostnerd",
 tt="Holiday debt 2026: 26% borrowed, $1,240 average, 34% used pay later 💳 Card, BNPL or none? 👇 #holidaydebt #bnpl #moneytok #creditcard",
 yt=("Holiday Debt: $1,240 on Average This Year", "1 in 3 Are Still Paying Off Last Christmas", "Your Gifts Can Cost You Twice")))

# 4. Thu Dec 24 - streaming prices: Netflix, Spotify, Disney+, YouTube all went up in 2026
S.append(dict(n=4, date="2026-12-24", slug="streaming-price-hikes-2026", file="Netflix Spotify Disney Plus and YouTube All Raised Prices in 2026 - You Pay 90 More",
 hooks=[("outrage", "Netflix, Spotify, Disney+, YouTube: ALL went up.", "Netflix, Spotify, Disney plus and YouTube. All four raised prices this year."),
        ("surprise", "You guess $86. You pay $219.", "People guess they spend eighty-six dollars a month on subscriptions. It's two hundred nineteen."),
        ("fear", "$90 more a year. You didn't notice.", "Ninety dollars more a year, and you probably didn't notice."),
        ("desire", "Cancel one tonight. Keep $250.", "The average person wastes about two hundred fifty dollars a year on subscriptions they don't use."),
        ("ego", "Your bank statement knows. Do you?", "Your bank statement knows what you pay. Do you?")],
 A=H("cream", "Netflix, Spotify, Disney+, YouTube: ALL up.", ["ALL"], [A("tv", 0.62, txt="$19.99", sub="WAS $17.99")], "Netflix (CBS, Mar 27, 2026) · Spotify, Disney+ (MacRumors) · YouTube (TechCrunch).", "Netflix, Spotify, Disney plus and YouTube. All four raised prices this year."),
 B=H("ink", "You guess $86. You pay $219.", ["$219."], [A("bars2", 0.6, a="$86", b="$219", la="GUESS", lb="ACTUAL", ha=0.39, hb=1.0)], "C+R Research survey (2022).", "People guess they spend eighty-six dollars a month on subscriptions. It's two hundred nineteen."),
 C=H("yellow", "$90 more a year. You didn't NOTICE.", ["NOTICE."], [A("receipt", 0.62, rows=(("4 price hikes", "+$7.50/mo"), ("× 12", "")), total=("PER YEAR", "+$90"), title="2026")], "Our math on the four US price increases.", "Ninety dollars more a year, and you probably didn't notice."),
 D=H("red", "Your bank statement knows. Do YOU?", ["YOU?"], [A("card_statement", 0.6)], "CNET survey via WFSB (Jul 16, 2026): $111/month.", "Your bank statement knows what you pay. Do you?"),
 body=[B("ink", "Netflix Standard: $17.99 → $19.99.", ["$19.99."], [A("tv", 0.6, txt="$19.99", sub="WAS $17.99")], "CBS News, Mar 27, 2026.", "Netflix Standard went from seventeen ninety-nine to nineteen ninety-nine."),
       B("cream", "Spotify $12.99. YouTube $15.99.", ["$15.99."], [A("phone", 0.6, screen="$12.99", sub="WAS $11.99")], "MacRumors, Jan 15, 2026 · TechCrunch, Apr 10, 2026.", "Spotify Premium, twelve ninety-nine. YouTube Premium, fifteen ninety-nine."),
       B("yellow", "Disney+ no ads: $21.49.", ["$21.49."], [A("tv", 0.6, txt="$21.49", sub="WAS $18.99")], "MacRumors, Sep 23, 2026.", "And Disney plus without ads, twenty-one forty-nine."),
       B("red", "+$7.50 a month = $90 a year.", ["$90"], [A("receipt", 0.62, rows=(("Netflix", "+$2.00"), ("Spotify", "+$1.00"), ("Disney+", "+$2.50"), ("YouTube", "+$2.00")), total=("PER YEAR", "+$90"), title="2026 HIKES")], "Our math: four US increases × 12.", "Add the four increases: seven fifty a month. Ninety dollars a year, for the same shows."),
       B("ink", "Twist: you guess $86. It's $219.", ["$219."], [A("bars2", 0.6, a="$86", b="$219", la="GUESS", lb="ACTUAL", ha=0.39, hb=1.0)], "C+R Research (2022).", "The twist: in one survey, people guessed eighty-six dollars a month. When they listed it all, it was two nineteen."),
       B("cream", "Tonight: search your statement for \"monthly\".", ["\"monthly\"."], [A("magnifier", 0.6, txt="SUBS")], "Then cancel or switch one plan to ads.", "The fix: tonight, scroll one month of your statement and cancel one. Just one."),
       END("Save this + send it to whoever shares your Netflix.", "Part 2 tomorrow: in the Philippines, your forgotten bank account can start costing you ₱30 a month.", YT_END,
           "Sources: CBS · MacRumors · TechCrunch (2026) · C+R Research (2022)", "Save this, and send it to whoever shares your Netflix.", "Part two tomorrow: in the Philippines, a forgotten bank account can start costing you thirty pesos a month.", YT_SAY)],
 ig="Netflix, Spotify, Disney+ and YouTube all raised US prices in 2026 📺\n\nNetflix Standard: $17.99 → $19.99 (March).\nSpotify Premium: $11.99 → $12.99 (January).\nYouTube Premium: $13.99 → $15.99 (April).\nDisney+ no ads: $18.99 → $21.49 (September).\n\nThat's +$7.50 a month for all four, about $90 more a year for the same apps (our math).\n\nThe twist: in a 2022 survey, people guessed they spent $86 a month on subscriptions. When they listed every one, it was $219.\n\nThe fix: tonight, scroll one month of your card statement and cancel or downgrade one. Just one.\n\nWhich one would you cut first: Netflix, Spotify, Disney+ or YouTube? 👇 Send this to whoever shares your Netflix.\n\nSources: CBS News (Mar 27, 2026); MacRumors (Jan 15 and Sep 23, 2026); TechCrunch (Apr 10, 2026); C+R Research (2022). US prices.\n\n#subscriptions #netflix #spotify #moneytips #thecostnerd",
 tt="Netflix, Spotify, Disney+, YouTube price increase 2026: +$90 a year for all four 📺 Which one goes first? 👇 #netflix #spotify #subscriptions #moneytok",
 yt=("Netflix, Spotify, Disney+ and YouTube All Went Up", "You Guess $86. You Pay $219.", "4 Price Hikes = $90 More a Year")))

# 5. 🇵🇭 Fri Dec 25 - dormant accounts: ₱30/month, then the 10-year rule
S.append(dict(n=5, date="2026-12-25", slug="ph-dormant-account-30-pesos", file="Your Forgotten Bank Account Can Cost 30 Pesos a Month - Then the Government Can Claim It", ph=True,
 hooks=[("fear", "Forgotten BPI account? ₱30 a month.", "Forgot an old bank account? It can cost you thirty pesos a month."),
        ("surprise", "10 years untouched: the government can claim it.", "Leave it untouched for ten years, and the government can go to court for it."),
        ("outrage", "Your old payroll account is shrinking.", "Your old payroll account is quietly shrinking."),
        ("desire", "There's money in your old ATM card.", "That old ATM card in your drawer might still have money."),
        ("ego", "Banks must warn you. Did you read it?", "Your bank has to warn you first. Did you read the letter?")],
 A=H("cream", "Forgotten account? ₱30 a MONTH.", ["MONTH."], [A("atm", 0.62, screen="₱30", sub="DORMANCY FEE")], "BPI fee page · BSP Circular 928 (2016).", "Forgot an old bank account? It can cost you thirty pesos a month."),
 B=H("ink", "10 years untouched: the GOVERNMENT can claim it.", ["GOVERNMENT"], [A("gavel", 0.6)], "Unclaimed Balances Law (Act No. 3936, as amended).", "Leave it untouched for ten years, and the government can go to court for it."),
 C=H("yellow", "Your old payroll account is SHRINKING.", ["SHRINKING."], [A("bars2", 0.6, a="₱5,000", b="₱3,560", la="YEAR 5", lb="YEAR 9", ha=1.0, hb=0.71)], "Example balance, ₱30/month for 4 years (our math).", "Your old payroll account is quietly shrinking."),
 D=H("red", "Money in your old ATM CARD?", ["CARD?"], [A("atm", 0.6, screen="₱?", sub="CHECK IT")], "Dormant accounts can be reactivated.", "That old ATM card in your drawer might still have money."),
 body=[B("ink", "2 years, no transaction: DORMANT.", ["DORMANT."], [A("calendar", 0.6, top="NO ACTIVITY", big="2 YRS")], "BPI fee page · BDO explainer (savings accounts).", "Two years with no deposit or withdrawal, and a savings account turns dormant."),
       B("cream", "Year 5, below maintaining: ₱30/month.", ["₱30/month."], [A("atm", 0.6, screen="₱30", sub="PER MONTH")], "BSP Circular 928 s.2016 · BPI: from year 5, below required balance.", "From year five, below the maintaining balance, banks can charge up to thirty pesos a month."),
       B("yellow", "₱5,000 → ₱3,560 in 4 years.", ["₱3,560"], [A("bars2", 0.6, a="₱5,000", b="₱3,560", la="YEAR 5", lb="YEAR 9", ha=1.0, hb=0.71)], "Example balance. ₱30 × 48 months = ₱1,440 (our math).", "On a five thousand peso balance, that's fourteen hundred forty pesos gone in four years."),
       B("red", "10 years: reported to the TREASURY.", ["TREASURY."], [A("receipt", 0.62, rows=(("Untouched", "10 yrs"), ("Report", "Jan 2027")), total=("ESCHEAT", "COURT"), title="ACT 3936")], "Bureau of the Treasury: sworn reports every January of odd years.", "After ten years, it's reported to the Treasury. Next report: January twenty twenty-seven."),
       B("ink", "Twist: they must WARN you first.", ["WARN"], [A("phone", 0.6, screen="NOTICE", sub="60 DAYS")], "BSP Memo M-2017-025 via P&A Grant Thornton (2017).", "The twist: the bank must warn you sixty days before. Most people never open the letter."),
       B("cream", "Fix: one deposit or withdrawal.", ["one"], [A("atm", 0.6, screen="₱100", sub="DEPOSIT")], "Any customer transaction resets dormancy. Check with your bank.", "The fix: make one small deposit or withdrawal. Or close it and move the money."),
       END("Save this + send it to your tita with 3 old passbooks.", "Part 2 tomorrow: Amazon gives you until Jan 31. Best Buy can charge 15%.", YT_END,
           "Sources: BPI fee page · BSP Circular 928 · Bureau of the Treasury (Act 3936)", "Save this, and send it to your tita with three old passbooks.", "Part two tomorrow: Amazon gives you until January thirty-first. Best Buy can charge you fifteen percent.", YT_SAY)],
 ig="Forgotten bank account? It can cost you ₱30 a month 🇵🇭\n\nA savings account with no deposit or withdrawal for 2 years becomes dormant.\n\nFrom the 5th year without activity, if the balance is below the maintaining balance, banks can charge a dormancy fee of up to ₱30 a month (BSP rules; BPI's fee page says the same). Example: ₱5,000 → ₱3,560 after 4 more years (₱30 × 48 months, our math).\n\nAfter 10 years untouched, banks must report it to the Bureau of the Treasury under the Unclaimed Balances Law, and the government can file in court to claim it. The next report is due January 2027.\n\nThe twist: banks must notify you 60 days before. Most letters go unread.\n\nThe fix: one deposit or withdrawal reactivates it. Or close it and move the money.\n\nIlan ang lumang account mo: wala, isa, o tatlo pataas? 👇 Send this to your tita with three old passbooks.\n\nSources: BPI My SaveUp fee page; BSP Circular 928 s.2016 and Memo M-2017-025 via P&A Grant Thornton; Bureau of the Treasury (Act No. 3936). Example balance. Fees vary by bank.\n\n#perapinoy #bankfees #BPI #moneytips #thecostnerd",
 tt="Dormant bank account Philippines: ₱30/month fee, then the 10-year unclaimed law 🇵🇭 Ilan ang lumang account mo? 👇 #perapinoy #bpi #bdo #moneytok",
 yt=("Your Old Bank Account Costs ₱30 a Month", "10 Years Untouched: The Government Can Claim It", "Money in Your Old ATM Card?")))

# 6. Sat Dec 26 - returns: Amazon Jan 31, Best Buy Jan 15 + 15% restocking
S.append(dict(n=6, date="2026-12-26", slug="return-deadlines-best-buy-15-percent", file="Best Buy Can Keep 15 Percent of Your Return - Amazon Gives You Until January 31",
 hooks=[("outrage", "Best Buy can keep 15% of your return.", "Best Buy can keep fifteen percent of your return."),
        ("urgency", "Your return clock is already ticking.", "Your holiday return clock is already ticking."),
        ("surprise", "Amazon: Jan 31. Best Buy: Jan 15.", "Amazon gives you until January thirty-first. Best Buy, January fifteenth."),
        ("fear", "Opened the box? That's $45.", "Opened the phone box? That can cost forty-five dollars."),
        ("desire", "Return it free. Here's how.", "Return it for free. Here's how.")],
 A=H("cream", "Best Buy can keep 15% of your RETURN.", ["RETURN."], [A("receipt", 0.62, rows=(("Camera", "$600"), ("Restocking", "−$90")), total=("REFUND", "$510"), title="RETURN")], "bestbuy.com/returns (Dec 2026). Example price.", "Best Buy can keep fifteen percent of your return."),
 B=H("ink", "Your return clock is TICKING.", ["TICKING."], [A("countdown", 0.6, txt="JAN 15", label="RETURN BY")], "Best Buy holiday window, 2026.", "Your holiday return clock is already ticking."),
 C=H("yellow", "Amazon: Jan 31. Best Buy: JAN 15.", ["JAN 15."], [A("calendar", 0.6, top="BEST BUY", big="15")], "aboutamazon.com (Dec 4, 2026) · bestbuy.com/returns.", "Amazon gives you until January thirty-first. Best Buy, January fifteenth."),
 D=H("red", "Opened the box? That's $45.", ["$45."], [A("box", 0.6)], "Best Buy: $45 on activatable devices.", "Opened the phone box? That can cost forty-five dollars."),
 body=[B("ink", "Amazon: until Jan 31.", ["Jan 31."], [A("calendar", 0.6, top="AMAZON", big="31")], "Amazon: bought Nov 1–Dec 31, 2026 (aboutamazon.com, Dec 4, 2026).", "Amazon: anything bought November first through December thirty-first can go back until January thirty-first."),
       B("cream", "Apple stuff on Amazon: Jan 15.", ["Jan 15."], [A("phone", 0.6, screen="JAN 15", sub="APPLE ITEMS")], "aboutamazon.com (Dec 4, 2026).", "Except Apple products. Those, January fifteenth."),
       B("yellow", "Best Buy: Jan 15. Then FEES.", ["FEES."], [A("calendar", 0.6, top="BEST BUY", big="15")], "bestbuy.com/returns: bought Oct 30–Dec 31, 2026.", "Best Buy: January fifteenth. And some returns come with a fee."),
       B("red", "Drones, cameras: 15% kept.", ["15%"], [A("receipt", 0.62, rows=(("Camera", "$600"), ("Restocking 15%", "−$90")), total=("REFUND", "$510"), title="RETURN")], "Best Buy: 15% on drones, cameras, projectors; $45 activatable devices. Example price.", "Opened drones, cameras, projectors: they keep fifteen percent. Opened phones: forty-five dollars."),
       B("ink", "Twist: unopened = NO fee.", ["NO"], [A("box", 0.6)], "Best Buy: no fee on unopened items, and none in some states.", "The twist: keep it sealed, and there's no fee at all. Some states ban it too."),
       B("cream", "Tonight: write every deadline down.", ["deadline"], [A("checklist", 0.62, rows=("AMAZON JAN 31", "TARGET ELEC. JAN 24", "BEST BUY JAN 15"), title="RETURN BY")], "Target: electronics bought Nov 1–Dec 24 (DigitalCitizen, Nov 25, 2026).", "The fix: tonight, write down every return deadline. And don't open what you might send back."),
       END("Save this + send it to the friend who got the wrong gift.", "Part 2 tomorrow: California is holding $15 billion of unclaimed money. Some may be yours.", YT_END,
           "Sources: aboutamazon.com · bestbuy.com/returns (Dec 2026) · DigitalCitizen", "Save this, and send it to the friend who got the wrong gift.", "Part two tomorrow: California is holding fifteen billion dollars of unclaimed money. Some of it might be yours.", YT_SAY)],
 ig="Best Buy can keep 15% of your return 📦\n\nHoliday return deadlines (2026 season):\n• Amazon: bought Nov 1–Dec 31 → return by Jan 31, 2027 (Apple products: Jan 15).\n• Best Buy: bought Oct 30–Dec 31 → return by Jan 15, 2027.\n• Target electronics: bought Nov 1–Dec 24 → Jan 24, 2027.\n• Walmart: bought Oct 1–Dec 31 → Jan 31, 2027.\n\nBest Buy charges a 15% restocking fee on opened drones, cameras, projectors and special orders, and $45 on opened phones and other activatable devices. Example: a $600 camera → $510 back.\n\nThe twist: unopened items carry no fee, and some states don't allow it.\n\nThe fix: write every deadline down tonight, and don't open anything you might return.\n\nWhat are you most likely to return: clothes, tech, or a duplicate gift? 👇 Send this to the friend who got the wrong gift.\n\nSources: aboutamazon.com (Dec 4, 2026); bestbuy.com/returns (Dec 2026); DigitalCitizen (Nov 25, 2026). Example price. Check each store's policy for your item.\n\n#returns #bestbuy #amazon #moneytips #thecostnerd",
 tt="Holiday return deadlines 2026: Amazon Jan 31, Best Buy Jan 15 + 15% restocking fee 📦 What are you returning? 👇 #returns #bestbuy #amazon #moneytok",
 yt=("Best Buy Can Keep 15% of Your Return", "Return Deadlines: Amazon Jan 31, Best Buy Jan 15", "Opened the Box? That Can Cost $45")))

# 7. Sun Dec 27 - unclaimed money: California holds $15 billion (Ep 8 day)
S.append(dict(n=7, date="2026-12-27", slug="california-15-billion-unclaimed", file="California Is Holding 15 Billion Dollars of Unclaimed Money - Some May Be Yours",
 hooks=[("surprise", "California is holding $15 BILLION.", "California is holding fifteen billion dollars that belongs to people like you."),
        ("desire", "Money with your name on it.", "There might be money with your name on it. Right now."),
        ("outrage", "Your old paycheck went to the state.", "Your last paycheck from that old job? It might be sitting with the state."),
        ("ego", "2 minutes. Free. Most never check.", "It takes two minutes, it's free, and most people never check."),
        ("fear", "Never pay a \"finder\" for this.", "Never pay a finder to get this money back.")],
 A=H("cream", "California is holding $15 BILLION.", ["BILLION."], [A("money_stack", 0.62, label="$15B")], "California State Controller, Jun 4, 2026.", "California is holding fifteen billion dollars that belongs to people like you."),
 B=H("ink", "Money with YOUR name on it.", ["YOUR"], [A("magnifier", 0.6, txt="NAME")], "NAUPA: unclaimed property held by every state.", "There might be money with your name on it. Right now."),
 C=H("yellow", "Your old paycheck went to the STATE.", ["STATE."], [A("receipt", 0.62, rows=(("Last paycheck", "$312"), ("Never cashed", "")), total=("NOW HELD BY", "STATE"), title="OLD JOB")], "Example amount. Uncashed wages are common unclaimed property.", "Your last paycheck from that old job? It might be sitting with the state."),
 D=H("red", "2 minutes. Free. Most never CHECK.", ["CHECK."], [A("phone", 0.6, screen="SEARCH", sub="FREE")], "MissingMoney.com (NAUPA-endorsed).", "It takes two minutes, it's free, and most people never check."),
 body=[B("ink", "Every state holds money like this.", ["every"], [A("checklist", 0.62, rows=("OLD PAYCHECKS", "DEPOSITS", "REFUNDS"), title="UNCLAIMED")], "NAUPA · state unclaimed property programs.", "Every state holds money people forgot. Old paychecks, deposits, refunds."),
       B("cream", "California alone: $15 billion.", ["$15"], [A("money_stack", 0.6, label="$15B")], "California State Controller, PR26:14 (Jun 4, 2026).", "California alone is holding about fifteen billion dollars."),
       B("yellow", "Returned in one year: $4.25B.", ["$4.25B."], [A("bars2", 0.6, a="$4.25B", b="$70B+", la="RETURNED FY25", lb="STILL HELD", ha=0.25, hb=1.0)], "NAUPA FY2025 report · $70B+ held nationally (WKMG, May 7, 2026).", "States returned four and a quarter billion dollars last year. More than seventy billion is still waiting."),
       B("red", "Search every state you've LIVED in.", ["LIVED"], [A("magnifier", 0.6, txt="NAME")], "MissingMoney.com searches participating states.", "Search MissingMoney dot com, and every state you've lived in. Try old addresses and old names."),
       B("ink", "Twist: claiming is FREE.", ["FREE."], [A("stamp", 0.6, txt="$0 FEE", color="ink")], "State programs don't charge to claim.", "The twist: those letters offering to find your money for a cut? Claiming it yourself is free."),
       B("cream", "Tonight: 2 minutes. One search.", ["2 minutes."], [A("phone", 0.6, screen="SEARCH", sub="FREE")], "MissingMoney.com · your state's unclaimed property site.", "The fix: two minutes tonight. One search, your name, every state."),
       END("Full year-end audit on our YouTube today. Save this + send it on.", "Part 2 tomorrow: gym members paid $17 a visit. Here's why gyms love that.", "Full episode: the 10-minute year-end audit.",
           "Sources: CA State Controller (Jun 2026) · NAUPA FY2025 · WKMG (May 2026)", "The full year-end audit is on our YouTube today. Save this, and send it on.", "Part two tomorrow: gym members paid seventeen dollars a visit. Here's why gyms love that.", "The full ten-minute year-end audit is on the channel now.")],
 ig="California is holding $15 billion in unclaimed money 💸\n\nEvery state holds money people forgot: uncashed paychecks, utility and rental deposits, refunds, dormant bank accounts, insurance payouts.\n\nCalifornia alone holds about $15 billion (State Controller, June 2026). Nationally, more than $70 billion is waiting, and states returned about $4.25 billion to owners in fiscal 2025 (NAUPA).\n\nThe twist: companies that mail you offers to \"recover\" it take a cut. Claiming it yourself from the state is free.\n\nThe fix: search MissingMoney.com and the site for every state you've lived in. Try old addresses and old names.\n\nWhat did you find: nothing, under $50, or more? 👇 The full year-end audit is on our YouTube today.\n\nSources: California State Controller PR26:14 (Jun 4, 2026); NAUPA FY2025 report; WKMG (May 7, 2026).\n\n#unclaimedmoney #missingmoney #yearend #moneytips #thecostnerd",
 tt="Unclaimed money search: California holds $15 billion, states hold $70B+ 💸 What did you find? 👇 #unclaimedmoney #missingmoney #moneytok #yearend",
 yt=("California Is Holding $15 Billion. Check Yours.", "There's Money With Your Name on It", "Your Old Paycheck Went to the State")))

# Slots: (Reel ET, PT, PHT, TikTok, trial, YouTube Short or None). US standard time: ET = PHT - 13 h.
# Mon Short moved to 5 PM ET (Ep 7 Promo B at noon). Wed: Ep 8 teaser keeps 12 PM ET, so the Wed Short goes to 5 PM ET. Sun: Ep 8 main + Promo A, no daily Short.
SLOTS = {
 "2026-12-21": ("Mon 12:00 PM ET", "9:00 AM PT", "Tue Dec 22, 1:00 AM PHT", "Mon 3:00 PM ET / Tue Dec 22, 4:00 AM PHT", "Mon 6:00 PM ET / Tue Dec 22, 7:00 AM PHT", "Mon 5:00 PM ET / Tue Dec 22, 6:00 AM PHT (moved: Ep 7 Promo B at noon)"),
 "2026-12-22": ("Tue 7:00 AM ET", "4:00 AM PT", "Tue Dec 22, 8:00 PM PHT", "Tue Dec 22, 7:00 PM PHT / 6:00 AM ET", "Tue Dec 22, 9:00 PM PHT / 8:00 AM ET", "Tue Dec 22, 6:00 PM PHT / 5:00 AM ET"),
 "2026-12-23": ("Wed 12:00 PM ET", "9:00 AM PT", "Thu Dec 24, 1:00 AM PHT", "Wed 3:00 PM ET / Thu Dec 24, 4:00 AM PHT", "Wed 6:00 PM ET / Thu Dec 24, 7:00 AM PHT", "Wed 5:00 PM ET / Thu Dec 24, 6:00 AM PHT (moved: Ep 8 teaser at noon)"),
 "2026-12-24": ("Thu 10:00 AM ET", "7:00 AM PT", "Thu Dec 24, 11:00 PM PHT", "Thu 10:00 AM ET / Thu Dec 24, 11:00 PM PHT", "Thu 6:00 PM ET / Fri Dec 25, 7:00 AM PHT", "Thu 12:00 PM ET / Fri Dec 25, 1:00 AM PHT"),
 "2026-12-25": ("Fri 7:00 AM ET", "4:00 AM PT", "Fri Dec 25, 8:00 PM PHT", "Fri Dec 25, 7:00 PM PHT / 6:00 AM ET", "Fri Dec 25, 9:00 PM PHT / 8:00 AM ET", "Fri Dec 25, 6:00 PM PHT / 5:00 AM ET"),
 "2026-12-26": ("Sat 10:00 AM ET", "7:00 AM PT", "Sat Dec 26, 11:00 PM PHT", "Sat 10:00 AM ET / Sat Dec 26, 11:00 PM PHT", "Sat 6:00 PM ET / Sun Dec 27, 7:00 AM PHT", "Sat 12:00 PM ET / Sun Dec 27, 1:00 AM PHT"),
 "2026-12-27": ("Sun 10:00 AM ET", "7:00 AM PT", "Sun Dec 27, 11:00 PM PHT", "Sun 10:00 AM ET / Sun Dec 27, 11:00 PM PHT", "Sun 6:00 PM ET / Mon Dec 28, 7:00 AM PHT", None),
}
