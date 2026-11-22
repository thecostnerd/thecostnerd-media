"""Writes Episode 5 [Upload Details].txt files + Community post text."""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); O = sys.argv[1]
meta = json.load(open(os.path.join(D, "out/mo_main-meta.json")))
chap = "\n".join(f"{a} {b}" for a, b in meta["chapters"]); mins = meta["total"] / 60
MAIN = f"""EPISODE 5 · WHY IS RENT SO EXPENSIVE? · UPLOAD DETAILS
Draft built Sun Nov 22, 2026 from a SILENT draft. Chapter times are estimates; re-run after Kokoro narration.

SCHEDULE (US standard time)
Main long-form ........ Sun Dec 6, 10:00 AM ET · 7:00 AM PT · Sun Dec 6, 11:00 PM PHT
Community post ........ Sun Dec 6, 12:00 PM ET · 9:00 AM PT · Mon Dec 7, 1:00 AM PHT (day change)
Short - Promo A ....... Sun Dec 6, 2:00 PM ET · 11:00 AM PT · Mon Dec 7, 3:00 AM PHT (day change)
Short - Promo B ....... Mon Dec 7, 12:00 PM ET · 9:00 AM PT · Tue Dec 8, 1:00 AM PHT (day change)
Short - Ep 6 teaser ... Wed Dec 9, 12:00 PM ET · 9:00 AM PT · Thu Dec 10, 1:00 AM PHT (day change)
Already built (Ep 4 package): Ep 5 teaser "Your Landlord Might Not Pick Your Rent", Wed Dec 2, 12:00 PM ET.

A/B TEST (YouTube Studio > Test & Compare, title + thumbnail, winner by watch time)
A  Your Landlord Didn't Pick Your Rent. Software Did.   + Software Set Your Rent [Thumbnail A - Red].png             (surprise/outrage)
B  Rent Is Up 30%. Paychecks Are Up 9%. Why?             + Rent Up 30 Percent Pay Up 9 Percent [Thumbnail B - Paper].png (curiosity)
C  Landlords Paid $360 Million Over This Rent Software   + Landlords Paid 360 Million to Renters [Thumbnail C - Specs].png (desire)
Payoffs: A by 0:20 (the renewal notice + "it came from software"); B at the 30%/9% bars (~1:15, also teased in the cold open); C at the money chapter (~4:30) and promised in the cold open ("a settlement claim with a real deadline").

DESCRIPTION
Why is rent so expensive? One Seattle tenant's rent was set to jump 33% in a year, and the number came from software.

RealPage's pricing software, the Justice Department lawsuit, the $359.9 million renters' settlement, the cities and states that banned rent algorithms, and the bigger forces behind rent: the housing shortage, building costs, mortgage rates and junk fees. The one number: $210, what the typical renter earning under $30,000 has left each month after rent.

CHAPTERS
{chap}

WHAT TO DO
1. Negotiate at renewal: vacancy is ~7% and 4 in 10 listings offer concessions. Bring a competing listing.
2. If you rented at a RealPage-licensed property (Oct 2018–Nov 2025), file a claim at RealPageRentalSettlement.com by Jan 29, 2027.
3. Ask for the all-in monthly price in writing, every mandatory fee included.
4. Check local rules: algorithm bans (SF, Philadelphia, Minneapolis, Seattle, Jersey City, NY, CA, NJ) and all-in rent laws (Colorado). Report hidden fees to your state attorney general.
5. Compare the real cost of a lease: total ÷ 12.

WATCH NEXT
The Price You See Is Never the Price You Pay (Episode 4, Hidden Fees)

SOURCES
- ProPublica, Oct 15, 2022 (YieldStar, Seattle renewal, "as many as 90%")
- US DOJ v. RealPage: complaint Aug 23, 2024; amended Jan 7, 2025; settlement Nov 24, 2025 (approved 2026)
- In re RealPage renters' class action: class counsel release Jul 21, 2026; final approval Oct 2026
- Harvard JCHS: America's Rental Housing 2026; State of the Nation's Housing 2026
- Apartment List (Oct 2026); Zillow rent report (Oct 2026); Freddie Mac PMMS (Nov 19, 2026); NAR (Nov 5, 2026); CRS (Dec 2025); NMHC/CoStar (Oct 2025)
- FTC v. Invitation Homes (Sep 2024); FTC & Colorado v. Greystar (Dec 2025); Colorado HB25-1090
- City/state algorithm bans: SF.gov, NY Governor, NJ Governor, Davis Polk (CA AB 325)

Example prices are illustrative. General information, not financial or legal advice.

The Cost Nerd: the price tag never tells the whole story. New investigation every Sunday.

#rent #housing #thecostnerd

TAGS (24)
why is rent so expensive, rent prices, RealPage, RealPage lawsuit, RealPage settlement, rent algorithm, YieldStar, algorithmic pricing, DOJ RealPage, rent price fixing, RealPage class action claim, housing shortage, rent increase, renters, cost burdened renters, Harvard JCHS, rent concessions, negotiate rent, junk fees rent, Greystar, apartment fees, housing affordability, The Cost Nerd, thecostnerd

PINNED COMMENT
How much did your rent go up at your last renewal, and did you push back? I'm curious whether anyone got a free month or a smaller increase just by asking. Drop the number (and your city if you like).

END SCREEN (last 20 s): Watch next = Episode 4, Hidden Fees (left, video element) + Subscribe. Final line points at it.
PLAYLIST: Why Is It So Expensive?
CATEGORY: Education · LANGUAGE: English · CAPTIONS: upload the English SRT
FILES: Your Landlord Did Not Pick Your Rent - Why Rent Is So Expensive [Longform].mp4 / [Longform Subs].srt
LENGTH: silent draft {mins:.1f} min (target 10–16 min)
"""
SH = {
 "Software Told Landlords Take 50 Not 10 [Short - Promo A]": ("Sun Dec 6, 2:00 PM ET · 11:00 AM PT · Mon Dec 7, 3:00 AM PHT",
   ["Software Told Landlords: Take $50, Not $10", "Your Rent Raise Came From an Algorithm", "Landlords Accepted Up to 90% of Its Prices"],
   "Per the DOJ's lawsuit, RealPage's rival data could show a landlord when it might take a $50 increase instead of $10. Full episode: Why Is Rent So Expensive? (Related video).\nSources: DOJ v. RealPage (2024–2025); ProPublica (2022).\n#shorts #rent #realpage"),
 "Landlords Owe Renters 360 Million [Short - Promo B]": ("Mon Dec 7, 12:00 PM ET · 9:00 AM PT · Tue Dec 8, 1:00 AM PHT",
   ["Landlords Owe Renters $360 Million", "Rented Since 2018? Check This Deadline", "The RealPage Claim Deadline Is Jan 29, 2027"],
   "37 landlord settlements, $359.9M, in the RealPage renters' class action. Renters at RealPage-licensed properties (Oct 2018–Nov 2025) can claim at RealPageRentalSettlement.com by Jan 29, 2027. Full episode: Related video.\nSource: class counsel release (Jul 21, 2026).\n#shorts #rent #classaction"),
 "Your Bank Charges 35 for a 5 Coffee [Short - Episode 6 Teaser]": ("Wed Dec 9, 12:00 PM ET · 9:00 AM PT · Thu Dec 10, 1:00 AM PHT",
   ["Your Bank Charges $35 for a $5 Coffee", "Banks Made $5.8 Billion From This Fee", "The $5 Overdraft Cap Was Thrown Out"],
   "Overdraft fees: big banks made about $5.8B from overdraft and NSF fees in 2023. Full investigation this Sunday (Episode 6). Related video: Why Is Rent So Expensive? (Episode 5) until Ep 6 is live.\nSource: CFPB (Apr 2024). Example prices.\n#shorts #overdraft #bankfees"),
}
open(os.path.join(O, "Your Landlord Did Not Pick Your Rent [Upload Details].txt"), "w").write(MAIN)
for stem, (when, titles, desc) in SH.items():
    base = stem[:stem.index(" [")]
    open(os.path.join(O, f"{base} [Upload Details].txt"), "w").write(f"""{stem.upper()} · UPLOAD DETAILS
SCHEDULE: {when}
TITLES (≤60 chars; upload #1, track winners across weeks; Shorts can't be A/B tested natively)
""" + "\n".join(f"{i}. {t}  ({len(t)})" for i, t in enumerate(titles, 1)) + f"""
THUMBNAILS: {base} [Short Thumbnail 1/2/3 - ...].png (custom Shorts thumbnails need Partner Program access)
DESCRIPTION:
{desc}
RELATED VIDEO: Episode 5 main (Why Is Rent So Expensive?)
FILES: {stem}.mp4 + .srt
""")
COMM = """Since 2001, after inflation, US rents rose 30%. Renters' incomes rose 9%.

For renters earning under $30,000 a year, that gap leaves about $210 a month for everything else after rent, down from $410 in 2019.

Learn more about why rent got so expensive, the software that told landlords what to charge, and the five moves renters can make (including a settlement claim deadline), in the new video: [link to Episode 5]

Source: Harvard Joint Center for Housing Studies, America's Rental Housing 2026 and State of the Nation's Housing 2026."""
open(os.path.join(O, "Rent Up 30 Percent Pay Up 9 Percent [Community Post Text].txt"), "w").write(COMM)
print("ok", round(mins, 1))
