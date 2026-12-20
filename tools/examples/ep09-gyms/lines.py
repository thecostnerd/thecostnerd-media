"""Kokoro narration for Episode 9 (How Gyms Profit From Members Who Never Show Up): main + YouTube Shorts.
Writes out/thecostnerd-ep09-main-lines.json and -shorts-lines.json. Built by the Sun Dec 20, 2026 run. Sources: sources.md.
Main goes live Sun Jan 3, 2027 (peak join week): the script says "this month" for January."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
MAIN = [
 (1, "Cold open", "This is a gym membership card. In one famous study, people who bought this kind of card paid about seventy-five dollars a month. And they went about four times."),
 (2, "Cold open", "That's seventeen dollars and twenty-seven cents for every visit. At the same gyms, a ten-visit pass would have cost them ten dollars a visit. They paid extra for the privilege of not going."),
 (3, "Cold open", "And here's the part the gyms understood long before the economists did. The members who don't show up aren't a problem for the business. They are the business."),
 (4, "Cold open", "It's January. The busiest sign-up month of the year. So today: how gyms really make money, the fees built into your contract, why cancelling can feel like a maze, and how to never pay seventeen dollars for a workout again."),
 (11, "The $17 workout", "Let's start with that study. Two economists, Stefano DellaVigna and Ulrike Malmendier, got data from three American health clubs. Thousands of members, and every single check-in."),
 (12, "The $17 workout", "Members on monthly contracts paid an average of seventy-five dollars and twenty-six cents a month. They came in about four point four times a month. Divide one by the other, and each visit cost seventeen twenty-seven."),
 (13, "The $17 workout", "The alternative was right there at the front desk. A ten-visit pass for a hundred dollars. Ten dollars a visit, with no monthly bill. For most of these members, the pass would have been cheaper."),
 (14, "The $17 workout", "So why didn't they buy it? Because on the day you sign up, you're not buying for the person you are. You're buying for the person you plan to become. The one who goes three times a week."),
 (15, "The $17 workout", "The researchers call it overconfidence. People overestimate how often they'll go, so the flat monthly fee looks like a bargain. The gym doesn't need to trick you. It just needs to let you be optimistic."),
 (16, "The $17 workout", "And it doesn't end at the sign-up. In the same study, people waited an average of two point three months between their last visit and cancelling. That's about a hundred eighty-seven dollars paid for nothing."),
 (21, "The business model", "Now look at the biggest gym chain in America. Planet Fitness ended twenty twenty-five with about twenty point eight million members, and two thousand eight hundred ninety-six clubs."),
 (22, "The business model", "Do the division, and that's roughly seventy-two hundred members per club. Now picture the gym. Back in twenty fourteen, NPR's Planet Money reported a typical club could hold around three hundred people at once."),
 (23, "The business model", "Seven thousand members. Room for three hundred. That math only works if most members aren't there. If everyone showed up on the same Monday, the doors wouldn't close."),
 (24, "The business model", "That's why the price is so low. The classic membership starts at fifteen dollars a month. It was ten for twenty-six years, until twenty twenty-four. Low price, huge membership, and a building sized for a fraction of it."),
 (25, "The business model", "It's not a scam. It's a model, and it's the same one as insurance or a phone plan. The people who barely use it pay for the people who use it a lot. The question is which group you're in."),
 (31, "January", "And the model has a season. In its annual report, Planet Fitness says new joins are typically higher in January. Its finance chief said about sixty percent of joins have historically come in the first quarter."),
 (32, "January", "Think about what that means. A gym signs up the bulk of its year in the weeks right after the holidays, when motivation is at its peak and nobody has missed a workout yet."),
 (33, "January", "And then motivation fades. Strava, the running and cycling app, has studied this for years. It points to a day in the second week of January that it calls Quitter's Day, when a lot of new habits stall."),
 (34, "January", "But the membership doesn't stall. It keeps billing. February, March, April. Unless you do something about it, the card in your wallet keeps working for the gym, even when it stopped working for you."),
 (41, "The annual fee", "Now, the fees. Planet Fitness's standard annual fee is forty-nine dollars, and its own annual report says it bills that once a year, based on when you signed up."),
 (42, "The annual fee", "So the monthly price is not the whole price. Fifteen dollars times twelve is a hundred eighty. Add the forty-nine, and the real yearly cost of the classic plan is two hundred twenty-nine dollars."),
 (43, "The annual fee", "It's not only one chain. LA Fitness lists a sixty-nine dollar annual fee. Crunch says its maximum is eighty-nine. The fee shows up months after you join, on a date most people never wrote down."),
 (44, "The annual fee", "And here's the catch. Planet Fitness says you need to cancel at least seven days before the annual fee date to avoid it. Miss that window by a week, and you've paid another year's fee for a gym you've already quit."),
 (51, "The cancellation maze", "Which brings us to cancelling. For years, the joke was that joining a gym takes two minutes online and leaving takes a certified letter. For some members, it wasn't a joke."),
 (52, "The cancellation maze", "In August twenty twenty-five, the Federal Trade Commission sued LA Fitness, a chain with more than six hundred locations and over three point seven million members."),
 (53, "The cancellation maze", "The FTC says LA Fitness made cancelling hard on purpose. To cancel online, members needed a key tag number and the first five digits of their card. In person, they had to find one specific employee, often only during work hours."),
 (54, "The cancellation maze", "Phone calls and emails weren't accepted, according to the complaint. And tens of thousands of people complained. LA Fitness is fighting the case, and as of now, there's no ruling and no settlement."),
 (55, "The cancellation maze", "It's not the only one. In twenty twenty-five, New York's attorney general got six hundred thousand dollars from Equinox, over a cancellation process the state said was too complicated."),
 (56, "The cancellation maze", "There was supposed to be a national fix. The FTC wrote a click to cancel rule: if you can sign up online, you can cancel online. But in July twenty twenty-five, a federal appeals court threw it out, days before it took effect."),
 (57, "The cancellation maze", "So the protection you get depends on where you live. California, for example, now requires businesses to let you cancel the same way you signed up, including online. Planet Fitness now lists online cancellation through its member portal too."),
 (61, "Why it works on all of us", "So why does any of this work on smart people? Because the gym is selling two things at once. A place to exercise, and a feeling. The feeling of being someone who exercises."),
 (62, "Why it works on all of us", "Cancelling the membership feels like admitting you've given up. So people keep paying for the feeling. Economists have a dry name for it. Paying not to go to the gym."),
 (63, "Why it works on all of us", "And the study found one more twist. People on monthly contracts, the ones who could cancel any month, were seventeen percent more likely to still be enrolled after a year than people who paid for a year up front."),
 (64, "Why it works on all of us", "The flexible option, the one that's supposed to protect you, kept people paying longer. Because a monthly charge you never have to decide on is the easiest charge in the world to forget."),
 (65, "Why it works on all of us", "And gyms are bigger than ever. A trade group counted eighty-one million American members of fitness facilities in twenty twenty-five. That's a lot of cards, and a lot of good intentions on autopay."),
 (71, "The one number", "So here's the number to remember. Seventeen dollars and twenty-seven cents."),
 (72, "The one number", "Seventeen twenty-seven. That's what a workout cost the average member in that study, because they paid for the person they hoped to become, not the person they were. Your number might be lower. It might be a lot higher. You only know if you do the math."),
 (81, "What to do", "So here's what to do. Five moves, and the first takes thirty seconds."),
 (82, "What to do", "One: find your price per visit. Take what you paid last month, plus a twelfth of the annual fee, and divide it by how many times you actually went. Most gym apps show your check-ins."),
 (83, "What to do", "Two: compare it to the pay-as-you-go price. A day pass, a class pack, a ten-visit card. If those come out cheaper for how you really train, switch, at least until the habit sticks."),
 (84, "What to do", "Three: put the annual fee date in your calendar, with a reminder ten days before. That's the moment to decide if the gym is still worth it."),
 (85, "What to do", "Four: if you cancel, do it the way your contract says, and get written confirmation. Then watch your next two statements. If you're charged after cancelling, dispute it with your bank."),
 (86, "What to do", "And five: if you're joining this month, ask three questions before you sign. What's the annual fee, and when is it billed? How exactly do I cancel? And is there a pass I could try first?"),
 (91, "Next", "Next Sunday: the apps on your phone that cost nothing. Meta made about seventeen dollars and seventy-five cents for every daily user in just three months. So who's really paying? See you then."),
 (92, "Next", "And if you missed it, last week's episode is the year-end money audit: ten checks before December thirty-first. It's right here."),
]
SHORTS = [
 (1, "Promo A: $17 a visit", "Gym members in a famous study paid seventeen dollars and twenty-seven cents for every workout."),
 (2, "Promo A: $17 a visit", "About seventy-five dollars a month, and they went four times. At the same gyms, a ten-visit pass cost ten dollars a visit."),
 (3, "Promo A: $17 a visit", "They paid for the person they planned to become. Not the person they were. So divide your fee by your visits. Tonight."),
 (4, "Promo A: $17 a visit", "How gyms profit from members who never show up: the full episode, above."),
 (11, "Promo B: LA Fitness cancel case", "The FTC says this gym made cancelling almost impossible."),
 (12, "Promo B: LA Fitness cancel case", "LA Fitness. Over three point seven million members. To cancel online, the FTC says you needed a key tag number and the first five digits of your card. In person, one specific employee."),
 (13, "Promo B: LA Fitness cancel case", "Phone and email? Not accepted, says the complaint. LA Fitness is fighting it, and there's no ruling yet. So whatever gym you're at, find out how to cancel before you need to."),
 (14, "Promo B: LA Fitness cancel case", "The whole gym playbook: the full episode, above."),
 (21, "Episode 10 teaser: free apps", "Your favorite app is free. So why did it make seventeen dollars off you?"),
 (22, "Episode 10 teaser: free apps", "Meta took in sixty-four point six billion dollars in three months, with three point six four billion people using its apps every day. That's about seventeen seventy-five per person."),
 (23, "Episode 10 teaser: free apps", "How free apps make money from you: next Sunday."),
]
if __name__ == "__main__":
    os.makedirs(f"{D}/out", exist_ok=True)
    for name, L in (("ep09-main", MAIN), ("ep09-shorts", SHORTS)):
        json.dump([{"id": i, "chapter": c, "text": t} for i, c, t in L], open(f"{D}/out/thecostnerd-{name}-lines.json", "w"), indent=1, ensure_ascii=False)
        w = sum(len(t.split()) for _, _, t in L); print(name, len(L), "lines", w, "words", f"~{w/150:.1f} min")
    for rng in ((1, 9), (11, 19), (21, 29)):
        print(rng, sum(len(t.split()) for i, _, t in SHORTS if rng[0] <= i <= rng[1]), "words")
