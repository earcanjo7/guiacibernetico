import math
import os
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter


OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
LOGO_PATH = os.path.join(OUT, "logo_rgba.png")
HERO_PATH = os.path.join(OUT, "arte_slide1_base.png")
SLIDE4_VER2_ART_PATH = os.path.join(OUT, "arte_slide4_ver2_base.png")

NAVY_TOP = (8, 14, 26)
NAVY_BOTTOM = (2, 4, 10)
PANEL_BG = (5, 32, 50, 235)
PANEL_BORDER = (24, 110, 150)
CYAN = (54, 197, 255)
CYAN_BRIGHT = (130, 230, 255)
WHITE = (243, 248, 255)
LIGHT = (204, 217, 232)
AMBER = (255, 209, 26)
AMBER_SOFT = (224, 165, 60)
RED_ALERT = (255, 105, 90)
DARK_INK = (0, 18, 31)


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def make_background(seed=0, glow_pos=None, glow_color=CYAN, glow_strength=1.0):
    img = Image.new("RGB", (W, H), NAVY_TOP)
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        r = int(NAVY_TOP[0] + (NAVY_BOTTOM[0] - NAVY_TOP[0]) * t)
        g = int(NAVY_TOP[1] + (NAVY_BOTTOM[1] - NAVY_TOP[1]) * t)
        b = int(NAVY_TOP[2] + (NAVY_BOTTOM[2] - NAVY_TOP[2]) * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    rnd = random.Random(seed)

    for _ in range(24):
        x = rnd.randint(0, W)
        y = rnd.randint(0, H)
        pts = [(x, y)]
        horiz = rnd.random() < 0.5
        for _s in range(rnd.randint(2, 5)):
            if horiz:
                x += rnd.choice([-1, 1]) * rnd.randint(70, 230)
            else:
                y += rnd.choice([-1, 1]) * rnd.randint(70, 230)
            pts.append((x, y))
            horiz = not horiz
        od.line(pts, fill=(60, 150, 190, rnd.randint(15, 42)), width=1)
        ex, ey = pts[-1]
        od.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(120, 220, 255, 70))

    for _ in range(42):
        x = rnd.randint(0, W)
        y = rnd.randint(0, H)
        r = rnd.choice([1, 1, 2])
        od.ellipse([x - r, y - r, x + r, y + r], fill=(120, 220, 255, rnd.randint(18, 58)))

    img = Image.alpha_composite(img.convert("RGBA"), overlay)

    if glow_pos:
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gx, gy = glow_pos
        for rad, alpha in [(460, 10), (320, 18), (190, 28)]:
            gd.ellipse(
                [gx - rad, gy - rad, gx + rad, gy + rad],
                fill=(*glow_color, int(alpha * glow_strength)),
            )
        img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(70)))

    vign = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vign)
    vd.rectangle([0, 0, W, H], fill=(0, 3, 9, 70))
    vd.rectangle([55, 55, W - 55, H - 55], fill=(0, 0, 0, 0))
    img = Image.alpha_composite(img, vign.filter(ImageFilter.GaussianBlur(90)))
    return img.convert("RGBA")


def wrap_text(draw, text, fnt, max_width):
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        bbox = draw.textbbox((0, 0), trial, font=fnt)
        if bbox[2] - bbox[0] <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_paragraph(draw, xy, text, fnt, fill, max_width, spacing=12, align="left"):
    x, y = xy
    for line in wrap_text(draw, text, fnt, max_width):
        bbox = draw.textbbox((0, 0), line, font=fnt)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        tx = x + (max_width - tw) / 2 if align == "center" else x
        draw.text((tx, y), line, font=fnt, fill=fill)
        y += th + spacing
    return y


def draw_title(draw, y, lines, center_x=W / 2, gap=14):
    for text, fill, fnt in lines:
        bbox = draw.textbbox((0, 0), text, font=fnt)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        draw.text((center_x - tw / 2, y), text, font=fnt, fill=fill)
        y += th + gap
    return y


def draw_panel(draw, box, fill=PANEL_BG, border=PANEL_BORDER, radius=20, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=border, width=width)


def draw_pill(draw, box, text, fnt, fill=PANEL_BG, border=PANEL_BORDER, text_fill=CYAN_BRIGHT):
    draw.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fill, outline=border, width=2)
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(
        (box[0] + (box[2] - box[0] - tw) / 2, box[1] + (box[3] - box[1] - th) / 2 - bbox[1]),
        text,
        font=fnt,
        fill=text_fill,
    )


def paste_logo(img, cx, cy, size):
    logo = Image.open(LOGO_PATH).convert("RGBA")
    ratio = size / logo.height
    logo = logo.resize((round(logo.width * ratio), size), Image.LANCZOS)
    img.paste(logo, (int(cx - logo.width / 2), int(cy - logo.height / 2)), logo)
    return logo.width


def draw_brand_header(img):
    draw = ImageDraw.Draw(img, "RGBA")
    logo_size = 74
    logo_w = paste_logo(img, 100 + logo_size / 2, 58 + logo_size / 2, logo_size)
    tx = 100 + logo_w + 24
    f1 = font(42, True)
    f2 = font(23)
    draw.text((tx, 58), "GUIA", font=f1, fill=CYAN)
    x2 = tx + draw.textbbox((0, 0), "GUIA ", font=f1)[2]
    draw.text((x2, 58), "CIBERNÉTICO", font=f1, fill=WHITE)
    draw.text((tx, 110), "Segurança digital em linguagem simples", font=f2, fill=LIGHT)


def draw_footer(img, page_label, cta_text=None):
    draw = ImageDraw.Draw(img, "RGBA")
    y = H - 78
    logo_size = 44
    logo_w = paste_logo(img, 74 + logo_size / 2, y + 16, logo_size)
    draw.text((74 + logo_w + 14, y), "@guiacibernetico", font=font(28, True), fill=CYAN)
    page_font = font(24)
    bbox = draw.textbbox((0, 0), page_label, font=page_font)
    draw.text(((W - (bbox[2] - bbox[0])) / 2, y + 3), page_label, font=page_font, fill=LIGHT)
    if cta_text:
        fnt = font(23, True)
        bbox = draw.textbbox((0, 0), cta_text, font=fnt)
        tw = bbox[2] - bbox[0]
        pad = 22
        box = (W - 74 - tw - 2 * pad, y - 12, W - 74, y + 38)
        draw.rounded_rectangle(box, radius=25, fill=CYAN)
        draw.text((box[0] + pad, y - 4), cta_text, font=fnt, fill=DARK_INK)


def draw_page_tag(draw, label):
    fnt = font(24)
    bbox = draw.textbbox((0, 0), label, font=fnt)
    draw.text((W - 74 - (bbox[2] - bbox[0]), 66), label, font=fnt, fill=LIGHT)


def phone_icon(draw, cx, cy, w=260, alert=True):
    h = w * 1.72
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=36, fill=(6, 30, 46, 235), outline=(70, 150, 180), width=4)
    sx0, sy0, sx1, sy1 = x0 + 16, y0 + 48, x1 - 16, y1 - 42
    draw.rounded_rectangle([sx0, sy0, sx1, sy1], radius=16, fill=(3, 10, 20, 255))
    if alert:
        draw.rounded_rectangle([sx0 + 16, sy0 + 34, sx1 - 16, sy0 + 142], radius=18, fill=(70, 35, 18, 235), outline=AMBER, width=3)
        tx, ty = sx0 + 64, sy0 + 88
        draw.polygon([(tx, ty - 30), (tx - 28, ty + 22), (tx + 28, ty + 22)], outline=AMBER, width=4)
        draw.line([(tx, ty - 6), (tx, ty + 9)], fill=AMBER, width=4)
        draw.ellipse([tx - 3, ty + 16, tx + 3, ty + 22], fill=AMBER)
    for i, frac in enumerate([0.76, 0.58, 0.68, 0.45]):
        yy = sy0 + 205 + i * 42
        draw.line([sx0 + 24, yy, sx0 + 24 + (sx1 - sx0 - 48) * frac, yy], fill=(65, 135, 170, 160), width=9)
    draw.rounded_rectangle([cx - 42, y1 - 20, cx + 42, y1 - 12], radius=4, fill=(70, 150, 180))


def hook_icon(draw, cx, cy, size=180, color=AMBER):
    sw = max(7, size // 25)
    draw.arc([cx - size * 0.34, cy - size * 0.18, cx + size * 0.38, cy + size * 0.62], 295, 105, fill=color, width=sw)
    draw.line([(cx, cy - size * 0.52), (cx, cy - size * 0.06)], fill=color, width=sw)
    draw.line([(cx, cy - size * 0.52), (cx - size * 0.26, cy - size * 0.72)], fill=color, width=sw)
    draw.polygon([(cx + size * 0.28, cy + size * 0.08), (cx + size * 0.48, cy + size * 0.18), (cx + size * 0.26, cy + size * 0.26)], fill=color)


def shield_icon(draw, cx, cy, size, check=True):
    w = size
    h = size * 1.15
    x0, y0 = cx - w / 2, cy - h / 2
    pts = [(x0, y0 + h * 0.12), (cx, y0), (x0 + w, y0 + h * 0.12), (x0 + w, y0 + h * 0.55), (cx, y0 + h), (x0, y0 + h * 0.55)]
    draw.polygon(pts, fill=(6, 40, 58, 230), outline=CYAN)
    if check:
        cs = size * 0.28
        draw.line([(cx - cs, cy), (cx - cs * 0.2, cy + cs * 0.8), (cx + cs, cy - cs * 0.7)], fill=CYAN_BRIGHT, width=max(5, size // 18))


def slide1():
    hero = Image.open(HERO_PATH).convert("RGB")
    hero_ratio = hero.width / hero.height
    target_ratio = W / H
    if hero_ratio > target_ratio:
        nh = H
        nw = round(H * hero_ratio)
    else:
        nw = W
        nh = round(W / hero_ratio)
    hero = hero.resize((nw, nh), Image.LANCZOS)
    x = (nw - W) // 2
    y = max(0, (nh - H) // 2)
    img = hero.crop((x, y, x + W, y + H)).convert("RGBA")

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rectangle([0, 0, W, 430], fill=(0, 8, 18, 170))
    od.rectangle([0, 860, W, H], fill=(0, 5, 13, 205))
    od.rectangle([0, 0, W, H], fill=(0, 0, 0, 45))
    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img, "RGBA")

    draw_brand_header(img)
    draw_pill(draw, (120, 206, 960, 258), "O GOLPE ANTIGO QUE AINDA PEGA TODO MUNDO", font(22, True))
    draw_title(draw, 318, [
        ("PHISHING:", WHITE, font(58, True)),
        ("você morde", AMBER, font(57, True)),
        ("a isca?", CYAN_BRIGHT, font(57, True)),
    ], center_x=330, gap=8)
    draw_panel(draw, (84, 930, 996, 1100), fill=(3, 12, 28, 218), border=(20, 100, 130), radius=20)
    draw_paragraph(
        draw,
        (130, 962),
        "Arraste e veja como o criminoso fisga senha, Pix e contas usando mensagens que parecem reais.",
        font(31, True),
        WHITE,
        820,
        spacing=9,
        align="center",
    )
    draw_footer(img, "1/5", cta_text="arraste →")
    img.convert("RGB").save(os.path.join(OUT, "slide1.png"), quality=95)


def slide2():
    img = make_background(22, glow_pos=(540, 390), glow_color=AMBER_SOFT, glow_strength=0.8)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_page_tag(draw, "2/5")
    phone_icon(draw, 540, 438, 285)
    hook_icon(draw, 810, 402, 150)
    draw.line([(770, 305), (670, 350), (610, 390)], fill=(255, 209, 26, 170), width=4)

    draw_title(draw, 740, [
        ("Como a isca chega?", WHITE, font(50, True)),
        ("Por qualquer canal.", CYAN_BRIGHT, font(50, True)),
    ])
    draw_panel(draw, (92, 890, 988, 1110), fill=(3, 12, 28, 215), border=(20, 100, 130), radius=20)
    items = ["E-mail falso", "SMS ou WhatsApp", "QR code", "ligação", "anúncio", "conta invadida"]
    fnt = font(28, True)
    for i, item in enumerate(items):
        col = i % 2
        row = i // 2
        x0 = 130 + col * 420
        yy = 928 + row * 56
        draw.text((x0, yy), "+ " + item, font=fnt, fill=CYAN_BRIGHT if i % 2 == 0 else WHITE)
    draw_paragraph(draw, (115, 1148), "A aparência muda. A pressão para clicar e agir rápido continua igual.", font(28, True), LIGHT, 850, align="center")
    draw_footer(img, "2/5")
    img.convert("RGB").save(os.path.join(OUT, "slide2.png"), quality=95)


def slide2_ver2():
    img = make_background(222, glow_pos=(750, 540), glow_color=CYAN, glow_strength=1.0)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_page_tag(draw, "2/5")

    hero = Image.open(HERO_PATH).convert("RGBA")
    # Crop the right side of the generated hero art, keeping the same model and phone.
    crop = hero.crop((360, 250, hero.width, 1420))
    crop_h = 1040
    crop_w = round(crop.width * (crop_h / crop.height))
    crop = crop.resize((crop_w, crop_h), Image.LANCZOS)
    crop = crop.filter(ImageFilter.UnsharpMask(radius=1.2, percent=115, threshold=3))

    mask = Image.new("L", crop.size, 255)
    md = ImageDraw.Draw(mask)
    for x in range(170):
        alpha = int(255 * (x / 170))
        md.line([(x, 0), (x, crop.height)], fill=alpha)
    for y in range(150):
        alpha = int(255 * (y / 150))
        md.line([(0, y), (crop.width, y)], fill=min(alpha, 255))

    img.paste(crop, (W - crop_w + 40, 180), mask)

    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    sd.rectangle([0, 0, 620, H], fill=(0, 6, 16, 175))
    sd.rectangle([0, 880, W, H], fill=(0, 5, 13, 95))
    img = Image.alpha_composite(img, shade)
    draw = ImageDraw.Draw(img, "RGBA")

    draw_pill(draw, (86, 124, 626, 176), "A ISCA MUDOU DE LUGAR", font(21, True))
    draw_title(draw, 245, [
        ("Hoje o golpe", WHITE, font(52, True)),
        ("chega no bolso.", CYAN_BRIGHT, font(52, True)),
    ], center_x=340, gap=10)

    draw_panel(draw, (82, 438, 646, 744), fill=(3, 12, 28, 222), border=(20, 100, 130), radius=20)
    fnt = font(28, True)
    items = ["E-mail falso", "SMS", "WhatsApp", "QR code", "ligação", "anúncio"]
    for i, item in enumerate(items):
        yy = 476 + i * 42
        draw.text((124, yy), "+", font=fnt, fill=AMBER if i < 2 else CYAN_BRIGHT)
        draw.text((164, yy), item, font=fnt, fill=WHITE)

    draw_panel(draw, (82, 810, 706, 1026), fill=(3, 12, 28, 230), border=(150, 90, 45), radius=20)
    draw_paragraph(
        draw,
        (122, 850),
        "Se a mensagem pede pressa, senha, código ou Pix, não responda pelo impulso.",
        font(31, True),
        WHITE,
        545,
        spacing=10,
        align="center",
    )
    draw_pill(draw, (128, 1070, 660, 1124), "PARE, OBSERVE E CONFIRME", font(22, True), fill=(6, 40, 58, 235), border=CYAN, text_fill=CYAN_BRIGHT)
    draw_footer(img, "2/5")
    img.convert("RGB").save(os.path.join(OUT, "slide2-ver2.png"), quality=95)


def slide3():
    img = make_background(33, glow_pos=(540, 520), glow_strength=1.05)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_page_tag(draw, "3/5")
    draw_title(draw, 120, [
        ("Por que ainda", WHITE, font(52, True)),
        ("faz vítimas?", AMBER, font(58, True)),
    ])

    cx, cy = 540, 510
    for r, alpha in [(270, 35), (205, 48), (140, 70)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(54, 197, 255, alpha), width=3)
    draw.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=(6, 40, 58, 230), outline=CYAN, width=4)
    draw.text((cx - 29, cy - 53), "!", font=font(92, True), fill=AMBER)

    points = [
        (240, 380, "MEDO"),
        (830, 378, "PRESSA"),
        (258, 660, "CONFIANÇA"),
        (805, 660, "ROTINA"),
    ]
    for x, y, label in points:
        draw.line([(cx, cy), (x, y)], fill=(90, 190, 230, 130), width=2)
        draw_panel(draw, (x - 120, y - 42, x + 120, y + 42), fill=(5, 32, 50, 225), border=(24, 110, 150), radius=18)
        bbox = draw.textbbox((0, 0), label, font=font(25, True))
        draw.text((x - (bbox[2] - bbox[0]) / 2, y - 16), label, font=font(25, True), fill=CYAN_BRIGHT)

    draw_panel(draw, (92, 830, 988, 1080), fill=(3, 12, 28, 218), border=(20, 100, 130), radius=20)
    draw_paragraph(
        draw,
        (125, 872),
        "Phishing não depende de falta de inteligência. Ele ataca momentos de cansaço, urgência e confiança em marcas ou pessoas conhecidas.",
        font(31, True),
        WHITE,
        830,
        spacing=12,
        align="center",
    )
    draw_footer(img, "3/5")
    img.convert("RGB").save(os.path.join(OUT, "slide3.png"), quality=95)


def slide3_ver2():
    img = make_background(333, glow_pos=(540, 560), glow_color=AMBER_SOFT, glow_strength=1.05)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_page_tag(draw, "3/5")

    draw_title(draw, 92, [
        ("Por que ainda", WHITE, font(52, True)),
        ("faz vítimas?", AMBER, font(62, True)),
    ], gap=8)
    draw_pill(draw, (190, 246, 890, 300), "O GOLPE ATACA ANTES DA RAZÃO", font(22, True), fill=(45, 24, 12, 230), border=AMBER, text_fill=AMBER)

    cx, cy = 540, 584
    pulse = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pulse)
    for r, alpha, color in [
        (330, 18, CYAN),
        (260, 32, AMBER),
        (190, 42, CYAN),
        (124, 60, AMBER),
    ]:
        pd.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(*color, alpha), width=6)
    img = Image.alpha_composite(img, pulse.filter(ImageFilter.GaussianBlur(1.2)))
    draw = ImageDraw.Draw(img, "RGBA")

    # Central alert/brain target.
    draw.ellipse([cx - 116, cy - 116, cx + 116, cy + 116], fill=(4, 18, 30, 242), outline=CYAN, width=4)
    for i in range(8):
        ang = math.radians(i * 45 + 18)
        x0 = cx + math.cos(ang) * 42
        y0 = cy + math.sin(ang) * 42
        x1 = cx + math.cos(ang) * 92
        y1 = cy + math.sin(ang) * 92
        draw.line([(x0, y0), (x1, y1)], fill=(54, 197, 255, 130), width=3)
    draw.text((cx - 32, cy - 72), "!", font=font(126, True), fill=AMBER)

    hooks = [
        (230, 430, "MEDO", "sua conta\nserá bloqueada", AMBER),
        (850, 430, "PRESSA", "resolva\nagora", CYAN_BRIGHT),
        (224, 750, "CONFIANÇA", "parece vir de\nalguém real", CYAN_BRIGHT),
        (856, 750, "ROTINA", "entrega, Pix,\nbanco, boleto", AMBER),
    ]
    for x, y, tag, desc, color in hooks:
        draw.line([(cx, cy), (x, y)], fill=(*color, 115), width=3)
        draw.ellipse([x - 7, y - 7, x + 7, y + 7], fill=color)
        draw_panel(draw, (x - 156, y - 70, x + 156, y + 90), fill=(3, 12, 28, 224), border=color, radius=18)
        bbox = draw.textbbox((0, 0), tag, font=font(24, True))
        draw.text((x - (bbox[2] - bbox[0]) / 2, y - 48), tag, font=font(24, True), fill=color)
        lines = desc.split("\n")
        yy = y - 10
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font(22, True))
            draw.text((x - (bbox[2] - bbox[0]) / 2, yy), line, font=font(22, True), fill=WHITE)
            yy += 30

    draw_panel(draw, (86, 992, 994, 1126), fill=(3, 12, 28, 226), border=(20, 100, 130), radius=20)
    draw_paragraph(
        draw,
        (126, 1026),
        "A vítima não cai por burrice. O golpe mistura emoção, contexto real e urgência no momento certo.",
        font(27, True),
        WHITE,
        828,
        spacing=8,
        align="center",
    )

    draw_footer(img, "3/5")
    img.convert("RGB").save(os.path.join(OUT, "slide3-ver2.png"), quality=95)


def slide4():
    img = make_background(44, glow_pos=(540, 460), glow_color=AMBER_SOFT, glow_strength=0.85)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_page_tag(draw, "4/5")
    draw_title(draw, 125, [
        ("Sinais de alerta", WHITE, font(54, True)),
        ("antes do clique", CYAN_BRIGHT, font(50, True)),
    ])

    cards = [
        ("URGENTE", "Sua conta será bloqueada"),
        ("SENHA", "Pedem código ou token"),
        ("LINK", "Endereço estranho ou encurtado"),
        ("PAGAMENTO", "Pix ou boleto fora do padrão"),
        ("APP", "Mandam instalar suporte remoto"),
    ]
    y = 330
    for i, (tag, desc) in enumerate(cards):
        x0, x1 = 110, 970
        draw_panel(draw, (x0, y, x1, y + 118), fill=(3, 12, 28, 214), border=(150, 90, 45) if i < 2 else (20, 100, 130), radius=18)
        draw.ellipse([x0 + 30, y + 34, x0 + 80, y + 84], fill=AMBER if i < 2 else CYAN, outline=WHITE, width=2)
        draw.text((x0 + 47, y + 35), "!", font=font(38, True), fill=DARK_INK)
        draw.text((x0 + 105, y + 25), tag, font=font(25, True), fill=AMBER if i < 2 else CYAN_BRIGHT)
        draw.text((x0 + 105, y + 66), desc, font=font(30, True), fill=WHITE)
        y += 138

    draw_footer(img, "4/5")
    img.convert("RGB").save(os.path.join(OUT, "slide4.png"), quality=95)


def slide4_ver2():
    art = Image.open(SLIDE4_VER2_ART_PATH).convert("RGB")
    art_ratio = art.width / art.height
    target_ratio = W / H
    if art_ratio > target_ratio:
        nh = H
        nw = round(H * art_ratio)
    else:
        nw = W
        nh = round(W / art_ratio)
    art = art.resize((nw, nh), Image.LANCZOS)
    crop_x = max(0, nw - W)
    crop_y = max(0, (nh - H) // 2)
    img = art.crop((crop_x, crop_y, crop_x + W, crop_y + H)).convert("RGBA")

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rectangle([0, 0, 660, H], fill=(0, 5, 14, 205))
    od.rectangle([0, 0, W, H], fill=(0, 0, 0, 35))
    od.rectangle([640, 0, W, H], fill=(0, 0, 0, 18))
    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img, "RGBA")

    draw_page_tag(draw, "4/5")
    draw_title(draw, 116, [
        ("Sinais de alerta", WHITE, font(50, True)),
        ("antes do clique", CYAN_BRIGHT, font(46, True)),
    ], center_x=350, gap=8)

    cards = [
        ("URGENTE", "Sua conta será bloqueada"),
        ("SENHA", "Pedem código ou token"),
        ("LINK", "Endereço estranho ou encurtado"),
        ("PAGAMENTO", "Pix ou boleto fora do padrão"),
        ("APP", "Mandam instalar suporte remoto"),
    ]
    y = 308
    for i, (tag, desc) in enumerate(cards):
        x0, x1 = 72, 650
        border = (150, 90, 45) if i < 2 else (20, 100, 130)
        draw_panel(draw, (x0, y, x1, y + 112), fill=(3, 12, 28, 224), border=border, radius=18)
        draw.ellipse([x0 + 26, y + 34, x0 + 74, y + 82], fill=AMBER if i < 2 else CYAN, outline=WHITE, width=2)
        draw.text((x0 + 43, y + 34), "!", font=font(35, True), fill=DARK_INK)
        draw.text((x0 + 96, y + 23), tag, font=font(23, True), fill=AMBER if i < 2 else CYAN_BRIGHT)
        draw_paragraph(draw, (x0 + 96, y + 60), desc, font(26, True), WHITE, 500, spacing=5)
        y += 130

    draw_footer(img, "4/5")
    img.convert("RGB").save(os.path.join(OUT, "slide4-ver2.png"), quality=95)


def slide5():
    img = make_background(55, glow_pos=(540, 450), glow_strength=1.0)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_page_tag(draw, "5/5")
    shield_icon(draw, 540, 300, 230)
    draw_title(draw, 470, [
        ("A defesa é simples:", WHITE, font(52, True)),
        ("PARE. OBSERVE.", CYAN_BRIGHT, font(52, True)),
        ("CONFIRME.", AMBER, font(58, True)),
    ], gap=9)

    steps = [
        ("1", "Não clique no link da mensagem."),
        ("2", "Abra o app ou site oficial por conta própria."),
        ("3", "Nunca informe senha, token ou código."),
        ("4", "Caiu? troque senhas, avise o banco e registre provas."),
    ]
    y = 780
    for num, text in steps:
        draw.ellipse([110, y, 168, y + 58], fill=CYAN if num != "4" else AMBER)
        bbox = draw.textbbox((0, 0), num, font=font(28, True))
        draw.text((139 - (bbox[2] - bbox[0]) / 2, y + 10), num, font=font(28, True), fill=DARK_INK)
        draw_paragraph(draw, (190, y + 4), text, font(29, True), WHITE, 780, spacing=6)
        y += 95

    draw_pill(draw, (158, 1142, 922, 1200), "SALVE E ENVIE PARA QUEM PRECISA VER ISSO", font(23, True), fill=(6, 40, 58, 235), border=CYAN, text_fill=CYAN_BRIGHT)
    draw_footer(img, "5/5")
    img.convert("RGB").save(os.path.join(OUT, "slide5.png"), quality=95)


def slide5_ver2():
    img = make_background(555, glow_pos=(540, 520), glow_color=CYAN, glow_strength=1.1)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_page_tag(draw, "5/5")

    draw_title(draw, 94, [
        ("A defesa", WHITE, font(54, True)),
        ("começa antes", CYAN_BRIGHT, font(54, True)),
        ("do clique.", AMBER, font(62, True)),
    ], gap=6)

    cx, cy = 540, 484
    pulse = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pulse)
    for r, alpha, color in [
        (300, 16, CYAN),
        (230, 28, CYAN),
        (164, 44, AMBER),
        (112, 64, CYAN),
    ]:
        pd.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(*color, alpha), width=6)
    img = Image.alpha_composite(img, pulse.filter(ImageFilter.GaussianBlur(1)))
    draw = ImageDraw.Draw(img, "RGBA")

    shield_icon(draw, cx, cy, 205)
    draw.text((cx - 95, cy + 124), "PARE", font=font(38, True), fill=AMBER)
    draw.text((cx - 150, cy + 172), "OBSERVE", font=font(38, True), fill=CYAN_BRIGHT)
    draw.text((cx - 150, cy + 220), "CONFIRME", font=font(38, True), fill=WHITE)

    steps = [
        ("1", "Não clique no link da mensagem.", CYAN_BRIGHT),
        ("2", "Abra o app ou site oficial por conta própria.", CYAN_BRIGHT),
        ("3", "Nunca informe senha, token ou código.", CYAN_BRIGHT),
        ("4", "Caiu? troque senhas, avise o banco e registre provas.", AMBER),
    ]
    y = 812
    for num, text, color in steps:
        draw_panel(draw, (86, y, 994, y + 76), fill=(3, 12, 28, 222), border=color, radius=18)
        draw.ellipse([116, y + 14, 164, y + 62], fill=color, outline=WHITE, width=2)
        bbox = draw.textbbox((0, 0), num, font=font(25, True))
        draw.text((140 - (bbox[2] - bbox[0]) / 2, y + 22), num, font=font(25, True), fill=DARK_INK)
        draw_paragraph(draw, (186, y + 18), text, font(26, True), WHITE, 760, spacing=4)
        y += 90

    draw_pill(
        draw,
        (154, 1180, 926, 1238),
        "SALVE E ENVIE PARA QUEM PRECISA VER ISSO",
        font(23, True),
        fill=(6, 40, 58, 235),
        border=CYAN,
        text_fill=CYAN_BRIGHT,
    )
    draw_footer(img, "5/5")
    img.convert("RGB").save(os.path.join(OUT, "slide5-ver2.png"), quality=95)


def main():
    for fn in [slide1, slide2, slide3, slide4, slide5]:
        fn()
    slide2_ver2()
    slide3_ver2()
    slide4_ver2()
    slide5_ver2()
    print("Slides gerados: slide1.png a slide5.png")


if __name__ == "__main__":
    main()
