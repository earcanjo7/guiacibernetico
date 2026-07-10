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


def controller_icon(draw, cx, cy, w, color=CYAN, fill=(6, 40, 58, 230)):
    h = w * 0.55
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=h * 0.5, fill=fill, outline=color, width=3)
    draw.ellipse([cx - h * 0.55, cy - h * 0.3, cx - h * 0.15, cy + h * 0.3], fill=fill, outline=color, width=3)
    draw.ellipse([cx + h * 0.15, cy - h * 0.3, cx + h * 0.55, cy + h * 0.3], fill=fill, outline=color, width=3)
    # d-pad (left stick area)
    lx, ly = cx - h * 0.35, cy
    draw.line([(lx - 10, ly), (lx + 10, ly)], fill=color, width=4)
    draw.line([(lx, ly - 10), (lx, ly + 10)], fill=color, width=4)
    # buttons (right area)
    rx, ry = cx + h * 0.35, cy
    for ang in (0, 90, 180, 270):
        bx = rx + 12 * math.cos(math.radians(ang))
        by = ry + 12 * math.sin(math.radians(ang))
        draw.ellipse([bx - 4, by - 4, bx + 4, by + 4], outline=color, width=2)


def person_silhouette(draw, cx, cy, size, fill=(6, 40, 58, 230), outline=CYAN, defensive=False):
    head_r = size * 0.32
    draw.ellipse([cx - head_r, cy - size * 0.55, cx + head_r, cy - size * 0.55 + head_r * 2],
                 fill=fill, outline=outline, width=3)
    body_top = cy - size * 0.55 + head_r * 2 - 4
    draw.pieslice([cx - size * 0.55, body_top, cx + size * 0.55, body_top + size * 1.1],
                  180, 360, fill=fill, outline=outline, width=3)
    if defensive:
        # phone held close to chest, arms slightly curled
        pw, ph = size * 0.42, size * 0.6
        draw.rounded_rectangle([cx - pw / 2, body_top + size * 0.1, cx + pw / 2, body_top + size * 0.1 + ph],
                                radius=8, fill=(3, 10, 20, 255), outline=outline, width=3)


def shadow_stranger(draw, cx, cy, size, color=RED_ALERT, alpha=110):
    fill = (color[0], color[1], color[2], alpha)
    head_r = size * 0.34
    draw.ellipse([cx - head_r, cy - size * 0.6, cx + head_r, cy - size * 0.6 + head_r * 2], fill=fill)
    body_top = cy - size * 0.6 + head_r * 2 - 6
    draw.pieslice([cx - size * 0.62, body_top, cx + size * 0.62, body_top + size * 1.25], 180, 360, fill=fill)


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
    # thumb
    draw.rounded_rectangle([px0 - size * 0.16, py0 + palm_h * 0.15, px0 + 4, py0 + palm_h * 0.55],
                            radius=finger_w * 0.4, fill=fill, outline=color, width=3)


def shield_gear_icon(draw, cx, cy, size, outline=CYAN):
    shield_icon(draw, cx, cy, size, outline=outline, fill=(8, 50, 70, 160), check=False)
    gx, gy, gr = cx + size * 0.42, cy + size * 0.4, size * 0.26
    draw.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(3, 12, 28, 255), outline=outline, width=3)
    for ang in range(0, 360, 45):
        x1p = gx + gr * 1.35 * math.cos(math.radians(ang))
        y1p = gy + gr * 1.35 * math.sin(math.radians(ang))
        x2p = gx + gr * 1.7 * math.cos(math.radians(ang))
        y2p = gy + gr * 1.7 * math.sin(math.radians(ang))
        draw.line([(x1p, y1p), (x2p, y2p)], fill=outline, width=4)
    draw.ellipse([gx - gr * 0.4, gy - gr * 0.4, gx + gr * 0.4, gy + gr * 0.4], outline=outline, width=3)


# ---------------------------------------------------------------- SLIDE 1
def slide1():
    img, draw = new_canvas(1, glow_pos=(540, 460), glow_color=CYAN, glow_strength=1.1)
    draw_brand_header(img)

    sx0, sy0, sx1, sy1 = phone_screen_icon(draw, 540, 430, w=280)
    person_silhouette(draw, 540, sy1 - 90, 150, fill=(6, 55, 78, 235), outline=CYAN_BRIGHT)
    shadow_stranger(draw, sx1 - 30, sy0 + 120, 170, color=RED_ALERT, alpha=120)

    fnt_pill = font(20, bold=True)
    draw_pill(draw, (170, 690, 910, 740), "ALICIAMENTO INFANTIL ONLINE", fnt_pill)

    fnt_title = font(46, bold=True)
    draw_title(draw, 768, [
        ('O "amigo" do jogo', WHITE, fnt_title),
        ("pode não ter a idade", WHITE, fnt_title),
        ("que diz ter.", CYAN, fnt_title),
    ], line_gap=12)

    draw_panel(draw, (73, 1050, 1007, 1140), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 1072, "Hoje o ECA completa 36 anos. Essa proteção também vale dentro do celular.",
              size=25, color=WHITE, max_width=860, x=110, align="center")

    draw_footer(img, "1/9", cta_text="arraste →")
    img.save(f"{OUT}/slide1.png")


# ---------------------------------------------------------------- SLIDE 1 · VERSÃO 2 (mais ilustrativa)
def chair_back_icon(draw, cx, cy, w, h, outline=(70, 120, 145), fill=(4, 16, 26, 235)):
    back_w = w
    back_h = h
    x0, y0 = cx - back_w / 2, cy - back_h
    x1, y1 = cx + back_w / 2, cy + h * 0.12
    draw.rounded_rectangle([x0, y0, x1, y1], radius=back_w * 0.16, fill=fill, outline=outline, width=5)
    # leather/tufted seams
    for i in (1, 2):
        lx = x0 + (x1 - x0) * i / 3
        draw.line([(lx, y0 + 20), (lx, y1 - 10)], fill=(*outline, 120) if len(outline) == 3 else outline, width=2)
    arm_w = w * 0.15
    arm_h = h * 0.5
    draw.rounded_rectangle([x0 - arm_w * 0.85, cy - arm_h, x0 + arm_w * 0.25, cy + h * 0.12],
                            radius=arm_w * 0.4, fill=fill, outline=outline, width=4)
    draw.rounded_rectangle([x1 - arm_w * 0.25, cy - arm_h, x1 + arm_w * 0.85, cy + h * 0.12],
                            radius=arm_w * 0.4, fill=fill, outline=outline, width=4)


def child_hair_and_phone(draw, cx, cy, size, outline=CYAN_BRIGHT, fill=(9, 48, 68, 235)):
    """Decorates a person_silhouette(cx, cy, size) with tousled hair and a phone held up, seen from behind."""
    head_r = size * 0.32
    head_top = cy - size * 0.55
    head_cy = head_top + head_r
    for dx, dy in [(-0.65, -1.15), (-0.22, -1.35), (0.2, -1.35), (0.62, -1.1)]:
        bx, by = cx + dx * head_r, head_cy + dy * head_r
        draw.line([(cx + dx * head_r * 0.55, head_top + head_r * 0.15), (bx, by)], fill=outline, width=5)

    shoulder_top = cy - size * 0.55 + head_r * 2 - 4
    phone_w, phone_h = size * 0.32, size * 0.40
    px = cx
    py0 = shoulder_top + size * 0.14
    py1 = py0 + phone_h
    for r, a in [(50, 18), (32, 30), (16, 48)]:
        draw.rounded_rectangle(
            [px - phone_w / 2 - r * 0.25, py0 - r * 0.25, px + phone_w / 2 + r * 0.25, py1 + r * 0.25],
            radius=16, fill=(90, 210, 255, a))
    draw.rounded_rectangle([px - phone_w / 2, py0, px + phone_w / 2, py1], radius=8,
                            fill=(4, 8, 14, 255), outline=CYAN, width=3)
    draw.rounded_rectangle([px - phone_w / 2 + 5, py0 + 7, px + phone_w / 2 - 5, py1 - 7], radius=4,
                            fill=(60, 190, 230, 210))
    # hands gripping the sides
    hand_r = size * 0.055
    for s in (-1, 1):
        hx = px + s * (phone_w / 2 + hand_r * 0.4)
        draw.ellipse([hx - hand_r, py0 + phone_h * 0.3 - hand_r, hx + hand_r, py0 + phone_h * 0.3 + hand_r],
                     fill=fill, outline=outline, width=3)


def stranger_eyes_and_rim(draw, cx, cy, size, rim=(255, 160, 70, 150), eye=(255, 200, 130, 220)):
    """Decorates a shadow_stranger(cx, cy, size) with a faint rim-light and unsettling eye glints."""
    head_r = size * 0.34
    head_top = cy - size * 0.6
    head_cy = head_top + head_r
    draw.arc([cx - head_r, head_top, cx + head_r, head_top + head_r * 2], 210, 330, fill=rim, width=5)
    for dx in (-head_r * 0.38, head_r * 0.38):
        draw.ellipse([cx + dx - 5, head_cy - 4, cx + dx + 5, head_cy + 4], fill=eye)


def slide1_ver2():
    img, draw = new_canvas(1, glow_pos=(540, 940), glow_color=CYAN, glow_strength=0.5)
    draw_brand_header(img)

    # --- background plane: the stranger, looming in the dark, out of focus ---
    stranger_cx, stranger_cy, stranger_size = 750, 355, 300
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    shadow_stranger(odraw, stranger_cx, stranger_cy, stranger_size, color=RED_ALERT, alpha=140)
    stranger_eyes_and_rim(odraw, stranger_cx, stranger_cy, stranger_size)
    # faint glitch slivers near the face — a mask pretending to be someone else
    for i in range(4):
        yy = stranger_cy - 60 + i * 22
        odraw.line([(stranger_cx + 40, yy), (stranger_cx + 66, yy + 12)], fill=(255, 150, 100, 100), width=3)
    overlay = overlay.filter(ImageFilter.GaussianBlur(10))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(img, "RGBA")

    # --- foreground plane: the child, sharp, back turned, playing on the phone ---
    child_cx, child_cy, child_size = 400, 700, 260

    # contact-shadow to ground the chair
    draw.ellipse([child_cx - 170, child_cy + 195, child_cx + 150, child_cy + 240], fill=(0, 0, 0, 90))
    chair_back_icon(draw, child_cx, child_cy + 150, 300, 330)
    person_silhouette(draw, child_cx, child_cy, child_size, fill=(9, 48, 68, 235), outline=CYAN_BRIGHT)
    child_hair_and_phone(draw, child_cx, child_cy, child_size)

    fnt_pill = font(20, bold=True)
    draw_pill(draw, (170, 895, 910, 945), "ALICIAMENTO INFANTIL ONLINE", fnt_pill)

    fnt_title = font(46, bold=True)
    draw_title(draw, 975, [
        ('O "amigo" do jogo', WHITE, fnt_title),
        ("pode não ter a idade", WHITE, fnt_title),
        ("que diz ter.", CYAN, fnt_title),
    ], line_gap=12)

    draw_panel(draw, (73, 1197, 1007, 1255), fill=(3, 12, 28, 220), border=(20, 100, 130), radius=20)
    body_text(draw, 1212, "Hoje o ECA completa 36 anos. Essa proteção também vale dentro do celular.",
              size=22, color=WHITE, max_width=860, x=110, align="center")

    draw_footer(img, "1/9", cta_text="arraste →")
    img.save(f"{OUT}/slide1-ver2.png")


# ---------------------------------------------------------------- SLIDE 2
def slide2():
    img, draw = new_canvas(2, glow_pos=(540, 380), glow_strength=0.9)
    draw_page_tag(draw, "2/9")

    fnt_title = font(44, bold=True)
    draw_title(draw, 130, [
        ("Não é um caso isolado.", WHITE, fnt_title),
        ("É rotina.", CYAN, fnt_title),
    ], line_gap=12)

    body_text(draw, 270, "Dados sobre violência sexual digital contra crianças e adolescentes no Brasil:",
              size=26, color=LIGHT, max_width=860, x=110, align="center")

    cards = [
        ("1 em cada 5", "crianças e adolescentes de 12 a 17 anos já sofreu violência sexual\nfacilitada pela tecnologia em 1 ano (~3 milhões de vítimas)"),
        ("64%", "de tudo que chega ao canal nacional de denúncias de crimes na internet\né sobre abuso e exploração sexual infantil"),
        ("34%", "das vítimas não contaram para ninguém sobre o que sofreram"),
    ]
    cy0 = 400
    card_h = 220
    for i, (num, desc) in enumerate(cards):
        y0 = cy0 + i * (card_h + 24)
        draw_panel(draw, (110, y0, 970, y0 + card_h), fill=PANEL_BG, border=PANEL_BORDER, radius=20)
        fnt_num = font(56, bold=True)
        draw.text((150, y0 + 30), num, font=fnt_num, fill=CYAN_BRIGHT)
        body_text(draw, y0 + 110, desc, size=23, color=LIGHT, max_width=780, x=150, spacing=6)

    fnt_src = font(20)
    src = "Fontes: UNICEF/ECPAT/INTERPOL (Disrupting Harm) · SaferNet Brasil, 2025"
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
        ("Começa com uma amizade.", CYAN, fnt_title),
    ], line_gap=12)

    y_icons = 440
    xs = [230, 540, 850]
    controller_icon(draw, xs[0], y_icons, 200)
    chat_bubble_icon(draw, xs[1], y_icons, 200)
    lock_icon(draw, xs[2], y_icons, 130, body_fill=(6, 40, 58, 230), outline=CYAN, shackle_color=CYAN)

    for i in range(len(xs) - 1):
        ax0 = xs[i] + 110
        ax1 = xs[i + 1] - 110
        ay = y_icons
        draw.line([(ax0, ay), (ax1, ay)], fill=(90, 190, 230, 140), width=3)
        draw.polygon([(ax1 - 14, ay - 10), (ax1, ay), (ax1 - 14, ay + 10)], fill=(90, 190, 230, 200))

    labels = ["Jogo online", "Conversa privada", "Isolamento"]
    fnt_lab = font(22, bold=True)
    for x, lab in zip(xs, labels):
        bbox = draw.textbbox((0, 0), lab, font=fnt_lab)
        tw = bbox[2] - bbox[0]
        draw.text((x - tw / 2, y_icons + 130), lab, font=fnt_lab, fill=LIGHT)

    draw_panel(draw, (90, 700, 990, 1000), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 730, "Perfil falso em jogos populares, Instagram ou TikTok.",
                  size=26, color=WHITE, max_width=830, x=130)
    y = body_text(draw, y + 14, "Elogios, presentes e moedas de jogo para conquistar confiança.",
                  size=26, color=WHITE, max_width=830, x=130)
    body_text(draw, y + 14, '"Vamos conversar em outro lugar, só nós dois."',
              size=26, color=CYAN_BRIGHT, max_width=830, x=130)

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
    draw_pill(draw, (fx1 - 210, fy0 - 62, fx1 + 10, fy0 - 18), "IMAGEM ALTERADA", fnt_tag,
              fill=(70, 15, 15, 230), border=RED_ALERT, text_fill=(255, 190, 180))
    for i in range(3):
        yy = fy0 + 60 + i * 60
        draw.line([(fx1 - 10, yy), (fx1 + 40, yy + 30)], fill=(255, 100, 90, 140), width=3)

    draw_panel(draw, (90, 700, 990, 1000), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 730,
                  "Depois da confiança, vem o pedido de foto — e pressão ou ameaça se a criança recusa.",
                  size=25, color=WHITE, max_width=830, x=130, align="center")
    body_text(draw, y + 18,
              "Criminosos já usam IA para criar imagens falsas (deepfake) a partir de uma "
              "simples foto de rosto, sem precisar de nenhuma imagem íntima real.",
              size=25, color=AMBER_SOFT, max_width=830, x=130, align="center")

    draw_footer(img, "4/9")
    img.save(f"{OUT}/slide4.png")


# ---------------------------------------------------------------- SLIDE 5
def slide5():
    img, draw = new_canvas(5, glow_pos=(540, 380), glow_color=AMBER_SOFT, glow_strength=0.8)
    draw_page_tag(draw, "5/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 120, [
        ("Sinais de alerta:", WHITE, fnt_title),
        ("em quem se aproxima", AMBER, fnt_title),
    ], line_gap=10)

    items = [
        "Interesse incomum ou generoso demais por uma criança/adolescente.",
        "Presentes, dinheiro ou moedas de jogo sem motivo.",
        "Pede para mudar a conversa para outro aplicativo.",
        'Pede segredo: "não conta pra ninguém".',
        "Insiste ou ameaça diante de qualquer recusa.",
    ]
    y = 320
    for item in items:
        triangle_warn_icon(draw, 150, y + 26, 26, color=AMBER)
        y = body_text(draw, y, item, size=28, color=WHITE, max_width=760, x=200, spacing=8)
        y += 56

    draw_panel(draw, (90, y + 10, 990, y + 220), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, y + 45,
              "Nenhum sinal isolado é prova absoluta. Mas vários juntos merecem atenção e conversa.",
              size=27, color=CYAN_BRIGHT, max_width=820, x=130, align="center")

    draw_footer(img, "5/9")
    img.save(f"{OUT}/slide5.png")


# ---------------------------------------------------------------- SLIDE 6
def slide6():
    img, draw = new_canvas(6, glow_pos=(540, 380), glow_color=AMBER_SOFT, glow_strength=0.8)
    draw_page_tag(draw, "6/9")

    fnt_title = font(40, bold=True)
    draw_title(draw, 120, [
        ("Sinais de alerta:", WHITE, fnt_title),
        ("na criança ou adolescente", AMBER, fnt_title),
    ], line_gap=10)

    person_silhouette(draw, 540, 470, 220, fill=(6, 55, 78, 235), outline=CYAN_BRIGHT, defensive=True)

    items = [
        "Esconde o celular ou apaga conversas com frequência incomum.",
        "Recebe presentes sem explicação.",
        "Isolamento, ansiedade, mudança de humor repentina.",
        'Fala de um "amigo" da internet, mas evita dar detalhes.',
    ]
    draw_panel(draw, (90, 720, 990, 1060), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = 758
    for item in items:
        triangle_warn_icon(draw, 140, y + 16, 18, color=AMBER)
        y = body_text(draw, y - 4, item, size=25, color=WHITE, max_width=780, x=175, spacing=6)
        y += 24

    body_text(draw, y + 6, "Mudança de comportamento pede conversa, não punição.",
              size=24, color=CYAN_BRIGHT, max_width=780, x=175, align="left")

    draw_footer(img, "6/9")
    img.save(f"{OUT}/slide6.png")


# ---------------------------------------------------------------- SLIDE 7
def slide7():
    img, draw = new_canvas(7, glow_pos=(540, 380), glow_strength=1.0)
    draw_page_tag(draw, "7/9")

    fnt_title = font(44, bold=True)
    draw_title(draw, 120, [
        ("Proteção começa", WHITE, fnt_title),
        ("antes do golpe", CYAN, fnt_title),
    ], line_gap=10)

    shield_gear_icon(draw, 870, 230, 90, outline=CYAN_BRIGHT)

    checklist = [
        "Ative os controles parentais do celular, navegador e jogos.",
        "Deixe perfis privados e revise quem pode enviar mensagem direta.",
        "Não exponha nome, escola ou rotina da criança (nada de sharenting).",
        'Converse sem julgamento: "pode me contar qualquer coisa, sem medo".',
        "Cobre das plataformas as ferramentas de supervisão parental — agora é lei.",
    ]
    y = 350
    for item in checklist:
        ccx, ccy = 140, y + 22
        r = 22
        draw.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=(6, 55, 78, 230), outline=CYAN, width=3)
        draw.line([(ccx - 10, ccy), (ccx - 2, ccy + 10), (ccx + 12, ccy - 11)], fill=CYAN_BRIGHT, width=4)
        y = body_text(draw, y, item, size=27, color=WHITE, max_width=760, x=190, spacing=7)
        y += 46

    draw_panel(draw, (90, y + 10, 990, y + 150), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    fnt_src = font(23, bold=True)
    src = "ECA Digital — Lei nº 15.211/2025, em vigor desde 17/03/2026"
    body_text(draw, y + 55, src, size=23, color=CYAN_SOFT, max_width=820, x=130, align="center")

    draw_footer(img, "7/9")
    img.save(f"{OUT}/slide7.png")


# ---------------------------------------------------------------- SLIDE 8
def slide8():
    img, draw = new_canvas(8, glow_pos=(540, 380), glow_strength=1.0)
    draw_page_tag(draw, "8/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 120, [
        ("Já aconteceu?", WHITE, fnt_title),
        ("A ordem importa.", CYAN, fnt_title),
    ], line_gap=10)

    steps = [
        ("Não culpe a criança ou adolescente.", "hand"),
        ("Não apague nada — prints e conversas são prova.", "magnifier"),
        ("Corte o contato. Não negocie com o criminoso.", "stop"),
        ("Denuncie: SaferNet (new.safernet.org.br) ou Disque 100.", "phone"),
    ]
    y0 = 340
    row_h = 220
    for i, (text, icon) in enumerate(steps):
        cy = y0 + i * row_h
        numbered_circle(draw, 150, cy + 30, 48, i + 1)
        if icon == "hand":
            person_silhouette(draw, 270, cy + 30, 78, fill=(6, 55, 78, 200), outline=CYAN_SOFT)
        elif icon == "magnifier":
            magnifier_icon(draw, 265, cy + 20, 30, color=CYAN)
        elif icon == "stop":
            stop_hand_icon(draw, 270, cy + 30, 78, color=RED_ALERT)
        elif icon == "phone":
            draw.rounded_rectangle([242, cy - 14, 296, cy + 74], radius=10,
                                    fill=(6, 40, 58, 230), outline=CYAN, width=3)
            draw.ellipse([263, cy + 54, 275, cy + 66], fill=CYAN)
        body_text(draw, cy + 6, text, size=27, color=WHITE, max_width=630, x=350, spacing=7)
        if i < len(steps) - 1:
            draw.line([(150, cy + 90), (150, cy + row_h - 10)], fill=(60, 110, 140, 130), width=3)

    draw_footer(img, "8/9")
    img.save(f"{OUT}/slide8.png")


# ---------------------------------------------------------------- SLIDE 9
def slide9():
    img, draw = new_canvas(9, glow_pos=(540, 850), glow_strength=1.1)
    draw_page_tag(draw, "9/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 140, [
        ("O ECA tem 36 anos.", WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 200, [
        ("A proteção que ele promete", CYAN, font(38, bold=True)),
        ("vale também no celular.", CYAN, font(38, bold=True)),
    ], line_gap=10)

    draw_panel(draw, (100, 420, 980, 610), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 450,
              "A defesa mais forte não é vigiar o tempo todo — é uma relação de confiança "
              "em que seu filho sabe que pode contar qualquer coisa, sem ser culpado.",
              size=26, color=WHITE, max_width=800, x=140, align="center")

    fnt_pill = font(23, bold=True)
    draw_pill(draw, (140, 700, 940, 758), "SALVE ESTE POST E ENVIE PARA ALGUÉM DA SUA FAMÍLIA", fnt_pill)

    paste_logo(img, 540, 880, 120)
    fnt_sig = font(26, bold=True)
    sig = "Guia Cibernético — proteja quem você ama."
    bbox = draw.textbbox((0, 0), sig, font=fnt_sig)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 960), sig, font=fnt_sig, fill=LIGHT)

    fnt_micro = font(21)
    micro = "Disque 100 · SaferNet (new.safernet.org.br)"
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
