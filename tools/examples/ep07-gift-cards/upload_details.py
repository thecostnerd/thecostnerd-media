"""Writes Episode 7 [Upload Details].txt files + Community post text. python3 upload_details.py <out_dir> <main-meta.json>"""
import json, os, sys
O = sys.argv[1]; meta = json.load(open(sys.argv[2]))
chap = "\n".join(f"{a} {b}" for a, b in meta["chapters"]); mins = meta["total"] / 60
MAIN = f"""EPISODE 7 · GIFT CARDS: THE BILLIONS NOBODY SPENDS · UPLOAD DETAILS
Draft built Sun Dec 6, 2026 from a SILENT draft. Chapter times are estimates; re-run after Kokoro narration.

SCHEDULE (US standard time)
Main long-form ........ Sun Dec 20, 10:00 AM ET · 7:00 AM PT · Sun Dec 20, 11:00 PM PHT
Community post ........ Sun Dec 20, 12:00 PM ET · 9:00 AM PT · Mon Dec 21, 1:00 AM PHT (day change)
Short - Promo A ....... Sun Dec 20, 2:00 PM ET · 11:00 AM PT · Mon Dec 21, 3:00 AM PHT (day change)
Short - Promo B ....... Mon Dec 21, 12:00 PM ET · 9:00 AM PT · Tue Dec 22, 1:00 AM PHT (day change)
Short - Ep 8 teaser ... Wed Dec 23, 12:00 PM ET · 9:00 AM PT · Thu Dec 24, 1:00 AM PHT (day change)
Already built (Ep 6 package): Ep 7 teaser, Wed Dec 16, 12:00 PM ET. FIX BEFORE UPLOAD: it says $21B (Bankrate 2020); use $27B (Bankrate 2024).

A/B TEST (YouTube Studio > Test & Compare, title + thumbnail, winner by watch time)
A  $27 Billion in Gift Cards Nobody Spent        + 27 Billion in Gift Cards Nobody Spent [Thumbnail A - Red].png          (surprise)
B  Starbucks Kept $222M of Gift Card Money       + Starbucks Kept 222 Million of Gift Card Money [Thumbnail B - Paper].png (outrage)
C  Why Your Gift Card Can Suddenly Be Worth $0   + Your Gift Card Can Hit Zero Overnight [Thumbnail C - Specs].png         (fear)
Payoffs: A at 0:00–0:20 ($27B); B in the cold open (~0:25, $222M breakage); C promised in the cold open ("two ways a gift card can go to zero"), paid at "When the store dies" and "Scams" chapters.

DESCRIPTION
Americans are sitting on about $27 billion in unused gift cards. Where does that money go? Gift card breakage, explained.

Starbucks holds about $1.75 billion of customers' money on cards and in its app, and booked $222 million of it as revenue last year. We break down how much is sitting in our drawers, how "breakage" turns forgotten cards into profit, why stores love bonus cards, the federal 5-year rule and California's new $15 cash-out rule, the two ways a gift card can hit $0 overnight (bankruptcy and fraud), and where unspent money ends up. The one number: $244, the average unused balance per adult.

CHAPTERS
{chap}

WHAT TO DO
1. Empty the drawer: check balances on the site printed on each card; add cards to your phone wallet or the store's app.
2. Spend small balances first; in California, ask for cash on balances under $15.
3. Sell cards you won't use (exchange sites typically pay ~70–90%).
4. Buy cards from behind the counter or the brand's own site; check packaging, keep the receipt; skip fee-loaded prepaid Visa cards.
5. Never pay anyone with a gift card. Report scams at ReportFraud.ftc.gov.

WATCH NEXT
The Fees Hiding in Your Bank Account (Episode 6)

SOURCES
- Bankrate gift card survey (YouGov, Aug 19–21, 2024), published Sept 23, 2024
- Starbucks Form 10-K, fiscal year ended Sept 28, 2025 (stored value liability; breakage revenue)
- Target Form 10-K, fiscal 2025 (gift card liability, Jan 31, 2026)
- Research and Markets, US Gift and Incentive Card Market report (GlobeNewswire, Mar 12, 2025), estimate
- National Retail Federation holiday surveys (Oct 20, 2026; Dec 11, 2025)
- Regulation E, 12 CFR 1005.20 (Credit CARD Act of 2009)
- California SB 22 / Civil Code 1749.5 (Morgan Lewis, Mar 23, 2026); Chipotle settlement (Oct 2025)
- Joann (CBS, Mar 13, 2025); Rite Aid (6abc, Jun 5, 2025); Forever 21, Big Lots (KSL, Apr 25, 2025)
- FTC, Protecting Older Consumers report (Oct 19, 2026)
- Texas cloning scheme (Money Talks News, Dec 2025); state fraud laws (ICSC, Dec 18, 2025)
- People v. InComm restitution settlement (Top Class Actions, Nov 20, 2026)
- Prepaid Visa gift card purchase fee (retailer listing, Dec 2026); gift card resale rates (The Penny Hoarder, 2026)

Example prices are illustrative. General information, not financial or legal advice.

The Cost Nerd: the price tag never tells the whole story. New investigation every Sunday.

#giftcards #money #thecostnerd

TAGS (23)
gift cards, unused gift cards, gift card breakage, what happens to unused gift cards, do gift cards expire, gift card laws, gift card cash out california, Starbucks gift card, Starbucks breakage, gift card scams, gift card draining, Vanilla gift card, gift card bankruptcy, Joann gift cards, sell gift cards, gift card balance, holiday gift cards, CARD Act gift cards, personal finance, money tips, consumer rights, The Cost Nerd, thecostnerd

PINNED COMMENT
Honest count: how many gift cards are in your drawer right now, and what's the oldest one? I found one from a store that doesn't exist anymore. Tell me yours.

END SCREEN (last 20 s): Watch next = Episode 6, The Fees Hiding in Your Bank Account (left, video element) + Subscribe. Final line points at it.
PLAYLIST: How They Make Money
CATEGORY: Education · LANGUAGE: English · CAPTIONS: upload the English SRT
FILES: 27 Billion in Gift Cards Nobody Spent - Where the Money Goes [Longform].mp4 / [Longform Subs].srt
LENGTH: silent draft {mins:.1f} min (target 10–16 min; real Kokoro timing decides)
"""
SH = {
 "27 Billion in Gift Cards Sitting in Drawers [Short - Promo A]": ("Sun Dec 20, 2:00 PM ET · 11:00 AM PT · Mon Dec 21, 3:00 AM PHT",
   ["$27 Billion in Gift Cards Nobody Spent", "The Average American Has $244 on Gift Cards", "Check Your Drawer Tonight. Seriously."],
   "Americans have about $27B in unused gift cards, vouchers and store credit; the average is $244 a person (Bankrate, 2024). Full episode: Gift Cards: The Billions Nobody Spends (Related video).\nSource: Bankrate survey (Sept 2024).\n#shorts #giftcards #money"),
 "Starbucks Made 222 Million From Cards Nobody Used [Short - Promo B]": ("Mon Dec 21, 12:00 PM ET · 9:00 AM PT · Tue Dec 22, 1:00 AM PHT",
   ["Starbucks Made $222M From Cards Nobody Used", "Your Forgotten Gift Card Is Someone's Revenue", "Breakage: The Legal Gift Card Profit"],
   "Starbucks booked about $222M of gift card breakage revenue in fiscal 2025 and holds about $1.75B in stored value and loyalty balances. Full episode: Related video.\nSource: Starbucks 10-K (FY2025).\n#shorts #starbucks #giftcards"),
 "On December 31 Some of Your Money Disappears [Short - Episode 8 Teaser]": ("Wed Dec 23, 12:00 PM ET · 9:00 AM PT · Thu Dec 24, 1:00 AM PHT",
   ["On Dec 31, Some of Your Money Disappears", "Only $680 of Your FSA Rolls Over", "The 10-Minute Year-End Money Audit"],
   "Health FSA carryover into 2027 is capped at $680 (if your plan offers it). The year-end money audit: next Sunday (Episode 8). Related video: Episode 7 until Ep 8 is live.\nSource: IRS Rev. Proc. 2025-32.\n#shorts #fsa #money"),
}
open(os.path.join(O, "27 Billion in Gift Cards Nobody Spent [Upload Details].txt"), "w").write(MAIN)
for stem, (when, titles, desc) in SH.items():
    base = stem[:stem.index(" [")]
    open(os.path.join(O, f"{base} [Upload Details].txt"), "w").write(f"""{stem.upper()} · UPLOAD DETAILS
SCHEDULE: {when}
TITLES (≤60 chars; upload #1, track winners across weeks; Shorts can't be A/B tested natively)
""" + "\n".join(f"{i}. {t}  ({len(t)})" for i, t in enumerate(titles, 1)) + f"""
THUMBNAILS: {base} [Short Thumbnail 1/2/3 - ...].png (custom Shorts thumbnails need Partner Program access)
DESCRIPTION:
{desc}
RELATED VIDEO: Episode 7 main (Gift Cards: The Billions Nobody Spends)
FILES: {stem}.mp4 + .srt
""")
COMM = """Americans are sitting on about $27 billion in gift cards, vouchers and store credit they haven't used.

The average unused balance was $244 per adult in 2024, up from $116 in 2021.

Learn more about where unspent gift card money goes, how stores book it as "breakage," and how to get every dollar back, in the new video: [link to Episode 7]

Source: Bankrate gift card survey (Aug 2024, published Sept 23, 2024)."""
open(os.path.join(O, "27 Billion Nobody Spent [Community Post Text].txt"), "w").write(COMM)
print("ok", round(mins, 1))
