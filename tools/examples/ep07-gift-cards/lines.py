"""Kokoro narration for Episode 7 (Gift Cards: The Billions Nobody Spends): main + YouTube Shorts.
Writes out/thecostnerd-ep07-main-lines.json and -shorts-lines.json. Built by the Sun Dec 6, 2026 run. Sources: sources.md."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
MAIN = [
 (1, "Cold open", "This is a fifty dollar gift card. There's a good chance you have one like it in a drawer right now. Half spent, or never touched."),
 (2, "Cold open", "Add up every card like it, and Americans are sitting on about twenty-seven billion dollars in gift cards, vouchers and store credit they haven't used."),
 (3, "Cold open", "Meanwhile, Starbucks is holding about one point seven five billion dollars of its customers' money on cards and in its app. And last year, it counted two hundred twenty-two million dollars of it as pure revenue. Money it expects nobody will ever spend."),
 (4, "Cold open", "So today: how much is sitting in our drawers, how companies turn the cards we forget into profit, the law that protects you, the two ways a gift card can go to zero overnight, and where the money ends up."),
 (5, "Cold open", "And at the end, five moves to get every dollar back. Starting with the card in that drawer."),
 (11, "The drawer", "Let's start with the drawer. In a twenty twenty-four Bankrate survey, forty-three percent of American adults said they had at least one gift card, voucher or store credit they hadn't used."),
 (12, "The drawer", "The average amount was two hundred forty-four dollars per person. Three years earlier, it was a hundred sixteen. So the pile more than doubled."),
 (13, "The drawer", "Millennials were sitting on the most: three hundred thirty-two dollars on average. And across everyone, that adds up to roughly twenty-seven billion dollars."),
 (14, "The drawer", "And it's not just sitting there safely. Thirty-four percent of people said they'd lost money on a gift card. Twenty percent let one expire. Seventeen percent lost the card. Twelve percent had the store close before they used it."),
 (15, "The drawer", "Why does this happen? Because a gift card doesn't feel like money. It's a small piece of plastic for one store, so it gets saved for the right moment. And the right moment never comes."),
 (21, "Breakage", "Now here's the part most people never see. When you buy a gift card, the store gets your cash today. But it can't call that money revenue yet."),
 (22, "Breakage", "On its books, an unspent gift card is a debt. The company owes you coffee, or clothes, or groceries. Accountants call it a liability. It only turns into revenue when you spend it."),
 (23, "Breakage", "Unless you never do. Companies look at their own history, estimate how much of every card will never be redeemed, and record that slice as revenue anyway. The industry has a name for it: breakage."),
 (24, "Breakage", "Starbucks is the textbook case. At the end of September twenty twenty-five, it was holding about one point seven five billion dollars in stored value cards and loyalty balances."),
 (25, "Breakage", "In its last fiscal year, Starbucks recorded about two hundred twenty-two million dollars of breakage revenue. The year before, about two hundred eight million. That's money people loaded onto cards, and never used."),
 (26, "Breakage", "Target was holding about one point two billion dollars in gift card balances at the start of twenty twenty-six. It doesn't publish a breakage number. It just says a small and relatively stable percentage of gift cards will never be redeemed."),
 (27, "Breakage", "And until you do spend it, all of that money works for the company. It's cash in hand, with no interest owed to you. A loan from customers, at zero percent."),
 (31, "Why stores love them", "So it's no surprise gift cards are everywhere. One industry estimate puts the US gift and incentive card market at about two hundred thirty-four billion dollars a year."),
 (32, "Why stores love them", "And people genuinely want them. This holiday season, the National Retail Federation says forty-seven percent of shoppers want gift cards. That's the top item on wish lists."),
 (33, "Why stores love them", "Last year, holiday shoppers were expected to spend about twenty-nine billion dollars on gift cards alone."),
 (34, "Why stores love them", "Then there are the Visa and Mastercard gift cards that work anywhere. Those often come with a fee just to buy them. A fifty dollar card can cost five ninety-five extra at the register. That's almost twelve percent before anyone spends a cent."),
 (35, "Why stores love them", "And watch the bonus cards. Buy a fifty dollar gift card, get a ten dollar card free. That free card is a promotional card, so the federal five-year rule we'll get to in a minute doesn't cover it. Read the back: many expire within weeks."),
 (36, "Why stores love them", "So the bonus has a job. It brings you back into the store in January, with a deadline. And if you miss the deadline, the store keeps the ten dollars, and the fifty."),
 (41, "The rules", "So what protects you? In the US, there's a federal floor, from the twenty-oh-nine Credit CARD Act."),
 (42, "The rules", "Store gift cards and general purpose prepaid gift cards can't expire for at least five years from the day they were issued, or the last time money was loaded on them."),
 (43, "The rules", "And a card can only charge an inactivity fee after twelve months with no use. One fee a month at most, and it has to be printed on the card. Promotional cards, the free twenty-five dollar card with a purchase, aren't covered."),
 (44, "The rules", "Some states go further. In California, if a card has less than fifteen dollars left, you can ask for it in cash. That threshold went up from ten dollars in April twenty twenty-six."),
 (45, "The rules", "And companies do get caught on this. In October twenty twenty-five, Chipotle agreed to a two hundred forty-six thousand dollar settlement in California over cashing out small gift card balances."),
 (51, "When the store dies", "But the law can't help you with the first way a gift card goes to zero overnight. The store closes."),
 (52, "When the store dies", "In twenty twenty-five alone, Joann stopped taking gift cards in February. Forever 21 and Big Lots stopped as they shut down. Rite Aid stopped honoring them in June."),
 (53, "When the store dies", "When a retailer goes bankrupt, the people holding its gift cards are unsecured creditors. They're near the back of the line, behind lenders and suppliers. Usually, they get nothing."),
 (54, "When the store dies", "That's the hidden risk of a gift card. It's a loan to one company, and you're trusting that company to still be around when you finally use it."),
 (61, "Scams and draining", "The second way a card goes to zero is fraud. And here, gift cards have a dark reputation."),
 (62, "Scams and draining", "Scammers love them, because they're fast and hard to trace. In twenty twenty-five, people aged sixty and older reported losing a hundred thirty-nine million dollars that they paid with gift cards. Up twelve percent in a year."),
 (63, "Scams and draining", "The script is almost always the same. Someone pretending to be the government, tech support, or a romantic partner asks you to buy cards and read them the numbers. No real agency, and no real company, will ever ask you to pay that way."),
 (64, "Scams and draining", "Then there's card draining. Thieves open the packaging on the rack, copy the numbers, and reseal it. When someone buys the card and loads it, the money gets spent before the gift is even opened."),
 (65, "Scams and draining", "In Texas, police arrested three men over a card cloning scheme that took an estimated fourteen million dollars. Eleven states passed new gift card fraud laws in twenty twenty-five."),
 (66, "Scams and draining", "And in November, San Francisco's city attorney settled with InComm, the company behind Vanilla gift cards, over drained cards. Californians whose cards were drained can claim refunds until February nineteenth, twenty twenty-seven."),
 (71, "Where the money goes", "So where does all that unspent money end up? Mostly, with the company. As breakage, it becomes revenue, and eventually profit."),
 (72, "Where the money goes", "In some states, part of it can be claimed by the state as unclaimed property, after years without use. But most states exempt gift cards, or let the store keep it."),
 (73, "Where the money goes", "Either way, the one place it almost never goes is back to the person it was meant for."),
 (81, "The one number", "So here's the number to remember. Two hundred forty-four."),
 (82, "The one number", "Two hundred forty-four dollars. That's the average unused gift card balance per American adult in Bankrate's survey. For a lot of people, that's a grocery bill, sitting in a drawer."),
 (91, "What to do", "Here's how to get it back. One. Tonight, empty the drawer. Check every card's balance on the website printed on the card itself, not a search result. Then add the ones you'll use to your phone's wallet or the store's app, so they come with you."),
 (92, "What to do", "Two. Spend the small balances first. If you're in California and a card has under fifteen dollars, ask the cashier for it in cash. Other states have their own rules, so ask."),
 (93, "What to do", "Three. Don't want it? Sell it. Gift card exchange sites typically pay around seventy to ninety percent of the balance. Eighty cents on the dollar beats zero."),
 (94, "What to do", "Four. When you buy one, take it from behind the counter or buy it online from the brand itself. Check the packaging, keep the receipt, and register the card if you can. And skip the fee-loaded Visa cards. Cash or a direct transfer is the gift that never expires."),
 (95, "What to do", "And five. Never, ever pay a bill, a fine, or a stranger with a gift card. If anyone asks you to, it's a scam. Report it at report fraud dot f t c dot gov."),
 (101, "Next: year-end audit", "Next Sunday: the year-end money audit. Ten minutes, before December thirty-first, to find the money your accounts, benefits and subscriptions are about to keep."),
 (102, "Next: year-end audit", "Until then, if you missed it, watch last week's episode on the fees hiding in your bank account. It's right here. I'm The Cost Nerd. The price tag never tells the whole story."),
]
SHORTS = [
 (1, "Promo A: the $27 billion drawer", "Americans are sitting on twenty-seven billion dollars in gift cards they haven't used."),
 (2, "Promo A: the $27 billion drawer", "In a Bankrate survey, forty-three percent of adults had at least one. The average was two hundred forty-four dollars a person. That's more than double three years earlier."),
 (3, "Promo A: the $27 billion drawer", "And a third of people have already lost money on one: it expired, they lost it, or the store closed."),
 (4, "Promo A: the $27 billion drawer", "The fix: tonight, empty the drawer and check every balance on the site printed on the card."),
 (5, "Promo A: the $27 billion drawer", "Where the money goes when nobody spends it: the full episode, above."),
 (11, "Promo B: Starbucks breakage", "Starbucks made two hundred twenty-two million dollars last year from gift card money nobody spent."),
 (12, "Promo B: Starbucks breakage", "It holds about one point seven five billion dollars on cards and in its app. Every year, it estimates how much will never be used, and books it as revenue."),
 (13, "Promo B: Starbucks breakage", "It's called breakage. And it's legal. The company just has to wait, and you have to forget."),
 (14, "Promo B: Starbucks breakage", "So don't forget. Add the card to your app today, and spend it down."),
 (15, "Promo B: Starbucks breakage", "How every store profits from the cards we forget: the full episode, above."),
 (21, "Episode 8 teaser: year-end audit", "On December thirty-first, some of your money just disappears."),
 (22, "Episode 8 teaser: year-end audit", "If your employer's health FSA has a carryover, only six hundred eighty dollars can roll into next year. The rest can be gone."),
 (23, "Episode 8 teaser: year-end audit", "That's just one of them. The ten-minute year-end money audit: next Sunday."),
]
if __name__ == "__main__":
    os.makedirs(f"{D}/out", exist_ok=True)
    for name, L in (("ep07-main", MAIN), ("ep07-shorts", SHORTS)):
        json.dump([{"id": i, "chapter": c, "text": t} for i, c, t in L], open(f"{D}/out/thecostnerd-{name}-lines.json", "w"), indent=1, ensure_ascii=False)
        w = sum(len(t.split()) for _, _, t in L); print(name, len(L), "lines", w, "words", f"~{w/150:.1f} min")
    for rng in ((1, 9), (11, 19), (21, 29)):
        print(rng, sum(len(t.split()) for i, _, t in SHORTS if rng[0] <= i <= rng[1]), "words")
