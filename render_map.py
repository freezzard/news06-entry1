"""World map panel: real coastlines from a binary record.

The coastline record holds little-endian float pairs (lon, lat), with
NaN pairs splitting polylines. This module projects them with a plain
equirectangular map and draws numbered pins for the day's stories.
Two pins share one city, so they are drawn offset with leader lines.
Grid lines are drawn only for meridians and parallels that fall inside
the atlas window, so no stray line ever crosses the rest of the sheet.
"""

import math
import struct

from PIL import ImageDraw

OCEAN = (178, 214, 230)
LAND_LINE = (38, 54, 84)
GRID_LINE = (205, 222, 232)
PIN_FILL = (180, 35, 24)
PIN_TEXT = (255, 255, 255)
PIN_RING = (20, 33, 61)
LABEL_INK = (38, 54, 84)
LEADER = (120, 120, 120)

OFFSETS = {
    1: (-14, 12),
    4: (14, -12),
}


def load_coast(path):
    """Read the binary coastline record into a list of polylines."""
    raw = path.read_bytes()
    total = len(raw) // 8
    lines = []
    current = []
    idx = 0
    while idx < total:
        lon, lat = struct.unpack_from("<ff", raw, idx * 8)
        idx += 1
        is_break = math.isnan(lon)
        if is_break:
            if len(current) > 1:
                lines.append(current)
            current = []
        if not is_break:
            current.append((lon, lat))
    if len(current) > 1:
        lines.append(current)
    return lines


class Atlas:
    """Equirectangular projection over a fixed lon/lat window."""

    def __init__(self, box, lon_min, lon_max, lat_min, lat_max):
        self.box = box
        self.lon_min = lon_min
        self.lon_max = lon_max
        self.lat_min = lat_min
        self.lat_max = lat_max
        x0, y0, x1, y1 = box
        self.w = x1 - x0
        self.h = y1 - y0

    def project(self, lon, lat):
        """Map one lon/lat pair to pixel coordinates inside the box."""
        fx = (lon - self.lon_min) / (self.lon_max - self.lon_min)
        fy = (self.lat_max - lat) / (self.lat_max - self.lat_min)
        x0, y0, x1, y1 = self.box
        px = x0 + fx * (x1 - x0)
        py = y0 + fy * (y1 - y0)
        return (px, py)

    def inside(self, lon, lat):
        """True when the pair falls inside the projected window."""
        in_lon = self.lon_min <= lon <= self.lon_max
        in_lat = self.lat_min <= lat <= self.lat_max
        return in_lon and in_lat


def draw_graticule(draw, atlas):
    """Draw light lon/lat grid lines every 30 degrees, inside the box."""
    for lon in range(-150, 181, 30):
        shown = atlas.lon_min <= lon <= atlas.lon_max
        if shown:
            ax, ay = atlas.project(lon, atlas.lat_max)
            bx, by = atlas.project(lon, atlas.lat_min)
            draw.line([(ax, ay), (bx, by)], fill=GRID_LINE, width=1)
    for lat in range(-60, 91, 30):
        shown = atlas.lat_min <= lat <= atlas.lat_max
        if shown:
            ax, ay = atlas.project(atlas.lon_min, lat)
            bx, by = atlas.project(atlas.lon_max, lat)
            draw.line([(ax, ay), (bx, by)], fill=GRID_LINE, width=1)


def draw_coast(draw, atlas, lines):
    """Draw coastline polylines, clipped to the atlas window."""
    x0, y0, x1, y1 = atlas.box
    for line in lines:
        pts = []
        for lon, lat in line:
            shown = atlas.inside(lon, lat)
            if shown:
                pts.append(atlas.project(lon, lat))
            if len(pts) > 1 and not shown:
                draw.line(pts, fill=LAND_LINE, width=1)
                pts = []
        if len(pts) > 1:
            draw.line(pts, fill=LAND_LINE, width=1)


def draw_pin(draw, atlas, number, lon, lat, font):
    """Draw one numbered pin marker at a lon/lat position."""
    px, py = atlas.project(lon, lat)
    shift = OFFSETS.get(number)
    moved = shift is not None
    if moved:
        dx, dy = shift
        draw.line([(px, py), (px + dx, py + dy)], fill=LEADER, width=1)
        px += dx
        py += dy
    r = 9
    draw.ellipse([px - r, py - r, px + r, py + r], fill=PIN_FILL, outline=PIN_RING, width=1)
    label = str(number)
    tw = draw.textlength(label, font=font)
    draw.text((px - tw / 2, py - 6), label, font=font, fill=PIN_TEXT)


def draw_ocean_labels(draw, atlas, font):
    """Label the oceans so the panel reads as a real atlas."""
    spots = [
        (-140.0, 5.0, "PACIFIC"),
        (-40.0, -25.0, "ATLANTIC"),
        (75.0, -35.0, "INDIAN"),
        (-150.0, 70.0, "ARCTIC"),
    ]
    for lon, lat, name in spots:
        shown = atlas.inside(lon, lat)
        if shown:
            px, py = atlas.project(lon, lat)
            tw = draw.textlength(name, font=font)
            draw.text((px - tw / 2, py - 5), name, font=font, fill=(110, 140, 165))


def draw_map_panel(draw, atlas, lines, pins, fonts):
    """Paint the whole map panel: ocean, grid, coasts, pins, labels."""
    x0, y0, x1, y1 = atlas.box
    draw.rectangle([x0, y0, x1, y1], fill=OCEAN)
    draw_graticule(draw, atlas)
    draw_coast(draw, atlas, lines)
    draw_ocean_labels(draw, atlas, fonts["tiny"])
    for number in sorted(pins):
        lon, lat, _name = pins[number]
        shown = atlas.inside(lon, lat)
        if shown:
            draw_pin(draw, atlas, number, lon, lat, fonts["pin"])
    draw.rectangle([x0, y0, x1, y1], outline=LAND_LINE, width=1)


def draw_zoom_inset(draw, box, lines, pins, fonts):
    """Small Middle East zoom box inside the map panel."""
    zoom = Atlas(box, 22.0, 62.0, 10.0, 44.0)
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y1], fill=(222, 232, 238))
    draw_graticule(draw, zoom)
    draw_coast(draw, zoom, lines)
    for number in (1, 4, 9):
        lon, lat, _name = pins[number]
        shown = zoom.inside(lon, lat)
        if shown:
            draw_pin(draw, zoom, number, lon, lat, fonts["pin"])
    draw.rectangle([x0, y0, x1, y1], outline=LAND_LINE, width=1)
    label = "MIDDLE EAST ZOOM"
    tw = draw.textlength(label, font=fonts["tiny"])
    draw.text((x0 + (x1 - x0 - tw) / 2, y1 + 3), label, font=fonts["tiny"], fill=LABEL_INK)
