"""Render the Sunday 6 December 2026 broadsheet to entry.png.

Layout, top to bottom on a 1024x1024 cream sheet: navy masthead, three
hero cards, eight mid cards in two rows of four, a real-coastline world
map beside the region tally and the day's numbers, a UTC timeline,
eighteen numbered briefs, a date-check strip and a sources footer.
A seeded grain pass gives the sheet a newsprint feel and keeps the
render byte-identical on every run.
"""

import hashlib
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import data
import render_map
import render_zones

W = 1024
H = 1024
NAVY = (20, 33, 61)
CREAM = (247, 241, 222)
PAPER = (255, 253, 245)
INK = (20, 33, 61)
RED = (180, 35, 24)
GOLD = (176, 141, 58)
TEAL = (36, 104, 110)
MUTED = (90, 96, 110)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
GRAIN_SEED = 20261206
GRAIN_SPAN = 1
GRAIN_DENSITY = 0.7


def load_fonts():
    """Load the DejaVu family at the sizes the layout needs."""
    serif_b = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
    sans = os.path.join(FONT_DIR, "DejaVuSans.ttf")
    sans_b = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
    fonts = {
        "masthead": ImageFont.truetype(serif_b, 42),
        "mast_sub": ImageFont.truetype(sans_b, 13),
        "mast_note": ImageFont.truetype(sans_b, 9),
        "hero_head": ImageFont.truetype(serif_b, 16),
        "hero_sub": ImageFont.truetype(sans, 10),
        "hero_why": ImageFont.truetype(sans, 10),
        "tag": ImageFont.truetype(sans_b, 9),
        "mid_head": ImageFont.truetype(serif_b, 12),
        "mid_sub": ImageFont.truetype(sans, 9),
        "brief": ImageFont.truetype(sans, 10),
        "tiny": ImageFont.truetype(sans_b, 8),
        "small": ImageFont.truetype(sans, 9),
        "pin": ImageFont.truetype(sans_b, 9),
        "num": ImageFont.truetype(serif_b, 20),
        "bar": ImageFont.truetype(sans_b, 10),
    }
    return fonts


def badge_chip(draw, x, y, badge, fonts):
    """Draw one verification badge chip; returns its right edge."""
    fill = render_zones.badge_color(badge)
    tw = draw.textlength(badge, font=fonts["tiny"])
    w = int(tw) + 10
    h = 14
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=fill)
    draw.text((x + 5, y + 2), badge, font=fonts["tiny"], fill=(255, 255, 255))
    return x + w


def pin_disc(draw, x, y, number, fonts):
    """Draw one small numbered pin disc; returns its right edge."""
    r = 8
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=NAVY, width=1)
    label = str(number)
    tw = draw.textlength(label, font=fonts["pin"])
    draw.text((x + r - tw / 2, y + 3), label, font=fonts["pin"], fill=(255, 255, 255))
    return x + 2 * r


def draw_masthead(draw, fonts):
    """Navy masthead: date in serif, strap line, story-count box."""
    draw.rectangle([8, 8, 1016, 90], fill=NAVY)
    note = data.MASTHEAD_NOTE
    tw = draw.textlength(note, font=fonts["mast_note"])
    draw.text(((W - tw) / 2, 13), note, font=fonts["mast_note"], fill=(190, 170, 110))
    title = data.TITLE
    tw = draw.textlength(title, font=fonts["masthead"])
    draw.text(((W - tw) / 2, 26), title, font=fonts["masthead"], fill=CREAM)
    sub = data.SUBTITLE + "  -  " + data.STRAPLINE
    tw = draw.textlength(sub, font=fonts["mast_sub"])
    draw.text(((W - tw) / 2, 72), sub, font=fonts["mast_sub"], fill=(220, 215, 190))
    box = (868, 16, 1008, 82)
    draw.rectangle(box, outline=GOLD, width=1)
    draw.text((box[0] + 8, box[1] + 6), "DATED STORIES", font=fonts["tiny"], fill=GOLD)
    draw.text((box[0] + 8, box[1] + 20), "29", font=fonts["num"], fill=CREAM)
    draw.text((box[0] + 52, box[1] + 28), "5 CONTINENTS", font=fonts["tiny"], fill=CREAM)
    draw.text((box[0] + 8, box[1] + 48), "11 MAP PINS", font=fonts["tiny"], fill=(220, 215, 190))


def wrap_why(draw, text, fonts, width, label_width):
    """Wrap why-text with a hanging indent under the label."""
    words = text.split()
    lines = []
    current = ""
    first = True
    for word in words:
        limit = width - label_width - 8 if first else width
        trial = word if current == "" else current + " " + word
        fits = draw.textlength(trial, font=fonts["hero_why"]) <= limit
        if fits:
            current = trial
        if not fits:
            if current != "":
                lines.append(current)
            current = word
            first = False
    if current != "":
        lines.append(current)
    return lines


def draw_hero(draw, story, box, fonts):
    """One hero card: scene band, number row, headline, sub, why, badge."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y1], fill=PAPER, outline=NAVY, width=1)
    scene_box = (x0 + 1, y0 + 1, x1 - 1, y0 + 45)
    render_zones.draw_scene(draw, story["scene"], scene_box)
    num = str(story["num"])
    tw = draw.textlength(num, font=fonts["num"])
    draw.ellipse([x0 + 8, y0 + 50, x0 + 32, y0 + 74], fill=RED)
    draw.text((x0 + 20 - tw / 2, y0 + 53), num, font=fonts["num"], fill=(255, 255, 255))
    draw.text((x0 + 40, y0 + 54), story["tag"], font=fonts["tag"], fill=RED)
    hy = y0 + 78
    hw = x1 - x0 - 16
    head_lines = render_zones.wrap_lines(draw, story["headline"], fonts["hero_head"], hw)
    top = hy
    for line in head_lines[:2]:
        draw.text((x0 + 8, top), line, font=fonts["hero_head"], fill=INK)
        top += 19
    sy = top + 2
    sub_lines = render_zones.wrap_lines(draw, story["sub"], fonts["hero_sub"], hw)
    for line in sub_lines[:2]:
        draw.text((x0 + 8, sy), line, font=fonts["hero_sub"], fill=INK)
        sy += 13
    wy = sy + 3
    label = "WHY IT MATTERS"
    lw = draw.textlength(label, font=fonts["tag"])
    draw.text((x0 + 8, wy), label, font=fonts["tag"], fill=TEAL)
    why_lines = wrap_why(draw, story["why"], fonts, hw, int(lw))
    wx = x0 + 8 + int(lw) + 8
    wy2 = wy
    for idx, line in enumerate(why_lines[:2]):
        lx = wx if idx == 0 else x0 + 8
        draw.text((lx, wy2), line, font=fonts["hero_why"], fill=INK)
        wy2 += 13
    by = y1 - 18
    right = badge_chip(draw, x0 + 8, by, story["badge"], fonts)
    pin_disc(draw, right + 8, by - 1, story["pin"], fonts)


def draw_mid(draw, story, box, fonts):
    """One mid card: slim scene band, tag, headline, sub, badge."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y1], fill=PAPER, outline=NAVY, width=1)
    scene_box = (x0 + 1, y0 + 1, x1 - 1, y0 + 25)
    render_zones.draw_scene(draw, story["scene"], scene_box)
    num = str(story["num"])
    tw = draw.textlength(num, font=fonts["bar"])
    draw.ellipse([x0 + 6, y0 + 30, x0 + 26, y0 + 50], fill=RED)
    draw.text((x0 + 16 - tw / 2, y0 + 33), num, font=fonts["bar"], fill=(255, 255, 255))
    draw.text((x0 + 30, y0 + 32), story["tag"], font=fonts["tag"], fill=RED)
    hy = y0 + 54
    hw = x1 - x0 - 12
    head_lines = render_zones.wrap_lines(draw, story["headline"], fonts["mid_head"], hw)
    top = hy
    for line in head_lines[:2]:
        draw.text((x0 + 6, top), line, font=fonts["mid_head"], fill=INK)
        top += 13
    sy = top + 2
    sub_lines = render_zones.wrap_lines(draw, story["sub"], fonts["mid_sub"], hw)
    for line in sub_lines[:2]:
        draw.text((x0 + 6, sy), line, font=fonts["mid_sub"], fill=INK)
        sy += 11
    by = y1 - 14
    right = badge_chip(draw, x0 + 6, by, story["badge"], fonts)
    pin = story["pin"]
    if pin > 0:
        pin_disc(draw, right + 6, by - 1, pin, fonts)


def draw_map_row(draw, fonts, coast):
    """Map panel on the left, region bars and numbers on the right."""
    draw.text((8, 544), "WHERE SUNDAY HAPPENED - pins = story nos.", font=fonts["tag"], fill=NAVY)
    map_box = (8, 560, 438, 732)
    atlas = render_map.Atlas(map_box, -180.0, 180.0, -60.0, 84.0)
    render_map.draw_map_panel(draw, atlas, coast, data.PINS, fonts)
    inset = (446, 560, 620, 708)
    render_map.draw_zoom_inset(draw, inset, coast, data.PINS, fonts)
    draw.text((446, 722), "Pins 1-11 mark the stories.", font=fonts["small"], fill=MUTED)
    vx = 628
    draw.text((vx, 544), "STORIES BY REGION", font=fonts["tag"], fill=NAVY)
    top = 562
    max_count = 11
    for name, count in data.REGIONS:
        draw.text((vx, top), name, font=fonts["bar"], fill=INK)
        bar_x = vx + 110
        bar_w = int(220 * count / max_count)
        draw.rectangle([bar_x, top + 1, bar_x + bar_w, top + 13], fill=TEAL)
        draw.text((bar_x + bar_w + 6, top), str(count), font=fonts["bar"], fill=INK)
        top += 22
    ny = top + 2
    draw.text((vx, ny), "THE DAY IN NUMBERS", font=fonts["tag"], fill=NAVY)
    ny += 16
    tile_w = (1016 - vx) // 4
    for idx, (value, caption) in enumerate(data.NUMBERS):
        tx = vx + idx * tile_w
        draw.text((tx, ny), value, font=fonts["num"], fill=RED)
        cap_lines = render_zones.wrap_lines(draw, caption, fonts["small"], tile_w - 8)
        cy = ny + 24
        for line in cap_lines[:2]:
            draw.text((tx, cy), line, font=fonts["small"], fill=INK)
            cy += 11


def draw_timeline(draw, fonts):
    """Thin UTC timeline strip with seven dated ticks."""
    y = 738
    draw.rectangle([8, y, 1016, y + 16], fill=NAVY)
    draw.text((14, y + 3), "SUNDAY IN UTC", font=fonts["tiny"], fill=GOLD)
    x = 130
    step = 126
    for utc, label in data.TIMELINE:
        draw.text((x, y + 3), utc, font=fonts["tiny"], fill=(255, 255, 255))
        draw.text((x + 34, y + 3), label, font=fonts["tiny"], fill=(220, 215, 190))
        x += step


def draw_briefs(draw, fonts):
    """Eighteen numbered briefs in three columns of six."""
    draw.text((8, 760), "ALSO ON SUNDAY 6 DECEMBER", font=fonts["tag"], fill=NAVY)
    col_w = 328
    row_h = 29
    for idx, (num, tag, head, _sub, _pin) in enumerate(data.BRIEFS):
        col = idx // 6
        row = idx % 6
        x = 8 + col * (col_w + 8)
        y = 778 + row * row_h
        label = str(num) + "  " + tag + " - " + head
        lines = render_zones.wrap_lines(draw, label, fonts["brief"], col_w)
        top = y
        for line in lines[:2]:
            draw.text((x, top), line, font=fonts["brief"], fill=INK)
            top += 12
        draw.line([(x, y + 24), (x + col_w, y + 24)], fill=(210, 200, 175), width=1)


def draw_datecheck(draw, fonts):
    """Date-check strip: big stories dated before Sunday, left out."""
    y = 942
    draw.rectangle([8, y, 1016, y + 36], fill=(250, 238, 225), outline=RED, width=1)
    draw.text((14, y + 2), "DATE CHECK - big stories from 4-5 Dec, NOT Sunday news, so left out:", font=fonts["tag"], fill=RED)
    items = data.DATECHECK
    first = " - ".join(items[:4])
    second = " - ".join(items[4:])
    draw.text((14, y + 14), first, font=fonts["small"], fill=INK)
    draw.text((14, y + 25), second, font=fonts["small"], fill=INK)


def draw_footer(draw, fonts):
    """Sources and dating rule footer."""
    y = 984
    rule_lines = render_zones.wrap_lines(draw, data.FOOTER_RULE, fonts["small"], 1000)
    top = y
    for line in rule_lines:
        draw.text((8, top), line, font=fonts["small"], fill=MUTED)
        top += 11
    src_lines = render_zones.wrap_lines(draw, data.FOOTER_SOURCES, fonts["small"], 1000)
    for line in src_lines:
        draw.text((8, top), line, font=fonts["small"], fill=MUTED)
        top += 11


def add_grain(img):
    """Add seeded luminance grain; same seed gives the same bytes."""
    rng = np.random.default_rng(GRAIN_SEED)
    base = np.asarray(img).astype(np.int16)
    noise = rng.integers(-GRAIN_SPAN, GRAIN_SPAN + 1, size=(H, W, 1), dtype=np.int16)
    mask = rng.random((H, W, 1)) < GRAIN_DENSITY
    noise = np.where(mask, noise, 0)
    grained = np.clip(base + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(grained, mode="RGB")


def build():
    """Compose the sheet and write entry.png next to this file."""
    here = Path(__file__).resolve().parent
    coast = render_map.load_coast(here / "coast.bin")
    fonts = load_fonts()
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw, fonts)
    hero_boxes = [(8, 96, 340, 290), (348, 96, 680, 290), (688, 96, 1016, 290)]
    for story, box in zip(data.HEROES, hero_boxes):
        draw_hero(draw, story, box, fonts)
    mid_w = 244
    for idx, story in enumerate(data.MIDS):
        col = idx % 4
        row = idx // 4
        x0 = 8 + col * (mid_w + 8)
        y0 = 296 + row * 122
        draw_mid(draw, story, (x0, y0, x0 + mid_w, y0 + 120), fonts)
    draw_map_row(draw, fonts, coast)
    draw_timeline(draw, fonts)
    draw_briefs(draw, fonts)
    draw_datecheck(draw, fonts)
    draw_footer(draw, fonts)
    img = add_grain(img)
    out = here / "entry.png"
    img.save(out, optimize=True)
    raw = out.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    size = len(raw)
    print("entry.png bytes=%d sha256=%s" % (size, digest))
    return out


if __name__ == "__main__":
    build()
