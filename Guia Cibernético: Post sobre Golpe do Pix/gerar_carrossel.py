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


def phone_ring_icon(draw, cx, cy, size, color=CYAN, fill=(6, 40, 58, 230), ring=True):
    w = size * 0.62
    h = size
    x0, y0 = cx - w / 2, cy - h / 2
    x1, y1 = cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=w * 0.22, fill=fill, outline=color, width=4)
    draw.rounded_rectangle([x0 + w * 0.15, y0 + h * 0.1, x1 - w * 0.15, y1 - h * 0.18], radius=6,
                            fill=(3, 10, 20, 255))
    draw.ellipse([cx - w * 0.08, y1 - h * 0.09, cx + w * 0.08, y1 - h * 0.09 + w * 0.16], fill=color)
    if ring:
        for i, r in enumerate([w * 0.9, w * 1.25, w * 1.6]):
            a = 130 - i * 40
            draw.arc([cx - r, y0 - r * 0.5, cx + r, y0 + r * 0.9], 300, 330, fill=(*color, a), width=5)
            draw.arc([cx - r, y0 - r * 0.5, cx + r, y0 + r * 0.9], 30, 60, fill=(*color, a), width=5)


def mask_icon(draw, cx, cy, size, color=RED_ALERT, fill=(60, 20, 18, 220)):
    w, h = size, size * 0.65
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=h * 0.5, fill=fill, outline=color, width=3)
    for dx in (-0.28, 0.28):
        ex = cx + dx * w
        draw.ellipse([ex - w * 0.12, cy - h * 0.14, ex + w * 0.12, cy + h * 0.14], outline=color, width=3)
    draw.line([(cx - w * 0.05, y1 - h * 0.1), (cx + w * 0.05, y1 - h * 0.1)], fill=color, width=3)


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


def phone_screen_icon(draw, cx, cy, w=260):
    h = w * 1.7
    x0, y0 = cx - w / 2, cy - h / 2
    x1, y1 = cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=34, fill=(6, 30, 46, 230), outline=(70, 150, 180), width=4)
    sx0, sy0, sx1, sy1 = x0 + 14, y0 + 40, x1 - 14, y1 - 34
    draw.rounded_rectangle([sx0, sy0, sx1, sy1], radius=14, fill=(3, 10, 20, 255))
    return sx0, sy0, sx1, sy1


def remote_app_icon(draw, cx, cy, w, color=RED_ALERT, fill=(60, 15, 15, 230)):
    h = w * 0.72
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=16, fill=fill, outline=color, width=3)
    draw.ellipse([cx - w * 0.14, cy - w * 0.14, cx + w * 0.14, cy + w * 0.14], outline=color, width=4)
    draw.polygon([(cx - w * 0.05, cy - w * 0.06), (cx - w * 0.05, cy + w * 0.06), (cx + w * 0.08, cy)],
                 fill=color)


def moto_icon(draw, cx, cy, w, color=AMBER, fill=(6, 40, 58, 230)):
    h = w * 0.55
    # wheels
    r = h * 0.32
    for dx in (-0.32, 0.32):
        wx = cx + dx * w
        draw.ellipse([wx - r, cy + h * 0.28 - r, wx + r, cy + h * 0.28 + r], outline=color, width=4)
    # body
    draw.line([(cx - w * 0.32, cy + h * 0.28), (cx - w * 0.05, cy)], fill=color, width=6)
    draw.line([(cx - w * 0.05, cy), (cx + w * 0.1, cy - h * 0.18)], fill=color, width=6)
    draw.line([(cx + w * 0.1, cy - h * 0.18), (cx + w * 0.32, cy + h * 0.28)], fill=color, width=6)
    draw.rounded_rectangle([cx - w * 0.1, cy - h * 0.05, cx + w * 0.22, cy + h * 0.14], radius=6,
                            fill=fill, outline=color, width=3)
    draw.line([(cx + w * 0.28, cy + h * 0.28), (cx + w * 0.34, cy - h * 0.05)], fill=color, width=5)


def card_icon(draw, cx, cy, w, color=CYAN, fill=(6, 40, 58, 230)):
    h = w * 0.62
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=fill, outline=color, width=3)
    draw.rectangle([x0 + w * 0.1, y0 + h * 0.22, x1 - w * 0.1, y0 + h * 0.4], fill=color)
    for i in range(3):
        dx = x0 + w * 0.12 + i * w * 0.12
        draw.rectangle([dx, y1 - h * 0.28, dx + w * 0.06, y1 - h * 0.16], fill=color)


def magnifier_icon(draw, cx, cy, r, color=CYAN):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=max(4, int(r * 0.16)))
    hx0, hy0 = cx + r * 0.7, cy + r * 0.7
    hx1, hy1 = cx + r * 1.5, cy + r * 1.5
    draw.line([(hx0, hy0), (hx1, hy1)], fill=color, width=max(6, int(r * 0.2)))


def stop_hand_icon(draw, cx, cy, size, color=RED_ALERT, fill=(60, 20, 18, 220)):
    palm_w, palm_h = size * 0.7, size * 0.6
    px0, py0 = cx - palm_w / 2, cy - palm_h * 0.1
    px1, py1 = cx + palm_w / 2, cy + palm_h * 0.9
    draw.rounded_rectangle([px0, py0, px1, py1], radius=palm_w * 0.25, fill=fill, outline=color, width=3)
    finger_w = palm_w / 4.6
    for i in range(4):
        fx0 = px0 + palm_w * 0.06 + i * (palm_w * 0.22)
        fy1 = py0 + 4
        fy0 = fy1 - size * (0.42 if i in (1, 2) else 0.34)
        draw.rounded_rectangle([fx0, fy0, fx0 + finger_w, fy1], radius=finger_w * 0.45, fill=fill, outline=color, width=3)
    draw.rounded_rectangle([px0 - size * 0.16, py0 + palm_h * 0.15, px0 + 4, py0 + palm_h * 0.55],
                            radius=finger_w * 0.4, fill=fill, outline=color, width=3)


# ---------------------------------------------------------------- SLIDE 1
def slide1():
    img, draw = new_canvas(1, glow_pos=(540, 460), glow_color=CYAN, glow_strength=1.1)
    draw_brand_header(img)

    phone_ring_icon(draw, 540, 420, 300, color=CYAN_BRIGHT, fill=(6, 55, 78, 235))
    mask_icon(draw, 720, 300, 130, color=RED_ALERT)

    fnt_pill = font(20, bold=True)
    draw_pill(draw, (170, 690, 910, 740), "GOLPE DO PIX", fnt_pill)

    fnt_title = font(42, bold=True)
    draw_title(draw, 768, [
        ("O banco não liga", WHITE, fnt_title),
        ("pedindo pra você", WHITE, fnt_title),
        ("se proteger.", CYAN, fnt_title),
    ], line_gap=12)

    draw_panel(draw, (73, 1050, 1007, 1140), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 1072, "O golpe da falsa central bancária dobrou em 2025 — a fraude que mais cresce no Brasil.",
              size=24, color=WHITE, max_width=860, x=110, align="center")

    draw_footer(img, "1/9", cta_text="arraste →")
    img.save(f"{OUT}/slide1.png")


# ---------------------------------------------------------------- SLIDE 2
def slide2():
    img, draw = new_canvas(2, glow_pos=(540, 380), glow_strength=0.9)
    draw_page_tag(draw, "2/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 130, [
        ("A fraude que mais", WHITE, fnt_title),
        ("cresce no Brasil.", CYAN, fnt_title),
    ], line_gap=12)

    body_text(draw, 270, "Dados do sistema financeiro e de fraude digital no país:",
              size=26, color=LIGHT, max_width=860, x=110, align="center")

    cards = [
        ("Dobrou", "o golpe da falsa central bancária em 2025 frente ao ano anterior —\njá é a maioria dos crimes digitais no Brasil"),
        ("+43%", "em fraudes via Pix em dois anos, somando cerca de R$ 2,7 bilhões"),
        ("R$ 10,1 bi", "em perdas totais do sistema financeiro brasileiro em 2024"),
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
    src = "Fontes: Febraban · CNN Brasil (BioCatch, 2025)"
    bbox = draw.textbbox((0, 0), src, font=fnt_src)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 1150), src, font=fnt_src, fill=(150, 165, 180))

    draw_footer(img, "2/9")
    img.save(f"{OUT}/slide2.png")


# ---------------------------------------------------------------- SLIDE 3
def slide3():
    img, draw = new_canvas(3, glow_pos=(540, 420), glow_strength=1.0)
    draw_page_tag(draw, "3/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 140, [
        ("O número no visor", WHITE, fnt_title),
        ("pode ser falso.", CYAN, fnt_title),
    ], line_gap=12)

    y_icons = 440
    xs = [230, 540, 850]
    phone_ring_icon(draw, xs[0], y_icons, 170, color=CYAN, fill=(6, 40, 58, 230), ring=False)
    mask_icon(draw, xs[1], y_icons, 150, color=RED_ALERT)
    triangle_warn_icon(draw, xs[2], y_icons, 70, color=AMBER)

    for i in range(len(xs) - 1):
        ax0 = xs[i] + 110
        ax1 = xs[i + 1] - 110
        ay = y_icons
        draw.line([(ax0, ay), (ax1, ay)], fill=(90, 190, 230, 140), width=3)
        draw.polygon([(ax1 - 14, ay - 10), (ax1, ay), (ax1 - 14, ay + 10)], fill=(90, 190, 230, 200))

    labels = ["Ligação/SMS", "Spoofing", "Urgência falsa"]
    fnt_lab = font(22, bold=True)
    for x, lab in zip(xs, labels):
        bbox = draw.textbbox((0, 0), lab, font=fnt_lab)
        tw = bbox[2] - bbox[0]
        draw.text((x - tw / 2, y_icons + 130), lab, font=fnt_lab, fill=LIGHT)

    draw_panel(draw, (90, 700, 990, 1000), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 730, "Ligação, SMS ou WhatsApp com o número do banco \"verdadeiro\" no visor.",
                  size=25, color=WHITE, max_width=830, x=130)
    y = body_text(draw, y + 14, "O atendente já sabe seu nome completo — não é prova de nada.",
                  size=25, color=WHITE, max_width=830, x=130)
    body_text(draw, y + 14, "Alega compra suspeita, cartão clonado ou \"gerente sob investigação\".",
              size=25, color=CYAN_BRIGHT, max_width=830, x=130)

    draw_footer(img, "3/9")
    img.save(f"{OUT}/slide3.png")


# ---------------------------------------------------------------- SLIDE 4
def slide4():
    img, draw = new_canvas(4, glow_pos=(540, 420), glow_color=RED_ALERT, glow_strength=0.7)
    draw_page_tag(draw, "4/9")

    fnt_title = font(40, bold=True)
    draw_title(draw, 120, [
        ("Três formas de te fazer", WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 176, [
        ("entregar sua conta.", AMBER, font(42, bold=True)),
    ], line_gap=10)

    sx0, sy0, sx1, sy1 = phone_screen_icon(draw, 540, 470, w=260)
    remote_app_icon(draw, 540, 470, 140)

    fnt_tag = font(20, bold=True)
    draw_pill(draw, (sx1 - 190, sy0 - 50, sx1 + 10, sy0 - 10), "APP INSTALADO", fnt_tag,
              fill=(70, 15, 15, 230), border=RED_ALERT, text_fill=(255, 190, 180))

    draw_panel(draw, (90, 700, 990, 1010), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 730,
                  "Pedir seu código de verificação. Pedir para instalar um app de \"acesso remoto\".",
                  size=24, color=WHITE, max_width=830, x=130, align="center")
    y = body_text(draw, y + 10,
                  "Ou convencer você a fazer o Pix \"para proteger o dinheiro\".",
                  size=24, color=WHITE, max_width=830, x=130, align="center")
    body_text(draw, y + 10,
              "As três dão o mesmo resultado: sua conta nas mãos do golpista.",
              size=24, color=AMBER_SOFT, max_width=830, x=130, align="center")

    draw_footer(img, "4/9")
    img.save(f"{OUT}/slide4.png")


# ---------------------------------------------------------------- SLIDE 5
def slide5():
    img, draw = new_canvas(5, glow_pos=(540, 380), glow_color=AMBER_SOFT, glow_strength=0.8)
    draw_page_tag(draw, "5/9")

    fnt_title = font(40, bold=True)
    draw_title(draw, 130, [
        ("Nenhum banco manda", WHITE, fnt_title),
        ("alguém buscar seu cartão.", AMBER, font(36, bold=True)),
    ], line_gap=10)

    moto_icon(draw, 540, 470, 420, color=AMBER, fill=(6, 40, 58, 230))
    card_icon(draw, 540, 640, 160, color=CYAN_BRIGHT)

    draw_panel(draw, (90, 760, 990, 1030), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 790,
                  "Uma variação: dizem que o cartão foi clonado e mandam um \"motoboy\" "
                  "buscar o cartão físico em casa.",
                  size=24, color=WHITE, max_width=800, x=130, align="center")
    body_text(draw, y + 10,
              "Muitas vezes já com a senha obtida por telefone minutos antes.",
              size=24, color=AMBER_SOFT, max_width=800, x=130, align="center")

    draw_footer(img, "5/9")
    img.save(f"{OUT}/slide5.png")


# ---------------------------------------------------------------- SLIDE 6
def slide6():
    img, draw = new_canvas(6, glow_pos=(540, 380), glow_color=AMBER_SOFT, glow_strength=0.8)
    draw_page_tag(draw, "6/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 120, [
        ("Sinais de que", WHITE, fnt_title),
        ("é golpe", AMBER, fnt_title),
    ], line_gap=10)

    items = [
        "Pede senha, código ou CVV por telefone.",
        "Pede para instalar aplicativo de acesso remoto.",
        "Pede transferência Pix \"para proteger\" sua conta.",
        "Cria urgência: \"faça isso agora, antes que percam o dinheiro\".",
    ]
    y = 320
    for item in items:
        triangle_warn_icon(draw, 150, y + 26, 26, color=AMBER)
        y = body_text(draw, y, item, size=28, color=WHITE, max_width=760, x=200, spacing=8)
        y += 60

    draw_panel(draw, (90, y + 10, 990, y + 190), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, y + 40,
              "Nenhuma dessas ações é feita por um banco legítimo. Nenhuma.",
              size=27, color=CYAN_BRIGHT, max_width=820, x=130, align="center")

    draw_footer(img, "6/9")
    img.save(f"{OUT}/slide6.png")


# ---------------------------------------------------------------- SLIDE 7
def slide7():
    img, draw = new_canvas(7, glow_pos=(540, 380), glow_strength=1.0)
    draw_page_tag(draw, "7/9")

    fnt_title = font(44, bold=True)
    draw_title(draw, 120, [
        ("Desligue.", WHITE, fnt_title),
        ("Ligue você mesmo.", CYAN, fnt_title),
    ], line_gap=10)

    shield_lock_icon(draw, 870, 230, 90, outline=CYAN_BRIGHT)

    checklist = [
        "Desligue qualquer ligação que peça senha, código ou transferência.",
        "Ligue você mesmo para o número oficial impresso no cartão.",
        "Nunca clique em link de SMS/WhatsApp \"para confirmar\".",
        "Ative autenticação por aplicativo, não por SMS.",
        "Configure limites de Pix noturno no app do banco.",
    ]
    y = 350
    for item in checklist:
        ccx, ccy = 140, y + 22
        r = 22
        draw.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=(6, 55, 78, 230), outline=CYAN, width=3)
        draw.line([(ccx - 10, ccy), (ccx - 2, ccy + 10), (ccx + 12, ccy - 11)], fill=CYAN_BRIGHT, width=4)
        y = body_text(draw, y, item, size=26, color=WHITE, max_width=760, x=190, spacing=7)
        y += 44

    draw_panel(draw, (90, y + 10, 990, y + 130), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    src = "Um número correto no visor não é prova de nada — spoofing falsifica isso com facilidade."
    body_text(draw, y + 35, src, size=21, color=CYAN_SOFT, max_width=820, x=130, align="center")

    draw_footer(img, "7/9")
    img.save(f"{OUT}/slide7.png")


# ---------------------------------------------------------------- SLIDE 8
def slide8():
    img, draw = new_canvas(8, glow_pos=(540, 380), glow_strength=1.0)
    draw_page_tag(draw, "8/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 120, [
        ("Já caiu no golpe?", WHITE, fnt_title),
        ("A ordem importa.", CYAN, fnt_title),
    ], line_gap=10)

    steps = [
        ("Contate o banco pelo canal oficial — nunca pelo número que ligou.", "phone"),
        ("Peça a abertura do MED (Mecanismo Especial de Devolução).", "shield"),
        ("Se instalou app remoto, desinstale e troque senhas em outro aparelho.", "lock"),
        ("Registre B.O. em delegacia de crimes cibernéticos.", "magnifier"),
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
        elif icon == "shield":
            shield_lock_icon(draw, 270, cy + 30, 78, outline=CYAN_SOFT)
        elif icon == "lock":
            lock_icon(draw, 270, cy + 30, 70, body_fill=(6, 40, 58, 200), outline=CYAN_SOFT)
        elif icon == "magnifier":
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

    fnt_title = font(40, bold=True)
    draw_title(draw, 150, [
        ("Nenhum banco pede pressa.", WHITE, font(34, bold=True)),
    ], line_gap=10)
    draw_title(draw, 200, [
        ("Golpista, sim.", CYAN, font(44, bold=True)),
    ], line_gap=10)

    draw_panel(draw, (100, 420, 980, 610), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 450,
              "A defesa mais simples também é a mais forte: desligue e ligue você mesmo. "
              "Converse com quem você ama — idosos são o alvo preferencial.",
              size=25, color=WHITE, max_width=800, x=140, align="center")

    fnt_pill = font(21, bold=True)
    draw_pill(draw, (110, 700, 970, 758), "SALVE ESTE POST E ENVIE PARA ALGUÉM QUE VOCÊ AMA", fnt_pill)

    paste_logo(img, 540, 880, 120)
    fnt_sig = font(26, bold=True)
    sig = "Guia Cibernético — proteja quem você ama."
    bbox = draw.textbbox((0, 0), sig, font=fnt_sig)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 960), sig, font=fnt_sig, fill=LIGHT)

    fnt_micro = font(19)
    micro = "MED (Pix) · Delegacia Eletrônica · Central oficial do seu banco"
    bbox = draw.textbbox((0, 0), micro, font=fnt_micro)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 1005), micro, font=fnt_micro, fill=CYAN_SOFT)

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
