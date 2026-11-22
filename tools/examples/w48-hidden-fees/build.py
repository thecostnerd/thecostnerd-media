"""Week of Mon Nov 23 - Sun Nov 29, 2026 (W48), "Hidden fees, brand by brand". Built by the Sun Nov 22 run.
Tuesday swapped from Southwest bags to Booking.com (owner, Sun Nov 22 evening: Southwest was rejected at W47 Gate 1).
Wed-Fri swapped to Philippine brands, then Meralco moved to Mon and Verizon to Wed (owner, Sun Nov 22 evening): Meralco refund, GCash/Maya InstaPay fee, Shopee/Lazada seller fees; posted at Manila prime time.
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
# 3. Wed Nov 25 - Verizon admin charge (moved from Mon: owner put Meralco on Monday, Nov 22)
S.append(dict(n=3, date="2026-11-25", slug="verizon-fee", file="Verizon Raised a Fee That Is Not a Tax",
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
       END("Save this + send it to whoever pays the family phone bill.", "Part 2 tomorrow: the ₱10 fee your bank dropped but GCash didn't.", "How fees hide: full episode Sunday.",
           "Sources: Verizon plan info + surcharges pages · Tom's Guide · GeekSpin", "Save this, and send it to whoever pays the family phone bill.", "Part two tomorrow: the ten peso fee your bank dropped, but GCash didn't.", "Why fees hide until the bill: the full episode drops Sunday.")],
 ig="Verizon just raised a fee that isn't a tax 📱\n\nOn Nov 15, Verizon's \"Administrative and Telco Recovery Charge\" went from $3.78 to $4.69 per voice line, every month. It was $3.50 until Sept 2025. With a 5¢ bump to its regulatory charge on Nov 1, a family of four pays about $46 more a year.\n\nVerizon's own page says it's \"not a governmental tax or a government imposed fee.\" Verizon keeps it. And the 3-year price lock? It excluded fees.\n\nThe fix: find that line on your bill and count it when you compare plans.\n\nVerizon, AT&T or T-Mobile: whose fees hit hardest? 👇 Send this to whoever pays the family bill.\n\nSources: Verizon plan information + surcharges pages (Nov 2026), Tom's Guide (Aug 2025), GeekSpin (Nov 7, 2026).\n\n#hiddenfees #verizon #phonebill #junkfees #moneytips",
 tt="Verizon fee increase Nov 2026: $4.69 per line, not a tax 📱 Verizon, AT&T or T-Mobile: worst fees? 👇 #verizon #hiddenfees #phonebill #moneytok",
 yt=("Verizon Raised a Fee That Isn't a Tax", "Check Your Phone Bill for This $4.69", "Your Price Lock Didn't Lock This Fee")))

# 2. Tue Nov 24 - Booking.com hotel fees in the "taxes" line (replaces Southwest)
REC = dict(rows=(("Room", "$150"), ("Tax & fees", "+$60")), total=("TOTAL", "$210"), title="CHECKOUT")
S.append(dict(n=2, date="2026-11-24", slug="booking-hotel-fees", file="Booking Hid Hotel Fees in the Taxes Line",
 hooks=[("surprise", "Booking.com hid fees in TAXES.", "Booking.com put hotel fees in the taxes line."),
        ("outrage", "Resort fees, dressed up as TAXES.", "Resort fees, dressed up as taxes."),
        ("fear", "Your hotel \"taxes\"? NOT all taxes.", "Your hotel taxes might not be taxes."),
        ("urgency", "Booking a hotel? Open THIS line.", "Booking a hotel? Open this line first."),
        ("desire", "Real hotel price: 2 taps.", "See the real hotel price in two taps.")],
 A=H("cream", "Booking.com hid fees in TAXES.", ["TAXES."], [A("receipt", 0.62, **REC)], "Texas lawsuit, settled Aug 2025. Example prices.", "Booking.com put hotel fees in the taxes line."),
 B=H("ink", "Resort fees, dressed up as TAXES.", ["TAXES."], [A("price_tag", 0.62, txt="TAX?", small="RESORT FEE")], "Texas AG v. Booking Holdings, settled Aug 2025.", "Resort fees, dressed up as taxes."),
 C=H("yellow", "Your hotel \"taxes\"? NOT all taxes.", ["NOT"], [A("hotel_bell", 0.6)], "Texas AG lawsuit vs Booking.com, settled Aug 2025.", "Your hotel taxes might not be taxes."),
 D=H("red", "Booking a hotel? Open THIS line.", ["THIS"], [A("receipt", 0.62, rows=(("Room", "$150"), ("Tax & fees", "+$60")), total=("OPEN", "THIS"), title="EXAMPLE")], "Example prices.", "Booking a hotel? Open this line first."),
 body=[B("ink", "Texas sued BOOKING.", ["BOOKING."], [A("gavel", 0.6)], "Booking Holdings also runs Priceline and Kayak (Texas Attorney General).", "Texas sued Booking, which also runs Priceline and Kayak."),
       B("cream", "Resort. Destination. Even UTILITY fees.", ["UTILITY"], [A("receipt", 0.62, rows=(("Resort", "✓"), ("Amenity", "✓"), ("Destination", "✓"), ("Utility", "✓")), total=("ALL", "REQUIRED"), title="HOTEL FEES")], "Mandatory hotel fees named in the Texas lawsuit.", "Resort fees, destination fees, even utility fees."),
       B("yellow", "All in one line: TAXES and fees.", ["TAXES"], [A("receipt", 0.62, **REC)], "Grouped with money owed to the government (Texas AG). Example prices.", "All lumped into taxes and fees at checkout."),
       B("ink", "$9.5M: a state RECORD.", ["RECORD."], [A("money_stack", 0.6, label="$9.5M")], "Largest junk-fee recovery by a state vs a hotel or travel site (Texas AG, Aug 19, 2025).", "In twenty twenty-five, Booking paid Texas nine point five million. A state record for a hotel site.", 7),
       B("red", "No admission. Fees now up FRONT.", ["FRONT."], [A("price_tag", 0.6, txt="$210", small="ALL-IN")], "Booking denied wrongdoing; the deal requires fees shown up front.", "The twist: no admission. But now the fees show up front."),
       B("cream", "Not a tax? It's the ROOM price.", ["ROOM"], [A("magnifier", 0.6, txt="FEES")], "Open the taxes-and-fees line before you book. Compare totals.", "The fix: open the taxes line. If it's not a tax, it's the room price."),
       END("Save this before you book + send it to your travel buddy.", "Part 2 tomorrow: the phone fee that's NOT a tax.", "How fees hide: full episode Sunday.",
           "Sources: Texas AG (Aug 19, 2025) · Bloomberg Law · Reuters via CTV", "Save this before you book a hotel, and send it to your travel buddy.", "Part two tomorrow: the phone fee that isn't a tax.", "Why fees hide until checkout: the full episode drops Sunday.")],
 ig="Booking.com put hotel fees in the \"taxes\" line 🏨\n\nTexas sued Booking Holdings (Booking.com, Priceline, Kayak), saying it advertised room rates you couldn't actually get, then lumped mandatory hotel charges (resort, amenity, destination, even utility fees) into one \"Taxes and fees\" line at checkout, next to money owed to the government.\n\nIn Aug 2025 Booking agreed to pay $9.5M, the biggest junk-fee recovery any state has won from a hotel or travel site. It admitted no wrongdoing, but now has to show those fees up front.\n\nThe fix: before you book, open the taxes-and-fees line. If a charge isn't a tax, it's part of the room price. Compare totals, not nightly rates.\n\nBooking site or book direct with the hotel? 👇 Send this to your travel buddy.\n\nSources: Texas Attorney General (Aug 19, 2025), Bloomberg Law (Aug 19, 2025), Reuters via CTV News. Example prices on screen.\n\n#hiddenfees #bookingcom #hotels #junkfees #traveltips",
 tt="Booking.com hotel fees hidden in 'taxes': $9.5M Texas deal 🏨 Book direct or use a site? 👇 #bookingcom #hiddenfees #hotels #traveltok",
 yt=("Booking.com Put Hotel Fees in the Taxes Line", "Your Hotel 'Taxes' Might Not Be Taxes", "Booking Paid $9.5M Over Hotel Junk Fees")))

# 1. Mon Nov 23 - Meralco refund (PH; owner moved it to Monday, Nov 22)
S.append(dict(n=1, date="2026-11-23", slug="meralco-refund", file="Meralco Owes You a Refund - Check This Line on Your Bill",
 hooks=[("surprise", "Meralco owes you a REFUND.", "Meralco owes you a refund."),
        ("desire", "Check your bill for THIS line.", "Check your Meralco bill for this line."),
        ("outrage", "Meralco collected ₱9.5 BILLION too much.", "Meralco collected nine point five billion pesos too much."),
        ("urgency", "Next Meralco bill? Look for AWAT.", "On your next Meralco bill, look for this word."),
        ("ego", "8 million homes get money BACK.", "Eight million customers are getting money back.")],
 A=H("cream", "Meralco owes you a REFUND.", ["REFUND."], [A("receipt", 0.62, rows=(("Usage", "200kWh"), ("Refund", "-₱117")), total=("BACK", "₱117"), title="MERALCO BILL")], "ERC order, Jul 31, 2026. Example: 200 kWh home.", "Meralco owes you a refund."),
 B=H("ink", "Check your bill for THIS line.", ["THIS"], [A("receipt", 0.62, rows=(("AWAT", "Refund"), ("Amount", "-₱117")), total=("FIND", "THIS"), title="MERALCO BILL")], "ERC-ordered refund line. Example amount.", "Check your Meralco bill for this line."),
 C=H("yellow", "Meralco collected ₱9.5B too MUCH.", ["MUCH."], [A("money_stack", 0.6, label="₱9.5B")], "Energy Regulatory Commission, Jul 31, 2026.", "Meralco collected nine point five billion pesos too much."),
 D=H("red", "Next Meralco bill? Look for AWAT.", ["AWAT."], [A("magnifier", 0.6, txt="AWAT")], "ERC refund line, 2026.", "On your next Meralco bill, look for this word."),
 body=[B("ink", "₱9.5 BILLION back to customers.", ["BILLION"], [A("money_stack", 0.6, label="₱9.5B")], "ERC decision, Jul 31, 2026: 2025 charges above the approved rate.", "In July, regulators ordered Meralco to refund nine point five billion pesos, for charges above the approved rate."),
       B("cream", "Homes: ₱0.5861 per kWh BACK.", ["BACK."], [A("receipt", 0.62, rows=(("Usage", "200 kWh"), ("Refund", "×₱0.5861")), total=("PER MONTH", "₱117"), title="EXAMPLE HOME")], "Residential refund rate (GMA News). Example: 200 kWh a month.", "For a home using two hundred kilowatt-hours, that's about a hundred seventeen pesos back a month."),
       B("yellow", "Then ANOTHER ₱2.64B.", ["₱2.64B."], [A("money_stack", 0.6, label="₱2.64B")], "ERC, Oct 9, 2026: Jan–Jun 2026 charges.", "Then in October, another two point six four billion."),
       B("ink", "It's a line: AWAT (Refund).", ["AWAT"], [A("receipt", 0.62, rows=(("AWAT", "Refund"), ("Shows", "minus")), total=("FOR", "6 MO"), title="YOUR BILL")], "\"AWAT (Refund)/Collect\" line, about six months (ERC).", "It's its own line on your bill: AWAT refund."),
       B("red", "Meralco asked for 3 YEARS.", ["YEARS."], [A("bars2", 0.6, a="36 MO", b="6 MO", la="MERALCO", lb="ERC", ha=1.0, hb=0.17)], "Meralco proposed paying it back over 36 months; ERC ordered six (Philstar).", "The twist: Meralco wanted three years to pay it back. Regulators said six months.", 7),
       B("cream", "Find the line. MISSING? Ask.", ["MISSING?"], [A("phone", 0.6, screen="AWAT", sub="REFUND")], "It should be a minus amount. If it's not on your bill, ask Meralco.", "The fix: find that line. It should be a minus. Missing? Ask Meralco."),
       END("Save this + send it to whoever pays the Meralco bill.", "Part 2 tomorrow: hotel \"taxes\" that aren't taxes.", "How fees hide: full episode Sunday.",
           "Sources: ERC via GMA News · Philstar · Manila Bulletin (2026)", "Save this, and send it to whoever pays the Meralco bill.", "Part two tomorrow: the hotel taxes that aren't taxes.", "Why fees hide in your bills: the full episode drops Sunday.")],
 ig="Meralco owes you a refund ⚡\n\nOn July 31, 2026 the Energy Regulatory Commission ordered Meralco to refund ₱9.5 billion to its 8 million+ customers, for 2025 distribution charges above the approved rate. For homes it's ₱0.5861 back per kWh: about ₱117 a month at 200 kWh. In October the ERC ordered another ₱2.64B for Jan–Jun 2026.\n\nIt shows as its own line on your bill, \"AWAT (Refund)/Collect\", for about six months. The twist: Meralco proposed paying the first refund back over 36 months; the ERC ordered six.\n\nThe fix: find the AWAT (Refund) line on your bill. It should be a minus amount. Missing? Ask Meralco.\n\nNakita mo na ba sa bill mo? Yes, no, or never checked? 👇\n\nSources: ERC decision via GMA News (Aug 2 & Oct 2026), Philstar (Aug 3, 2026), Manila Bulletin (Aug 2, 2026). Example usage on screen.\n\n#meralco #kuryente #hiddenfees #pinoymoney #moneytips",
 tt="Meralco refund 2026: ₱9.5B + ₱2.64B, check the AWAT line ⚡ Nakita mo na? 👇 #meralco #kuryente #pinoymoney #moneytok",
 yt=("Meralco Owes You a Refund. Check This Line", "Meralco Collected ₱9.5 Billion Too Much", "Look for This Word on Your Meralco Bill")))

# 4. Thu Nov 26 - GCash / Maya InstaPay fee (PH)
S.append(dict(n=4, date="2026-11-26", slug="gcash-transfer-fee", file="Your Bank Made Transfers Free - GCash Still Charges 10 Pesos",
 hooks=[("surprise", "Your bank made transfers FREE.", "Your bank made transfers free. GCash didn't."),
        ("outrage", "GCash: ₱10. Your bank: ₱0.", "GCash still charges ten pesos. Your bank charges zero."),
        ("fear", "Sending from GCash? ₱10 EACH time.", "Sending money from GCash? That's ten pesos every time."),
        ("desire", "Send to any bank for ₱0.", "Here's how to send money to any bank for free."),
        ("urgency", "Before your next padala: check THIS.", "Before your next padala, check this.")],
 A=H("cream", "Your bank made transfers FREE.", ["FREE."], [A("phone", 0.5, 0.3, 0.5, screen="₱0", sub="BANK APP"), A("phone", 0.5, 0.72, 0.5, delay=0.4, screen="₱10", sub="E-WALLET", color="red")], "InstaPay fees, July 2026.", "Your bank made transfers free. GCash didn't."),
 B=H("ink", "GCash: ₱10. Your bank: ₱0.", ["₱0."], [A("receipt", 0.62, rows=(("Bank app", "₱0"), ("GCash", "₱10")), total=("SAME", "TRANSFER"), title="INSTAPAY FEE")], "InstaPay fees after July 2026.", "GCash still charges ten pesos. Your bank charges zero."),
 C=H("yellow", "Sending from GCash? ₱10 EACH time.", ["EACH"], [A("price_tag", 0.6, txt="₱10", small="PER SEND")], "GCash InstaPay fee since Jul 4, 2026.", "Sending money from GCash? That's ten pesos every time."),
 D=H("red", "Send to any bank for ₱0.", ["₱0."], [A("phone", 0.6, screen="₱0", sub="TRANSFER")], "Bank-app InstaPay, July 2026.", "Here's how to send money to any bank for free."),
 body=[B("ink", "July 1: BPI goes ₱0.", ["₱0."], [A("calendar", 0.6, top="JUL", big="1")], "BPI waived InstaPay + PESONet fees (was ₱10 / ₱50).", "On July first, BPI made bank transfers free. It used to charge ten pesos."),
       B("cream", "BDO, LandBank: FREE too.", ["FREE"], [A("receipt", 0.62, rows=(("BPI", "₱0"), ("BDO", "₱0"), ("LandBank", "₱0")), total=("GCASH", "₱10"), title="INSTAPAY FEE")], "After the BSP lifted its fee freeze, Jun 17, 2026. Some banks have limits.", "BDO, LandBank and more followed, after the central bank opened the door."),
       B("yellow", "GCash, Maya: ₱15 → ₱10.", ["₱10."], [A("bars2", 0.6, a="₱15", b="₱10", la="BEFORE", lb="JULY", ha=1.0, hb=0.67)], "GCash Jul 4 · Maya Jul 6, 2026.", "GCash and Maya only cut theirs, from fifteen pesos to ten."),
       B("ink", "10 sends a month: ₱1,200 a YEAR.", ["YEAR."], [A("money_stack", 0.6, label="₱1,200")], "Example: 10 InstaPay sends × ₱10 × 12 months.", "Ten transfers a month? That's twelve hundred pesos a year."),
       B("red", "Banks dropped it in 9 DAYS.", ["DAYS."], [A("calendar", 0.6, top="JUL", big="1→9")], "BPI Jul 1 → BDO Jul 9, 2026, once the BSP pushed.", "The twist: banks charged for years. Once the central bank pushed, the biggest ones dropped it in nine days.", 7),
       B("cream", "Send from your BANK app.", ["BANK"], [A("phone", 0.6, screen="₱0", sub="BANK APP")], "Or Maya's PESONet: free, next banking day. Check your bank's limits.", "The fix: send from your bank's app. Or use Maya's PESONet. It's free, just slower."),
       END("Save this + send it to whoever sends the family padala.", "Part 2 tomorrow: the ₱5 fee Shopee and Lazada never show you.", "How fees hide: full episode Sunday.",
           "Sources: Philstar · GMA News · Manila Bulletin (Jul 2026)", "Save this, and send it to whoever sends the family padala.", "Part two tomorrow: the five peso fee Shopee and Lazada never show you.", "Why small fees add up: the full episode drops Sunday.")],
 ig="Your bank made transfers free. GCash didn't 💸\n\nAfter the BSP lifted its freeze on transfer fees (June 17, 2026), BPI made InstaPay and PESONet transfers free on July 1 (it used to charge ₱10 and ₱50). BDO, LandBank, PNB, Security Bank and others followed within days; some keep monthly limits.\n\nGCash and Maya only cut their InstaPay fee from ₱15 to ₱10. Ten sends a month is ₱1,200 a year.\n\nThe twist: banks charged for years, then the biggest dropped it in nine days once the central bank pushed.\n\nThe fix: send from your bank's app. Or use Maya's PESONet: free, credited the next banking day. Check your bank's limits.\n\nGCash, Maya or bank app: saan ka nagpapadala? 👇\n\nSources: Philstar (Jul 7, 2026), GMA News (Jul 9, 2026), Manila Bulletin (Jul 5–10, 2026). Example math on screen.\n\n#gcash #maya #instapay #pinoymoney #moneytips",
 tt="GCash InstaPay fee ₱10 vs bank apps ₱0 (2026) 💸 Saan ka nagpapadala? 👇 #gcash #instapay #pinoymoney #moneytok",
 yt=("Your Bank Made Transfers Free. GCash Didn't", "GCash Still Charges ₱10. Your Bank Charges ₱0", "Send Money to Any Bank for ₱0")))

# 5. Fri Nov 27 - Shopee / Lazada seller fees (PH)
S.append(dict(n=5, date="2026-11-27", slug="shopee-lazada-fees", file="The 5 Peso Shopee and Lazada Fee You Never See",
 hooks=[("surprise", "The ₱5 fee you never SEE.", "There's a five peso fee on your order you never see."),
        ("outrage", "Shopee + Lazada charge on EVERY order.", "Shopee and Lazada charge a fee on every order."),
        ("fear", "Sellers say up to 25% goes to FEES.", "Sellers say up to a quarter of the price goes to fees."),
        ("urgency", "Sale cart ready? Compare THIS first.", "Sale cart ready? Compare this first."),
        ("ego", "Sellers know this. Buyers DON'T.", "Sellers know this. Most buyers don't.")],
 A=H("cream", "The ₱5 fee you never SEE.", ["SEE."], [A("bag", 0.5, 0.3, 0.52), A("price_tag", 0.45, 0.73, 0.46, delay=0.5, txt="₱5", small="PER ORDER")], "Shopee + Lazada order processing fee, since Sept 2025.", "There's a five peso fee on your order you never see."),
 B=H("ink", "Shopee + Lazada charge on EVERY order.", ["EVERY"], [A("price_tag", 0.6, txt="₱5", small="EVERY ORDER")], "Charged to sellers, since Sept 3, 2025.", "Shopee and Lazada charge a fee on every order."),
 C=H("yellow", "Sellers say up to 25% goes to FEES.", ["FEES."], [A("stamp", 0.6, txt="25%", color="red")], "One seller's estimate (Interaksyon, Aug 2025).", "Sellers say up to a quarter of the price goes to fees."),
 D=H("red", "Sale cart ready? Compare THIS first.", ["THIS"], [A("magnifier", 0.6, txt="₱?")], "Platform seller fees, 2026.", "Sale cart ready? Compare this first."),
 body=[B("ink", "Sept 2025: ₱5 on EVERY order.", ["EVERY"], [A("price_tag", 0.6, txt="₱5", small="PER ORDER")], "Order processing fee, charged to sellers (Shopee + Lazada).", "Since twenty twenty-five, Shopee and Lazada charge sellers five pesos on every order."),
       B("cream", "Plus 2.24%. Plus COMMISSION.", ["COMMISSION."], [A("receipt", 0.62, rows=(("Order fee", "₱5"), ("Transaction", "2.24%"), ("Commission", "by category")), total=("AFTER", "90 DAYS"), title="SELLER FEES")], "Shopee Philippines terms; commission starts after a seller's first 90 days.", "Shopee adds a two point two four percent transaction fee, plus commission."),
       B("yellow", "Some sellers lose 20–25%.", ["20–25%."], [A("stamp", 0.6, txt="25%", color="red")], "One seller's estimate of total deductions (Interaksyon, Aug 2025).", "One seller put total deductions at up to twenty-five percent."),
       B("ink", "₱100 → ₱107 to BREAK EVEN.", ["₱107"], [A("bars2", 0.6, a="₱100", b="₱107", la="BEFORE", lb="WITH FEE", ha=0.93, hb=1.0)], "A seller's example of pricing in the new fee.", "Sellers price it in. A hundred peso item becomes a hundred seven."),
       B("red", "One fee gone. A NEW one in.", ["NEW"], [A("stamp", 0.6, txt="NEW", color="yellow")], "May 11, 2026: Coins Cashback fee out, Seller Growth Support Fee in.", "The twist: in May, Shopee dropped one seller fee, and added a new one.", 7),
       B("cream", "Compare the brand's OWN store.", ["OWN"], [A("magnifier", 0.6, txt="TOTAL")], "Check the total with shipping on the brand's own site or store.", "The fix: compare the total with shipping against the brand's own store."),
       END("Save this before your next sale cart + send it to your Shopee addict.", "Part 2 tomorrow: Amazon may owe you $200.", "How fees hide: full episode Sunday.",
           "Sources: Interaksyon (Aug 2025) · Shopee PH terms · BigSeller", "Save this before your next sale cart, and send it to your Shopee addict.", "Part two tomorrow: Amazon may owe you two hundred dollars.", "Why fees hide until checkout: the full episode drops Sunday.")],
 ig="The ₱5 fee you never see 🛒\n\nSince Sept 3, 2025, Shopee and Lazada charge sellers a ₱5 \"order processing fee\" on every completed order. On Shopee that's on top of a 2.24% transaction fee and a category commission after a seller's first 90 days. One seller estimated total deductions at 20–25%, and sellers say they price it in: a ₱100 item becomes ₱107.\n\nThe twist: in May 2026 Shopee made Coins Cashback free for sellers, then added a new Seller Growth Support Fee on every completed order.\n\nThe fix: before you check out, compare the total with shipping against the brand's own site or store.\n\nShopee, Lazada or TikTok Shop: where do you find the best price? 👇 Send this to your Shopee addict.\n\nSources: Interaksyon/Philstar (Aug 27, 2025), Shopee Philippines terms via Prosperna (2026), BigSeller (2026). Seller estimates, not platform figures.\n\n#shopee #lazada #onlineshopping #pinoymoney #moneytips",
 tt="Shopee & Lazada ₱5 fee on every order + seller fees 🛒 Shopee, Lazada or TikTok Shop? 👇 #shopee #lazada #onlineshopping #moneytok",
 yt=("The ₱5 Shopee Fee You Never See", "Shopee and Lazada Charge a Fee on Every Order", "Sellers Say Up to 25% Goes to Fees")))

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
           "Sources: FTC (Sept 2025) · PBS NewsHour (Apr 2026) · AAAL (Oct 2026)", "Save this, and send it to whoever buys the concert tickets.", "Part two tomorrow: the software that may set your rent.", "Why hidden fees work on you: the full episode is out now.")],
 ig="Fans paid Ticketmaster $16.4 billion in fees 🎟️\n\nThe FTC's Sept 2025 lawsuit says fans paid $16.4B in Ticketmaster fees from 2019 to 2024, and that mandatory fees could add up to 44% (allegations, not a ruling). In April 2026 a federal jury found Live Nation and Ticketmaster had a monopoly over big concert venues, with an overcharge of $1.72 a ticket in 22 states. And in Sept 2026 a court let the FTC's fee case go ahead: showing the total at checkout doesn't fix a misleading price earlier on.\n\nThe fix: since May 2025 ticket sites must show the all-in price up front. Compare that number, never the headline.\n\nConcert, sports or theater: where have you paid the worst fees? 👇\n\nFull hidden-fees investigation on our YouTube today.\n\nSources: FTC (Sept 18, 2025), PBS NewsHour (Apr 15, 2026), All About Advertising Law (Oct 14, 2026). Example prices on screen.\n\n#ticketmaster #hiddenfees #concerttickets #junkfees #moneytips",
 tt="Ticketmaster fees: $16.4B, up to 44% a ticket 🎟️ Worst fees: concerts, sports or theater? 👇 #ticketmaster #hiddenfees #concerttickets #moneytok",
 yt=("Fans Paid Ticketmaster $16.4 Billion in Fees", "Ticket Fees Can Add 44%. Here's the Fix", "A Jury Called Ticketmaster a Monopoly")))

# Slots: (Reel ET, PT, PHT, TikTok, trial, YouTube Short or None)
SLOTS = {
 "2026-11-23": ("Mon 7:00 AM ET", "4:00 AM PT", "Mon Nov 23, 8:00 PM PHT", "Mon Nov 23, 7:00 PM PHT / 6:00 AM ET", "Mon Nov 23, 9:00 PM PHT / 8:00 AM ET", "Mon Nov 23, 6:00 PM PHT / 5:00 AM ET"),
 "2026-11-24": ("Tue 12:00 PM ET", "9:00 AM PT", "Wed Nov 25, 1:00 AM PHT", "Tue 3:00 PM ET / Wed Nov 25, 4:00 AM PHT", "Tue 6:00 PM ET / Wed Nov 25, 7:00 AM PHT", "Tue 5:00 PM ET / Wed Nov 25, 6:00 AM PHT (moved: bonus long-form at noon)"),
 "2026-11-25": ("Wed 12:00 PM ET", "9:00 AM PT", "Thu Nov 26, 1:00 AM PHT", "Wed 3:00 PM ET / Thu Nov 26, 4:00 AM PHT", "Wed 6:00 PM ET / Thu Nov 26, 7:00 AM PHT", None),
 "2026-11-26": ("Thu 7:00 AM ET", "4:00 AM PT", "Thu Nov 26, 8:00 PM PHT", "Thu Nov 26, 7:00 PM PHT / 6:00 AM ET", "Thu Nov 26, 9:00 PM PHT / 8:00 AM ET", "Thu Nov 26, 6:00 PM PHT / 5:00 AM ET"),
 "2026-11-27": ("Fri 7:00 AM ET", "4:00 AM PT", "Fri Nov 27, 8:00 PM PHT", "Fri Nov 27, 7:00 PM PHT / 6:00 AM ET", "Fri Nov 27, 9:00 PM PHT / 8:00 AM ET", "Fri Nov 27, 6:00 PM PHT / 5:00 AM ET"),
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
    S.sort(key=lambda x: x["n"])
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
