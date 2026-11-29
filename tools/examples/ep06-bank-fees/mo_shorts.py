"""Episode 6 YouTube Shorts (1080x1920, motion style): Promo A ($102 coffee), Promo B (the $5 cap), Episode 7 teaser (gift cards)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mo_main import art, pill, text, mono, CHASE, BR, Q3, RULE, NCLC
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep06-shorts-lines.json")
GAP = 0.25; SCENE_GAP = 0.2; MUSIC_VOL = 0.14
OUTRO = lambda i, big, sub: {"ids": [i, i], "k": ("THE COST NERD", ""), "els": [
    {"t": "logo", "x": 540, "y": 520, "r": 120, "at": 0, "d": 0, "vertical": True},
    text(big, 540, 1060, at=0, d=0.3, size=76, font="xb"),
    pill(sub, 540, 1290, at=0.35, d=0, style="red", size=40)]}
PROMO_A = [
 {"ids": [1, 1], "k": ("ONE COFFEE", "Chase overdraft fee, up to 3 a day"), "src": CHASE, "els": [
   text("$5 COFFEE.\n$102 IN FEES.", 540, 470, at=0, d=0, size=118, font="black", color="red2"),
   art("price_tag", 540, 1000, 560, d=0, anim="swing", txt="$34", small="× 3")]},
 {"ids": [2, 2], "k": ("UP TO 3 A DAY", "Chase"), "src": CHASE, "els": [
   {"t": "days", "items": [["FEE 1", "$34"], ["FEE 2", "$34"], ["FEE 3", "$34", "red"]], "x": 540, "y": 700, "w": 260, "h": 180, "at": 0, "d": 0, "stagger": 0.3, "fs": 30},
   {"t": "count", "from": 0, "to": 102, "fmt": "${:.0f}", "x": 540, "y": 1100, "size": 220, "at": 0.5, "d": 0}]},
 {"ids": [3, 3], "k": ("THE FEE · THE TOTAL", "Avg fee: Bankrate 2025 · Q3 2026: Reuters/KBRA"), "src": BR, "els": [
   {"t": "count", "from": 0, "to": 26.77, "fmt": "${:.2f}", "x": 540, "y": 620, "size": 200, "at": 0, "d": 0, "sub": "AVERAGE OVERDRAFT FEE", "subfont": "mono", "subsize": 30, "subcolor": "grey"},
   {"t": "count", "from": 0, "to": 1.6, "fmt": "${:.1f}B", "x": 540, "y": 1100, "size": 200, "color": "white", "at": 0.5, "d": 0, "sub": "ONE QUARTER · MOST IN 4 YEARS", "subfont": "mono", "subsize": 30, "subcolor": "grey"}]},
 {"ids": [4, 4], "k": ("THE 1-MINUTE FIX", "Debit & ATM overdraft"), "els": [
   art("phone", 540, 900, 640, d=0, anim="pop", screen="OVERDRAFT", sub="OFF")]},
 OUTRO(5, "Every fee in\nyour bank account", "Full episode: the video above"),
]
PROMO_B = [
 {"ids": [11, 11], "k": ("THE $5 CAP", "CFPB overdraft rule"), "src": RULE, "els": [
   text("A $5 CAP.\nTHROWN OUT.", 540, 470, at=0, d=0, size=124, font="black", color="red2"),
   {"t": "stamp", "txt": "REPEALED", "x": 540, "y": 1050, "size": 120, "rot": -8, "at": 0, "d": 0.2}]},
 {"ids": [12, 12], "k": ("DECEMBER 2024", "Banks over $10B"), "src": RULE, "els": [
   {"t": "check", "x": 120, "y": 600, "w": 840, "title": "BANKS COULD CHOOSE", "items": [["v", "$5 fee"], ["v", "Or their real cost"], ["v", "Or a loan, disclosed"]], "at": 0, "d": 0, "stagger": 0.4}]},
 {"ids": [13, 13], "k": ("MAY 2025", "Congressional Review Act"), "src": RULE, "els": [
   {"t": "count", "from": 0, "to": 225, "fmt": "${:.0f}", "x": 540, "y": 700, "size": 260, "at": 0, "d": 0, "sub": "A YEAR, PER FAMILY THAT PAYS", "subfont": "mono", "subsize": 30, "subcolor": "grey"},
   pill("Never took effect", 540, 1100, at=0.6, d=0, style="red", size=48)]},
 {"ids": [14, 14], "k": ("OVERDRAFT FEE: $0", ""), "src": NCLC, "els": [
   {"t": "check", "x": 140, "y": 600, "w": 800, "title": "$0", "items": [["v", "Capital One"], ["v", "Citi"], ["v", "Ally"]], "at": 0, "d": 0, "stagger": 0.4}]},
 OUTRO(15, "Why the fee\ncame back", "Full episode: the video above"),
]
TEASER7 = [
 {"ids": [21, 21], "k": ("EPISODE 7 · GIFT CARDS", "Unspent balances"), "src": "Bankrate survey via Digital Transactions (re-check at Ep 7 lock)", "els": [
   text("$21 BILLION\nNOBODY SPENT", 540, 470, at=0, d=0, size=112, font="black", color="red2"),
   art("member_card", 540, 1000, 560, d=0, anim="pop")]},
 {"ids": [22, 22], "k": ("FORGOTTEN CARDS", "Survey"), "src": "Bankrate survey via Digital Transactions", "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 26, "gap": 72, "x": 540, "y": 980, "hit": 43, "at": 0, "d": 0, "hit_at": 0.3, "fill_dur": 1.0},
   mono("43% HAVE AT LEAST ONE UNUSED CARD", 540, 1420, at=0, d=0.5, size=28, color="red2")]},
 OUTRO(23, "Who keeps\nthe money?", "Next Sunday"),
]
