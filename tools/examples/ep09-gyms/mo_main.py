"""Episode 9: How Gyms Profit From Members Who Never Show Up. Motion-graphics scene plan (Episode 1-2 house style). Narration: out/thecostnerd-ep09-main-lines.json"""
import os, sys
import importlib.util as _iu
_sp = _iu.spec_from_file_location("ep08_mo_main", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ep08-year-end-audit", "mo_main.py"))
_e8 = _iu.module_from_spec(_sp); _sp.loader.exec_module(_e8)
art, pill, text, mono, C, BARS = _e8.art, _e8.pill, _e8.text, _e8.mono, _e8.C, _e8.BARS
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep09-main-lines.json")

CHAPTERS = {1: "The $17 workout", 11: "The study: paying not to go", 21: "7,000 members, room for 300", 31: "Why gyms love January",
            41: "The fee after the fee", 51: "The cancellation maze", 61: "Why it works on all of us", 71: "The one number",
            81: "What to do: 5 moves", 91: "Next: free apps"}

DM = "DellaVigna & Malmendier, \"Paying Not to Go to the Gym\", American Economic Review 96(3), 2006"
PF = "Planet Fitness Form 10-K, fiscal 2025 (filed Feb 2026)"
NPR = "NPR Planet Money, Dec 30, 2014 · members per club: our math from the 10-K"
PFQ = "Planet Fitness Q4 2025 earnings call (Feb 24, 2026) · 10-K FY2025"
STRAVA = "Strava \"Quitter's Day\" research (reported annually)"
PFF = "Planet Fitness 10-K FY2025 · Membership FAQ (Dec 2026)"
LAF = "LA Fitness offer page (Dec 2026) · Crunch via NerdWallet (Oct 6, 2025)"
FTC = "FTC v. Fitness International (LA Fitness), C.D. Cal., filed Aug 20, 2025 · allegations; case pending"
NYAG = "New York Attorney General, May 30, 2025"
CTC = "8th Circuit, Custom Communications v. FTC (Jul 8, 2025) · California AB 2863 (eff. Jul 1, 2025)"
HFA = "Health & Fitness Association, Apr 9, 2026"
META = "Meta Q3 2026 results (Oct 21, 2026): revenue $64.60B ÷ 3.64B daily active people (our math)"

SRT = {
 1: "This is a gym membership card. In one famous study, people who bought this kind of card paid about $75 a month. And they went about 4 times.",
 2: "That's $17.27 for every visit. At the same gyms, a 10-visit pass would have cost them $10 a visit. They paid extra for the privilege of not going.",
 12: "Members on monthly contracts paid an average of $75.26 a month. They came in about 4.4 times a month. Divide one by the other, and each visit cost $17.27.",
 13: "The alternative was right there at the front desk. A 10-visit pass for $100. $10 a visit, with no monthly bill. For most of these members, the pass would have been cheaper.",
 16: "And it doesn't end at the sign-up. In the same study, people waited an average of 2.3 months between their last visit and cancelling. That's about $187 paid for nothing.",
 21: "Now look at the biggest gym chain in America. Planet Fitness ended 2025 with about 20.8 million members, and 2,896 clubs.",
 22: "Do the division, and that's roughly 7,200 members per club. Now picture the gym. Back in 2014, NPR's Planet Money reported a typical club could hold around 300 people at once.",
 23: "7,000 members. Room for 300. That math only works if most members aren't there. If everyone showed up on the same Monday, the doors wouldn't close.",
 24: "That's why the price is so low. The classic membership starts at $15 a month. It was $10 for 26 years, until 2024. Low price, huge membership, and a building sized for a fraction of it.",
 31: "And the model has a season. In its annual report, Planet Fitness says new joins are typically higher in January. Its finance chief said about 60% of joins have historically come in the first quarter.",
 41: "Now, the fees. Planet Fitness's standard annual fee is $49, and its own annual report says it bills that once a year, based on when you signed up.",
 42: "So the monthly price is not the whole price. $15 times 12 is $180. Add the $49, and the real yearly cost of the classic plan is $229.",
 43: "It's not only one chain. LA Fitness lists a $69 annual fee. Crunch says its maximum is $89. The fee shows up months after you join, on a date most people never wrote down.",
 44: "And here's the catch. Planet Fitness says you need to cancel at least 7 days before the annual fee date to avoid it. Miss that window by a week, and you've paid another year's fee for a gym you've already quit.",
 52: "In August 2025, the Federal Trade Commission sued LA Fitness, a chain with more than 600 locations and over 3.7 million members.",
 53: "The FTC says LA Fitness made cancelling hard on purpose. To cancel online, members needed a key tag number and the first 5 digits of their card. In person, they had to find one specific employee, often only during work hours.",
 55: "It's not the only one. In 2025, New York's attorney general got $600,000 from Equinox, over a cancellation process the state said was too complicated.",
 56: "There was supposed to be a national fix. The FTC wrote a click-to-cancel rule: if you can sign up online, you can cancel online. But in July 2025, a federal appeals court threw it out, days before it took effect.",
 63: "And the study found one more twist. People on monthly contracts, the ones who could cancel any month, were 17% more likely to still be enrolled after a year than people who paid for a year up front.",
 65: "And gyms are bigger than ever. A trade group counted 81 million American members of fitness facilities in 2025. That's a lot of cards, and a lot of good intentions on autopay.",
 71: "So here's the number to remember. $17.27.",
 72: "$17.27. That's what a workout cost the average member in that study, because they paid for the person they hoped to become, not the person they were. Your number might be lower. It might be a lot higher. You only know if you do the math.",
 82: "One: find your price per visit. Take what you paid last month, plus 1/12 of the annual fee, and divide it by how many times you actually went. Most gym apps show your check-ins.",
 83: "Two: compare it to the pay-as-you-go price. A day pass, a class pack, a 10-visit card. If those come out cheaper for how you really train, switch, at least until the habit sticks.",
 84: "Three: put the annual fee date in your calendar, with a reminder 10 days before. That's the moment to decide if the gym is still worth it.",
 91: "Next Sunday: the apps on your phone that cost nothing. Meta made about $17.75 for every daily user in just 3 months. So who's really paying? See you then.",
 92: "And if you missed it, last week's episode is the year-end money audit: 10 checks before December 31. It's right here.",
}

LOGO = {"brand": True, "dur": 2.6, "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]}
SCENES = [
 # ---------------- cold open ----------------
 {"ids": [1, 1], "k": ("THE GYM CARD", "A famous study"), "src": DM, "els": [
   art("member_card", 620, 540, 560, d=0.05, anim="drop"),
   C(75, "${:.0f}/mo", 1380, 420, 170, "ABOUT 4 VISITS A MONTH", at=0.4)]},
 {"ids": [2, 2], "k": ("PER VISIT", "Monthly members vs a 10-visit pass"), "src": DM, "els": [
   BARS((("MONTHLY PLAN", 17.27, "$17.27", "red"), ("10-VISIT PASS", 10, "$10", "dim")), 19, stagger=0.5),
   pill("Paid extra to NOT go", 1600, 300, at=0.8, d=0, style="cream", size=32)]},
 {"ids": [3, 3], "k": ("THE BUSINESS", "No-shows"), "els": [
   art("exit_door", 960, 520, 520, d=0.05, anim="pop"),
   text("They ARE the business.", 960, 900, at=0.6, d=0, size=56, font="xb")]},
 {"ids": [4, 4], "k": ("TODAY", "Peak sign-up month"), "els": [
   {"t": "cards", "items": [["01", "The $17\nworkout"], ["02", "7,000 members,\n300 spots"], ["03", "The fee after\nthe fee"], ["04", "The cancel\nmaze"]], "x": 960, "y": 500, "w": 330, "h": 300, "fs": 28, "at": 0, "d": 0.05, "stagger": 0.5}]},
 LOGO,
 # ---------------- the study ----------------
 {"ids": [11, 11], "k": ("THE STUDY", "3 US health clubs · every check-in"), "src": DM, "els": [
   art("magnifier", 760, 520, 440, d=0.05, anim="pop", txt="CHECK-INS"),
   pill("Thousands of members", 1360, 520, at=0.5, d=0, style="cream", size=36)]},
 {"ids": [12, 12], "k": ("MONTHLY CONTRACTS", "Average member"), "src": DM, "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "PER MONTH", "rows": [["Fee", "$75.26"], ["Visits", "4.36"], ["Cost per visit", "$17.27", "redval"]], "at": 0, "d": 0.05, "stagger": 0.7}]},
 {"ids": [13, 13], "k": ("THE CHEAPER OPTION", "At the front desk"), "src": DM, "els": [
   art("receipt", 640, 520, 460, d=0.05, anim="drop", rows=(("10 visits", "$100"), ("Monthly bill", "$0")), total=("PER VISIT", "$10"), title="10-VISIT PASS"),
   C(10, "${:.0f}", 1360, 430, 240, "PER VISIT · 10-VISIT PASS, $100", at=0.3)]},
 {"ids": [14, 14], "k": ("WHO YOU'RE BUYING FOR", "Sign-up day"), "els": [
   {"t": "days", "items": [["PLAN", "3× A WEEK"], ["REALITY", "1× A WEEK", "red"]], "x": 960, "y": 470, "w": 380, "h": 200, "at": 0, "d": 0.05, "stagger": 0.8, "fs": 32}]},
 {"ids": [15, 15], "k": ("OVERCONFIDENCE", "Members overestimate attendance"), "src": DM, "els": [
   art("brain", 960, 520, 480, d=0.05, anim="pop"),
   mono("THE FLAT FEE LOOKS LIKE A BARGAIN", 960, 900, at=0.5, d=0.2, size=24, color="red2")]},
 {"ids": [16, 16], "k": ("AFTER THE LAST VISIT", "Before cancelling"), "src": DM, "els": [
   C(2.31, "{:.1f} mo", 620, 430, 220, "AVERAGE LAG"),
   C(187, "${:.0f}", 1300, 430, 220, "PAID FOR NOTHING", at=0.5, color="red2")]},
 # ---------------- model ----------------
 {"ids": [21, 21], "k": ("PLANET FITNESS", "End of 2025"), "src": PF, "els": [
   C(20.8, "{:.1f}M", 620, 430, 220, "MEMBERS"),
   C(2896, "{:,.0f}", 1300, 430, 220, "CLUBS", at=0.6)]},
 {"ids": [22, 22], "k": ("ONE CLUB", "Members vs room"), "src": NPR, "els": [
   BARS((("MEMBERS PER CLUB", 7200, "~7,200", "red"), ("ROOM AT ONCE", 300, "~300", "dim")), 7600, stagger=0.7)]},
 {"ids": [23, 23], "k": ("THE MATH", "Only works if you stay home"), "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 16, "gap": 44, "x": 960, "y": 520, "hit": 4, "at": 0, "d": 0.05, "hit_at": 0.3, "fill_dur": 0.6},
   mono("~4 IN 100 MEMBERS FIT AT ONCE · OUR MATH", 960, 940, at=0.5, d=0.2, size=22, color="red2")]},
 {"ids": [24, 24], "k": ("CLASSIC MEMBERSHIP", "First increase in 26 years"), "src": PF + " · Fortune (May 10, 2024)", "els": [
   BARS((("1998–2024", 10, "$10", "dim"), ("SINCE 2024", 15, "$15", "red")), 17, stagger=0.6)]},
 {"ids": [25, 25], "k": ("NOT A SCAM", "A model"), "els": [
   {"t": "cards", "items": [["01", "Gym:\nlight users pay\nfor heavy users"], ["02", "Insurance:\nsame idea"], ["03", "Phone plan:\nsame idea"]], "x": 960, "y": 500, "w": 400, "h": 300, "fs": 28, "at": 0, "d": 0.05, "stagger": 0.5}]},
 # ---------------- January ----------------
 {"ids": [31, 31], "k": ("JOINS BY QUARTER", "Historically"), "src": PFQ, "els": [
   BARS((("Q1", 60, "~60%", "red"), ("Q2–Q4", 40, "~40%", "dim")), 70, stagger=0.5)]},
 {"ids": [32, 32], "k": ("PEAK MOTIVATION", "Right after the holidays"), "els": [
   art("calendar", 960, 520, 500, d=0.05, anim="drop", top="JANUARY", big="1")]},
 {"ids": [33, 33], "k": ("QUITTER'S DAY", "Second week of January"), "src": STRAVA, "els": [
   {"t": "days", "items": [["JAN 1", "START"], ["WEEK 2", "STALL", "red"], ["FEB", "?"]], "x": 960, "y": 470, "w": 320, "h": 180, "at": 0, "d": 0.05, "stagger": 0.5, "fs": 30}]},
 {"ids": [34, 34], "k": ("THE CARD KEEPS WORKING", "For the gym"), "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "AUTOPAY", "rows": [["February", "$15"], ["March", "$15"], ["April", "$15"], ["Visits", "0", "redval"]], "at": 0, "d": 0.05, "stagger": 0.5},
   mono("EXAMPLE PRICES", 1700, 1020, at=0, d=0.2, size=18)]},
 # ---------------- annual fee ----------------
 {"ids": [41, 41], "k": ("THE ANNUAL FEE", "Billed once a year"), "src": PFF, "els": [
   art("receipt", 640, 520, 460, d=0.05, anim="drop", rows=(("Classic", "$15/mo"), ("Annual fee", "$49")), total=("BILLED", "1×/YR"), title="PLANET FITNESS"),
   C(49, "${:.0f}", 1360, 430, 240, "STANDARD ANNUAL FEE", at=0.3)]},
 {"ids": [42, 42], "k": ("THE REAL PRICE", "Classic plan, one year"), "src": PFF + " · our math", "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "PER YEAR", "rows": [["$15 × 12", "$180"], ["Annual fee", "+$49"], ["Real cost", "$229", "redval"]], "at": 0, "d": 0.05, "stagger": 0.7}]},
 {"ids": [43, 43], "k": ("OTHER CHAINS", "Annual fees"), "src": LAF, "els": [
   BARS((("PLANET FITNESS", 49, "$49", "dim"), ("LA FITNESS", 69, "$69", "dim"), ("CRUNCH (MAX)", 89, "$89", "red")), 100, stagger=0.45)]},
 {"ids": [44, 44], "k": ("THE CATCH", "Cancel 7+ days before the fee date"), "src": PFF, "els": [
   {"t": "days", "items": [["DAY −7", "CANCEL BY"], ["FEE DATE", "$49", "red"]], "x": 960, "y": 470, "w": 380, "h": 200, "at": 0, "d": 0.05, "stagger": 0.7, "fs": 34}]},
 # ---------------- cancellation ----------------
 {"ids": [51, 51], "k": ("CANCELLING", "2 minutes in, a letter out"), "els": [
   art("maze", 960, 520, 520, d=0.05, anim="pop")]},
 {"ids": [52, 52], "k": ("FTC v. LA FITNESS", "Filed Aug 20, 2025"), "src": FTC, "els": [
   C(3.7, "{:.1f}M+", 620, 430, 220, "MEMBERS"),
   C(600, "{:.0f}+", 1300, 430, 220, "LOCATIONS", at=0.5)]},
 {"ids": [53, 53], "k": ("THE FTC ALLEGES", "To cancel"), "src": FTC, "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "ONLINE / IN PERSON", "items": [["x", "Key tag number"], ["x", "First 5 card digits"], ["x", "One specific employee"]], "at": 0, "d": 0.05, "stagger": 0.6}]},
 {"ids": [54, 54], "k": ("NOT ACCEPTED", "Per the complaint"), "src": FTC, "els": [
   {"t": "stamp", "txt": "PHONE · EMAIL: NO", "x": 960, "y": 460, "size": 96, "rot": -5, "at": 0, "d": 0},
   pill("Case pending · no ruling, no settlement", 960, 800, at=0.6, d=0, style="cream", size=34)]},
 {"ids": [55, 55], "k": ("EQUINOX", "New York, 2025"), "src": NYAG, "els": [
   C(600000, "${:,.0f}", 960, 430, 220, "PAID OVER A HARD-TO-CANCEL PROCESS")]},
 {"ids": [56, 56], "k": ("CLICK TO CANCEL", "The national rule"), "src": CTC, "els": [
   art("cancel_button", 700, 520, 440, d=0.05, anim="pop"),
   {"t": "stamp", "txt": "VACATED", "x": 1340, "y": 520, "size": 110, "rot": -8, "at": 0.7, "d": 0}]},
 {"ids": [57, 57], "k": ("DEPENDS WHERE YOU LIVE", "State rules"), "src": CTC + " · PF FAQ", "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "CANCEL ONLINE?", "rows": [["California", "Same way you joined"], ["Planet Fitness", "Member portal"], ["Federal rule", "None", "redval"]], "at": 0, "d": 0.05, "stagger": 0.6}]},
 # ---------------- psychology ----------------
 {"ids": [61, 61], "k": ("WHAT YOU'RE BUYING", "Two things"), "els": [
   {"t": "cards", "items": [["1", "A place to\nwork out"], ["2", "The feeling of\nbeing someone\nwho does"]], "x": 960, "y": 500, "w": 460, "h": 320, "fs": 30, "at": 0, "d": 0.05, "stagger": 0.7}]},
 {"ids": [62, 62], "k": ("PAYING NOT TO GO", "The economists' name"), "src": DM, "els": [
   {"t": "title", "txt": "Paying not to go", "y": 460, "size": 96, "at": 0.3, "d": 0, "sub": "to the gym", "sub_t": 0.8}]},
 {"ids": [63, 63], "k": ("STILL ENROLLED AFTER A YEAR", "Monthly vs annual"), "src": DM, "els": [
   C(17, "+{:.0f}%", 960, 430, 260, "MONTHLY MEMBERS VS ANNUAL")]},
 {"ids": [64, 64], "k": ("THE EASIEST CHARGE", "To forget"), "els": [
   art("phone", 960, 520, 460, d=0.05, anim="pop", screen="$15", sub="AUTOPAY")]},
 {"ids": [65, 65], "k": ("US GYM MEMBERS", "2025"), "src": HFA, "els": [
   C(81, "{:.0f}M", 960, 430, 280, "MEMBERS OF FITNESS FACILITIES")]},
 # ---------------- one number ----------------
 {"ids": [71, 72], "k": ("THE ONE NUMBER", "Cost per visit, monthly members"), "src": DM, "els": [
   C(17.27, "${:.2f}", 960, 420, 320, "PAID FOR WHO THEY HOPED TO BECOME", at=0.1)]},
 # ---------------- what to do ----------------
 {"ids": [81, 81], "k": ("WHAT TO DO", "5 moves"), "els": [
   art("checklist", 960, 520, 520, d=0.05, anim="pop", rows=("PRICE PER VISIT", "FEE DATE", "CANCEL RULES"), title="YOUR GYM")]},
 {"ids": [82, 82], "k": ("MOVE 1 OF 5", "Price per visit"), "els": [
   {"t": "rows", "x": 520, "y": 260, "w": 880, "title": "EXAMPLE", "rows": [["Last month + 1/12 fee", "$19.08"], ["Visits", "3"], ["Per visit", "$6.36", "redval"]], "at": 0, "d": 0.05, "stagger": 0.6},
   mono("EXAMPLE PRICES · $15 + $49/12", 1700, 1020, at=0, d=0.2, size=18)]},
 {"ids": [83, 83], "k": ("MOVE 2 OF 5", "Pay as you go"), "els": [
   art("checklist", 960, 520, 500, d=0.05, anim="pop", rows=("DAY PASS", "CLASS PACK", "10-VISIT CARD"), title="COMPARE")]},
 {"ids": [84, 84], "k": ("MOVE 3 OF 5", "Calendar"), "els": [
   art("calendar", 960, 520, 480, d=0.05, anim="drop", top="FEE DATE −10", big="!")]},
 {"ids": [85, 85], "k": ("MOVE 4 OF 5", "Cancel by the contract"), "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "CANCELLING", "items": [["v", "The way the contract says"], ["v", "Written confirmation"], ["v", "Watch 2 statements"], ["v", "Dispute late charges"]], "at": 0, "d": 0.05, "stagger": 0.5}]},
 {"ids": [86, 86], "k": ("MOVE 5 OF 5", "Before you sign"), "els": [
   {"t": "check", "x": 560, "y": 260, "w": 800, "title": "ASK", "items": [["v", "Annual fee? When?"], ["v", "How do I cancel?"], ["v", "A pass to try first?"]], "at": 0, "d": 0.05, "stagger": 0.6}]},
 # ---------------- next ----------------
 {"ids": [91, 91], "k": ("NEXT SUNDAY", "Episode 10"), "src": META, "els": [
   {"t": "title", "txt": "How free apps", "y": 360, "size": 92, "at": 0, "d": 0, "sub": "make money from you", "sub_t": 0.5},
   C(17.75, "${:.2f}", 960, 760, 160, "META · PER DAILY USER · 3 MONTHS", at=0.4)]},
 {"ids": [92, 92], "els": [{"t": "logo", "x": 640, "y": 540, "r": 140, "tag": "The price tag never tells the whole story.", "at": 0, "d": 0.1}]},
]

END = {"hold": 14, "els": [
  {"t": "logo", "x": 190, "y": 250, "r": 80, "at": 0, "d": 0.1},
  mono("WATCH NEXT", 110, 760, at=0, d=0.5, color="red2", size=22, anchor="lm"),
  text("The year-end\nmoney audit", 110, 800, at=0, d=0.6, size=46, font="xb", anchor="la", align="left"),
  {"t": "box", "x0": 1040, "y0": 180, "x1": 1820, "y1": 620, "at": 0, "d": 0.3},
  {"t": "box", "x0": 1040, "y0": 680, "x1": 1820, "y1": 960, "at": 0, "d": 0.4},
]}
