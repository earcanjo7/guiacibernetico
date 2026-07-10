import os
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(OUT, "logo_rgba.png")

W, H = 1408, 1760
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
N_SLIDES = 8

NAVY_TOP = (8, 18, 40)
NAVY_BOTTOM = (2, 6, 16)
CYAN = (54, 197, 255)
CYAN_BRIGHT = (122, 229, 255)
WHITE = (246, 250, 255)
LIGHT = (202, 214, 230)
MUTED = (154, 166, 184)
AMBER = (255, 209, 26)
RED = (225, 34, 44)
DARK = (2, 12, 28)
PANEL = (4, 20, 40, 218)
BORDER = (45, 190, 235)

_logo_cache = {}


def font(size, bold=False):
    return ImageFont.truetype(FONT_DIR + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)


def logo(height):
    if height not in _logo_cache:
        img = Image.open(LOGO).convert("RGBA")
        ratio = height / img.height
        _logo_cache[height] = img.resize((round(img.width * ratio), height), Image.LANCZOS)
    return _logo_cache[height]


def paste_logo(img, x, y, height):
    mark = logo(height)
    img.paste(mark, (int(x), int(y)), mark)
    return mark.width


def bg(seed=0, glow=(704, 820), glow_color=CYAN):
    base = Image.new("RGB", (W, H), NAVY_TOP)
    d = ImageDraw.Draw(base)
    for y in range(H):
        t = y / H
        col = tuple(int(NAVY_TOP[i] + (NAVY_BOTTOM[i] - NAVY_TOP[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=col)

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    rnd = random.Random(seed)
    for _ in range(34):
        x = rnd.randint(-80, W + 80)
        y = rnd.randint(-80, H + 80)
        pts = [(x, y)]
        horiz = rnd.random() < 0.5
        for _ in range(rnd.randint(2, 5)):
            if horiz:
                x += rnd.choice([-1, 1]) * rnd.randint(80, 280)
            else:
                y += rnd.choice([-1, 1]) * rnd.randint(80, 280)
            pts.append((x, y))
            horiz = not horiz
        od.line(pts, fill=(75, 175, 220, rnd.randint(20, 48)), width=1)
    for _ in range(150):
        x, y = rnd.randint(0, W), rnd.randint(0, H)
        r = rnd.choice([1, 2, 2, 3])
        od.ellipse([x - r, y - r, x + r, y + r], fill=(74, 210, 255, rnd.randint(26, 82)))

    # dotted fields, similar to the Meta IA version but less dominant
    for ox, oy in [(1080, 42), (20, 950)]:
        for i in range(10):
            for j in range(7):
                x, y = ox + i * 46, oy + j * 46
                od.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(54, 197, 255, 80))

    gd = ImageDraw.Draw(overlay)
    gx, gy = glow
    for rad, alpha in [(600, 12), (410, 20), (250, 28)]:
        gd.ellipse([gx - rad, gy - rad, gx + rad, gy + rad], fill=(*glow_color, alpha))
    overlay = overlay.filter(ImageFilter.GaussianBlur(42))
    return Image.alpha_composite(base.convert("RGBA"), overlay).convert("RGB")


def draw_text(draw, xy, text, size, fill=WHITE, bold=False):
    draw.text(xy, text, font=font(size, bold), fill=fill)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textbbox((0, 0), trial, font=fnt)[2] <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def paragraph(draw, x, y, text, size, max_width, fill=WHITE, bold=False, spacing=10, align="left"):
    fnt = font(size, bold)
    line_h = draw.textbbox((0, 0), "Ag", font=fnt)[3] + 8
    for line in wrap(draw, text, fnt, max_width):
        w = draw.textbbox((0, 0), line, font=fnt)[2]
        lx = x if align == "left" else x + (max_width - w) / 2
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += line_h + spacing
    return y


def center_title(draw, y, parts, size=74, max_width=1180, gap=12):
    fnt = font(size, True)
    for text, color in parts:
        for line in wrap(draw, text, fnt, max_width):
            box = draw.textbbox((0, 0), line, font=fnt)
            draw.text(((W - (box[2] - box[0])) / 2, y), line, font=fnt, fill=color)
            y += (box[3] - box[1]) + gap
    return y


def header(img):
    d = ImageDraw.Draw(img, "RGBA")
    logo_w = paste_logo(img, 74, 58, 122)
    x = 74 + logo_w + 28
    draw_text(d, (x, 54), "GUIA", 56, WHITE, True)
    draw_text(d, (x, 116), "CIBERNÉTICO", 56, CYAN, True)
    draw_text(d, (x, 188), "Segurança digital em linguagem simples", 26, LIGHT)


def footer(img, page, cta=None):
    d = ImageDraw.Draw(img, "RGBA")
    y = H - 100
    logo_w = paste_logo(img, 74, y - 24, 70)
    draw_text(d, (74 + logo_w + 18, y - 6), "@guiacibernetico", 31, CYAN, True)
    label = f"{page}/{N_SLIDES}"
    fnt = font(31, True)
    tw = d.textbbox((0, 0), label, font=fnt)[2]
    d.text(((W - tw) / 2, y - 8), label, font=fnt, fill=WHITE)
    if cta:
        fnt_cta = font(31, True)
        tw = d.textbbox((0, 0), cta, font=fnt_cta)[2]
        box = (W - 74 - tw - 64, y - 34, W - 74, y + 34)
        d.rounded_rectangle(box, radius=30, fill=CYAN)
        d.text((box[0] + 32, y - 22), cta, font=fnt_cta, fill=DARK)


def panel(draw, box, fill=PANEL, outline=BORDER, radius=24, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def pill(draw, box, text, fill=(3, 25, 48, 230), outline=CYAN, text_fill=CYAN_BRIGHT, size=42):
    draw.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fill, outline=outline, width=3)
    fnt = font(size, True)
    bbox = draw.textbbox((0, 0), text, font=fnt)
    draw.text((box[0] + ((box[2] - box[0]) - (bbox[2] - bbox[0])) / 2,
               box[1] + ((box[3] - box[1]) - (bbox[3] - bbox[1])) / 2 - bbox[1]),
              text, font=fnt, fill=text_fill)


def barcode(draw, x0, y0, x1, y1, seed=5, alert=False):
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        bw = rnd.choice([4, 5, 7, 9, 12])
        col = RED if alert and rnd.random() < 0.18 else (15, 20, 28)
        draw.rectangle([x, y0, min(x + bw, x1), y1], fill=col)
        x += bw + rnd.choice([5, 7, 9, 12])


def boleto(draw, x, y, w, h, highlight=False, title="BANCO EXEMPLO"):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=28, fill=(248, 248, 246), outline=(235, 235, 235), width=2)
    draw_text(draw, (x + 58, y + 58), title, 46, (17, 45, 88), True)
    draw_text(draw, (x + w - 220, y + 56), "000-0", 48, (17, 45, 88), True)
    draw.line([x + 58, y + 134, x + w - 58, y + 134], fill=(150, 150, 150), width=2)
    draw_text(draw, (x + 58, y + 168), "Linha Digitável:", 25, (18, 20, 28), True)
    paragraph(draw, x + 58, y + 204, "00000.00000 01234.567890 12345.678901 2 91230000127490",
              27, w - 116, (18, 20, 28), True, spacing=2)
    draw.line([x + 58, y + 300, x + w - 58, y + 300], fill=(190, 190, 190), width=2)
    draw_text(draw, (x + 58, y + 330), "Beneficiário: SERVIÇOS XYZ LTDA", 29, (18, 20, 28), True)
    draw.line([x + 58, y + 390, x + w - 58, y + 390], fill=(190, 190, 190), width=2)
    draw_text(draw, (x + 58, y + 420), "Pagador: JOÃO DA SILVA • CPF: ***.123.456-**", 28, (18, 20, 28), True)
    draw.line([x + 58, y + 482, x + w - 58, y + 482], fill=(190, 190, 190), width=2)
    draw_text(draw, (x + 58, y + 514), "Vencimento:", 28, (18, 20, 28), True)
    draw_text(draw, (x + 58, y + 556), "12/08/2026", 34, (18, 20, 28), True)
    draw_text(draw, (x + w - 245, y + 514), "Valor:", 28, (18, 20, 28), True)
    draw_text(draw, (x + w - 315, y + 556), "R$ 1.274,90", 36, (18, 20, 28), True)
    by0, by1 = y + h - 196, y + h - 64
    barcode(draw, x + 76, by0, x + w - 76, by1, seed=11, alert=highlight)
    if highlight:
        draw.rounded_rectangle([x + 52, y + 188, x + w - 52, y + 260], radius=12, outline=RED, width=6)
        draw.rounded_rectangle([x + 52, by0 - 28, x + w - 52, by1 + 28], radius=12, outline=RED, width=7)
        pill(draw, (x + w - 310, by0 - 62, x + w - 82, by0 + 14), "ALTERADO",
             fill=(160, 15, 20, 255), outline=RED, text_fill=WHITE, size=35)


def boleto_resumo(draw, x, y, w, h):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=28, fill=(248, 248, 246), outline=(235, 235, 235), width=2)
    draw_text(draw, (x + 58, y + 54), "BANCO EXEMPLO", 46, (17, 45, 88), True)
    draw_text(draw, (x + w - 220, y + 52), "000-0", 48, (17, 45, 88), True)
    draw.line([x + 58, y + 126, x + w - 58, y + 126], fill=(150, 150, 150), width=2)
    draw_text(draw, (x + 58, y + 160), "Linha Digitável:", 26, (18, 20, 28), True)
    draw_text(draw, (x + 58, y + 202), "00000.00000 01234.567890 12345.678901 2", 28, (18, 20, 28), True)
    draw_text(draw, (x + 58, y + 244), "91230000127490", 28, (18, 20, 28), True)
    draw.rounded_rectangle([x + 52, y + 188, x + w - 52, y + 272], radius=12, outline=RED, width=6)
    draw.line([x + 58, y + 314, x + w - 58, y + 314], fill=(190, 190, 190), width=2)
    draw_text(draw, (x + 58, y + 352), "Beneficiário: SERVIÇOS XYZ LTDA", 31, (18, 20, 28), True)
    by0, by1 = y + 438, y + 562
    barcode(draw, x + 76, by0, x + w - 76, by1, seed=11, alert=True)
    draw.rounded_rectangle([x + 52, by0 - 28, x + w - 52, by1 + 28], radius=12, outline=RED, width=7)
    pill(draw, (x + w - 310, by0 - 62, x + w - 82, by0 + 14), "ALTERADO",
         fill=(160, 15, 20, 255), outline=RED, text_fill=WHITE, size=35)


def magnifier(draw, cx, cy, r=132):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(95, 210, 255, 62), outline=CYAN, width=14)
    draw.ellipse([cx - r + 30, cy - r + 30, cx + r - 30, cy + r - 30], outline=(160, 238, 255, 150), width=5)
    draw.line([cx + r * 0.68, cy + r * 0.68, cx + r * 1.55, cy + r * 1.55], fill=CYAN, width=24)


def alert_icon(draw, cx, cy, r=58):
    pts = [(cx, cy - r), (cx - r * 0.95, cy + r * 0.75), (cx + r * 0.95, cy + r * 0.75)]
    draw.polygon(pts, fill=(20, 45, 65), outline=AMBER)
    draw.line([cx, cy - r * 0.25, cx, cy + r * 0.25], fill=AMBER, width=16)
    draw.ellipse([cx - 8, cy + r * 0.45, cx + 8, cy + r * 0.62], fill=AMBER)
    draw.line(pts + [pts[0]], fill=AMBER, width=10)


def check_icon(draw, cx, cy, r=58):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=CYAN, width=12)
    draw.line([cx - 26, cy + 4, cx - 6, cy + 28, cx + 34, cy - 30], fill=CYAN, width=16)


def dot_bullet(draw, x, y, text, size=42, max_width=980, fill=WHITE):
    draw.ellipse([x, y + 18, x + 16, y + 34], fill=AMBER)
    return paragraph(draw, x + 40, y, text, size, max_width, fill, True, spacing=6)


def slide1():
    img = bg(1, glow=(700, 780))
    d = ImageDraw.Draw(img, "RGBA")
    header(img)
    pill(d, (350, 322, 1058, 392), "GOLPE DO BOLETO FALSO", size=40)
    boleto(d, 310, 465, 790, 820, highlight=True)
    magnifier(d, 710, 1220, 130)
    center_title(d, 1392, [("Golpe do boleto falso.", WHITE)], size=80, max_width=1240)
    center_title(d, 1488, [("Parece real. O dinheiro vai para outra pessoa.", CYAN)], size=45, max_width=1240)
    footer(img, 1, "arraste →")
    img.save(os.path.join(OUT, "slide1-ver2.png"))


def slide2():
    img = bg(2, glow=(700, 620))
    d = ImageDraw.Draw(img, "RGBA")
    header(img)
    center_title(d, 292, [("Golpe não é exceção.", WHITE), ("É rotina.", CYAN)], size=72, max_width=1180)
    paragraph(d, 250, 510, "Dados gerais ajudam a entender por que fraudes com boleto continuam acontecendo:",
              34, 908, LIGHT, True, align="center")
    stats = [
        ("70%", "dos brasileiros foram vítimas de golpe nos últimos 12 meses"),
        ("252", "tentativas de golpe, em média, por pessoa, por ano"),
        ("R$ 10,1 bi", "em fraudes bancárias digitais e golpes por cartões em 2024"),
    ]
    y = 650
    for num, desc in stats:
        panel(d, (220, y, 1188, y + 215), fill=(4, 22, 44, 230), radius=20, width=2)
        num_size = 56 if "R$" in num else 64
        draw_text(d, (260, y + 65), num, num_size, CYAN, True)
        desc_x = 640 if "R$" in num else 600
        desc_width = 470 if "R$" in num else 510
        desc_size = 32 if "R$" in num else 36
        paragraph(d, desc_x, y + 44, desc, desc_size, desc_width, WHITE, True, spacing=6)
        y += 245
    paragraph(d, 206, 1425, "Dados gerais sobre golpes/fraudes; não são exclusivos de boleto falso.",
              24, 996, LIGHT, False, align="center")
    paragraph(d, 206, 1480, "Fontes: GASA Brazil; InfoMoney/Estadão com dados FEBRABAN (11/03/2025).",
              23, 996, MUTED, False, align="center")
    footer(img, 2)
    img.save(os.path.join(OUT, "slide2-ver2.png"))


def fake_site(draw, x, y, w=310, h=230):
    panel(draw, (x, y, x + w, y + h), fill=(4, 30, 56, 230), radius=16, width=5)
    draw.rounded_rectangle([x, y, x + w, y + 44], radius=16, fill=(7, 55, 84, 235))
    for i, c in enumerate([RED, AMBER, (86, 205, 135)]):
        draw.ellipse([x + 22 + i * 28, y + 18, x + 34 + i * 28, y + 30], fill=c)
    draw_text(draw, (x + 28, y + 62), "banco-seguro2.com", 27, (255, 130, 125), True)
    draw.line([x + 28, y + 118, x + w - 28, y + 118], fill=CYAN, width=6)
    draw.line([x + 28, y + 152, x + w - 80, y + 152], fill=(90, 150, 180), width=6)
    draw.line([x + 28, y + 184, x + w - 130, y + 184], fill=(90, 150, 180), width=6)


def msg_icon(draw, x, y, w=300, h=210):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=48, fill=(4, 30, 56, 230), outline=CYAN, width=10)
    draw.polygon([(x + 62, y + h - 4), (x + 34, y + h + 74), (x + 118, y + h - 2)], fill=(4, 30, 56), outline=CYAN)
    for i in range(3):
        draw.ellipse([x + 80 + i * 65, y + 82, x + 110 + i * 65, y + 112], fill=CYAN)


def slide3():
    img = bg(3, glow=(700, 680))
    d = ImageDraw.Draw(img, "RGBA")
    header(img)
    center_title(d, 330, [("Como o boleto falso", WHITE), ("chega até você", CYAN)], size=70, max_width=1200)
    alert_icon(d, 704, 735, 92)
    fake_site(d, 130, 760)
    msg_icon(d, 965, 760)
    d.line([620, 820, 470, 1020], fill=CYAN, width=8)
    d.line([790, 820, 940, 1020], fill=CYAN, width=8)
    draw_text(d, (165, 1045), "Site clonado", 43, WHITE, True)
    draw_text(d, (980, 1045), "Link suspeito", 43, WHITE, True)
    y = 1220
    for item in [
        "Segunda via emitida em site clonado",
        "Link recebido por WhatsApp, SMS ou e-mail",
        "Anúncio falso em busca online",
    ]:
        y = dot_bullet(d, 260, y, item, 43, 940) + 34
    footer(img, 3)
    img.save(os.path.join(OUT, "slide3-ver2.png"))


def slide4():
    img = bg(4, glow=(700, 650), glow_color=(210, 50, 65))
    d = ImageDraw.Draw(img, "RGBA")
    header(img)
    center_title(d, 318, [("O boleto pode parecer", WHITE), ("100% normal.", AMBER)], size=72, max_width=1220)
    boleto_resumo(d, 240, 540, 928, 620)
    y = 1235
    for item in [
        "Linha digitável ou código de barras alterados",
        "Atendimento falso se passando por banco ou empresa",
        "Usa seus dados reais para parecer legítimo",
    ]:
        y = dot_bullet(d, 250, y, item, 37, 1000) + 18
    footer(img, 4)
    img.save(os.path.join(OUT, "slide4-ver2.png"))


def slide5():
    img = bg(5, glow=(700, 760), glow_color=AMBER)
    d = ImageDraw.Draw(img, "RGBA")
    header(img)
    center_title(d, 350, [("Sinais de alerta", WHITE)], size=74, max_width=1200)
    groups = [
        ("DADOS QUE NÃO BATEM", ["Beneficiário diferente no app do banco", "CNPJ, valor ou vencimento não batem"]),
        ("PRESSÃO PARA PAGAR", ['"Pague hoje", "última chance", "evite protesto"', "Desconto incomum"]),
        ("CANAL SUSPEITO", ["Link encurtado ou domínio parecido", "Boleto que você não pediu"]),
    ]
    y = 510
    for title, items in groups:
        panel(d, (180, y, 1228, y + 330), fill=(245, 248, 252, 242), outline=(235, 245, 252), radius=24, width=2)
        alert_icon(d, 260, y + 84, 38)
        draw_text(d, (325, y + 46), title, 44, (16, 160, 190), True)
        yy = y + 136
        for item in items:
            d.ellipse([330, yy + 20, 346, yy + 36], fill=AMBER)
            yy = paragraph(d, 370, yy, item, 32, 760, (0, 0, 0), True, spacing=2)
        y += 355
    footer(img, 5)
    img.save(os.path.join(OUT, "slide5-ver2.png"))


def slide6():
    img = bg(6, glow=(700, 760))
    d = ImageDraw.Draw(img, "RGBA")
    header(img)
    center_title(d, 385, [("Antes de pagar,", WHITE), ("confira.", CYAN)], size=72, max_width=1240)
    items = [
        "Gere o boleto só no site ou app oficial",
        "No app do banco, confira beneficiário, CNPJ, valor e vencimento",
        "Na dúvida, pare e confirme por canal oficial",
    ]
    y = 705
    for item in items:
        check_icon(d, 250, y + 60, 68)
        paragraph(d, 365, y + 5, item, 55, 850, WHITE, True, spacing=8)
        y += 280
    paragraph(d, 256, 1460, "DDA: área do banco para ver boletos registrados no seu CPF/CNPJ.",
              28, 896, LIGHT, False, align="center")
    footer(img, 6)
    img.save(os.path.join(OUT, "slide6-ver2.png"))


def bank_icon(draw, cx, cy, s=130):
    draw.polygon([(cx - s, cy - s * 0.45), (cx, cy - s * 1.05), (cx + s, cy - s * 0.45)],
                 outline=CYAN, fill=(3, 25, 48, 190))
    draw.rectangle([cx - s, cy - s * 0.45, cx + s, cy + s * 0.62], outline=CYAN, fill=(3, 25, 48, 190), width=8)
    for i in range(4):
        x = cx - s * 0.65 + i * s * 0.43
        draw.line([x, cy - s * 0.28, x, cy + s * 0.48], fill=CYAN, width=10)
    draw.line([cx - s * 1.12, cy + s * 0.72, cx + s * 1.12, cy + s * 0.72], fill=CYAN, width=10)


def slide7():
    img = bg(7, glow=(700, 740), glow_color=(210, 50, 65))
    d = ImageDraw.Draw(img, "RGBA")
    header(img)
    center_title(d, 360, [("Já pagou ou está", WHITE), ("com dúvida?", AMBER)], size=70, max_width=1200)
    items = [
        "Não apague nada. Tire prints",
        "Fale agora com seu banco",
        "Contate a empresa que deveria receber",
        "Registre boletim de ocorrência",
    ]
    y = 650
    for i, item in enumerate(items, 1):
        d.ellipse([185, y, 320, y + 135], outline=CYAN, width=11)
        fnt = font(68, True)
        num = str(i)
        tw = d.textbbox((0, 0), num, font=fnt)[2]
        d.text((252 - tw / 2, y + 22), num, font=fnt, fill=CYAN)
        paragraph(d, 370, y + 28, item, 49, 880, WHITE, True, spacing=6)
        y += 220
    paragraph(d, 270, 1430, "Guarde comprovante, boleto recebido e mensagens.",
              27, 868, LIGHT, False, align="center")
    bank_icon(d, 704, 1540, 74)
    footer(img, 7)
    img.save(os.path.join(OUT, "slide7-ver2.png"))


def slide8():
    img = bg(8, glow=(700, 720))
    d = ImageDraw.Draw(img, "RGBA")
    header(img)
    center_title(d, 405, [("Na dúvida, pare.", WHITE)], size=82, max_width=1220)
    panel(d, (170, 620, 1238, 1005), fill=(4, 20, 40, 228), radius=28, width=3)
    paragraph(d, 240, 685, "O app do banco mostra a verdade sobre quem vai receber.",
              48, 928, WHITE, True, spacing=8)
    paragraph(d, 240, 875, "Confira antes de pagar e ensine isso para sua família.",
              40, 928, CYAN, True, spacing=8)
    d.rounded_rectangle([170, 1050, 1238, 1238], radius=44, fill=CYAN)
    paragraph(d, 250, 1090, "SALVE ESTE POST E ENVIE PARA ALGUÉM DA SUA FAMÍLIA",
              48, 908, DARK, True, spacing=4, align="center")
    logo_w = paste_logo(img, 330, 1315, 92)
    draw_text(d, (330 + logo_w + 26, 1340), "Guia Cibernético - proteja quem você ama.", 38, WHITE, True)
    paragraph(d, 260, 1436, "Fontes: GASA Brazil; InfoMoney/Estadão/FEBRABAN; Canaltech; FEBRABAN DDA.",
              25, 888, LIGHT, False, align="center")
    footer(img, 8, "salve e compartilhe")
    img.save(os.path.join(OUT, "slide8-ver2.png"))


if __name__ == "__main__":
    for fn in [slide1, slide2, slide3, slide4, slide5, slide6, slide7, slide8]:
        fn()
    print("ver2 corrigido gerado")
