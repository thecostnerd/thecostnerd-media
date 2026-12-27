"""Kokoro narration for Episode 10 (How Free Apps Make Money From You): main + YouTube Shorts.
Writes out/thecostnerd-ep10-main-lines.json and -shorts-lines.json. Built by the Sun Dec 27, 2026 run. Sources: sources.md.
Main goes live Sun Jan 10, 2027. Meta's own figure is used: $17.72 average revenue per person, Q3 2026 (the Ep 9 teaser's $17.75 was our rounding)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
MAIN = [
 (1, "Cold open", "This is your phone. Most of the apps on it cost you nothing. You've never paid a cent for Instagram, or WhatsApp, or Facebook."),
 (2, "Cold open", "And yet in just three months last year, Meta made seventeen dollars and seventy-two cents from the average person using its apps. Every three months. From people who never paid."),
 (3, "Cold open", "So somebody is paying. Advertisers, mostly. But the price they pay is set by something you hand over for free, every time you open the app."),
 (4, "Cold open", "Today: the four ways free apps make money from you. Your attention, your data, the few players who spend thousands, and the subscriptions you forgot. And five settings that take back some of it."),
 (11, "Business one: your attention", "Start with the biggest one. Between July and September twenty twenty-six, Meta took in sixty-four point six billion dollars. About ninety-seven percent of it came from ads."),
 (12, "Business one: your attention", "It had three point six four billion people using at least one of its apps every day. Divide the money by the people, and Meta itself reports seventeen dollars and seventy-two cents per person, in one quarter. A year earlier, it was fourteen forty-six."),
 (13, "Business one: your attention", "Google works the same way. Its parent company, Alphabet, took in a hundred twenty-seven point six billion dollars in the same three months. YouTube ads alone were eleven point two billion."),
 (14, "Business one: your attention", "Here's the thing to notice. An app like this isn't selling software. It's selling time in front of your eyes, one ad slot at a time. Your scrolling is the inventory."),
 (15, "Business one: your attention", "And the inventory is getting more expensive. Meta showed ten percent more ads than a year before. But the average price of each ad went up fourteen percent worldwide, and twenty-three percent in the US and Canada."),
 (16, "Business one: your attention", "Why would an advertiser pay more for the same square on your screen? Because the ad is better aimed. And that brings us to the second business."),
 (17, "Business one: your attention", "Think of the feed as a billboard that rearranges itself for every person walking past. The more the app knows about the person, the more each glance is worth."),
 (21, "Business two: your data", "To aim an ad, an app needs to know things about you. What you watch, what you click, what you buy. And for some apps, where you are."),
 (22, "Business two: your data", "Here's how far that can go. In twenty twenty-two, the FTC sued a data broker called Kochava. It said Kochava sold location data from hundreds of millions of phones."),
 (23, "Business two: your data", "According to the FTC, that data could trace people's movements, including visits to health clinics and places of worship. And the people being tracked didn't know, and never agreed."),
 (24, "Business two: your data", "Where does a broker get data like that? Often from code built into ordinary apps. A weather app, a game, a coupon app. The app is free. The location pings are not."),
 (25, "Business two: your data", "In May twenty twenty-six, Kochava settled. Under the order, it can't sell sensitive location data without people's clear consent, and it has to let people ask who got their data."),
 (26, "Business two: your data", "That's one company. The point is the pattern. When an app costs nothing and asks for your location, it's fair to ask what that location is worth, and to whom."),
 (27, "Business two: your data", "And it isn't only location. Apps can learn what you search, what you buy and when you're awake. None of it shows up as a price. It shows up as a better-aimed ad, and a higher price for that ad."),
 (31, "Business three: the whales", "Now, the free games. Candy, castles, cards. Download for free, play for free. And most people do."),
 (32, "Business three: the whales", "But look at who actually pays. An ad company called Moloco studied top mobile game publishers. The top five percent of players brought in forty-eight percent of all in-game purchase revenue."),
 (33, "Business three: the whales", "The top ten percent brought in sixty-four percent. The industry has a name for those big spenders. Whales. In the US, the top players on iPhone often spend over a hundred dollars in their first week."),
 (34, "Business three: the whales", "So the game is designed for two audiences at once. Most players are the crowd that makes the game feel alive. A small group pays for everyone. And the game is tuned to find that group, fast."),
 (35, "Business three: the whales", "That's why free games are full of timers, limited offers and bundles that end tonight. They aren't for you, probably. They're for the one player in twenty who will tap buy."),
 (36, "Business three: the whales", "And it adds up. By Appfigures' count, people spent seventy-two point two billion dollars inside mobile games in twenty twenty-five. Most of it from that small group at the top."),
 (41, "Business four: subscriptions", "The fourth business is the fastest growing. Subscriptions inside free apps. The app is free. The good version is nine ninety-nine a month."),
 (42, "Business four: subscriptions", "According to the app tracker Appfigures, people spent about a hundred fifty-six billion dollars inside apps in twenty twenty-five. That's up almost twenty-two percent in one year."),
 (43, "Business four: subscriptions", "And here's the strange part. Downloads went down. For the fifth year in a row. Fewer new apps, but a lot more money from each person. Non-game apps grew almost thirty-four percent."),
 (44, "Business four: subscriptions", "In the US alone, it was fifty-five and a half billion dollars. A lot of that is the trial that turned into a charge, or the plan you set up once and never looked at again."),
 (45, "Business four: subscriptions", "And every time you pay inside an app, there's a middleman. Apple's standard commission is thirty percent, and fifteen for smaller developers. Google's is similar. Part of every subscription never reaches the app at all."),
 (46, "Business four: subscriptions", "For the first time, apps that aren't games took in more than games. Eighty-two point six billion dollars, against seventy-two point two. The money moved from coins and gems to monthly plans."),
 (51, "Why it works on us", "So why does free work so well? Because zero is a special price. A free app has no moment where you stop and ask if it's worth it."),
 (52, "Why it works on us", "Researchers have tested this. In one classic experiment, people chose between a fancy chocolate for fifteen cents and a plain one for a cent. Most picked the fancy one. Then both prices dropped by one cent. Fourteen cents, or free. And most switched to the free one."),
 (53, "Why it works on us", "And once you're in, every business gets easier. Your attention is already there. Your data is already flowing. The upgrade button is one tap away. Free isn't the price. It's the door."),
 (55, "Why it works on us", "There's a cost that doesn't show up on any statement, too. In August twenty twenty-six, Meta agreed to a deal with state attorneys general over teen mental health. Meta booked a charge of nine point eight nine billion dollars."),
 (56, "Why it works on us", "Meta's own release says the agreement provides for payments of up to about eighteen point six billion dollars. However the case is judged, that's a price on attention that nobody saw at the download screen."),
 (57, "Why it works on us", "None of this means free apps are bad. Many are genuinely useful. It means the deal is real, even when the price tag says zero. So it's worth knowing what you're trading."),
 (61, "The one number", "So here's the number to remember. Seventeen dollars and seventy-two cents."),
 (62, "The one number", "Seventeen seventy-two. That's what the average person was worth to Meta in just three months. Not because they paid, but because they looked, scrolled and clicked. You can't make that number zero. But you can decide how much of it you hand over."),
 (71, "What to do: 5 moves", "Here's what to do. Five moves, about ten minutes total."),
 (72, "What to do: 5 moves", "One: turn off cross-app tracking. On an iPhone, go to Settings, Privacy and Security, Tracking, and switch off Allow Apps to Request to Track. On Android, delete your advertising ID in the privacy settings."),
 (73, "What to do: 5 moves", "Two: check location. Go through the list of apps that can see your location. Anything that doesn't need it gets Never. Anything that does gets While Using, not Always."),
 (74, "What to do: 5 moves", "Three: open your subscriptions. On iPhone, it's under your name in Settings. On Android, it's in the Play Store, under Payments and subscriptions. Cancel anything you wouldn't sign up for again today."),
 (75, "What to do: 5 moves", "Four: put a limit on in-app spending. Turn on purchase approval for kids, and for yourself, require a password for every purchase. One extra step beats one late-night bundle."),
 (76, "What to do: 5 moves", "Five: pick the one or two apps you use most, and decide if they're worth paying for. Paying for what you love, and cutting the rest, is cheaper than paying for everything in data and attention."),
 (77, "What to do: 5 moves", "None of these moves deletes a single app. They just shift the deal back toward you. You still get the app. They get a little less of you."),
 (81, "Next: hospital bills", "Next Sunday: the bill that makes no sense. At the same hospital, the price of the same scan can vary four to five times, depending on your insurance plan. In a quarter of hospitals, up to ten times. Why? See you then."),
 (82, "Next: hospital bills", "And if you missed it, last week's episode is how gyms profit from members who never show up. It's right here."),
]
SHORTS = [
 (1, "Promo A: Meta $17.72", "Your favorite app is free. Meta still made seventeen dollars and seventy-two cents off you."),
 (2, "Promo A: Meta $17.72", "In three months last year, Meta took in sixty-four point six billion dollars, with three point six four billion people on its apps every day. That's seventeen seventy-two per person."),
 (3, "Promo A: Meta $17.72", "Ads pay for it. And your scrolling is what the ads are buying. So tonight, switch off app tracking in your settings."),
 (4, "Promo A: Meta $17.72", "How free apps make money from you: the full episode, above."),
 (11, "Promo B: the whales", "In free games, five percent of players pay for almost half of everything."),
 (12, "Promo B: the whales", "A study of top mobile game publishers found the top five percent of players brought in forty-eight percent of purchase revenue. The top ten percent, sixty-four percent."),
 (13, "Promo B: the whales", "That's why the offers end tonight. They're built for the few who tap buy. So set a password on every purchase, and the timer loses its power."),
 (14, "Promo B: the whales", "The four ways free apps make money from you: the full episode, above."),
 (21, "Episode 11 teaser: hospital bills", "Same hospital. Same scan. Up to ten times the price."),
 (22, "Episode 11 teaser: hospital bills", "Researchers looked at what insurers actually pay. At the same hospital, the price of the same CT or MRI scan varied about four to five times. In a quarter of hospitals, nine to ten times."),
 (23, "Episode 11 teaser: hospital bills", "Why hospital bills make no sense: next Sunday."),
]
if __name__ == "__main__":
    os.makedirs(f"{D}/out", exist_ok=True)
    for name, L in (("ep10-main", MAIN), ("ep10-shorts", SHORTS)):
        json.dump([{"id": i, "chapter": c, "text": t} for i, c, t in L], open(f"{D}/out/thecostnerd-{name}-lines.json", "w"), indent=1, ensure_ascii=False)
        w = sum(len(t.split()) for _, _, t in L); print(name, len(L), "lines", w, "words", f"~{w/150:.1f} min")
    for rng in ((1, 9), (11, 19), (21, 29)):
        print(rng, sum(len(t.split()) for i, _, t in SHORTS if rng[0] <= i <= rng[1]), "words")
