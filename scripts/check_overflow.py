#!/usr/bin/env python3
"""Conservative SVG text-width and canvas-boundary estimator for the examples."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SAFE = (44.0, 28.0, 1556.0, 874.0)


def local_name(tag):
    return tag.rsplit('}', 1)[-1]


def numeric(value, default=0.0):
    if value is None:
        return default
    value = value.strip().replace('px', '')
    try:
        return float(value)
    except ValueError:
        return default


def text_width(value, size):
    width = 0.0
    for char in value:
        if char.isspace():
            width += size * 0.31
        elif ord(char) < 128:
            width += size * 0.62
        else:
            width += size * 1.05
    return width


def rects_for(root):
    found = []
    for element in root.iter():
        if local_name(element.tag) != 'rect':
            continue
        x = numeric(element.get('x'))
        y = numeric(element.get('y'))
        w = numeric(element.get('width'))
        h = numeric(element.get('height'))
        fill = element.get('fill', '')
        if w <= 0 or h <= 0 or (x == 0 and y == 0 and w >= 1599 and h >= 899):
            continue
        # A full-canvas background is not a text container.
        if fill in {'#faf7ef', 'class:bg'} and w >= 1500 and h >= 850:
            continue
        found.append((x, y, x + w, y + h, w * h))
    return found


def inspect(path):
    root = ET.parse(path).getroot()
    rects = rects_for(root)
    warnings = []
    checked = 0
    for element in root.iter():
        if local_name(element.tag) != 'text':
            continue
        value = ''.join(element.itertext()).strip()
        if not value:
            continue
        checked += 1
        size = numeric(element.get('font-size'), 16.0)
        x = numeric(element.get('x'))
        y = numeric(element.get('y'))
        anchor = element.get('text-anchor', 'start')
        width = text_width(value, size)
        left = x - width / 2 if anchor == 'middle' else (x - width if anchor == 'end' else x)
        right = left + width
        top = y - size * 0.9
        bottom = y + size * 0.25
        if left < SAFE[0] or right > SAFE[2] or top < SAFE[1] or bottom > SAFE[3]:
            warnings.append(f'canvas bound: {value!r} bbox=({left:.1f},{top:.1f},{right:.1f},{bottom:.1f})')
        # Step numbers are centered in circular badges, not inset like card prose.
        if value.isdigit() or value in {'7A', '7B'}:
            continue
        # Select the smallest non-background rect containing the estimated text box.
        containers = [r for r in rects if left >= r[0] + 2 and right <= r[2] - 2
                      and top >= r[1] + 1 and bottom <= r[3] - 1]
        # Titles and section headings may intentionally sit outside cards; canvas bounds still apply.
        if not containers:
            continue
        box = min(containers, key=lambda r: r[4])
        left_inset, right_inset = (18.0, 24.0) if box[4] > 10000 else (8.0, 8.0)
        if left < box[0] + left_inset or right > box[2] - right_inset:
            warnings.append(f'card right/left clearance: {value!r} width={width:.1f}px box=({box[0]:.0f},{box[1]:.0f},{box[2]:.0f},{box[3]:.0f})')
    return checked, warnings


def main():
    paths = sorted((ROOT / 'examples').glob('*.svg'))
    if not paths:
        print('ERROR: no example SVG files found', file=sys.stderr)
        return 2
    total = 0
    failed = False
    for path in paths:
        checked, warnings = inspect(path)
        total += len(warnings)
        print(f'{path.relative_to(ROOT)}: {checked} text elements, {len(warnings)} warning(s)')
        for warning in warnings:
            print(f'  WARN: {warning}')
        failed |= bool(warnings)
    print(f'Total: {total} warning(s) across {len(paths)} SVG file(s)')
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
