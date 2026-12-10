"""Build img/*.webp, the OG image and the icons from the client's photos in _src/zip.
Run: python3 _build/images.py   (needs Pillow)

_src/ is not published (see .gitignore). The two FB flyer graphics and
unnamed.jpg (a restaurant photo, not his work) are deliberately skipped.
"""
import os, glob, json
from PIL import Image, ImageOps, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src/zip')
OUT = os.path.join(ROOT, 'img')
WIDTHS = (('sm', 480, 64), ('md', 960, 68), ('lg', 1600, 70))
ACCENT = (232, 178, 58)
INK = (14, 14, 15)

# key -> source file prefix (FB/IG download names)
PHOTOS = {
    'porsche-911-front': '780158482',
    'porsche-911-parking-lot': '778486235',
    'porsche-911-wheel': '770938270',
    'traverse-front': '768433115',
    'traverse-side': '771309541',
    'traverse-front-before': '768638088',
    'traverse-front-after': '769553678',
    'traverse-rear-before': '770689398',
    'traverse-rear-after': '771541363',
    'tundra-front-before': '766221541',
    'tundra-front-after': '766320852',
    'tundra-rear-before': '766287920',
    'tundra-rear-after': '766074667',
    'explorer-rear-seats': '913227189',
    'explorer-driver-seat': '916919994',
    'explorer-door-panel': '917246791',
    'explorer-front-door': '919275314',
    'explorer-rear-doors': '922697904',
    'suburban-front': '923082158',
    'suburban-front-angle': '928262796',
    'suburban-second-row': '920793660',
    'suburban-driver-seat': '925879960',
    'suburban-console': '926882328',
    'suburban-car-seat': '927573280',
    'suburban-third-row': '928232664',
}


def load(prefix):
    f = glob.glob(os.path.join(SRC, prefix + '*.jpg'))[0]
    return ImageOps.exif_transpose(Image.open(f)).convert('RGB')


sizes = {}


def save(im, name, widths=WIDTHS):
    """Write {name}-sm/md/lg.webp; sizes.json records the real pixel sizes for srcset."""
    for tag, w, q in widths:
        w = min(w, im.width)
        r = im if im.width == w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        fn = f'{name}-{tag}.webp'
        r.save(os.path.join(OUT, fn), 'WEBP', quality=q, method=6)
        sizes[fn] = [r.width, r.height]


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, '*')):
        os.remove(f)
    for key, prefix in PHOTOS.items():
        save(load(prefix), key)
    # Hero: an extra 800px file so a phone does not download the 960px one
    save(load(PHOTOS['porsche-911-front']), 'porsche-911-front', widths=(('xs', 800, 62),))

    # Open Graph: 1200x630 crop of the Porsche, car centred
    im = load('778486235')
    w = im.width; h = round(w * 630 / 1200); top = round(im.height * 0.42) - h // 2
    og = im.crop((0, top, w, top + h)).resize((1200, 630), Image.LANCZOS)
    og.save(os.path.join(OUT, 'og-image.jpg'), 'JPEG', quality=82, optimize=True, progressive=True)

    # Icons: "EM" monogram, accent on near-black
    font_path = os.path.join(ROOT, '_src/saira-sc-700.ttf')
    for size, fn in ((180, 'apple-touch-icon.png'), (48, 'favicon-48.png')):
        s = size * 4
        ic = Image.new('RGB', (s, s), INK)
        d = ImageDraw.Draw(ic)
        font = ImageFont.truetype(font_path, int(s * 0.5))
        bb = d.textbbox((0, 0), 'EM', font=font)
        d.text(((s - (bb[2] - bb[0])) / 2 - bb[0], (s - (bb[3] - bb[1])) / 2 - bb[1]), 'EM', font=font, fill=ACCENT)
        ic.resize((size, size), Image.LANCZOS).save(os.path.join(ROOT, fn), optimize=True)

    with open(os.path.join(ROOT, '_build/sizes.json'), 'w') as fh:
        json.dump(sizes, fh, indent=0, sort_keys=True)
    total = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
    print(len(os.listdir(OUT)), 'files,', total // 1024, 'KB')


if __name__ == '__main__':
    main()
