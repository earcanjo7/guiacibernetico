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


def chat_bubble_icon(draw, cx, cy, w, color=CYAN, fill=(6, 40, 58, 230), dots=True):
    h = w * 0.7
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=h * 0.3, fill=fill, outline=color, width=3)
    draw.polygon([(cx - w * 0.12, y1 - 2), (cx - w * 0.02, y1 - 2), (cx - w * 0.1, y1 + h * 0.22)],
                 fill=fill, outline=color)
    if dots:
        for i in range(3):
            dx = cx - w * 0.15 + i * w * 0.15
            draw.ellipse([dx - 6, cy - 6, dx + 6, cy + 6], fill=color)


def heart_icon(draw, cx, cy, size, color=CYAN, fill=(6, 40, 58, 230)):
    r = size * 0.28
    draw.ellipse([cx - r * 2, cy - r, cx, cy + r], fill=fill, outline=color, width=3)
    draw.ellipse([cx, cy - r, cx + r * 2, cy + r], fill=fill, outline=color, width=3)
    pts = [(cx - r * 2.02, cy + r * 0.15), (cx + r * 2.02, cy + r * 0.15), (cx, cy + r * 2.1)]
    draw.polygon(pts, fill=fill, outline=color)


def person_silhouette(draw, cx, cy, size, fill=(6, 40, 58, 230), outline=CYAN, defensive=False):
    head_r = size * 0.32
    draw.ellipse([cx - head_r, cy - size * 0.55, cx + head_r, cy - size * 0.55 + head_r * 2],
                 fill=fill, outline=outline, width=3)
    body_top = cy - size * 0.55 + head_r * 2 - 4
    draw.pieslice([cx - size * 0.55, body_top, cx + size * 0.55, body_top + size * 1.1],
                  180, 360, fill=fill, outline=outline, width=3)
    if defensive:
        pw, ph = size * 0.42, size * 0.6
        draw.rounded_rectangle([cx - pw / 2, body_top + size * 0.1, cx + pw / 2, body_top + size * 0.1 + ph],
                                radius=8, fill=(3, 10, 20, 255), outline=outline, width=3)


def shadow_stranger(draw, cx, cy, size, color=RED_ALERT, alpha=110):
    fill = (color[0], color[1], color[2], alpha)
    head_r = size * 0.34
    draw.ellipse([cx - head_r, cy - size * 0.6, cx + head_r, cy - size * 0.6 + head_r * 2], fill=fill)
    body_top = cy - size * 0.6 + head_r * 2 - 6
    draw.pieslice([cx - size * 0.62, body_top, cx + size * 0.62, body_top + size * 1.25], 180, 360, fill=fill)


def stranger_eyes_and_rim(draw, cx, cy, size, rim=(255, 160, 70, 150), eye=(255, 200, 130, 220)):
    head_r = size * 0.34
    head_top = cy - size * 0.6
    head_cy = head_top + head_r
    draw.arc([cx - head_r, head_top, cx + head_r, head_top + head_r * 2], 210, 330, fill=rim, width=5)
    for dx in (-head_r * 0.38, head_r * 0.38):
        draw.ellipse([cx + dx - 5, head_cy - 4, cx + dx + 5, head_cy + 4], fill=eye)


def phone_screen_icon(draw, cx, cy, w=260, lines_color=(60, 110, 140, 160)):
    h = w * 1.7
    x0, y0 = cx - w / 2, cy - h / 2
    x1, y1 = cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=34, fill=(6, 30, 46, 230), outline=(70, 150, 180), width=4)
    sx0, sy0, sx1, sy1 = x0 + 14, y0 + 40, x1 - 14, y1 - 34
    draw.rounded_rectangle([sx0, sy0, sx1, sy1], radius=14, fill=(3, 10, 20, 255))
    return sx0, sy0, sx1, sy1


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


def shield_heart_icon(draw, cx, cy, size, outline=CYAN):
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
    heart_icon(draw, cx, cy - size * 0.02, size * 0.5, color=outline, fill=(10, 40, 60, 0))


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


def chart_up_icon(draw, cx, cy, w, h, color=CYAN, fake=False):
    x0, y0 = cx - w / 2, cy - h / 2
    x1, y1 = cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=16, fill=(6, 30, 46, 230), outline=(70, 150, 180), width=3)
    n = 6
    pts = []
    rnd_h = [0.2, 0.32, 0.28, 0.48, 0.4, 0.7]
    for i in range(n):
        px = x0 + 20 + i * (w - 40) / (n - 1)
        py = y1 - 20 - rnd_h[i] * (h - 40)
        pts.append((px, py))
    draw.line(pts, fill=color, width=4, joint="curve")
    for p in pts:
        draw.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=color)
    if fake:
        lock_icon(draw, x1 - 34, y1 - 34, 46, body_fill=(60, 15, 15, 235), outline=RED_ALERT)


# ---------------------------------------------------------------- SLIDE 1
def slide1():
    img, draw = new_canvas(1, glow_pos=(540, 460), glow_color=CYAN, glow_strength=1.1)
    draw_brand_header(img)

    sx0, sy0, sx1, sy1 = phone_screen_icon(draw, 540, 430, w=280)
    heart_icon(draw, 540, sy0 + 190, 90, color=CYAN_BRIGHT, fill=(6, 55, 78, 235))
    shadow_stranger(draw, sx1 - 30, sy0 + 120, 170, color=RED_ALERT, alpha=120)
    stranger_eyes_and_rim(draw, sx1 - 30, sy0 + 120, 170)

    fnt_pill = font(20, bold=True)
    draw_pill(draw, (170, 690, 910, 740), "GOLPE DO AMOR", fnt_pill)

    fnt_title = font(46, bold=True)
    draw_title(draw, 768, [
        ("Amor rápido demais", WHITE, fnt_title),
        ("pode ser", WHITE, fnt_title),
        ("golpe.", CYAN, fnt_title),
    ], line_gap=12)

    draw_panel(draw, (73, 1050, 1007, 1140), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 1072, "Golpe do amor já custou bilhões de dólares no mundo — e cresce com a IA.",
              size=25, color=WHITE, max_width=860, x=110, align="center")

    draw_footer(img, "1/9", cta_text="arraste →")
    img.save(f"{OUT}/slide1.png")


# ---------------------------------------------------------------- SLIDE 2
def slide2():
    img, draw = new_canvas(2, glow_pos=(540, 380), glow_strength=0.9)
    draw_page_tag(draw, "2/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 130, [
        ("Não é ingenuidade.", WHITE, fnt_title),
        ("É indústria.", CYAN, fnt_title),
    ], line_gap=12)

    body_text(draw, 270, "O golpe do amor movimenta bilhões todo ano, em escala global:",
              size=26, color=LIGHT, max_width=860, x=110, align="center")

    cards = [
        ("US$ 1,16 bi", "perdidos com golpe do amor nos EUA só nos 9 primeiros meses de\n2025 — alta de 22% frente ao ano anterior"),
        ("US$ 8,7 bi", "perdidos com fraude de investimento (pig butchering) pelos\namericanos em 2025"),
        ("4 em 10", "brasileiros já foram vítimas de algum tipo de golpe digital"),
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
    src = "Fontes: FTC Consumer Sentinel 2025-2026 · FBI IC3 · Febraban Tech, 2026"
    bbox = draw.textbbox((0, 0), src, font=fnt_src)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 1150), src, font=fnt_src, fill=(150, 165, 180))

    draw_footer(img, "2/9")
    img.save(f"{OUT}/slide2.png")


# ---------------------------------------------------------------- SLIDE 3
def slide3():
    img, draw = new_canvas(3, glow_pos=(540, 420), glow_strength=1.0)
    draw_page_tag(draw, "3/9")

    fnt_title = font(44, bold=True)
    draw_title(draw, 140, [
        ("Não começa com um pedido.", WHITE, fnt_title),
        ("Começa com uma paixão.", CYAN, fnt_title),
    ], line_gap=12)

    y_icons = 440
    xs = [230, 540, 850]
    heart_icon(draw, xs[0], y_icons, 90, color=CYAN, fill=(6, 40, 58, 230))
    chat_bubble_icon(draw, xs[1], y_icons, 200)
    lock_icon(draw, xs[2], y_icons, 130, body_fill=(6, 40, 58, 230), outline=CYAN, shackle_color=CYAN)

    for i in range(len(xs) - 1):
        ax0 = xs[i] + 110
        ax1 = xs[i + 1] - 110
        ay = y_icons
        draw.line([(ax0, ay), (ax1, ay)], fill=(90, 190, 230, 140), width=3)
        draw.polygon([(ax1 - 14, ay - 10), (ax1, ay), (ax1 - 14, ay + 10)], fill=(90, 190, 230, 200))

    labels = ["Perfil atraente", "Amor rápido", "Isolamento"]
    fnt_lab = font(22, bold=True)
    for x, lab in zip(xs, labels):
        bbox = draw.textbbox((0, 0), lab, font=fnt_lab)
        tw = bbox[2] - bbox[0]
        draw.text((x - tw / 2, y_icons + 130), lab, font=fnt_lab, fill=LIGHT)

    draw_panel(draw, (90, 700, 990, 1000), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 730, "Perfil atraente em app de namoro, rede social ou até um \"número errado\" no WhatsApp.",
                  size=25, color=WHITE, max_width=830, x=130)
    y = body_text(draw, y + 14, "Atenção constante, elogios e declarações de amor em poucos dias.",
                  size=25, color=WHITE, max_width=830, x=130)
    body_text(draw, y + 14, "Evita videochamada ao vivo e pede para mudar de aplicativo.",
              size=25, color=CYAN_BRIGHT, max_width=830, x=130)

    draw_footer(img, "3/9")
    img.save(f"{OUT}/slide3.png")


# ---------------------------------------------------------------- SLIDE 4
def slide4():
    img, draw = new_canvas(4, glow_pos=(540, 420), glow_color=RED_ALERT, glow_strength=0.7)
    draw_page_tag(draw, "4/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 130, [
        ("O pedido cresce aos poucos.", WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 190, [
        ("E hoje tem ajuda de IA.", AMBER, font(44, bold=True)),
    ], line_gap=10)

    fx0, fy0, fx1, fy1 = 340, 330, 740, 630
    draw.rounded_rectangle([fx0, fy0, fx1, fy1], radius=20, fill=(6, 40, 58, 230), outline=CYAN, width=4)
    person_silhouette(draw, (fx0 + fx1) / 2, fy1 - 50, 150, fill=(6, 55, 78, 235), outline=CYAN_BRIGHT)

    fnt_tag = font(22, bold=True)
    draw_pill(draw, (fx1 - 190, fy0 - 62, fx1 + 10, fy0 - 18), "VOZ CLONADA", fnt_tag,
              fill=(70, 15, 15, 230), border=RED_ALERT, text_fill=(255, 190, 180))
    for i in range(3):
        yy = fy0 + 60 + i * 60
        draw.line([(fx1 - 10, yy), (fx1 + 40, yy + 30)], fill=(255, 100, 90, 140), width=3)

    draw_panel(draw, (90, 700, 990, 1000), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 730,
                  "Depois da confiança, surge a crise (doença, prisão, taxa alfandegária) ou a "
                  "\"oportunidade\" de investir em criptomoeda.",
                  size=24, color=WHITE, max_width=830, x=130, align="center")
    body_text(draw, y + 18,
              "Vozes clonadas com 3 segundos de áudio e deepfake em chamada já tornam o golpe "
              "quase indetectável.",
              size=24, color=AMBER_SOFT, max_width=830, x=130, align="center")

    draw_footer(img, "4/9")
    img.save(f"{OUT}/slide4.png")


# ---------------------------------------------------------------- SLIDE 5
def slide5():
    img, draw = new_canvas(5, glow_pos=(540, 380), glow_color=AMBER_SOFT, glow_strength=0.8)
    draw_page_tag(draw, "5/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 120, [
        ("Sinais de alerta", WHITE, fnt_title),
        ("no relacionamento online", AMBER, fnt_title),
    ], line_gap=10)

    items = [
        "Declarações de amor muito rápidas, em dias ou poucas semanas.",
        "Recusa sistemática de videochamada ao vivo (ou câmera que \"trava\").",
        "Nunca aceita se encontrar pessoalmente — sempre uma desculpa nova.",
        "Menciona emergência financeira, taxa alfandegária ou herança presa.",
        "Sugere \"investimento\" em criptomoeda com lucro garantido.",
    ]
    y = 300
    for item in items:
        triangle_warn_icon(draw, 150, y + 26, 26, color=AMBER)
        y = body_text(draw, y, item, size=27, color=WHITE, max_width=760, x=200, spacing=8)
        y += 50

    draw_panel(draw, (90, y + 10, 990, y + 190), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, y + 40,
              "Nenhum sinal isolado é prova absoluta. Mas vários juntos merecem atenção.",
              size=26, color=CYAN_BRIGHT, max_width=820, x=130, align="center")

    draw_footer(img, "5/9")
    img.save(f"{OUT}/slide5.png")


# ---------------------------------------------------------------- SLIDE 6
def slide6():
    img, draw = new_canvas(6, glow_pos=(540, 380), glow_color=AMBER_SOFT, glow_strength=0.8)
    draw_page_tag(draw, "6/9")

    fnt_title = font(40, bold=True)
    draw_title(draw, 120, [
        ("Pig butchering:", WHITE, fnt_title),
        ("quando o amor vira investimento", AMBER, font(34, bold=True)),
    ], line_gap=10)

    chart_up_icon(draw, 540, 470, 620, 320, color=CYAN_BRIGHT, fake=True)

    draw_panel(draw, (90, 720, 990, 1030), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 755,
                  "A vítima é levada a uma plataforma falsa de cripto, onde vê \"lucros\" crescendo.",
                  size=25, color=WHITE, max_width=800, x=130, align="center")
    y = body_text(draw, y + 10,
                  "Isso convence a investir cada vez mais — até contrair empréstimo.",
                  size=25, color=WHITE, max_width=800, x=130, align="center")
    body_text(draw, y + 10,
              "Ao tentar sacar: taxas fictícias ou conta bloqueada.",
              size=25, color=AMBER_SOFT, max_width=800, x=130, align="center")

    draw_footer(img, "6/9")
    img.save(f"{OUT}/slide6.png")


# ---------------------------------------------------------------- SLIDE 7
def slide7():
    img, draw = new_canvas(7, glow_pos=(540, 380), glow_strength=1.0)
    draw_page_tag(draw, "7/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 120, [
        ("Regra principal:", WHITE, fnt_title),
        ("pare, observe, confirme.", CYAN, fnt_title),
    ], line_gap=10)

    shield_heart_icon(draw, 870, 230, 90, outline=CYAN_BRIGHT)

    checklist = [
        "Pare: nunca decida sobre dinheiro sob pressão emocional.",
        "Observe: busca reversa de imagem das fotos do perfil.",
        "Confirme: peça videochamada espontânea com um gesto específico.",
        "Nunca envie dinheiro, Pix, cartão-presente ou dados bancários.",
        "Converse com alguém de confiança antes de decidir.",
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
    src = "Se ninguém de confiança te viu falar dessa pessoa, pare antes de transferir qualquer valor."
    body_text(draw, y + 40, src, size=22, color=CYAN_SOFT, max_width=820, x=130, align="center")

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
        ("Interrompa o contato agora. Não envie mais dinheiro.", "stop"),
        ("Contate o banco; se foi Pix, pergunte sobre o MED.", "bank"),
        ("Reúna provas: prints, perfil, chave Pix, comprovantes.", "magnifier"),
        ("Registre B.O. em delegacia de crimes cibernéticos.", "phone"),
    ]
    y0 = 340
    row_h = 220
    for i, (text, icon) in enumerate(steps):
        cy = y0 + i * row_h
        numbered_circle(draw, 150, cy + 30, 48, i + 1)
        if icon == "stop":
            stop_hand_icon(draw, 270, cy + 30, 78, color=RED_ALERT)
        elif icon == "bank":
            draw.rounded_rectangle([228, cy + 10, 312, cy + 66], radius=6,
                                    fill=(6, 40, 58, 230), outline=CYAN, width=3)
            draw.polygon([(228, cy + 10), (270, cy - 20), (312, cy + 10)],
                         fill=(6, 40, 58, 230), outline=CYAN)
            for lx in (240, 258, 276, 294):
                draw.line([(lx, cy + 18), (lx, cy + 58)], fill=CYAN, width=4)
        elif icon == "magnifier":
            magnifier_icon(draw, 265, cy + 20, 30, color=CYAN)
        elif icon == "phone":
            draw.rounded_rectangle([242, cy - 14, 296, cy + 74], radius=10,
                                    fill=(6, 40, 58, 230), outline=CYAN, width=3)
            draw.ellipse([263, cy + 54, 275, cy + 66], fill=CYAN)
        body_text(draw, cy + 6, text, size=26, color=WHITE, max_width=630, x=350, spacing=7)
        if i < len(steps) - 1:
            draw.line([(150, cy + 90), (150, cy + row_h - 10)], fill=(60, 110, 140, 130), width=3)

    draw_footer(img, "8/9")
    img.save(f"{OUT}/slide8.png")


# ---------------------------------------------------------------- SLIDE 9
def slide9():
    img, draw = new_canvas(9, glow_pos=(540, 850), glow_strength=1.1)
    draw_page_tag(draw, "9/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 150, [
        ("Solidão é humana.", WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 210, [
        ("Golpe é crime.", CYAN, font(44, bold=True)),
    ], line_gap=10)

    draw_panel(draw, (100, 420, 980, 610), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 450,
              "A culpa nunca é da vítima. O golpe do amor é desenhado profissionalmente por "
              "operações criminosas organizadas para enganar pessoas emocionalmente saudáveis.",
              size=25, color=WHITE, max_width=800, x=140, align="center")

    fnt_pill = font(21, bold=True)
    draw_pill(draw, (110, 700, 970, 758), "SALVE ESTE POST E ENVIE PARA ALGUÉM QUE VOCÊ AMA", fnt_pill)

    paste_logo(img, 540, 880, 120)
    fnt_sig = font(26, bold=True)
    sig = "Guia Cibernético — proteja quem você ama."
    bbox = draw.textbbox((0, 0), sig, font=fnt_sig)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 960), sig, font=fnt_sig, fill=LIGHT)

    fnt_micro = font(20)
    micro = "MED (Pix) · Delegacia Eletrônica · StopNCII.org"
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
