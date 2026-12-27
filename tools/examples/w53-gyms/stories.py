"""Week of Mon Dec 28, 2026 - Sun Jan 3, 2027 (W53), "Gyms: paying not to go" (Episode 9 week). Built by the Sun Dec 27 run.
Mon keeps W52 Day 7's TikTok promise ("Part 2 tomorrow: gym members paid $17 a visit. Here's why gyms love that").
🇵🇭 Wed: Anytime Fitness PH (avg ₱2,500/month, 6/12/18-month terms). 🇵🇭 Sat: Fitness First PH (1 full month's notice).
Sun = Episode 9 day; its TikTok points to the Episode 10 week (free apps, Meta $17.72 per person).
7 stories x (IG Reel hook A, IG trial hook B, TikTok hook C, YouTube Short hook D). Hook E is a spare. Sources: sources.md."""
import os
D = os.path.dirname(os.path.abspath(__file__))
WK = "w53"; SERIES = "PAYING NOT TO GO"
def A(f, s=0.6, x=0.5, y=0.5, delay=None, **kw):
    d = dict(f=f, s=s, x=x, y=y)
    if kw: d["args"] = kw
    if delay is not None: d["delay"] = delay
    return d
def H(bg, head, hl, art, sub, say): return dict(bg=bg, head=head, hl=hl, hsize=128, art=art, sub=sub, dur=5, say=say)
def B(bg, head, hl, art, sub, say, dur=6): return dict(bg=bg, head=head, hl=hl, art=art, sub=sub, dur=dur, say=say)
def END(ig, tt, yt, src, say_ig, say_tt, say_yt):
    return dict(bg="ink", cta=True, end=ig, tt_end=tt, yt_end=yt, src=src, say=say_ig, tt_say=say_tt, yt_say=say_yt)
YT_END = "How gyms profit from no-shows: full episode Sunday."
YT_SAY = "How gyms profit from members who never show up: the full episode drops Sunday."
DM = "DellaVigna & Malmendier, American Economic Review (2006)"
PF = "Planet Fitness 10-K, fiscal 2025"
NPR = "NPR Planet Money (Dec 30, 2014)"
AF = "Anytime Fitness Philippines FAQ (Dec 2026)"
FF = "Fitness First Philippines membership page (Dec 2026)"
FTC = "FTC v. LA Fitness, filed Aug 20, 2025 · allegations; case pending"
STR = "Strava x Runna via Endurance Business (Dec 18, 2026)"
NY = "New York Attorney General (May 30, 2025)"
S = []

# 1. Mon Dec 28 - $17.27 a workout (keeps the W52 TikTok promise)
S.append(dict(n=1, date="2026-12-28", slug="gym-17-dollars-a-visit", file="Gym Members Paid 17 Dollars for Every Workout - The Pass Was 10",
 hooks=[("ego", "You paid $17 for a skipped workout.", "You paid seventeen dollars for a workout you skipped."),
        ("surprise", "$75 a month. 4 visits.", "Seventy-five dollars a month. Four visits."),
        ("outrage", "The $10 pass was right there.", "The ten-dollar pass was right there. They paid more."),
        ("desire", "Your gym's real price, in 10 seconds.", "Here's your gym's real price, in ten seconds."),
        ("fear", "Your gym is counting on you skipping.", "Your gym is counting on you skipping.")],
 A=H("cream", "You paid $17 for a SKIPPED workout.", ["SKIPPED"], [A("member_card", 0.62)], DM + ": $17.27 per visit.", "You paid seventeen dollars for a workout you skipped."),
 B=H("ink", "$75 a month. 4 VISITS.", ["VISITS."], [A("receipt", 0.62, rows=(("Fee/month", "$75.26"), ("Visits", "4.36")), total=("PER VISIT", "$17.27"), title="GYM STUDY")], DM + ".", "Seventy-five dollars a month. Four visits."),
 C=H("yellow", "The $10 pass was right THERE.", ["THERE."], [A("bars2", 0.6, a="$17.27", b="$10", la="MONTHLY", lb="10-VISIT PASS", ha=1.0, hb=0.58)], DM + ".", "The ten-dollar pass was right there. They paid more."),
 D=H("red", "Your gym's REAL price, in 10 seconds.", ["REAL"], [A("phone", 0.6, screen="$ ÷ VISITS", sub="YOUR NUMBER")], "The Cost Nerd method.", "Here's your gym's real price, in ten seconds."),
 body=[B("ink", "3 US gyms. Every single CHECK-IN.", ["CHECK-IN."], [A("magnifier", 0.6, txt="VISITS")], DM + ".", "Two economists tracked three American gyms, and every single check-in."),
       B("cream", "$75.26 a month. 4.36 visits.", ["4.36"], [A("receipt", 0.62, rows=(("Fee/month", "$75.26"), ("Visits", "4.36")), total=("PER VISIT", "$17.27"), title="GYM STUDY")], DM + ": monthly members.", "They paid about seventy-five dollars a month and went about four times. Seventeen twenty-seven a visit."),
       B("yellow", "A 10-visit pass: $10 a VISIT.", ["$10"], [A("bars2", 0.6, a="$17.27", b="$10", la="MONTHLY", lb="10-VISIT PASS", ha=1.0, hb=0.58)], DM + ": $100 for 10 visits.", "A ten-visit pass at the same gyms worked out to ten dollars a visit."),
       B("red", "Then they waited 2.3 MONTHS to cancel.", ["MONTHS"], [A("money_stack", 0.6, label="$187")], DM + ": last visit to cancel, 2.31 months.", "After their last visit, they waited over two months to cancel. About a hundred eighty-seven dollars."),
       B("ink", "Twist: they paid for who they PLANNED to be.", ["PLANNED"], [A("brain", 0.6)], DM + ": overconfidence about attendance.", "The twist: they weren't paying for the gym. They paid for who they planned to become."),
       B("cream", "Fee ÷ visits. Do it TONIGHT.", ["TONIGHT."], [A("phone", 0.6, screen="$ ÷ VISITS", sub="YOUR NUMBER")], "If a day pass or class pack is cheaper, switch.", "The fix: divide last month's fee by your visits. If a day pass is cheaper, switch."),
       END("Save this + send it to the gym buddy who skipped all December.", "Part 2 tomorrow: Planet Fitness has ~7,200 members per club. Room for about 300.", YT_END,
           "Source: DellaVigna & Malmendier, AER (2006)", "Save this, and send it to the gym buddy who skipped December.", "Part two tomorrow: Planet Fitness has about seventy-two hundred members per club. Room for about three hundred.", YT_SAY)],
 ig="You paid $17 for a workout you skipped 🏋️\n\nIn a famous study of three US gyms, members on monthly contracts paid about $75 a month and went about 4 times. That's $17.27 per visit.\n\nAt the same gyms, a 10-visit pass cost $100: $10 a visit, no monthly bill. For most of those members, the pass would have been cheaper.\n\nAnd after their last visit, they waited about 2.3 months to cancel. Roughly $187, for nothing.\n\nThe economists' explanation: on sign-up day, you buy for the person you plan to become, not the person you are.\n\nThe fix: divide last month's fee by your visits. If a day pass or class pack comes out cheaper, switch until the habit sticks.\n\nWhat's your number per visit: under $5, $5–$15, or over $15? 👇 Send this to the gym buddy who skipped all December.\n\nSource: DellaVigna & Malmendier, \"Paying Not to Go to the Gym\", American Economic Review (2006).\n\n#gym #gymmembership #moneytips #personalfinance #thecostnerd",
 tt="Gym cost per visit: $17.27 in a famous study vs $10 with a pass 🏋️ Yours: under $5, $5–15 or $15+? 👇 #gym #gymtok #moneytok #newyear",
 yt=("Gym Members Paid $17.27 a Workout", "You Paid $17 for a Workout You Skipped", "$75 a Month, 4 Visits")))

# 2. Tue Dec 29 - Planet Fitness: ~7,200 members per club, room for ~300
S.append(dict(n=2, date="2026-12-29", slug="planet-fitness-7200-members-300-room", file="Planet Fitness Has 7200 Members per Club and Room for About 300",
 hooks=[("surprise", "7,200 members. Room for 300.", "Seventy-two hundred members. Room for three hundred."),
        ("ego", "Planet Fitness is betting you won't come.", "Planet Fitness is betting you won't come."),
        ("fear", "If everyone showed up, nobody gets in.", "If every member showed up, nobody would get in."),
        ("desire", "Why Planet Fitness can be this cheap.", "Here's why Planet Fitness can be this cheap."),
        ("urgency", "60% of sign-ups happen right about now.", "Sixty percent of sign-ups happen right about now.")],
 A=H("cream", "7,200 members. Room for 300.", ["300."], [A("bars2", 0.6, a="7,200", b="~300", la="MEMBERS/CLUB", lb="ROOM AT ONCE", ha=1.0, hb=0.08)], PF + " (our math) · " + NPR + ".", "Seventy-two hundred members. Room for three hundred."),
 B=H("ink", "Planet Fitness is betting you WON'T come.", ["WON'T"], [A("exit_door", 0.6)], PF + ".", "Planet Fitness is betting you won't come."),
 C=H("yellow", "If everyone showed up, NOBODY gets in.", ["NOBODY"], [A("exit_door", 0.6)], NPR + ": ~300 at once.", "If every member showed up, nobody would get in."),
 D=H("red", "Why Planet Fitness can be this CHEAP.", ["CHEAP."], [A("price_tag", 0.6, txt="$15")], PF + ": Classic from $15/month.", "Here's why Planet Fitness can be this cheap."),
 body=[B("ink", "Planet Fitness: 20.8 MILLION members.", ["MILLION"], [A("member_card", 0.6)], PF + ": ~20.8M members, end of 2025.", "Planet Fitness ended twenty twenty-five with about twenty point eight million members."),
       B("cream", "2,896 clubs. ~7,200 EACH.", ["EACH."], [A("checklist", 0.62, rows=("20.8M MEMBERS", "2,896 CLUBS", "≈ 7,200 EACH"), title="OUR MATH")], PF + " · our math.", "Across two thousand eight hundred ninety-six clubs. That's about seventy-two hundred members per club."),
       B("yellow", "Room at once: about 300.", ["300."], [A("exit_door", 0.6)], NPR + ": a typical club then held ~300 at once.", "NPR once reported a typical club holds around three hundred people at once."),
       B("red", "$15 a month WORKS because you stay home.", ["WORKS"], [A("price_tag", 0.6, txt="$15")], PF + ": Classic was $10 for 26 years, $15 since 2024.", "That's how fifteen dollars a month works. The members who stay home pay for the ones who go."),
       B("ink", "Twist: not a scam. INSURANCE math.", ["INSURANCE"], [A("stamp", 0.6, txt="NO SCAM", color="red")], "Light users pay for heavy users.", "The twist: it's not a scam. It's insurance math. Light users pay for heavy users."),
       B("cream", "Going < once a week? Pay PER VISIT.", ["PER", "VISIT."], [A("checklist", 0.62, rows=("DAY PASS", "CLASS PACK", "10-VISIT CARD"), title="COMPARE")], "Compare your gym's own pass prices.", "The fix: going less than once a week? Price a day pass or class pack."),
       END("Save this + send it to the friend who joins every January.", "Part 2 tomorrow: 🇵🇭 a 12-month gym contract = ₱30,000. Read the exit clause.", YT_END,
           "Sources: Planet Fitness 10-K FY2025 · NPR (2014)", "Save this, and send it to the friend who joins every January.", "Part two tomorrow: in the Philippines, a twelve-month gym contract can mean thirty thousand pesos. Read the exit clause.", YT_SAY)],
 ig="Planet Fitness: ~7,200 members per club. Room for about 300 💪\n\nPlanet Fitness ended 2025 with about 20.8 million members across 2,896 clubs. That's roughly 7,200 members per club (our math).\n\nBack in 2014, NPR's Planet Money reported a typical club could hold around 300 people at once.\n\nThat's how $15 a month works: the members who rarely go pay for the ones who do. It's not a scam, it's insurance math. The Classic plan was $10 for 26 years before going to $15 in 2024.\n\nThe fix: if you go less than once a week, price your gym's day pass or class pack. It may come out cheaper.\n\nWhich are you: heavy user, light user, or 'I'll go next week'? 👇 Send this to the friend who joins every January.\n\nSources: Planet Fitness 10-K (fiscal 2025); NPR Planet Money (Dec 30, 2014); Fortune (May 10, 2024).\n\n#planetfitness #gym #moneytips #newyearsresolution #thecostnerd",
 tt="How Planet Fitness makes money: ~7,200 members per club, room for ~300 💪 Heavy user or light user? 👇 #planetfitness #gymtok #moneytok #businessmodel",
 yt=("Planet Fitness: 7,200 Members, Room for 300", "Why Planet Fitness Is So Cheap", "Your Gym Is Betting You Won't Come")))

# 3. 🇵🇭 Wed Dec 30 - Anytime Fitness PH: ~₱2,500/month, 6/12/18-month terms, exit fees in the agreement
S.append(dict(n=3, date="2026-12-30", slug="ph-anytime-fitness-30000-lock-in", file="A 12-Month Gym Contract in the Philippines Can Mean 30000 Pesos - Read the Exit Clause", ph=True,
 hooks=[("fear", "₱30,000 before you can quit.", "Thirty thousand pesos, before you're allowed to quit."),
        ("surprise", "Your gym contract has an exit fee.", "Your gym contract may have an exit fee. Nabasa mo ba?"),
        ("urgency", "Signing up this January? Read this first.", "Signing up this January? Read this first."),
        ("desire", "A gym in 2027, minus the trap.", "A gym in twenty twenty-seven, minus the trap."),
        ("ego", "Smart members read one clause first.", "Smart members read one clause before signing.")],
 A=H("cream", "₱30,000 before you can QUIT.", ["QUIT."], [A("scroll_paper", 0.6, title="12 MONTHS")], AF + ": avg ₱2,500/month × 12 (example).", "Thirty thousand pesos, before you're allowed to quit."),
 B=H("ink", "Your gym contract has an EXIT FEE.", ["EXIT", "FEE."], [A("scroll_paper", 0.6, title="AGREEMENT")], AF + ": termination fees are in your agreement.", "Your gym contract may have an exit fee. Nabasa mo ba?"),
 C=H("yellow", "Signing up this January? Read THIS.", ["THIS."], [A("calendar", 0.6, top="JANUARY", big="1")], AF + ".", "Signing up this January? Read this first."),
 D=H("red", "A gym in 2027, minus the TRAP.", ["TRAP."], [A("member_card", 0.6)], AF + ".", "A gym in twenty twenty-seven, minus the trap."),
 body=[B("ink", "Anytime Fitness PH: ~₱2,500 a month.", ["₱2,500"], [A("member_card", 0.6)], AF + ": average monthly cost; each club sets its own.", "Anytime Fitness says its average membership in the Philippines is about twenty-five hundred pesos a month."),
       B("cream", "6, 12 or 18-month TERMS.", ["TERMS."], [A("calendar", 0.6, top="MINIMUM TERM", big="12")], AF + ": options vary by club.", "Terms run six, twelve or eighteen months. Twelve months is thirty thousand pesos."),
       B("yellow", "Leave early? Fee is in YOUR agreement.", ["YOUR"], [A("scroll_paper", 0.6, title="AGREEMENT")], AF + ": cost to cancel + termination fees.", "Want out early? The exit fee is in your own agreement. Each club sets it."),
       B("red", "Auto-renew? Only if you OPTED IN.", ["OPTED", "IN."], [A("checklist", 0.62, rows=("AUTO-RENEW: OPT-IN", "LATE FEE: POSSIBLE", "LOST KEY: FEE"), title="ASK FIRST")], AF + ".", "Auto-renewal only applies if you opted in. Late payments can cost extra."),
       B("ink", "Twist: unclear terms favor YOU.", ["YOU."], [A("gavel", 0.6)], "Civil Code Art. 1377 (via Respicio & Co.).", "The twist: under the Civil Code, unclear contract terms are read against the side that wrote them. Usually, the gym."),
       B("cream", "Get the exit fee in WRITING.", ["WRITING."], [A("phone", 0.6, screen="DTI", sub="COMPLAINT")], "Charged after cancelling? Dispute it, then DTI.", "The fix: get the exit fee in writing before you sign. Billed after cancelling? Go to DTI."),
       END("Save this + send it to the barkada signing up this January.", "Part 2 tomorrow: the FTC says one gym needed a key tag + card digits to cancel.", YT_END,
           "Sources: Anytime Fitness PH FAQ · Civil Code Art. 1377", "Save this, and send it to the barkada signing up this January.", "Part two tomorrow: the FTC says one gym chain wanted a key tag and card digits just to cancel.", YT_SAY)],
 ig="₱30,000 before you're allowed to quit? 🇵🇭\n\nAnytime Fitness says its average membership in the Philippines is about ₱2,500 a month, and many clubs offer 6, 12 or 18-month terms. Twelve months at that average is ₱30,000 (example; each club sets its own price).\n\nLeaving early? The cost to cancel and any termination fee are in your own membership agreement. Auto-renewal applies only if you opted in. Late payments and lost key fobs can cost extra.\n\nThe twist: under the Civil Code (Art. 1377), unclear contract terms are read against the side that wrote them. Usually, the gym.\n\nThe fix: before you sign, ask for the exit fee in writing. Charged after you cancelled? Dispute it with your bank, then file with DTI.\n\nAno ang pipiliin mo: 12-month contract, monthly, o day pass? 👇 Send this to the barkada signing up this January.\n\nSources: Anytime Fitness Philippines FAQ (Dec 2026); Civil Code Art. 1377 via Respicio & Co. General information, not legal advice.\n\n#gymph #anytimefitness #perapinoy #moneytips #thecostnerd",
 tt="Gym contract Philippines: ₱2,500/month × 12 = ₱30,000. Basahin ang exit clause 🇵🇭 12-month, monthly o day pass? 👇 #gymph #perapinoy #moneytok #newyear",
 yt=("A 12-Month Gym Contract Can Cost ₱30,000", "Your Gym Contract Has an Exit Fee", "Read This Before You Join a Gym")))

# 4. Thu Dec 31 - FTC v. LA Fitness: key tag + first 5 card digits
S.append(dict(n=4, date="2026-12-31", slug="la-fitness-ftc-cancel-key-tag", file="The FTC Says LA Fitness Wanted a Key Tag and Card Digits Just to Cancel",
 hooks=[("outrage", "To cancel: key tag + card digits.", "To cancel, the FTC says you needed a key tag and card digits."),
        ("surprise", "Cancel in person? Find ONE employee.", "Cancel in person? Find one specific employee."),
        ("fear", "Your gym can make quitting hard.", "Your gym can make quitting very hard."),
        ("urgency", "Quitting your gym in January? Watch this.", "Quitting your gym in January? Watch this first."),
        ("ego", "Think you can just call and cancel?", "Think you can just call and cancel?")],
 A=H("yellow", "Cancel? Key tag + card DIGITS.", ["DIGITS."], [A("maze", 0.6)], FTC + ".", "To cancel, the FTC says you needed a key tag and card digits."),
 B=H("ink", "Cancel in person? Find ONE employee.", ["ONE"], [A("exit_door", 0.6)], FTC + ".", "Cancel in person? Find one specific employee."),
 C=H("cream", "Your gym can make quitting HARD.", ["HARD."], [A("maze", 0.6)], FTC + ".", "Your gym can make quitting very hard."),
 D=H("red", "Quitting in January? Watch this FIRST.", ["FIRST."], [A("cancel_button", 0.6)], FTC + ".", "Quitting your gym in January? Watch this first."),
 body=[B("ink", "FTC vs LA Fitness. 3.7M+ MEMBERS.", ["MEMBERS."], [A("gavel", 0.6)], FTC + ": 600+ locations.", "In August twenty twenty-five, the FTC sued LA Fitness. Over three point seven million members."),
       B("cream", "Online: key tag + first 5 card DIGITS.", ["DIGITS."], [A("checklist", 0.62, rows=("KEY TAG NUMBER", "FIRST 5 CARD DIGITS", "THEN MAYBE OUT"), title="TO CANCEL ONLINE")], FTC + ".", "The FTC says cancelling online took your key tag number and the first five digits of your card."),
       B("yellow", "In person: ONE specific employee.", ["ONE"], [A("exit_door", 0.6)], FTC + ".", "In person, one specific employee, often only during work hours."),
       B("red", "Phone? Email? NOT accepted.", ["NOT"], [A("stamp", 0.6, txt="NOT ACCEPTED")], FTC + ".", "Phone calls and emails? Not accepted, says the complaint."),
       B("ink", "Twist: LA Fitness is FIGHTING it.", ["FIGHTING"], [A("stamp", 0.6, txt="NO RULING YET", color="red")], FTC + ": amended complaint Jan 2026.", "The twist: LA Fitness is fighting it. No ruling yet; these are the FTC's claims."),
       B("cream", "Find your cancel rules BEFORE you need them.", ["BEFORE"], [A("checklist", 0.62, rows=("HOW TO CANCEL", "NOTICE NEEDED", "WRITTEN PROOF"), title="YOUR GYM")], "Cancel the way your contract says; keep proof.", "The fix: find your cancel rules now. Cancel the way the contract says, and keep proof."),
       END("Save this + send it to the friend whose gym still bills them.", "Part 2 tomorrow: Strava says your new habit stalls on Jan 12.", YT_END,
           "Source: FTC (Aug 20, 2025) · allegations; case pending", "Save this, and send it to the friend whose gym still bills them.", "Part two tomorrow: Strava says new habits stall on January twelfth. Gyms know it.", YT_SAY)],
 ig="To cancel, the FTC says you needed a key tag and card digits 🔑\n\nIn August 2025, the FTC sued LA Fitness (600+ locations, 3.7M+ members). According to the FTC:\n• Cancelling online took your key tag number and the first 5 digits of your card\n• In person, you had to find one specific employee, often only during work hours\n• Phone calls and emails weren't accepted\n\nLA Fitness is contesting the case and there's no ruling yet. These are the FTC's allegations.\n\nThe fix: look up your gym's cancel rules before you need them. Cancel exactly the way your contract says, and keep the written confirmation.\n\nHow does your gym let you cancel: online, in person, or by letter? 👇 Send this to the friend whose gym still bills them.\n\nSource: FTC press release and complaint, FTC v. Fitness International (Aug 20, 2025; amended Jan 2026). Allegations; case pending.\n\n#lafitness #gym #ftc #consumerrights #thecostnerd",
 tt="How to cancel a gym: the FTC says LA Fitness wanted a key tag + card digits 🔑 Online, in person or letter? 👇 #lafitness #gymtok #moneytok #ftc",
 yt=("The FTC Says This Gym Made Cancelling Hard", "Cancel Your Gym? Key Tag + Card Digits", "Think You Can Just Call to Cancel?")))

# 5. Fri Jan 1 - Strava Quitter's Day (Tue Jan 12, 2027) + ~60% of PF joins in Q1
S.append(dict(n=5, date="2027-01-01", slug="strava-quitters-day-jan-12", file="Strava Says New Habits Stall on January 12 - Your Gym Already Knows",
 hooks=[("urgency", "Your new habit stalls January 12.", "Strava says your new habit stalls on January twelfth."),
        ("surprise", "60% of gym sign-ups: right now.", "Sixty percent of Planet Fitness sign-ups come in this quarter."),
        ("fear", "Day 12: the card keeps billing.", "On day twelve, you stop. The card doesn't."),
        ("desire", "Make it past January 12.", "Here's how to make it past January twelfth."),
        ("ego", "Your gym knows when you'll quit.", "Your gym already knows when you'll quit.")],
 A=H("cream", "Your new habit stalls JANUARY 12.", ["JANUARY", "12."], [A("calendar", 0.62, top="QUITTER'S DAY", big="12")], STR + ": Tue Jan 12, 2027.", "Strava says your new habit stalls on January twelfth."),
 B=H("ink", "60% of gym sign-ups: RIGHT NOW.", ["RIGHT", "NOW."], [A("bars2", 0.6, a="~60%", b="~40%", la="JAN–MAR", lb="REST OF YEAR", ha=1.0, hb=0.67)], "Planet Fitness Q4 2025 earnings call (Feb 24, 2026).", "Sixty percent of Planet Fitness sign-ups come in this quarter."),
 C=H("yellow", "Day 12: the card keeps BILLING.", ["BILLING."], [A("receipt", 0.62, rows=(("February", "$15"), ("March", "$15")), total=("VISITS", "0"), title="AUTOPAY")], "Example prices.", "On day twelve, you stop. The card doesn't."),
 D=H("red", "Make it past JANUARY 12.", ["JANUARY", "12."], [A("calendar", 0.62, top="QUITTER'S DAY", big="12")], STR + ".", "Here's how to make it past January twelfth."),
 body=[B("ink", "January: the gym's BIGGEST season.", ["BIGGEST"], [A("bars2", 0.6, a="~60%", b="~40%", la="JAN–MAR", lb="REST OF YEAR", ha=1.0, hb=0.67)], "Planet Fitness: ~60% of joins historically in Q1 (call, Feb 24, 2026).", "This is the gym's big season. About sixty percent of Planet Fitness joins have come in the first quarter."),
       B("cream", "Strava: Jan 12 is QUITTER'S DAY.", ["QUITTER'S"], [A("calendar", 0.6, top="JANUARY", big="12")], STR + ": when workout uploads first slip.", "Strava looked at when people's workouts first slip. This year, it's Tuesday, January twelfth."),
       B("yellow", "Motivation stops. Billing DOESN'T.", ["DOESN'T."], [A("receipt", 0.62, rows=(("February", "$15"), ("March", "$15")), total=("VISITS", "0"), title="AUTOPAY")], "Example prices.", "Motivation stalls. The membership doesn't. February, March, April."),
       B("red", "A clear goal: 15% more likely to STAY.", ["STAY."], [A("stamp", 0.6, txt="+15%", color="ink")], STR + ".", "Strava found people with a clear goal were fifteen percent more likely to stay committed."),
       B("ink", "Twist: lifters are 11% likelier to KEEP GOING.", ["KEEP", "GOING."], [A("stamp", 0.6, txt="+11%", color="red")], STR + ": strength-session uploaders.", "The twist: people logging strength workouts were eleven percent likelier to keep going."),
       B("cream", "One goal + a Jan 12 CHECK-IN.", ["CHECK-IN."], [A("calendar", 0.6, top="CHECK-IN", big="12")], "Still going? Keep it. Not? Cancel before February bills.", "The fix: pick one clear goal, and put January twelfth in your calendar. Not going? Cancel before February bills."),
       END("Save this + send it to your New Year's gym buddy.", "Part 2 tomorrow: 🇵🇭 quitting Fitness First takes a full month's notice.", YT_END,
           "Sources: Strava x Runna (Dec 2026) · Planet Fitness (Feb 2026)", "Save this, and send it to your New Year's gym buddy.", "Part two tomorrow: in the Philippines, quitting Fitness First takes a full month's notice.", YT_SAY)],
 ig="Strava says your new habit stalls on January 12 📅\n\nToday starts the gym's biggest season: Planet Fitness says about 60% of its joins have historically come in the first quarter.\n\nStrava and Runna looked at when people's workout uploads first slip. Their \"Quitter's Day\" for 2027: Tuesday, January 12.\n\nMotivation stalls. The membership keeps billing: February, March, April.\n\nWhat helps (Strava's data): people with a clear goal were 15% more likely to stay committed, and people logging strength workouts were 11% more likely to keep going.\n\nThe fix: pick one clear goal and put Jan 12 in your calendar. Still going? Great. Not? Cancel before February bills.\n\nWhat's your 2027 goal: a race, a lift number, or just showing up? 👇 Send this to your New Year's gym buddy.\n\nSources: Strava x Runna via Endurance Business (Dec 18, 2026); Planet Fitness Q4 2025 earnings call (Feb 24, 2026).\n\n#newyearsresolution #quittersday #gym #moneytips #thecostnerd",
 tt="Quitter's Day 2027 is Jan 12 (Strava) and 60% of gym sign-ups happen now 📅 Race, lift or just show up? 👇 #quittersday #gymtok #newyear #moneytok",
 yt=("Your New Habit Stalls on January 12", "Gyms Sign Up 60% of Members Right Now", "How to Make It Past January 12")))

# 6. 🇵🇭 Sat Jan 2 - Fitness First PH: 1 full calendar month's notice after the minimum term
S.append(dict(n=6, date="2027-01-02", slug="ph-fitness-first-1-month-notice", file="Quitting Fitness First Takes a Full Month of Notice - Count Back Before You Sign", ph=True,
 hooks=[("surprise", "Quit Fitness First? Pay 1 more month.", "Quitting Fitness First? Plan on one more month."),
        ("fear", "12 months in. Still not free.", "Twelve months in, and you're still not free."),
        ("urgency", "Freeze only if sick or abroad.", "You can only freeze if you're sick or abroad."),
        ("desire", "Fitness First with no contract? Possible.", "Fitness First, with no contract? It's possible."),
        ("ego", "Read the notice clause before signing.", "Smart members read the notice clause first.")],
 A=H("cream", "Quit Fitness First? 1 more MONTH.", ["MONTH."], [A("calendar", 0.62, top="NOTICE", big="+1")], FF + ": 1 full calendar month's notice.", "Quitting Fitness First? Plan on one more month."),
 B=H("ink", "12 months in. Still not FREE.", ["FREE."], [A("calendar", 0.6, top="COMMITMENT", big="12")], FF + ".", "Twelve months in, and you're still not free."),
 C=H("yellow", "Freeze? Only if sick or ABROAD.", ["ABROAD."], [A("checklist", 0.62, rows=("MEDICAL", "OVERSEAS WORK", "+ FREEZE FEE"), title="FREEZE ONLY IF")], FF + ".", "You can only freeze if you're sick or abroad."),
 D=H("red", "No contract? It's POSSIBLE.", ["POSSIBLE."], [A("phone", 0.6, screen="PER CREDIT", sub="NO CONTRACT")], FF + ": prepaid pass, no contract.", "Fitness First, with no contract? It's possible."),
 body=[B("ink", "Fitness First PH: from ~₱2,650 a month.", ["₱2,650"], [A("member_card", 0.6, color="red")], FF + ": single-club rate (page lists ₱2,650–₱3,100).", "Fitness First Philippines lists single-club memberships from about twenty-six hundred fifty pesos a month."),
       B("cream", "Commitment: 5, 6 or 12 MONTHS.", ["MONTHS."], [A("calendar", 0.6, top="COMMITMENT", big="12")], FF + " · 12 × ₱2,650 = ₱31,800 (our math).", "You commit to five, six or twelve months. Twelve months is almost thirty-two thousand pesos."),
       B("yellow", "Then: 1 full month's NOTICE.", ["NOTICE."], [A("calendar", 0.62, top="NOTICE", big="+1")], FF + ": counted after the minimum term ends.", "To leave, you give one full calendar month's notice, counted after your minimum term ends."),
       B("red", "Freeze? Only medical or ABROAD.", ["ABROAD."], [A("checklist", 0.62, rows=("MEDICAL", "OVERSEAS WORK", "+ FREEZE FEE"), title="FREEZE ONLY IF")], FF + ".", "Freezing is only for medical reasons or an overseas assignment, and there's a fee."),
       B("ink", "Twist: a no-contract pass EXISTS.", ["EXISTS."], [A("phone", 0.6, screen="PER CREDIT", sub="NO CONTRACT")], FF + ": prepaid credits, no contract, credits expire.", "The twist: there's also a prepaid pass. No contract, pay per credit."),
       B("cream", "Email your notice the month BEFORE.", ["BEFORE."], [A("phone", 0.6, screen="EMAIL", sub="NOTICE SENT")], FF + ": requests go to Member Services by email.", "The fix: count back. Email your notice the month before you want to stop, and keep the reply."),
       END("Save this + send it sa kaibigang nag-sign up ngayong January.", "Part 2 tomorrow: Equinox paid New York $600,000 over its cancellations.", YT_END,
           "Source: Fitness First Philippines membership page (Dec 2026)", "Save this, and send it to the friend who signed up this January.", "Part two tomorrow: Equinox paid New York six hundred thousand dollars over its cancellations.", YT_SAY)],
 ig="Quitting Fitness First? Plan on one more month 🇵🇭\n\nFitness First Philippines lists single-club memberships from about ₱2,650 a month, with a 5, 6 or 12-month commitment. Twelve months is almost ₱32,000 (our math; the page shows prices from ₱2,650 to ₱3,100).\n\nTo leave, you give one full calendar month's notice, counted from the first day of the month after your minimum term ends. Freezes are only for medical reasons or an overseas assignment of at least a month, and a fee applies.\n\nThe twist: there's also a prepaid pass with no contract, paid per credit (credits expire).\n\nThe fix: count back. Email your notice to Member Services the month before you want to stop, and keep the reply.\n\nAlin ang mas bagay sa'yo: 12-month, 5-month, o prepaid credits? 👇 Send this sa kaibigang nag-sign up ngayong January.\n\nSource: Fitness First Philippines membership page and FAQ (Dec 2026). Prices vary; confirm with your club.\n\n#fitnessfirst #gymph #perapinoy #moneytips #thecostnerd",
 tt="Fitness First Philippines cancellation: 1 full month's notice 🇵🇭 12-month, 5-month o prepaid? 👇 #fitnessfirst #gymph #perapinoy #moneytok",
 yt=("Quitting Fitness First Takes 1 More Month", "12 Months In and Still Not Free", "Fitness First With No Contract? Possible")))

# 7. Sun Jan 3 - Equinox $600,000 (NY AG) · Episode 9 day
S.append(dict(n=7, date="2027-01-03", slug="equinox-600k-hard-to-cancel", file="Equinox Paid 600000 Dollars Over How Hard It Was to Cancel",
 hooks=[("outrage", "Equinox paid $600,000 over cancelling.", "Equinox paid six hundred thousand dollars over cancelling."),
        ("surprise", "Too hard to cancel? New York said pay.", "Too hard to cancel? New York made Equinox pay."),
        ("fear", "The terms were in the fine print.", "The terms were hiding in the fine print."),
        ("desire", "What a fair cancel button looks like.", "Here's what a fair cancel button looks like."),
        ("ego", "You'd spot a hard-to-cancel gym, right?", "You'd spot a hard-to-cancel gym, right?")],
 A=H("red", "Equinox paid $600,000 over CANCELLING.", ["CANCELLING."], [A("money_stack", 0.6, label="$600K")], NY + ".", "Equinox paid six hundred thousand dollars over cancelling."),
 B=H("ink", "Too hard to cancel? New York said PAY.", ["PAY."], [A("gavel", 0.6)], NY + ".", "Too hard to cancel? New York made Equinox pay."),
 C=H("yellow", "The terms were in the FINE PRINT.", ["FINE", "PRINT."], [A("magnifier", 0.6, txt="TERMS")], NY + ".", "The terms were hiding in the fine print."),
 D=H("cream", "What a FAIR cancel button looks like.", ["FAIR"], [A("cancel_button", 0.6)], NY + ".", "Here's what a fair cancel button looks like."),
 body=[B("ink", "New York's AG: too hard to CANCEL.", ["CANCEL."], [A("gavel", 0.6)], NY + ": \"complex, difficult, and time-consuming\".", "In twenty twenty-five, New York's attorney general said cancelling Equinox was complex, difficult and time-consuming."),
       B("cream", "Key terms in the FINE PRINT.", ["FINE", "PRINT."], [A("magnifier", 0.6, txt="TERMS")], NY + ".", "Key terms sat in fine print, the state said."),
       B("yellow", "$600,000 + REFUNDS.", ["$600,000"], [A("money_stack", 0.6, label="$600K")], NY + ": refunds for eligible NY members (claims closed Aug 2025).", "Equinox paid six hundred thousand dollars, plus refunds for some members."),
       B("red", "Now: clear terms + cancel info ONLINE.", ["ONLINE."], [A("checklist", 0.62, rows=("CLEAR TERMS", "YOUR CLEAR YES", "CANCEL INFO ONLINE"), title="NOW REQUIRED")], NY + ".", "Now it must show clear terms, get a clear yes, and post how to cancel."),
       B("ink", "Twist: the national rule got THROWN OUT.", ["THROWN", "OUT."], [A("cancel_button", 0.6)], "8th Circuit vacated the FTC click-to-cancel rule (Jul 8, 2025).", "The twist: a national click-to-cancel rule was thrown out in twenty twenty-five. So your rights depend on your state."),
       B("cream", "Screenshot your cancel page TODAY.", ["TODAY."], [A("phone", 0.6, screen="CANCEL", sub="SAVED")], "Cancel in writing; keep the confirmation.", "The fix: screenshot your gym's cancel page today, and cancel in writing."),
       END("Full gym episode on our YouTube today. Save this + send it on.", "Part 2 tomorrow: your free app made $17.72 off you. Here's how.", "Full episode: how gyms profit from no-shows.",
           "Sources: NY Attorney General (May 2025) · 8th Cir. (Jul 2025)", "The full gym episode is on our YouTube today. Save this, and send it on.", "Part two tomorrow: your free app made seventeen dollars and seventy-two cents off you. Here's how.", "The full episode on how gyms profit from no-shows is on the channel now.")],
 ig="Equinox paid $600,000 over how hard it was to cancel 🧾\n\nIn May 2025, New York's attorney general said Equinox's cancellation process was \"complex, difficult, and time-consuming\", key subscription terms sat in fine print, and members weren't clearly asked to agree.\n\nEquinox paid $600,000 in penalties, plus refunds of up to $250 for some New York members (the claim window closed in 2025). It now has to show clear terms, get clear consent and post how to cancel on its websites.\n\nThe twist: a national click-to-cancel rule was thrown out by a federal appeals court in July 2025. Your rights depend on your state.\n\nThe fix: find your gym's cancel page today, screenshot it, and cancel in writing when it's time.\n\nThe full episode on how gyms profit from members who never show up is on our YouTube today.\n\nWhat's the hardest thing you've ever tried to cancel: gym, streaming, or phone plan? 👇\n\nSources: New York Attorney General (May 30, 2025); 8th Circuit, Custom Communications v. FTC (Jul 8, 2025).\n\n#equinox #gym #cancelsubscription #consumerrights #thecostnerd",
 tt="Equinox paid $600,000 over hard-to-cancel memberships (NY AG) 🧾 Hardest thing you ever cancelled? 👇 #equinox #gymtok #moneytok #consumerrights",
 yt=("Equinox Paid $600,000 Over Cancelling", "Too Hard to Cancel? New York Said Pay", "What a Fair Cancel Button Looks Like")))

# Slots: (Reel ET, PT, PHT, TikTok, trial, YouTube Short or None). US standard time: ET = PHT - 13 h.
# Mon Short 5 PM ET (Ep 8 Promo B holds noon if Ep 8 goes up). Wed: the Ep 9 teaser holds 12 PM ET; the Wed 🇵🇭 Short is at 6 PM PHT, no clash.
# Thu Dec 31 (New Year's Eve) and Fri Jan 1 (New Year's Day): Reels at the 10 AM ET holiday/weekend slot. Sun: Ep 9 main + Promo A, no daily Short.
SLOTS = {
 "2026-12-28": ("Mon 12:00 PM ET", "9:00 AM PT", "Tue Dec 29, 1:00 AM PHT", "Mon 3:00 PM ET / Tue Dec 29, 4:00 AM PHT", "Mon 6:00 PM ET / Tue Dec 29, 7:00 AM PHT", "Mon 5:00 PM ET / Tue Dec 29, 6:00 AM PHT (noon left for Ep 8 Promo B)"),
 "2026-12-29": ("Tue 12:00 PM ET", "9:00 AM PT", "Wed Dec 30, 1:00 AM PHT", "Tue 3:00 PM ET / Wed Dec 30, 4:00 AM PHT", "Tue 6:00 PM ET / Wed Dec 30, 7:00 AM PHT", "Tue 12:00 PM ET / Wed Dec 30, 1:00 AM PHT"),
 "2026-12-30": ("Wed 7:00 AM ET", "4:00 AM PT", "Wed Dec 30, 8:00 PM PHT", "Wed Dec 30, 7:00 PM PHT / 6:00 AM ET", "Wed Dec 30, 9:00 PM PHT / 8:00 AM ET", "Wed Dec 30, 6:00 PM PHT / 5:00 AM ET"),
 "2026-12-31": ("Thu 10:00 AM ET", "7:00 AM PT", "Thu Dec 31, 11:00 PM PHT", "Thu 10:00 AM ET / Thu Dec 31, 11:00 PM PHT", "Thu 6:00 PM ET / Fri Jan 1, 7:00 AM PHT", "Thu 12:00 PM ET / Fri Jan 1, 1:00 AM PHT"),
 "2027-01-01": ("Fri 10:00 AM ET", "7:00 AM PT", "Fri Jan 1, 11:00 PM PHT", "Fri 3:00 PM ET / Sat Jan 2, 4:00 AM PHT", "Fri 6:00 PM ET / Sat Jan 2, 7:00 AM PHT", "Fri 5:00 PM ET / Sat Jan 2, 6:00 AM PHT"),
 "2027-01-02": ("Sat 7:00 AM ET", "4:00 AM PT", "Sat Jan 2, 8:00 PM PHT", "Sat Jan 2, 7:00 PM PHT / 6:00 AM ET", "Sat Jan 2, 9:00 PM PHT / 8:00 AM ET", "Sat Jan 2, 6:00 PM PHT / 5:00 AM ET"),
 "2027-01-03": ("Sun 10:00 AM ET", "7:00 AM PT", "Sun Jan 3, 11:00 PM PHT", "Sun 10:00 AM ET / Sun Jan 3, 11:00 PM PHT", "Sun 6:00 PM ET / Mon Jan 4, 7:00 AM PHT", None),
}
