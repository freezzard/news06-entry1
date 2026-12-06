"""Card art and text helpers for the broadsheet.

Each hero and mid card carries a small procedural scene drawn with plain
shapes: skylines, domes, drums, waves and bars. Scenes scale to any band
height by working in fractions of the box they are given. Text is
wrapped by measured width so no line ever leaves its box.
"""

from PIL import ImageDraw

INK = (20, 33, 61)
PAPER = (247, 241, 222)
CARD = (255, 253, 245)
RULE = (180, 35, 24)
GOLD = (176, 141, 58)
TEAL = (36, 104, 110)
SKY = (120, 165, 200)
DUSK = (233, 150, 90)
NIGHT = (44, 62, 96)


def wrap_lines(draw, text, font, width):
    """Split text into lines that each fit inside width pixels."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if current == "" else current + " " + word
        fits = draw.textlength(trial, font=font) <= width
        if fits:
            current = trial
        if not fits:
            if current != "":
                lines.append(current)
            current = word
    if current != "":
        lines.append(current)
    return lines


def draw_wrapped(draw, text, font, x, y, width, fill, spacing=3):
    """Draw wrapped text and return the y just below the last line."""
    lines = wrap_lines(draw, text, font, width)
    top = y
    for line in lines:
        draw.text((x, top), line, font=font, fill=fill)
        top += font.size + spacing
    return top


def wrapped_height(draw, text, font, width, spacing=3):
    """Measure the pixel height wrapped text would take."""
    lines = wrap_lines(draw, text, font, width)
    total = len(lines) * (font.size + spacing) - spacing
    return total


def fit_check(draw, text, font, width):
    """True when every wrapped line fits inside width pixels."""
    lines = wrap_lines(draw, text, font, width)
    bad = [line for line in lines if draw.textlength(line, font=font) > width]
    return len(bad) == 0


def scene_skyline(draw, box):
    """Gaza tower block under a dusk sky with smoke and lit windows."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=DUSK)
    draw.rectangle([x0, y1 - h * 0.20, x1, y1], fill=(90, 70, 60))
    towers = [(0.04, 0.20, 0.62), (0.28, 0.16, 0.76), (0.48, 0.22, 0.55), (0.74, 0.18, 0.70)]
    for fx, fw, fh in towers:
        tx = x0 + w * fx
        tw = w * fw
        th = h * fh
        draw.rectangle([tx, y1 - h * 0.20 - th, tx + tw, y1 - h * 0.20], fill=INK)
        for wy in (0.30, 0.55, 0.78):
            draw.rectangle([tx + tw * 0.20, y1 - h * 0.20 - th * wy, tx + tw * 0.38, y1 - h * 0.20 - th * wy + 3], fill=(250, 220, 140))
            draw.rectangle([tx + tw * 0.60, y1 - h * 0.20 - th * wy, tx + tw * 0.78, y1 - h * 0.20 - th * wy + 3], fill=(250, 220, 140))
    draw.ellipse([x0 + w * 0.80, y0 + h * 0.08, x0 + w * 0.94, y0 + h * 0.08 + h * 0.30], fill=(250, 220, 140))
    draw.ellipse([x0 + w * 0.36, y0 + h * 0.06, x0 + w * 0.50, y0 + h * 0.06 + h * 0.32], fill=(120, 110, 105))
    draw.ellipse([x0 + w * 0.44, y0 + h * 0.02, x0 + w * 0.58, y0 + h * 0.02 + h * 0.30], fill=(140, 130, 125))


def scene_capitol(draw, box):
    """US Capitol dome on a pale sky, wings either side."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(196, 214, 228))
    draw.rectangle([x0, y1 - h * 0.18, x1, y1], fill=(150, 170, 150))
    cx = x0 + w / 2
    draw.rectangle([x0 + w * 0.04, y1 - h * 0.52, x0 + w * 0.30, y1 - h * 0.18], fill=(245, 242, 230))
    draw.rectangle([x1 - w * 0.30, y1 - h * 0.52, x1 - w * 0.04, y1 - h * 0.18], fill=(245, 242, 230))
    draw.rectangle([cx - w * 0.20, y1 - h * 0.62, cx + w * 0.20, y1 - h * 0.18], fill=(245, 242, 230))
    draw.rectangle([cx - w * 0.13, y1 - h * 0.78, cx + w * 0.13, y1 - h * 0.60], fill=(245, 242, 230))
    draw.pieslice([cx - w * 0.13, y1 - h * 1.06, cx + w * 0.13, y1 - h * 0.62], 180, 360, fill=(245, 242, 230))
    draw.rectangle([cx - 1, y1 - h * 1.14, cx + 1, y1 - h * 1.02], fill=INK)
    for fx in (0.08, 0.16, 0.24):
        draw.rectangle([x0 + w * fx, y1 - h * 0.48, x0 + w * fx + 3, y1 - h * 0.22], fill=INK)
        draw.rectangle([x1 - w * fx - 3, y1 - h * 0.48, x1 - w * fx, y1 - h * 0.22], fill=INK)


def scene_ballot(draw, box):
    """Three marble drums in green, blue and red."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(222, 232, 214))
    drums = [(0.06, (46, 139, 87)), (0.38, (52, 92, 164)), (0.70, (180, 60, 50))]
    for fx, color in drums:
        draw.rectangle([x0 + w * fx, y0 + h * 0.34, x0 + w * (fx + 0.24), y1 - h * 0.10], fill=color, outline=INK, width=1)
        draw.ellipse([x0 + w * fx - 3, y0 + h * 0.20, x0 + w * (fx + 0.24) + 3, y0 + h * 0.44], fill=(250, 248, 240), outline=INK, width=1)
        draw.ellipse([x0 + w * (fx + 0.08), y0 + h * 0.06, x0 + w * (fx + 0.16), y0 + h * 0.26], fill=(240, 230, 180), outline=INK, width=1)


def scene_knesset(draw, box):
    """Columned hall with a menorah mark."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(210, 200, 170))
    draw.rectangle([x0, y1 - h * 0.16, x1, y1], fill=(120, 110, 90))
    for fx in (0.08, 0.32, 0.56, 0.80):
        draw.rectangle([x0 + w * fx, y0 + h * 0.30, x0 + w * fx + w * 0.07, y1 - h * 0.16], fill=(245, 242, 230))
        draw.rectangle([x0 + w * fx - 2, y0 + h * 0.26, x0 + w * fx + w * 0.07 + 2, y0 + h * 0.32], fill=(245, 242, 230))
    draw.rectangle([x0 + w * 0.04, y0 + h * 0.12, x1 - w * 0.04, y0 + h * 0.28], fill=(245, 242, 230))
    draw.arc([x0 + w * 0.40, y0 + h * 0.36, x0 + w * 0.52, y0 + h * 0.74], 0, 180, fill=GOLD, width=3)


def scene_dam(draw, box):
    """River dam wall with falling water."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(150, 190, 215))
    draw.rectangle([x0, y0 + h * 0.30, x1, y1 - h * 0.18], fill=(120, 120, 118))
    for fx in (0.16, 0.44, 0.72):
        draw.rectangle([x0 + w * fx, y0 + h * 0.30, x0 + w * fx + w * 0.07, y1 - h * 0.02], fill=(190, 220, 235))
    draw.rectangle([x0, y1 - h * 0.18, x1, y1], fill=(90, 140, 180))
    draw.line([(x0 + w * 0.04, y1 - h * 0.10), (x1 - w * 0.04, y1 - h * 0.10)], fill=(255, 255, 255), width=2)


def scene_yen(draw, box):
    """Yen coin over a rising chart line."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(232, 226, 205))
    pts = [(x0 + w * 0.06, y1 - h * 0.24), (x0 + w * 0.28, y1 - h * 0.46), (x0 + w * 0.50, y1 - h * 0.38), (x0 + w * 0.72, y1 - h * 0.68), (x0 + w * 0.90, y1 - h * 0.80)]
    draw.line(pts, fill=RULE, width=4)
    cx = x0 + w * 0.82
    cy = y0 + h * 0.30
    r = h * 0.32
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 200, 90), outline=INK, width=2)
    draw.line([(cx - r * 0.45, cy - r * 0.10), (cx + r * 0.45, cy - r * 0.10)], fill=INK, width=2)
    draw.line([(cx, cy - r * 0.45), (cx, cy + r * 0.45)], fill=INK, width=2)


def scene_flood(draw, box):
    """Flood waves over tent roofs."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(170, 200, 220))
    for fx in (0.05, 0.35, 0.65):
        draw.polygon([(x0 + w * fx, y0 + h * 0.56), (x0 + w * (fx + 0.13), y0 + h * 0.18), (x0 + w * (fx + 0.26), y0 + h * 0.56)], fill=(235, 225, 200))
    draw.rectangle([x0, y0 + h * 0.56, x1, y1], fill=(90, 140, 180))
    draw.arc([x0 + w * 0.04, y0 + h * 0.62, x0 + w * 0.32, y0 + h * 0.92], 200, 340, fill=(255, 255, 255), width=3)
    draw.arc([x0 + w * 0.60, y0 + h * 0.68, x0 + w * 0.94, y0 + h * 0.96], 200, 340, fill=(255, 255, 255), width=3)


def scene_phone(draw, box):
    """Phone with a lock mark for the age ban."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(215, 228, 240))
    cx = x0 + w / 2
    draw.rounded_rectangle([cx - w * 0.08, y0 + h * 0.08, cx + w * 0.08, y1 - h * 0.08], radius=6, fill=(40, 50, 70))
    draw.rectangle([cx - w * 0.06, y0 + h * 0.18, cx + w * 0.06, y1 - h * 0.20], fill=(150, 200, 230))
    draw.ellipse([cx - w * 0.022, y0 + h * 0.36, cx + w * 0.022, y0 + h * 0.58], fill=(250, 250, 250), outline=INK, width=1)
    draw.rectangle([cx - w * 0.028, y0 + h * 0.50, cx + w * 0.028, y0 + h * 0.68], fill=(250, 250, 250), outline=INK, width=1)


def scene_prison(draw, box):
    """Open cell bars with morning light."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(240, 225, 190))
    draw.ellipse([x0 + w * 0.76, y0 + h * 0.06, x0 + w * 0.76 + h * 0.40, y0 + h * 0.06 + h * 0.40], fill=(250, 210, 120))
    for fx in (0.07, 0.27, 0.47):
        draw.rectangle([x0 + w * fx, y0 + h * 0.10, x0 + w * fx + w * 0.05, y1 - h * 0.08], fill=INK)
    draw.rectangle([x0 + w * 0.67, y0 + h * 0.10, x0 + w * 0.72, y1 - h * 0.08], fill=INK)


def scene_forum(draw, box):
    """Forum podium with two flags."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(205, 220, 225))
    draw.rectangle([x0, y0 + h * 0.56, x1, y1], fill=(110, 130, 140))
    draw.polygon([(x0 + w * 0.08, y0 + h * 0.14), (x0 + w * 0.26, y0 + h * 0.28), (x0 + w * 0.08, y0 + h * 0.42)], fill=(180, 60, 50))
    draw.polygon([(x1 - w * 0.26, y0 + h * 0.14), (x1 - w * 0.08, y0 + h * 0.28), (x1 - w * 0.26, y0 + h * 0.42)], fill=(60, 120, 90))
    draw.rectangle([x0 + w * 0.38, y0 + h * 0.48, x0 + w * 0.60, y1 - h * 0.10], fill=(245, 242, 230))
    draw.rectangle([x0 + w * 0.38, y0 + h * 0.44, x0 + w * 0.60, y0 + h * 0.52], fill=(220, 215, 200))


def scene_azores(draw, box):
    """Island street with flood water and a car."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    draw.rectangle([x0, y0, x1, y1], fill=(190, 205, 190))
    draw.polygon([(x0 + w * 0.03, y0 + h * 0.46), (x0 + w * 0.22, y0 + h * 0.12), (x0 + w * 0.41, y0 + h * 0.46)], fill=(140, 160, 140))
    draw.rectangle([x0, y0 + h * 0.46, x1, y1], fill=(90, 140, 180))
    draw.rounded_rectangle([x0 + w * 0.34, y0 + h * 0.50, x0 + w * 0.68, y0 + h * 0.80], radius=4, fill=(200, 60, 50))
    draw.rectangle([x0 + w * 0.40, y0 + h * 0.54, x0 + w * 0.62, y0 + h * 0.68], fill=(180, 220, 240))
    draw.ellipse([x0 + w * 0.38, y0 + h * 0.76, x0 + w * 0.38 + h * 0.14, y0 + h * 0.76 + h * 0.14], fill=INK)
    draw.ellipse([x0 + w * 0.56, y0 + h * 0.76, x0 + w * 0.56 + h * 0.14, y0 + h * 0.76 + h * 0.14], fill=INK)


SCENES = {
    "skyline": scene_skyline,
    "capitol": scene_capitol,
    "ballot": scene_ballot,
    "knesset": scene_knesset,
    "dam": scene_dam,
    "yen": scene_yen,
    "flood": scene_flood,
    "phone": scene_phone,
    "prison": scene_prison,
    "forum": scene_forum,
    "azores": scene_azores,
}


def draw_scene(draw, key, box):
    """Paint one procedural scene by key, falling back to skyline."""
    painter = SCENES.get(key)
    found = painter is not None
    if found:
        painter(draw, box)
        return
    scene_skyline(draw, box)


def badge_color(badge):
    """Badge fill by verification level."""
    table = {"CONFIRMED": (36, 104, 60), "OFFICIAL": (36, 80, 140), "REPORTED": (120, 90, 20)}
    found = table.get(badge)
    named = found is not None
    if named:
        return found
    return (90, 90, 90)
