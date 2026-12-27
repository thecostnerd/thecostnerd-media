"""Episode 10 YouTube Shorts (1080x1920, motion style): Promo A (Meta $17.72), Promo B (the whales), Episode 11 teaser (hospital bills)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mo_main import art, pill, text, mono, META, MOL, RSNA
OUTRO = lambda i, big, sub: {"ids": [i, i], "k": ("THE COST NERD", ""), "els": [
    {"t": "logo", "x": 540, "y": 520, "r": 120, "at": 0, "d": 0, "vertical": True},
    text(big, 540, 1060, at=0, d=0.3, size=76, font="xb"),
    pill(sub, 540, 1290, at=0.35, d=0, style="red", size=40)]}
CNT = lambda to, fmt, y, sub, at=0, size=200, color=None: dict({"t": "count", "from": 0, "to": to, "fmt": fmt, "x": 540, "y": y, "size": size, "at": at, "d": 0, "sub": sub, "subfont": "mono", "subsize": 30, "subcolor": "grey"}, **({"color": color} if color else {}))
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep10-shorts-lines.json")
GAP = 0.25; SCENE_GAP = 0.2; MUSIC_VOL = 0.14
SRT = {1: "Your favorite app is free. Meta still made $17.72 off you.",
       2: "In 3 months last year, Meta took in $64.6 billion, with 3.64 billion people on its apps every day. That's $17.72 per person.",
       11: "In free games, 5% of players pay for almost half of everything.",
       12: "A study of top mobile game publishers found the top 5% of players brought in 48% of purchase revenue. The top 10%, 64%.",
       22: "Researchers looked at what insurers actually pay. At the same hospital, the price of the same CT or MRI scan varied about 4 to 5 times. In a quarter of hospitals, 9 to 10 times."}
PROMO_A = [
 {"ids": [1, 1], "k": ("META · Q3 2026", "Average revenue per person"), "src": META, "els": [
   text("FREE APP.\n$17.72 OFF YOU", 540, 470, at=0, d=0, size=112, font="black", color="red2"),
   art("phone", 540, 1010, 560, d=0, anim="drop", screen="FREE", sub="$0")]},
 {"ids": [2, 2], "k": ("META · 3 MONTHS", "Q3 2026"), "src": META, "els": [
   CNT(64.6, "${:.1f}B", 640, "REVENUE", size=190),
   CNT(17.72, "${:.2f}", 1080, "PER PERSON, PER QUARTER", at=0.5, size=190, color="white")]},
 {"ids": [3, 3], "k": ("THE FIX", "Tonight"), "els": [
   {"t": "rows", "x": 120, "y": 600, "w": 840, "title": "SETTINGS", "rows": [["App tracking", "OFF", "redval"], ["Location", "WHILE USING"]], "at": 0, "d": 0, "stagger": 0.6}]},
 OUTRO(4, "How free apps\nmake money from you", "Full episode: the video above"),
]
PROMO_B = [
 {"ids": [11, 11], "k": ("FREE GAMES", "Who pays"), "src": MOL, "els": [
   text("5% PAY FOR\nHALF", 540, 470, at=0, d=0, size=124, font="black", color="red2"),
   art("phone", 540, 1010, 560, d=0, anim="drop", screen="PLAY", sub="FREE")]},
 {"ids": [12, 12], "k": ("IN-GAME PURCHASE REVENUE", "Top players' share"), "src": MOL, "els": [
   CNT(48, "{:.0f}%", 640, "FROM THE TOP 5%", size=200),
   CNT(64, "{:.0f}%", 1080, "FROM THE TOP 10%", at=0.6, size=200, color="white")]},
 {"ids": [13, 13], "k": ("ENDS TONIGHT", "Built for the few"), "els": [
   {"t": "stamp", "txt": "PASSWORD ON EVERY BUY", "x": 540, "y": 760, "size": 70, "rot": -6, "at": 0.6, "d": 0},
   pill("The timer loses its power", 540, 1100, at=0.8, d=0, style="cream", size=40)]},
 OUTRO(14, "The 4 ways free apps\nmake money", "Full episode: the video above"),
]
TEASER11 = [
 {"ids": [21, 21], "k": ("EPISODE 11 · HOSPITAL BILLS", "Same scan"), "src": RSNA, "els": [
   text("SAME SCAN.\nUP TO 10×", 540, 470, at=0, d=0, size=124, font="black", color="red2"),
   art("receipt", 540, 1010, 560, d=0, anim="drop", rows=(("MRI", "$?"), ("Same MRI", "$?")), total=("PRICE", "?"), title="SAME HOSPITAL")]},
 {"ids": [22, 22], "k": ("SAME HOSPITAL · CT/MRI", "Commercial prices, 2022 study"), "src": RSNA, "els": [
   CNT(5, "4–{:.0f}×", 640, "TYPICAL GAP", size=190),
   CNT(10, "9–{:.0f}×", 1080, "IN A QUARTER OF HOSPITALS", at=0.6, size=190, color="white")]},
 OUTRO(23, "Why hospital bills\nmake no sense", "Next Sunday"),
]
