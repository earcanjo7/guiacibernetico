import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gc_common import *

OUT = os.path.dirname(os.path.abspath(__file__))
N_SLIDES = 8


def new_canvas(seed, glow_pos=(540, 480), glow_color=CYAN, glow_strength=1.0):
    img = make_background(seed=seed, glow_pos=glow_pos, glow_color=glow_color, glow_strength=glow_strength)
    draw = ImageDraw.Draw(img, "RGBA")
    return img, draw


def content_title(draw, y, lines, size=48, max_width=900, line_gap=12):
    fnt = font(size, bold=True)
    out_lines = []
    for text, color in lines:
        for l in wrap_text(draw, text, fnt, max_width):
            out_lines.append((l, color, fnt))
    return draw_title(draw, y, out_lines, line_gap=line_gap)


def body_text(draw, y, text, size=30, color=LIGHT, max_width=880, x=100, spacing=10, align="left"):
    fnt = font(size)
    return draw_paragraph(draw, (x, y), text, fnt, color, max_width, spacing=spacing, align=align)


def page_footer(img, n, cta_text=None):
    draw_footer(img, f"{n}/{N_SLIDES}", cta_text=cta_text)


# ---------------------------------------------------------------- ICONS

def boleto_icon(draw, cx, cy, w=360, h=460, highlight=True, seed=7):
    x0, y0 = cx - w / 2, cy - h / 2
    x1, y1 = cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=(8, 30, 46, 235), outline=(70, 150, 180), width=4)

    draw.rounded_rectangle([x0 + 20, y0 + 20, x1 - 20, y0 + 66], radius=10, fill=(6, 55, 78, 220))
    fnt_bank = font(22, bold=True)
    draw.text((x0 + 34, y0 + 32), "BANCO", font=fnt_bank, fill=CYAN_BRIGHT)

    fields_y = y0 + 96
    widths = [0.9, 0.65, 0.8, 0.5]
    for i, wf in enumerate(widths):
        ly = fields_y + i * 40
        draw.rounded_rectangle([x0 + 30, ly, x0 + 30 + (w - 60) * wf, ly + 14], radius=6, fill=(60, 110, 140, 170))

    ld_y0 = y1 - 150
    ld_y1 = ld_y0 + 32
    draw.rounded_rectangle([x0 + 30, ld_y0, x1 - 30, ld_y1], radius=8, fill=(3, 12, 28, 255), outline=CYAN, width=2)

    bc_y0 = y1 - 96
    bc_y1 = y1 - 34
    rnd = random.Random(seed)
    x = x0 + 30
    while x < x1 - 30:
        bw = rnd.choice([3, 3, 5, 7, 3])
        col = RED_ALERT if (highlight and rnd.random() < 0.18) else CYAN_BRIGHT
        draw.rectangle([x, bc_y0, min(x + bw, x1 - 30), bc_y1], fill=col)
        x += bw + rnd.choice([4, 6, 8])

    if highlight:
        draw.rounded_rectangle([x0 + 16, ld_y0 - 10, x1 - 16, bc_y1 + 10], radius=14, outline=RED_ALERT, width=3)


def magnifier_icon(draw, cx, cy, r=40, color=CYAN_BRIGHT, width=8):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=width)
    hx0, hy0 = cx + r * 0.65, cy + r * 0.65
    hx1, hy1 = cx + r * 1.5, cy + r * 1.5
    draw.line([hx0, hy0, hx1, hy1], fill=color, width=width + 2)


def fake_site_icon(draw, cx, cy, w=200, h=140):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=(6, 30, 46, 230), outline=(70, 150, 180), width=3)
    draw.rounded_rectangle([x0, y0, x1, y0 + 30], radius=14, fill=(10, 40, 58, 230))
    for i, c in enumerate([RED_ALERT, AMBER, (90, 200, 140)]):
        r = 5
        dx = x0 + 16 + i * 18
        draw.ellipse([dx - r, y0 + 15 - r, dx + r, y0 + 15 + r], fill=c)
    draw.rounded_rectangle([x0 + 14, y0 + 42, x1 - 14, y0 + 66], radius=8, fill=(3, 12, 28, 255), outline=RED_ALERT, width=2)
    fnt = font(16, bold=True)
    draw.text((x0 + 22, y0 + 46), "banco-seguro2.com", font=fnt, fill=(255, 150, 140))
    for i, wf in enumerate([0.7, 0.5]):
        ly = y0 + 90 + i * 20
        draw.line([x0 + 16, ly, x0 + 16 + (w - 32) * wf, ly], fill=(60, 110, 140, 170), width=6)


def small_icon_envelope(draw, cx, cy, s):
    x0, y0, x1, y1 = cx - s, cy - s * 0.7, cx + s, cy + s * 0.7
    draw.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=(6, 40, 58, 230), outline=CYAN, width=3)
    draw.line([(x0, y0), (cx, cy + s * 0.15), (x1, y0)], fill=CYAN, width=3)


def small_icon_sms(draw, cx, cy, s):
    x0, y0, x1, y1 = cx - s, cy - s * 0.7, cx + s, cy + s * 0.7
    draw.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=(6, 40, 58, 230), outline=CYAN, width=3)
    draw.polygon([(cx - s * 0.3, y1), (cx, y1), (cx - s * 0.15, y1 + s * 0.4)], fill=(6, 40, 58, 230), outline=CYAN)
    for i, frac in enumerate([0.55, 0.35]):
        ly = cy - s * 0.2 + i * (s * 0.4)
        draw.line([x0 + s * 0.25, ly, x0 + s * 0.25 + (s * 1.2 * frac), ly], fill=CYAN_BRIGHT, width=3)


def small_icon_phone(draw, cx, cy, s):
    w, h = s * 1.1, s * 1.9
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=s * 0.25, fill=(6, 40, 58, 230), outline=CYAN, width=3)
    draw.line([cx - s * 0.28, y0 + s * 0.26, cx + s * 0.28, y0 + s * 0.26], fill=CYAN, width=3)
    draw.ellipse([cx - s * 0.13, y1 - s * 0.34, cx + s * 0.13, y1 - s * 0.1], outline=CYAN, width=2)


def small_icon_bank(draw, cx, cy, s):
    draw.polygon([(cx - s, cy - s * 0.5), (cx, cy - s * 1.1), (cx + s, cy - s * 0.5)],
                 fill=(6, 40, 58, 230), outline=CYAN)
    draw.rectangle([cx - s, cy - s * 0.5, cx + s, cy + s * 0.6], fill=(6, 40, 58, 230), outline=CYAN, width=2)
    for i in range(4):
        lx = cx - s * 0.7 + i * (s * 1.4 / 3)
        draw.line([(lx, cy - s * 0.4), (lx, cy + s * 0.5)], fill=CYAN, width=3)


def alert_triangle(draw, cx, cy, r, color=AMBER, fill=None):
    pts = [(cx, cy - r), (cx - r * 0.9, cy + r * 0.75), (cx + r * 0.9, cy + r * 0.75)]
    draw.polygon(pts, outline=color, fill=fill, width=4)
    draw.line([(cx, cy - r * 0.25), (cx, cy + r * 0.2)], fill=color, width=max(3, int(r * 0.14)))
    draw.ellipse([cx - r * 0.07, cy + r * 0.42, cx + r * 0.07, cy + r * 0.56], fill=color)


def marker_glyph(draw, cx, cy, marker, color, number=None):
    if marker == "check":
        r = 20
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(6, 55, 78, 230), outline=CYAN, width=3)
        draw.line([(cx - 9, cy), (cx - 2, cy + 9), (cx + 11, cy - 10)], fill=CYAN_BRIGHT, width=4)
    elif marker == "alert":
        alert_triangle(draw, cx, cy, 22, color=AMBER)
    elif marker == "num":
        r = 20
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(6, 55, 78, 230), outline=CYAN, width=3)
        fnt = font(22, bold=True)
        txt = str(number)
        bbox = draw.textbbox((0, 0), txt, font=fnt)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((cx - tw / 2, cy - th / 2 - bbox[1]), txt, font=fnt, fill=CYAN_BRIGHT)
    else:
        r = 7
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def bullet_list(draw, x, y, items, marker="dot", size=28, gap=None, color=WHITE, max_width=760):
    fnt = font(size)
    cy = y
    for i, item in enumerate(items):
        lines = wrap_text(draw, item, fnt, max_width)
        first_h = line_height(draw, fnt)
        marker_glyph(draw, x, cy + first_h / 2, marker, AMBER, number=i + 1)
        ty = cy
        for j, ln in enumerate(lines):
            draw.text((x + 42, ty), ln, font=fnt, fill=color)
            ty += first_h + 8
        cy = ty + (gap if gap else 20)
    return cy


# ---------------------------------------------------------------- SLIDE 1
def slide1():
    img, draw = new_canvas(1, glow_pos=(540, 470), glow_strength=1.2)
    draw_brand_header(img)

    boleto_icon(draw, 540, 470, w=360, h=440, highlight=True)
    magnifier_icon(draw, 700, 590, r=44, color=CYAN_BRIGHT, width=9)

    fnt_pill = font(20, bold=True)
    draw_pill(draw, (150, 738, 930, 788), "GOLPE DO BOLETO FALSO", fnt_pill)

    y = content_title(draw, 826, [
        ("O boleto pode parecer real.", WHITE),
    ], size=52, max_width=920, line_gap=14)
    content_title(draw, y + 6, [
        ("Mas isso não significa que é seguro pagar.", CYAN),
    ], size=36, max_width=880, line_gap=10)

    page_footer(img, 1, cta_text="arraste →")
    img.save(f"{OUT}/slide1.png")


# ---------------------------------------------------------------- SLIDE 2
def slide2():
    img, draw = new_canvas(2, glow_pos=(540, 380), glow_color=AMBER_SOFT, glow_strength=0.8)
    draw_page_tag(draw, "2/8")

    content_title(draw, 130, [
        ("Golpe não é exceção.", WHITE),
        ("É rotina.", CYAN),
    ], size=48, max_width=900, line_gap=14)

    body_text(draw, 300,
              "Estes números são sobre golpes digitais e financeiros no Brasil de forma geral "
              "— e ajudam a entender por que fraudes com boleto continuam acontecendo:",
              size=27, color=LIGHT, max_width=860, x=110, align="center")

    stats = [
        ("70%", "dos brasileiros foram vítimas de golpe nos últimos 12 meses."),
        ("252", "tentativas de golpe, em média, por pessoa, por ano."),
        ("R$ 99 bi", "em perdas estimadas com golpes no Brasil."),
    ]
    box_y0 = 455
    box_h = 178
    gap = 22
    for i, (num, desc) in enumerate(stats):
        y0 = box_y0 + i * (box_h + gap)
        draw_panel(draw, (90, y0, 990, y0 + box_h), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
        fnt_num = font(48, bold=True)
        draw.text((130, y0 + 66), num, font=fnt_num, fill=CYAN_BRIGHT)
        body_text(draw, y0 + 40, desc, size=25, color=WHITE, max_width=480, x=460, spacing=6)

    body_text(draw, 1055,
              "Dados gerais sobre golpes digitais/financeiros no Brasil — não exclusivos do boleto falso.",
              size=20, color=LIGHT, max_width=860, x=110, align="center")

    page_footer(img, 2)
    img.save(f"{OUT}/slide2.png")


# ---------------------------------------------------------------- SLIDE 3
def slide3():
    img, draw = new_canvas(3, glow_pos=(540, 380), glow_strength=1.0)
    draw_page_tag(draw, "3/8")

    content_title(draw, 130, [
        ("Como o boleto falso", WHITE),
        ("chega até você", CYAN),
    ], size=48, max_width=900, line_gap=14)

    dcx, dcy = 540, 400
    draw.rounded_rectangle([dcx - 90, dcy - 120, dcx + 90, dcy + 120], radius=24,
                            fill=(6, 30, 46, 230), outline=(70, 150, 180), width=4)
    alert_triangle(draw, dcx, dcy - 10, 46, color=AMBER)
    for i in range(3):
        ly = dcy + 60 + i * 18
        draw.line([dcx - 55, ly, dcx + 55, ly], fill=(60, 110, 140, 170), width=6)

    targets = [
        (250, 680, fake_site_icon, "Site clonado"),
        (830, 660, small_icon_sms, "Link por mensagem"),
    ]
    draw.line([(dcx - 60, dcy + 30), (330, 640)], fill=(90, 190, 230, 130), width=2)
    draw.line([(dcx + 60, dcy + 30), (800, 620)], fill=(90, 190, 230, 130), width=2)
    fake_site_icon(draw, 250, 700)
    small_icon_sms(draw, 850, 660, 48)

    fnt_lab = font(22, bold=True)
    for lx, ly, lbl in [(250, 800, "Site clonado"), (850, 740, "Link suspeito")]:
        bbox = draw.textbbox((0, 0), lbl, font=fnt_lab)
        tw = bbox[2] - bbox[0]
        draw.text((lx - tw / 2, ly), lbl, font=fnt_lab, fill=LIGHT)

    panel_y0 = 880
    draw_panel(draw, (90, panel_y0, 990, panel_y0 + 300), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    bullet_list(draw, 130, panel_y0 + 30, [
        "Segunda via emitida em site clonado.",
        "Link recebido por WhatsApp, SMS ou e-mail.",
        "Anúncio falso em busca online.",
    ], marker="dot", size=27, color=WHITE, max_width=800, gap=18)

    page_footer(img, 3)
    img.save(f"{OUT}/slide3.png")


# ---------------------------------------------------------------- SLIDE 4
def slide4():
    img, draw = new_canvas(4, glow_pos=(540, 400), glow_color=RED_ALERT, glow_strength=0.6)
    draw_page_tag(draw, "4/8")

    content_title(draw, 120, [
        ("O boleto pode parecer", WHITE),
    ], size=44, max_width=900, line_gap=10)
    content_title(draw, 190, [
        ("100% normal.", AMBER),
    ], size=50, max_width=900, line_gap=10)

    boleto_icon(draw, 540, 560, w=320, h=400, highlight=True, seed=11)
    fnt_tag = font(22, bold=True)
    draw_pill(draw, (700, 700, 990, 748), "ALTERADO", fnt_tag, fill=(60, 10, 10, 220), border=RED_ALERT, text_fill=(255, 170, 160))

    panel_y0 = 790
    draw_panel(draw, (90, panel_y0, 990, panel_y0 + 250), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    bullet_list(draw, 130, panel_y0 + 26, [
        "Linha digitável, código de barras ou QR Code alterados.",
        "Atendimento falso: banco, empresa, escola, condomínio, plano de saúde ou concessionária.",
        "Uso de dados reais seus para parecer legítimo.",
    ], marker="dot", size=25, color=WHITE, max_width=800, gap=16)

    y0s = 1050
    steps = [("Ligação", "65%", small_icon_phone), ("SMS", "55%", small_icon_sms), ("E-mail", "55%", small_icon_envelope)]
    box_w = 280
    gap = 24
    total_w = box_w * 3 + gap * 2
    start_x = (W - total_w) / 2
    fnt_step = font(22, bold=True)
    for i, (label, pct, iconfn) in enumerate(steps):
        bx0 = start_x + i * (box_w + gap)
        draw.rounded_rectangle([bx0, y0s, bx0 + box_w, y0s + 90], radius=16, fill=(6, 30, 46, 220),
                                outline=(70, 150, 180), width=3)
        iconfn(draw, bx0 + 46, y0s + 45, 24)
        draw.text((bx0 + 90, y0s + 18), pct, font=font(28, bold=True), fill=CYAN_BRIGHT)
        draw.text((bx0 + 90, y0s + 52), label, font=fnt_step, fill=LIGHT)

    body_text(draw, 1150,
              "Canais comuns em golpes digitais no Brasil — não exclusivos de boleto falso.",
              size=18, color=LIGHT, max_width=860, x=110, align="center")

    page_footer(img, 4)
    img.save(f"{OUT}/slide4.png")


# ---------------------------------------------------------------- SLIDE 5
def slide5():
    img, draw = new_canvas(5, glow_pos=(540, 380), glow_color=AMBER_SOFT, glow_strength=0.9)
    draw_page_tag(draw, "5/8")

    content_title(draw, 120, [
        ("Sinais de alerta", WHITE),
    ], size=50, max_width=900, line_gap=10)

    panel_y0 = 280
    draw_panel(draw, (80, panel_y0, 1000, panel_y0 + 640), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    groups = [
        ("Dados que não batem", [
            "Beneficiário diferente no app do banco.",
            "CNPJ, nome da empresa, valor, vencimento ou banco emissor estranho.",
        ]),
        ("Pressão para pagar", [
            '"Pague hoje", "última chance", "evite protesto".',
            "Desconto incomum.",
        ]),
        ("Canal suspeito", [
            "Link encurtado ou domínio parecido com o oficial.",
            "Boleto enviado por canal que você não pediu.",
        ]),
    ]
    y = panel_y0 + 42
    fnt_group = font(23, bold=True)
    for title, items in groups:
        draw.text((130, y), title.upper(), font=fnt_group, fill=CYAN_BRIGHT)
        y = bullet_list(draw, 130, y + 36, items, marker="alert", size=28, color=WHITE, max_width=800, gap=18)
        y += 16

    page_footer(img, 5)
    img.save(f"{OUT}/slide5.png")


# ---------------------------------------------------------------- SLIDE 6
def slide6():
    img, draw = new_canvas(6, glow_pos=(540, 380), glow_strength=1.0)
    draw_page_tag(draw, "6/8")

    content_title(draw, 120, [
        ("Antes de pagar,", WHITE),
        ("confira.", CYAN),
    ], size=50, max_width=900, line_gap=12)

    items = [
        "Gere o boleto só no site ou app oficial.",
        "Confira o beneficiário mostrado pelo banco.",
        "Compare CNPJ/CPF, valor, vencimento e banco emissor.",
        "Desconfie de links por WhatsApp, SMS e e-mail.",
        "Use o DDA do banco para ver boletos registrados.",
        "Na dúvida, pare e confirme por canal oficial.",
    ]
    panel_y0 = 350
    draw_panel(draw, (80, panel_y0, 1000, panel_y0 + 560), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    bullet_list(draw, 130, panel_y0 + 55, items, marker="check", size=30, color=WHITE, max_width=800, gap=40)

    page_footer(img, 6)
    img.save(f"{OUT}/slide6.png")


# ---------------------------------------------------------------- SLIDE 7
def slide7():
    img, draw = new_canvas(7, glow_pos=(540, 380), glow_color=RED_ALERT, glow_strength=0.6)
    draw_page_tag(draw, "7/8")

    content_title(draw, 120, [
        ("Já pagou ou está", WHITE),
        ("com dúvida?", AMBER),
    ], size=48, max_width=900, line_gap=12)

    items = [
        "Fale imediatamente com o banco.",
        "Contate a empresa que deveria receber por canal oficial.",
        "Reúna comprovantes, mensagens e o boleto recebido.",
        "Registre boletim de ocorrência.",
        "Não apague nada — prints ajudam na apuração.",
    ]
    panel_y0 = 350
    draw_panel(draw, (80, panel_y0, 1000, panel_y0 + 530), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    bullet_list(draw, 130, panel_y0 + 55, items, marker="num", size=30, color=WHITE, max_width=800, gap=44)

    small_icon_bank(draw, 540, 990, 40)

    page_footer(img, 7)
    img.save(f"{OUT}/slide7.png")


# ---------------------------------------------------------------- SLIDE 8
def slide8():
    img, draw = new_canvas(8, glow_pos=(540, 500), glow_strength=1.1)
    draw_page_tag(draw, "8/8")

    content_title(draw, 150, [
        ("Na dúvida, pare.", WHITE),
    ], size=52, max_width=900, line_gap=12)

    draw_panel(draw, (90, 320, 990, 600), fill=(3, 12, 28, 210), border=(20, 100, 130), radius=20)
    y = body_text(draw, 360,
              "O app do banco mostra a verdade sobre o beneficiário.",
              size=29, color=WHITE, max_width=780, x=140, align="center")
    body_text(draw, y + 16,
              "Confira antes de pagar — e ajude alguém da sua família a fazer o mesmo.",
              size=29, color=CYAN_BRIGHT, max_width=780, x=140, align="center")

    fnt_pill = font(22, bold=True)
    draw_pill(draw, (120, 660, 960, 716), "SALVE ESTE POST E ENVIE PARA ALGUÉM DA SUA FAMÍLIA", fnt_pill)

    paste_logo(img, 540, 880, 140)
    fnt_sig = font(26, bold=True)
    sig = "Guia Cibernético — proteja quem você ama."
    bbox = draw.textbbox((0, 0), sig, font=fnt_sig)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, 970), sig, font=fnt_sig, fill=LIGHT)

    body_text(draw, 1030, "Fontes: GASA, Canaltech e FEBRABAN na legenda do post.", size=20, color=LIGHT, max_width=800, x=140, align="center")

    page_footer(img, 8, cta_text="salve e compartilhe")
    img.save(f"{OUT}/slide8.png")


if __name__ == "__main__":
    slide1()
    slide2()
    slide3()
    slide4()
    slide5()
    slide6()
    slide7()
    slide8()
    print("done")
