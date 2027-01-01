#!/usr/bin/env python3
"""Change the portfolio's accent colour and wallpaper.

Examples:
  python3 customise.py --accent "#2F5D8A"      (on Windows: py customise.py ...)
  python3 customise.py --wallpaper my-photo.jpg
  python3 customise.py --accent "#2F5D8A" --wallpaper my-photo.jpg --wallpaper-dark my-photo-night.jpg

--accent      Any colour as #RRGGBB. Every red and pink in index.html and favicon.svg
              moves to that colour, keeping its lightness, in light and dark mode.
              Run it once from the original colours; to change it again, start from a
              fresh copy of index.html.
--wallpaper   A photo, best portrait and at least 1300 x 2800 pixels. It is cropped to
              fill, saved as work/wp-photo.jpg, and the glass on the icons is drawn from it.
--wallpaper-dark  Optional photo for dark mode. Without it, a darker copy of --wallpaper is used.

Needs Python 3 and Pillow (python3 -m pip install pillow).
"""
import argparse, base64, colorsys, io, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = (0xA3, 0x24, 0x3B)   # the template's own accent


def hls(rgb):
    return colorsys.rgb_to_hls(*[c / 255 for c in rgb])


def rgb_of(h, l, s):
    return tuple(round(max(0, min(1, c)) * 255) for c in colorsys.hls_to_rgb(h, l, s))


def is_accent(rgb):
    h, l, s = hls(rgb)
    deg = h * 360
    return s >= 0.3 and (deg >= 330 or deg <= 12) and 0.08 < l < 0.93


def recolour(text, target):
    th, tl, ts = hls(target)
    bh, bl, bs = hls(BASE)

    def move(rgb):
        if rgb == BASE:
            return target
        if not is_accent(rgb):
            return rgb
        h, l, s = hls(rgb)
        s2 = max(0, min(1, s * (ts / bs if bs else 1)))
        return rgb_of(th, l, s2)

    def hexsub(m):
        rgb = tuple(int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4))
        new = move(rgb)
        if new == rgb:
            return m.group(0)
        return '#%02X%02X%02X' % new

    def rgbasub(m):
        rgb = tuple(int(m.group(i)) for i in (1, 2, 3))
        new = move(rgb)
        if new == rgb:
            return m.group(0)
        return 'rgba(%d,%d,%d,%s)' % (*new, m.group(4))

    text = re.sub(r'#([0-9A-Fa-f]{6})\b', hexsub, text)
    text = re.sub(r'rgba\((\d+),(\d+),(\d+),([0-9.]+)\)', rgbasub, text)
    return text


def fill(img, w=1300, h=2800):
    from PIL import Image
    img = img.convert('RGB')
    scale = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def tiny(img):
    from PIL import Image, ImageFilter
    small = img.resize((24, 52), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
    buf = io.BytesIO()
    small.save(buf, 'JPEG', quality=60)
    return base64.b64encode(buf.getvalue()).decode()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--accent')
    ap.add_argument('--wallpaper')
    ap.add_argument('--wallpaper-dark')
    a = ap.parse_args()
    if not (a.accent or a.wallpaper):
        ap.print_help()
        return 1
    page = ROOT / 'index.html'
    text = page.read_text(encoding='utf-8')

    if a.accent:
        m = re.fullmatch(r'#?([0-9A-Fa-f]{6})', a.accent.strip())
        if not m:
            sys.exit('Give the colour as #RRGGBB, for example #2F5D8A')
        target = tuple(int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4))
        text = recolour(text, target)
        fav = ROOT / 'favicon.svg'
        fav.write_text(recolour(fav.read_text(encoding='utf-8'), target), encoding='utf-8')
        print('Accent changed to #%02X%02X%02X' % target)

    if a.wallpaper:
        from PIL import Image, ImageEnhance
        light = fill(Image.open(a.wallpaper))
        if a.wallpaper_dark:
            dark = fill(Image.open(a.wallpaper_dark))
        else:
            dark = ImageEnhance.Brightness(light).enhance(0.42)
        light.save(ROOT / 'work/wp-photo.jpg', quality=84)
        dark.save(ROOT / 'work/wp-photo-dark.jpg', quality=84)
        previews = [tiny(light), tiny(dark)]
        n = [0]

        def sub(m):
            i = min(n[0], 1)
            n[0] += 1
            return '--wp-low:url(data:image/jpeg;base64,' + previews[i] + ')'
        text = re.sub(r'--wp-low:url\(data:image/jpeg;base64,[A-Za-z0-9+/=]+\)', sub, text)
        print('Wallpaper saved as work/wp-photo.jpg and work/wp-photo-dark.jpg')

    page.write_text(text, encoding='utf-8')
    print('Done. Open index.html to check it, in light and dark mode.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
