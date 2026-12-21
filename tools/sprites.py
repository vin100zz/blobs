"""Cut the sprite sheets in assets/ into sprites and embed them in index.html.

Each sheet is a grid of items on a transparent background (or, for the sheets in
LOOSE, items laid out roughly in rows). Every item is trimmed to its visible pixels, scaled down, encoded as WebP and written into index.html,
between the "sprites:begin" and "sprites:end" markers, as data URIs. The game
stays a single file that opens from disk: images from data URIs can be read back
from a canvas, which the terrain needs to build its collision mask.

Textures are tileable surfaces: they become a square of grey levels around 128,
with a set contrast, that the game uses to modulate the brightness of the terrain.

Usage: python tools/sprites.py          (needs Pillow and numpy)
"""
import base64
import io
import pathlib
import re

import numpy as np
from PIL import Image, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent

# sheet -> (columns, rows, names of the cells row by row, largest side in pixels)
SHEETS = {
    'assets/hats.png': (4, 4, [(f'hat{i}', 112) for i in range(4, 20)]),
    'assets/interface.png': (4, 4, [
        (name, 196 if i < 4 else 144) for i, name in enumerate(
            'face0 face1 face2 face3 parcel kit canopy memorial gateway timer cup dice sock watch lens sound'.split())
    ]),
    'assets/props-sheet.png': (4, 2, [
        ('tree', 320), ('cactus', 320), ('pine', 320), ('dead', 320),
        ('crate', 128), ('health', 128), ('grave', 128), ('barrel', 128),
    ]),
    # white clay, recoloured per team by the game
    'assets/blob-sheet.png': (2, 1, [('blob', 192), ('arm', 96)]),
    # white clay, recoloured per landscape by the game
    'assets/clouds-sheet.png': (1, 3, [('cloud0', 400), ('cloud1', 400), ('cloud2', 400)]),
    # the sun and the smoke are white clay, recoloured by the game
    'assets/sky-sheet.png': (3, 2, [
        ('plane', 256), ('chute', 192), ('sun', 192),
        ('girder', 256), ('smoke0', 128), ('smoke1', 128),
    ]),
    # weapons held by the blobs, pointing right, then what they fire or drop
    'assets/weapons-sheet.png': (4, 3, [
        ('bazooka', 160), ('homing', 160), ('shotgun', 160), ('uzi', 160),
        ('bat', 160), ('grenade', 96), ('cluster', 96), ('rocket', 128),
        ('missile', 128), ('bomb', 128), ('dynamite', 128), ('mine', 96),
    ]),
    'assets/specials-sheet.png': (4, 3, [
        (name, 160) for name in
        'banana meteor sheep holy volcano blackhole cow glove hive magnet duck tornado'.split()
    ]),
    # a fragment of the cluster grenade, the teleporter's portal and the hourglass for skipping a turn
    'assets/misc-sheet.png': (3, 1, [('frag', 64), ('portal', 128), ('hourglass', 128)]),
    # white clay, recoloured by the game: the bursts of the explosions, a splash drop, crumbs of the ground
    'assets/effects-sheet.png': (3, 2, [
        ('burst0', 256), ('burst1', 256), ('drop', 48),
        ('crumb0', 48), ('crumb1', 48), ('crumb2', 48),
    ]),
}
WORLDS = ('prairie desert banquise volcan jungle mars foret patisserie '
          'pirates halloween royaume ocean prehistoire jouets ciel').split()
SHEETS['assets/world-5.png'] = (4, 4, [
    (f'{key}{j}', 208 if j < 7 else 88)
    for key in WORLDS[:4] for j in range(5, 9)])
for i in range(3):
    SHEETS[f'assets/world-{i+2}.png'] = (5, 5, [
        (f'{key}{j}', 208 if j < 3 else 72)
        for key in WORLDS[i*5:i*5+5] for j in range(5)])


def landscapes():
    for i in range(2):
        atlas = Image.open(ROOT / f'assets/world-{i}.png').convert('RGB')
        for key, cell in zip(WORLDS[i*8:], grid(atlas, 2, 4)):
            scene = cell.crop((3, 3, cell.width-3, cell.height-3))
            buf = io.BytesIO()
            scene.save(buf, 'WEBP', quality=88, method=6)
            yield key, scene.size, buf.getvalue()


# sheets whose items stray across the lines of a regular grid: they are cut around each item instead
LOOSE = {'assets/weapons-sheet.png'}
# texture -> (name, side of the tile in pixels: a power of two, the game wraps it with a bit mask)
TEXTURES = {
    'assets/clay-texture.png': ('clay', 256),
}
ALPHA_MIN = 24   # pixels fainter than this do not count when trimming
PAD = 2          # transparent margin kept around each sprite, in output pixels
QUALITY = 90
TEX_STD = 32     # contrast of a texture: standard deviation of its grey levels around 128


def grid(im, cols, rows):
    """The cells of a regular grid, row by row."""
    cw, ch = im.width / cols, im.height / rows
    for k in range(cols * rows):
        c, r = k % cols, k // cols
        yield im.crop((round(c * cw), round(r * ch), round((c + 1) * cw), round((r + 1) * ch)))


def islands(im, cols, rows, step=4):
    """The items of a sheet, each alone on a transparent sheet, row by row: its cols * rows largest
    separate shapes. Parts of an item a few pixels apart (a fuse, a ring) stay with it; crumbs are dropped."""
    mask = im.getchannel('A').point(lambda a: 255 if a >= ALPHA_MIN else 0)
    # a coarse mask (a cell is on if any of its pixels is), grown a little so that near parts join up
    a = np.asarray(mask.reduce(step).point(lambda a: 255 if a else 0).filter(ImageFilter.MaxFilter(3))) > 0
    label = np.zeros(a.shape, np.int32)
    shapes = []   # (cells, mean x, mean y, label)
    h, w = a.shape
    for y0, x0 in zip(*np.nonzero(a)):
        if label[y0, x0]:
            continue
        n = len(shapes) + 1
        label[y0, x0] = n
        todo, ys, xs = [(y0, x0)], [], []
        while todo:
            y, x = todo.pop()
            ys.append(y)
            xs.append(x)
            for v, u in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= v < h and 0 <= u < w and a[v, u] and not label[v, u]:
                    label[v, u] = n
                    todo.append((v, u))
        shapes.append((len(ys), np.mean(xs), np.mean(ys), n))
    if len(shapes) < cols * rows:
        raise SystemExit(f'{len(shapes)} separate items found, {cols * rows} expected')
    big = sorted(shapes, reverse=True)[:cols * rows]
    big.sort(key=lambda s: s[2])
    rows_ = [sorted(big[r * cols:(r + 1) * cols], key=lambda s: s[1]) for r in range(rows)]
    label = label.repeat(step, 0).repeat(step, 1)[:im.height, :im.width]
    alpha = np.asarray(im.getchannel('A'))
    for _, _, _, n in (s for row in rows_ for s in row):
        item = im.copy()
        item.putalpha(Image.fromarray(np.where(label == n, alpha, 0).astype(np.uint8)))
        yield item


def scenery_grid(im, cols, rows):
    """Snap approximate cell boundaries to the closest transparent gutter."""
    alpha = np.asarray(im.getchannel('A')) >= ALPHA_MIN

    def boundaries(occupied, count):
        size = len(occupied)
        gaps = np.flatnonzero(~occupied)
        yield 0
        for i in range(1, count):
            target = round(i * size / count)
            gap = min(gaps, key=lambda x: abs(x - target), default=None)
            if gap is None or abs(gap - target) > size / count / 6:
                raise ValueError(f'No clear sprite boundary near {target}')
            yield int(gap)
        yield size

    xs = list(boundaries(alpha.any(axis=0), cols))
    ys = list(boundaries(alpha.any(axis=1), rows))
    for y, bottom in zip(ys, ys[1:]):
        for x, right in zip(xs, xs[1:]):
            yield im.crop((x, y, right, bottom))


def cut(sheet, cols, rows, cells):
    im = Image.open(ROOT / sheet).convert('RGBA')
    split = scenery_grid if sheet.startswith('assets/world-') else islands if sheet in LOOSE else grid
    for (name, size), cell in zip(cells, split(im, cols, rows)):
        box = cell.getchannel('A').point(lambda a: 255 if a >= ALPHA_MIN else 0).getbbox()
        if not box:
            raise SystemExit(f'{sheet}: cell {name} is empty')
        cell = cell.crop(box)
        k = (size - 2 * PAD) / max(cell.size)
        if k < 1:
            # premultiplied alpha, so transparent pixels do not bleed a dark fringe
            cell = cell.convert('RGBa').resize((round(cell.width * k), round(cell.height * k)), Image.LANCZOS).convert('RGBA')
        out = Image.new('RGBA', (cell.width + 2 * PAD, cell.height + 2 * PAD))
        out.paste(cell, (PAD, PAD))
        buf = io.BytesIO()
        out.save(buf, 'WEBP', quality=QUALITY, alpha_quality=100, method=6)
        yield name, out.size, buf.getvalue()


def texture(path, size):
    im = Image.open(ROOT / path).convert('L')
    side = min(im.size)
    im = im.crop(((im.width - side) // 2, (im.height - side) // 2,
                  (im.width + side) // 2, (im.height + side) // 2)).resize((size, size), Image.LANCZOS)
    a = np.asarray(im, dtype=np.float32)
    # a tile only wraps well if its opposite edges match about as well as neighbouring pixels do
    seam = (abs(a[:, 0] - a[:, -1]).mean() + abs(a[0] - a[-1]).mean()) / 2
    inner = (abs(np.diff(a, axis=1)).mean() + abs(np.diff(a, axis=0)).mean()) / 2
    if seam > 1.5 * inner:
        print(f'warning: {path} does not tile well (edges differ by {seam:.1f}, neighbours by {inner:.1f})')
    a = np.clip(128 + (a - a.mean()) * (TEX_STD / a.std()), 0, 255).astype(np.uint8)
    buf = io.BytesIO()
    Image.fromarray(a).convert('RGB').save(buf, 'WEBP', quality=QUALITY, method=6)
    return (size, size), buf.getvalue()


def main():
    lines, total = [], 0
    items = [item for sheet, (cols, rows, cells) in SHEETS.items() for item in cut(sheet, cols, rows, cells)]
    items += [(name, *texture(path, size)) for path, (name, size) in TEXTURES.items()]
    items.extend(landscapes())
    for name, (w, h), data in items:
        total += len(data)
        print(f'{name:8} {w:4} x {h:<4} {len(data) / 1024:6.1f} KB')
        lines.append(f"{name}:'data:image/webp;base64,{base64.b64encode(data).decode()}'")
    block = ('<script>/* sprites:begin - generated by tools/sprites.py from assets/, do not edit by hand */\n'
             'const SPRITES={' + ',\n'.join(lines) + '};\n/* sprites:end */</script>')
    page = ROOT / 'index.html'
    eol = '\r\n' if b'\r\n' in page.read_bytes() else '\n'   # keep the checkout's line endings
    html = page.read_text(encoding='utf-8')
    pat = re.compile(r'<script>/\* sprites:begin.*?/\* sprites:end \*/</script>', re.S)
    if pat.search(html):
        html = pat.sub(lambda m: block, html)
    else:
        # first run: put the block just before the game's script
        i = html.index('<script>\n{')
        html = html[:i] + block + '\n' + html[i:]
    page.write_text(html, encoding='utf-8', newline=eol)
    print(f'{total / 1024:.1f} KB of images written to index.html')


if __name__ == '__main__':
    main()
