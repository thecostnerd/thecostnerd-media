"""Week of Mon Nov 30 - Sun Dec 6, 2026 (W49), "Who really sets your rent" (Episode 5 week). Built by the Sun Nov 29 run.
Mon = RealPage (W48 Day 7 TikTok promised "the software that may set your rent"). 🇵🇭 Wed Meralco submeter, Fri DHSUD rent cap.
7 stories x (IG Reel hook A, IG trial hook B, TikTok hook C, YouTube Short hook D). Hook E is a spare."""
import json, copy, re, os
D = os.path.dirname(os.path.abspath(__file__))
WK = "w49"; SERIES = "WHO SETS YOUR RENT"
def A(f, s=0.6, x=0.5, y=0.5, delay=None, **kw):
    d = dict(f=f, s=s, x=x, y=y)
    if kw: d["args"] = kw
    if delay is not None: d["delay"] = delay
    return d
def H(bg, head, hl, art, sub, say): return dict(bg=bg, head=head, hl=hl, hsize=128, art=art, sub=sub, dur=5, say=say)
def B(bg, head, hl, art, sub, say, dur=6): return dict(bg=bg, head=head, hl=hl, art=art, sub=sub, dur=dur, say=say)
def END(ig, tt, yt, src, say_ig, say_tt, say_yt):
    return dict(bg="ink", cta=True, end=ig, tt_end=tt, yt_end=yt, src=src, say=say_ig, tt_say=say_tt, yt_say=say_yt)
YT_END = "Who really sets your rent: full episode Sunday."
YT_SAY = "Who really sets your rent? The full episode drops Sunday."
S = []

# 1. Mon Nov 30 - RealPage
S.append(dict(n=1, date="2026-11-30", slug="realpage-rent-software", file="Software Told Landlords Take 50 Not 10",
 hooks=[("outrage", "Software told landlords: +$50, not +$10.", "Software told landlords: take fifty, not ten."),
        ("surprise", "Your landlord didn't pick your RENT.", "Your landlord didn't pick your rent."),
        ("fear", "Your rent was set by your RIVALS' data.", "Your rent may have been set with your neighbors' data."),
        ("ego", "90% of landlords said YES to this.", "Landlords said yes to this software up to ninety percent of the time."),
        ("urgency", "Renewing your lease? Ask THIS first.", "Renewing your lease? Ask this first.")],
 A=H("cream", "Software told landlords: +$50, NOT +$10.", ["NOT"], [A("phone", 0.52, 0.32, 0.52, screen="+$50", sub="SUGGESTED"), A("apartment", 0.44, 0.74, 0.52, delay=0.5, sign="RENEWAL", price="$1,600")], "RealPage, per the DOJ lawsuit (2024).", "Software told landlords: take fifty, not ten."),
 B=H("ink", "Your landlord didn't pick your RENT.", ["RENT."], [A("apartment", 0.62, sign="SET BY", price="SOFTWARE")], "RealPage rent software, per the DOJ.", "Your landlord didn't pick your rent."),
 C=H("yellow", "Your rent? Set with your RIVALS' data.", ["RIVALS'"], [A("phone", 0.6, screen="RENT ↑", sub="SUGGESTED")], "RealPage, per the DOJ lawsuit (2024).", "Your rent may have been set with your neighbors' data."),
 D=H("red", "Up to 90% said YES to the software.", ["YES"], [A("apartment", 0.62, sign="ACCEPTED", price="90%")], "Former RealPage employees to ProPublica (2022).", "Landlords said yes to this software up to ninety percent of the time."),
 body=[B("ink", "RealPage: ~80% of the MARKET.", ["MARKET."], [A("pie", 0.6, frac=0.8, label="80%")], "Share of rent-pricing software, per the DOJ complaint (Aug 2024).", "It's RealPage. The Justice Department says it had about eighty percent of the market."),
       B("cream", "Rivals pooled PRIVATE lease data.", ["PRIVATE"], [A("lease", 0.62, title="SHARED", rows=(("Leases", "✓"), ("Renewals", "✓")))], "Applications, signed leases, renewal offers (DOJ).", "Rival landlords fed it private lease data, and got back a suggested rent."),
       B("yellow", "One renewal: +33%, to $1,600.", ["+33%,"], [A("apartment", 0.62, sign="RENEWAL", price="$1,600")], "Seattle one-bedroom, ProPublica (Oct 2022).", "One Seattle renter's one-bedroom jumped thirty-three percent, to sixteen hundred a month."),
       B("red", "Settled: no money, NO admission.", ["NO"], [A("gavel", 0.6)], "DOJ settlement, Nov 2025. The states' case continues.", "The twist: RealPage settled with the government. No money, and no admission."),
       B("ink", "Banned in SF, NYC, Seattle, more.", ["Banned"], [A("stamp", 0.6, txt="BANNED")], "Plus New York, California and New Jersey state laws.", "But cities and states started banning it: San Francisco, Seattle, New York, California."),
       B("cream", "Renewing? Bring a CHEAPER listing.", ["CHEAPER"], [A("magnifier", 0.6, txt="$1,450")], "Ask how the rent was set. Negotiate with a real comparable.", "The fix: at renewal, bring a cheaper listing nearby, and ask for that price."),
       END("Save this before your renewal + send it to a renter friend.", "Part 2 tomorrow: the fees the biggest landlord left out of its ads.", YT_END,
           "Sources: DOJ (Aug 2024, Nov 2025) · ProPublica (Oct 2022) · state & city laws", "Save this before your renewal, and send it to a renter friend.", "Part two tomorrow: the fees America's biggest landlord left out of its ads.", YT_SAY)],
 ig="Software told landlords: +$50, not +$10 🏢\n\nThe Justice Department says RealPage's rent software held about 80% of its market. Competing landlords fed it private data (applications, signed leases, renewal offers) and got back a suggested rent. In the DOJ's telling, that data could show a landlord it might take a $50 increase instead of a $10 one. Former employees told ProPublica landlords accepted as many as 90% of its recommendations; one Seattle renewal jumped 33%, to $1,600.\n\nThe twist: RealPage settled with the government in Nov 2025 with no money and no admission of wrongdoing. Cities and states moved anyway: San Francisco, Seattle, Philadelphia, Minneapolis, Jersey City, then New York, California and New Jersey.\n\nThe fix: at renewal, ask how your rent was set and bring a cheaper comparable listing.\n\nWho sets your rent: a person, software, or no idea? 👇 Send this to a renter friend.\n\nSources: DOJ (Aug 23, 2024; Nov 24, 2025), ProPublica (Oct 15, 2022), city and state ordinances.\n\n#rent #renting #realpage #housing #moneytips",
 tt="RealPage rent software: +$50 not +$10, per the DOJ 🏢 Who sets your rent? 👇 #realpage #rent #renttok #moneytok",
 yt=("Software Told Landlords: Take $50, Not $10", "Your Landlord Didn't Pick Your Rent", "90% of Landlords Said Yes to This Software")))

# 2. Tue Dec 1 - Greystar junk fees
LS = dict(title="AD vs LEASE", rows=(("Ad rent", "$1,400"), ("Tech", "+$45"), ("Trash/pkgs", "+$35")))
S.append(dict(n=2, date="2026-12-01", slug="greystar-rent-fees", file="Americas Biggest Landlord Paid 24 Million Over Hidden Rent Fees",
 hooks=[("outrage", "Greystar's ad rent left out the FEES.", "America's biggest landlord left the fees out of its ads."),
        ("surprise", "$1,400 rent? Your lease says $1,480.", "The ad said fourteen hundred. The lease said fourteen eighty."),
        ("fear", "Paying a 'tech fee'? Read THIS.", "Paying a tech fee on your apartment? Watch this."),
        ("desire", "Get the REAL rent in one question.", "Get the real rent with one question."),
        ("urgency", "Signing a lease this month? Ask FIRST.", "Signing a lease this month? Ask this first.")],
 A=H("cream", "Greystar's ad rent left out the FEES.", ["FEES."], [A("lease", 0.62, **LS)], "FTC & Colorado v. Greystar, Dec 2025. Example prices.", "America's biggest landlord left the fees out of its ads."),
 B=H("ink", "$1,400 rent? Your lease: $1,480.", ["$1,480."], [A("lease", 0.62, **LS)], "Example prices. Greystar paid $24M (FTC, Dec 2025).", "The ad said fourteen hundred. The lease said fourteen eighty."),
 C=H("yellow", "Paying a 'tech fee'? Read THIS.", ["THIS."], [A("phone", 0.6, screen="TECH FEE", sub="+$45/MO")], "FTC & Colorado v. Greystar, Dec 2025. Example price.", "Paying a tech fee on your apartment? Watch this."),
 D=H("red", "Get the REAL rent in one question.", ["REAL"], [A("lease", 0.62, title="ALL-IN?", rows=(("Rent", "$1,400"), ("Fees", "+$80")))], "Example prices.", "Get the real rent with one question."),
 body=[B("ink", "Greystar: America's #1 LANDLORD.", ["LANDLORD."], [A("apartment", 0.62, sign="GREYSTAR", price="#1")], "Largest US landlord (DOJ, Jan 2025).", "Greystar is the biggest landlord in America."),
       B("cream", "Packages. Trash. TECHNOLOGY.", ["TECHNOLOGY."], [A("receipt", 0.62, rows=(("Packages", "✓"), ("Trash", "✓"), ("Technology", "✓")), total=("IN AD?", "NO"), title="MANDATORY")], "Fees the FTC and Colorado said were left out of advertised rent.", "Regulators said its ads left out mandatory fees: packages, trash, technology."),
       B("yellow", "Ad $1,400 → real $1,480.", ["$1,480."], [A("bars2", 0.6, a="$1,400", b="$1,480", la="AD", lb="REAL", ha=0.9, hb=1.0)], "Example prices.", "So the price you compared was never the price you'd pay."),
       B("red", "$24 MILLION settlement.", ["MILLION"], [A("money_stack", 0.6, label="$24M")], "FTC & Colorado, Dec 2, 2025.", "In December twenty twenty-five, Greystar agreed to pay twenty-four million dollars."),
       B("ink", "Twist: Colorado now bans the TRICK.", ["TRICK."], [A("stamp", 0.6, txt="ALL-IN")], "Colorado HB25-1090: all-in rent in ads since Jan 1, 2026. Most states: no rule.", "The twist: Colorado now requires all-in rent in ads. Most states still don't."),
       B("cream", "Ask: what's the ALL-IN monthly?", ["ALL-IN"], [A("magnifier", 0.6, txt="ALL-IN")], "Every mandatory fee, in writing, before you sign.", "The fix: ask for the all-in monthly price, in writing, and compare that."),
       END("Save this for your next apartment hunt.", "Part 2 tomorrow: 🇵🇭 your landlord can't charge more than Meralco.", YT_END,
           "Sources: FTC (Dec 2, 2025) · DOJ (Jan 7, 2025) · Colorado HB25-1090", "Save this for your next apartment hunt.", "Part two tomorrow: why your landlord can't charge you more than Meralco does.", YT_SAY)],
 ig="America's biggest landlord left the fees out of its ads 🏢\n\nThe FTC and Colorado said Greystar advertised rents that left out mandatory monthly fees, like packages, trash and \"technology.\" In Dec 2025 Greystar agreed to pay $24 million.\n\nExample: an ad says $1,400. Add a $45 tech fee and $35 for trash and packages, and the lease says $1,480.\n\nThe twist: Colorado now requires the all-in rent in every ad (HB25-1090, since Jan 1, 2026). Most states have no such rule.\n\nThe fix: before you sign, ask for the all-in monthly price in writing, every mandatory fee included, and compare apartments by that number.\n\nTech fee, trash fee or parking fee: which one surprised you? 👇 Send this to someone apartment hunting.\n\nSources: FTC (Dec 2, 2025), DOJ (Jan 7, 2025), Colorado HB25-1090. Example prices on screen.\n\n#rent #apartmenthunting #junkfees #renting #moneytips",
 tt="Greystar apartment fees left out of ads: $24M FTC deal 🏢 Tech, trash or parking fee? 👇 #apartment #renttok #junkfees #moneytok",
 yt=("America's Biggest Landlord Hid These Rent Fees", "The Ad Said $1,400. The Lease Said $1,480", "Greystar Paid $24M Over Rent Fees")))

# 3. Wed Dec 2 - 🇵🇭 Meralco submeter markup
MT = dict(reading="₱22", unit="/kWh", label="SUBMETER")
S.append(dict(n=3, date="2026-12-02", slug="meralco-submeter", file="Your Landlord Cannot Charge More Than Meralco", ph=True,
 hooks=[("outrage", "Landlord charges ₱22. Meralco: ₱15.55.", "Your landlord charges twenty-two. Meralco charges fifteen fifty-five."),
        ("surprise", "Your landlord can't charge MORE than Meralco.", "Your landlord can't charge more than Meralco."),
        ("fear", "Your submeter could be costing you ₱970.", "Your submeter could be costing you almost a thousand pesos a month."),
        ("urgency", "Renting? Check your kuryente RATE.", "Renting? Check your electricity rate today."),
        ("desire", "Ask your landlord for ONE paper.", "Ask your landlord for one piece of paper.")],
 A=H("cream", "Landlord ₱22. Meralco ₱15.55.", ["₱15.55."], [A("meter", 0.6, **MT)], "Meralco Nov 2026 residential rate. Landlord rate = example.", "Your landlord charges twenty-two. Meralco charges fifteen fifty-five."),
 B=H("ink", "Your landlord can't charge MORE than Meralco.", ["MORE"], [A("meter", 0.6, reading="₱15.55", label="MAX RATE")], "ERC submetering rules (Res. No. 12, s. 2009).", "Your landlord can't charge more than Meralco."),
 C=H("yellow", "Your submeter could cost you ₱970.", ["₱970."], [A("meter", 0.6, **MT)], "Example: 150 kWh at ₱22 vs ₱15.55.", "Your submeter could be costing you almost a thousand pesos a month."),
 D=H("red", "Renting? Check your kuryente RATE.", ["RATE."], [A("magnifier", 0.6, txt="₱/kWh")], "ERC submetering rules.", "Renting? Check your electricity rate today."),
 body=[B("ink", "Meralco's rate: ₱15.55 per kWh.", ["₱15.55"], [A("receipt", 0.62, rows=(("Nov 2026", "₱15.55"), ("Oct 2026", "₱15.06")), total=("PER", "kWh"), title="MERALCO")], "Typical household, Nov 2026 (Daily Tribune, Nov 13).", "This month, Meralco charges a typical home fifteen fifty-five per kilowatt-hour."),
       B("cream", "Many landlords charge ₱20 to ₱30.", ["₱20 to ₱30."], [A("meter", 0.6, reading="₱30", label="SUBMETER")], "Rates reported in tenant complaints. Example.", "But many renters on a submeter pay their landlord twenty, even thirty."),
       B("yellow", "The rule: NO markup on kuryente.", ["NO"], [A("stamp", 0.6, txt="BAWAL")], "ERC submetering rules (Res. No. 12, s. 2009), per legal guides.", "Under the regulator's submetering rules, the rate can't be higher than Meralco's."),
       B("red", "150 kWh: ₱970 too much a MONTH.", ["MONTH."], [A("money_stack", 0.6, label="₱970")], "Example: 150 kWh × (₱22 − ₱15.55). Our math.", "At a hundred fifty kilowatt-hours, that's about nine hundred seventy pesos too much a month."),
       B("ink", "Twist: fees are OK, if they're in the contract.", ["OK,"], [A("lease", 0.62, title="KONTRATA", rows=(("Admin fee", "?"), ("Rate", "₱15.55")))], "Separate, disclosed admin fees may be allowed.", "The twist: an admin fee can be allowed, if it's in your contract. Hiding it in the rate isn't."),
       B("cream", "Ask for the MAIN Meralco bill.", ["MAIN"], [A("receipt", 0.62, rows=(("Main bill", "₱/kWh"), ("Your rate", "₱/kWh")), total=("MATCH?", "✓"), title="COMPARE")], "Still too high? Barangay, then an ERC complaint.", "The fix: ask for the main Meralco bill. Higher rate? Take it to the ERC."),
       END("Save this + send it sa kasama mo sa boarding house.", "Part 2 tomorrow: 4 in 10 apartments now come with a free deal.", YT_END,
           "Sources: Daily Tribune (Nov 13, 2026) · ERC Res. No. 12 s. 2009 via legal guides · our math", "Save this, and send it to your housemate.", "Part two tomorrow: four in ten apartments now come with a free deal.", YT_SAY)],
 ig="Your landlord can't charge more than Meralco ⚡🇵🇭\n\nThis month Meralco's rate for a typical home is ₱15.5510 per kWh (Nov 2026). Many renters on a submeter pay their landlord ₱20 or even ₱30.\n\nUnder the ERC's submetering rules (Resolution No. 12, Series of 2009, as summarized by Philippine legal guides), the rate per kWh can't be higher than what the utility charges. No markup on the power itself. A separate admin fee can be allowed only if it's disclosed and agreed in your contract.\n\nExample: 150 kWh at ₱22 instead of ₱15.55 = about ₱970 too much a month. (Our math.)\n\nThe fix: ask your landlord for the main Meralco bill and their computation. Still higher? Barangay first, then a complaint to the ERC.\n\nMagkano ang rate mo: ₱15–16, ₱17–20, o higit ₱20? 👇 Send this sa kasama mo sa bahay.\n\nSources: Daily Tribune (Nov 13, 2026); ERC Resolution No. 12, s. 2009 via Respicio & Co. legal commentary (Jun 2026). Example landlord rate. General information, not legal advice.\n\n#meralco #kuryente #renting #pinoymoney #moneytips",
 tt="Landlord electricity rate vs Meralco ₱15.55 (2026): no markup allowed ⚡ Magkano rate mo? 👇 #meralco #kuryente #pinoymoney #moneytok",
 yt=("Your Landlord Can't Charge More Than Meralco", "Landlord ₱22, Meralco ₱15.55. Check Yours", "Your Submeter Could Cost You ₱970 a Month")))

# 4. Thu Dec 3 - Zillow concessions
S.append(dict(n=4, date="2026-12-03", slug="zillow-free-month", file="4 in 10 Rentals Now Come With a Free Deal - Ask for It",
 hooks=[("desire", "4 in 10 rentals: a FREE deal.", "Four in ten rentals now come with a free deal."),
        ("surprise", "Rent's down? Zillow says ask for THIS.", "Rent stopped climbing. Ask for this."),
        ("ego", "Landlords are NEGOTIATING now.", "Landlords are negotiating now. Most renters don't ask."),
        ("urgency", "Renewing in winter? You have LEVERAGE.", "Renewing this winter? You have leverage."),
        ("fear", "Didn't ask? You may pay $1,930 MORE.", "If you don't ask, you could leave a whole month on the table.")],
 A=H("cream", "4 in 10 rentals come with a FREE deal.", ["FREE"], [A("lease", 0.62, title="LEASE", rows=(("Rent", "$1,930"), ("Month 1", "$0")), stamp="FREE")], "Zillow, Oct 2026: 40.4% offered a concession.", "Four in ten rentals now come with a free deal."),
 B=H("ink", "Rent stopped climbing. Ask for THIS.", ["THIS."], [A("lease", 0.62, title="ASK FOR", rows=(("1 month", "FREE"), ("Increase", "$0")))], "Zillow rent reports, 2026.", "Rent stopped climbing. Ask for this."),
 C=H("yellow", "Landlords are NEGOTIATING now.", ["NEGOTIATING"], [A("apartment", 0.6, sign="DEAL", price="40%")], "Zillow, Oct 2026: 40.4% of rentals offered a concession.", "Landlords are negotiating now. Most renters don't ask."),
 D=H("red", "Renewing this winter? You have LEVERAGE.", ["LEVERAGE."], [A("calendar", 0.6, top="RENEW", big="DEC")], "Zillow rent reports, 2026.", "Renewing this winter? You have leverage."),
 body=[B("ink", "40% of rentals: a CONCESSION.", ["CONCESSION."], [A("pie", 0.6, frac=0.4, label="40%")], "Zillow, Oct 2026 (40.4%). About 1 in 6 before the pandemic.", "In October, four in ten Zillow rentals offered a deal. Before the pandemic, one in six."),
       B("cream", "Free month ≈ $1,930 BACK.", ["BACK."], [A("money_stack", 0.6, label="$1,930")], "Zillow typical rent, spring 2026.", "On a typical rent, that's about nineteen thirty back."),
       B("yellow", "Denver: 68% of listings.", ["68%"], [A("bars2", 0.6, a="68%", b="18%", la="DENVER", lb="NEW YORK", ha=1.0, hb=0.27)], "Zillow, May 2026: Denver 68.3%, New York 18.4%.", "In Denver, two in three listings. In New York, under one in five."),
       B("red", "Twist: the software FOUGHT this.", ["FOUGHT"], [A("phone", 0.6, screen="NO DEALS", sub="SUGGESTED")], "DOJ: RealPage trained landlords to hold back concessions.", "The twist: Monday's rent software was built to stop exactly these deals."),
       B("ink", "1 free month = 8.3% OFF.", ["8.3%"], [A("calendar", 0.6, top="12 MONTHS", big="11")], "Pay for 11 of 12 months. Our math.", "One free month on a year lease is about eight percent off."),
       B("cream", "Bring a listing. ASK for the month.", ["ASK"], [A("magnifier", 0.6, txt="DEAL?")], "At renewal: a free month or a smaller increase.", "The fix: bring a listing with a deal, and ask for a free month."),
       END("Save this for your renewal + send it to a friend who rents.", "Part 2 tomorrow: 🇵🇭 your landlord can only raise rent 1% this year.", YT_END,
           "Sources: Zillow (May 27 & Oct 2026 rent reports) · DOJ RealPage complaint · our math", "Save this for your renewal, and send it to a friend who rents.", "Part two tomorrow: in the Philippines, your landlord may only raise rent one percent this year.", YT_SAY)],
 ig="4 in 10 rentals now come with a free deal 🔑\n\nIn October 2026, 40.4% of rentals on Zillow offered a concession, like a free month or waived fees. Before the pandemic it was about 1 in 6. In Denver this spring it was 68% of listings; in New York, 18%.\n\nOn Zillow's typical rent, a free month is about $1,930 back. On a 12-month lease that's like 8.3% off (our math).\n\nThe twist: the DOJ says RealPage's software trained landlords to hold back exactly these deals.\n\nThe fix: at renewal, bring a nearby listing that has a deal and ask for a free month or no increase. Compare leases by total cost ÷ 12.\n\nFree month or smaller increase: which would you ask for? 👇 Send this to a friend who rents.\n\nSources: Zillow (May 27, 2026; Oct 2026 rent report), DOJ RealPage complaint (Aug 2024).\n\n#rent #renting #apartment #zillow #moneytips",
 tt="Rent concessions 2026: 40% of Zillow rentals offer a free month 🔑 Free month or no increase? 👇 #rent #renttok #zillow #moneytok",
 yt=("4 in 10 Rentals Now Come With a Free Deal", "Landlords Are Negotiating. Most Renters Don't Ask", "Renewing This Winter? You Have Leverage")))

# 5. Fri Dec 4 - 🇵🇭 DHSUD rent cap 1%
S.append(dict(n=5, date="2026-12-04", slug="ph-rent-cap-1-percent", file="Your Landlord Can Only Raise Rent 1 Percent This Year", ph=True,
 hooks=[("surprise", "Your rent can only go up 1%.", "Your landlord can only raise your rent one percent this year."),
        ("outrage", "₱8,000 rent? Max ₱80 more.", "Eight thousand pesos rent? The legal increase is eighty."),
        ("urgency", "This rent cap ends Dec 31.", "This rent rule ends on December thirty-first."),
        ("fear", "Raised 10%? That may be ILLEGAL.", "Did your landlord raise rent ten percent? That may be illegal."),
        ("desire", "Check your rent in 5 seconds.", "Check if your rent hike is legal in five seconds.")],
 A=H("cream", "Your rent can only go up 1%.", ["1%."], [A("lease", 0.62, title="UPA 2026", rows=(("Rent", "₱8,000"), ("Max hike", "+₱80")))], "DHSUD/NHSB, units ₱10,000 and below. Example rent.", "Your landlord can only raise your rent one percent this year."),
 B=H("ink", "₱8,000 rent? Max ₱80 MORE.", ["₱80"], [A("price_tag", 0.6, txt="+₱80", small="MAX 2026")], "1% cap, same tenant, ₱10,000/month and below. Example rent.", "Eight thousand pesos rent? The legal increase is eighty."),
 C=H("yellow", "This rent cap ends DEC 31.", ["DEC 31."], [A("calendar", 0.6, top="ENDS", big="DEC 31")], "NHSB Resolution 2024-001 covers 2025–2026.", "This rent rule ends on December thirty-first."),
 D=H("red", "Raised 10%? That may be ILLEGAL.", ["ILLEGAL."], [A("stamp", 0.6, txt="MAX 1%")], "DHSUD rent cap 2026, units ₱10,000 and below.", "Did your landlord raise rent ten percent? That may be illegal."),
 body=[B("ink", "2026 cap: 1% a YEAR.", ["YEAR."], [A("bars2", 0.6, a="4%", b="1%", la="2024", lb="2026", ha=1.0, hb=0.25)], "4% (2024) → 2.3% (2025) → 1% (2026). DHSUD/NHSB.", "The cap keeps shrinking: four percent, then two point three, now one."),
       B("cream", "Rent ₱10,000 or LESS.", ["LESS."], [A("price_tag", 0.6, txt="≤₱10K", small="PER MONTH")], "NCR and highly urbanized cities (₱5,000 elsewhere, per RentScout).", "It covers units at ten thousand pesos a month or less in Metro Manila and big cities."),
       B("yellow", "₱8,000 → max ₱8,080.", ["₱8,080."], [A("receipt", 0.62, rows=(("Rent", "₱8,000"), ("+1%", "₱80")), total=("MAX", "₱8,080"), title="2026")], "Example rent. Our math.", "So on eight thousand, the most it can rise is eighty pesos."),
       B("red", "Twist: NEW tenant? No cap.", ["NEW"], [A("apartment", 0.6, sign="BAKANTE", price="NO CAP")], "If the unit becomes vacant, the landlord may set a new rent (Inquirer).", "The twist: it only protects you if you stay. A new tenant can be charged more."),
       B("ink", "And it ends Dec 31, 2026.", ["Dec 31,"], [A("calendar", 0.6, top="ENDS", big="2026")], "No successor rule confirmed yet (RentScout, mid-2026).", "And it ends December thirty-first, unless it's extended."),
       B("cream", "Rent × 1.01. Higher? Ask WHY.", ["WHY."], [A("magnifier", 0.6, txt="× 1.01")], "Bring it to the barangay, then DHSUD.", "The fix: rent times one point zero one. Higher? Ask why, then go to the barangay."),
       END("Save this + send it sa kasama mo sa upa.", "Part 2 tomorrow: the $1,700 air-filter fees a giant landlord charged.", YT_END,
           "Sources: Inquirer (DHSUD statement) · NHSB Res. 2024-001 via RentScout · our math", "Save this, and send it to your housemate.", "Part two tomorrow: the seventeen hundred dollar fees a giant landlord charged for air filters.", YT_SAY)],
 ig="Your landlord can only raise rent 1% this year 🏠🇵🇭\n\nFor 2026, rent on residential units at ₱10,000 a month or less (Metro Manila and highly urbanized cities) can rise by at most 1%, if you're the same tenant renewing. The cap was 4% in 2024 and 2.3% in 2025.\n\nExample: ₱8,000 rent → max ₱8,080 (our math).\n\nThe twist: it only protects you if you stay. If the unit becomes vacant, the landlord can charge a new tenant more. And the rule (NHSB Resolution 2024-001) ends Dec 31, 2026; no extension had been announced as of mid-2026.\n\nThe fix: multiply your rent by 1.01. Higher increase? Ask your landlord why, then go to the barangay and DHSUD.\n\nMagkano tinaas ng upa mo ngayong taon: wala, 1–5%, o higit 5%? 👇\n\nSources: Inquirer (DHSUD statement on NHSB Resolution 2024-001); RentScout (mid-2026). Example rent. General information, not legal advice.\n\n#upa #renting #pinoymoney #rentcontrol #moneytips",
 tt="Rent control Philippines 2026: max 1% increase (₱10,000 and below) 🏠 Magkano tinaas ng upa mo? 👇 #upa #pinoymoney #renting #moneytok",
 yt=("Your Landlord Can Only Raise Rent 1% This Year", "₱8,000 Rent? The Legal Hike Is ₱80", "This Rent Rule Ends Dec 31")))

# 6. Sat Dec 5 - Invitation Homes
S.append(dict(n=6, date="2026-12-05", slug="invitation-homes-fees", file="A Giant Landlord Charged Renters for Air Filter Delivery",
 hooks=[("outrage", "Renters paid for air-filter DELIVERY.", "Renters were charged for air filter delivery."),
        ("surprise", "Up to $1,700 a year in hidden FEES.", "Up to seventeen hundred dollars a year in fees nobody advertised."),
        ("fear", "Renting a house? Check for THESE fees.", "Renting a house? Check your lease for these fees."),
        ("ego", "A Wall Street landlord paid $48M.", "One of the biggest home landlords paid forty-eight million."),
        ("desire", "Get your deposit back: 1 trick.", "Get your whole deposit back with one habit.")],
 A=H("cream", "Renters paid for air-filter DELIVERY.", ["DELIVERY."], [A("box", 0.6), A("price_tag", 0.38, 0.74, 0.32, delay=0.5, txt="FEE", small="FILTERS")], "FTC v. Invitation Homes, Sept 2024.", "Renters were charged for air filter delivery."),
 B=H("ink", "Up to $1,700 a year in hidden FEES.", ["FEES."], [A("money_stack", 0.6, label="$1,700")], "FTC v. Invitation Homes, Sept 2024.", "Up to seventeen hundred dollars a year in fees nobody advertised."),
 C=H("yellow", "Renting a house? Check for THESE.", ["THESE."], [A("lease", 0.62, title="LEASE", rows=(("Smart home", "+$"), ("Filters", "+$")))], "FTC v. Invitation Homes, Sept 2024.", "Renting a house? Check your lease for these fees."),
 D=H("red", "A giant landlord paid $48M.", ["$48M."], [A("gavel", 0.6)], "FTC v. Invitation Homes, Sept 24, 2024.", "One of the biggest home landlords paid forty-eight million."),
 body=[B("ink", "Invitation Homes: a giant LANDLORD.", ["LANDLORD."], [A("apartment", 0.6, sign="HOUSES", price="FOR RENT")], "One of the largest US single-family landlords (FTC).", "Invitation Homes is one of America's biggest house landlords."),
       B("cream", "Smart home. Utilities. AIR FILTERS.", ["AIR"], [A("receipt", 0.62, rows=(("Smart home", "✓"), ("Utility mgmt", "✓"), ("Filter delivery", "✓")), total=("IN AD?", "NO"), title="MANDATORY")], "Fees the FTC said weren't in the advertised rent.", "The FTC said renters paid mandatory fees: smart home tech, utility management, air filter delivery."),
       B("yellow", "Up to $1,700 a YEAR.", ["YEAR."], [A("money_stack", 0.6, label="$1,700")], "FTC complaint, Sept 2024.", "Up to seventeen hundred dollars a year, on top of rent."),
       B("red", "Plus deposits KEPT.", ["KEPT."], [A("price_tag", 0.6, txt="DEPOSIT", small="KEPT")], "FTC: it also withheld security deposits for normal wear and tear.", "And the FTC said it kept security deposits for normal wear and tear."),
       B("ink", "$48 MILLION back to renters.", ["MILLION"], [A("money_stack", 0.6, label="$48M")], "FTC settlement, Sept 24, 2024. No admission.", "The twist: it paid forty-eight million to settle."),
       B("cream", "Move-in: PHOTOS of everything.", ["PHOTOS"], [A("phone", 0.6, screen="📷 MOVE-IN", sub="DATED")], "Ask for the all-in rent. Photograph every room on day one.", "The fix: ask for the all-in rent, and photograph every room the day you move in."),
       END("Save this before you rent a house + send it to a friend.", "Part 2 tomorrow: landlords owe renters $360 million. Are you one?", YT_END,
           "Sources: FTC (Sept 24, 2024) · Invitation Homes 10-K", "Save this before you rent a house, and send it to a friend.", "Part two tomorrow: landlords owe renters three hundred sixty million dollars. You might be one of them.", YT_SAY)],
 ig="Renters were charged for air-filter delivery 🏠\n\nThe FTC said Invitation Homes, one of the biggest single-family landlords in the US, advertised rents that left out mandatory fees: smart-home tech, utility management, even air-filter delivery. Up to $1,700 a year. It also said the company kept security deposits for normal wear and tear.\n\nIn Sept 2024 Invitation Homes agreed to pay $48 million, without admitting wrongdoing.\n\nThe fix: ask for the all-in monthly rent in writing, and photograph every room the day you move in (dated photos win deposit fights).\n\nWhich fee would annoy you most: smart-home, utilities, or filters? 👇 Send this to a friend renting a house.\n\nSources: FTC (Sept 24, 2024).\n\n#renting #junkfees #rent #securitydeposit #moneytips",
 tt="Invitation Homes fees: up to $1,700/yr, $48M FTC deal 🏠 Worst fee? 👇 #renting #junkfees #renttok #moneytok",
 yt=("Renters Paid for Air Filter Delivery", "A Giant Landlord Paid $48M Over Hidden Fees", "Up to $1,700 a Year in Fees Nobody Advertised")))

# 7. Sun Dec 6 - RealPage renters' settlement (Episode 5 day)
S.append(dict(n=7, date="2026-12-06", slug="realpage-360m-claim", file="Landlords Owe Renters 360 Million - Are You One",
 hooks=[("desire", "Landlords owe renters $360 MILLION.", "Landlords owe renters three hundred sixty million dollars."),
        ("urgency", "Rented 2018–2025? Claim by JAN 29.", "Did you rent between twenty eighteen and twenty twenty-five? There's a deadline."),
        ("surprise", "Greystar paid $50M. You may get some.", "Greystar paid fifty million. Some of it could be yours."),
        ("ego", "37 landlords settled. Was yours one?", "Thirty-seven landlords settled. Was yours one of them?"),
        ("fear", "Miss Jan 29 and it's GONE.", "Miss January twenty-ninth and your share is gone.")],
 A=H("cream", "Landlords owe renters $360 MILLION.", ["MILLION."], [A("money_stack", 0.6, label="$360M")], "RealPage renters' class action, 37 settlements.", "Landlords owe renters three hundred sixty million dollars."),
 B=H("ink", "Rented 2018–2025? Claim by JAN 29.", ["JAN 29."], [A("calendar", 0.6, top="CLAIM BY", big="JAN 29")], "RealPageRentalSettlement.com, deadline Jan 29, 2027.", "Did you rent between twenty eighteen and twenty twenty-five? There's a deadline."),
 C=H("yellow", "Greystar paid $50M. Some could be YOURS.", ["YOURS."], [A("money_stack", 0.6, label="$50M")], "RealPage renters' class action.", "Greystar paid fifty million. Some of it could be yours."),
 D=H("red", "37 landlords settled. Was YOURS?", ["YOURS?"], [A("apartment", 0.6, sign="SETTLED", price="37")], "RealPage renters' class action.", "Thirty-seven landlords settled. Was yours one of them?"),
 body=[B("ink", "Renters sued over the RENT SOFTWARE.", ["SOFTWARE."], [A("phone", 0.6, screen="RENT ↑", sub="SUGGESTED")], "Class action over RealPage pricing software.", "Renters sued the landlords who used Monday's rent software."),
       B("cream", "37 settlements: $359.9M.", ["$359.9M."], [A("money_stack", 0.6, label="$359.9M")], "Class counsel, Jul 2026; final approval Oct 2026.", "Thirty-seven landlords settled, for three hundred fifty-nine point nine million dollars."),
       B("yellow", "Equity $56M. Greystar $50M.", ["$56M."], [A("bars2", 0.6, a="$56M", b="$50M", la="EQUITY RES.", lb="GREYSTAR", ha=1.0, hb=0.89)], "Camden and MAA: $53M each.", "Equity Residential paid fifty-six million. Greystar, fifty."),
       B("red", "Twist: RealPage itself? NOT settled.", ["NOT"], [A("gavel", 0.6)], "RealPage hasn't settled the renters' case.", "The twist: RealPage itself still hasn't settled."),
       B("ink", "Rented Oct 2018 – Nov 2025?", ["2025?"], [A("calendar", 0.6, top="2018 →", big="2025")], "At a property that licensed RealPage software.", "If you rented at a building that used its software, from October twenty eighteen to November twenty twenty-five, you may qualify."),
       B("cream", "File by JAN 29, 2027.", ["JAN 29,"], [A("magnifier", 0.6, txt="CLAIM")], "RealPageRentalSettlement.com. Never pay a fee to file.", "The fix: check your building, and file at realpage rental settlement dot com by January twenty-ninth."),
       END("Save this + send it to everyone who rented since 2018.", "Part 2 tomorrow: the $35 fee your bank charges on a $5 coffee.", "Full episode: who really sets your rent.",
           "Sources: class counsel (Jul 21, 2026) · Camden 10-Q (Q3 2026) · Fortune", "Save this, and send it to everyone who's rented since twenty eighteen.", "Part two tomorrow: the thirty-five dollar fee your bank charges on a five dollar coffee.", "The full story of who sets your rent is on the channel now.")],
 ig="Landlords owe renters $360 million 🏢💸\n\nRenters sued landlords who used RealPage's rent-pricing software. So far 37 landlords have settled for $359.9 million: Equity Residential $56M, Greystar $50M, Camden and MAA $53M each. A judge gave final approval in Oct 2026. RealPage itself hasn't settled.\n\nYou may qualify if you rented at a property that licensed RealPage software between Oct 18, 2018 and Nov 21, 2025.\n\nThe fix: check your building and file at RealPageRentalSettlement.com by Jan 29, 2027. Filing is free; never pay anyone to claim.\n\nNew on our YouTube today: who really sets your rent.\n\nWhich landlord did you rent from: Greystar, Camden, Equity, or another? 👇 Send this to everyone who's rented since 2018.\n\nSources: class counsel release (Jul 21, 2026), Camden Q3 2026 10-Q, Fortune (Oct 3, 2025).\n\n#rent #renting #realpage #classaction #moneytips",
 tt="RealPage rent settlement claim: $359.9M, deadline Jan 29 2027 🏢 Which landlord did you have? 👇 #realpage #rent #renttok #moneytok",
 yt=("Landlords Owe Renters $360 Million", "Rented Since 2018? Claim by Jan 29", "Greystar Paid $50M. Some Could Be Yours")))

# Slots: (Reel ET, PT, PHT, TikTok, trial, YouTube Short or None). US standard time: ET = PHT - 13 h.
SLOTS = {
 "2026-11-30": ("Mon 12:00 PM ET", "9:00 AM PT", "Tue Dec 1, 1:00 AM PHT", "Mon 3:00 PM ET / Tue Dec 1, 4:00 AM PHT", "Mon 6:00 PM ET / Tue Dec 1, 7:00 AM PHT", "Mon 5:00 PM ET / Tue Dec 1, 6:00 AM PHT (moved: Ep 4 Promo B at noon)"),
 "2026-12-01": ("Tue 12:00 PM ET", "9:00 AM PT", "Wed Dec 2, 1:00 AM PHT", "Tue 3:00 PM ET / Wed Dec 2, 4:00 AM PHT", "Tue 6:00 PM ET / Wed Dec 2, 7:00 AM PHT", "Tue 12:00 PM ET / Wed Dec 2, 1:00 AM PHT"),
 "2026-12-02": ("Wed 7:00 AM ET", "4:00 AM PT", "Wed Dec 2, 8:00 PM PHT", "Wed Dec 2, 7:00 PM PHT / 6:00 AM ET", "Wed Dec 2, 9:00 PM PHT / 8:00 AM ET", "Wed Dec 2, 6:00 PM PHT / 5:00 AM ET"),
 "2026-12-03": ("Thu 12:00 PM ET", "9:00 AM PT", "Fri Dec 4, 1:00 AM PHT", "Thu 3:00 PM ET / Fri Dec 4, 4:00 AM PHT", "Thu 6:00 PM ET / Fri Dec 4, 7:00 AM PHT", "Thu 12:00 PM ET / Fri Dec 4, 1:00 AM PHT"),
 "2026-12-04": ("Fri 7:00 AM ET", "4:00 AM PT", "Fri Dec 4, 8:00 PM PHT", "Fri Dec 4, 7:00 PM PHT / 6:00 AM ET", "Fri Dec 4, 9:00 PM PHT / 8:00 AM ET", "Fri Dec 4, 6:00 PM PHT / 5:00 AM ET"),
 "2026-12-05": ("Sat 10:00 AM ET", "7:00 AM PT", "Sat Dec 5, 11:00 PM PHT", "Sat 10:00 AM ET / Sat Dec 5, 11:00 PM PHT", "Sat 6:00 PM ET / Sun Dec 6, 7:00 AM PHT", "Sat 12:00 PM ET / Sun Dec 6, 1:00 AM PHT"),
 "2026-12-06": ("Sun 10:00 AM ET", "7:00 AM PT", "Sun Dec 6, 11:00 PM PHT", "Sun 10:00 AM ET / Sun Dec 6, 11:00 PM PHT", "Sun 6:00 PM ET / Mon Dec 7, 7:00 AM PHT", None),
}

def clean(b):
    b = copy.deepcopy(b)
    for k in ("say", "tt_say", "tt_end", "yt_say", "yt_end"): b.pop(k, None)
    return b
def tt_art(lst):
    for a in lst: a["x"] = round(min(a.get("x", 0.5), 0.62) * 0.94, 3); a["s"] = round(a["s"] * 0.9, 3)
def cut(st, which):
    hook = st[which]; beats = [hook] + st["body"]
    r = dict(date=st["date"], slug=f"{WK}-{st['n']}-{st['slug']}-{which.lower()}", beats=[])
    tiktok = which == "C"; yt = which == "D"
    r["cover"] = {k: copy.deepcopy(v) for k, v in hook.items() if k in ("bg", "head", "hl", "hsize", "art", "sub")}
    for b in beats:
        nb = clean(b)
        if tiktok:
            nb["series"] = f"{SERIES} · DAY {st['n']}"; tt_art(nb.get("art", []))
            if b.get("end"): nb["end"] = b["tt_end"]
        if yt and b.get("end"): nb["end"] = b["yt_end"]
        r["beats"].append(nb)
    if tiktok: r["cover"]["series"] = f"{SERIES} · DAY {st['n']}"; tt_art(r["cover"]["art"])
    return r

if __name__ == "__main__":
    S.sort(key=lambda x: x["n"])
    out = os.path.join(D, "out"); os.makedirs(out, exist_ok=True)
    for w, nm in (("A", "reels"), ("B", "trials"), ("C", "tiktoks"), ("D", "shorts")):
        json.dump([cut(s, w) for s in S if not (w == "D" and SLOTS[s["date"]][5] is None)], open(f"{out}/{nm}.json", "w"), indent=1, ensure_ascii=False)
    lines = []
    for s in S:
        base = s["n"] * 100
        lines += [dict(id=base + o, chapter=f"day{s['n']}-hook-{k.lower()}", text=s[k]["say"]) for k, o in (("A", 10), ("B", 20), ("C", 30), ("D", 35))]
        for i, b in enumerate(s["body"][:-1]): lines.append(dict(id=base + 40 + i * 6, chapter=f"day{s['n']}-body", text=b["say"]))
        e = s["body"][-1]
        lines += [dict(id=base + 90, chapter=f"day{s['n']}-end-ig", text=e["say"]), dict(id=base + 95, chapter=f"day{s['n']}-end-tt", text=e["tt_say"]), dict(id=base + 97, chapter=f"day{s['n']}-end-yt", text=e["yt_say"])]
    json.dump(lines, open(f"{out}/thecostnerd-{WK}-lines.json", "w"), indent=1, ensure_ascii=False)
    meta = [dict(n=s["n"], date=s["date"], slug=s["slug"], file=s["file"], ph=s.get("ph", False), hooks=s["hooks"], ig=s["ig"], tt=s["tt"], yt=s["yt"], slot=SLOTS[s["date"]],
                 script=[s["A"]["say"]] + [b["say"] for b in s["body"]], heads=[s["A"]["head"]] + [b.get("head", b.get("end", "")) for b in s["body"]]) for s in S]
    json.dump(meta, open(f"{out}/meta.json", "w"), indent=1, ensure_ascii=False)
    for s in S:
        w = len(re.findall(r"[A-Za-z'-]+", " ".join([s["A"]["say"]] + [b["say"] for b in s["body"]])))
        print(s["n"], s["slug"], w, "words | IG", len(s["ig"]), "| TT", len(s["tt"]), "| YT", [len(t) for t in s["yt"]], "| hooks", [len(h[1].split()) for h in s["hooks"]])
    print(len(lines), "Kokoro lines")
