"""Episode 8 YouTube Shorts (1080x1920, motion style): Promo A ($404 FSA forfeit), Promo B (new donation break), Episode 9 teaser (gyms)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mo_main import art, pill, text, mono, FSA, EBRI, OBBB
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep08-shorts-lines.json")
GAP = 0.25; SCENE_GAP = 0.2; MUSIC_VOL = 0.14
GYM = "DellaVigna & Malmendier, \"Paying Not to Go to the Gym\", AER 2006 · Planet Fitness 10-K (FY2025)"
SRT = {1: "40% of people with a health FSA lost money last year. On average, $404.",
       2: "It's use it or lose it. At the end of the plan year, unspent money can be forfeited. Your plan may let up to $680 carry over, or give you until March. Or neither.",
       4: "9 more checks before December 31: the full year-end audit, above.",
       12: "Starting with 2026, you can deduct cash gifts to qualifying charities, even with the standard deduction. Up to $1,000 single, $2,000 married filing jointly.",
       13: "It has to be cash, to a public charity, by December 31. And keep the receipt.",
       21: "Gym members in one famous study paid over $70 a month, and went about 4 times.",
       22: "That's more than $17 a visit, when a 10-visit pass cost $10. And January is when gyms sign up the most people."}
OUTRO = lambda i, big, sub: {"ids": [i, i], "k": ("THE COST NERD", ""), "els": [
    {"t": "logo", "x": 540, "y": 520, "r": 120, "at": 0, "d": 0, "vertical": True},
    text(big, 540, 1060, at=0, d=0.3, size=76, font="xb"),
    pill(sub, 540, 1290, at=0.35, d=0, style="red", size=40)]}
CNT = lambda to, fmt, y, sub, at=0, size=200, color=None: dict({"t": "count", "from": 0, "to": to, "fmt": fmt, "x": 540, "y": y, "size": size, "at": at, "d": 0, "sub": sub, "subfont": "mono", "subsize": 30, "subcolor": "grey"}, **({"color": color} if color else {}))
PROMO_A = [
 {"ids": [1, 1], "k": ("HEALTH FSA · 2024", "Holders who forfeited"), "src": EBRI, "els": [
   text("$404\nJUST GONE", 540, 470, at=0, d=0, size=130, font="black", color="red2"),
   art("calendar", 540, 1010, 560, d=0, anim="drop", top="DECEMBER", big="31")]},
 {"ids": [2, 2], "k": ("USE IT OR LOSE IT", "Your plan picks one"), "src": FSA, "els": [
   {"t": "rows", "x": 120, "y": 560, "w": 840, "title": "AFTER DEC 31", "rows": [["Carryover", "≤ $680"], ["Grace period", "to March"], ["Neither", "$0", "redval"]], "at": 0, "d": 0, "stagger": 0.5}]},
 {"ids": [3, 3], "k": ("THE FIX", "Today"), "els": [
   {"t": "check", "x": 140, "y": 600, "w": 800, "title": "SPEND IT ON", "items": [["v", "Glasses & contacts"], ["v", "Prescriptions"], ["v", "First-aid kit"]], "at": 0, "d": 0, "stagger": 0.4}]},
 OUTRO(4, "The 10-minute\nyear-end audit", "Full episode: the video above"),
]
PROMO_B = [
 {"ids": [11, 11], "k": ("NEW FOR 2026", "Standard deduction? Still counts"), "src": OBBB, "els": [
   text("DONATIONS\nNOW COUNT", 540, 470, at=0, d=0, size=118, font="black", color="red2"),
   art("receipt", 540, 1020, 560, d=0, anim="drop", rows=(("Cash gift", "$200"), ("Charity", "public")), total=("DEDUCT", "YES"), title="RECEIPT")]},
 {"ids": [12, 12], "k": ("NON-ITEMIZERS", "Cash to qualifying charities"), "src": OBBB, "els": [
   CNT(1000, "${:,.0f}", 640, "SINGLE", size=200),
   CNT(2000, "${:,.0f}", 1080, "MARRIED FILING JOINTLY", at=0.5, size=200, color="white")]},
 {"ids": [13, 13], "k": ("THE RULES", "For 2026"), "src": OBBB, "els": [
   {"t": "check", "x": 140, "y": 600, "w": 800, "title": "COUNTS IF", "items": [["v", "Cash, public charity"], ["v", "Given by Dec 31"], ["v", "Receipt kept"]], "at": 0, "d": 0, "stagger": 0.4}]},
 OUTRO(14, "The 10-minute\nyear-end audit", "Full episode: the video above"),
]
TEASER9 = [
 {"ids": [21, 21], "k": ("EPISODE 9 · GYMS", "A famous study"), "src": GYM, "els": [
   text("$70 A MONTH\n4 VISITS", 540, 470, at=0, d=0, size=112, font="black", color="red2"),
   art("member_card", 540, 1010, 560, d=0, anim="drop")]},
 {"ids": [22, 22], "k": ("PER VISIT", "vs a 10-visit pass at $10"), "src": GYM, "els": [
   CNT(17, "${:.0f}+", 760, "PER VISIT ON A FLAT MONTHLY FEE", size=260)]},
 OUTRO(23, "How gyms profit\nfrom no-shows", "Next Sunday"),
]
