import sys
import os
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gc_common import *

OUT = os.path.dirname(os.path.abspath(__file__))


def new_canvas(seed, glow_pos=(540, 480), glow_color=CYAN, glow_strength=1.0):
    img = make_background(seed=seed, glow_pos=glow_pos, glow_color=glow_color, glow_strength=glow_strength)
    draw = ImageDraw.Draw(img, "RGBA")
    return img, draw


def content_title(draw, y, lines, size=48, max_width=900):
    fnt = font(size, bold=True)
    out_lines = []
    for text, color in lines:
        for l in wrap_text(draw, text, fnt, max_width):
            out_lines.append((l, color, fnt))
    return draw_title(draw, y, out_lines, line_gap=12)


def body_text(draw, y, text, size=30, color=LIGHT, max_width=880, x=100, spacing=10, align="left"):
    fnt = font(size)
    return draw_paragraph(draw, (x, y), text, fnt, color, max_width, spacing=spacing, align=align)


def numbered_circle(draw, cx, cy, r, number, fill=(6, 55, 78, 235), outline=CYAN, text_fill=CYAN_BRIGHT):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=4)
    fnt = font(int(r * 0.9), bold=True)
    s = str(number)
    bbox = draw.textbbox((0, 0), s, font=fnt)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((cx - tw / 2, cy - th / 2 - bbox[1]), s, font=fnt, fill=text_fill)


def triangle_warn_icon(draw, cx, cy, size, color=AMBER, fill=None):
    r = size
    pts = [(cx, cy - r), (cx - r * 0.9, cy + r * 0.75), (cx + r * 0.9, cy + r * 0.75)]
    draw.polygon(pts, outline=color, fill=fill, width=4)
    draw.line([(cx, cy - r * 0.25), (cx, cy + r * 0.18)], fill=color, width=max(4, int(size * 0.14)))
    draw.ellipse([cx - size * 0.06, cy + r * 0.35, cx + size * 0.06, cy + r * 0.47], fill=color)


def magnifier_icon(draw, cx, cy, r, color=CYAN):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=max(4, int(r * 0.16)))
    hx0, hy0 = cx + r * 0.7, cy + r * 0.7
    hx1, hy1 = cx + r * 1.5, cy + r * 1.5
    draw.line([(hx0, hy0), (hx1, hy1)], fill=color, width=max(6, int(r * 0.2)))


def brain_icon(draw, cx, cy, size, color=CYAN_BRIGHT, fill=(6, 55, 78, 235)):
    """Silhueta simplificada de cabeça/cérebro: elipse com 'dobras' internas."""
    w, h = size, size * 1.05
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    draw.ellipse([x0, y0, x1, y1], fill=fill, outline=color, width=5)
    # linha central (hemisférios)
    draw.line([(cx, y0 + h * 0.08), (cx, y1 - h * 0.08)], fill=color, width=3)
    # dobras (curvas simples) nos dois hemisférios
    for side in (-1, 1):
        for k, frac in enumerate([0.30, 0.5, 0.7]):
            fy = y0 + h * frac
            fx0 = cx + side * w * 0.06
            fx1 = cx + side * w * 0.34
            lo, hi = min(fx0, fx1), max(fx0, fx1)
            amp = h * 0.05
            draw.arc([lo, fy - amp, hi, fy + amp], 0, 180, fill=color, width=3)


def clock_icon(draw, cx, cy, r, color=AMBER):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=max(4, int(r * 0.14)))
    draw.line([(cx, cy), (cx, cy - r * 0.55)], fill=color, width=max(3, int(r * 0.1)))
    draw.line([(cx, cy), (cx + r * 0.4, cy + r * 0.15)], fill=color, width=max(3, int(r * 0.1)))
    draw.ellipse([cx - r * 0.08, cy - r * 0.08, cx + r * 0.08, cy + r * 0.08], fill=color)


def badge_icon(draw, cx, cy, size, color=CYAN, fill=(6, 40, 58, 230)):
    r = size * 0.5
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 8
        rr = r if i % 2 == 0 else r * 0.82
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill, outline=color, width=3)
    fnt = font(int(size * 0.34), bold=True)
    s = "★"
    bbox = draw.textbbox((0, 0), s, font=fnt)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((cx - tw / 2, cy - th / 2 - bbox[1]), s, font=fnt, fill=color)


def people_icon(draw, cx, cy, size, color=CYAN, fill=(6, 40, 58, 230)):
    r = size * 0.22
    offsets = [(-size * 0.32, size * 0.06), (0, -size * 0.08), (size * 0.32, size * 0.06)]
    for dx, dy in offsets:
        hx, hy = cx + dx, cy + dy - r * 1.6
        draw.ellipse([hx - r, hy - r, hx + r, hy + r], fill=fill, outline=color, width=3)
        bw, bh = r * 2.4, r * 2.0
        draw.rounded_rectangle([hx - bw / 2, hy + r * 0.9, hx + bw / 2, hy + r * 0.9 + bh],
                                radius=bw * 0.25, fill=fill, outline=color, width=3)


def soundwave_icon(draw, cx, cy, size, color=RED_ALERT):
    bars = [0.35, 0.65, 1.0, 0.55, 0.8, 0.4]
    n = len(bars)
    bar_w = size * 0.11
    gap = size * 0.06
    total_w = n * bar_w + (n - 1) * gap
    x0 = cx - total_w / 2
    for i, frac in enumerate(bars):
        bh = size * 0.9 * frac
        bx0 = x0 + i * (bar_w + gap)
        by0 = cy - bh / 2
        draw.rounded_rectangle([bx0, by0, bx0 + bar_w, by0 + bh], radius=bar_w * 0.4, fill=color)


def coin_icon(draw, cx, cy, r, color=AMBER, fill=(60, 45, 6, 230)):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=color, width=max(4, int(r * 0.12)))
    fnt = font(int(r * 0.9), bold=True)
    s = "R$"
    bbox = draw.textbbox((0, 0), s, font=fnt)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((cx - tw / 2, cy - th / 2 - bbox[1]), s, font=fnt, fill=color)


def lightning_icon(draw, cx, cy, size, color=AMBER):
    pts = [
        (cx - size * 0.12, cy - size * 0.5),
        (cx + size * 0.18, cy - size * 0.05),
        (cx - size * 0.02, cy - size * 0.05),
        (cx + size * 0.12, cy + size * 0.5),
        (cx - size * 0.18, cy + size * 0.02),
        (cx + size * 0.02, cy + size * 0.02),
    ]
    draw.polygon(pts, fill=color)


def gear_icon(draw, cx, cy, r, color=CYAN):
    teeth = 8
    for i in range(teeth):
        ang = 2 * math.pi / teeth * i
        x0 = cx + r * 0.85 * math.cos(ang)
        y0 = cy + r * 0.85 * math.sin(ang)
        x1 = cx + r * 1.18 * math.cos(ang)
        y1 = cy + r * 1.18 * math.sin(ang)
        draw.line([(x0, y0), (x1, y1)], fill=color, width=max(4, int(r * 0.16)))
    draw.ellipse([cx - r * 0.85, cy - r * 0.85, cx + r * 0.85, cy + r * 0.85], outline=color, width=max(4, int(r * 0.12)))
    draw.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3], outline=color, width=3)


def phone_speaker_icon(draw, cx, cy, size, color=RED_ALERT, fill=(60, 15, 15, 230)):
    w = size * 0.6
    h = size
    x0, y0 = cx - w / 2, cy - h / 2
    x1, y1 = cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=w * 0.22, fill=fill, outline=color, width=4)
    draw.rounded_rectangle([x0 + w * 0.15, y0 + h * 0.1, x1 - w * 0.15, y1 - h * 0.18], radius=6, fill=(3, 10, 20, 255))


def shield_lock_icon(draw, cx, cy, size, outline=CYAN):
    w = size
    h = size * 1.15
    x0, y0 = cx - w / 2, cy - h / 2
    pts = [
        (x0, y0 + h * 0.12),
        (cx, y0),
        (x0 + w, y0 + h * 0.12),
        (x0 + w, y0 + h * 0.55),
        (cx, y0 + h),
        (x0, y0 + h * 0.55),
    ]
    draw.polygon(pts, fill=(10, 40, 60, 160), outline=outline)
    lock_icon(draw, cx, cy - size * 0.02, size * 0.45, body_fill=(10, 40, 60, 0), outline=outline)


def lock_icon(draw, cx, cy, size, body_fill, outline, shackle_color=None):
    shackle_color = shackle_color or outline
    body_w = size
    body_h = size * 0.8
    bx0, by0 = cx - body_w / 2, cy - body_h / 2 + size * 0.15
    bx1, by1 = cx + body_w / 2, by0 + body_h
    draw.rounded_rectangle([bx0, by0, bx1, by1], radius=size * 0.12, fill=body_fill, outline=outline, width=4)
    sh_w = body_w * 0.55
    half_h = size * 0.28
    draw.arc(
        [cx - sh_w / 2, by0 - half_h, cx + sh_w / 2, by0 + half_h],
        180, 360, fill=shackle_color, width=max(6, int(size * 0.055)),
    )
    kx, ky = cx, by0 + body_h * 0.42
    r = size * 0.09
    draw.ellipse([kx - r, ky - r, kx + r, ky + r], fill=outline)
    draw.line([kx, ky + r * 0.5, kx, ky + r * 2.2], fill=outline, width=max(4, int(size * 0.05)))


# ---------------------------------------------------------------- SLIDE 1
def slide1():
    img, draw = new_canvas(1, glow_pos=(540, 440), glow_color=CYAN, glow_strength=1.1)
    draw_brand_header(img)

    brain_icon(draw, 540, 420, 320, color=CYAN_BRIGHT, fill=(6, 55, 78, 235))

    radius = 300
    icons = [
        ("clock", -90), ("badge", -18), ("people", 54), ("sound", 126), ("coin", 198),
    ]
    for kind, ang_deg in icons:
        ang = math.radians(ang_deg)
        ix = 540 + radius * math.cos(ang)
        iy = 420 + radius * math.sin(ang) * 0.75
        draw.line([(540 + 170 * math.cos(ang), 420 + 170 * math.sin(ang) * 0.75), (ix, iy)],
                   fill=(120, 200, 230, 130), width=2)
        if kind == "clock":
            clock_icon(draw, ix, iy, 46, color=AMBER)
        elif kind == "badge":
            badge_icon(draw, ix, iy, 90, color=CYAN)
        elif kind == "people":
            people_icon(draw, ix, iy, 90, color=CYAN)
        elif kind == "sound":
            soundwave_icon(draw, ix, iy, 80, color=RED_ALERT)
        elif kind == "coin":
            coin_icon(draw, ix, iy, 42, color=AMBER)

    fnt_pill = font(20, bold=True)
    draw_pill(draw, (150, 690, 930, 740), "5 GATILHOS MENTAIS", fnt_pill)

    fnt_title = font(42, bold=True)
    draw_title(draw, 768, [
        ("O golpe começa", WHITE, fnt_title),
        ("no seu cérebro.", CYAN, fnt_title),
    ], line_gap=12)

    draw_panel(draw, (73, 1050, 1007, 1150), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 1068, "22 de julho é o Dia Mundial do Cérebro — a data certa para entender a engenharia por trás de todo golpe digital.",
              size=23, color=WHITE, max_width=860, x=110, align="center")

    draw_footer(img, "1/9", cta_text="arraste →")
    img.save(f"{OUT}/slide1.png")


# ---------------------------------------------------------------- SLIDE 2
def slide2():
    img, draw = new_canvas(2, glow_pos=(540, 380), glow_strength=0.9)
    draw_page_tag(draw, "2/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 130, [
        ("Isso não é", WHITE, fnt_title),
        ("exagero.", CYAN, fnt_title),
    ], line_gap=12)

    body_text(draw, 270, "Dados de fraude digital e engenharia social no Brasil em 2026:",
              size=26, color=LIGHT, max_width=860, x=110, align="center")

    cards = [
        ("1 a cada 5s", "é a frequência de tentativas de fraude no Brasil no 1º trimestre de 2026"),
        ("51%", "dos brasileiros já foram vítimas de algum golpe, segundo a Serasa Experian"),
        ("+148%", "foi o crescimento de golpes com voz clonada por inteligência artificial em 2025"),
    ]
    cy0 = 400
    card_h = 220
    for i, (num, desc) in enumerate(cards):
        y0 = cy0 + i * (card_h + 24)
        draw_panel(draw, (110, y0, 970, y0 + card_h), fill=PANEL_BG, border=PANEL_BORDER, radius=20)
        fnt_num = font(52, bold=True)
        draw.text((150, y0 + 30), num, font=fnt_num, fill=CYAN_BRIGHT)
        body_text(draw, y0 + 110, desc, size=23, color=LIGHT, max_width=780, x=150, spacing=6)

    fnt_src = font(19)
    src = "Fontes: Serasa Experian (Mapa da Fraude 2026) · Decripte"
    bbox = draw.textbbox((0, 0), src, font=fnt_src)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 1150), src, font=fnt_src, fill=(150, 165, 180))

    draw_footer(img, "2/9")
    img.save(f"{OUT}/slide2.png")


# ---------------------------------------------------------------- SLIDE 3
def slide3():
    img, draw = new_canvas(3, glow_pos=(540, 420), glow_strength=1.0)
    draw_page_tag(draw, "3/9")

    fnt_title = font(40, bold=True)
    draw_title(draw, 120, [
        ("Seu cérebro tem", WHITE, fnt_title),
        ("dois modos de decidir.", CYAN, font(36, bold=True)),
    ], line_gap=12)

    y_icons = 480
    lightning_icon(draw, 300, y_icons, 160, color=AMBER)
    gear_icon(draw, 780, y_icons, 90, color=CYAN)

    fnt_lab = font(24, bold=True)
    for x, lab, col in [(300, "RÁPIDO", AMBER), (780, "LENTO", CYAN_BRIGHT)]:
        bbox = draw.textbbox((0, 0), lab, font=fnt_lab)
        tw = bbox[2] - bbox[0]
        draw.text((x - tw / 2, y_icons + 130), lab, font=fnt_lab, fill=col)

    draw.line([(540, 350), (540, 650)], fill=(90, 190, 230, 100), width=2)

    draw_panel(draw, (90, 720, 990, 1010), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 750, "Um automático e emocional. Outro racional e analítico.",
                  size=25, color=WHITE, max_width=830, x=130, align="center")
    y = body_text(draw, y + 10, "Golpista quer te manter no modo rápido do início ao fim —",
                  size=25, color=WHITE, max_width=830, x=130, align="center")
    body_text(draw, y + 10, "sem espaço pro modo lento entrar em ação.",
              size=25, color=CYAN_BRIGHT, max_width=830, x=130, align="center")

    fnt_src = font(19)
    src = "Sistema 1 x Sistema 2 — Daniel Kahneman, Rápido e Devagar (2011)"
    bbox = draw.textbbox((0, 0), src, font=fnt_src)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 1160), src, font=fnt_src, fill=(150, 165, 180))

    draw_footer(img, "3/9")
    img.save(f"{OUT}/slide3.png")


# ---------------------------------------------------------------- SLIDE 4
def slide4():
    img, draw = new_canvas(4, glow_pos=(540, 380), glow_strength=0.9)
    draw_page_tag(draw, "4/9")

    fnt_title = font(40, bold=True)
    draw_title(draw, 110, [
        ("Os 5 gatilhos que", WHITE, fnt_title),
        ("ele usa em você.", CYAN, fnt_title),
    ], line_gap=10)

    rows = [
        ("clock", "Urgência", "\"aja agora ou perca\"", AMBER),
        ("badge", "Autoridade", "\"eu sou do banco\"", CYAN),
        ("people", "Prova social", "\"todo mundo já garantiu\"", CYAN),
        ("sound", "Medo", "\"sua conta será bloqueada\"", RED_ALERT),
        ("coin", "Ganância", "\"você foi sorteado\"", AMBER),
    ]
    y0 = 300
    row_h = 148
    for i, (kind, label, quote, col) in enumerate(rows):
        cy = y0 + i * row_h
        icx = 165
        if kind == "clock":
            clock_icon(draw, icx, cy, 40, color=col)
        elif kind == "badge":
            badge_icon(draw, icx, cy, 80, color=col)
        elif kind == "people":
            people_icon(draw, icx, cy, 78, color=col)
        elif kind == "sound":
            soundwave_icon(draw, icx, cy, 70, color=col)
        elif kind == "coin":
            coin_icon(draw, icx, cy, 38, color=col)
        fnt_lab = font(30, bold=True)
        draw.text((260, cy - 34), label, font=fnt_lab, fill=WHITE)
        fnt_q = font(23)
        draw.text((260, cy + 6), quote, font=fnt_q, fill=LIGHT)
        if i < len(rows) - 1:
            draw.line([(120, cy + row_h / 2), (960, cy + row_h / 2)], fill=(40, 70, 90, 120), width=2)

    draw_footer(img, "4/9")
    img.save(f"{OUT}/slide4.png")


# ---------------------------------------------------------------- SLIDE 5
def slide5():
    img, draw = new_canvas(5, glow_pos=(540, 400), glow_color=RED_ALERT, glow_strength=0.9)
    draw_page_tag(draw, "5/9")

    fnt_title = font(40, bold=True)
    draw_title(draw, 120, [
        ("O mais forte", WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 176, [
        ("fisiologicamente: medo.", RED_ALERT, font(38, bold=True)),
    ], line_gap=10)

    phone_speaker_icon(draw, 540, 440, 200, color=RED_ALERT)
    soundwave_icon(draw, 540, 440, 110, color=(255, 190, 180))

    fnt_tag = font(20, bold=True)
    draw_pill(draw, (760, 340, 970, 390), "+148% EM 2025", fnt_tag,
              fill=(70, 15, 15, 230), border=RED_ALERT, text_fill=(255, 190, 180))

    draw_panel(draw, (90, 640, 990, 780), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 668,
              "Hoje, potencializado por IA que clona a voz de um familiar a partir de só 15 segundos de áudio público.",
              size=23, color=WHITE, max_width=830, x=130, align="center")

    draw_panel(draw, (90, 830, 990, 1000), fill=(50, 8, 8, 200), border=RED_ALERT, radius=20)
    body_text(draw, 862,
              "\"Mãe, bati o carro, me ajuda, não conta pro papai, me manda um Pix agora.\"",
              size=25, color=(255, 210, 200), max_width=800, x=130, align="center")

    draw_footer(img, "5/9")
    img.save(f"{OUT}/slide5.png")


# ---------------------------------------------------------------- SLIDE 6
def slide6():
    img, draw = new_canvas(6, glow_pos=(540, 380), glow_color=AMBER_SOFT, glow_strength=0.8)
    draw_page_tag(draw, "6/9")

    fnt_title = font(38, bold=True)
    draw_title(draw, 110, [
        ("5 sinais de que um", WHITE, fnt_title),
        ("gatilho está em ação", AMBER, fnt_title),
    ], line_gap=10)

    items = [
        "Exige decisão imediata, sem tempo pra checar.",
        "Quem contata evita verificação por outro canal.",
        "Combina emoção forte com pedido de dado ou dinheiro.",
        "Oferta ou ameaça desproporcional ao contexto.",
        "Pede sigilo: \"não conta pra ninguém\".",
    ]
    y = 300
    for item in items:
        triangle_warn_icon(draw, 150, y + 24, 24, color=AMBER)
        y = body_text(draw, y, item, size=26, color=WHITE, max_width=760, x=200, spacing=7)
        y += 46

    draw_panel(draw, (90, y + 10, 990, y + 150), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, y + 38,
              "Um sinal já é motivo pra pausar. Dois ou mais, é golpe.",
              size=26, color=CYAN_BRIGHT, max_width=820, x=130, align="center")

    draw_footer(img, "6/9")
    img.save(f"{OUT}/slide6.png")


# ---------------------------------------------------------------- SLIDE 7
def slide7():
    img, draw = new_canvas(7, glow_pos=(540, 380), glow_strength=1.0)
    draw_page_tag(draw, "7/9")

    fnt_title = font(44, bold=True)
    draw_title(draw, 120, [
        ("Pare. Verifique.", WHITE, fnt_title),
        ("Só então decida.", CYAN, fnt_title),
    ], line_gap=10)

    shield_lock_icon(draw, 870, 230, 90, outline=CYAN_BRIGHT)

    checklist = [
        "Nenhuma decisão financeira precisa ser tomada em segundos.",
        "Verifique por outro canal — ligue você mesmo pro número oficial.",
        "Combine uma palavra-chave com a família para pedidos \"urgentes\".",
        "Nunca informe senha, código ou CVV por telefone, SMS ou WhatsApp.",
    ]
    y = 360
    for item in checklist:
        ccx, ccy = 140, y + 22
        r = 22
        draw.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=(6, 55, 78, 230), outline=CYAN, width=3)
        draw.line([(ccx - 10, ccy), (ccx - 2, ccy + 10), (ccx + 12, ccy - 11)], fill=CYAN_BRIGHT, width=4)
        y = body_text(draw, y, item, size=26, color=WHITE, max_width=760, x=190, spacing=7)
        y += 52

    draw_panel(draw, (90, y + 10, 990, y + 130), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    src = "A pausa reativa o modo racional do cérebro — é a defesa mais simples e mais forte."
    body_text(draw, y + 35, src, size=21, color=CYAN_SOFT, max_width=820, x=130, align="center")

    draw_footer(img, "7/9")
    img.save(f"{OUT}/slide7.png")


# ---------------------------------------------------------------- SLIDE 8
def slide8():
    img, draw = new_canvas(8, glow_pos=(540, 380), glow_strength=1.0)
    draw_page_tag(draw, "8/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 120, [
        ("Já caiu? A ordem", WHITE, fnt_title),
        ("importa.", CYAN, fnt_title),
    ], line_gap=10)

    steps = [
        ("Contate o banco ou plataforma pelo canal oficial.", "phone"),
        ("Troque senhas importantes a partir de outro aparelho.", "lock"),
        ("Guarde prints e comprovantes como prova.", "magnifier"),
        ("Registre B.O. em delegacia de crimes cibernéticos.", "magnifier2"),
    ]
    y0 = 340
    row_h = 220
    for i, (text, icon) in enumerate(steps):
        cy = y0 + i * row_h
        numbered_circle(draw, 150, cy + 30, 48, i + 1)
        if icon == "phone":
            draw.rounded_rectangle([242, cy - 14, 296, cy + 74], radius=10,
                                    fill=(6, 40, 58, 230), outline=CYAN, width=3)
            draw.ellipse([263, cy + 54, 275, cy + 66], fill=CYAN)
        elif icon == "lock":
            lock_icon(draw, 270, cy + 30, 70, body_fill=(6, 40, 58, 200), outline=CYAN_SOFT)
        elif icon in ("magnifier", "magnifier2"):
            magnifier_icon(draw, 265, cy + 20, 30, color=CYAN)
        body_text(draw, cy + 6, text, size=26, color=WHITE, max_width=630, x=350, spacing=7)
        if i < len(steps) - 1:
            draw.line([(150, cy + 90), (150, cy + row_h - 10)], fill=(60, 110, 140, 130), width=3)

    draw_footer(img, "8/9")
    img.save(f"{OUT}/slide8.png")


# ---------------------------------------------------------------- SLIDE 9
def slide9():
    img, draw = new_canvas(9, glow_pos=(540, 850), glow_strength=1.1)
    draw_page_tag(draw, "9/9")

    fnt_title = font(36, bold=True)
    draw_title(draw, 140, [
        ("Golpista muda de disfarce.", WHITE, font(32, bold=True)),
    ], line_gap=10)
    draw_title(draw, 188, [
        ("O gatilho é sempre", WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 236, [
        ("um destes 5.", CYAN, font(44, bold=True)),
    ], line_gap=10)

    draw_panel(draw, (100, 460, 980, 610), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 488,
              "Pare, verifique, só então decida. Quem entende o gatilho, não cai no teatro.",
              size=25, color=WHITE, max_width=800, x=140, align="center")

    fnt_pill = font(19, bold=True)
    draw_pill(draw, (100, 660, 980, 716), "SALVE ESTE POST E RELEIA ANTES DE RESPONDER", fnt_pill)

    paste_logo(img, 540, 830, 110)
    fnt_sig = font(26, bold=True)
    sig = "Guia Cibernético — proteja quem você ama."
    bbox = draw.textbbox((0, 0), sig, font=fnt_sig)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 905), sig, font=fnt_sig, fill=LIGHT)

    fnt_micro = font(18)
    micro = "Urgência · Autoridade · Prova social · Medo · Ganância"
    bbox = draw.textbbox((0, 0), micro, font=fnt_micro)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 950), micro, font=fnt_micro, fill=CYAN_SOFT)

    draw_footer(img, "9/9", cta_text="salve e compartilhe")
    img.save(f"{OUT}/slide9.png")


if __name__ == "__main__":
    slide1()
    slide2()
    slide3()
    slide4()
    slide5()
    slide6()
    slide7()
    slide8()
    slide9()
    print("done")
