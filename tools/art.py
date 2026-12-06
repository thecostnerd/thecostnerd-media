"""Flat, bold-outline illustrations for The Cost Nerd. No brand logos.
Every function draws on a square RGBA canvas of size S (supersampled 2x then downscaled)."""
import math
from PIL import Image, ImageDraw, ImageFont

INK = (24, 22, 20, 255); CREAM = (244, 238, 226, 255); RED = (216, 38, 30, 255)
YEL = (247, 196, 49, 255); MUST = (232, 168, 36, 255); BUN = (226, 160, 92, 255); SAUS = (178, 62, 44, 255)
BLUE = (64, 110, 214, 255); GREEN = (46, 150, 92, 255); KRAFT = (196, 142, 84, 255); KRAFT2 = (170, 116, 62, 255)
GREY = (120, 116, 108, 255); LIGHT = (255, 252, 244, 255); BROWN = (92, 52, 30, 255); SILVER = (200, 200, 196, 255)
FD = "/usr/share/fonts/opentype/inter/"
BLACK = FD + "InterDisplay-Black.otf"; XB = FD + "Inter-ExtraBold.otf"; SB = FD + "Inter-SemiBold.otf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
K = 2  # supersample


def F(p, s): return ImageFont.truetype(p, int(s))


class C:
    """Canvas helper in a 0..1000 coordinate space."""
    def __init__(self, S=700):
        self.S = S; self.n = S * K
        self.im = Image.new("RGBA", (self.n, self.n), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im)
        self.u = self.n / 1000

    def p(self, *xy): return [v * self.u for v in xy]
    def w(self, v): return max(1, int(v * self.u))

    def rect(self, x0, y0, x1, y1, fill, r=0, ow=12, outline=INK, shadow=True):
        if shadow:
            self.d.rounded_rectangle(self.p(x0 + 14, y0 + 14, x1 + 14, y1 + 14), radius=self.w(r), fill=INK)
        self.d.rounded_rectangle(self.p(x0, y0, x1, y1), radius=self.w(r), fill=fill, outline=outline, width=self.w(ow))

    def ell(self, x0, y0, x1, y1, fill, ow=12, shadow=True):
        if shadow: self.d.ellipse(self.p(x0 + 14, y0 + 14, x1 + 14, y1 + 14), fill=INK)
        self.d.ellipse(self.p(x0, y0, x1, y1), fill=fill, outline=INK, width=self.w(ow))

    def poly(self, pts, fill, ow=12, shadow=True):
        if shadow: self.d.polygon([(x * self.u + 14 * self.u, y * self.u + 14 * self.u) for x, y in pts], fill=INK)
        self.d.polygon([(x * self.u, y * self.u) for x, y in pts], fill=fill, outline=INK, width=self.w(ow))

    def line(self, pts, fill=INK, w=12):
        self.d.line([(x * self.u, y * self.u) for x, y in pts], fill=fill, width=self.w(w), joint="curve")

    def text(self, x, y, s, size, fill=INK, font=BLACK, anchor="mm"):
        self.d.text((x * self.u, y * self.u), s, font=F(font, size * self.u), fill=fill, anchor=anchor)

    def done(self):
        return self.im.resize((self.S, self.S), Image.LANCZOS)


# ---------------- objects ----------------

def hotdog(S=700):
    c = C(S)
    c.ell(110, 420, 890, 700, BUN)                     # bottom bun
    c.rect(80, 380, 920, 520, SAUS, r=70)               # sausage
    c.line([(150, 440), (230, 470), (310, 430), (390, 470), (470, 430), (550, 470), (630, 430), (710, 470), (790, 435), (850, 460)], MUST, 26)
    c.poly([(140, 470), (860, 470), (820, 600), (180, 600)], BUN, shadow=False)
    c.line([(180, 600), (820, 600)], INK, 12)
    return c.done()


def soda_cup(S=700, label="", color=RED):
    c = C(S)
    c.line([(560, 60), (520, 260)], INK, 30); c.line([(560, 60), (520, 260)], RED, 16)   # straw
    c.poly([(260, 240), (740, 240), (680, 930), (320, 930)], color)
    c.rect(220, 200, 780, 280, LIGHT, r=30)
    c.d.rectangle(c.p(300, 470, 700, 640), fill=LIGHT)
    if label: c.text(500, 555, label, 120, INK)
    return c.done()


def price_tag(S=700, txt="$1.50", color=YEL, tcol=INK, rot=-12, small=None):
    c = C(S)
    pts = [(130, 300), (650, 300), (880, 500), (650, 700), (130, 700)]
    c.poly(pts, color)
    c.ell(660, 465, 730, 535, LIGHT, ow=10, shadow=False)
    size = 230 if len(txt) <= 4 else (190 if len(txt) <= 5 else 150)
    c.text(390, 500 if not small else 470, txt, size, tcol)
    if small: c.text(390, 620, small, 60, tcol, XB)
    im = c.done()
    return im.rotate(rot, resample=Image.BICUBIC, expand=False)


def calendar(S=700, top="SINCE", big="1985", color=RED):
    c = C(S)
    c.rect(150, 180, 850, 860, LIGHT, r=40)
    c.d.rounded_rectangle(c.p(150, 180, 850, 380), radius=c.w(40), fill=color, outline=INK, width=c.w(12))
    c.d.rectangle(c.p(156, 330, 844, 380), fill=color)
    c.line([(150, 380), (850, 380)], INK, 12)
    for x in (320, 680):
        c.rect(x - 25, 120, x + 25, 250, GREY, r=20, shadow=False)
    c.text(500, 285, top, 90, LIGHT)
    c.text(500, 620, big, 230, INK)
    return c.done()


def member_card(S=700, color=BLUE):
    c = C(S)
    c.rect(90, 270, 910, 760, color, r=60)
    c.d.rectangle(c.p(96, 360, 904, 440), fill=INK)
    c.rect(160, 520, 320, 640, YEL, r=20, shadow=False)
    c.text(620, 560, "MEMBER", 90, LIGHT)
    c.line([(470, 650), (820, 650)], LIGHT, 18)
    return c.done()


def money_stack(S=700, label="$5.3B"):
    c = C(S)
    for i, y in enumerate((700, 610, 520, 430)):
        c.rect(150, y, 850, y + 110, GREEN, r=20, shadow=(i == 0))
        c.ell(440, y + 20, 560, y + 90, (120, 200, 150, 255), ow=8, shadow=False)
    c.rect(200, 200, 800, 380, YEL, r=40)
    c.text(500, 290, label, 150, INK)
    return c.done()


def pie(S=700, frac=0.66, label="⅔"):
    c = C(S)
    c.ell(130, 130, 870, 870, LIGHT)
    c.d.pieslice(c.p(130, 130, 870, 870), -90, -90 + 360 * frac, fill=RED, outline=INK, width=c.w(12))
    c.d.ellipse(c.p(130, 130, 870, 870), outline=INK, width=c.w(12))
    c.rect(300, 420, 700, 600, YEL, r=30)
    c.text(500, 510, label, 140 if len(label) <= 3 else 110, INK)
    return c.done()


def box(S=700):
    c = C(S)
    c.poly([(150, 380), (500, 250), (850, 380), (500, 510)], KRAFT)
    c.poly([(150, 380), (500, 510), (500, 900), (150, 770)], KRAFT2)
    c.poly([(850, 380), (500, 510), (500, 900), (850, 770)], KRAFT)
    c.poly([(330, 315), (680, 445), (680, 560), (620, 540), (620, 470), (330, 360)], (230, 210, 170, 255), ow=8, shadow=False)
    return c.done()


def maze(S=700):
    c = C(S)
    c.rect(100, 100, 900, 900, LIGHT, r=30)
    walls = [[(100, 250), (750, 250)], [(250, 250), (250, 750)], [(250, 750), (750, 750)], [(750, 400), (750, 900)],
             [(400, 400), (750, 400)], [(400, 400), (400, 600)], [(400, 600), (600, 600)], [(600, 520), (600, 600)],
             [(900, 250), (900, 250)]]
    for wl in walls: c.line(wl, INK, 26)
    c.line([(160, 180), (850, 180), (850, 320), (330, 320), (330, 680), (680, 680), (680, 470), (500, 470), (500, 530)], RED, 18)
    c.ell(470, 500, 530, 560, RED, ow=6, shadow=False)
    c.rect(780, 800, 900, 900, GREEN, r=0, ow=0, outline=None, shadow=False)
    c.text(840, 850, "?", 80, LIGHT)
    return c.done()


def cancel_button(S=700):
    c = C(S)
    c.rect(100, 330, 900, 590, LIGHT, r=60)
    c.text(500, 460, "CANCEL", 150, GREY)
    c.poly([(640, 520), (640, 860), (720, 780), (780, 900), (830, 875), (770, 755), (880, 750)], LIGHT)
    return c.done()


def gavel(S=700):
    c = C(S)
    c.rect(150, 760, 850, 860, KRAFT2, r=20)
    hd = C(S)
    hd.rect(300, 150, 760, 330, BROWN, r=40)
    hd.rect(250, 140, 330, 340, KRAFT, r=20, shadow=False); hd.rect(730, 140, 810, 340, KRAFT, r=20, shadow=False)
    hd.rect(500, 320, 560, 720, KRAFT, r=20)
    h = hd.done().rotate(28, resample=Image.BICUBIC, center=(S * 0.55, S * 0.4))
    out = c.done(); out.alpha_composite(h); return out


def scroll_paper(S=700, title="CONTRACT", lines=4):
    c = C(S)
    c.rect(200, 120, 800, 880, LIGHT, r=30)
    c.text(500, 230, title, 80, INK)
    for i in range(lines):
        c.line([(280, 340 + i * 90), (720, 340 + i * 90)], GREY, 16)
    c.line([(520, 760), (560, 720), (600, 780), (660, 720), (720, 770)], BLUE, 12)
    c.text(400, 770, "∞", 140, RED)
    return c.done()


def brain(S=700):
    c = C(S)
    c.ell(170, 230, 830, 800, (240, 160, 170, 255))
    c.line([(500, 250), (480, 400), (520, 520), (490, 650), (500, 790)], INK, 12)
    for pts in ([(300, 380), (380, 330), (440, 400)], [(250, 560), (340, 500), (420, 560)], [(580, 360), (660, 320), (740, 400)],
                [(570, 560), (660, 500), (760, 570)], [(320, 700), (420, 650)], [(600, 690), (700, 660)]):
        c.line(pts, INK, 10)
    return c.done()


def sale_sign(S=700, txt="SALE"):
    c = C(S)
    c.line([(500, 80), (300, 300)], INK, 10); c.line([(500, 80), (700, 300)], INK, 10)
    c.ell(470, 60, 530, 120, GREY, ow=6, shadow=False)
    c.rect(150, 290, 850, 760, RED, r=30)
    c.text(500, 525, txt, 230, LIGHT)
    return c.done()


def hotel_bell(S=700):
    c = C(S)
    c.rect(130, 720, 870, 800, INK, r=20)
    c.d.pieslice(c.p(180, 320, 820, 1120), 180, 360, fill=YEL, outline=INK, width=c.w(12))
    c.line([(180, 720), (820, 720)], INK, 12)
    c.rect(470, 240, 530, 330, SILVER, r=10)
    c.ell(430, 200, 570, 270, SILVER, ow=10)
    c.line([(300, 560), (360, 470)], LIGHT, 24)
    return c.done()


def receipt(S=700, rows=(("Room", "$89"), ("Resort fee", "+$35")), total=("TOTAL", "$124"), title="RECEIPT"):
    c = C(S)
    top, bot = 80, 880
    c.rect(220, top, 780, bot, LIGHT, r=0)
    for x in range(220, 781, 56):
        c.d.polygon(c.p(x, bot, x + 28, bot + 34, x + 56, bot), fill=LIGHT)
    c.text(500, top + 80, title, 60, INK, MONOB)
    y = top + 190
    for l, r in rows:
        c.text(270, y, l, 50, INK, MONOB, anchor="lm"); c.text(730, y, r, 50, RED if r.startswith("+") else INK, MONOB, anchor="rm"); y += 90
    c.line([(270, y), (730, y)], GREY, 8); y += 80
    c.text(270, y, total[0], 64, INK, MONOB, anchor="lm"); c.text(730, y, total[1], 64, RED, MONOB, anchor="rm")
    return c.done()


def ticket(S=700, txt="$10M"):
    c = C(S)
    c.rect(100, 300, 900, 700, YEL, r=30)
    c.ell(60, 450, 160, 550, (0, 0, 0, 0), shadow=False)
    c.d.ellipse(c.p(60, 450, 160, 550), fill=(0, 0, 0, 0))
    c.line([(320, 320), (320, 680)], INK, 8)
    c.text(210, 500, "ADMIT", 50, INK, XB) if False else None
    c.text(610, 500, txt, 210, RED)
    c.text(210, 500, "★", 140, INK)
    return c.done()


def stamp(S=700, txt="FINED", color=RED):
    c = C(S)
    c.d.rounded_rectangle(c.p(100, 330, 900, 670), radius=c.w(30), outline=color, width=c.w(36))
    c.text(500, 500, txt, 220 if len(txt) <= 5 else 160, color)
    return c.done().rotate(-14, resample=Image.BICUBIC)


def bag(S=700, color=RED, txt=""):
    c = C(S)
    c.d.arc(c.p(330, 120, 670, 480), 180, 360, fill=INK, width=c.w(30))
    c.poly([(200, 300), (800, 300), (850, 880), (150, 880)], color)
    if txt: c.text(500, 600, txt, 150, LIGHT)
    return c.done()


def scissors_coupon(S=700):
    c = C(S)
    c.d.rectangle(c.p(120, 260, 880, 740), outline=INK, width=c.w(12), fill=LIGHT)
    for x in range(120, 880, 60): c.line([(x, 250), (x + 30, 250)], INK, 10)
    c.text(500, 430, "COUPON", 120, INK)
    c.text(500, 600, "20% OFF", 110, RED)
    c.line([(140, 170), (860, 830)], RED, 50); c.line([(860, 170), (140, 830)], RED, 50)
    return c.done()


def chart_down(S=700, a="$17.3B", b="$13.0B"):
    c = C(S)
    c.rect(80, 80, 920, 920, LIGHT, r=30)
    c.rect(200, 300, 420, 820, BLUE, r=10, shadow=False)
    c.rect(580, 470, 800, 820, RED, r=10, shadow=False)
    c.line([(140, 820), (860, 820)], INK, 14)
    c.text(310, 240, a, 70, INK); c.text(690, 410, b, 70, RED)
    c.text(310, 875, "2011", 50, GREY, XB); c.text(690, 875, "2012", 50, GREY, XB)
    return c.done()


def exit_door(S=700):
    c = C(S)
    c.rect(260, 150, 740, 900, KRAFT, r=10)
    c.ell(640, 520, 690, 570, YEL, ow=8, shadow=False)
    c.rect(300, 40, 700, 130, GREEN, r=10)
    c.text(500, 85, "EXIT", 70, LIGHT)
    return c.done()


def trophy(S=700):
    c = C(S)
    c.rect(330, 780, 670, 880, BROWN, r=10)
    c.rect(450, 600, 550, 790, YEL, r=0)
    c.d.arc(c.p(150, 220, 380, 500), 90, 270, fill=INK, width=c.w(24))
    c.d.arc(c.p(620, 220, 850, 500), 270, 90, fill=INK, width=c.w(24))
    c.d.chord(c.p(250, 50, 750, 700), 0, 180, fill=YEL, outline=INK, width=c.w(12))
    c.d.rectangle(c.p(250, 180, 750, 380), fill=YEL); c.line([(250, 180), (250, 380)], INK, 12); c.line([(750, 180), (750, 380)], INK, 12)
    c.line([(250, 180), (750, 180)], INK, 12)
    c.text(500, 360, "★", 160, LIGHT)
    return c.done()


def bottle(S=700, label="5¢"):
    c = C(S)
    pts = [(440, 80), (560, 80), (560, 260), (650, 420), (650, 900), (350, 900), (350, 420), (440, 260)]
    c.poly(pts, (74, 40, 30, 255))
    c.rect(420, 50, 580, 110, SILVER, r=10)
    c.rect(350, 500, 650, 700, RED, r=0)
    c.text(500, 600, label, 120, LIGHT)
    c.line([(400, 760), (400, 860)], (255, 255, 255, 120), 18)
    return c.done()


def coin(S=700, txt="5¢"):
    c = C(S)
    c.ell(150, 150, 850, 850, SILVER)
    c.ell(220, 220, 780, 780, (225, 225, 220, 255), ow=8, shadow=False)
    c.text(500, 510, txt, 260, INK)
    return c.done()


def billboard(S=700, l1="DRINK", l2="5 CENTS"):
    c = C(S)
    c.rect(300, 640, 360, 920, GREY, r=0); c.rect(640, 640, 700, 920, GREY, r=0)
    c.rect(80, 200, 920, 660, RED, r=20)
    c.text(500, 340, l1, 120, LIGHT)
    c.text(500, 510, l2, 150, YEL)
    return c.done()


def vending(S=700):
    c = C(S)
    c.rect(220, 70, 780, 930, RED, r=30)
    c.rect(280, 140, 580, 700, (40, 40, 44, 255), r=10)
    for i in range(3):
        for j in range(2):
            c.rect(310 + j * 130, 180 + i * 170, 410 + j * 130, 300 + i * 170, (74, 40, 30, 255), r=10, ow=6, shadow=False)
    c.rect(620, 220, 730, 300, LIGHT, r=10, ow=8)
    c.line([(650, 260), (700, 260)], INK, 14)
    c.text(675, 380, "5¢", 80, LIGHT)
    c.rect(300, 760, 700, 860, (40, 40, 44, 255), r=10)
    return c.done()


def chips_bag(S=700, scale=1.0, txt="CHIPS", color=YEL):
    c = C(S)
    s = scale
    cx = 500; w = 300 * s; h = 400 * s; cy = 520
    pts = [(cx - w, cy - h), (cx + w, cy - h), (cx + w * 0.92, cy + h), (cx - w * 0.92, cy + h)]
    c.poly(pts, color)
    for x in range(int(cx - w), int(cx + w), 40):
        c.line([(x, cy - h - 10), (x + 20, cy - h + 20)], INK, 8)
    c.text(cx, cy - 40 * s, txt, 120 * s, RED)
    c.text(cx, cy + 180 * s, "NET WT", 50 * s, INK, XB)
    return c.done()


def magnifier(S=700, txt="10 oz"):
    c = C(S)
    c.line([(640, 640), (880, 880)], INK, 70); c.line([(640, 640), (880, 880)], BROWN, 46)
    c.ell(140, 140, 700, 700, (220, 236, 245, 255), ow=26)
    c.text(420, 420, txt, 130, RED)
    return c.done()


def toilet_roll(S=700):
    c = C(S)
    c.rect(220, 200, 700, 820, LIGHT, r=10)
    c.ell(600, 200, 800, 820, LIGHT)
    c.ell(660, 440, 740, 580, GREY, ow=8, shadow=False)
    c.line([(300, 820), (300, 920), (420, 900)], INK, 10)
    return c.done()


def arrow(S=700, color=RED, direction="right"):
    c = C(S)
    pts = [(120, 400), (580, 400), (580, 250), (880, 500), (580, 750), (580, 600), (120, 600)]
    c.poly(pts, color)
    im = c.done()
    return im.rotate({"right": 0, "down": -90, "up": 90}[direction], resample=Image.BICUBIC)


def question(S=700):
    c = C(S)
    c.ell(120, 120, 880, 880, YEL)
    c.text(500, 520, "?", 520, INK)
    return c.done()


def card_statement(S=700):
    c = C(S)
    c.rect(170, 80, 830, 920, LIGHT, r=20)
    c.text(500, 170, "STATEMENT", 64, INK, MONOB)
    items = [("STREAMING", "$15.49"), ("MUSIC", "$11.99"), ("PRIME", "$14.99"), ("GYM", "$29.99"), ("??? APP", "$9.99")]
    y = 300
    for i, (a, b) in enumerate(items):
        col = RED if i == 4 else INK
        c.text(230, y, a, 46, col, MONOB, anchor="lm"); c.text(770, y, b, 46, col, MONOB, anchor="rm"); y += 110
    c.d.ellipse(c.p(200, 690, 800, 790), outline=RED, width=c.w(12))
    return c.done()


ART = {k: v for k, v in globals().items() if callable(v) and k not in ("F", "C") and not k.startswith("_")}


if __name__ == "__main__":
    names = ["hotdog", "soda_cup", "price_tag", "calendar", "member_card", "money_stack", "pie", "box", "maze", "cancel_button",
             "gavel", "scroll_paper", "brain", "sale_sign", "hotel_bell", "receipt", "ticket", "stamp", "bag", "scissors_coupon",
             "chart_down", "exit_door", "trophy", "bottle", "coin", "billboard", "vending", "chips_bag", "magnifier", "toilet_roll",
             "arrow", "question", "card_statement"]
    cols = 7; S = 300
    sheet = Image.new("RGBA", (cols * S, math.ceil(len(names) / cols) * S), (40, 40, 40, 255))
    for i, n in enumerate(names):
        im = ART[n](S)
        sheet.alpha_composite(im, ((i % cols) * S, (i // cols) * S))
    sheet.convert("RGB").save("artsheet.png")
    print("ok")


def gas_sign(S=700, price="3.49", frac="9/10"):
    c = C(S)
    c.rect(440, 700, 560, 960, GREY, r=0)
    c.rect(150, 90, 850, 720, (30, 30, 34, 255), r=30)
    c.rect(150, 90, 850, 230, RED, r=30)
    c.d.rectangle(c.p(156, 190, 844, 230), fill=RED)
    c.text(500, 160, "GAS", 100, LIGHT)
    c.text(440, 440, "$" + price, 165, YEL)
    c.text(755, 370, frac, 70, YEL)
    c.text(500, 620, "REGULAR", 60, SILVER, XB)
    return c.done()


def catalog(S=700):
    c = C(S)
    c.rect(210, 90, 790, 910, LIGHT, r=10)
    c.d.rectangle(c.p(216, 96, 784, 230), fill=RED)
    c.text(500, 165, "CATALOG", 90, LIGHT)
    # dress silhouette
    c.poly([(440, 300), (560, 300), (590, 420), (680, 760), (320, 760), (410, 420)], BLUE)
    c.line([(440, 300), (420, 260)], INK, 10); c.line([(560, 300), (580, 260)], INK, 10)
    c.rect(560, 640, 760, 760, YEL, r=10, ow=8)
    c.text(660, 700, "$??", 70, INK)
    c.text(500, 840, "Same item, 3 versions", 44, GREY, XB)
    return c.done()


def left_digit(S=700, a=("$4", "9"), b=("$5", "0")):
    c = C(S)
    for i, (big, rest) in enumerate((a, b)):
        y0 = 160 + i * 380
        c.rect(120, y0, 880, y0 + 290, LIGHT if i else YEL, r=30)
        sz = 230 if len(big) <= 2 else 170
        split = 600 if len(big) <= 2 else 660
        c.text(split, y0 + 145, big, sz, RED if i == 0 else INK, anchor="rm")
        c.text(split + 10, y0 + 145, rest, sz, (160, 150, 130, 255), anchor="lm")
    return c.done()


ART.update({"gas_sign": gas_sign, "catalog": catalog, "left_digit": left_digit})


# ---------------- Black Friday episode objects ----------------

def toothbrush(S=700, color=BLUE):
    c = C(S)
    c.rect(420, 330, 580, 900, color, r=70)
    c.rect(440, 90, 560, 360, LIGHT, r=50)
    for y in range(120, 300, 45):
        c.d.rounded_rectangle(c.p(450, y, 550, y + 28), radius=c.w(10), fill=(120, 190, 240, 255))
    c.ell(465, 520, 535, 590, LIGHT, ow=8, shadow=False)
    c.line([(445, 700), (555, 700)], INK, 8)
    return c.done()


def tv(S=700, txt="58\"", sub=""):
    c = C(S)
    c.rect(80, 170, 920, 700, INK, r=24)
    c.d.rounded_rectangle(c.p(115, 205, 885, 665), radius=c.w(10), fill=(64, 110, 214, 255))
    c.d.polygon([(c.p(115, 665)[0], c.p(115, 665)[1]), tuple(c.p(520, 205)), tuple(c.p(885, 205)), tuple(c.p(885, 300)), tuple(c.p(300, 665))], fill=(96, 140, 230, 255))
    c.text(500, 420 if sub else 435, txt, 170, LIGHT)
    if sub: c.text(500, 570, sub, 60, LIGHT, XB)
    c.poly([(420, 700), (580, 700), (640, 820), (360, 820)], GREY)
    return c.done()


def stick_vacuum(S=700):
    c = C(S)
    c.line([(620, 110), (440, 760)], INK, 34); c.line([(620, 110), (440, 760)], GREY, 18)
    c.rect(560, 90, 700, 360, RED, r=40)
    c.rect(590, 140, 670, 300, (255, 140, 120, 255), r=30, shadow=False)
    c.rect(270, 740, 600, 860, INK, r=30)
    c.rect(290, 760, 580, 820, YEL, r=20, shadow=False)
    return c.done()


def robot_vacuum(S=700):
    c = C(S)
    c.ell(130, 260, 870, 820, (60, 60, 64, 255))
    c.ell(220, 330, 780, 750, (90, 90, 96, 255), ow=8, shadow=False)
    c.ell(430, 380, 570, 470, LIGHT, ow=8, shadow=False)
    c.ell(470, 400, 530, 450, GREEN, ow=0, shadow=False)
    c.line([(320, 640), (680, 640)], INK, 10)
    return c.done()


def earbuds(S=700):
    c = C(S)
    c.rect(250, 430, 750, 860, LIGHT, r=140)
    c.line([(260, 560), (740, 560)], INK, 10)
    c.ell(470, 690, 530, 750, GREEN, ow=0, shadow=False)
    for x0 in (280, 560):
        c.ell(x0, 130, x0 + 160, 290, LIGHT)
        c.rect(x0 + 50, 260, x0 + 110, 420, LIGHT, r=30)
    return c.done()


def blender(S=700):
    c = C(S)
    c.poly([(300, 120), (700, 120), (650, 620), (350, 620)], (200, 230, 240, 255))
    c.rect(280, 90, 720, 150, INK, r=20)
    c.poly([(340, 420), (660, 420), (650, 610), (350, 610)], (240, 120, 160, 255), ow=0, shadow=False)
    c.rect(300, 620, 700, 880, RED, r=40)
    c.ell(440, 690, 560, 810, LIGHT, ow=10, shadow=False)
    return c.done()


def countdown(S=700, txt="02:59:41", label="DEAL ENDS IN"):
    c = C(S)
    c.rect(80, 300, 920, 720, INK, r=40)
    c.text(500, 390, label, 62, YEL, XB)
    c.text(500, 560, txt, 150, RED, MONOB)
    return c.done()


def price_history(S=700, pts=((0, 299), (1, 299), (2, 420), (3, 500), (4, 350)), labels=("MAY", "", "", "OCT", "BF"), hi=None, lo=None, cur="£", mark=None):
    """Simple line chart of a price over time. mark = index to circle."""
    c = C(S)
    c.rect(60, 120, 940, 880, LIGHT, r=30)
    vals = [p[1] for p in pts]; hi = hi or max(vals) * 1.08; lo = lo if lo is not None else min(vals) * 0.8
    n = len(pts) - 1
    X = lambda i: 210 + i * (580 / max(1, n)); Y = lambda v: 760 - (v - lo) / (hi - lo) * 520
    c.line([(120, 770), (900, 770)], GREY, 8)
    c.line([(X(i), Y(v)) for i, v in pts], RED, 18)
    for k, (i, v) in enumerate(pts):
        r = 22
        c.d.ellipse(c.p(X(i) - r, Y(v) - r, X(i) + r, Y(v) + r), fill=YEL if k == mark else LIGHT, outline=INK, width=c.w(8))
        c.text(X(i), Y(v) - 62, f"{cur}{v}", 54, INK)
        if labels[k]: c.text(X(i), 825, labels[k], 46, GREY, XB)
    if mark is not None:
        i, v = pts[mark]; r = 70
        c.d.ellipse(c.p(X(i) - r, Y(v) - r, X(i) + r, Y(v) + r), outline=RED, width=c.w(10))
    return c.done()


def days_strip(S=700, total=26, hit=(3,), label="FULL PRICE DAYS"):
    """A grid of days with a few highlighted."""
    c = C(S)
    c.rect(60, 160, 940, 840, LIGHT, r=30)
    c.text(500, 240, label, 56, INK, XB)
    cols = 9; cell = 84; x0 = 500 - cols * cell / 2; y0 = 320
    for k in range(total):
        r_, q = divmod(k, cols); x = x0 + q * cell; y = y0 + r_ * cell
        c.d.rounded_rectangle(c.p(x + 6, y + 6, x + cell - 6, y + cell - 6), radius=c.w(10), fill=RED if k in hit else (226, 220, 206, 255), outline=INK, width=c.w(5))
    return c.done()


def flag_card(S=700, txt="UK", color=BLUE):
    c = C(S)
    c.rect(170, 260, 830, 740, color, r=30)
    c.text(500, 500, txt, 240, LIGHT)
    return c.done()


ART.update({"toothbrush": toothbrush, "tv": tv, "stick_vacuum": stick_vacuum, "robot_vacuum": robot_vacuum, "earbuds": earbuds,
            "blender": blender, "countdown": countdown, "price_history": price_history, "days_strip": days_strip, "flag_card": flag_card})


# ---------------- Pay later week (Nov 19-25, 2026) ----------------

def phone(S=700, screen="PAY IN 4", sub="", color=YEL, scol=INK):
    """Generic smartphone (no brand) showing one checkout button."""
    c = C(S)
    c.rect(270, 60, 730, 940, (62, 60, 66, 255), r=70)
    c.d.rounded_rectangle(c.p(300, 130, 700, 860), radius=c.w(30), fill=LIGHT)
    c.rect(440, 85, 560, 105, GREY, r=10, shadow=False)
    c.text(500, 220, "CHECKOUT", 44, GREY, XB)
    c.line([(340, 290), (660, 290)], (226, 220, 206, 255), 8)
    c.rect(330, 520, 670, 680, color, r=60, ow=10)
    size = 62 if len(screen) <= 8 else (50 if len(screen) <= 11 else 40)
    c.text(500, 600, screen, size, scol)
    if sub: c.text(500, 760, sub, 58, INK, XB)
    return c.done()


def layaway_card(S=700):
    """A 1990s-style layaway ticket: pay first, pick up later."""
    c = C(S)
    c.rect(160, 90, 840, 900, LIGHT, r=10)
    c.d.rectangle(c.p(166, 96, 834, 220), fill=BLUE)
    c.text(500, 158, "LAYAWAY", 90, LIGHT)
    for i in range(4):
        y = 290 + i * 120
        c.d.rectangle(c.p(230, y, 770, y + 90), outline=INK, width=c.w(6))
        c.text(260, y + 45, f"PAYMENT {i + 1}", 44, INK, MONOB, anchor="lm")
        if i < 3:
            c.text(700, y + 45, "PAID", 46, GREEN, XB, anchor="mm")
    c.text(500, 820, "PICK UP WHEN PAID", 46, RED, XB)
    return c.done()


def bars2(S=700, a="$45.6B", b="$6.7B", la="2021", lb="2022", ha=1.0, hb=0.15, ca=BLUE, cb=RED):
    """Generic two-bar before/after chart."""
    c = C(S)
    c.rect(80, 80, 920, 920, LIGHT, r=30)
    base, top = 800, 260
    ya = base - (base - top) * ha; yb = base - (base - top) * hb
    c.rect(200, ya, 420, base, ca, r=10, shadow=False)
    c.rect(580, yb, 800, base, cb, r=10, shadow=False)
    c.line([(140, base), (860, base)], INK, 14)
    c.text(310, ya - 60, a, 72, INK); c.text(690, yb - 60, b, 72, RED)
    c.text(310, 860, la, 52, GREY, XB); c.text(690, 860, lb, 52, GREY, XB)
    return c.done()


def pay4(S=700, labels=("WEEK 0", "WEEK 2", "WEEK 4", "WEEK 6"), amt="$75", hit=None):
    """Four payments on a timeline. hit = index to highlight in red."""
    c = C(S)
    c.rect(60, 250, 940, 750, LIGHT, r=30)
    c.line([(150, 470), (850, 470)], GREY, 12)
    for i, l in enumerate(labels):
        x = 170 + i * 220
        col = RED if hit == i else YEL
        c.ell(x - 80, 390, x + 80, 550, col, ow=10, shadow=False)
        c.text(x, 470, amt, 44 if len(amt) <= 4 else 36, INK if col == YEL else LIGHT)
        c.text(x, 640, l, 44, INK, XB)
    return c.done()


def big_button(S=700, txt="PAY IN 4", color=YEL):
    c = C(S)
    c.rect(90, 330, 910, 670, color, r=170)
    c.text(500, 500, txt, 150 if len(txt) <= 8 else 110, INK)
    return c.done()


ART.update({"phone": phone, "layaway_card": layaway_card, "bars2": bars2, "pay4": pay4, "big_button": big_button})


def tall_can(S=700, price="99¢", label="ICED TEA", color=BLUE, band=YEL):
    """Generic tallboy drink can with the price printed on it (no brand trade dress)."""
    c = C(S)
    c.rect(300, 120, 700, 920, color, r=60)                        # body
    c.ell(300, 70, 700, 170, SILVER)                               # lid
    c.ell(420, 95, 580, 140, (170, 170, 166, 255), ow=8, shadow=False)  # tab
    c.d.rectangle(c.p(306, 420, 694, 640), fill=band)              # label band
    c.line([(306, 420), (694, 420)], INK, 10); c.line([(306, 640), (694, 640)], INK, 10)
    c.text(500, 530, label, 66 if len(label) <= 8 else 54, INK)
    c.ell(395, 200, 605, 380, LIGHT, ow=10, shadow=False)          # printed price roundel
    c.text(500, 292, price, 92 if len(price) <= 3 else 70, RED)
    c.line([(360, 700), (360, 860)], (255, 255, 255, 140), 18)     # shine
    return c.done()


def checklist(S=700, rows=("NO ADS", "OWN FACTORIES", "RAIL FREIGHT"), title=""):
    """A card with ticked rows."""
    c = C(S)
    c.rect(90, 140, 910, 860, LIGHT, r=30)
    y0 = 270 if not title else 330
    if title: c.text(500, 230, title, 60, GREY, XB)
    step = (740 - y0) / max(1, len(rows) - 1) if len(rows) > 1 else 0
    fs = 70 if max(len(r) for r in rows) <= 12 else 56
    for i, r in enumerate(rows):
        y = y0 + i * step
        c.ell(150, y - 55, 260, y + 55, GREEN, ow=8, shadow=False)
        c.line([(178, y), (200, y + 25), (236, y - 25)], LIGHT, 16)
        c.text(300, y, r, fs, INK, BLACK, anchor="lm")
    return c.done()


ART.update({"tall_can": tall_can, "checklist": checklist})


def coffee_cups(S=700, sizes=(("SHORT", "8"), ("TALL", "12"), ("GRANDE", "16"), ("VENTI", "20")), hidden=0, hit=None):
    """Plain coffee cups by size (no brand marks). hidden = index drawn dashed/ghosted, hit = index highlighted."""
    c = C(S)
    c.rect(30, 40, 970, 975, LIGHT, r=30)
    xs = [150, 383, 617, 850]; base = 770
    hs = [int(120 + 28 * int(o)) for _, o in sizes]
    mx = max(hs)
    if mx > 640: hs = [int(h * 640 / mx) for h in hs]
    for i, ((nm, oz), x, h) in enumerate(zip(sizes, xs, hs)):
        w = 40 + int(oz) * 3
        top = base - h
        if i == hidden:
            pts = [(x - w, top), (x + w, top), (x + w * 0.8, base), (x - w * 0.8, base), (x - w, top)]
            for a, b in zip(pts, pts[1:]):
                n = 8
                for k in range(n):
                    if k % 2 == 0:
                        p0 = (a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n)
                        p1 = (a[0] + (b[0] - a[0]) * (k + 1) / n, a[1] + (b[1] - a[1]) * (k + 1) / n)
                        c.line([p0, p1], RED, 12)
            c.text(x, top + h * 0.5, "?", 120, RED)
        else:
            col = YEL if i == hit else CREAM
            c.poly([(x - w, top), (x + w, top), (x + w * 0.8, base), (x - w * 0.8, base)], col)
            c.rect(x - w - 12, top - 40, x + w + 12, top + 6, (62, 60, 66, 255), r=12, shadow=False)
            c.d.rectangle(c.p(x - w * 0.9, top + h * 0.38, x + w * 0.9, top + h * 0.6), fill=KRAFT)
        c.text(x, base + 70, f"{oz} oz", 72, INK)
        c.text(x, base + 145, nm, 50, GREY, XB)
    return c.done()


def menu_board(S=700, rows=(("TALL", "12 oz"), ("GRANDE", "16 oz"), ("VENTI", "20 oz")), ghost=None):
    """A dark cafe menu board listing sizes. ghost = a row text shown crossed-out/missing at the top."""
    c = C(S)
    c.rect(80, 140, 920, 860, (40, 40, 38, 255), r=24)
    c.text(500, 230, "SIZES", 60, YEL)
    y = 340
    if ghost:
        c.text(200, y, ghost, 64, (90, 90, 86, 255), BLACK, anchor="lm")
        c.line([(180, y), (520, y)], RED, 10); y += 130
    for nm, oz in rows:
        c.text(200, y, nm, 64, LIGHT, BLACK, anchor="lm")
        c.text(800, y, oz, 56, YEL, XB, anchor="rm"); y += 130
    return c.done()


ART.update({"coffee_cups": coffee_cups, "menu_board": menu_board})


def shots_compare(S=700, a=("SHORT", "8 oz"), b=("TALL", "12 oz"), shot="1 SHOT", extra="+ MILK"):
    """Two plain cups with the same espresso shot; the bigger one just adds milk."""
    c = C(S)
    c.rect(30, 40, 970, 975, LIGHT, r=30)
    for (nm, oz), x, h, w in ((a, 280, 340, 95), (b, 700, 520, 120)):
        base = 760; top = base - h
        c.poly([(x - w, top), (x + w, top), (x + w * 0.8, base), (x - w * 0.8, base)], CREAM)
        c.rect(x - w - 12, top - 40, x + w + 12, top + 6, (62, 60, 66, 255), r=12, shadow=False)
        c.d.rectangle(c.p(x - w * 0.78, base - 120, x + w * 0.78, base - 12), fill=BROWN)   # espresso layer
        c.text(x, base - 66, shot, 40, LIGHT, XB)
        c.text(x, base + 70, oz, 64, INK)
        c.text(x, base + 140, nm, 46, GREY, XB)
    c.text(700, 760 - 520 + 220, extra, 44, RED)
    return c.done()


ART.update({"shots_compare": shots_compare})


def egg_carton(S=700, label="PAY IN 4", n=6):
    """An open egg carton (generic) with a pay-later tag."""
    c = C(S)
    c.poly([(90, 470), (910, 470), (860, 780), (140, 780)], KRAFT)            # tray
    c.poly([(110, 470), (890, 470), (850, 260), (150, 260)], KRAFT2)          # lid (open)
    for i in range(n):
        x = 205 + i * 118
        c.ell(x - 52, 360, x + 52, 520, (250, 246, 236, 255), ow=10)
    c.line([(140, 640), (860, 640)], KRAFT2, 10)
    if label:
        c.rect(300, 600, 700, 720, YEL, r=20)
        c.text(500, 660, label, 58, INK)
    return c.done()


def credit_gauge(S=700, val=0.62, label="CREDIT SCORE", note="NOT REPORTED"):
    """A credit-score dial with a needle and an optional 'not reported' banner."""
    import math
    c = C(S)
    cx, cy, r = 500, 600, 360
    segs = [RED, (232, 120, 40, 255), YEL, (150, 196, 70, 255), GREEN]
    for i, col in enumerate(segs):
        a0 = 180 + i * 36; a1 = a0 + 36
        c.d.pieslice(c.p(cx - r, cy - r, cx + r, cy + r), a0, a1, fill=col, outline=INK, width=max(1, int(10 * c.u)))
    c.ell(cx - 230, cy - 230, cx + 230, cy + 230, LIGHT, ow=10, shadow=False)
    a = math.radians(180 + 180 * val)
    c.line([(cx, cy), (cx + 300 * math.cos(a), cy + 300 * math.sin(a))], INK, 22)
    c.ell(cx - 40, cy - 40, cx + 40, cy + 40, INK, ow=0, shadow=False)
    c.text(cx, cy + 90, label, 52, INK)
    if note:
        c.rect(220, 740, 780, 860, RED, r=20)
        c.text(500, 800, note, 56, LIGHT)
    return c.done()


ART.update({"egg_carton": egg_carton, "credit_gauge": credit_gauge})


def suitcase(S=700, tag="$45", color=BLUE):
    """A plain rolling suitcase with a luggage tag."""
    c = C(S)
    c.rect(400, 120, 600, 210, (62, 60, 66, 255), r=30, shadow=False)          # handle
    c.rect(430, 150, 570, 220, CREAM, r=20, ow=0, shadow=False)
    c.rect(250, 210, 750, 820, color, r=50)
    for x in (380, 500, 620): c.line([(x, 250), (x, 780)], (255, 255, 255, 90), 14)
    c.ell(290, 810, 370, 890, INK, ow=0, shadow=False); c.ell(630, 810, 710, 890, INK, ow=0, shadow=False)
    if tag:
        c.line([(700, 300), (800, 420)], INK, 8)
        c.rect(740, 400, 950, 560, YEL, r=18)
        c.text(845, 480, tag, 70 if len(tag) <= 4 else 52, INK)
    return c.done()


ART.update({"suitcase": suitcase})


def fries(S=700, label="FREE", color=BLUE):
    """A generic fries carton (no brand trade dress) with a small label."""
    c = C(S)
    for i, x in enumerate(range(330, 690, 40)):
        top = 150 + (i % 3) * 40
        c.rect(x, top, x + 34, 520, YEL, r=8, ow=8)
    c.poly([(270, 430), (730, 430), (680, 860), (320, 860)], color)
    c.line([(300, 520), (700, 520)], (255, 255, 255, 90), 10)
    if label:
        c.rect(380, 620, 620, 740, LIGHT, r=18)
        c.text(500, 680, label, 64 if len(label) <= 4 else 48, INK)
    return c.done()


ART.update({"fries": fries})


def toll_box(S=700, label="TOLL", fee="$6.95"):
    """A generic windshield toll transponder box with a price sticker (no brand)."""
    c = C(S)
    c.rect(180, 300, 820, 700, (62, 60, 66, 255), r=60)
    c.rect(230, 350, 770, 650, (90, 88, 96, 255), r=40, ow=8, shadow=False)
    c.ell(270, 420, 370, 520, GREEN, ow=8, shadow=False)
    c.text(560, 500, label, 110 if len(label) <= 4 else 80, CREAM)
    c.line([(420, 300), (420, 220)], INK, 14); c.line([(580, 300), (580, 220)], INK, 14)
    c.rect(330, 170, 670, 240, SILVER, r=20, ow=8, shadow=False)
    if fee:
        c.rect(560, 600, 900, 780, YEL, r=20)
        c.text(730, 690, fee, 84 if len(fee) <= 5 else 64, INK)
    return c.done()


def car_key(S=700, tag="RENTAL"):
    """A plain car key fob on a ring with a paper tag."""
    c = C(S)
    c.ell(180, 160, 400, 380, (0, 0, 0, 0), ow=22, shadow=False)
    c.rect(330, 330, 620, 820, (40, 38, 42, 255), r=90)
    c.ell(410, 430, 540, 560, RED, ow=8, shadow=False); c.ell(410, 600, 540, 730, SILVER, ow=8, shadow=False)
    if tag:
        c.line([(300, 330), (660, 260)], INK, 8)
        c.rect(620, 180, 900, 360, LIGHT, r=18)
        c.text(760, 270, tag, 60 if len(tag) <= 6 else 44, INK)
    return c.done()


ART.update({"toll_box": toll_box, "car_key": car_key})


# ---- W49 rent week (Nov 29, 2026) ----
def apartment(S=700, sign="FOR RENT", price="$1,600", color=KRAFT):
    """Generic mid-rise apartment block with a rent sign."""
    c = C(S)
    c.rect(220, 120, 780, 900, color, r=8)
    c.rect(190, 90, 810, 150, KRAFT2, r=8)
    for r_ in range(4):
        for k in range(3):
            x = 270 + k * 170; y = 190 + r_ * 140
            c.rect(x, y, x + 110, y + 90, (190, 216, 240, 255), r=6, ow=8, shadow=False)
    c.rect(440, 760, 560, 900, BROWN, r=6, ow=8, shadow=False)
    c.rect(560, 640, 960, 860, LIGHT, r=16)
    c.text(760, 700, sign, 50, RED, XB)
    c.text(760, 790, price, 84 if len(price) <= 6 else 64, INK)
    return c.done()


def meter(S=700, reading="₱30", unit="/kWh", label="SUBMETER"):
    """Generic electric meter with a rate readout (no utility branding)."""
    c = C(S)
    c.rect(230, 80, 770, 920, (214, 214, 208, 255), r=60)
    c.ell(290, 150, 710, 570, LIGHT, ow=12, shadow=False)
    c.d.rounded_rectangle(c.p(340, 250, 660, 360), radius=c.w(12), fill=INK)
    c.text(500, 305, reading, 74 if len(reading) <= 4 else 58, YEL, MONOB)
    c.text(500, 430, unit, 52, GREY, XB)
    c.line([(500, 520), (600, 470)], RED, 14)
    c.rect(300, 640, 700, 760, YEL, r=20, ow=10)
    c.text(500, 700, label, 50 if len(label) <= 9 else 40, INK, XB)
    c.line([(400, 920), (400, 980)], INK, 20); c.line([(600, 920), (600, 980)], INK, 20)
    return c.done()


def lease(S=700, title="LEASE", rows=(("Rent", "$1,400"), ("Fees", "+$80")), stamp=""):
    """A lease document with line items and an optional stamp."""
    c = C(S)
    c.rect(200, 70, 800, 930, LIGHT, r=14)
    c.text(500, 170, title, 92, INK)
    c.line([(260, 240), (740, 240)], INK, 10)
    for i, (a, b) in enumerate(rows):
        y = 330 + i * 110
        c.text(270, y, a, 52, INK, XB, anchor="lm"); c.text(730, y, b, 56, RED if b.startswith("+") else INK, BLACK, anchor="rm")
    for i in range(3):
        y = 330 + len(rows) * 110 + i * 60
        c.line([(270, y), (730, y)], (226, 220, 206, 255), 10)
    c.line([(270, 850), (520, 850)], INK, 8); c.text(270, 880, "SIGN HERE", 30, GREY, XB, anchor="lm")
    if stamp:
        c.rect(520, 760, 780, 880, RED, r=12, ow=8, shadow=False); c.text(650, 820, stamp, 44 if len(stamp) <= 8 else 34, LIGHT, XB)
    return c.done()


ART.update({"apartment": apartment, "meter": meter, "lease": lease})


def atm(S=700, screen="$4.86", sub="FEE"):
    """Generic cash machine (no bank branding) with a fee on screen."""
    c = C(S)
    c.rect(200, 60, 800, 940, (70, 74, 84, 255), r=40)
    c.rect(250, 120, 750, 420, (30, 34, 40, 255), r=20, ow=10, shadow=False)
    c.text(500, 230, screen, 120 if len(screen) <= 5 else 90, YEL)
    c.text(500, 350, sub, 50, LIGHT, XB)
    for r_ in range(3):
        for k in range(3):
            c.rect(300 + k * 110, 480 + r_ * 90, 380 + k * 110, 545 + r_ * 90, SILVER, r=10, ow=6, shadow=False)
    c.rect(620, 480, 720, 720, RED, r=10, ow=6, shadow=False)
    c.rect(280, 780, 720, 840, INK, r=10, shadow=False)
    c.rect(380, 800, 620, 900, GREEN, r=6, ow=6, shadow=False); c.text(500, 852, "$", 60, LIGHT)
    return c.done()


ART.update({"atm": atm})


def gift_card(S=700, amount="$50", label="GIFT CARD", color=RED, bal=None):
    """Generic gift card (no store branding) with a ribbon and an amount; optional balance chip."""
    c = C(S)
    c.rect(80, 250, 920, 770, color, r=56)
    c.d.rectangle(c.p(600, 256, 680, 764), fill=YEL)
    c.d.rectangle(c.p(86, 470, 914, 550), fill=YEL)
    c.ell(560, 400, 660, 500, YEL, ow=10, shadow=False); c.ell(620, 400, 720, 500, YEL, ow=10, shadow=False)
    c.text(330, 360, label, 58, LIGHT, XB)
    c.text(330, 660, amount, 150 if len(amount) <= 4 else 110, LIGHT)
    if bal:
        c.rect(560, 150, 960, 290, LIGHT, r=30); c.text(760, 220, bal, 70, RED)
    return c.done()


def coffee(S=700, price="$5", fee=None):
    """One takeaway coffee cup with a price tag; optional red fee chip."""
    c = C(S)
    c.d.polygon(c.p(300, 300, 700, 300, 650, 900, 350, 900), fill=LIGHT, outline=INK, width=c.w(12))
    c.rect(270, 230, 730, 310, BROWN, r=20)
    c.rect(330, 500, 670, 680, KRAFT, r=10, ow=10, shadow=False)
    c.text(500, 590, price, 110, INK)
    if fee:
        c.rect(560, 70, 960, 220, RED, r=30); c.text(760, 145, fee, 90, LIGHT)
    return c.done()


ART.update({"gift_card": gift_card, "coffee": coffee})
