"""Episode 9 YouTube Shorts (1080x1920, motion style): Promo A ($17.27 a visit), Promo B (FTC v. LA Fitness), Episode 10 teaser (free apps)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mo_main import art, pill, text, mono, DM, FTC, META
OUTRO = lambda i, big, sub: {"ids": [i, i], "k": ("THE COST NERD", ""), "els": [
    {"t": "logo", "x": 540, "y": 520, "r": 120, "at": 0, "d": 0, "vertical": True},
    text(big, 540, 1060, at=0, d=0.3, size=76, font="xb"),
    pill(sub, 540, 1290, at=0.35, d=0, style="red", size=40)]}
CNT = lambda to, fmt, y, sub, at=0, size=200, color=None: dict({"t": "count", "from": 0, "to": to, "fmt": fmt, "x": 540, "y": y, "size": size, "at": at, "d": 0, "sub": sub, "subfont": "mono", "subsize": 30, "subcolor": "grey"}, **({"color": color} if color else {}))
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep09-shorts-lines.json")
GAP = 0.25; SCENE_GAP = 0.2; MUSIC_VOL = 0.14
SRT = {1: "Gym members in a famous study paid $17.27 for every workout.",
       2: "About $75 a month, and they went 4 times. At the same gyms, a 10-visit pass cost $10 a visit.",
       12: "LA Fitness. Over 3.7 million members. To cancel online, the FTC says you needed a key tag number and the first 5 digits of your card. In person, one specific employee.",
       22: "Meta took in $64.6 billion in 3 months, with 3.64 billion people using its apps every day. That's about $17.75 per person."}
PROMO_A = [
 {"ids": [1, 1], "k": ("GYM STUDY", "Monthly members"), "src": DM, "els": [
   text("$17.27\nA WORKOUT", 540, 470, at=0, d=0, size=130, font="black", color="red2"),
   art("member_card", 540, 1010, 560, d=0, anim="drop")]},
 {"ids": [2, 2], "k": ("PER VISIT", "vs a 10-visit pass"), "src": DM, "els": [
   CNT(75, "${:.0f}/mo", 640, "ABOUT 4 VISITS A MONTH", size=190),
   CNT(10, "${:.0f}", 1080, "10-VISIT PASS, PER VISIT", at=0.5, size=190, color="white")]},
 {"ids": [3, 3], "k": ("THE FIX", "Tonight"), "els": [
   {"t": "rows", "x": 120, "y": 600, "w": 840, "title": "YOUR NUMBER", "rows": [["Monthly fee", "$ ___"], ["÷ visits", "___"], ["= per visit", "?", "redval"]], "at": 0, "d": 0, "stagger": 0.5}]},
 OUTRO(4, "How gyms profit\nfrom no-shows", "Full episode: the video above"),
]
PROMO_B = [
 {"ids": [11, 11], "k": ("FTC v. LA FITNESS", "Filed Aug 2025 · allegations"), "src": FTC, "els": [
   text("CANCEL?\nGOOD LUCK", 540, 470, at=0, d=0, size=124, font="black", color="red2"),
   art("maze", 540, 1010, 560, d=0, anim="drop")]},
 {"ids": [12, 12], "k": ("THE FTC ALLEGES", "3.7M+ members"), "src": FTC, "els": [
   {"t": "check", "x": 140, "y": 600, "w": 800, "title": "TO CANCEL", "items": [["x", "Key tag number"], ["x", "First 5 card digits"], ["x", "One specific employee"]], "at": 0, "d": 0, "stagger": 0.5}]},
 {"ids": [13, 13], "k": ("PHONE · EMAIL", "Not accepted, per the complaint"), "src": FTC, "els": [
   {"t": "stamp", "txt": "NO RULING YET", "x": 540, "y": 760, "size": 96, "rot": -6, "at": 0, "d": 0},
   pill("Find your cancel rules first", 540, 1100, at=0.6, d=0, style="cream", size=40)]},
 OUTRO(14, "The whole gym\nplaybook", "Full episode: the video above"),
]
TEASER10 = [
 {"ids": [21, 21], "k": ("EPISODE 10 · FREE APPS", "Who's paying?"), "src": META, "els": [
   text("FREE APP.\n$17.75 OFF YOU", 540, 470, at=0, d=0, size=110, font="black", color="red2"),
   art("phone", 540, 1010, 560, d=0, anim="drop", screen="FREE", sub="$17.75")]},
 {"ids": [22, 22], "k": ("META · 3 MONTHS", "Q3 2026"), "src": META, "els": [
   CNT(64.6, "${:.1f}B", 640, "REVENUE", size=190),
   CNT(17.75, "${:.2f}", 1080, "PER DAILY USER · OUR MATH", at=0.5, size=190, color="white")]},
 OUTRO(23, "How free apps\nmake money from you", "Next Sunday"),
]
