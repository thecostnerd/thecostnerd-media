"""W48 YouTube Short thumbnails (3 colourways) + TikTok covers: brand name biggest, max ~4 words, one object, circular logo."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from PIL import Image, ImageDraw
import thumbs as T, art as A
LOGO = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "logo-circle.png")).convert("RGBA")
def fitsize(s, want, W=1000):
    f = T.F(T.BLACK, want); d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    while d.textlength(s, font=f) > W and want > 60: want -= 6; f = T.F(T.BLACK, want)
    return want
def make(P, lines, hl, obj, seed=5, W=1080, H=1920):
    im = T.bg(W, H, P); y = 230
    for i, (s, size) in enumerate(lines):
        size = fitsize(s, size); f = T.F(T.BLACK, size); w = ImageDraw.Draw(im).textlength(s, font=f)
        T.txt(im, P, ((W - w) / 2, y), s, f, hl=(i in hl), seed=seed + i); y += int(size * 1.12)
    bb = obj.getbbox()
    if bb: obj = obj.crop(bb)
    top = y + 50; avail = (H - 380) - top; k = min(900 / obj.width, avail / obj.height)
    obj = obj.resize((int(obj.width * k), int(obj.height * k)), Image.LANCZOS)
    im.paste(obj, ((W - obj.width) // 2, top + (avail - obj.height) // 2), obj)
    r = 150; lg = LOGO.resize((2 * r, 2 * r)); im.paste(lg, (W // 2 - r, H - 200 - r), lg)
    return im
def make_tt(P, lines, hl, obj, seed=5, W=1080, H=1920):
    """TikTok cover: everything inside the centre 3:4 crop (y 240-1680) that the profile grid shows, with side margins."""
    im = T.bg(W, H, P); y = 300
    for i, (s, size) in enumerate(lines):
        size = fitsize(s, int(size * 0.78), W=860); f = T.F(T.BLACK, size); w = ImageDraw.Draw(im).textlength(s, font=f)
        T.txt(im, P, ((W - w) / 2, y), s, f, hl=(i in hl), seed=seed + i); y += int(size * 1.12)
    bb = obj.getbbox()
    if bb: obj = obj.crop(bb)
    r = 90; top = y + 40; avail = (1680 - 2 * r - 40) - top; k = min(620 / obj.width, avail / obj.height)
    obj = obj.resize((int(obj.width * k), int(obj.height * k)), Image.LANCZOS)
    im.paste(obj, ((W - obj.width) // 2, top + (avail - obj.height) // 2), obj)
    lg = LOGO.resize((2 * r, 2 * r)); im.paste(lg, (W // 2 - r, 1680 - 2 * r - 10), lg)
    return im
LT = (255, 252, 244, 255)
D = {
 1: ("meralco-owes-you-a-refund", [("MERALCO", 230), ("OWES YOU", 150), ("₱9.5B", 230)], {2},
     lambda: A.receipt(620, rows=(("Usage", "200kWh"), ("Refund", "-₱117")), total=("BACK", "₱117"), title="MERALCO BILL")),
 2: ("booking-hid-hotel-fees-in-taxes", [("BOOKING.COM", 200), ("HID FEES IN", 130), ('"TAXES"', 220)], {2},
     lambda: A.receipt(620, rows=(("Room", "$150"), ("Tax & fees", "+$60")), total=("TOTAL", "$210"), title="CHECKOUT")),
 3: ("verizon-fee-not-a-tax", [("VERIZON", 230), ("FEE IS", 150), ("NOT A TAX", 190)], {2},
     lambda: A.receipt(620, rows=(("Admin fee", "$4.69"), ("Tax?", "NO")), total=("LINE", "$4.69"), title="PHONE BILL")),
 4: ("gcash-still-charges-10", [("GCASH", 250), ("STILL ₱10", 190), ("BANKS: ₱0", 170)], {2},
     lambda: A.receipt(620, rows=(("Bank app", "₱0"), ("GCash", "₱10")), total=("SAME", "SEND"), title="INSTAPAY FEE")),
 5: ("shopee-lazada-5-peso-fee", [("SHOPEE", 220), ("+ LAZADA", 170), ("₱5 FEE", 230)], {2},
     lambda: A.price_tag(700, txt="₱5", color=LT, small="EVERY ORDER")),
 6: ("amazon-may-owe-you-200", [("AMAZON", 240), ("OWES YOU", 150), ("$200", 260)], {2},
     lambda: A.receipt(620, rows=(("Was", "$51"), ("New cap", "$200")), total=("UP TO", "$200"), title="FTC PAYOUT")),
 7: ("ticketmaster-16-billion-fees", [("TICKETMASTER", 200), ("$16.4B", 240), ("IN FEES", 170)], {1},
     lambda: A.ticket(700, txt="FEES")),
}
SHORT_DAYS = (1, 2, 4, 5, 6)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, (slug, lines, hl, objf) in D.items():
        def o():
            x = objf(); return x.convert("RGBA") if x.mode != "RGBA" else x
        make_tt(T.PALS["red"], lines, hl, o(), seed=n).convert("RGB").save(f"{out}/w48-{n}-{slug}-tiktok-cover.jpg", quality=92)
        if n in SHORT_DAYS:
            for k, pk in enumerate(("yellow", "specs", "red"), 1):
                make(T.PALS[pk], lines, hl, o(), seed=n * 10 + k).convert("RGB").save(f"{out}/w48-{n}-{slug}-short-thumbnail-{k}-{pk}.jpg", quality=92)
    print("ok")
