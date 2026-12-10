"""Build index.html and es/index.html from _build/en.html and _build/es.html.

Run: python3 _build/build.py   (plain Python, no packages)

Tokens in the source pages:
  [[P]]                          path prefix to the site root ("./" or "../")
  [[img:key|alt|sizes|mode]]     responsive <img>; mode = lazy (default) or lcp
  [[gallery]]                    every work photo as a lightbox tile
  [[ba:key]]                     before/after <img> pair for the slider
Edit the source pages, never the generated ones.
"""
import os, re, json, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZES = json.load(open(os.path.join(ROOT, '_build/sizes.json')))

# Gallery order and alt text: (key, English alt, Spanish alt)
GALLERY = [
    ('porsche-911-front', 'Dark blue Porsche 911 after an exterior detail, paint reflecting the sky',
     'Porsche 911 azul oscuro después de un detallado exterior, con la pintura reflejando el cielo'),
    ('suburban-front-angle', 'White Chevrolet Suburban after a full detail, parked on gravel',
     'Chevrolet Suburban blanca después de un detallado completo, estacionada sobre grava'),
    ('traverse-front', 'Black Chevrolet Traverse after a detail, in front of a garage',
     'Chevrolet Traverse negra después del detallado, frente a un garaje'),
    ('porsche-911-wheel', 'Clean Porsche 911 wheel with red brake caliper, close up',
     'Rin limpio de un Porsche 911 con caliper rojo, en primer plano'),
    ('tundra-front-after', 'Toyota Tundra TRD Pro front seats and floor mats after interior detailing',
     'Asientos delanteros y tapetes de una Toyota Tundra TRD Pro después del detallado interior'),
    ('explorer-driver-seat', 'Ford Explorer driver seat and dashboard after interior detailing',
     'Asiento del conductor y tablero de una Ford Explorer después del detallado interior'),
    ('suburban-driver-seat', 'Chevrolet Suburban leather driver seat after interior detailing',
     'Asiento de piel del conductor de una Chevrolet Suburban después del detallado interior'),
    ('traverse-side', 'Black Chevrolet Traverse paint after an exterior wash',
     'Pintura de una Chevrolet Traverse negra después del lavado exterior'),
    ('explorer-rear-doors', 'Ford Explorer with all doors open after a full interior clean',
     'Ford Explorer con todas las puertas abiertas después de una limpieza interior completa'),
    ('suburban-second-row', 'Chevrolet Suburban second row leather seats after detailing',
     'Asientos de piel de la segunda fila de una Chevrolet Suburban después del detallado'),
    ('porsche-911-parking-lot', 'Porsche 911 freshly washed in a parking lot',
     'Porsche 911 recién lavado en un estacionamiento'),
    ('tundra-rear-after', 'Toyota Tundra rear bench seat and mats after interior detailing',
     'Asiento trasero y tapetes de una Toyota Tundra después del detallado interior'),
    ('explorer-door-panel', 'Ford Explorer light grey door panels and seats after cleaning',
     'Paneles de puerta y asientos gris claro de una Ford Explorer después de la limpieza'),
    ('suburban-console', 'Chevrolet Suburban center console and screen after interior detailing',
     'Consola central y pantalla de una Chevrolet Suburban después del detallado interior'),
    ('traverse-front-after', 'Chevrolet Traverse front seat and floor after interior detailing',
     'Asiento delantero y piso de una Chevrolet Traverse después del detallado interior'),
    ('suburban-front', 'White Chevrolet Suburban after a detail, next to a house',
     'Chevrolet Suburban blanca después del detallado, junto a una casa'),
    ('explorer-front-door', 'Ford Explorer front door and seat after interior cleaning',
     'Puerta y asiento delantero de una Ford Explorer después de la limpieza interior'),
    ('suburban-third-row', 'Chevrolet Suburban rear seats and mats after interior detailing',
     'Asientos traseros y tapetes de una Chevrolet Suburban después del detallado interior'),
    ('traverse-rear-after', 'Chevrolet Traverse second row seat after interior detailing',
     'Asiento de la segunda fila de una Chevrolet Traverse después del detallado interior'),
    ('explorer-rear-seats', 'Ford Explorer rear seats after interior cleaning',
     'Asientos traseros de una Ford Explorer después de la limpieza interior'),
    ('suburban-car-seat', 'Chevrolet Suburban second row with child seat, cleaned around it',
     'Segunda fila de una Chevrolet Suburban con silla de niño, limpia a su alrededor'),
    ('tundra-front-before', 'Before: Toyota Tundra front seat and muddy floor mats',
     'Antes: asiento delantero y tapetes con lodo de una Toyota Tundra'),
    ('tundra-rear-before', 'Before: Toyota Tundra rear seat and dirty carpet',
     'Antes: asiento trasero y alfombra sucia de una Toyota Tundra'),
    ('traverse-front-before', 'Before: Chevrolet Traverse front seat and dirty floor mat',
     'Antes: asiento delantero y tapete sucio de una Chevrolet Traverse'),
    ('traverse-rear-before', 'Before: Chevrolet Traverse second row with dust and dirt',
     'Antes: segunda fila de una Chevrolet Traverse con polvo y tierra'),
]

GALLERY_SIZES = '(min-width: 1200px) 280px, (min-width: 900px) 25vw, (min-width: 600px) 33vw, 50vw'


def srcset(P, key):
    out = []
    for tag in ('sm', 'xs', 'md', 'lg'):
        fn = f'{key}-{tag}.webp'
        if fn in SIZES:
            w = SIZES[fn][0]
            if not any(o.endswith(f' {w}w') for o in out):
                out.append(f'{P}img/{fn} {w}w')
    return ', '.join(out)


def img(P, key, alt, sizes, mode='lazy', cls=''):
    w, h = SIZES[f'{key}-md.webp']
    attrs = 'fetchpriority="high" decoding="async"' if mode == 'lcp' else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{P}img/{key}-md.webp" srcset="{srcset(P, key)}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{html.escape(alt, quote=True)}" {attrs}>')


def gallery(P, lang):
    tiles = []
    for i, (key, en, es) in enumerate(GALLERY):
        alt = en if lang == 'en' else es
        big = SIZES.get(f'{key}-lg.webp')
        tiles.append(
            f'<li><button type="button" class="tile" data-index="{i}" data-full="{P}img/{key}-lg.webp" '
            f'data-w="{big[0]}" data-h="{big[1]}">'
            + img(P, key, alt, GALLERY_SIZES) + '</button></li>')
    return '\n          '.join(tiles)


def build(src, out, P, lang):
    s = open(os.path.join(ROOT, '_build', src), encoding='utf-8').read()
    s = s.replace('[[gallery]]', gallery(P, lang))

    def img_tok(m):
        parts = m.group(1).split('|')
        key, alt, sizes = parts[0], parts[1], parts[2]
        mode = parts[3] if len(parts) > 3 else 'lazy'
        cls = parts[4] if len(parts) > 4 else ''
        return img(P, key, alt, sizes, mode, cls)
    s = re.sub(r'\[\[img:([^\]]+)\]\]', img_tok, s)
    s = s.replace('[[P]]', P)
    left = re.findall(r'\[\[[^\]]*\]\]', s)
    assert not left, f'unreplaced tokens in {src}: {left}'
    os.makedirs(os.path.dirname(os.path.join(ROOT, out)) or ROOT, exist_ok=True)
    open(os.path.join(ROOT, out), 'w', encoding='utf-8').write(s)
    print('wrote', out, len(s) // 1024, 'KB')


if __name__ == '__main__':
    build('en.html', 'index.html', './', 'en')
    build('es.html', 'es/index.html', '../', 'es')
