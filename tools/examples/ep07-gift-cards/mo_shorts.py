"""Episode 7 YouTube Shorts (1080x1920, motion style): Promo A ($27B drawer), Promo B (Starbucks breakage), Episode 8 teaser (year-end audit)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mo_main import art, pill, text, mono, BR, SB
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep07-shorts-lines.json")
GAP = 0.25; SCENE_GAP = 0.2; MUSIC_VOL = 0.14
FSA = "IRS Rev. Proc. 2025-32 via Mercer (Oct 2025) · OPM FSA FAQ"
OUTRO = lambda i, big, sub: {"ids": [i, i], "k": ("THE COST NERD", ""), "els": [
    {"t": "logo", "x": 540, "y": 520, "r": 120, "at": 0, "d": 0, "vertical": True},
    text(big, 540, 1060, at=0, d=0.3, size=76, font="xb"),
    pill(sub, 540, 1290, at=0.35, d=0, style="red", size=40)]}
CNT = lambda to, fmt, y, sub, at=0, size=200, color=None: dict({"t": "count", "from": 0, "to": to, "fmt": fmt, "x": 540, "y": y, "size": size, "at": at, "d": 0, "sub": sub, "subfont": "mono", "subsize": 30, "subcolor": "grey"}, **({"color": color} if color else {}))
PROMO_A = [
 {"ids": [1, 1], "k": ("UNUSED GIFT CARDS", "US adults, Bankrate 2024"), "src": BR, "els": [
   text("$27 BILLION\nIN A DRAWER", 540, 470, at=0, d=0, size=118, font="black", color="red2"),
   art("gift_card", 540, 1000, 600, d=0, anim="drop", amount="$50", bal="$23.40")]},
 {"ids": [2, 2], "k": ("43% HAVE ONE", "Average unused balance"), "src": BR, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 22, "gap": 62, "x": 540, "y": 640, "hit": 43, "at": 0, "d": 0, "hit_at": 0.2, "fill_dur": 0.9},
   CNT(244, "${:.0f}", 1260, "PER PERSON · WAS $116 IN 2021", at=0.5)]},
 {"ids": [3, 3], "k": ("LOST MONEY ON ONE", "34% of people"), "src": BR, "els": [
   {"t": "check", "x": 140, "y": 600, "w": 800, "title": "HOW", "items": [["x", "Expired"], ["x", "Lost it"], ["x", "Store closed"]], "at": 0, "d": 0, "stagger": 0.4}]},
 {"ids": [4, 4], "k": ("THE FIX", "Tonight"), "els": [
   art("phone", 540, 900, 640, d=0, anim="pop", screen="BALANCE?", sub="SITE ON CARD")]},
 OUTRO(5, "Who keeps the\nmoney you forget", "Full episode: the video above"),
]
PROMO_B = [
 {"ids": [11, 11], "k": ("STARBUCKS · FY2025", "Breakage revenue"), "src": SB, "els": [
   text("$222 MILLION\nNOBODY SPENT", 540, 470, at=0, d=0, size=112, font="black", color="red2"),
   art("gift_card", 540, 1000, 600, d=0, anim="drop", amount="$222M", label="BREAKAGE", color=(46, 150, 92, 255))]},
 {"ids": [12, 12], "k": ("HELD FOR CUSTOMERS", "Cards + app balances"), "src": SB, "els": [
   CNT(1.75, "${:.2f}B", 700, "OWED TO YOU · A DEBT", size=220),
   pill("Some is booked as revenue every year", 540, 1100, at=0.6, d=0, style="red", size=36)]},
 {"ids": [13, 13], "k": ("BREAKAGE", "Legal"), "src": SB, "els": [
   {"t": "stamp", "txt": "BREAKAGE", "x": 540, "y": 900, "size": 120, "rot": -8, "at": 0, "d": 0.2}]},
 {"ids": [14, 14], "k": ("THE FIX", "Spend it down"), "els": [
   art("phone", 540, 900, 640, d=0, anim="pop", screen="ADD CARD", sub="SPEND IT")]},
 OUTRO(15, "How stores profit\nfrom forgetting", "Full episode: the video above"),
]
TEASER8 = [
 {"ids": [21, 21], "k": ("EPISODE 8 · YEAR-END AUDIT", "December 31"), "src": FSA, "els": [
   text("DEC 31:\nMONEY VANISHES", 540, 470, at=0, d=0, size=112, font="black", color="red2"),
   art("calendar", 540, 1000, 560, d=0, anim="drop", top="USE BY DEC", big="31")]},
 {"ids": [22, 22], "k": ("HEALTH FSA", "Max carryover into 2027"), "src": FSA, "els": [
   CNT(680, "${:.0f}", 760, "THE REST CAN BE GONE", size=260)]},
 OUTRO(23, "The 10-minute\nyear-end audit", "Next Sunday"),
]
