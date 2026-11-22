"""Episode 5 YouTube Shorts (1080x1920, motion style): Promo A (the $50 raise), Promo B (the claim deadline), Episode 6 teaser (bank fees)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mo_main import art, pill, text, mono, DOJ, DOJS, PRO, CLASS
D = os.path.dirname(os.path.abspath(__file__))
LINES = os.path.join(D, "out/thecostnerd-ep05-shorts-lines.json")
GAP = 0.25; SCENE_GAP = 0.2; MUSIC_VOL = 0.14
OUTRO = lambda i, big, sub: {"ids": [i, i], "k": ("THE COST NERD", ""), "els": [
    {"t": "logo", "x": 540, "y": 520, "r": 120, "at": 0, "d": 0, "vertical": True},
    text(big, 540, 1060, at=0, d=0.3, size=76, font="xb"),
    pill(sub, 540, 1290, at=0.35, d=0, style="red", size=40)]}
PROMO_A = [
 {"ids": [1, 1], "k": ("RENT SOFTWARE", "Per the DOJ lawsuit"), "src": DOJ, "els": [
   text("+$50,\nNOT +$10", 540, 470, at=0, d=0, size=130, font="black", color="red2"),
   art("phone", 540, 1000, 560, d=0, anim="pop", screen="RENT ↑", sub="SUGGESTED")]},
 {"ids": [2, 2], "k": ("REALPAGE", "Private lease data, pooled"), "src": DOJ, "els": [
   {"t": "rows", "x": 120, "y": 560, "w": 840, "title": "LANDLORDS SHARED", "rows": [["Applications", "✓"], ["Signed leases", "✓"], ["Renewal offers", "✓", "red"]], "at": 0, "d": 0, "stagger": 0.3}]},
 {"ids": [3, 3], "k": ("THE RIVAL DATA", "What it could show"), "src": DOJ, "els": [
   {"t": "bars", "x": 540, "y": 1300, "h": 640, "vmax": 55, "bw": 260, "gap": 120, "at": 0, "d": 0, "stagger": 0.5,
    "items": [{"label": "WITHOUT", "v": 10, "txt": "+$10", "color": "dim"}, {"label": "WITH", "v": 50, "txt": "+$50", "color": "red"}]}]},
 {"ids": [4, 4], "k": ("ACCEPTED", "Per former employees"), "src": PRO, "els": [
   {"t": "dots", "n": 100, "cols": 10, "r": 26, "gap": 72, "x": 540, "y": 980, "hit": 90, "at": 0, "d": 0, "hit_at": 0.2, "fill_dur": 1.0},
   {"t": "count", "from": 0, "to": 90, "fmt": "up to {:.0f}%", "x": 540, "y": 440, "size": 150, "at": 0.2, "d": 0}]},
 OUTRO(5, "Who sets\nyour rent?", "Full episode: the video above"),
]
PROMO_B = [
 {"ids": [11, 11], "k": ("RENTERS' CLASS ACTION", "RealPage rent software"), "src": CLASS, "els": [
   text("$360M\nFOR RENTERS", 540, 470, at=0, d=0, size=130, font="black", color="red2"),
   art("money_stack", 540, 1000, 560, d=0, anim="pop", label="$360M")]},
 {"ids": [12, 12], "k": ("37 SETTLEMENTS", "Landlords"), "src": CLASS, "els": [
   {"t": "bars", "x": 540, "y": 1300, "h": 640, "vmax": 60, "bw": 260, "gap": 120, "at": 0, "d": 0, "stagger": 0.5,
    "items": [{"label": "GREYSTAR", "v": 50, "txt": "$50M", "color": "red"}, {"label": "EQUITY RES.", "v": 56, "txt": "$56M", "color": "cream"}]}]},
 {"ids": [13, 13], "k": ("ELIGIBLE?", "If you rented"), "src": CLASS, "els": [
   {"t": "check", "x": 140, "y": 600, "w": 800, "title": "CHECK", "items": [["v", "RealPage-licensed property"], ["v", "Oct 2018 – Nov 2025"]], "at": 0, "d": 0, "stagger": 0.5}]},
 {"ids": [14, 14], "k": ("DEADLINE", "RealPageRentalSettlement.com"), "src": CLASS, "els": [
   art("calendar", 540, 860, 640, d=0, anim="drop", top="JAN 29", big="2027"),
   mono("REALPAGERENTALSETTLEMENT.COM", 540, 1300, at=0, d=0.3, size=30, color="red2")]},
 OUTRO(15, "Why is rent\nso expensive?", "Full episode: the video above"),
]
TEASER6 = [
 {"ids": [21, 21], "k": ("EPISODE 6 · BANK FEES", "Example prices"), "els": [
   text("$35 FOR A\n$5 COFFEE", 540, 470, at=0, d=0, size=118, font="black", color="red2"),
   art("card_statement", 540, 1000, 560, d=0, anim="pop")]},
 {"ids": [22, 22], "k": ("OVERDRAFT + NSF FEES", "Banks over $1B in assets, 2023"), "src": "CFPB data spotlight, Apr 2024", "els": [
   {"t": "count", "from": 0, "to": 5.8, "fmt": "${:.1f}B", "x": 540, "y": 700, "size": 220, "at": 0, "d": 0, "sub": "IN ONE YEAR", "subfont": "mono", "subsize": 30, "subcolor": "grey"}]},
 {"ids": [23, 23], "k": ("THE $5 CAP", "CFPB overdraft rule"), "src": "Congressional Review Act resolution, signed May 2025", "els": [
   {"t": "stamp", "txt": "THROWN OUT", "x": 540, "y": 800, "size": 100, "rot": -8, "at": 0, "d": 0}]},
 OUTRO(24, "The fees in your\nbank account", "Next Sunday"),
]
