"""Helpers comuns para o carrossel Senhas Fortes - Guia Cibernetico."""
import os
import random
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
LOGO_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo_rgba.png")
_logo_cache = {}


def get_logo(size):
    """Retorna a logo oficial (RGBA) redimensionada para altura `size`, mantendo proporcao."""
    if size not in _logo_cache:
        logo = Image.open(LOGO_PATH).convert("RGBA")
        ratio = size / logo.height
        new_w = max(1, round(logo.width * ratio))
        _logo_cache[size] = logo.resize((new_w, size), Image.LANCZOS)
    return _logo_cache[size]


def paste_logo(img, cx, cy, size):
    """Cola a logo oficial centralizada em (cx, cy), com `size` de altura em pixels."""
    logo = get_logo(size)
    x = int(cx - logo.width / 2)
    y = int(cy - logo.height / 2)
    img.paste(logo, (x, y), logo)
    return logo.width

NAVY_TOP = (8, 14, 26)
NAVY_BOTTOM = (2, 4, 10)
PANEL_BG = (5, 32, 50, 235)
PANEL_BORDER = (24, 110, 150)
CYAN = (54, 197, 255)
CYAN_BRIGHT = (130, 230, 255)
CYAN_SOFT = (90, 210, 255)
WHITE = (243, 248, 255)
LIGHT = (204, 217, 232)
AMBER = (255, 209, 26)
AMBER_SOFT = (224, 165, 60)
RED_ALERT = (255, 105, 90)
DARK_INK = (0, 18, 31)


def font(size, bold=False):
    path = FONT_DIR + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(path, size)


def make_background(seed=0, glow_pos=None, glow_color=CYAN, glow_strength=1.0):
    img = Image.new("RGB", (W, H), NAVY_TOP)
    top = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        r = int(NAVY_TOP[0] + (NAVY_BOTTOM[0] - NAVY_TOP[0]) * t)
        g = int(NAVY_TOP[1] + (NAVY_BOTTOM[1] - NAVY_TOP[1]) * t)
        b = int(NAVY_TOP[2] + (NAVY_BOTTOM[2] - NAVY_TOP[2]) * t)
        top.line([(0, y), (W, y)], fill=(r, g, b))

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    rnd = random.Random(seed)

    for _ in range(22):
        x = rnd.randint(0, W)
        y = rnd.randint(0, H)
        horiz = rnd.random() < 0.5
        pts = [(x, y)]
        cx, cy = x, y
        for _s in range(rnd.randint(2, 4)):
            if horiz:
                cx += rnd.choice([-1, 1]) * rnd.randint(50, 220)
            else:
                cy += rnd.choice([-1, 1]) * rnd.randint(50, 220)
            pts.append((cx, cy))
            horiz = not horiz
        alpha = rnd.randint(16, 40)
        draw.line(pts, fill=(60, 150, 190, alpha), width=1)
        if rnd.random() < 0.7:
            r = rnd.randint(2, 3)
            ex, ey = pts[-1]
            draw.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(100, 215, 255, 70))

    for _ in range(40):
        x = rnd.randint(0, W)
        y = rnd.randint(0, H)
        r = rnd.choice([1, 1, 1, 2])
        a = rnd.randint(20, 60)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(120, 220, 255, a))

    img = Image.alpha_composite(img.convert("RGBA"), overlay)

    if glow_pos:
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gx, gy = glow_pos
        for rad, a in [(460, int(9 * glow_strength)), (320, int(15 * glow_strength)), (190, int(22 * glow_strength))]:
            gd.ellipse([gx - rad, gy - rad, gx + rad, gy + rad], fill=(*glow_color, a))
        glow = glow.filter(ImageFilter.GaussianBlur(70))
        img = Image.alpha_composite(img, glow)

    vign = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vign)
    vd.rectangle([0, 0, W, H], fill=(0, 3, 9, 60))
    vd.rectangle([40, 40, W - 40, H - 40], fill=(0, 0, 0, 0))
    vign = vign.filter(ImageFilter.GaussianBlur(80))
    img = Image.alpha_composite(img, vign)

    return img.convert("RGB")


def wrap_text(draw, text, fnt, max_width):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        bbox = draw.textbbox((0, 0), trial, font=fnt)
        if bbox[2] - bbox[0] <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def line_height(draw, fnt):
    bbox = draw.textbbox((0, 0), "Ãgjy", font=fnt)
    return bbox[3] - bbox[1]


def draw_paragraph(draw, xy, text, fnt, fill, max_width, spacing=12, align="left"):
    x, y = xy
    lines = wrap_text(draw, text, fnt, max_width)
    lh = line_height(draw, fnt)
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=fnt)
        w = bbox[2] - bbox[0]
        lx = x
        if align == "center":
            lx = x + (max_width - w) / 2
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += lh + spacing
    return y


def draw_pill(draw, box, text, fnt, fill=PANEL_BG, border=PANEL_BORDER, text_fill=CYAN_BRIGHT):
    x0, y0, x1, y1 = box
    radius = (y1 - y0) // 2
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=border, width=2)
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = x0 + ((x1 - x0) - tw) / 2
    ty = y0 + ((y1 - y0) - th) / 2 - bbox[1]
    draw.text((tx, ty), text, font=fnt, fill=text_fill)


def draw_panel(draw, box, fill=PANEL_BG, border=PANEL_BORDER, radius=20, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=border, width=width)


def draw_footer(img, page_label, cta_text=None):
    draw = ImageDraw.Draw(img, "RGBA")
    y = H - 78
    logo_size = 44
    paste_logo(img, 74 + logo_size / 2, y + 16, logo_size)
    fnt_handle = font(28, bold=True)
    fnt_page = font(24)
    draw.text((74 + logo_size + 14, y), "@guiacibernetico", font=fnt_handle, fill=CYAN)
    bbox = draw.textbbox((0, 0), page_label, font=fnt_page)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, y + 3), page_label, font=fnt_page, fill=LIGHT)
    if cta_text:
        fnt_cta = font(23, bold=True)
        bbox2 = draw.textbbox((0, 0), cta_text, font=fnt_cta)
        cw = bbox2[2] - bbox2[0]
        pad = 22
        box = (W - 74 - cw - 2 * pad, y - 12, W - 74, y - 12 + 50)
        draw.rounded_rectangle(box, radius=25, fill=CYAN)
        draw.text((box[0] + pad, y - 4), cta_text, font=fnt_cta, fill=DARK_INK)
    return draw


def draw_brand_header(img):
    draw = ImageDraw.Draw(img, "RGBA")
    logo_size = 74
    logo_w = paste_logo(img, 100 + logo_size / 2, 58 + logo_size / 2, logo_size)
    tx = 100 + logo_w + 24
    fnt_b1 = font(42, bold=True)
    fnt_b2 = font(23)
    draw.text((tx, 58), "GUIA", font=fnt_b1, fill=CYAN)
    bbox = draw.textbbox((0, 0), "GUIA ", font=fnt_b1)
    x2 = tx + (bbox[2] - bbox[0])
    draw.text((x2, 58), "CIBERNÉTICO", font=fnt_b1, fill=WHITE)
    draw.text((tx, 110), "Segurança digital em linguagem simples", font=fnt_b2, fill=LIGHT)


def draw_page_tag(draw, label):
    fnt = font(24)
    bbox = draw.textbbox((0, 0), label, font=fnt)
    tw = bbox[2] - bbox[0]
    draw.text((W - 74 - tw, 66), label, font=fnt, fill=LIGHT)


def draw_title(draw, y, lines, center_x=W / 2, line_gap=14):
    """lines: list of (text, color, font). Centers each line horizontally, stacks vertically."""
    for text, color, fnt in lines:
        bbox = draw.textbbox((0, 0), text, font=fnt)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        draw.text((center_x - w / 2, y), text, font=fnt, fill=color)
        y += h + line_gap
    return y


def shield_icon(draw, cx, cy, size, outline=CYAN, fill=(10, 40, 60, 160), check=True):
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
    draw.polygon(pts, fill=fill, outline=outline)
    if check:
        cs = size * 0.28
        draw.line(
            [(cx - cs, cy), (cx - cs * 0.2, cy + cs * 0.8), (cx + cs, cy - cs * 0.7)],
            fill=outline, width=max(4, size // 22),
        )


def lock_icon(draw, cx, cy, size, body_fill, outline, shackle_color=None, cracked=False):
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
    if cracked:
        draw.line(
            [(bx0 + body_w * 0.15, by0 + body_h * 0.1), (bx0 + body_w * 0.45, by0 + body_h * 0.55),
             (bx0 + body_w * 0.2, by0 + body_h * 0.95)],
            fill=(255, 120, 90, 220), width=3,
        )


def key_icon(draw, cx, cy, length, color, angle=0, width_scale=1.0):
    r = length * 0.16 * width_scale
    img_layer = Image.new("RGBA", (int(length * 1.4), int(length * 0.6)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(img_layer)
    lh, lw = img_layer.size[1], img_layer.size[0]
    cy2 = lh / 2
    ld.ellipse([4, cy2 - r, 4 + 2 * r, cy2 + r], outline=color, width=max(3, int(r * 0.35)))
    shaft_x0 = 4 + 2 * r
    shaft_x1 = lw - 10
    ld.line([shaft_x0, cy2, shaft_x1, cy2], fill=color, width=max(3, int(r * 0.4)))
    ld.line([shaft_x1 - 14, cy2, shaft_x1 - 14, cy2 + r * 0.8], fill=color, width=max(3, int(r * 0.35)))
    ld.line([shaft_x1, cy2, shaft_x1, cy2 + r * 1.1], fill=color, width=max(3, int(r * 0.35)))
    rotated = img_layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    return rotated
