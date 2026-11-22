"""Week of Mon Nov 23 - Sun Nov 29, 2026 (W48), "Hidden fees, brand by brand". Built by the Sun Nov 22 run.
7 stories x (IG Reel hook A, IG trial hook B, TikTok hook C, YouTube Short hook D). Hook E is a spare."""
import json, copy, re, os
D = os.path.dirname(os.path.abspath(__file__))
def A(f, s=0.6, x=0.5, y=0.5, delay=None, **kw):
    d = dict(f=f, s=s, x=x, y=y)
    if kw: d["args"] = kw
    if delay is not None: d["delay"] = delay
    return d
def H(bg, head, hl, art, sub, say):
    return dict(bg=bg, head=head, hl=hl, hsize=128, art=art, sub=sub, dur=5, say=say)
def B(bg, head, hl, art, sub, say, dur=6):
    return dict(bg=bg, head=head, hl=hl, art=art, sub=sub, dur=dur, say=say)
def END(ig, tt, yt, src, say_ig, say_tt, say_yt):
    return dict(bg="ink", cta=True, end=ig, tt_end=tt, yt_end=yt, src=src, say=say_ig, tt_say=say_tt, yt_say=say_yt)

S = []
# 1. Mon Nov 23 - Verizon admin charge
S.append(dict(n=1, date="2026-11-23", slug="verizon-fee", file="Verizon Raised a Fee That Is Not a Tax",
 hooks=[("surprise", "Verizon's new fee is NOT a tax.", "Verizon just raised a fee that isn't a tax."),
        ("fear", "Check your phone bill for $4.69.", "Check your phone bill for this four sixty-nine."),
        ("outrage", "Your price lock didn't LOCK this.", "Your price lock didn't lock this fee."),
        ("urgency", "Nov 15: your phone bill went UP.", "November fifteenth, your phone bill went up."),
        ("desire", "The $46-a-year line on your bill.", "There's a forty-six dollar a year line on your bill.")],
 A=H("cream", "Verizon's new fee is NOT a tax.", ["NOT"], [A("phone", 0.5, 0.3, 0.5, screen="$4.69", sub="PER LINE"), A("price_tag", 0.42, 0.73, 0.5, delay=0.5, txt="FEE", small="NOT A TAX")], "Verizon raised it on Nov 15, 2026.", "Verizon just raised a fee that isn't a tax."),
 B=H("ink", "Check your phone bill for $4.69.", ["$4.69."], [A("receipt", 0.62, rows=(("Admin charge", "$4.69"), ("Per line", "monthly")), total=("SINCE", "NOV 15"), title="PHONE BILL")], "Verizon's Administrative and Telco Recovery Charge.", "Check your phone bill for this four sixty-nine."),
 C=H("yellow", "Your price lock didn't LOCK this.", ["LOCK"], [A("phone", 0.6, screen="LOCKED?")], "Verizon's fee went up Nov 15, 2026.", "Your price lock didn't lock this fee."),
 D=H("red", "Nov 15: your phone bill went UP.", ["UP."], [A("calendar", 0.6, top="NOV", big="15")], "Verizon's per-line admin charge: $3.78 → $4.69.", "November fifteenth, your phone bill went up."),
 body=[B("ink", "$3.78 → $4.69 per LINE.", ["$4.69"], [A("receipt", 0.62, rows=(("Before", "$3.78"), ("Nov 15", "$4.69")), total=("PER LINE", "+$0.91"), title="ADMIN CHARGE")], "Every voice line, every month (Verizon plan information page).", "On November fifteenth, Verizon's admin charge jumped from three seventy-eight to four sixty-nine. Per line, every month."),
       B("cream", "It was $3.50 last year.", ["$3.50"], [A("bars2", 0.6, a="$3.50", b="$4.69", la="2025", lb="NOW", ha=0.75, hb=1.0)], "$3.50 until Sept 2025, then $3.78 (Tom's Guide).", "It was three fifty until September twenty twenty-five."),
       B("yellow", "Family of 4: about $46 a YEAR.", ["YEAR."], [A("money_stack", 0.6, label="$46")], "Plus a 5¢ regulatory charge bump on Nov 1. 4 lines × $0.96 × 12.", "With a five cent regulatory bump, a family of four pays about forty-six dollars more a year."),
       B("red", "Verizon's own words: NOT a tax.", ["NOT"], [A("price_tag", 0.6, txt="$4.69", small="NOT A TAX")], "\"Not a governmental tax or a government imposed fee\" (Verizon surcharges page).", "In Verizon's own words, it's not a government tax. Verizon keeps it."),
       B("ink", "The 3-year price LOCK? Fees excluded.", ["LOCK?"], [A("phone", 0.6, screen="LOCKED?", sub="FEES NOT")], "The 2025 price lock excluded taxes, fees and surcharges.", "The twist: Verizon's price lock never covered fees."),
       B("cream", "Compare plans WITH the fee in.", ["WITH"], [A("magnifier", 0.6, txt="$4.69")], "It's part of the price. Count it.", "The fix: count that line when you compare plans. It's part of the price."),
       END("Save this + send it to whoever pays the family phone bill.", "Part 2 tomorrow: the $45 bag that used to fly free.", "How fees hide: full episode Sunday.",
           "Sources: Verizon plan info + surcharges pages · Tom's Guide · GeekSpin", "Save this, and send it to whoever pays the family phone bill.", "Part two tomorrow: the forty-five dollar bag that used to fly free.", "Why fees hide until the bill: the full episode drops Sunday.")],
 ig="Verizon just raised a fee that isn't a tax 📱\n\nOn Nov 15, Verizon's \"Administrative and Telco Recovery Charge\" went from $3.78 to $4.69 per voice line, every month. It was $3.50 until Sept 2025. With a 5¢ bump to its regulatory charge on Nov 1, a family of four pays about $46 more a year.\n\nVerizon's own page says it's \"not a governmental tax or a government imposed fee.\" Verizon keeps it. And the 3-year price lock? It excluded fees.\n\nThe fix: find that line on your bill and count it when you compare plans.\n\nVerizon, AT&T or T-Mobile: whose fees hit hardest? 👇 Send this to whoever pays the family bill.\n\nSources: Verizon plan information + surcharges pages (Nov 2026), Tom's Guide (Aug 2025), GeekSpin (Nov 7, 2026).\n\n#hiddenfees #verizon #phonebill #junkfees #moneytips",
 tt="Verizon fee increase Nov 2026: $4.69 per line, not a tax 📱 Verizon, AT&T or T-Mobile: worst fees? 👇 #verizon #hiddenfees #phonebill #moneytok",
 yt=("Verizon Raised a Fee That Isn't a Tax", "Check Your Phone Bill for This $4.69", "Your Price Lock Didn't Lock This Fee")))

# 2. Tue Nov 24 - Southwest bags
S.append(dict(n=2, date="2026-11-24", slug="southwest-bags", file="Southwest Free Bag Now Costs 45 Dollars",
 hooks=[("surprise", "Southwest's FREE bag now costs $45.", "Southwest's free bag now costs forty-five dollars."),
        ("nostalgia", "Remember \"bags fly free\"? It's DEAD.", "Remember bags fly free? It's gone."),
        ("fear", "Booked Southwest? Check your BOOKING date.", "Booked Southwest? Check the date you booked."),
        ("urgency", "Flying home Thursday? This bag: $45.", "Flying home for Thanksgiving? This bag costs forty-five dollars."),
        ("desire", "One number on your booking = FREE bag.", "One number on your booking gets this bag free.")],
 A=H("cream", "Southwest's FREE bag now costs $45.", ["FREE"], [A("suitcase", 0.62, tag="$45")], "First checked bag, booked on or after Apr 9, 2026.", "Southwest's free bag now costs forty-five dollars."),
 B=H("ink", "Remember \"bags fly free\"? It's DEAD.", ["DEAD."], [A("suitcase", 0.5, 0.3, 0.5, tag="FREE"), A("stamp", 0.42, 0.73, 0.5, delay=0.5, txt="ENDED")], "Southwest ended it on May 28, 2025.", "Remember bags fly free? It's gone."),
 C=H("yellow", "Booked Southwest? Check the DATE.", ["DATE."], [A("calendar", 0.6, top="BOOKED", big="APR 9")], "Bag fees rose for tickets booked on or after Apr 9, 2026.", "Booked Southwest? Check the date you booked."),
 D=H("red", "Flying home Thursday? This bag: $45.", ["$45."], [A("suitcase", 0.62, tag="$45", color=(46, 150, 92, 255))], "Southwest, first checked bag, 2026.", "Flying home for Thanksgiving? This bag costs forty-five dollars."),
 body=[B("ink", "May 28, 2025: free bags ENDED.", ["ENDED."], [A("calendar", 0.6, top="MAY 28", big="2025")], "Southwest bag policy change.", "Southwest's bags fly free ended on May twenty-eighth, twenty twenty-five."),
       B("cream", "Bag 1: $35. Bag 2: $45.", ["$35."], [A("receipt", 0.62, rows=(("Bag 1", "$35"), ("Bag 2", "$45")), total=("2025", "$80"), title="CHECKED BAGS")], "Flights on or after May 28, 2025.", "First bag, thirty-five dollars. Second bag, forty-five."),
       B("yellow", "April 2026: +$10 EACH.", ["EACH."], [A("bars2", 0.6, a="$35", b="$45", la="2025", lb="2026", ha=0.78, hb=1.0)], "Now $45 and $55 (Southwest, NBC DFW, Apr 9, 2026).", "Then in April twenty twenty-six, both went up ten dollars. Now it's forty-five and fifty-five."),
       B("ink", "The BOOKING date counts.", ["BOOKING"], [A("calendar", 0.6, top="BOOKED", big="APR 9")], "Not the flight date (Southwest bag policy).", "And it goes by when you booked, not when you fly."),
       B("red", "Family of 4, 2 bags each: $800.", ["$800."], [A("suitcase", 0.5, 0.3, 0.5, tag="$45"), A("suitcase", 0.5, 0.72, 0.5, delay=0.3, tag="$55", color=(216, 38, 30, 255))], "Round trip: 4 × ($45 + $55) × 2 flights.", "A family of four, with two bags each? Eight hundred dollars, round trip.", 7),
       B("cream", "Card holder on the booking = bag 1 FREE.", ["FREE."], [A("member_card", 0.6)], "Rapid Rewards credit cardholders' first bag is free. Choice Extra, A-List Preferred and active-duty military get 2.", "The fix: put a Southwest cardholder's Rapid Rewards number on the booking. The first bag is free."),
       END("Save this before you pack + send it to your travel buddy.", "Part 2 tomorrow: same eggs, five different prices.", "How fees hide: full episode Sunday.",
           "Sources: southwest.com/bagpolicy · NBC DFW (Apr 9, 2026) · Nasdaq (May 2025)", "Save this before you pack, and send it to your travel buddy.", "Part two tomorrow: same eggs, five different prices.", "Why fees hide until checkout: the full episode drops Sunday.")],
 ig="Southwest's free bag now costs $45 🧳\n\n\"Bags fly free\" ended on May 28, 2025: $35 for the first bag, $45 for the second. Then for tickets booked on or after April 9, 2026, both went up $10, to $45 and $55. It goes by the booking date, not the flight date.\n\nA family of four with two bags each: $800 round trip.\n\nThe fix: if anyone holds a Southwest Rapid Rewards credit card, put their number on the booking. The first bag is free.\n\nCarry-on only, or check it and pay? 👇 Send this to your travel buddy.\n\nSources: Southwest bag policy (southwest.com/bagpolicy), NBC DFW (Apr 9, 2026), Nasdaq (May 29, 2025). Example family math.\n\n#southwestairlines #baggagefees #hiddenfees #thanksgivingtravel #traveltips",
 tt="Southwest bag fees 2026: $45 first bag, $55 second 🧳 Carry-on only or pay? 👇 #southwestairlines #baggagefees #traveltok #hiddenfees",
 yt=("Southwest's Free Bag Now Costs $45", "Bags Fly Free Is Dead. Here's the New Bill", "This Number Gets Your Southwest Bag Free")))

# 3. Wed Nov 25 - Instacart eggs
S.append(dict(n=3, date="2026-11-25", slug="instacart-eggs", file="Same Eggs Five Different Prices on Instacart",
 hooks=[("surprise", "Same eggs. FIVE different prices.", "Same eggs. Five different prices."),
        ("outrage", "Instacart showed shoppers DIFFERENT prices.", "Instacart showed different shoppers different prices."),
        ("fear", "Your grocery app may charge you MORE.", "Your grocery app might charge you more than your neighbor."),
        ("ego", "Your neighbor paid less for the SAME eggs.", "Your neighbor paid less for the same eggs."),
        ("urgency", "Thanksgiving groceries on an app? Check THIS.", "Ordering Thanksgiving groceries on an app? Check this first.")],
 A=H("cream", "Same eggs. FIVE prices.", ["FIVE"], [A("egg_carton", 0.62, label="$3.99?")], "One D.C. Safeway, on Instacart, 2025.", "Same eggs. Five different prices."),
 B=H("ink", "Instacart showed shoppers DIFFERENT prices.", ["DIFFERENT"], [A("phone", 0.5, 0.3, 0.5, screen="$3.99"), A("phone", 0.5, 0.72, 0.5, delay=0.4, screen="$4.79")], "Same item, same store, same time (Consumer Reports test).", "Instacart showed different shoppers different prices."),
 C=H("yellow", "Your grocery app may charge you MORE.", ["MORE."], [A("egg_carton", 0.62, label="$4.79")], "A 2025 test of Instacart prices.", "Your grocery app might charge you more than your neighbor."),
 D=H("red", "Your neighbor paid less for the SAME eggs.", ["SAME"], [A("egg_carton", 0.62, label="$3.99")], "Instacart price test, 2025.", "Your neighbor paid less for the same eggs."),
 body=[B("ink", "One Safeway. One dozen EGGS.", ["EGGS."], [A("egg_carton", 0.62, label="")], "Washington, D.C., ordered on Instacart.", "One Safeway in Washington, D.C. One dozen eggs, ordered on Instacart."),
       B("cream", "Five shoppers. Five PRICES.", ["PRICES."], [A("receipt", 0.62, rows=(("Shopper 1", "$3.99"), ("Shopper 2", "$4.28"), ("Shopper 3", "$4.59"), ("Shopper 4", "$4.69")), total=("Shopper 5", "$4.79"), title="1 DOZEN EGGS")], "Consumer Reports, Groundwork Collaborative, More Perfect Union, Sept 2025.", "Five shoppers saw five prices. From three ninety-nine to four seventy-nine."),
       B("yellow", "3 in 4 items: MORE than one price.", ["MORE"], [A("magnifier", 0.6, txt="3 in 4")], "Over 400 volunteers in the test.", "Nearly three in four items showed up at more than one price."),
       B("ink", "Up to $1,200 a YEAR.", ["YEAR."], [A("money_stack", 0.6, label="$1,200")], "Consumer Reports' estimate of the gap for one household.", "Consumer Reports says that could cost a household over twelve hundred dollars a year."),
       B("red", "$60M. Then the tests ENDED.", ["ENDED."], [A("stamp", 0.6, txt="ENDED", color="yellow")], "FTC refund settlement Dec 18, 2025 · price tests ended Dec 22, 2025.", "In December twenty twenty-five, Instacart agreed to sixty million in refunds over hidden fees. Four days later, the price tests ended.", 7),
       B("cream", "Check the pricing note + SERVICE fee.", ["SERVICE"], [A("phone", 0.6, screen="PRICING", sub="POLICY")], "Tap the store's pricing policy: does it mark up prices vs in-store?", "The fix: tap the store's pricing policy before checkout, and check the service fee line."),
       END("Save this before your Thanksgiving grocery order.", "Part 2 tomorrow: the $6.95 box in your rental car.", "How fees hide: full episode Sunday.",
           "Sources: FTC (Dec 18, 2025) · Consumer Reports (Dec 2025) · Instacart (Dec 22, 2025)", "Save this before your Thanksgiving grocery order.", "Part two tomorrow: the six ninety-five box in your rental car.", "Why fees hide until checkout: the full episode drops Sunday.")],
 ig="Same eggs. Five different prices 🥚\n\nIn a 2025 test, five shoppers ordering one dozen eggs from the same D.C. Safeway on Instacart saw five prices: $3.99, $4.28, $4.59, $4.69 and $4.79. Across 400+ volunteers, nearly 3 in 4 items showed up at more than one price. Consumer Reports estimated the gap could cost a household over $1,200 a year.\n\nIn Dec 2025 Instacart agreed to $60M in refunds to settle the FTC's hidden-fee case. Four days later it ended the price tests.\n\nThe fix: tap the store's pricing policy before checkout (does it mark up prices?) and check the service-fee line.\n\nApp or store for your Thanksgiving groceries? 👇\n\nSources: FTC (Dec 18, 2025), Consumer Reports / Groundwork Collaborative / More Perfect Union (Dec 2025), Instacart (Dec 22, 2025).\n\n#instacart #groceryprices #hiddenfees #thanksgiving #moneytips",
 tt="Instacart prices: same eggs, 5 different prices 🥚 App or store for Thanksgiving groceries? 👇 #instacart #groceryprices #hiddenfees #moneytok",
 yt=("Same Eggs, Five Prices on Instacart", "Your Neighbor Paid Less for the Same Eggs", "Instacart Ended This 4 Days After a $60M Deal")))

# 4. Thu Nov 26 (Thanksgiving) - rental car toll box
S.append(dict(n=4, date="2026-11-26", slug="rental-toll-box", file="This Box in Your Rental Car Costs 6.95 a Day",
 hooks=[("fear", "This box in your rental = $6.95 a DAY.", "This box in your rental car costs six ninety-five a day."),
        ("surprise", "One toll. Then a $6.95 FEE.", "One toll. Then a six ninety-five fee."),
        ("outrage", "Rental cars charge the HIGHEST toll rate.", "Rental cars charge you the highest toll rate there is."),
        ("urgency", "Renting a car this week? Close THIS box.", "Renting a car this week? Keep this box closed."),
        ("desire", "Skip the rental toll fee in 3 seconds.", "Here's how to skip the rental car toll fee.")],
 A=H("cream", "This box = $6.95 a DAY.", ["DAY."], [A("toll_box", 0.66, fee="$6.95")], "Avis e-Toll convenience fee, per toll day.", "This box in your rental car costs six ninety-five a day."),
 B=H("ink", "One toll. Then a $6.95 FEE.", ["FEE."], [A("car_key", 0.5, 0.3, 0.5), A("toll_box", 0.46, 0.72, 0.5, delay=0.4, fee="$6.95")], "Avis e-Toll, plus the toll itself.", "One toll. Then a six ninety-five fee."),
 C=H("yellow", "Rentals charge the HIGHEST toll rate.", ["HIGHEST"], [A("toll_box", 0.62, fee="MAX")], "Avis e-Toll terms.", "Rental cars charge you the highest toll rate there is."),
 D=H("red", "Renting a car this week? Close THIS box.", ["THIS"], [A("toll_box", 0.62, fee="$6.95")], "Rental-car toll fees, 2026.", "Renting a car this week? Keep this box closed."),
 body=[B("ink", "Rent a car. Hit ONE toll.", ["ONE"], [A("car_key", 0.62)], "Cashless toll roads can't take cash.", "Rent an Avis car, and drive through one cashless toll."),
       B("cream", "+$6.95 for that DAY.", ["DAY."], [A("toll_box", 0.62, fee="$6.95")], "Up to $34.95 per rental (Avis e-Toll, DE/IL/IN terms).", "That's a six ninety-five fee for the day, up to thirty-four ninety-five a rental."),
       B("yellow", "Plus the HIGHEST toll rate.", ["HIGHEST"], [A("receipt", 0.62, rows=(("Toll", "top cash rate"), ("Fee", "$6.95")), total=("DISCOUNTS", "NONE"), title="TOLL DAY")], "Highest non-discounted cash rate (avis.com).", "Plus the toll itself, at the highest cash rate, with no discounts."),
       B("ink", "Unlimited plan: up to $25.99 a DAY.", ["DAY."], [A("price_tag", 0.6, txt="$25.99", small="PER DAY")], "e-Toll Unlimited, $10.99–$25.99 every rental day, tolls or not.", "Or pay up to twenty-five ninety-nine a day for unlimited tolls, used or not."),
       B("red", "Hertz got SUED for this.", ["SUED"], [A("gavel", 0.6)], "San Francisco settlement, $3.65M, Feb 2019 (CBS SF).", "Hertz once charged its fee for the whole rental, even for one bridge. San Francisco sued. Hertz paid three point six five million.", 7),
       B("cream", "Avoid tolls ON. Or bring YOUR pass.", ["YOUR"], [A("phone", 0.6, screen="AVOID", sub="TOLLS: ON")], "Keep the rental's box closed. Some roads let you pay the toll authority online.", "The fix: turn on avoid tolls, or bring your own pass and keep the box closed."),
       END("Save this before your next road trip.", "Part 2 tomorrow: the shelf price that's wrong at the register.", "How fees hide: full episode Sunday.",
           "Sources: avis.com e-Toll · CBS SF (Feb 19, 2019) · Upgraded Points", "Save this before your next road trip.", "Part two tomorrow: the shelf price that's wrong at the register.", "Why fees hide until the bill: the full episode drops Sunday.")],
 ig="This box in your rental car costs $6.95 a day 🚗\n\nDrive an Avis rental through one cashless toll and you pay a $6.95 convenience fee for that day (up to $34.95 a rental), plus the toll at the highest cash rate. Or the unlimited plan: $10.99–$25.99 every rental day, tolls or not (terms vary by location).\n\nHertz used to charge its daily fee for the whole rental, even for one bridge crossing. San Francisco sued; Hertz settled for $3.65M in 2019.\n\nThe fix: turn on \"Avoid tolls\" in your maps app, or bring your own toll pass and keep the rental's box closed.\n\nAvoid tolls or pay the fee? 👇 Send this to whoever's driving home this week.\n\nSources: Avis e-Toll page (avis.com), CBS SF (Feb 19, 2019), Upgraded Points.\n\n#rentalcar #tolls #hiddenfees #roadtrip #traveltips",
 tt="Rental car toll fees: $6.95 a day + highest toll rate 🚗 Avoid tolls or pay? 👇 #rentalcar #tolls #hiddenfees #traveltok",
 yt=("This Box in Your Rental Car Costs $6.95 a Day", "One Toll, Then a $6.95 Fee", "Rental Cars Charge the Highest Toll Rate")))

# 5. Fri Nov 27 (Black Friday) - Dollar General shelf vs register
S.append(dict(n=5, date="2026-11-27", slug="dollar-general-shelf", file="FTC Says Dollar General Shelf Prices Were Wrong",
 hooks=[("outrage", "FTC: Dollar General's shelf prices were WRONG.", "The FTC says Dollar General's shelf prices were wrong."),
        ("surprise", "One store got 76% of prices WRONG.", "One store got seventy-six percent of its prices wrong."),
        ("fear", "Black Friday: the register may NOT match.", "This Black Friday, the register might not match the shelf."),
        ("urgency", "Before you pay today: watch the SCREEN.", "Before you pay today, watch the screen."),
        ("desire", "Family Dollar shoppers: a $40M refund fund.", "Family Dollar shoppers, there's a forty million dollar refund fund.")],
 A=H("cream", "FTC: Dollar General's prices were WRONG.", ["WRONG."], [A("price_tag", 0.5, 0.3, 0.5, txt="$3.00", small="SHELF"), A("receipt", 0.46, 0.72, 0.5, delay=0.5, rows=(("Shelf", "$3.00"), ("Register", "$3.75")), total=("YOU PAY", "MORE"), title="EXAMPLE")], "FTC + 20 states sued, Oct 26, 2026. Example prices.", "The FTC says Dollar General's shelf prices were wrong."),
 B=H("ink", "One store got 76% of prices WRONG.", ["76%"], [A("stamp", 0.6, txt="76%")], "A Dollar General in Hamilton, Ohio, state inspection, Oct 2022.", "One store got seventy-six percent of its prices wrong."),
 C=H("yellow", "Black Friday: the register may NOT match.", ["NOT"], [A("price_tag", 0.6, txt="$3.00", small="SHELF")], "FTC v. Dollar General, Oct 2026. Example price.", "This Black Friday, the register might not match the shelf."),
 D=H("red", "Before you pay today: watch the SCREEN.", ["SCREEN."], [A("receipt", 0.62, rows=(("Shelf", "$3.00"), ("Register", "$3.75")), total=("CHECK", "IT"), title="EXAMPLE")], "Shelf vs register. Example prices.", "Before you pay today, watch the screen."),
 body=[B("ink", "Oct 26: FTC + 20 states SUE.", ["SUE."], [A("gavel", 0.6)], "Charging more at the register than the shelf. Allegations; Dollar General denies them.", "In October, the FTC and twenty states sued Dollar General, for charging more at the register than on the shelf."),
       B("cream", "One Ohio store: 76% WRONG.", ["WRONG."], [A("stamp", 0.6, txt="76%", color="red")], "Hamilton, Ohio, state inspection, Oct 2022 (via Fortune).", "One Ohio store had a seventy-six percent error rate."),
       B("yellow", "4,300+ failed price checks.", ["4,300+"], [A("magnifier", 0.6, txt="4,300+")], "23 states, 2022–2025 (Guardian investigation, via Fortune).", "In twenty-three states: over four thousand three hundred failed price checks."),
       B("ink", "Nov 12: Family Dollar pays $63M.", ["$63M."], [A("money_stack", 0.6, label="$63M")], "FTC + 17 states settlement: $40M refund fund, $20M discounts.", "And on November twelfth, Family Dollar settled a similar case for sixty-three million dollars."),
       B("red", "The fines didn't FIX it.", ["FIX"], [A("stamp", 0.6, txt="AGAIN", color="yellow")], "Wisconsin stores failed 31% of checks two years after settling (Fortune).", "The twist: the fines didn't fix it. Wisconsin stores still failed almost a third of checks.", 7),
       B("cream", "Snap the TAG. Watch the screen.", ["TAG."], [A("phone", 0.6, screen="SNAP", sub="THE TAG")], "Ask for the shelf price. Dollar General says staff should correct any difference.", "The fix: snap the shelf tag, and watch the screen as it scans."),
       END("Save this for Black Friday + send it to your deal hunter.", "Part 2 tomorrow: Amazon may owe you $200.", "How fees hide: full episode Sunday.",
           "Sources: FTC (Oct 26 + Nov 12, 2026) · Fortune (Oct 28, 2026) · First Alert 4", "Save this for Black Friday, and send it to your deal hunter.", "Part two tomorrow: Amazon may owe you two hundred dollars.", "Why prices change at checkout: the full episode drops Sunday.")],
 ig="The FTC says Dollar General's shelf prices were wrong 🏷️\n\nOn Oct 26, 2026 the FTC and 20 states sued Dollar General for charging more at the register than on the shelf (allegations; Dollar General denies them). One Ohio store had a 76% error rate in a 2022 state check, and there were 4,300+ failed price inspections across 23 states (2022–2025).\n\nOn Nov 12, Family Dollar settled a similar case for $63M. Earlier state fines didn't fix it: Wisconsin stores still failed 31% of checks two years after settling.\n\nThe fix: snap the shelf tag, watch the screen as it scans, and ask for the shelf price.\n\nEver caught a price that didn't match? Shelf or register: which was higher? 👇\n\nSources: FTC (Oct 26 & Nov 12, 2026), Fortune (Oct 28, 2026), First Alert 4 (Oct 27, 2026). Example prices on screen.\n\n#blackfriday #dollargeneral #hiddenfees #shoppingtips #moneytips",
 tt="Dollar General FTC lawsuit: shelf price vs register 🏷️ Ever caught a mismatch? 👇 #dollargeneral #blackfriday #shoppingtips #moneytok",
 yt=("FTC: Dollar General's Shelf Prices Were Wrong", "One Store Got 76% of Its Prices Wrong", "Before You Pay Today, Watch the Screen")))

# 6. Sat Nov 28 - Amazon Prime settlement
S.append(dict(n=6, date="2026-11-28", slug="amazon-prime-200", file="Amazon May Owe You 200 Dollars - Check Your Email",
 hooks=[("desire", "Amazon may owe you $200.", "Amazon may owe you two hundred dollars."),
        ("surprise", "Amazon's Prime payout: $51 → $200.", "Amazon's Prime payout just went from fifty-one dollars to two hundred."),
        ("fear", "Ignored an Amazon email? It may be VOID.", "Ignored an Amazon email? Your payment may be void."),
        ("urgency", "Search your inbox for THIS payment.", "Search your inbox for this payment, today."),
        ("ego", "Millions got paid. Did you ACCEPT yours?", "Millions got paid. Did you accept yours?")],
 A=H("cream", "Amazon may owe you $200.", ["$200."], [A("box", 0.5, 0.3, 0.52), A("price_tag", 0.45, 0.73, 0.46, delay=0.5, txt="$200", small="UP TO")], "FTC Prime settlement, revised Sept 2026.", "Amazon may owe you two hundred dollars."),
 B=H("ink", "Prime payout: $51 → $200.", ["$200."], [A("bars2", 0.6, a="$51", b="$200", la="BEFORE", lb="NOW", ha=0.26, hb=1.0)], "Cap raised by court order, Sept 17, 2026 (FTC).", "Amazon's Prime payout just went from fifty-one dollars to two hundred."),
 C=H("yellow", "Ignored an Amazon email? It may be VOID.", ["VOID."], [A("stamp", 0.6, txt="VOID", color="red")], "Unaccepted Prime settlement payments were voided (FTC).", "Ignored an Amazon email? Your payment may be void."),
 D=H("red", "Search your inbox for THIS payment.", ["THIS"], [A("magnifier", 0.6, txt="PRIME")], "Amazon Prime FTC settlement, 2026.", "Search your inbox for this payment, today."),
 body=[B("ink", "$2.5 BILLION settlement.", ["BILLION"], [A("money_stack", 0.6, label="$2.5B")], "$1B penalty + up to $1.5B refunds, over Prime sign-ups and cancelling (FTC).", "Amazon agreed to a two point five billion dollar FTC settlement, over Prime sign-ups and cancelling."),
       B("cream", "$845M+ already PAID.", ["PAID."], [A("money_stack", 0.6, label="$845M")], "By September 2026 (FTC).", "Over eight hundred forty-five million has been paid out."),
       B("yellow", "Cap raised: $51 → $200.", ["$200."], [A("bars2", 0.6, a="$51", b="$200", la="BEFORE", lb="NOW", ha=0.26, hb=1.0)], "Revised court order, Sept 17, 2026 (FTC).", "Then a court raised the cap, from fifty-one dollars to two hundred."),
       B("ink", "Auto payments since OCT 1.", ["OCT"], [A("calendar", 0.6, top="OCT 1", big="2026")], "For people who used 11–20 Prime benefits in a year (FTC).", "Automatic payments started October first, for people who used eleven to twenty Prime benefits."),
       B("red", "Not accepted? VOIDED.", ["VOIDED."], [A("stamp", 0.6, txt="VOID", color="yellow")], "Unaccepted payments were voided; top-ups depend on how much is accepted.", "The twist: payments nobody accepted were voided.", 7),
       B("cream", "Search your email. ACCEPT it.", ["ACCEPT"], [A("phone", 0.6, screen="ACCEPT", sub="PAYMENT")], "The FTC never charges a fee to unlock a payment.", "The fix: search your email for the Prime payment, and accept it. Never pay a fee to unlock one."),
       END("Save this + send it to everyone who has Prime.", "Part 2 tomorrow: $16.4 billion in ticket fees.", "How fees hide: full episode tomorrow.",
           "Sources: FTC (Sept 17, 2026) · Axios (Nov 19, 2025)", "Save this, and send it to everyone who has Prime.", "Part two tomorrow: sixteen point four billion dollars in ticket fees.", "Why fees hide until checkout: the full episode drops tomorrow.")],
 ig="Amazon may owe you $200 📦\n\nAmazon agreed to a $2.5 billion settlement with the FTC over Prime sign-ups and a hard-to-cancel process: a $1B penalty plus up to $1.5B in refunds. By September 2026 more than $845M had been paid. Then a revised court order (Sept 17, 2026) raised the cap from $51 to $200, and automatic payments started Oct 1 for people who used 11–20 Prime benefits in a year.\n\nThe twist: payments people never accepted were voided, and how much is accepted decides whether anyone gets a top-up.\n\nThe fix: search your email for the Prime settlement payment and accept it. The FTC never charges a fee to unlock a payment.\n\nGot your payment yet: yes, no, or never checked? 👇 Send this to everyone with Prime.\n\nSources: FTC (Sept 17, 2026), Axios (Nov 19, 2025).\n\n#amazonprime #amazon #ftc #refund #moneytips",
 tt="Amazon Prime settlement payment: up to $200, check your email 📦 Got yours? 👇 #amazonprime #amazon #refund #moneytok",
 yt=("Amazon May Owe You $200", "Amazon's Prime Payout Just Went From $51 to $200", "Ignored This Amazon Email? It May Be Void")))

# 7. Sun Nov 29 - Ticketmaster (Ep 4 day)
S.append(dict(n=7, date="2026-11-29", slug="ticketmaster-fees", file="Fans Paid Ticketmaster 16.4 Billion in Fees",
 hooks=[("outrage", "$16.4 BILLION in ticket fees.", "Fans paid Ticketmaster sixteen point four billion dollars in fees."),
        ("surprise", "Ticket fees can add 44%.", "Ticket fees can add forty-four percent."),
        ("fear", "That $100 ticket? Up to $144.", "That hundred dollar ticket? Up to a hundred forty-four."),
        ("ego", "A jury called Ticketmaster a MONOPOLY.", "A jury said Ticketmaster had a monopoly."),
        ("urgency", "Buying concert gifts? Check the FIRST screen.", "Buying concert tickets as a gift? Check the first screen.")],
 A=H("cream", "$16.4 BILLION in ticket FEES.", ["FEES."], [A("ticket", 0.62, txt="FEES")], "FTC lawsuit vs Ticketmaster, Sept 2025. Allegations.", "Fans paid Ticketmaster sixteen point four billion dollars in fees."),
 B=H("ink", "Ticket fees can add 44%.", ["44%."], [A("receipt", 0.62, rows=(("Ticket", "$100"), ("Fees", "+$44")), total=("TOTAL", "$144"), title="EXAMPLE")], "FTC's allegation. Example prices.", "Ticket fees can add forty-four percent."),
 C=H("yellow", "That $100 ticket? Up to $144.", ["$144."], [A("ticket", 0.62, txt="$144")], "FTC allegation: fees up to 44%. Example price.", "That hundred dollar ticket? Up to a hundred forty-four."),
 D=H("red", "A jury called Ticketmaster a MONOPOLY.", ["MONOPOLY."], [A("gavel", 0.6)], "Federal jury, Apr 15, 2026 (PBS).", "A jury said Ticketmaster had a monopoly."),
 body=[B("ink", "2019–2024: $16.4B in FEES.", ["FEES."], [A("money_stack", 0.6, label="$16.4B")], "FTC lawsuit, Sept 18, 2025. Allegations, not a ruling.", "The FTC says fans paid sixteen point four billion in Ticketmaster fees, in six years."),
       B("cream", "Fees: up to +44%.", ["+44%."], [A("receipt", 0.62, rows=(("Ticket", "$100"), ("Fees", "+$44")), total=("TOTAL", "$144"), title="EXAMPLE")], "FTC allegation. Example prices.", "Fees can add up to forty-four percent. A hundred dollar ticket becomes a hundred forty-four."),
       B("yellow", "April 2026: jury says MONOPOLY.", ["MONOPOLY."], [A("gavel", 0.6)], "Manhattan federal jury, Apr 15, 2026 (PBS NewsHour).", "In April, a federal jury found Live Nation and Ticketmaster had a monopoly."),
       B("ink", "Overcharge: $1.72 a TICKET.", ["TICKET."], [A("price_tag", 0.6, txt="$1.72", small="PER TICKET")], "Jury finding, 22 states (PBS NewsHour).", "With an overcharge of a dollar seventy-two a ticket, in twenty-two states."),
       B("red", "Showing the total LATE isn't enough.", ["LATE"], [A("stamp", 0.6, txt="LATE", color="yellow")], "Sept 2026: court let the FTC's fee case proceed (All About Advertising Law).", "The twist: a court said showing the total at checkout isn't enough. That case goes on.", 7),
       B("cream", "Compare the ALL-IN price first.", ["ALL-IN"], [A("ticket", 0.6, txt="ALL-IN")], "Since May 12, 2025, ticket sites must show the total up front (FTC fees rule).", "The fix: ticket sites must show the all in price up front. Compare that, never the headline."),
       END("Save this + send it to whoever buys the concert tickets.", "Part 2 tomorrow: the software that may set your rent.", "Full hidden-fees episode: out now.",
           "Sources: FTC (Sept 18, 2025) · PBS NewsHour (Apr 15, 2026) · All About Advertising Law (Oct 2026)", "Save this, and send it to whoever buys the concert tickets.", "Part two tomorrow: the software that may set your rent.", "Why hidden fees work on you: the full episode is out now.")],
 ig="Fans paid Ticketmaster $16.4 billion in fees 🎟️\n\nThe FTC's Sept 2025 lawsuit says fans paid $16.4B in Ticketmaster fees from 2019 to 2024, and that mandatory fees could add up to 44% (allegations, not a ruling). In April 2026 a federal jury found Live Nation and Ticketmaster had a monopoly over big concert venues, with an overcharge of $1.72 a ticket in 22 states. And in Sept 2026 a court let the FTC's fee case go ahead: showing the total at checkout doesn't fix a misleading price earlier on.\n\nThe fix: since May 2025 ticket sites must show the all-in price up front. Compare that number, never the headline.\n\nConcert, sports or theater: where have you paid the worst fees? 👇\n\nFull hidden-fees investigation on our YouTube today.\n\nSources: FTC (Sept 18, 2025), PBS NewsHour (Apr 15, 2026), All About Advertising Law (Oct 14, 2026). Example prices on screen.\n\n#ticketmaster #hiddenfees #concerttickets #junkfees #moneytips",
 tt="Ticketmaster fees: $16.4B, up to 44% a ticket 🎟️ Worst fees: concerts, sports or theater? 👇 #ticketmaster #hiddenfees #concerttickets #moneytok",
 yt=("Fans Paid Ticketmaster $16.4 Billion in Fees", "Ticket Fees Can Add 44%. Here's the Fix", "A Jury Called Ticketmaster a Monopoly")))

# Slots: (Reel ET, PT, PHT, TikTok, trial, YouTube Short or None)
SLOTS = {
 "2026-11-23": ("Mon 12:00 PM ET", "9:00 AM PT", "Tue Nov 24, 1:00 AM PHT", "Mon 3:00 PM ET / Tue Nov 24, 4:00 AM PHT", "Mon 6:00 PM ET / Tue Nov 24, 7:00 AM PHT", "Mon 5:00 PM ET / Tue Nov 24, 6:00 AM PHT (moved: bonus teaser at noon)"),
 "2026-11-24": ("Tue 12:00 PM ET", "9:00 AM PT", "Wed Nov 25, 1:00 AM PHT", "Tue 3:00 PM ET / Wed Nov 25, 4:00 AM PHT", "Tue 6:00 PM ET / Wed Nov 25, 7:00 AM PHT", "Tue 5:00 PM ET / Wed Nov 25, 6:00 AM PHT (moved: bonus long-form at noon)"),
 "2026-11-25": ("Wed 12:00 PM ET", "9:00 AM PT", "Thu Nov 26, 1:00 AM PHT", "Wed 3:00 PM ET / Thu Nov 26, 4:00 AM PHT", "Wed 6:00 PM ET / Thu Nov 26, 7:00 AM PHT", None),
 "2026-11-26": ("Thu 12:00 PM ET", "9:00 AM PT", "Fri Nov 27, 1:00 AM PHT", "Thu 3:00 PM ET / Fri Nov 27, 4:00 AM PHT", "Thu 6:00 PM ET / Fri Nov 27, 7:00 AM PHT", "Thu 5:00 PM ET / Fri Nov 27, 6:00 AM PHT (moved: bonus Promo B at noon)"),
 "2026-11-27": ("Fri 10:00 AM ET", "7:00 AM PT", "Fri Nov 27, 11:00 PM PHT", "Fri 3:00 PM ET / Sat Nov 28, 4:00 AM PHT", "Fri 6:00 PM ET / Sat Nov 28, 7:00 AM PHT", "Fri 5:00 PM ET / Sat Nov 28, 6:00 AM PHT"),
 "2026-11-28": ("Sat 10:00 AM ET", "7:00 AM PT", "Sat Nov 28, 11:00 PM PHT", "Sat 10:00 AM ET / Sat Nov 28, 11:00 PM PHT", "Sat 6:00 PM ET / Sun Nov 29, 7:00 AM PHT", "Sat 12:00 PM ET / Sun Nov 29, 1:00 AM PHT"),
 "2026-11-29": ("Sun 10:00 AM ET", "7:00 AM PT", "Sun Nov 29, 11:00 PM PHT", "Sun 10:00 AM ET / Sun Nov 29, 11:00 PM PHT", "Sun 6:00 PM ET / Mon Nov 30, 7:00 AM PHT", None),
}

def clean(b):
    b = copy.deepcopy(b)
    for k in ("say", "tt_say", "tt_end", "yt_say", "yt_end"): b.pop(k, None)
    return b

def cut(st, which):
    hook = st[which]; beats = [hook] + st["body"]
    r = dict(date=st["date"], slug=f"w48-{st['n']}-{st['slug']}-{which.lower()}", beats=[])
    tiktok = which == "C"; yt = which == "D"
    r["cover"] = {k: copy.deepcopy(v) for k, v in hook.items() if k in ("bg", "head", "hl", "hsize", "art", "sub")}
    for b in beats:
        nb = clean(b)
        if tiktok:
            nb["series"] = f"HIDDEN FEES · DAY {st['n']}"
            for a in nb.get("art", []): a["x"] = round(min(a.get("x", 0.5), 0.62) * 0.94, 3); a["s"] = round(a["s"] * 0.9, 3)
            if b.get("end"): nb["end"] = b["tt_end"]
        if yt and b.get("end"): nb["end"] = b["yt_end"]
        r["beats"].append(nb)
    if tiktok:
        r["cover"]["series"] = f"HIDDEN FEES · DAY {st['n']}"
        for a in r["cover"]["art"]: a["x"] = round(min(a.get("x", 0.5), 0.62) * 0.94, 3); a["s"] = round(a["s"] * 0.9, 3)
    return r

if __name__ == "__main__":
    out = os.path.join(D, "out"); os.makedirs(out, exist_ok=True)
    for w, nm in (("A", "reels"), ("B", "trials"), ("C", "tiktoks"), ("D", "shorts")):
        json.dump([cut(s, w) for s in S if not (w == "D" and SLOTS[s["date"]][5] is None)], open(f"{out}/{nm}.json", "w"), indent=1, ensure_ascii=False)
    # Kokoro: ids = day*100 + 10/20/30/35 hooks A-D, 40, 46, 52... body, 90 IG end, 95 TikTok end, 97 YouTube end
    lines = []
    for s in S:
        base = s["n"] * 100
        lines += [dict(id=base + o, chapter=f"day{s['n']}-hook-{k.lower()}", text=s[k]["say"]) for k, o in (("A", 10), ("B", 20), ("C", 30), ("D", 35))]
        for i, b in enumerate(s["body"][:-1]): lines.append(dict(id=base + 40 + i * 6, chapter=f"day{s['n']}-body", text=b["say"]))
        e = s["body"][-1]
        lines += [dict(id=base + 90, chapter=f"day{s['n']}-end-ig", text=e["say"]), dict(id=base + 95, chapter=f"day{s['n']}-end-tt", text=e["tt_say"]), dict(id=base + 97, chapter=f"day{s['n']}-end-yt", text=e["yt_say"])]
    json.dump(lines, open(f"{out}/thecostnerd-w48-lines.json", "w"), indent=1, ensure_ascii=False)
    meta = [dict(n=s["n"], date=s["date"], slug=s["slug"], file=s["file"], hooks=s["hooks"], ig=s["ig"], tt=s["tt"], yt=s["yt"], slot=SLOTS[s["date"]],
                 script=[s["A"]["say"]] + [b["say"] for b in s["body"]]) for s in S]
    json.dump(meta, open(f"{out}/meta.json", "w"), indent=1, ensure_ascii=False)
    for s in S:
        w = len(re.findall(r"[A-Za-z'-]+", " ".join([s["A"]["say"]] + [b["say"] for b in s["body"]])))
        print(s["n"], s["slug"], w, "words", "| IG", len(s["ig"]), "| TT", len(s["tt"]), "| YT titles", [len(t) for t in s["yt"]])
    print(len(lines), "Kokoro lines")
