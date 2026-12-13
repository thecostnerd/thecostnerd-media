"""Writes Episode 8 [Upload Details].txt + Community post text. python3 upload_details.py <out_dir> <main-meta.json>"""
import json, os, sys
O = sys.argv[1]; meta = json.load(open(sys.argv[2]))
chap = "\n".join(f"{a} {b}" for a, b in meta["chapters"]); mins = meta["total"] / 60
MAIN = f"""EPISODE 8 · THE YEAR-END MONEY AUDIT · UPLOAD DETAILS
Draft built Sun Dec 13, 2026 from a SILENT draft. Chapter times are estimates; re-run after Kokoro narration.

SCHEDULE (US standard time)
Main long-form ........ Sun Dec 27, 10:00 AM ET · 7:00 AM PT · Sun Dec 27, 11:00 PM PHT
Community post ........ Sun Dec 27, 12:00 PM ET · 9:00 AM PT · Mon Dec 28, 1:00 AM PHT (day change)
Short - Promo A ....... Sun Dec 27, 2:00 PM ET · 11:00 AM PT · Mon Dec 28, 3:00 AM PHT (day change)
Short - Promo B ....... Mon Dec 28, 12:00 PM ET · 9:00 AM PT · Tue Dec 29, 1:00 AM PHT (day change)
Short - Ep 9 teaser ... Wed Dec 30, 12:00 PM ET · 9:00 AM PT · Thu Dec 31, 1:00 AM PHT (day change)
Already built (Ep 7 package): Ep 8 teaser "On Dec 31, Some of Your Money Disappears", Wed Dec 23, 12:00 PM ET.
Timing note: the video goes live 4 days before Dec 31, so the script says "Thursday" for Dec 31. Keep this slot; a later date breaks the deadlines.

A/B TEST (YouTube Studio > Test & Compare, title + thumbnail, winner by watch time)
A  $404 Disappears From Your Account on Dec 31    + 404 Dollars Disappears on December 31 [Thumbnail A - Red].png        (fear)
B  Do These 10 Money Checks Before December 31    + Do These 10 Money Checks Before December 31 [Thumbnail B - Paper].png (urgency)
C  Your FSA Money Expires Thursday. Check It Now. + Your FSA Money Expires Thursday [Thumbnail C - Specs].png             (surprise)
Payoffs: A at 0:00–0:20 (Dec 31 + $404 average FSA forfeit); B promised at ~0:35 ("ten checks, about ten minutes"), delivered chapter by chapter; C paid at Check 1 (~1:00).

DESCRIPTION
On December 31, some of your money is set to disappear. The year-end money audit: 10 checks in about 10 minutes, before the deadline.

About 40% of health FSA holders forfeited money in 2024, $404 on average. We go through the deadlines that actually cost people money: the FSA cliff ($680 max carryover), your last 401(k) paycheck (2026 limit $24,500; 2027 limit $25,500), the new 2026 donation deduction for people who don't itemize ($1,000 / $2,000), tax-loss harvesting and RMDs, forgotten subscriptions, unused gift cards, holiday credit card debt, unclaimed money and free weekly credit reports. The one number: $404.

CHAPTERS
{chap}

WHAT TO DO
1. Before Dec 31: check your FSA balance and whether your plan has a carryover or grace period. Spend what you'd lose.
2. Ask payroll about one last 401(k) contribution; set your 2027 percentage for the $25,500 limit. (IRA/HSA for 2026: until Apr 15, 2027.)
3. Give cash to a public charity by Dec 31 and keep the receipt: deductible up to $1,000 ($2,000 joint) even without itemizing, from tax year 2026.
4. Cancel one unused subscription tonight; put every gift card in your phone.
5. Set a fixed automatic payment on holiday card debt; search MissingMoney.com; pull your free weekly credit reports at AnnualCreditReport.com.

WATCH NEXT
$27 Billion in Gift Cards Nobody Spent (Episode 7)

SOURCES
- IRS Rev. Proc. 2025-32 via Mercer (Oct 13, 2025): FSA limit $3,400, carryover $680; IRS IR-2019-184 (carryover or grace period)
- EBRI FSA study (Oct 15, 2026) via PSCA (Oct 22, 2026): 40% forfeited in 2024, $404 average
- IRS IR-2025-111 (Nov 13, 2025) and IR-2026-136 / Notice 2026-66 (Nov 12, 2026): 401(k) and IRA limits
- Rev. Proc. 2025-19 via Journal of Accountancy (May 2025): HSA limits
- One Big Beautiful Bill Act (Jul 4, 2025): Fidelity Charitable; Thomson Reuters (Nov 11, 2025)
- IRS Topic 409; IRS Publication 590-B
- C+R Research subscription survey (2022); CNET survey via WFSB (Jul 16, 2026); Jones Day on the FTC click-to-cancel rule (May 2026)
- Bankrate gift card survey (Sept 23, 2024)
- LendingTree holiday debt survey (Dec 22, 2025); Federal Reserve G.19 (Dec 7, 2026); payoff math ours
- NAUPA via Fox5 NY (Mar 13, 2026); FTC (Oct 13, 2023): free weekly credit reports

Example prices are illustrative. General information, not tax, financial or legal advice; check your own plan and a tax professional.

The Cost Nerd: the price tag never tells the whole story. New investigation every Sunday.

#yearend #moneytips #thecostnerd

TAGS (24)
year end money checklist, year end financial checklist, FSA use it or lose it, FSA carryover 2027, FSA deadline December 31, 401k limit 2027, 401k contribution deadline, IRA deadline 2026, charitable deduction 2026, standard deduction donation, One Big Beautiful Bill charity, tax loss harvesting, RMD deadline, cancel subscriptions, unused gift cards, holiday debt, credit card interest, unclaimed money, MissingMoney, free credit report weekly, personal finance, money tips, The Cost Nerd, thecostnerd

PINNED COMMENT
Which check surprised you? I didn't know the new donation break covers people who don't itemize until I read the law. Tell me which one you're doing tonight, and how much it saved you.

END SCREEN (last 20 s): Watch next = Episode 7, $27 Billion in Gift Cards Nobody Spent (left, video element) + Subscribe. Final line points at it.
PLAYLIST: Banks, Credit Cards & Debt
CATEGORY: Education · LANGUAGE: English · CAPTIONS: upload the English SRT
FILES: 404 Dollars Disappears on December 31 - The Year-End Money Audit [Longform].mp4 / [Longform Subs].srt
LENGTH: silent draft {mins:.1f} min (target 10–16 min; real Kokoro timing decides)
"""
SH = {
 "promoA": ("40 PERCENT LOST FSA MONEY - AVERAGE 404 DOLLARS [SHORT - PROMO A]", "Sun Dec 27, 2:00 PM ET · 11:00 AM PT · Mon Dec 28, 3:00 AM PHT",
  ["40% Lost Their FSA Money. Average: $404", "Your FSA Money Expires Dec 31", "Use It or Lose It: The $680 FSA Rule"],
  "About 40% of health FSA holders forfeited money in 2024, $404 on average (EBRI). Up to $680 can carry into 2027 if your plan allows. Full year-end audit: Related video.\nSources: EBRI via PSCA (Oct 2026); IRS Rev. Proc. 2025-32.\n#shorts #fsa #yearend",
  "40 Percent Lost FSA Money - Average 404 Dollars"),
 "promoB": ("DO NOT ITEMIZE - YOUR DONATIONS NOW CUT YOUR TAXES [SHORT - PROMO B]", "Mon Dec 28, 12:00 PM ET · 9:00 AM PT · Tue Dec 29, 1:00 AM PHT",
  ["Don't Itemize? Your Donations Now Count", "The New $1,000 Donation Tax Break", "Give by Dec 31 to Get This Tax Break"],
  "From tax year 2026, people who take the standard deduction can deduct cash gifts to qualifying charities: up to $1,000 single, $2,000 married filing jointly (not donor-advised funds). Full episode: Related video. General information, not tax advice.\nSources: One Big Beautiful Bill Act (2025) via Fidelity Charitable; Thomson Reuters.\n#shorts #taxes #charity",
  "Do Not Itemize - Your Donations Now Cut Your Taxes"),
 "teaser9": ("GYM MEMBERS PAID 17 DOLLARS A VISIT [SHORT - EPISODE 9 TEASER]", "Wed Dec 30, 12:00 PM ET · 9:00 AM PT · Thu Dec 31, 1:00 AM PHT",
  ["Gym Members Paid $17 a Visit", "Paying Not to Go to the Gym", "Why Gyms Love January"],
  "In a classic study, members on $70+/month contracts went about 4 times a month: over $17 a visit, when a 10-visit pass cost $10. How gyms profit from no-shows: next Sunday (Episode 9). Related video: Episode 8 until Ep 9 is live.\nSource: DellaVigna & Malmendier, American Economic Review (2006).\n#shorts #gym #money",
  "Gym Members Paid 17 Dollars a Visit"),
}
COMMUNITY = """About 40% of people with a health FSA lost money at the end of the plan year in 2024. The average amount forfeited: $404.

If your plan has a carryover, only up to $680 can roll into 2027. Some plans offer a grace period into March instead, and some offer neither.

Learn more about the 10 year-end money checks to do before December 31 (FSA, your last 401(k) paycheck, the new donation tax break, subscriptions, holiday debt and more) in the new video: [link to Episode 8]

Sources: EBRI via PSCA (Oct 2026); IRS Rev. Proc. 2025-32 via Mercer."""
open(os.path.join(O, "404 Dollars Disappears on December 31 [Upload Details].txt"), "w").write(MAIN)
allt = [MAIN]
for k, (head, sched, titles, desc, stem) in SH.items():
    t = f"{head} · UPLOAD DETAILS\nSCHEDULE: {sched}\nTITLES (≤60 chars; upload #1, track winners across weeks; Shorts can't be A/B tested natively)\n" + "\n".join(f"{i}. {x}  ({len(x)})" for i, x in enumerate(titles, 1)) + f"\nTHUMBNAILS: {stem} [Short Thumbnail 1/2/3 - ...].png (custom Shorts thumbnails need Partner Program access)\nDESCRIPTION:\n{desc}\nRELATED VIDEO: Episode 8 main (The Year-End Money Audit)\nFILES: {stem} [Short - {head.split('[SHORT - ')[1].rstrip(']').title()}].mp4 + .srt\n"
    open(os.path.join(O, f"{stem} [Upload Details].txt"), "w").write(t); allt.append(t)
open(os.path.join(O, "Community Post Text.txt"), "w").write(COMMUNITY); allt.append("COMMUNITY POST (Sun Dec 27, 12:00 PM ET · Mon Dec 28, 1:00 AM PHT)\n" + COMMUNITY)
open(os.path.join(O, "upload-details-all.txt"), "w").write("\n\n".join(allt)); print("ok", f"{mins:.1f} min")
