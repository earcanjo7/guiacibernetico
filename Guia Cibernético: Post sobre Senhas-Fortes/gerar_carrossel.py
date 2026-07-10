import sys
import os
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


# ---------------------------------------------------------------- SLIDE 1
def slide1():
    img, draw = new_canvas(1, glow_pos=(540, 470), glow_strength=1.2)
    draw_brand_header(img)

    cx, cy = 540, 470
    lock_icon(draw, cx - 90, cy, 186, body_fill=(60, 34, 20, 210), outline=AMBER_SOFT,
               shackle_color=(150, 90, 40), cracked=True)
    lock_icon(draw, cx + 90, cy, 186, body_fill=(6, 40, 58, 230), outline=CYAN, shackle_color=CYAN)
    shield_icon(draw, cx + 90, cy + 8, 66, outline=CYAN_BRIGHT, fill=(8, 50, 70, 120), check=True)

    fnt_pill = font(20, bold=True)
    draw_pill(draw, (150, 648, 930, 698), "MUITAS INVASÕES COMEÇAM COM SENHA FRACA OU REPETIDA", fnt_pill)

    fnt_title = font(52, bold=True)
    draw_title(draw, 726, [
        ("Sua senha protege você...", WHITE, fnt_title),
        ("ou entrega tudo de bandeja?", CYAN, fnt_title),
    ], line_gap=18)

    draw_panel(draw, (73, 1010, 1007, 1130), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    fnt_cta = font(27, bold=True)
    draw_paragraph(draw, (110, 1040), "Arraste e descubra por que", fnt_cta, WHITE, 860, spacing=8, align="center")
    text2 = '"Brasil@2026" não é uma senha segura →'
    bbox = draw.textbbox((0, 0), text2, font=fnt_cta)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 1080), text2, font=fnt_cta, fill=CYAN_BRIGHT)

    draw_footer(img, "1/9", cta_text="arraste →")
    img.save(f"{OUT}/slide1.png")


# ---------------------------------------------------------------- SLIDE 2
def phone_alert_icon(draw, cx, cy, w=260):
    h = w * 1.7
    x0, y0 = cx - w / 2, cy - h / 2
    x1, y1 = cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=34, fill=(6, 30, 46, 230), outline=(70, 150, 180), width=4)
    sx0, sy0, sx1, sy1 = x0 + 14, y0 + 46, x1 - 14, y1 - 40
    draw.rounded_rectangle([sx0, sy0, sx1, sy1], radius=14, fill=(3, 10, 20, 255))
    # notification bar
    nb_y0 = sy0 + 24
    nb_y1 = nb_y0 + 110
    draw.rounded_rectangle([sx0 + 12, nb_y0, sx1 - 12, nb_y1], radius=16, fill=(70, 40, 15, 235),
                            outline=AMBER, width=2)
    # triangle alert
    tri_cx, tri_cy = sx0 + 60, (nb_y0 + nb_y1) / 2
    r = 26
    draw.polygon([(tri_cx, tri_cy - r), (tri_cx - r * 0.9, tri_cy + r * 0.7), (tri_cx + r * 0.9, tri_cy + r * 0.7)],
                 outline=AMBER, width=4)
    draw.line([(tri_cx, tri_cy - 6), (tri_cx, tri_cy + 8)], fill=AMBER, width=4)
    draw.ellipse([tri_cx - 2, tri_cy + 14, tri_cx + 2, tri_cy + 18], fill=AMBER)
    for i, wfrac in enumerate([0.5, 0.36]):
        ly = (nb_y0 + nb_y1) / 2 - 14 + i * 26
        draw.line([sx0 + 110, ly, sx0 + 110 + (sx1 - sx0 - 130) * wfrac, ly], fill=(255, 224, 170, 200), width=6)
    # bottom fake text lines (screen content)
    for i in range(4):
        ly = nb_y1 + 40 + i * 34
        wfrac = [0.7, 0.5, 0.62, 0.4][i]
        draw.line([sx0 + 14, ly, sx0 + 14 + (sx1 - sx0 - 28) * wfrac, ly], fill=(60, 110, 140, 160), width=8)
    # home indicator
    draw.rounded_rectangle([cx - 40, y1 - 20, cx + 40, y1 - 12], radius=4, fill=(70, 150, 180))


def slide2():
    img, draw = new_canvas(2, glow_pos=(540, 430), glow_color=AMBER_SOFT, glow_strength=0.7)
    draw_page_tag(draw, "2/9")
    phone_alert_icon(draw, 540, 470)

    fnt_title = font(46, bold=True)
    y = draw_title(draw, 800, [
        ('Você já recebeu aquele aviso:', WHITE, fnt_title),
    ], line_gap=10)
    fnt_title2 = font(46, bold=True)
    y = draw_title(draw, y + 4, [
        ('"Tentaram entrar na sua conta"?', CYAN, fnt_title2),
    ], line_gap=10)

    body_text(draw, y + 40,
               "Ou conhece alguém que perdeu WhatsApp, e-mail, Instagram ou acesso ao banco "
               "por causa de uma senha fácil?",
               size=30, color=LIGHT, max_width=860, x=110, align="center")
    body_text(draw, y + 190,
               "Senha parece detalhe pequeno. Na prática, é a primeira porta entre sua vida "
               "digital e o criminoso.",
               size=30, color=WHITE, max_width=860, x=110, align="center")

    draw_footer(img, "2/9")
    img.save(f"{OUT}/slide2.png")


# ---------------------------------------------------------------- SLIDE 3
def small_icon_envelope(draw, cx, cy, s):
    x0, y0, x1, y1 = cx - s, cy - s * 0.7, cx + s, cy + s * 0.7
    draw.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=(6, 40, 58, 230), outline=CYAN, width=3)
    draw.line([(x0, y0), (cx, cy + s * 0.15), (x1, y0)], fill=CYAN, width=3)


def small_icon_bank(draw, cx, cy, s):
    draw.polygon([(cx - s, cy - s * 0.5), (cx, cy - s * 1.1), (cx + s, cy - s * 0.5)],
                 fill=(6, 40, 58, 230), outline=CYAN)
    draw.rectangle([cx - s, cy - s * 0.5, cx + s, cy + s * 0.6], fill=(6, 40, 58, 230), outline=CYAN, width=2)
    for i in range(4):
        lx = cx - s * 0.7 + i * (s * 1.4 / 3)
        draw.line([(lx, cy - s * 0.4), (lx, cy + s * 0.5)], fill=CYAN, width=3)


def small_icon_profile(draw, cx, cy, s):
    draw.ellipse([cx - s * 0.5, cy - s * 0.9, cx + s * 0.5, cy - s * 0.1], fill=(6, 40, 58, 230), outline=CYAN, width=3)
    draw.arc([cx - s, cy - s * 0.1, cx + s, cy + s * 1.1], 200, 340, fill=CYAN, width=5)
    draw.pieslice([cx - s, cy + s * 0.1, cx + s, cy + s * 1.3], 180, 360, fill=(6, 40, 58, 230), outline=CYAN)


def slide3():
    img, draw = new_canvas(3, glow_pos=(540, 400), glow_strength=0.9)
    draw_page_tag(draw, "3/9")

    fnt_title = font(46, bold=True)
    draw_title(draw, 150, [
        ("Como o criminoso descobre", WHITE, fnt_title),
        ("sua senha de verdade", CYAN, fnt_title),
    ], line_gap=12)

    # leak database icon
    dcx, dcy = 540, 400
    for i in range(3):
        yy = dcy - 30 + i * 16
        draw.ellipse([dcx - 70, yy - 14, dcx + 70, yy + 14], outline=CYAN, width=3, fill=(6, 40, 58, 200) if i == 0 else None)
    draw.rectangle([dcx - 70, dcy - 30, dcx + 70, dcy + 30], outline=None, fill=(6, 40, 58, 120))
    for i in range(3):
        yy = dcy - 30 + i * 16
        draw.ellipse([dcx - 70, yy - 14, dcx + 70, yy + 14], outline=CYAN, width=3)

    targets = [(300, 640, small_icon_envelope), (540, 640, small_icon_bank), (780, 640, small_icon_profile)]
    for tx, ty, fn in targets:
        draw.line([(dcx, dcy + 40), (tx, ty - 60)], fill=(90, 190, 230, 130), width=2)
        r = 4
        draw.ellipse([tx - r, ty - 60 - r, tx + r, ty - 60 + r], fill=(120, 220, 255, 160))
        fn(draw, tx, ty, 46)

    panel_y0 = 760
    draw_panel(draw, (90, panel_y0, 990, panel_y0 + 340), fill=(3, 12, 28, 205), border=(20, 100, 130), radius=20)
    fnt_b = font(26, bold=True)
    fnt_r = font(24)
    rows = [
        ("Dicionário", "Testa senhas e palavras comuns já vazadas."),
        ("Credential stuffing", "Pega usuário e senha vazados de um site e testa em vários outros."),
        ("Phishing", "O método mais usado: convencer você a digitar a senha em um site falso."),
    ]
    ry = panel_y0 + 26
    for title, desc in rows:
        draw.text((120, ry), "• " + title, font=fnt_b, fill=CYAN_BRIGHT)
        ry += 38
        ry = draw_paragraph(draw, (140, ry), desc, fnt_r, LIGHT, 820, spacing=6)
        ry += 16

    draw_footer(img, "3/9")
    img.save(f"{OUT}/slide3.png")


# ---------------------------------------------------------------- SLIDE 4
def slide4():
    img, draw = new_canvas(4, glow_pos=(540, 470), glow_color=AMBER_SOFT, glow_strength=0.9)
    draw_page_tag(draw, "4/9")

    fnt_title = font(48, bold=True)
    draw_title(draw, 150, [
        ('"Brasil@2026" parece forte.', WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 220, [
        ("Não é.", AMBER, font(56, bold=True)),
    ], line_gap=10)

    # password field
    fx0, fy0, fx1, fy1 = 190, 400, 890, 480
    draw_panel(draw, (fx0, fy0, fx1, fy1), fill=(3, 10, 20, 255), border=(60, 120, 150), radius=14)
    fnt_mono = font(40, bold=True)
    pw = "Brasil@2026"
    bbox = draw.textbbox((0, 0), pw, font=fnt_mono)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, fy0 + 22), pw, font=fnt_mono, fill=(255, 220, 150))

    # progress bar (crack speed)
    by0, by1 = 520, 560
    draw.rounded_rectangle([190, by0, 890, by1], radius=18, fill=(20, 30, 40, 230), outline=(70, 100, 120), width=2)
    fill_w = 190 + (890 - 190) * 0.94
    draw.rounded_rectangle([190, by0, fill_w, by1], radius=18, fill=(220, 90, 60, 235))
    fnt_pct = font(22, bold=True)
    label = "QUEBRADA EM SEGUNDOS"
    bbox = draw.textbbox((0, 0), label, font=fnt_pct)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, by0 + 8), label, font=fnt_pct, fill=(20, 8, 4))

    body_text(draw, 610,
               "Maiúscula, símbolo e número não enganam ferramentas de ataque modernas. "
               "Elas já testam:",
               size=28, color=LIGHT, max_width=860, x=110, align="center")

    subs = ['"@" no lugar de "a"', '"0" no lugar de "o"', "palavra + ano", "nome + data"]
    fnt_sub = font(24, bold=True)
    cols = 2
    pad_x, pad_y = 60, 60
    box_w, box_h = 420, 70
    start_x, start_y = 130, 720
    for i, s in enumerate(subs):
        col = i % cols
        row = i // cols
        bx0 = start_x + col * (box_w + pad_x)
        byy0 = start_y + row * (box_h + 20)
        draw_panel(draw, (bx0, byy0, bx0 + box_w, byy0 + box_h), fill=(30, 14, 10, 210), border=(150, 70, 50), radius=16)
        bbox = draw.textbbox((0, 0), s, font=fnt_sub)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        draw.text((bx0 + (box_w - tw) / 2, byy0 + (box_h - th) / 2 - bbox[1]), s, font=fnt_sub, fill=(255, 190, 170))
        draw.line([bx0 + 20, byy0 + box_h / 2, bx0 + box_w - 20, byy0 + box_h / 2], fill=(255, 120, 100, 200), width=3)

    fnt_impact = font(28, bold=True)
    draw_title(draw, 940, [
        ("Golpista gosta de padrão.", LIGHT, font(26)),
        ("Segurança exige quebrar o padrão.", CYAN, fnt_impact),
    ], line_gap=10)

    draw_footer(img, "4/9")
    img.save(f"{OUT}/slide4.png")


# ---------------------------------------------------------------- SLIDE 5
def slide5():
    img, draw = new_canvas(5, glow_pos=(540, 500), glow_strength=1.0)
    draw_page_tag(draw, "5/9")

    fnt_title = font(46, bold=True)
    draw_title(draw, 130, [
        ("Esqueça só trocar letras", WHITE, fnt_title),
        ("por símbolos.", WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 245, [
        ("Tamanho + imprevisibilidade.", CYAN, font(46, bold=True)),
    ], line_gap=10)

    # weak bar
    wx0, wx1 = 190, 430
    wy0, wy1 = 420, 470
    draw.rounded_rectangle([wx0, wy0, wx1, wy1], radius=16, fill=(90, 30, 25, 235), outline=(200, 80, 60), width=2)
    # crack overlay
    draw.line([(wx0 + 60, wy0 - 6), (wx0 + 100, wy1 + 6), (wx0 + 150, wy0 - 4)], fill=(255, 140, 110, 230), width=3)
    fnt_ex = font(26, bold=True)
    draw.text((wx0, wy1 + 16), "Fraca: Sol@123", font=fnt_ex, fill=(255, 190, 170))

    # strong bar
    sx0, sx1 = 650, 890
    sy0, sy1 = 420, 470
    draw.rounded_rectangle([sx0, sy0, sx1, sy1], radius=16, fill=(6, 55, 78, 235), outline=CYAN, width=3)
    shield_icon(draw, sx1 + 40, (sy0 + sy1) / 2, 46, outline=CYAN_BRIGHT, fill=(8, 50, 70, 160))
    draw.text((sx0, sy1 + 16), "Melhor:", font=fnt_ex, fill=(190, 235, 255))
    fnt_ex2 = font(22, bold=True)
    draw.text((sx0, sy1 + 54), "janela-cafe-estrada-", font=fnt_ex2, fill=(190, 235, 255))
    draw.text((sx0, sy1 + 84), "luz-82", font=fnt_ex2, fill=(190, 235, 255))

    draw.line([(wx1 + 40, (wy0 + wy1) / 2), (sx0 - 100, (sy0 + sy1) / 2)], fill=(90, 190, 230, 90), width=2)
    fnt_vs = font(30, bold=True)
    draw.text(((wx1 + sx0) / 2 - 24, (wy0 + wy1) / 2 - 20), "VS", font=fnt_vs, fill=LIGHT)

    draw_panel(draw, (110, 650, 970, 760), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=18)
    body_text(draw, 675,
               "Uma senha longa feita de palavras aleatórias é mais forte do que uma curta cheia de símbolos.",
               size=27, color=WHITE, max_width=800, x=140, align="center")

    fnt_pill = font(24, bold=True)
    draw_pill(draw, (200, 850, 880, 906), "REGRA PRÁTICA: MÍNIMO DE 15 CARACTERES", fnt_pill)

    body_text(draw, 970,
               "Não use exatamente estes exemplos — a ideia é o raciocínio: combine palavras "
               "sem relação direta com sua vida.",
               size=27, color=LIGHT, max_width=820, x=130, align="center")

    draw_footer(img, "5/9")
    img.save(f"{OUT}/slide5.png")


# ---------------------------------------------------------------- SLIDE 6
def slide6():
    img, draw = new_canvas(6, glow_pos=(540, 430), glow_strength=1.0)
    draw_page_tag(draw, "6/9")

    fnt_title = font(46, bold=True)
    draw_title(draw, 140, [
        ("Uma senha para tudo", WHITE, fnt_title),
        ("é a porta para tudo.", CYAN, fnt_title),
    ], line_gap=14)

    ring_cx, ring_cy, ring_r = 540, 340, 60
    draw.ellipse([ring_cx - ring_r, ring_cy - ring_r, ring_cx + ring_r, ring_cy + ring_r],
                 outline=CYAN, width=8)

    accounts = [
        (190, 640, small_icon_envelope, "E-mail"),
        (390, 640, small_icon_bank, "Banco"),
        (590, 640, small_icon_profile, "Redes"),
        (790, 640, small_icon_envelope, "Gov.br"),
        (960, 640, small_icon_profile, "WhatsApp"),
    ]
    key_positions = []
    n = len(accounts)
    for i, (ax, ay, fn, label) in enumerate(accounts):
        angle = -70 + i * (140 / (n - 1))
        kx = ring_cx + (ring_r + 4) * math.sin(math.radians(angle))
        ky = ring_cy + (ring_r + 4) * math.cos(math.radians(angle)) * -1 + ring_r
        key_positions.append((kx, ky))
        draw.line([(kx, ky), (ax, ay - 70)], fill=(90, 190, 230, 110), width=2)
        draw.ellipse([kx - 8, ky - 26, kx + 8, ky - 10], outline=CYAN_SOFT, width=3)
        draw.line([(kx, ky - 10), (kx, ky + 30)], fill=CYAN_SOFT, width=4)
        fn(draw, ax, ay, 44)
        fnt_lab = font(20, bold=True)
        bbox = draw.textbbox((0, 0), label, font=fnt_lab)
        tw = bbox[2] - bbox[0]
        draw.text((ax - tw / 2, ay + 60), label, font=fnt_lab, fill=LIGHT)

    draw_panel(draw, (100, 780, 980, 900), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=18)
    body_text(draw, 810,
               "E-mail, banco, gov.br, WhatsApp, redes sociais: cada conta importante "
               "precisa de uma senha diferente.",
               size=27, color=WHITE, max_width=800, x=140, align="center")

    fnt_impact = font(30, bold=True)
    draw_title(draw, 960, [
        ("Se uma vaza, e você repetiu,", LIGHT, font(27)),
        ("todas as outras caem junto.", AMBER, fnt_impact),
    ], line_gap=12)

    draw_footer(img, "6/9")
    img.save(f"{OUT}/slide6.png")


# ---------------------------------------------------------------- SLIDE 7
def slide7():
    img, draw = new_canvas(7, glow_pos=(540, 470), glow_strength=1.1)
    draw_page_tag(draw, "7/9")

    fnt_title = font(48, bold=True)
    draw_title(draw, 150, [
        ("Você só precisa lembrar", WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 220, [
        ("de uma senha.", CYAN, font(52, bold=True)),
    ], line_gap=10)

    vx0, vy0, vx1, vy1 = 380, 360, 700, 660
    draw.rounded_rectangle([vx0, vy0, vx1, vy1], radius=26, fill=(10, 34, 50, 235), outline=(70, 150, 180), width=5)
    dial_cx, dial_cy, dial_r = (vx0 + vx1) / 2, (vy0 + vy1) / 2, 70
    draw.ellipse([dial_cx - dial_r, dial_cy - dial_r, dial_cx + dial_r, dial_cy + dial_r],
                 fill=(3, 12, 28, 255), outline=CYAN, width=4)
    lock_icon(draw, dial_cx, dial_cy + 6, 70, body_fill=(6, 40, 58, 0), outline=CYAN_BRIGHT, shackle_color=CYAN_BRIGHT)
    for i in range(6):
        ang = i * 60
        x1p = dial_cx + (dial_r - 6) * math.cos(math.radians(ang))
        y1p = dial_cy + (dial_r - 6) * math.sin(math.radians(ang))
        x2p = dial_cx + (dial_r + 10) * math.cos(math.radians(ang))
        y2p = dial_cy + (dial_r + 10) * math.sin(math.radians(ang))
        draw.line([(x1p, y1p), (x2p, y2p)], fill=(90, 190, 230, 140), width=2)

    # small saved passwords rows inside vault (top area)
    for i in range(3):
        ry = vy0 + 26 + i * 22
        draw.rounded_rectangle([vx0 + 30, ry, vx1 - 30, ry + 14], radius=6, fill=(6, 55, 78, 220))

    # master key outside
    key_img = key_icon(draw, 0, 0, 220, WHITE if False else CYAN_BRIGHT, angle=-35)
    img.paste(key_img, (int(vx1 - 40), int(vy0 - 90)), key_img)

    draw_panel(draw, (90, 780, 990, 990), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=18)
    y = body_text(draw, 812,
               "Use um gerenciador de senhas.",
               size=28, color=WHITE, max_width=800, x=130, align="center")
    y = body_text(draw, y + 12,
               "Ele cria e guarda senhas únicas.",
               size=28, color=WHITE, max_width=800, x=130, align="center")
    body_text(draw, y + 12,
               "Você só memoriza a senha mestra.",
               size=28, color=CYAN_BRIGHT, max_width=800, x=130, align="center")

    draw_footer(img, "7/9")
    img.save(f"{OUT}/slide7.png")


# ---------------------------------------------------------------- SLIDE 8
def slide8():
    img, draw = new_canvas(8, glow_pos=(540, 420), glow_strength=1.0)
    draw_page_tag(draw, "8/9")

    fnt_title = font(42, bold=True)
    draw_title(draw, 130, [
        ("Senha forte + segunda camada", WHITE, fnt_title),
    ], line_gap=10)
    draw_title(draw, 190, [
        ("= muito mais proteção", CYAN, font(44, bold=True)),
    ], line_gap=10)

    # door with two locks
    dx0, dy0, dx1, dy1 = 420, 330, 660, 640
    draw.rounded_rectangle([dx0, dy0, dx1, dy1], radius=18, fill=(10, 34, 50, 235), outline=(70, 150, 180), width=5)
    draw.line([(dx0 + 20, dy0 + 20), (dx1 - 20, dy0 + 20)], fill=(50, 90, 110, 160), width=2)

    l1x, l1y = dx1 - 40, dy0 + 140
    draw.ellipse([l1x - 22, l1y - 22, l1x + 22, l1y + 22], fill=(30, 40, 50, 230), outline=(120, 160, 180), width=3)
    draw.ellipse([l1x - 5, l1y - 5, l1x + 5, l1y + 5], fill=(120, 160, 180))
    draw.line([l1x, l1y + 5, l1x, l1y + 14], fill=(120, 160, 180), width=3)

    l2x, l2y = dx1 - 40, dy0 + 230
    draw.ellipse([l2x - 30, l2y - 30, l2x + 30, l2y + 30], fill=(6, 55, 78, 240), outline=CYAN, width=4)
    draw.ellipse([l2x - 7, l2y - 7, l2x + 7, l2y + 7], fill=CYAN_BRIGHT)
    draw.line([l2x, l2y + 7, l2x, l2y + 18], fill=CYAN_BRIGHT, width=4)

    fnt_lab = font(20, bold=True)
    lab1 = "1ª: senha"
    bbox = draw.textbbox((0, 0), lab1, font=fnt_lab)
    draw.text((l1x - 34 - (bbox[2] - bbox[0]), l1y - (bbox[3] - bbox[1]) / 2 - bbox[1]), lab1, font=fnt_lab, fill=LIGHT)
    lab2 = "2ª: fator extra"
    bbox2 = draw.textbbox((0, 0), lab2, font=fnt_lab)
    draw.text((l2x - 42 - (bbox2[2] - bbox2[0]), l2y - (bbox2[3] - bbox2[1]) / 2 - bbox2[1]), lab2, font=fnt_lab, fill=CYAN_BRIGHT)

    body_text(draw, 690,
               "Prefira app autenticador, chave de segurança ou passkey.",
               size=28, color=WHITE, max_width=860, x=110, align="center")

    # scale SMS -> app -> chave
    steps = ["SMS", "App autenticador", "Chave/passkey"]
    colors = [(120, 120, 130), (70, 170, 210), CYAN_BRIGHT]
    y0s = 800
    box_w = 280
    gap = 24
    total_w = box_w * 3 + gap * 2
    start_x = (W - total_w) / 2
    fnt_step = font(22, bold=True)
    for i, (s, c) in enumerate(zip(steps, colors)):
        bx0 = start_x + i * (box_w + gap)
        draw.rounded_rectangle([bx0, y0s, bx0 + box_w, y0s + 70], radius=16,
                                fill=(6, 30, 46, 220), outline=c, width=3)
        bbox = draw.textbbox((0, 0), s, font=fnt_step)
        tw = bbox[2] - bbox[0]
        draw.text((bx0 + (box_w - tw) / 2, y0s + 22), s, font=fnt_step, fill=c)
        if i < 2:
            ax = bx0 + box_w + gap / 2
            draw.line([(ax - 10, y0s + 35), (ax + 10, y0s + 35)], fill=LIGHT, width=3)
            draw.polygon([(ax + 10, y0s + 27), (ax + 18, y0s + 35), (ax + 10, y0s + 43)], fill=LIGHT)

    fnt_scale_lab = font(22, bold=True)
    draw.text((start_x, y0s + 82), "mais fraco", font=fnt_scale_lab, fill=(150, 150, 160))
    lbl2 = "mais forte"
    bbox = draw.textbbox((0, 0), lbl2, font=fnt_scale_lab)
    draw.text((start_x + total_w - (bbox[2] - bbox[0]), y0s + 82), lbl2, font=fnt_scale_lab, fill=CYAN_BRIGHT)

    body_text(draw, 940,
               "Evite depender só de SMS.",
               size=29, color=CYAN_BRIGHT, max_width=820, x=130, align="center")

    draw_footer(img, "8/9")
    img.save(f"{OUT}/slide8.png")


# ---------------------------------------------------------------- SLIDE 9
def slide9():
    img, draw = new_canvas(9, glow_pos=(540, 900), glow_strength=1.1)
    draw_page_tag(draw, "9/9")

    fnt_title = font(50, bold=True)
    draw_title(draw, 130, [
        ("Sua senha passa no teste?", WHITE, fnt_title),
    ], line_gap=10)

    checklist = [
        "Tem 15+ caracteres?",
        "É única para essa conta?",
        "Não tem nome, data ou CPF?",
        "Está guardada num gerenciador?",
        "Tem autenticação em dois fatores?",
    ]
    fnt_item = font(30, bold=True)
    cy0 = 280
    for i, item in enumerate(checklist):
        ry = cy0 + i * 66
        ccx, ccy = 140, ry + 18
        r = 20
        draw.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=(6, 55, 78, 230), outline=CYAN, width=3)
        draw.line([(ccx - 9, ccy), (ccx - 2, ccy + 9), (ccx + 11, ccy - 10)], fill=CYAN_BRIGHT, width=4)
        draw.text((180, ry), item, font=fnt_item, fill=WHITE)

    draw_panel(draw, (90, 630, 990, 800), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    body_text(draw, 660,
               "Antes de clicar, pense.", size=27, color=LIGHT, max_width=820, x=130, align="center")
    body_text(draw, 700,
               "Antes de informar senha, confirme.", size=27, color=LIGHT, max_width=820, x=130, align="center")
    body_text(draw, 740,
               "Antes de confiar, verifique.", size=27, color=CYAN_BRIGHT, max_width=820, x=130, align="center")

    fnt_pill = font(24, bold=True)
    draw_pill(draw, (140, 870, 940, 928), "SALVE ESTE POST E ENVIE PARA ALGUÉM DA SUA FAMÍLIA", fnt_pill)

    paste_logo(img, 540, 1030, 130)
    fnt_sig = font(26, bold=True)
    sig = "Guia Cibernético — proteja quem você ama."
    bbox = draw.textbbox((0, 0), sig, font=fnt_sig)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 1110), sig, font=fnt_sig, fill=LIGHT)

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
