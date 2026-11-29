"""Writes Episode 6 [Upload Details].txt files + Community post text."""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); O = sys.argv[1]; M = sys.argv[2]
meta = json.load(open(M))
chap = "\n".join(f"{a} {b}" for a, b in meta["chapters"]); mins = meta["total"] / 60
MAIN = f"""EPISODE 6 · THE FEES HIDING IN YOUR BANK ACCOUNT · UPLOAD DETAILS
Draft built Sun Nov 29, 2026 from a SILENT draft. Chapter times are estimates; re-run after Kokoro narration.

SCHEDULE (US standard time)
Main long-form ........ Sun Dec 13, 10:00 AM ET · 7:00 AM PT · Sun Dec 13, 11:00 PM PHT
Community post ........ Sun Dec 13, 12:00 PM ET · 9:00 AM PT · Mon Dec 14, 1:00 AM PHT (day change)
Short - Promo A ....... Sun Dec 13, 2:00 PM ET · 11:00 AM PT · Mon Dec 14, 3:00 AM PHT (day change)
Short - Promo B ....... Mon Dec 14, 12:00 PM ET · 9:00 AM PT · Tue Dec 15, 1:00 AM PHT (day change)
Short - Ep 7 teaser ... Wed Dec 16, 12:00 PM ET · 9:00 AM PT · Thu Dec 17, 1:00 AM PHT (day change)
Already built (Ep 5 package): Ep 6 teaser "Your Bank Charges $35 for a $5 Coffee", Wed Dec 9, 12:00 PM ET.

A/B TEST (YouTube Studio > Test & Compare, title + thumbnail, winner by watch time)
A  Your Bank Charged $102 for a $5 Coffee             + Your Bank Charged 102 for a 5 Coffee [Thumbnail A - Red].png      (outrage)
B  The $5 Overdraft Cap Vanished. Here's Why.         + The 5 Dollar Overdraft Cap Vanished [Thumbnail B - Paper].png     (curiosity)
C  Same Coffee: $34 Fee at One Bank, $0 at Another    + 34 Fee or 0 - Your Bank Decides [Thumbnail C - Specs].png         (desire)
Payoffs: A at 0:00–0:20 ($5 coffee, $34 × 3 = $102); B promised in the cold open, paid at "The $5 rule" (~4:10); C promised in the cold open ("banks that charge $0"), paid at "The banks that quit" (~6:00).

DESCRIPTION
Why your bank can charge $34 for a $5 coffee, up to three times a day. Overdraft fees, NSF fees, ATM fees and monthly fees explained, and how to stop paying them.

Overdraft fees hit a four-year high in Q3 2026: $1.6 billion in one quarter. We break down how overdraft works, who really pays, the "surprise" fees regulators called illegal, the $5 cap that was repealed before it started, the big banks that charge $0, and the invisible fee of a 0.39% savings account. The one number: $225, what a family that pays overdraft fees would have saved each year under the cap.

CHAPTERS
{chap}

WHAT TO DO
1. Turn off overdraft coverage for debit cards and ATMs (your bank needs your opt-in).
2. Set a low-balance alert and link savings for overdraft transfers.
3. If your bank still charges overdraft fees, compare banks that don't (Capital One, Citi, Ally, many credit unions and online banks).
4. Use in-network ATMs or cash back at checkout; switch to free checking or set up direct deposit to waive monthly fees.
5. Move idle savings to a high-yield account, and ask for a refund on recent fees.

WATCH NEXT
Why Is Rent So Expensive? (Episode 5)

SOURCES
- Bankrate Checking Account & ATM Fee Study, Sept 10, 2025
- Reuters/KBRA via IBTimes, Nov 13, 2026 (Q3 2026 overdraft fees)
- National Consumer Law Center issue brief, Jun 3, 2026 (FFIEC call reports; Financial Health Network)
- Motley Fool Money overdraft statistics, Sept 4, 2026 (FFIEC data; Chase and Bank of America fee terms)
- CFPB data spotlight, Apr 2024; CFPB v. Regions Bank, Sept 28, 2022; CFPB v. Wells Fargo, Dec 20, 2022
- CFPB overdraft rule (Dec 2024) and Congressional Review Act resolution (May 2025): Ballard Spahr, Senate Banking Committee, CRS
- Federal Reserve Regulation E opt-in rule (2010)
- FDIC national savings rate, Nov 2026 (FRED); online-bank APYs, Nov 28, 2026

Example prices are illustrative. General information, not financial or legal advice.

The Cost Nerd: the price tag never tells the whole story. New investigation every Sunday.

#bankfees #overdraft #thecostnerd

TAGS (24)
bank fees, overdraft fees, overdraft fee, how to avoid overdraft fees, NSF fee, ATM fees, checking account fees, monthly maintenance fee, CFPB overdraft rule, $5 overdraft cap, overdraft rule repealed, Chase overdraft fee, Bank of America overdraft, Capital One no overdraft fees, surprise overdraft fees, Regions Bank CFPB, Wells Fargo overdraft, high yield savings, savings account interest, opt out of overdraft, personal finance, banking tips, The Cost Nerd, thecostnerd

PINNED COMMENT
When was the last time your bank charged you a fee, and did you ask for it back? I'm curious how many people got a refund just by calling. Tell me the fee and what happened.

END SCREEN (last 20 s): Watch next = Episode 5, Why Is Rent So Expensive? (left, video element) + Subscribe. Final line points at it.
PLAYLIST: Banks, Credit Cards & Debt
CATEGORY: Education · LANGUAGE: English · CAPTIONS: upload the English SRT
FILES: Your Bank Charged 102 for a 5 Coffee - Bank Fees Explained [Longform].mp4 / [Longform Subs].srt
LENGTH: silent draft {mins:.1f} min (target 10–16 min; real Kokoro timing decides; if it lands under 10 min I'll add a chapter)
"""
SH = {
 "One Coffee 102 in Bank Fees [Short - Promo A]": ("Sun Dec 13, 2:00 PM ET · 11:00 AM PT · Mon Dec 14, 3:00 AM PHT",
   ["One $5 Coffee, $102 in Bank Fees", "Your Bank Can Charge $34. Three Times a Day.", "Turn Off This Setting Before Your Next Coffee"],
   "At Chase, an overdraft costs $34 per item, up to 3 a day. Banks collected $1.6B in overdraft fees in Q3 2026, the most in four years. Full episode: The Fees Hiding in Your Bank Account (Related video).\nSources: Bankrate (2025); Reuters/KBRA (Nov 2026). Example prices.\n#shorts #overdraft #bankfees"),
 "The 5 Dollar Overdraft Cap Was Thrown Out [Short - Promo B]": ("Mon Dec 14, 12:00 PM ET · 9:00 AM PT · Tue Dec 15, 1:00 AM PHT",
   ["The $5 Overdraft Cap Was Thrown Out", "This Rule Would Have Saved Families $225 a Year", "Capital One Charges $0. Why Doesn't Your Bank?"],
   "The CFPB's 2024 rule would have capped overdraft fees at $5 at big banks. Congress repealed it in May 2025 before it took effect. Full episode: Related video.\nSources: CFPB; NCLC (Jun 2026).\n#shorts #overdraft #cfpb"),
 "21 Billion in Gift Cards Nobody Spent [Short - Episode 7 Teaser]": ("Wed Dec 16, 12:00 PM ET · 9:00 AM PT · Thu Dec 17, 1:00 AM PHT",
   ["$21 Billion in Gift Cards Nobody Spent", "43% of Us Have a Gift Card We Forgot", "Who Keeps the Money on Unused Gift Cards?"],
   "Americans are sitting on about $21B in unspent gift cards. Where does it go? Full investigation next Sunday (Episode 7). Related video: Episode 6 until Ep 7 is live.\nSource: Bankrate survey (re-checked at Ep 7 lock).\n#shorts #giftcards #money"),
}
open(os.path.join(O, "Your Bank Charged 102 for a 5 Coffee [Upload Details].txt"), "w").write(MAIN)
for stem, (when, titles, desc) in SH.items():
    base = stem[:stem.index(" [")]
    open(os.path.join(O, f"{base} [Upload Details].txt"), "w").write(f"""{stem.upper()} · UPLOAD DETAILS
SCHEDULE: {when}
TITLES (≤60 chars; upload #1, track winners across weeks; Shorts can't be A/B tested natively)
""" + "\n".join(f"{i}. {t}  ({len(t)})" for i, t in enumerate(titles, 1)) + f"""
THUMBNAILS: {base} [Short Thumbnail 1/2/3 - ...].png (custom Shorts thumbnails need Partner Program access)
DESCRIPTION:
{desc}
RELATED VIDEO: Episode 6 main (The Fees Hiding in Your Bank Account)
FILES: {stem}.mp4 + .srt
""")
COMM = """At some big banks, being a few dollars short can cost $34 per overdraft, up to three times a day.

Example: a $5 coffee at a $0 balance, plus two more small charges the same day, can add up to $102 in fees at Chase's rates.

Learn more about how overdraft fees work, the $5 cap that was repealed, the big banks that charge $0, and five moves to stop paying bank fees, in the new video: [link to Episode 6]

Sources: Chase overdraft terms (via Motley Fool Money, Sept 2026); Bankrate Checking Account & ATM Fee Study (Sept 2025). Example prices."""
open(os.path.join(O, "5 Coffee 102 in Fees [Community Post Text].txt"), "w").write(COMM)
print("ok", round(mins, 1))
