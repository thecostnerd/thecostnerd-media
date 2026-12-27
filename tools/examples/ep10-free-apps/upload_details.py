"""Writes Episode 10 [Upload Details].txt + Community post text. python3 upload_details.py <out_dir> <main-meta.json>"""
import json, os, sys
O = sys.argv[1]; meta = json.load(open(sys.argv[2]))
chap = "\n".join(f"{a} {b}" for a, b in meta["chapters"]); mins = meta["total"] / 60
MAIN = f"""EPISODE 10 · HOW FREE APPS MAKE MONEY FROM YOU · UPLOAD DETAILS
Draft built Sun Dec 27, 2026 from a SILENT draft. Chapter times are estimates; re-run after Kokoro narration.

SCHEDULE (US standard time)
Main long-form ........ Sun Jan 10, 10:00 AM ET · 7:00 AM PT · Sun Jan 10, 11:00 PM PHT
Community post ........ Sun Jan 10, 12:00 PM ET · 9:00 AM PT · Mon Jan 11, 1:00 AM PHT (day change)
Short - Promo A ....... Sun Jan 10, 2:00 PM ET · 11:00 AM PT · Mon Jan 11, 3:00 AM PHT (day change)
Short - Promo B ....... Mon Jan 11, 12:00 PM ET · 9:00 AM PT · Tue Jan 12, 1:00 AM PHT (day change)
Short - Ep 11 teaser .. Wed Jan 13, 12:00 PM ET · 9:00 AM PT · Thu Jan 14, 1:00 AM PHT (day change)
Already built (Ep 9 package): Ep 10 teaser "Your Free App Made $17.75 Off You", Wed Jan 6, 12:00 PM ET. Fix before it posts: Meta's own figure is $17.72 (we had rounded our own division to $17.75).

A/B TEST (YouTube Studio > Test & Compare, title + thumbnail, winner by watch time)
A  Your Free App Made $17.72 Off You          + Your Free App Made 17 Dollars Off You [Thumbnail A - Red].png        (surprise/outrage)
B  How Free Apps Make Money From You          + How Free Apps Make Money From You [Thumbnail B - Paper].png          (curiosity, search phrase)
C  5% of Players Pay for Your Free Game       + 5 Percent of Players Pay for Your Free Game [Thumbnail C - Specs].png (surprise)
Payoffs: A at 0:05–0:20 (Meta, $17.72 per person in 3 months); B by ~0:30 (the four businesses); C promised at 0:30, paid in chapter 4 (~4:00).

DESCRIPTION
Your free app made $17.72 off you in just three months. How free apps make money from you: your attention, your data, the few players who pay for everyone, and the subscriptions you forgot.

Meta took in $64.6 billion in Q3 2026, about 97% from ads, and reports $17.72 in revenue per person for the quarter (up from $14.46). We follow the money: why the price of each ad went up 23% in the US and Canada, the FTC's case against location-data broker Kochava, why the top 5% of mobile game players bring in 48% of in-game purchase revenue, the $155.8 billion people spent inside apps in 2025, the 30% app store cut, and why "free" works so well on our brains.

CHAPTERS
{chap}

WHAT TO DO
1. Turn off cross-app tracking (iPhone: Settings > Privacy & Security > Tracking; Android: delete your advertising ID).
2. Review location access: Never for apps that don't need it, While Using for the rest.
3. Open your subscriptions list and cancel anything you wouldn't sign up for again today.
4. Require a password for every purchase; turn on purchase approval for kids.
5. Pay for the one or two apps you use most if they're worth it; cut the rest.

Watch next: How Gyms Profit From Members Who Never Show Up (Episode 9).

SOURCES
Meta Q3 2026 results and earnings presentation (Oct 2026) · Alphabet Q3 2026 results (Oct 28, 2026) · FTC v. Kochava, stipulated order (May 4, 2026) · Moloco mobile gaming report (Sep 2025) · Appfigures 2025 app economy report via TechCrunch (Jan 14, 2026) · Apple App Store Small Business Program (Nov 2020) · Shampanier, Mazar & Ariely, "Zero as a Special Price", Marketing Science (2007) · RSNA / Radiology (Oct 18, 2022).

Example prices are illustrative. General information, not financial or legal advice.

The Cost Nerd: the price tag never tells the whole story. New investigation every Sunday.

#apps #privacy #thecostnerd

TAGS (22)
how free apps make money, how do free apps make money, you are the product, meta revenue per user, facebook ad revenue, instagram ads, data brokers, location data, FTC Kochava, mobile game whales, in-app purchases, freemium games, app subscriptions, app store 30 percent, ask app not to track, phone privacy settings, attention economy, zero price effect, behavioral economics, money tips, The Cost Nerd, thecostnerd

PINNED COMMENT
Open Settings > Privacy > Location right now: how many of your apps can see where you are, and how many actually need to? 👇

END SCREEN (last 20 s): Watch next = Episode 9, How Gyms Profit From Members Who Never Show Up (left, video element) + Subscribe. Final line points at it.
PLAYLIST: How They Make Money
CATEGORY: Education · LANGUAGE: English · CAPTIONS: upload the English SRT
FILES: Your Free App Made 17 Dollars Off You - How Free Apps Make Money [Longform].mp4 / [Longform Subs].srt
LENGTH: silent draft {mins:.1f} min (target 10–16 min; real Kokoro timing decides)
"""
SH = {
 "promoA": ("META MADE 17 DOLLARS OFF EVERY USER IN 3 MONTHS [SHORT - PROMO A]", "Sun Jan 10, 2:00 PM ET · 11:00 AM PT · Mon Jan 11, 3:00 AM PHT",
  ["Meta Made $17.72 Off You in 3 Months", "Your Free App Isn't Free", "Meta Made $64.6B in 3 Months"],
  "Meta took in $64.6B in Q3 2026 and reports $17.72 in revenue per person for the quarter. Ads pay for it; your scrolling is what they buy. Full episode: Related video.\nSource: Meta Q3 2026 results (Oct 2026).\n#shorts #apps #privacy",
  "Meta Made 17 Dollars Off Every User in 3 Months"),
 "promoB": ("5 PERCENT OF PLAYERS PAY FOR HALF OF EVERY FREE GAME [SHORT - PROMO B]", "Mon Jan 11, 12:00 PM ET · 9:00 AM PT · Tue Jan 12, 1:00 AM PHT",
  ["5% of Players Pay for Half of Free Games", "Why Free Games Have Timers", "Mobile Game Whales, Explained"],
  "In Moloco's study of top mobile game publishers, the top 5% of players brought in 48% of in-game purchase revenue, and the top 10% brought in 64%. Full episode: Related video.\nSource: Moloco (Sep 2025).\n#shorts #mobilegames #money",
  "5 Percent of Players Pay for Half of Every Free Game"),
 "teaser11": ("SAME HOSPITAL SAME SCAN UP TO 10 TIMES THE PRICE [SHORT - EPISODE 11 TEASER]", "Wed Jan 13, 12:00 PM ET · 9:00 AM PT · Thu Jan 14, 1:00 AM PHT",
  ["Same Hospital, Same Scan, Up to 10x the Price", "Why Hospital Bills Make No Sense", "Your MRI Price Depends on Your Plan"],
  "Commercial prices for the same CT or MRI scan varied about 4–5 times within the same hospital, and 9–10 times in a quarter of hospitals (Radiology, 2022). Why hospital bills make no sense: next Sunday (Episode 11). Related video: Episode 10 until Ep 11 is live.\nSource: RSNA / Radiology (Oct 18, 2022).\n#shorts #healthcare #money",
  "Same Hospital Same Scan Up to 10 Times the Price"),
}
COMMUNITY = """Your free apps aren't free. In July–September 2026, Meta took in $64.6 billion, about 97% of it from ads, and reports $17.72 in revenue per person for those three months. A year earlier it was $14.46.

That money comes from attention: each ad slot in your feed is the product, and the better an app knows you, the more each one sells for.

Learn more about how free apps make money from you (your attention, your data, the few players who pay for everyone, and the subscriptions you forgot) in the new video: [link to Episode 10]

Source: Meta Q3 2026 results (Oct 2026)."""
open(os.path.join(O, "Your Free App Made 17 Dollars Off You [Upload Details].txt"), "w").write(MAIN)
allt = [MAIN]
for k, (head, sched, titles, desc, stem) in SH.items():
    t = f"{head} · UPLOAD DETAILS\nSCHEDULE: {sched}\nTITLES (≤60 chars; upload #1, track winners across weeks; Shorts can't be A/B tested natively)\n" + "\n".join(f"{i}. {x}  ({len(x)})" for i, x in enumerate(titles, 1)) + f"\nTHUMBNAILS: {stem} [Short Thumbnail 1/2/3 - ...].png (custom Shorts thumbnails need Partner Program access)\nDESCRIPTION:\n{desc}\nRELATED VIDEO: Episode 10 main (How Free Apps Make Money From You)\nFILES: {stem} [Short - ...].mp4 + .srt\n"
    open(os.path.join(O, f"{stem} [Upload Details].txt"), "w").write(t); allt.append(t)
open(os.path.join(O, "Community Post Text.txt"), "w").write(COMMUNITY); allt.append("COMMUNITY POST (Sun Jan 10, 12:00 PM ET · Mon Jan 11, 1:00 AM PHT)\n" + COMMUNITY)
open(os.path.join(O, "upload-details-all.txt"), "w").write("\n\n".join(allt)); print("ok", f"{mins:.1f} min")
