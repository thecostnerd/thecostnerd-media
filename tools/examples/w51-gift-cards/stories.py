"""Week of Mon Dec 14 - Sun Dec 20, 2026 (W51), "Gift cards: the money they hope you forget" (Episode 7 week). Built by the Sun Dec 13 run.
Mon keeps W50 Day 7's TikTok promise ("Part 2 tomorrow: $27 billion in gift cards nobody spent").
🇵🇭 Wed: gift checks can't expire (RA 10962). 🇵🇭 Fri: "pay me in gift cards" scams (GASA/Mastercard 2026, CICC 1326).
7 stories x (IG Reel hook A, IG trial hook B, TikTok hook C, YouTube Short hook D). Hook E is a spare. Sources: sources.md."""
import os
D = os.path.dirname(os.path.abspath(__file__))
WK = "w51"; SERIES = "GIFT CARD FILES"
def A(f, s=0.6, x=0.5, y=0.5, delay=None, **kw):
    d = dict(f=f, s=s, x=x, y=y)
    if kw: d["args"] = kw
    if delay is not None: d["delay"] = delay
    return d
def H(bg, head, hl, art, sub, say): return dict(bg=bg, head=head, hl=hl, hsize=128, art=art, sub=sub, dur=5, say=say)
def B(bg, head, hl, art, sub, say, dur=6): return dict(bg=bg, head=head, hl=hl, art=art, sub=sub, dur=dur, say=say)
def END(ig, tt, yt, src, say_ig, say_tt, say_yt):
    return dict(bg="ink", cta=True, end=ig, tt_end=tt, yt_end=yt, src=src, say=say_ig, tt_say=say_tt, yt_say=say_yt)
YT_END = "Where gift card money goes: full episode Sunday."
YT_SAY = "Where all that gift card money really goes. The full episode drops Sunday."
BR = "Bankrate gift card survey (YouGov, Aug 2024), Sept 23, 2024"
SB = "Starbucks Form 10-K, fiscal 2025 (Sept 28, 2025)"
S = []

# 1. Mon Dec 14 - $27 billion nobody spent (keeps the W50 TikTok promise)
S.append(dict(n=1, date="2026-12-14", slug="27-billion-gift-cards-nobody-spent", file="27 Billion in Gift Cards Nobody Spent - Target Alone Holds 1.2 Billion",
 hooks=[("surprise", "$27 billion. Nobody spent it.", "Twenty-seven billion dollars in gift cards. Nobody spent it."),
        ("outrage", "Target is holding $1.2B of YOUR money.", "Target is holding one point two billion dollars in gift card money."),
        ("fear", "1 in 3 already LOST money on one.", "One in three people already lost money on a gift card."),
        ("desire", "There's $244 in your drawer.", "The average person has two hundred forty-four dollars sitting in a drawer."),
        ("ego", "Check your drawer before you scroll.", "Before you scroll, check the drawer. Seriously.")],
 A=H("cream", "$27 BILLION. Nobody spent it.", ["BILLION."], [A("gift_card", 0.62, amount="$50", bal="$23.40")], BR + ".", "Twenty-seven billion dollars in gift cards. Nobody spent it."),
 B=H("ink", "Target holds $1.2B of YOUR money.", ["YOUR"], [A("gift_card", 0.6, amount="$1.2B", label="LIABILITY", color="blue")], "Target 10-K: gift card liability $1,197M (Jan 31, 2026).", "Target is holding one point two billion dollars in gift card money."),
 C=H("yellow", "1 in 3 already LOST money on one.", ["LOST"], [A("stamp", 0.6, txt="$0.00", color="ink")], BR + ": 34% lost money on a gift card.", "One in three people already lost money on a gift card."),
 D=H("red", "There's $244 in your DRAWER.", ["DRAWER."], [A("gift_card", 0.6, amount="$244", color="green")], BR + ": average unused balance per adult.", "The average person has two hundred forty-four dollars sitting in a drawer."),
 body=[B("ink", "43% of adults have an UNUSED one.", ["UNUSED"], [A("gift_card", 0.6, amount="$50", bal="$23.40")], BR + ".", "Forty-three percent of American adults have a gift card they haven't used."),
       B("cream", "Average: $244. In 2021: $116.", ["$244."], [A("bars2", 0.6, a="$116", b="$244", la="2021", lb="2024", ha=0.48, hb=1.0)], BR + ".", "The average balance is two hundred forty-four dollars. In twenty twenty-one, it was a hundred sixteen."),
       B("yellow", "Expired. Lost. Store CLOSED.", ["CLOSED."], [A("checklist", 0.62, rows=("EXPIRED 20%", "LOST IT 17%", "STORE CLOSED 12%"), title="LOST MONEY")], BR + ".", "A third already lost money on one. Expired, lost, or the store closed."),
       B("red", "Target alone holds $1.2 BILLION.", ["BILLION."], [A("money_stack", 0.6, label="$1.2B")], "Target 10-K, fiscal 2025: gift card liability $1,197M.", "Target alone is holding about one point two billion dollars in gift card balances."),
       B("ink", "Twist: they EXPECT some never comes back.", ["EXPECT"], [A("receipt", 0.62, rows=(("Card sold", "$50"), ("Never spent", "keep")), total=("STORE", "WINS"), title="BREAKAGE")], "Target 10-K: \"a small and relatively stable percentage\" is never redeemed.", "The twist: stores plan on it. Some cards are just never redeemed."),
       B("cream", "Tonight: empty the drawer.", ["drawer."], [A("phone", 0.6, screen="BALANCE?", sub="SITE ON CARD")], "Check balances on the site printed on the card.", "The fix: tonight, empty the drawer and check every balance."),
       END("Save this + send it to the friend with a drawer full of cards.", "Part 2 tomorrow: how Starbucks made $222 million from cards nobody used.", YT_END,
           "Sources: Bankrate (Sept 2024) · Target 10-K (FY2025)", "Save this, and send it to the friend with a drawer full of gift cards.", "Part two tomorrow: how Starbucks made two hundred twenty-two million dollars from cards nobody used.", YT_SAY)],
 ig="$27 billion in gift cards. Nobody spent it. 🎁\n\nIn Bankrate's latest gift card survey, 43% of US adults had at least one unused gift card, voucher or store credit. The average: $244 per person, up from $116 in 2021. That adds up to about $27 billion.\n\nAnd 34% have already lost money on one: 20% let one expire, 17% lost the card, 12% had the store close first.\n\nTarget alone was holding about $1.2 billion in gift card balances at the start of 2026. The twist: stores plan on some of it never coming back. Target's annual report says \"a small and relatively stable percentage of gift cards will never be redeemed.\"\n\nThe fix: tonight, empty the drawer and check every balance on the website printed on the card.\n\nHow much is in your drawer: under $25, $25–$100, or $100+? 👇 Send this to the friend with a drawer full of cards.\n\nSources: Bankrate gift card survey (Aug 2024, published Sept 23, 2024); Target Form 10-K, fiscal 2025.\n\n#giftcards #moneytips #target #personalfinance #thecostnerd",
 tt="Unused gift cards: $27 billion, $244 per person. Target holds $1.2B 🎁 How much is in your drawer? 👇 #giftcards #moneytok #target #moneytips",
 yt=("$27 Billion in Gift Cards Nobody Spent", "Target Is Holding $1.2B of Gift Card Money", "There's $244 in Your Drawer. Go Look.")))

# 2. Tue Dec 15 - Starbucks breakage
S.append(dict(n=2, date="2026-12-15", slug="starbucks-222-million-breakage", file="Starbucks Made 222 Million From Gift Cards Nobody Used",
 hooks=[("outrage", "Starbucks made $222M from cards nobody used.", "Starbucks made two hundred twenty-two million dollars from cards nobody used."),
        ("surprise", "Starbucks holds $1.75B of your money.", "Starbucks is holding one point seven five billion dollars of customers' money."),
        ("fear", "That $3.40 left on your card? It's theirs.", "That three forty left on your Starbucks card? They're counting on it."),
        ("desire", "Get your last $3.40 back.", "Here's how to get that last three forty back."),
        ("ego", "Starbucks has a word for you: breakage.", "Starbucks has a word for people who forget their card. Breakage.")],
 A=H("cream", "Starbucks: $222M from cards NOBODY used.", ["NOBODY"], [A("gift_card", 0.62, amount="$222M", label="BREAKAGE", color="green")], SB + ".", "Starbucks made two hundred twenty-two million dollars from cards nobody used."),
 B=H("ink", "Starbucks holds $1.75B of YOUR money.", ["YOUR"], [A("money_stack", 0.6, label="$1.75B")], SB + ": stored value + loyalty liability.", "Starbucks is holding one point seven five billion dollars of customers' money."),
 C=H("yellow", "That $3.40 left? They're COUNTING on it.", ["COUNTING"], [A("gift_card", 0.6, amount="$25", bal="$3.40", color="green")], "Example balance.", "That three forty left on your Starbucks card? They're counting on it."),
 D=H("red", "Get your last $3.40 BACK.", ["BACK."], [A("phone", 0.6, screen="ADD CARD", sub="$3.40")], "Example balance.", "Here's how to get that last three forty back."),
 body=[B("ink", "Holding: $1.75 BILLION.", ["BILLION."], [A("money_stack", 0.6, label="$1.75B")], SB + ": stored value cards + loyalty, $1,751.7M.", "Starbucks is holding about one point seven five billion dollars on cards and in its app."),
       B("cream", "On its books, that's a DEBT.", ["DEBT."], [A("receipt", 0.62, rows=(("You paid", "$25"), ("They owe", "coffee")), total=("STATUS", "OWED"), title="GIFT CARD")], "Unspent balances are a liability until redeemed.", "On paper, that's a debt. Starbucks owes you the coffee."),
       B("yellow", "Unless you FORGET.", ["FORGET."], [A("calendar", 0.6, top="NEVER", big="USED")], "Companies estimate unredeemed value from history.", "Unless you forget. Starbucks estimates how much will never be spent."),
       B("red", "Then it's revenue: $222M.", ["$222M."], [A("bars2", 0.6, a="$208M", b="$222M", la="FY2024", lb="FY2025", ha=0.94, hb=1.0)], SB + ": breakage $222.4M (FY24 $207.6M).", "And it books that as revenue. Two hundred twenty-two million last year."),
       B("ink", "Twist: it's called BREAKAGE. Legal.", ["BREAKAGE."], [A("stamp", 0.6, txt="KEPT")], "Standard accounting for unredeemed cards.", "The twist: it has a name, breakage. And it's completely legal."),
       B("cream", "Add it to the app. Spend it DOWN.", ["DOWN."], [A("phone", 0.6, screen="ADD CARD", sub="SPEND IT")], "Combine small balances in the app.", "The fix: add every card to the app, merge the balances, and spend them down."),
       END("Save this + send it to your coffee friend.", "Part 2 tomorrow: in the Philippines, your gift check can't expire. It's the law.", YT_END,
           "Sources: Starbucks 10-K, fiscal 2025 · fiscal 2024", "Save this, and send it to your coffee friend.", "Part two tomorrow: in the Philippines, your gift check can't expire. It's the law.", YT_SAY)],
 ig="Starbucks made $222 million from gift cards nobody used ☕\n\nAt the end of September 2025, Starbucks was holding about $1.75 billion in stored value cards and loyalty balances. On its books that's a debt: it owes you the coffee.\n\nUnless you never come back for it. Starbucks estimates how much will never be redeemed and books it as revenue. In fiscal 2025 that was about $222 million ($200.4M company-operated + $22.0M licensed), up from $208 million the year before.\n\nThe twist: it has a name, \"breakage\", and it's completely legal.\n\nThe fix: add every card to the app, combine the balances, and spend them down.\n\nHow much is on your coffee card right now: $0, under $10, or $10+? 👇 Send this to your coffee friend.\n\nSource: Starbucks Form 10-K, fiscal year ended Sept 28, 2025. Example balance on the card graphic.\n\n#starbucks #giftcards #breakage #moneytips #thecostnerd",
 tt="Starbucks gift card breakage: $222M from balances nobody used ☕ How much is on your card? 👇 #starbucks #giftcards #moneytok #breakage",
 yt=("Starbucks Made $222M From Cards Nobody Used", "Starbucks Is Holding $1.75B of Your Money", "Get the Last $3.40 Off Your Starbucks Card")))

# 3. 🇵🇭 Wed Dec 16 - gift checks can't expire (RA 10962)
S.append(dict(n=3, date="2026-12-16", slug="ph-gift-checks-cant-expire", file="Your Gift Check Cannot Expire in the Philippines - It Is the Law", ph=True,
 hooks=[("outrage", "\"Expired\" GC? That's illegal.", "Your gift check says expired? That's illegal."),
        ("surprise", "₱1 million fine for an expiry date.", "A store can be fined up to one million pesos for an expiry date."),
        ("fear", "Cashier said your GC expired. Wrong.", "The cashier said your gift check expired. The cashier was wrong."),
        ("desire", "That old SM GC still works.", "That old gift check in your drawer still works."),
        ("ego", "Most Filipinos don't know this law.", "Most Filipinos don't know this law exists.")],
 A=H("cream", "\"Expired\" GC? That's ILLEGAL.", ["ILLEGAL."], [A("gift_card", 0.62, amount="₱1,000", label="GIFT CHECK", color="blue")], "Gift Check Act of 2017 (RA 10962), signed Dec 19, 2017.", "Your gift check says expired? That's illegal."),
 B=H("ink", "₱1 MILLION fine for an expiry date.", ["MILLION"], [A("gavel", 0.6)], "RA 10962: fines ₱500,000 to ₱1,000,000.", "A store can be fined up to one million pesos for an expiry date."),
 C=H("yellow", "Cashier said EXPIRED. Wrong.", ["EXPIRED."], [A("stamp", 0.6, txt="EXPIRED?", color="red")], "Gift Check Act of 2017 (RA 10962).", "The cashier said your gift check expired. The cashier was wrong."),
 D=H("red", "That old GC still WORKS.", ["WORKS."], [A("gift_card", 0.6, amount="₱500", label="GIFT CHECK", color="green")], "RA 10962 covers gift checks issued before it took effect.", "That old gift check in your drawer still works."),
 body=[B("ink", "Since 2017: NO expiry on GCs.", ["NO"], [A("calendar", 0.6, top="SINCE", big="2017")], "RA 10962, signed Dec 19, 2017.", "Since twenty seventeen, gift checks in the Philippines can't have an expiry date."),
       B("cream", "Not the GC. Not the BALANCE.", ["BALANCE."], [A("receipt", 0.62, rows=(("GC", "₱1,000"), ("Used", "₱650")), total=("YOURS", "₱350"), title="GIFT CHECK")], "No expiry on the check or its unused balance. Example amounts.", "Not on the check, and not on the balance left on it."),
       B("yellow", "Refuse it? Up to ₱1M fine.", ["₱1M"], [A("gavel", 0.6)], "RA 10962: ₱500K to ₱1M; repeat = suspension.", "A store that refuses can be fined five hundred thousand to one million pesos."),
       B("red", "Even OLD GCs count.", ["OLD"], [A("gift_card", 0.6, amount="₱500", label="GIFT CHECK", color="green")], "The law covers GCs already issued (GMA, Dec 29, 2017).", "And it covers gift checks issued before the law, too."),
       B("ink", "Twist: PROMO vouchers can expire.", ["PROMO"], [A("checklist", 0.62, rows=("BOUGHT GC: NO EXPIRY", "PROMO / LOYALTY: CAN", "DISCOUNT VOUCHER: CAN"), title="WHAT COUNTS")], "RA 10962 exemptions: loyalty, rewards, promo; discount vouchers.", "The twist: free promo and loyalty vouchers are exempt. Those can expire."),
       B("cream", "Refused? Report to DTI.", ["DTI."], [A("phone", 0.6, screen="DTI", sub="REPORT")], "DTI consumer complaints: dti.gov.ph.", "The fix: if a store refuses a bought gift check, report it to the DTI."),
       END("Save this + send it sa may GC sa drawer.", "Part 2 tomorrow: the $50 Visa gift card that was drained before you opened it.", YT_END,
           "Sources: RA 10962 (Gift Check Act of 2017) · GMA (Dec 29, 2017) · Rappler", "Save this, and send it to the friend with an old gift check in the drawer.", "Part two tomorrow: the fifty dollar Visa gift card that was drained before you opened it.", YT_SAY)],
 ig="Your gift check says \"expired\"? That's illegal 🎁🇵🇭\n\nUnder the Gift Check Act of 2017 (Republic Act 10962, signed Dec 19, 2017), a gift check can't carry an expiry date, and its unused balance can't expire either. It also covers GCs issued before the law took effect.\n\nA store that puts an expiry date on a GC or refuses the unused value can be fined ₱500,000 to ₱1,000,000. A second offence adds a 3-month suspension.\n\nThe twist: free promo, loyalty and rewards vouchers, and discount coupons, are exempt. Those can expire.\n\nThe fix: if a store refuses a GC you or someone bought, report it to the DTI (dti.gov.ph, consumer complaints).\n\nMay GC ka pa sa drawer: oo, wala, o hindi ko alam? 👇 Send this sa kaibigang may lumang GC.\n\nSources: RA 10962 (Senate of the Philippines); GMA News (Dec 29, 2017); Rappler. Example amounts. General information, not legal advice.\n\n#giftcheck #pinoymoney #dti #ipon #thecostnerd",
 tt="Gift check expiry date Philippines: illegal since 2017 (RA 10962) 🎁 May GC ka pa? 👇 #pinoymoney #giftcheck #dti #ipon",
 yt=("Your Gift Check Can't Expire. It's the Law.", "₱1 Million Fine for an Expiry Date", "That Old Gift Check in Your Drawer Still Works")))

# 4. Thu Dec 17 - Vanilla Visa: fee + card draining
S.append(dict(n=4, date="2026-12-17", slug="vanilla-gift-card-drained", file="Your 50 Dollar Visa Gift Card Was Drained Before You Opened It",
 hooks=[("fear", "Drained before you opened it.", "This gift card was drained before you even opened it."),
        ("outrage", "$50 card. $5.95 just to buy it.", "A fifty dollar gift card. Five ninety-five just to buy it."),
        ("surprise", "Thieves read it IN the store.", "Thieves read the card number in the store, before you bought it."),
        ("desire", "Buy it so it can't be drained.", "Here's how to buy one that can't be drained."),
        ("urgency", "Bought one this week? Check it NOW.", "Bought a gift card this week? Check the balance now.")],
 A=H("cream", "DRAINED before you opened it.", ["DRAINED"], [A("gift_card", 0.62, amount="$50", bal="$0.00", color="blue")], "SF City Attorney, Oct 23, 2026 (Vanilla gift cards).", "This gift card was drained before you even opened it."),
 B=H("ink", "$50 card. $5.95 just to BUY it.", ["BUY"], [A("price_tag", 0.6, txt="$5.95", small="FEE")], "Vanilla Visa $50 gift box, $5.95 purchase fee (BJ's, Dec 2026).", "A fifty dollar gift card. Five ninety-five just to buy it."),
 C=H("yellow", "Thieves read it IN the store.", ["IN"], [A("magnifier", 0.6, txt="#### 4821")], "\"Card draining\": SF City Attorney, Oct 2026.", "Thieves read the card number in the store, before you bought it."),
 D=H("red", "Buy one that CAN'T be drained.", ["CAN'T"], [A("checklist", 0.62, rows=("BEHIND THE COUNTER", "CHECK THE PACK", "KEEP THE RECEIPT"), title="SAFE BUY")], "FTC gift card scam guidance.", "Here's how to buy one that can't be drained."),
 body=[B("ink", "Step 1: thieves open the PACK.", ["PACK."], [A("gift_card", 0.6, amount="$50", color="blue")], "Card draining, per the SF City Attorney.", "Here's the trick. Thieves open the package on the rack and copy the card number."),
       B("cream", "Step 2: you load $50.", ["$50."], [A("receipt", 0.62, rows=(("Gift card", "$50.00"), ("Fee", "$5.95")), total=("PAID", "$55.95"), title="CHECKOUT")], "Vanilla Visa $50 box, BJ's (Dec 2026). 5.95/50 = 11.9%.", "Then you buy it. Fifty dollars, plus a five ninety-five fee."),
       B("yellow", "Step 3: they spend it FIRST.", ["FIRST."], [A("phone", 0.6, screen="$0.00", sub="BALANCE")], "SF City Attorney, Oct 23, 2026.", "And they spend it online before your gift is even unwrapped."),
       B("red", "San Francisco sued Vanilla's maker.", ["sued"], [A("gavel", 0.6)], "People v. InComm (filed 2023); InComm denies wrongdoing.", "San Francisco sued InComm, the company behind Vanilla cards, over exactly this."),
       B("ink", "Twist: $1.5M back. Claim by Feb 19.", ["Feb 19."], [A("calendar", 0.6, top="CLAIM BY", big="FEB 19")], "$1.525M fund; CA purchases Nov 2019–Sept 2024; CAGiftCardSettlement.com.", "The twist: a one point five million dollar fund. Californians can claim until February nineteenth."),
       B("cream", "Buy behind the counter. Check the pack.", ["pack."], [A("checklist", 0.62, rows=("BEHIND THE COUNTER", "CHECK THE PACK", "KEEP THE RECEIPT"), title="SAFE BUY")], "FTC gift card guidance.", "The fix: buy from behind the counter or online, check the package, and keep the receipt."),
       END("Save this + send it to whoever's buying gift cards this week.", "Part 2 tomorrow: in the Philippines, why scammers always ask for gift cards.", YT_END,
           "Sources: SF City Attorney (Oct 23, 2026) · BJ's (Dec 2026) · FTC", "Save this, and send it to whoever's buying gift cards this week.", "Part two tomorrow: in the Philippines, why scammers always ask for gift cards.", YT_SAY)],
 ig="This gift card was drained before you even opened it 💳\n\nIt's called card draining. Thieves open gift card packages on the rack, copy the card details and reseal them. You buy the card and load it, and they spend the money online first.\n\nSan Francisco's City Attorney sued InComm, the company behind Vanilla gift cards, in 2023 over cards it said were vulnerable to this. In October 2026 a $1.525 million restitution fund was announced for Californians who bought or received a Vanilla card in California between Nov 1, 2019 and Sept 30, 2024 and lost money to unauthorized charges. Claims by Feb 19, 2027 at CAGiftCardSettlement.com. InComm denies wrongdoing.\n\nAnd those Visa gift cards cost extra up front: a $50 Vanilla Visa gift box carries a $5.95 purchase fee at BJ's, almost 12% (our math).\n\nThe fix: buy from behind the counter or the brand's own website, check the package for tears, keep the receipt, and register the card if you can.\n\nWhere do you buy gift cards: the rack, behind the counter, or online? 👇 Send this to whoever's buying gift cards this week.\n\nSources: SF City Attorney (Oct 23, 2026); BJ's listing (Dec 2026); FTC.\n\n#giftcards #scamalert #vanillagiftcard #moneytips #thecostnerd",
 tt="Gift card draining scam: Vanilla cards emptied before you open them 💳 Where do you buy gift cards? 👇 #giftcards #scamalert #moneytok #vanilla",
 yt=("This Gift Card Was Drained Before You Opened It", "$50 Gift Card, $5.95 Just to Buy It", "Thieves Read Your Gift Card in the Store")))

# 5. 🇵🇭 Fri Dec 18 - "pay me in gift cards" scams
S.append(dict(n=5, date="2026-12-18", slug="ph-scammers-want-gift-cards", file="Filipinos Lost 121 Billion Pesos to Scams - Why They Ask for Gift Cards", ph=True,
 hooks=[("fear", "\"Pay in Google Play cards.\" SCAM.", "If they ask you to pay in Google Play cards, it's a scam."),
        ("surprise", "Filipinos lost ₱121.8 BILLION to scams.", "Filipinos lost a hundred twenty-one point eight billion pesos to scams in one year."),
        ("outrage", "No real agency takes gift cards. NONE.", "No real company or government agency takes gift cards. None."),
        ("desire", "One rule beats every scam.", "One rule beats almost every scam this Christmas."),
        ("ego", "1 in 7 adults got scammed. Not you.", "One in seven Filipino adults lost money to a scam. Don't be next.")],
 A=H("cream", "\"Pay in Google Play cards.\" SCAM.", ["SCAM."], [A("gift_card", 0.62, amount="₱5,000", label="GIFT CARD", color="red")], "GASA × Mastercard, State of Scams in the Philippines 2026.", "If they ask you to pay in Google Play cards, it's a scam."),
 B=H("ink", "₱121.8 BILLION lost to scams.", ["BILLION"], [A("money_stack", 0.6, label="₱121.8B")], "GASA × Mastercard 2026 (fieldwork Mar–Apr 2026).", "Filipinos lost a hundred twenty-one point eight billion pesos to scams in one year."),
 C=H("yellow", "No real agency takes gift cards. NONE.", ["NONE."], [A("stamp", 0.6, txt="NEVER", color="red")], "CICC anti-scam hotline 1326.", "No real company or government agency takes gift cards. None."),
 D=H("red", "One rule beats every SCAM.", ["SCAM."], [A("phone", 0.6, screen="GIFT CARD?", sub="= SCAM")], "CICC anti-scam hotline 1326.", "One rule beats almost every scam this Christmas."),
 body=[B("ink", "15% of adults LOST money.", ["LOST"], [A("bars2", 0.6, a="84%", b="15%", la="SAW A SCAM", lb="LOST MONEY", ha=1.0, hb=0.18)], "GASA × Mastercard 2026.", "In the last year, eighty-four percent of Filipino adults saw a scam. Fifteen percent lost money."),
       B("cream", "Average loss: ₱10,427.", ["₱10,427."], [A("receipt", 0.62, rows=(("Average loss", "₱10,427"), ("All victims", "₱121.8B")), total=("ONE YEAR", "LOST"), title="SCAMS · PH")], "GASA × Mastercard 2026.", "The average victim lost about ten thousand four hundred pesos."),
       B("yellow", "Why gift cards? NO way back.", ["NO"], [A("gift_card", 0.6, amount="₱5,000", label="CODE SENT", color="red")], "Codes are spent in minutes and can't be reversed.", "Why gift cards? Once you send the code, it's spent in minutes. There's no way back."),
       B("red", "\"Bank\", \"BIR\", \"courier\": all FAKE.", ["FAKE."], [A("phone", 0.6, screen="PAY NOW", sub="GIFT CARD")], "Common holiday scams (PNP, Nov 30, 2026).", "The script changes. Your bank, the BIR, a courier. The ending never does: pay with a gift card."),
       B("ink", "Twist: it's the WORDS, not the caller.", ["WORDS,"], [A("stamp", 0.6, txt="GIFT CARD = SCAM", color="red")], "Asked to pay a bill in gift cards? It's a scam.", "The twist: you don't have to spot the scammer. Just the words: pay with a gift card."),
       B("cream", "Hang up. Call 1326.", ["1326."], [A("phone", 0.6, screen="1326", sub="CICC")], "CICC Inter-Agency Response Center hotline 1326 (PCO, Mar 2025).", "The fix: hang up, and report it to the anti-scam hotline, thirteen twenty-six."),
       END("Save this + send it to your Tita.", "Part 2 tomorrow: the store closed, and your gift card died with it.", YT_END,
           "Sources: GASA × Mastercard (2026) · CICC 1326 (Philstar, Mar 21, 2025) · PNP (Nov 2026)", "Save this, and send it to your Tita.", "Part two tomorrow: the store closed, and your gift card died with it.", YT_SAY)],
 ig="\"Pay with Google Play cards.\" That's a scam. Every time. 🎁🇵🇭\n\nFilipinos lost about ₱121.8 billion to scams in one year, per the Global Anti-Scam Alliance and Mastercard's State of Scams in the Philippines 2026. 84% of adults saw a scam; 15% lost money. The average victim lost about ₱10,427.\n\nWhy do scammers love gift cards? Once you send the code, it's spent in minutes and can't be reversed.\n\nThe script changes: your bank, the BIR, a courier, a prize. The ending doesn't: \"pay with a gift card.\"\n\nThe twist: you don't need to spot the scammer. Just the words.\n\nThe fix: hang up, and report it to the CICC anti-scam hotline 1326.\n\nNa-text ka na ba ng ganito: oo, hindi pa, o muntik na? 👇 Send this sa Tita mo.\n\nSources: GASA × Mastercard, State of Scams in the Philippines 2026 (fieldwork Mar–Apr 2026); CICC hotline 1326 (Philstar, Mar 21, 2025); PNP holiday scam warning (Nov 30, 2026).\n\n#scamalert #pinoymoney #giftcards #cicc #thecostnerd",
 tt="Gift card scam Philippines: ₱121.8B lost, report to 1326 🎁 Na-text ka na ba? 👇 #scamalert #pinoymoney #giftcards #cicc",
 yt=("If They Want Gift Cards, It's a Scam", "Filipinos Lost ₱121.8 Billion to Scams", "One Rule Beats Every Scam This Christmas")))

# 6. Sat Dec 19 - store closes, card dies (Joann, Rite Aid)
S.append(dict(n=6, date="2026-12-19", slug="joann-rite-aid-gift-cards-dead", file="Joann Closed and Its Gift Cards Died With It",
 hooks=[("fear", "Joann closed. Your gift card DIED.", "Joann closed. And its gift cards died with it."),
        ("surprise", "Rite Aid gave 2 weeks' notice. Then $0.", "Rite Aid gave shoppers a deadline. After that, gift cards were worth zero."),
        ("outrage", "You're last in line. Behind the banks.", "When a store goes bankrupt, you're last in line for your gift card money."),
        ("urgency", "Spend THESE gift cards first.", "Which gift cards to spend first, before it's too late."),
        ("ego", "12% lost money this exact way.", "Twelve percent of people lost gift card money exactly this way.")],
 A=H("cream", "Joann closed. Your gift card DIED.", ["DIED."], [A("gift_card", 0.62, amount="$40", bal="$0.00", color="red")], "Joann stopped accepting gift cards after Feb 28, 2025 (CBS, Mar 13, 2025).", "Joann closed. And its gift cards died with it."),
 B=H("ink", "Rite Aid: a deadline. Then $0.", ["$0."], [A("calendar", 0.6, top="RITE AID", big="JUN 5")], "Rite Aid stopped honoring gift cards Jun 5, 2025 (6abc).", "Rite Aid gave shoppers a deadline. After that, gift cards were worth zero."),
 C=H("yellow", "You're LAST in line. Behind the banks.", ["LAST"], [A("checklist", 0.62, rows=("1. SECURED LENDERS", "2. SUPPLIERS", "…  GIFT CARD HOLDERS"), title="WHO GETS PAID")], "Gift card holders are unsecured creditors (KSL, Apr 25, 2025).", "When a store goes bankrupt, you're last in line for your gift card money."),
 D=H("red", "Spend THESE gift cards first.", ["THESE"], [A("checklist", 0.62, rows=("STORE CLOSING?", "BANKRUPTCY NEWS?", "SPEND IT NOW"), title="CHECK")], "Store closures: CBS, 6abc, KSL (2025).", "Which gift cards to spend first, before it's too late."),
 body=[B("ink", "Feb 28, 2025: Joann stops taking cards.", ["stops"], [A("calendar", 0.6, top="JOANN", big="FEB 28")], "CBS News, Mar 13, 2025.", "In twenty twenty-five, Joann went bankrupt. After February twenty-eighth, its gift cards stopped working."),
       B("cream", "Rite Aid: June 5. Then NOTHING.", ["NOTHING."], [A("calendar", 0.6, top="RITE AID", big="JUN 5")], "6abc, 2025.", "Rite Aid was next. Gift cards worked until June fifth, then nothing."),
       B("yellow", "Forever 21. Big Lots. SAME.", ["SAME."], [A("stamp", 0.6, txt="CLOSED", color="ink")], "KSL, Apr 25, 2025.", "Forever twenty-one and Big Lots, the same story."),
       B("red", "You're an UNSECURED creditor.", ["UNSECURED"], [A("checklist", 0.62, rows=("1. SECURED LENDERS", "2. SUPPLIERS", "…  GIFT CARD HOLDERS"), title="WHO GETS PAID")], "Gift card holders are unsecured creditors (KSL, Apr 2025).", "In bankruptcy, a gift card is an unsecured claim. Lenders get paid first. You usually get nothing."),
       B("ink", "Twist: 12% already lost money this way.", ["12%"], [A("bars2", 0.6, a="12%", b="88%", la="STORE CLOSED", lb="OTHERS", ha=0.14, hb=1.0)], BR + ".", "The twist: twelve percent of people say they've already lost gift card money to a store closing."),
       B("cream", "Shaky store? Spend it THIS week.", ["THIS"], [A("gift_card", 0.6, amount="$40", bal="SPEND", color="green")], "Watch for bankruptcy or closing-sale news.", "The fix: any store with closing news, spend that card this week. Not after the holidays."),
       END("Save this + send it to the friend still holding a Joann card.", "Part 2 tomorrow: Chipotle paid $246,000 over gift card change. Here's your rule.", YT_END,
           "Sources: CBS (Mar 13, 2025) · 6abc (2025) · KSL (Apr 25, 2025) · Bankrate (Sept 2024)", "Save this, and send it to the friend still holding a Joann card.", "Part two tomorrow: Chipotle paid two hundred forty-six thousand dollars over gift card change. Here's your rule.", YT_SAY)],
 ig="Joann closed. And its gift cards died with it 🧵\n\nAfter its bankruptcy, Joann stopped accepting gift cards after Feb 28, 2025. Rite Aid stopped honoring them on June 5, 2025. Forever 21 and Big Lots went the same way.\n\nIn a bankruptcy, a gift card is an unsecured claim. Secured lenders get paid first, and card holders usually get little or nothing.\n\nThe twist: 12% of people in Bankrate's survey said they'd already lost gift card money because a store closed.\n\nThe fix: if a store is in the news for closures or bankruptcy, spend that card this week, not after the holidays.\n\nWhich card in your drawer worries you most: a mall store, a restaurant, or a pharmacy? 👇 Send this to the friend still holding a Joann card.\n\nSources: CBS News (Mar 13, 2025); 6abc (2025); KSL (Apr 25, 2025); Bankrate gift card survey (Sept 23, 2024).\n\n#giftcards #joann #riteaid #moneytips #thecostnerd",
 tt="Joann and Rite Aid gift cards worthless after bankruptcy: spend these first 🧵 Which card worries you? 👇 #giftcards #joann #moneytok #riteaid",
 yt=("Joann Closed and Its Gift Cards Died With It", "When a Store Dies, Your Gift Card Is Last in Line", "Spend These Gift Cards First")))

# 7. Sun Dec 20 - California $15 cash-out rule (Ep 7 day)
S.append(dict(n=7, date="2026-12-20", slug="california-15-dollar-gift-card-cash", file="Under 15 Dollars Left on a Gift Card - California Must Give You Cash",
 hooks=[("surprise", "$14 left? Ask for CASH.", "Fourteen dollars left on a gift card? In California, ask for cash."),
        ("outrage", "Chipotle paid $246K over gift card change.", "Chipotle paid two hundred forty-six thousand dollars over gift card change."),
        ("desire", "Turn gift card crumbs into cash.", "Turn the crumbs on your gift cards into real cash."),
        ("ego", "Cashiers don't know this rule.", "Most cashiers don't know this rule. Now you do."),
        ("fear", "Those $3 balances add up to billions.", "Those three dollar leftovers add up to billions.")],
 A=H("cream", "$14 left? Ask for CASH.", ["CASH."], [A("gift_card", 0.62, amount="$50", bal="$14.20", color="green")], "California Civil Code 1749.5: cash-out under $15 from Apr 1, 2026 (Morgan Lewis).", "Fourteen dollars left on a gift card? In California, ask for cash."),
 B=H("ink", "Chipotle paid $246K over CHANGE.", ["CHANGE."], [A("gavel", 0.6)], "Chipotle settlement, Oct 2025 (Morgan Lewis, Mar 23, 2026).", "Chipotle paid two hundred forty-six thousand dollars over gift card change."),
 C=H("yellow", "Turn gift card CRUMBS into cash.", ["CRUMBS"], [A("money_stack", 0.6, label="$14.20")], "California, balances under $15. Example balance.", "Turn the crumbs on your gift cards into real cash."),
 D=H("red", "Cashiers don't know THIS rule.", ["THIS"], [A("stamp", 0.6, txt="CASH OUT", color="ink")], "California Civil Code 1749.5 (from Apr 1, 2026).", "Most cashiers don't know this rule. Now you do."),
 body=[B("ink", "California: under $15 = CASH.", ["CASH."], [A("gift_card", 0.6, amount="$50", bal="$14.20", color="green")], "From Apr 1, 2026 (was under $10). Morgan Lewis, Mar 23, 2026.", "In California, if a gift card has less than fifteen dollars left, the store has to give you cash."),
       B("cream", "It used to be $10.", ["$10."], [A("bars2", 0.6, a="$10", b="$15", la="BEFORE", lb="APR 2026", ha=0.67, hb=1.0)], "California raised the threshold Apr 1, 2026.", "It used to be ten. Since April, it's fifteen."),
       B("yellow", "Chipotle didn't pay out: $246K.", ["$246K."], [A("gavel", 0.6)], "Chipotle settlement, Oct 2025, via Morgan Lewis.", "Chipotle settled for two hundred forty-six thousand dollars over not cashing out small balances."),
       B("red", "Other states? CHECK yours.", ["CHECK"], [A("checklist", 0.62, rows=("CALIFORNIA: UNDER $15", "A FEW STATES: SMALLER", "MANY: NO RULE"), title="CASH-OUT")], "State cash-out laws vary; check your state's rule.", "A few other states have smaller cash-out rules. Many have none. Check yours."),
       B("ink", "Twist: they hope you just toss it.", ["toss"], [A("receipt", 0.62, rows=(("$3 left", "×1,000s"), ("Tossed", "kept")), total=("BREAKAGE", "$$$"), title="LEFTOVERS")], "Unredeemed balances become breakage revenue.", "The twist: those leftovers are exactly the money stores hope you throw away."),
       B("cream", "Ask: \"Can I get this in cash?\"", ["cash?\""], [A("phone", 0.6, screen="$14.20", sub="CASH, PLEASE")], "California law; elsewhere, use small balances first.", "The fix: in California, ask for the cash. Anywhere else, spend the small balances first."),
       END("Full story on our YouTube today. Save this + send it on.", "Part 2 tomorrow: on December 31, some of your money just disappears.", "Full episode: the billions in gift cards nobody spends.",
           "Sources: Morgan Lewis (Mar 23, 2026) · Cal. Civ. Code 1749.5 · Bankrate (Sept 2024)", "The full story is on our YouTube today. Save this, and send it on.", "Part two tomorrow: on December thirty-first, some of your money just disappears.", "Where all that gift card money really goes. The full episode is on the channel now.")],
 ig="$14 left on a gift card? In California, ask for cash 💵\n\nSince April 1, 2026, California requires stores to give you cash for gift card balances under $15 (it used to be under $10). Chipotle settled for about $246,000 in October 2025 over not cashing out small balances.\n\nA few other states have cash-out rules for small balances; most have none, so check your state.\n\nThe twist: those leftover dollars are exactly the money stores hope you throw away. Unspent balances become \"breakage\" revenue.\n\nThe fix: in California, ask \"Can I get this in cash?\" Everywhere else, spend the small balances first.\n\nNew on our YouTube today: the billions in gift cards nobody spends.\n\nWhat do you do with $3 left on a card: toss it, top it up, or forget it? 👇\n\nSources: Morgan Lewis (Mar 23, 2026); California Civil Code 1749.5; Bankrate (Sept 2024). Example balance. General information, not legal advice.\n\n#giftcards #california #chipotle #moneytips #thecostnerd",
 tt="California gift card law: under $15 left = cash back (Chipotle paid $246K) 💵 What do you do with $3 left? 👇 #giftcards #california #moneytok #chipotle",
 yt=("$14 Left on a Gift Card? Ask for Cash", "Chipotle Paid $246K Over Gift Card Change", "Turn Gift Card Crumbs Into Cash")))

# Slots: (Reel ET, PT, PHT, TikTok, trial, YouTube Short or None). US standard time: ET = PHT - 13 h.
SLOTS = {
 "2026-12-14": ("Mon 12:00 PM ET", "9:00 AM PT", "Tue Dec 15, 1:00 AM PHT", "Mon 3:00 PM ET / Tue Dec 15, 4:00 AM PHT", "Mon 6:00 PM ET / Tue Dec 15, 7:00 AM PHT", "Mon 5:00 PM ET / Tue Dec 15, 6:00 AM PHT (moved: Ep 6 Promo B at noon)"),
 "2026-12-15": ("Tue 12:00 PM ET", "9:00 AM PT", "Wed Dec 16, 1:00 AM PHT", "Tue 3:00 PM ET / Wed Dec 16, 4:00 AM PHT", "Tue 6:00 PM ET / Wed Dec 16, 7:00 AM PHT", "Tue 12:00 PM ET / Wed Dec 16, 1:00 AM PHT"),
 "2026-12-16": ("Wed 7:00 AM ET", "4:00 AM PT", "Wed Dec 16, 8:00 PM PHT", "Wed Dec 16, 7:00 PM PHT / 6:00 AM ET", "Wed Dec 16, 9:00 PM PHT / 8:00 AM ET", "Wed Dec 16, 6:00 PM PHT / 5:00 AM ET (Ep 7 teaser keeps 12 PM ET)"),
 "2026-12-17": ("Thu 12:00 PM ET", "9:00 AM PT", "Fri Dec 18, 1:00 AM PHT", "Thu 3:00 PM ET / Fri Dec 18, 4:00 AM PHT", "Thu 6:00 PM ET / Fri Dec 18, 7:00 AM PHT", "Thu 12:00 PM ET / Fri Dec 18, 1:00 AM PHT"),
 "2026-12-18": ("Fri 7:00 AM ET", "4:00 AM PT", "Fri Dec 18, 8:00 PM PHT", "Fri Dec 18, 7:00 PM PHT / 6:00 AM ET", "Fri Dec 18, 9:00 PM PHT / 8:00 AM ET", "Fri Dec 18, 6:00 PM PHT / 5:00 AM ET"),
 "2026-12-19": ("Sat 10:00 AM ET", "7:00 AM PT", "Sat Dec 19, 11:00 PM PHT", "Sat 10:00 AM ET / Sat Dec 19, 11:00 PM PHT", "Sat 6:00 PM ET / Sun Dec 20, 7:00 AM PHT", "Sat 12:00 PM ET / Sun Dec 20, 1:00 AM PHT"),
 "2026-12-20": ("Sun 10:00 AM ET", "7:00 AM PT", "Sun Dec 20, 11:00 PM PHT", "Sun 10:00 AM ET / Sun Dec 20, 11:00 PM PHT", "Sun 6:00 PM ET / Mon Dec 21, 7:00 AM PHT", None),
}
