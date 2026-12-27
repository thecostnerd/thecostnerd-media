"""Episode 10: How Free Apps Make Money From You. Motion-graphics scene plan (Episode 1-2 house style). Narration: out/thecostnerd-ep10-main-lines.json"""
import os, sys
import importlib.util as _iu
_sp = _iu.spec_from_file_location("ep08_mo_main", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ep08-year-end-audit", "mo_main.py"))
_e8 = _iu.module_from_spec(_sp); _sp.loader.exec_module(_e8)
art, pill, text, mono, C, BARS = _e8.art, _e8.pill, _e8.text, _e8.mono, _e8.C, _e8.BARS
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep10-main-lines.json")

CHAPTERS = {1: "Free app, $17.72", 11: "Business 1: your attention", 21: "Business 2: your data", 31: "Business 3: the whales",
            41: "Business 4: subscriptions", 51: "Why free works on us", 61: "The one number", 71: "What to do: 5 moves", 81: "Next: hospital bills"}

META = "Meta Q3 2026 results (Oct 2026): revenue, daily active people, average revenue per person"
METAI = "Meta Q3 2026 earnings presentation (Oct 2026): ad impressions, average price per ad"
GOOG = "Alphabet Q3 2026 results (Oct 28, 2026)"
FTC = "FTC v. Kochava (D. Idaho): complaint Aug 2022 · stipulated order May 4, 2026"
MOL = "Moloco mobile gaming report (Sep 2025): top 100 grossing publishers, 24 months"
APF = "Appfigures 2025 app economy report via TechCrunch (Jan 14, 2026)"
APL = "Apple newsroom (Nov 18, 2020): App Store Small Business Program"
ZERO = "Shampanier, Mazar & Ariely, \"Zero as a Special Price\", Marketing Science 26(6), 2007"
TEEN = "Meta Q3 2026 release (Oct 2026) via PPC Land: $9.89B charge; payments up to ~$18.59B"
RSNA = "RSNA, Radiology (Oct 18, 2022): commercial prices for CT and MRI within the same hospital"

SRT = {
 2: "And yet in just 3 months last year, Meta made $17.72 from the average person using its apps. Every 3 months. From people who never paid.",
 11: "Start with the biggest one. Between July and September 2026, Meta took in $64.6 billion. About 97% of it came from ads.",
 12: "It had 3.64 billion people using at least one of its apps every day. Divide the money by the people, and Meta itself reports $17.72 per person, in one quarter. A year earlier, it was $14.46.",
 13: "Google works the same way. Its parent company, Alphabet, took in $127.6 billion in the same 3 months. YouTube ads alone were $11.2 billion.",
 15: "And the inventory is getting more expensive. Meta showed 10% more ads than a year before. But the average price of each ad went up 14% worldwide, and 23% in the US and Canada.",
 22: "Here's how far that can go. In 2022, the FTC sued a data broker called Kochava. It said Kochava sold location data from hundreds of millions of phones.",
 25: "In May 2026, Kochava settled. Under the order, it can't sell sensitive location data without people's clear consent, and it has to let people ask who got their data.",
 32: "But look at who actually pays. An ad company called Moloco studied top mobile game publishers. The top 5% of players brought in 48% of all in-game purchase revenue.",
 33: "The top 10% brought in 64%. The industry has a name for those big spenders. Whales. In the US, the top players on iPhone often spend over $100 in their first week.",
 35: "That's why free games are full of timers, limited offers and bundles that end tonight. They aren't for you, probably. They're for the 1 player in 20 who will tap buy.",
 36: "And it adds up. By Appfigures' count, people spent $72.2 billion inside mobile games in 2025. Most of it from that small group at the top.",
 41: "The fourth business is the fastest growing. Subscriptions inside free apps. The app is free. The good version is $9.99 a month.",
 42: "According to the app tracker Appfigures, people spent about $156 billion inside apps in 2025. That's up almost 22% in one year.",
 43: "And here's the strange part. Downloads went down. For the 5th year in a row. Fewer new apps, but a lot more money from each person. Non-game apps grew almost 34%.",
 44: "In the US alone, it was $55.5 billion. A lot of that is the trial that turned into a charge, or the plan you set up once and never looked at again.",
 45: "And every time you pay inside an app, there's a middleman. Apple's standard commission is 30%, and 15% for smaller developers. Google's is similar. Part of every subscription never reaches the app at all.",
 46: "For the first time, apps that aren't games took in more than games. $82.6 billion, against $72.2 billion. The money moved from coins and gems to monthly plans.",
 52: "Researchers have tested this. In one classic experiment, people chose between a fancy chocolate for 15¢ and a plain one for 1¢. Most picked the fancy one. Then both prices dropped by 1¢. 14¢, or free. And most switched to the free one.",
 55: "There's a cost that doesn't show up on any statement, too. In August 2026, Meta agreed to a deal with state attorneys general over teen mental health. Meta booked a charge of $9.89 billion.",
 56: "Meta's own release says the agreement provides for payments of up to about $18.6 billion. However the case is judged, that's a price on attention that nobody saw at the download screen.",
 61: "So here's the number to remember. $17.72.",
 62: "$17.72. That's what the average person was worth to Meta in just 3 months. Not because they paid, but because they looked, scrolled and clicked. You can't make that number zero. But you can decide how much of it you hand over.",
 81: "Next Sunday: the bill that makes no sense. At the same hospital, the price of the same scan can vary 4 to 5 times, depending on your insurance plan. In a quarter of hospitals, up to 10 times. Why? See you then.",
}

LOGO = {"brand": True, "dur": 2.6, "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]}
SCENES = [
 # ---------------- cold open ----------------
 {"ids": [1, 1], "k": ("THE PHONE", "Price of the app: $0"), "els": [
   art("phone", 700, 520, 560, d=0.05, anim="drop", screen="FREE", sub="$0"),
   pill("You've never paid a cent", 1380, 520, at=0.5, d=0, style="cream", size=36)]},
 {"ids": [2, 2], "k": ("META · 3 MONTHS", "Per person"), "src": META, "els": [
   art("phone", 620, 520, 480, d=0.05, anim="pop", screen="FREE", sub="$0"),
   C(17.72, "${:.2f}", 1340, 430, 220, "MADE FROM THE AVERAGE PERSON", at=0.3, color="red2")]},
 {"ids": [3, 3], "k": ("SOMEBODY PAYS", "Mostly advertisers"), "els": [
   art("money_stack", 960, 500, 480, d=0.05, anim="drop", label="ADS"),
   text("You set the price.", 960, 880, at=0.6, d=0, size=56, font="xb")]},
 {"ids": [4, 4], "k": ("TODAY", "4 businesses inside a free app"), "els": [
   {"t": "cards", "items": [["01", "Your\nattention"], ["02", "Your\ndata"], ["03", "The\nwhales"], ["04", "Forgotten\nsubscriptions"]], "x": 960, "y": 500, "w": 330, "h": 300, "fs": 28, "at": 0, "d": 0.05, "stagger": 0.5}]},
 LOGO,
 # ---------------- attention ----------------
 {"ids": [11, 11], "k": ("META · JUL–SEP 2026", "Revenue"), "src": META, "els": [
   C(64.6, "${:.1f}B", 560, 430, 180, "REVENUE, ONE QUARTER"),
   C(97, "{:.0f}%", 1380, 430, 180, "FROM ADS", at=0.6, color="red2")]},
 {"ids": [12, 12], "k": ("PER PERSON", "Average revenue per person, per quarter"), "src": META, "els": [
   BARS((("Q3 2025", 14.46, "$14.46", "dim"), ("Q3 2026", 17.72, "$17.72", "red")), 20, stagger=0.7),
   pill("3.64B people a day", 1600, 300, at=0.1, d=0, style="cream", size=32)]},
 {"ids": [13, 13], "k": ("ALPHABET · SAME 3 MONTHS", "Google's parent"), "src": GOOG, "els": [
   C(127.6, "${:.1f}B", 540, 430, 170, "REVENUE"),
   C(11.2, "${:.1f}B", 1400, 430, 170, "YOUTUBE ADS ALONE", at=0.6)]},
 {"ids": [14, 14], "k": ("THE PRODUCT", "Time in front of your eyes"), "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "YOUR FEED", "rows": [["Post", ""], ["Post", ""], ["AD SLOT", "SOLD", "redval"], ["Post", ""]], "at": 0, "d": 0.05, "stagger": 0.5}]},
 {"ids": [15, 15], "k": ("META ADS · YEAR OVER YEAR", "Q3 2026"), "src": METAI, "els": [
   BARS((("ADS SHOWN", 10, "+10%", "dim"), ("PRICE/AD · WORLD", 14, "+14%", "dim"), ("PRICE/AD · US+CANADA", 23, "+23%", "red")), 26, stagger=0.5)]},
 {"ids": [16, 17], "k": ("WHY PAY MORE?", "Better aim"), "els": [
   art("magnifier", 960, 500, 480, d=0.05, anim="pop", txt="YOU"),
   mono("THE MORE IT KNOWS, THE MORE EACH GLANCE IS WORTH", 960, 900, at=1.3, d=0.2, size=24, color="red2")]},
 # ---------------- data ----------------
 {"ids": [21, 21], "k": ("TO AIM AN AD", "What an app can learn"), "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "SIGNALS", "items": [["v", "What you watch"], ["v", "What you click"], ["v", "What you buy"], ["v", "Where you are"]], "at": 0, "d": 0.05, "stagger": 0.45}]},
 {"ids": [22, 22], "k": ("FTC v. KOCHAVA", "Filed Aug 2022"), "src": FTC, "els": [
   art("gavel", 700, 520, 460, d=0.05, anim="drop"),
   pill("Location data from hundreds of millions of phones", 1240, 820, at=0.5, d=0, style="cream", size=30)]},
 {"ids": [23, 23], "k": ("THE FTC SAID", "Movements could be traced"), "src": FTC, "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "VISITS REVEALED", "items": [["x", "Health clinics"], ["x", "Places of worship"], ["x", "No knowledge, no consent"]], "at": 0, "d": 0.05, "stagger": 0.55}]},
 {"ids": [24, 24], "k": ("WHERE IT COMES FROM", "Code inside ordinary apps"), "els": [
   {"t": "cards", "items": [["01", "Weather\napp"], ["02", "Free\ngame"], ["03", "Coupon\napp"]], "x": 960, "y": 500, "w": 380, "h": 300, "fs": 30, "at": 0, "d": 0.05, "stagger": 0.5},
   mono("ILLUSTRATIVE · NOT NAMED IN THE CASE", 960, 940, at=0.3, d=0.2, size=20)]},
 {"ids": [25, 25], "k": ("SETTLED · MAY 2026", "The order"), "src": FTC, "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "NOW REQUIRED", "items": [["v", "Clear consent first"], ["v", "No sensitive locations"], ["v", "Tell people who got it"]], "at": 0, "d": 0.05, "stagger": 0.55}]},
 {"ids": [26, 27], "k": ("THE PATTERN", "Free app, paid data"), "els": [
   art("phone", 960, 500, 480, d=0.05, anim="pop", screen="ALLOW?", sub="LOCATION"),
   mono("NO PRICE TAG · A BETTER-AIMED, PRICIER AD", 960, 900, at=1.3, d=0.2, size=24, color="red2")]},
 # ---------------- whales ----------------
 {"ids": [31, 31], "k": ("FREE GAMES", "Download free, play free"), "els": [
   art("phone", 960, 520, 520, d=0.05, anim="drop", screen="PLAY", sub="FREE")]},
 {"ids": [32, 32], "k": ("WHO PAYS", "Share of in-game purchase revenue"), "src": MOL, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 16, "gap": 44, "x": 620, "y": 520, "hit": 5, "at": 0, "d": 0.05, "hit_at": 0.5, "fill_dur": 0.6},
   C(48, "{:.0f}%", 1400, 430, 220, "OF REVENUE FROM THE TOP 5%", at=0.7, color="red2")]},
 {"ids": [33, 33], "k": ("THE WHALES", "Top players"), "src": MOL, "els": [
   BARS((("TOP 5%", 48, "48%", "dim"), ("TOP 10%", 64, "64%", "red"), ("TOP 25%", 77, "77%", "dim")), 85, stagger=0.45),
   pill("US top iPhone players: $100+ by day 7", 1560, 280, at=0.7, d=0, style="cream", size=26)]},
 {"ids": [34, 34], "k": ("TWO AUDIENCES", "One game"), "els": [
   {"t": "cards", "items": [["95%", "The crowd\nthat makes it\nfeel alive"], ["5%", "The few who\npay for\neveryone"]], "x": 960, "y": 500, "w": 460, "h": 320, "fs": 30, "at": 0, "d": 0.05, "stagger": 0.7}]},
 {"ids": [35, 35], "k": ("THE TOOLS", "Built for the 1 in 20"), "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "IN THE SHOP", "items": [["x", "Countdown timers"], ["x", "Limited offers"], ["x", "Bundle ends tonight"]], "at": 0, "d": 0.05, "stagger": 0.5}]},
 {"ids": [36, 36], "k": ("MOBILE GAMES · 2025", "Consumer spending"), "src": APF, "els": [
   C(72.2, "${:.1f}B", 960, 430, 260, "SPENT INSIDE MOBILE GAMES")]},
 # ---------------- subscriptions ----------------
 {"ids": [41, 41], "k": ("BUSINESS FOUR", "Free app, paid plan"), "els": [
   art("phone", 700, 520, 520, d=0.05, anim="drop", screen="PRO", sub="$9.99/MO"),
   mono("EXAMPLE PRICES", 1700, 1020, at=0, d=0.2, size=18)]},
 {"ids": [42, 42], "k": ("SPENT INSIDE APPS · 2025", "App Store + Google Play"), "src": APF, "els": [
   C(155.8, "${:.1f}B", 540, 430, 170, "CONSUMER SPENDING"),
   C(21.6, "+{:.1f}%", 1400, 430, 170, "IN ONE YEAR", at=0.6, color="red2")]},
 {"ids": [43, 43], "k": ("THE STRANGE PART", "2025 vs 2024"), "src": APF, "els": [
   BARS((("DOWNLOADS", 2.7, "−2.7%", "dim"), ("NON-GAME SPENDING", 33.9, "+33.9%", "red")), 38, stagger=0.7),
   pill("5th straight year of fewer downloads", 1560, 280, at=0.3, d=0, style="cream", size=28)]},
 {"ids": [44, 44], "k": ("US · 2025", "Spent inside apps"), "src": APF, "els": [
   C(55.5, "${:.1f}B", 760, 430, 240, "US CONSUMER SPENDING"),
   art("calendar", 1440, 500, 360, at=0.5, d=0, anim="drop", top="TRIAL ENDS", big="7")]},
 {"ids": [45, 45], "k": ("THE MIDDLEMAN", "App store commission"), "src": APL + " · Google Play: similar tiers", "els": [
   BARS((("STANDARD", 30, "30%", "red"), ("SMALL DEVELOPERS", 15, "15%", "dim")), 34, stagger=0.6)]},
 {"ids": [46, 46], "k": ("FIRST TIME EVER", "Apps vs games, 2025"), "src": APF, "els": [
   BARS((("GAMES", 72.2, "$72.2B", "dim"), ("NON-GAME APPS", 82.6, "$82.6B", "red")), 90, stagger=0.6)]},
 # ---------------- why it works ----------------
 {"ids": [51, 51], "k": ("ZERO", "A special price"), "els": [
   art("price_tag", 960, 500, 460, d=0.05, anim="drop", txt="$0")]},
 {"ids": [52, 52], "k": ("THE CHOCOLATE TEST", "Fancy vs plain"), "src": ZERO, "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "MOST PEOPLE PICKED", "rows": [["15¢ fancy vs 1¢ plain", "FANCY"], ["14¢ fancy vs FREE plain", "FREE", "redval"]], "at": 0, "d": 0.05, "stagger": 2.2}]},
 {"ids": [53, 53], "k": ("FREE IS THE DOOR", "Once you're in"), "els": [
   art("exit_door", 760, 520, 500, d=0.05, anim="pop"),
   {"t": "check", "x": 1100, "y": 330, "w": 680, "title": "INSIDE", "items": [["v", "Attention"], ["v", "Data"], ["v", "Upgrade button"]], "at": 0.3, "d": 0, "stagger": 0.3}]},
 {"ids": [55, 55], "k": ("META · AUG 2026", "Teen mental health deal with state AGs"), "src": TEEN, "els": [
   C(9.89, "${:.2f}B", 960, 430, 240, "CHARGE META BOOKED", at=0.6)]},
 {"ids": [56, 56], "k": ("UP TO", "Per Meta's release"), "src": TEEN, "els": [
   C(18.59, "~${:.1f}B", 960, 430, 260, "IN PAYMENTS, PER THE AGREEMENT")]},
 {"ids": [57, 57], "k": ("THE DEAL IS REAL", "Even at $0"), "els": [
   {"t": "title", "txt": "Free is a trade", "y": 460, "size": 96, "at": 0.4, "d": 0, "sub": "know what you're trading", "sub_t": 0.8}]},
 # ---------------- one number ----------------
 {"ids": [61, 62], "k": ("THE ONE NUMBER", "Meta · per person · 3 months"), "src": META, "els": [
   C(17.72, "${:.2f}", 960, 420, 320, "FOR LOOKING, SCROLLING, CLICKING", at=0.1)]},
 # ---------------- what to do ----------------
 {"ids": [71, 71], "k": ("WHAT TO DO", "5 moves · 10 minutes"), "els": [
   art("checklist", 960, 520, 520, d=0.05, anim="pop", rows=("TRACKING", "LOCATION", "SUBSCRIPTIONS"), title="YOUR PHONE")]},
 {"ids": [72, 72], "k": ("MOVE 1 OF 5", "Cross-app tracking"), "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "SETTINGS", "rows": [["iPhone: Privacy & Security › Tracking", "OFF"], ["Android: Privacy › Ads", "DELETE ID", "redval"]], "at": 0, "d": 0.05, "stagger": 1.2}]},
 {"ids": [73, 73], "k": ("MOVE 2 OF 5", "Location"), "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "EACH APP", "rows": [["Doesn't need it", "NEVER"], ["Needs it", "WHILE USING"], ["Always", "RARELY", "redval"]], "at": 0, "d": 0.05, "stagger": 0.6}]},
 {"ids": [74, 74], "k": ("MOVE 3 OF 5", "Subscriptions"), "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "OPEN THE LIST", "items": [["v", "iPhone: Settings › your name"], ["v", "Android: Play Store › Payments"], ["x", "Wouldn't re-sign today? Cancel"]], "at": 0, "d": 0.05, "stagger": 0.7}]},
 {"ids": [75, 75], "k": ("MOVE 4 OF 5", "Purchase limits"), "els": [
   art("phone", 960, 500, 460, d=0.05, anim="pop", screen="PASSWORD", sub="EVERY BUY")]},
 {"ids": [76, 77], "k": ("MOVE 5 OF 5", "Pay for what you love"), "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "YOUR TOP APPS", "items": [["v", "Worth paying for? Pay"], ["x", "Not used? Delete"], ["v", "The rest: free, on your terms"]], "at": 0, "d": 0.05, "stagger": 0.6}]},
 # ---------------- next ----------------
 {"ids": [81, 81], "k": ("NEXT SUNDAY", "Episode 11"), "src": RSNA, "els": [
   {"t": "title", "txt": "Why hospital bills", "y": 360, "size": 92, "at": 0, "d": 0, "sub": "make no sense", "sub_t": 0.4},
   C(10, "up to {:.0f}×", 960, 760, 150, "SAME SCAN · SAME HOSPITAL · DIFFERENT PLAN", at=0.5)]},
 {"ids": [82, 82], "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
]

END = {"hold": 14, "els": [
  {"t": "logo", "x": 190, "y": 250, "r": 80, "at": 0, "d": 0.1},
  mono("WATCH NEXT", 110, 760, at=0, d=0.5, color="red2", size=22, anchor="lm"),
  text("How gyms profit\nfrom no-shows", 110, 800, at=0, d=0.6, size=46, font="xb", anchor="la", align="left"),
  {"t": "box", "x0": 1040, "y0": 180, "x1": 1820, "y1": 620, "at": 0, "d": 0.3},
  {"t": "box", "x0": 1040, "y0": 680, "x1": 1820, "y1": 960, "at": 0, "d": 0.4},
]}
