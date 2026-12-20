"""Writes Episode 9 [Upload Details].txt + Community post text. python3 upload_details.py <out_dir> <main-meta.json>"""
import json, os, sys
O = sys.argv[1]; meta = json.load(open(sys.argv[2]))
chap = "\n".join(f"{a} {b}" for a, b in meta["chapters"]); mins = meta["total"] / 60
MAIN = f"""EPISODE 9 · HOW GYMS PROFIT FROM MEMBERS WHO NEVER SHOW UP · UPLOAD DETAILS
Draft built Sun Dec 20, 2026 from a SILENT draft. Chapter times are estimates; re-run after Kokoro narration.

SCHEDULE (US standard time)
Main long-form ........ Sun Jan 3, 10:00 AM ET · 7:00 AM PT · Sun Jan 3, 11:00 PM PHT
Community post ........ Sun Jan 3, 12:00 PM ET · 9:00 AM PT · Mon Jan 4, 1:00 AM PHT (day change)
Short - Promo A ....... Sun Jan 3, 2:00 PM ET · 11:00 AM PT · Mon Jan 4, 3:00 AM PHT (day change)
Short - Promo B ....... Mon Jan 4, 12:00 PM ET · 9:00 AM PT · Tue Jan 5, 1:00 AM PHT (day change)
Short - Ep 10 teaser .. Wed Jan 6, 12:00 PM ET · 9:00 AM PT · Thu Jan 7, 1:00 AM PHT (day change)
Already built (Ep 8 package): Ep 9 teaser "Gym Members Paid $17 a Visit", Wed Dec 30, 12:00 PM ET.
Timing note: goes live in the first week of January (peak gym sign-ups); the script says "It's January".

A/B TEST (YouTube Studio > Test & Compare, title + thumbnail, winner by watch time)
A  You Paid $17 for a Workout You Skipped        + You Paid 17 Dollars for a Workout You Skipped [Thumbnail A - Red].png   (ego/outrage)
B  Your Gym Has 7,000 Members and Room for 300   + Your Gym Has 7000 Members and Room for 300 [Thumbnail B - Paper].png    (surprise)
C  Gyms Make Money When You Don't Show Up        + Gyms Make Money When You Do Not Show Up [Thumbnail C - Specs].png       (curiosity)
Payoffs: A at 0:00–0:20 ($75 a month, 4 visits, $17.27 a visit); C at ~0:25 ("they are the business"); B promised in the cold open, paid at chapter 3 (~3:00).

DESCRIPTION
In a famous study, gym members paid $17.27 for every workout. How gyms profit from members who never show up, and how to never pay that much again.

Members on monthly contracts paid about $75 a month and went about 4 times, when a 10-visit pass cost $10 a visit. We follow the business model: Planet Fitness's ~20.8 million members across 2,896 clubs (about 7,200 per club, for a building that holds a few hundred), why about 60% of joins land in the first quarter, the $49 annual fee on top of the $15 plan ($229 a year), the FTC's lawsuit against LA Fitness over cancellations, Equinox's $600,000 New York settlement, and the click-to-cancel rule that was thrown out in 2025.

CHAPTERS
{chap}

WHAT TO DO
1. Find your price per visit: last month's fee + 1/12 of the annual fee, divided by your check-ins.
2. Compare it to a day pass, class pack or 10-visit card.
3. Put the annual fee date in your calendar with a 10-day reminder.
4. Cancel the way your contract says, get written confirmation, watch 2 statements, dispute late charges.
5. Before you join: ask the annual fee and date, how to cancel, and whether there's a pass to try first.

Watch next: The Year-End Money Audit (Episode 8).

SOURCES
DellaVigna & Malmendier, "Paying Not to Go to the Gym", American Economic Review (2006) · Planet Fitness Form 10-K FY2025 (Feb 2026) and Membership FAQ (Dec 2026) · Planet Fitness Q4 2025 earnings call (Feb 24, 2026) · NPR Planet Money (Dec 30, 2014) · Fortune (May 10, 2024) · LA Fitness offers page (Dec 2026) · NerdWallet (Oct 6, 2025) · FTC v. Fitness International (filed Aug 20, 2025; pending; allegations) · New York Attorney General (May 30, 2025) · 8th Circuit, Custom Communications v. FTC (Jul 8, 2025) · California AB 2863 · Health & Fitness Association (Apr 9, 2026) · Meta Q3 2026 results (Oct 21, 2026).

Example prices are illustrative. General information, not financial or legal advice.

The Cost Nerd: the price tag never tells the whole story. New investigation every Sunday.

#gym #planetfitness #thecostnerd

TAGS (22)
gym membership, how gyms make money, planet fitness business model, paying not to go to the gym, gym annual fee, planet fitness annual fee, how to cancel gym membership, LA Fitness FTC lawsuit, gym cancellation, click to cancel rule, new year gym, January gym rush, gym membership worth it, price per visit gym, Equinox settlement, subscription traps, behavioral economics, overconfidence bias, fitness industry, money tips, The Cost Nerd, thecostnerd

PINNED COMMENT
Did the math on mine while writing this: it came out lower than $17, but only because January me actually went. What's your price per visit? Be honest 👇

END SCREEN (last 20 s): Watch next = Episode 8, The Year-End Money Audit (left, video element) + Subscribe. Final line points at it.
PLAYLIST: How They Make Money
CATEGORY: Education · LANGUAGE: English · CAPTIONS: upload the English SRT
FILES: You Paid 17 Dollars for a Workout You Skipped - How Gyms Profit [Longform].mp4 / [Longform Subs].srt
LENGTH: silent draft {mins:.1f} min (target 10–16 min; real Kokoro timing decides)
"""
SH = {
 "promoA": ("GYM MEMBERS PAID 17 DOLLARS A WORKOUT [SHORT - PROMO A]", "Sun Jan 3, 2:00 PM ET · 11:00 AM PT · Mon Jan 4, 3:00 AM PHT",
  ["Gym Members Paid $17.27 a Workout", "Paying Not to Go to the Gym", "$75 a Month, 4 Visits"],
  "In a famous study, monthly gym members paid about $75 a month and went about 4 times: $17.27 a visit, when a 10-visit pass cost $10. Full episode: Related video.\nSource: DellaVigna & Malmendier, American Economic Review (2006).\n#shorts #gym #money",
  "Gym Members Paid 17 Dollars a Workout"),
 "promoB": ("THE FTC SAYS LA FITNESS MADE CANCELLING ALMOST IMPOSSIBLE [SHORT - PROMO B]", "Mon Jan 4, 12:00 PM ET · 9:00 AM PT · Tue Jan 5, 1:00 AM PHT",
  ["The FTC Says This Gym Made Cancelling Hard", "LA Fitness vs the FTC: How to Cancel", "Cancel Your Gym? Good Luck"],
  "The FTC sued LA Fitness in Aug 2025, alleging it made cancelling hard: a key tag number plus card digits online, one specific employee in person, phone and email refused. LA Fitness is contesting the case; no ruling yet. Full episode: Related video.\nSource: FTC (Aug 20, 2025).\n#shorts #gym #ftc",
  "The FTC Says LA Fitness Made Cancelling Almost Impossible"),
 "teaser10": ("YOUR FREE APP MADE 17 DOLLARS OFF YOU [SHORT - EPISODE 10 TEASER]", "Wed Jan 6, 12:00 PM ET · 9:00 AM PT · Thu Jan 7, 1:00 AM PHT",
  ["Your Free App Made $17.75 Off You", "Meta Made $64.6B in 3 Months", "Who Pays for Free Apps?"],
  "Meta took in $64.6B in Q3 2026 with 3.64B daily active people: about $17.75 each in 3 months (our math). How free apps make money: next Sunday (Episode 10). Related video: Episode 9 until Ep 10 is live.\nSource: Meta Q3 2026 results (Oct 21, 2026).\n#shorts #apps #money",
  "Your Free App Made 17 Dollars Off You"),
}
COMMUNITY = """In a famous study of three US gyms, members on monthly contracts paid about $75 a month and went about 4 times: $17.27 per visit. A 10-visit pass at the same gyms worked out to $10 a visit.

Members also waited an average of 2.3 months after their last visit before cancelling.

Learn more about how gyms profit from members who never show up (the business model, the annual fee, the FTC's cancellation case) in the new video: [link to Episode 9]

Source: DellaVigna & Malmendier, American Economic Review (2006)."""
open(os.path.join(O, "You Paid 17 Dollars for a Workout You Skipped [Upload Details].txt"), "w").write(MAIN)
allt = [MAIN]
for k, (head, sched, titles, desc, stem) in SH.items():
    t = f"{head} · UPLOAD DETAILS\nSCHEDULE: {sched}\nTITLES (≤60 chars; upload #1, track winners across weeks; Shorts can't be A/B tested natively)\n" + "\n".join(f"{i}. {x}  ({len(x)})" for i, x in enumerate(titles, 1)) + f"\nTHUMBNAILS: {stem} [Short Thumbnail 1/2/3 - ...].png (custom Shorts thumbnails need Partner Program access)\nDESCRIPTION:\n{desc}\nRELATED VIDEO: Episode 9 main (How Gyms Profit From Members Who Never Show Up)\nFILES: {stem} [Short - ...].mp4 + .srt\n"
    open(os.path.join(O, f"{stem} [Upload Details].txt"), "w").write(t); allt.append(t)
open(os.path.join(O, "Community Post Text.txt"), "w").write(COMMUNITY); allt.append("COMMUNITY POST (Sun Jan 3, 12:00 PM ET · Mon Jan 4, 1:00 AM PHT)\n" + COMMUNITY)
open(os.path.join(O, "upload-details-all.txt"), "w").write("\n\n".join(allt)); print("ok", f"{mins:.1f} min")
