"""Kokoro narration for Episode 8 (The Year-End Money Audit): main + YouTube Shorts.
Writes out/thecostnerd-ep08-main-lines.json and -shorts-lines.json. Built by the Sun Dec 13, 2026 run. Sources: sources.md.
Main goes live Sun Dec 27, 2026: the script says "this week" / "four days" for Dec 31."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
MAIN = [
 (1, "Cold open", "This is a calendar. And on Thursday, December thirty-first, some of your money is set to disappear. Not stolen. Just quietly forfeited, because a deadline passed."),
 (2, "Cold open", "Last year, about forty percent of people with a health FSA lost money that way. The average loss was four hundred four dollars. Money they put aside themselves, from their own paychecks."),
 (3, "Cold open", "And that's only one of the leaks. There's the retirement match you can only fund from this year's paychecks, a brand-new tax break for donations, the subscriptions you forgot, and the holiday debt that can quietly double."),
 (4, "Cold open", "So this is the year-end money audit. Ten checks, about ten minutes, in order of what expires first. Grab your phone, and let's find the money your accounts are about to keep."),
 (11, "The FSA cliff", "Check one: your flexible spending account. If your job offers a health FSA, you put money in before tax, and you spend it on medical costs. For twenty twenty-six, you could put in up to three thousand four hundred dollars."),
 (12, "The FSA cliff", "But it's use it or lose it. Whatever you don't spend by the end of the plan year can be forfeited to your employer's plan."),
 (13, "The FSA cliff", "Your employer can soften that in one of two ways, but never both. A carryover, where up to six hundred eighty dollars rolls into twenty twenty-seven. Or a grace period of two and a half months, into mid-March. Or it can offer neither."),
 (14, "The FSA cliff", "And people do lose it. A study of more than three million accounts by the Employee Benefit Research Institute found about forty percent of FSA holders forfeited money in twenty twenty-four. On average, four hundred four dollars each."),
 (15, "The FSA cliff", "So today: log in, find your balance, and find which rule your plan uses. If the money's about to vanish, spend it. Glasses, contacts, prescriptions, a first-aid kit, sunscreen. Most of that counts."),
 (16, "The FSA cliff", "Why does this keep happening? Because the money doesn't feel urgent until it's gone. The account sits in a benefits portal most people open once a year, and nobody sends a text that says: four hundred dollars of yours expires Thursday."),
 (17, "The FSA cliff", "The good news: people are getting better at this. Forty-four percent forfeited in twenty nineteen. Forty percent in twenty twenty-four. You can be in the sixty percent who don't lose a cent."),
 (21, "Last paycheck", "Check two: your retirement plan. For twenty twenty-six, you can put up to twenty-four thousand five hundred dollars into a 401(k). Eight thousand more if you're fifty or older. And if you're sixty to sixty-three, a bigger catch-up, eleven thousand two hundred fifty."),
 (22, "Last paycheck", "Here's the catch. Those contributions have to come out of this year's paychecks. So the real deadline isn't December thirty-first. It's your last payroll of the year, and for many people, that's this week or already gone."),
 (23, "Last paycheck", "If you're short of your employer's match, that's free money left on the table. Ask HR whether you can raise your contribution for the final paycheck, or set it higher for January."),
 (24, "Last paycheck", "And for twenty twenty-seven, the limit goes up to twenty-five thousand five hundred. So update the percentage now, while you're thinking about it."),
 (25, "Last paycheck", "Now, some good news. Not everything ends on the thirty-first. You can still fund an IRA for twenty twenty-six until April fifteenth, twenty twenty-seven, up to seven thousand five hundred dollars. Same deadline for a health savings account. So those can wait. The paycheck ones can't."),
 (31, "The new donation break", "Check three: giving. Starting with twenty twenty-six, there's a change most people haven't heard about."),
 (32, "The new donation break", "Under the tax law passed in July twenty twenty-five, even if you take the standard deduction, you can deduct cash gifts to qualifying charities. Up to a thousand dollars if you're single, two thousand if you're married filing jointly."),
 (33, "The new donation break", "Before this, most people got no tax break at all for donating, because only itemizers could deduct it. Now the gift has to be made in the tax year, so for twenty twenty-six, that means by December thirty-first."),
 (34, "The new donation break", "Two catches. It has to be cash to a public charity. Not a donor-advised fund, and not old clothes. And keep the receipt. And if you do itemize, there's a new floor: only giving above half a percent of your income counts."),
 (41, "Investments", "Check four, if you invest outside a retirement account. If something you own is worth less than you paid, selling it locks in a loss that can cut your tax bill."),
 (42, "Investments", "Losses first cancel out your gains. Then up to three thousand dollars a year can come off your regular income, and anything left carries forward to future years. The trade has to happen by December thirty-first."),
 (43, "Investments", "And if you or a parent is seventy-three or older, check the required minimum distribution from retirement accounts. Miss it, and the penalty is twenty-five percent of what you should have taken. Ten, if you fix it quickly. This is the one to ask a tax pro about."),
 (51, "Subscriptions", "Check five: subscriptions. This one has no deadline, which is exactly why it costs so much."),
 (52, "Subscriptions", "In a twenty twenty-two survey, people guessed they spent eighty-six dollars a month on subscriptions. When they listed them out, it was two hundred nineteen. That's a gap of over a hundred thirty dollars a month."),
 (53, "Subscriptions", "And forty-two percent had forgotten about a subscription they were still paying for. A newer survey this year put the average at about a hundred eleven dollars a month, with roughly two hundred fifty dollars a year going to things people don't even use."),
 (54, "Subscriptions", "And canceling is still harder than signing up. The FTC's click to cancel rule was thrown out by a federal court in July twenty twenty-five. The agency has started over, but there's no new rule yet. So for now, it's on you."),
 (55, "Subscriptions", "The fix takes five minutes. Open your bank and card statements, and search for every charge that repeats. Then open your phone's subscription settings. Anything you didn't use this month, cancel tonight."),
 (61, "The drawer", "Check six: the drawer. As we covered last week, the average American adult has about two hundred forty-four dollars in unused gift cards and store credit."),
 (62, "The drawer", "Add the holiday gift cards you just got, the airline credits, and the points about to expire, and it's real money. Check the balances, put them in your phone, and spend them in January, before you forget again."),
 (71, "Holiday debt", "Check seven: the holiday bill. In LendingTree's last survey, thirty-seven percent of holiday shoppers took on debt. The average was one thousand two hundred twenty-three dollars."),
 (72, "Holiday debt", "Credit cards that charge interest now average about twenty-two percent a year, according to the Federal Reserve."),
 (73, "Holiday debt", "So we ran the numbers. One thousand two hundred twenty-three dollars at that rate, paying only a typical minimum, takes about ninety-one months to clear. And costs about one thousand two hundred dollars in interest. The gifts cost twice."),
 (74, "Holiday debt", "Pay a hundred dollars a month instead, and it's gone in fifteen months, with about a hundred seventy-eight dollars of interest. So pick a fixed payment now, and set it to automatic before the first bill even arrives."),
 (75, "Holiday debt", "And if you have savings earning four percent while a card charges twenty-two, paying down the card is like a guaranteed twenty-two percent return. Few investments reliably beat that."),
 (81, "Free money checks", "Check eight: money that's already yours. Every state holds unclaimed property. Old paychecks, deposits, refunds, forgotten accounts. States returned about four and a half billion dollars to owners in a single year."),
 (82, "Free money checks", "Search for free at missing money dot com, and the site for every state you've lived in. Try old addresses and your maiden name. And never pay a finder fee. Claiming is free."),
 (83, "Free money checks", "Check nine: your credit reports. You can now get them free every week from all three bureaus at annual credit report dot com. Look for accounts you don't recognize, and dispute mistakes."),
 (84, "Free money checks", "And check ten: write down the gift return deadlines before you lose the receipts. Many holiday returns close in January."),
 (91, "The one number", "So here's the number to remember. Four hundred four dollars."),
 (92, "The one number", "Four hundred four dollars. That's the average amount an FSA holder forfeited last year. Not spent on something they didn't need. Just gone, because a deadline passed. Every check on this list is about not letting that happen to you."),
 (101, "What to do", "Here's the audit, in order. One: before Thursday, check your FSA balance and its rule. Spend what you'd lose."),
 (102, "What to do", "Two: ask payroll about one last 401(k) contribution, and set next year's percentage for the new twenty-five thousand five hundred limit."),
 (103, "What to do", "Three: if you give to charity, give cash to a public charity by December thirty-first, and keep the receipt. Even without itemizing, that's up to a thousand dollars, or two thousand for couples."),
 (104, "What to do", "Four: cancel one subscription tonight, and put every gift card in your phone."),
 (105, "What to do", "And five: set a fixed automatic payment on any holiday debt, then search missing money dot com. Ten minutes, maybe a few hundred dollars."),
 (111, "Next", "Next Sunday: January is coming, and so are the gym memberships. How gyms make money from members who never show up."),
 (112, "Next", "Until then, if you missed it, watch last week's episode on the twenty-seven billion dollars in gift cards nobody spent. It's right here. I'm The Cost Nerd. The price tag never tells the whole story."),
]
SHORTS = [
 (1, "Promo A: $404 gone on Dec 31", "Forty percent of people with a health FSA lost money last year. On average, four hundred four dollars."),
 (2, "Promo A: $404 gone on Dec 31", "It's use it or lose it. At the end of the plan year, unspent money can be forfeited. Your plan may let up to six hundred eighty dollars carry over, or give you until March. Or neither."),
 (3, "Promo A: $404 gone on Dec 31", "So check your balance today. Glasses, prescriptions, a first-aid kit. Most of that counts."),
 (4, "Promo A: $404 gone on Dec 31", "Nine more checks before December thirty-first: the full year-end audit, above."),
 (11, "Promo B: the new donation break", "Don't itemize? For the first time, your donations can still cut your taxes."),
 (12, "Promo B: the new donation break", "Starting with twenty twenty-six, you can deduct cash gifts to qualifying charities, even with the standard deduction. Up to a thousand dollars single, two thousand married filing jointly."),
 (13, "Promo B: the new donation break", "It has to be cash, to a public charity, by December thirty-first. And keep the receipt."),
 (14, "Promo B: the new donation break", "The rest of the ten-minute year-end audit: the full episode, above."),
 (21, "Episode 9 teaser: gyms", "Gym members in one famous study paid over seventy dollars a month, and went about four times."),
 (22, "Episode 9 teaser: gyms", "That's more than seventeen dollars a visit, when a ten-visit pass cost ten. And January is when gyms sign up the most people."),
 (23, "Episode 9 teaser: gyms", "How gyms profit from members who never show up: next Sunday."),
]
if __name__ == "__main__":
    os.makedirs(f"{D}/out", exist_ok=True)
    for name, L in (("ep08-main", MAIN), ("ep08-shorts", SHORTS)):
        json.dump([{"id": i, "chapter": c, "text": t} for i, c, t in L], open(f"{D}/out/thecostnerd-{name}-lines.json", "w"), indent=1, ensure_ascii=False)
        w = sum(len(t.split()) for _, _, t in L); print(name, len(L), "lines", w, "words", f"~{w/150:.1f} min")
    for rng in ((1, 9), (11, 19), (21, 29)):
        print(rng, sum(len(t.split()) for i, _, t in SHORTS if rng[0] <= i <= rng[1]), "words")
