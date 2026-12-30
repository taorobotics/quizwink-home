"""Rebuild the self-contained GitHub illustrations with the website's fonts.

Run with Python 3.10+, fonttools and brotli. No network or system fonts needed.
"""
from functools import lru_cache
from pathlib import Path
import re
import xml.etree.ElementTree as XML

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
DEST = ROOT / '.github/readme'
LANGS = {'zh': 'sc', 'zh-Hant': 'tc', 'en': 'en', 'ja': 'jp'}
# The type lives in the repository as variable WOFF2 subsets. Keep the same
# lettering in the illustrations on platforms without a local CJK font.
LABELS = {
    'zh': [
        ('开源工具箱', '读课本、找图标、画户型'),
        ('九年义务教育·书架', '互动插图和双人单词 PK'),
        ('SVG Picker', '品牌标志和界面图标'),
        ('Lino CAD', '画户型图，预览 3D 空间'),
    ],
    'zh-Hant': [
        ('開源工具箱', '讀課本、找圖示、畫平面圖'),
        ('九年義務教育·書架', '互動插圖和雙人單字 PK'),
        ('SVG Picker', '品牌標誌和介面圖示'),
        ('Lino CAD', '畫平面圖，預覽 3D 空間'),
    ],
    'en': [
        ('Open-source tools', 'Textbooks, icons and floor plans'),
        ('Textbook Shelf', 'Interactive lessons and word duels'),
        ('SVG Picker', 'Brand logos and interface icons'),
        ('Lino CAD', 'Floor plans and 3D previews'),
    ],
    'ja': [
        ('オープンソースの道具箱', '教科書・アイコン・間取り図'),
        ('義務教育の本棚', '動く図解と英単語クイズ'),
        ('SVG Picker', 'ブランドロゴと UI アイコン'),
        ('Lino CAD', '間取りを作成して 3D で確認'),
    ],
}


@lru_cache(None)
def face(name, weight):
    font = TTFont(SITE / f'fonts/{name}.woff2')
    return font.getGlyphSet(location={'wght': weight}), font.getBestCmap(), font['head'].unitsPerEm


def lettering(text, lang, x, y, size, weight, color, limit, tracking=0):
    offset = 0
    parts = []
    for char in text:
        family = 'manrope' if ord(char) < 256 else 'noto-sans-' + LANGS[lang]
        glyphs, cmap, units = face(family, weight)
        if char == '·':
            parts.append(f'<circle cx="{offset+.22:.3f}" cy="-.40" r=".094" fill="#10151c"/>')
            offset += .44
            continue
        if ord(char) not in cmap:
            raise ValueError(f'{char} missing in {family}')
        glyph = glyphs[cmap[ord(char)]]
        pen = SVGPathPen(glyphs, ntos=lambda n: str(round(n)))
        glyph.draw(pen)
        dy = 0 if family == 'manrope' else -.01
        scale = 1 / units
        if char != ' ':
            parts.append(f'<path transform="translate({offset:.3f} {dy}) scale({scale} {-scale})" d="{pen.getCommands()}"/>')
        offset += glyph.width / units + tracking
    size = min(size, limit / offset)
    return f'<g fill="{color}" transform="translate({x} {y}) scale({size:.3f})">' + ''.join(parts) + '</g>'


def art(name):
    return (SITE / f'{name}.svg').read_text('utf-8').split('>', 1)[1].split('</svg>')[0].strip()


def cover(lang, title, lead):
    template = Path(__file__).with_name('cover.svg').read_text('utf-8')
    for name in ('cloud', 'mark', 'balloon'):
        template = template.replace(f'__{name.upper()}__', art(name))
    latin = lang == 'en'
    top = lettering('Quizwink', lang, 139, 108, 47, 820, '#102b51', 300, -.045)
    head = lettering(title, lang, 70, 233 if lang in ('zh', 'zh-Hant') else 216,
                     96, 900, '#104cae', 497 if not latin else 537, -.04 if latin else -.015)
    sub = lettering(lead, lang, 76, 305 if lang in ('zh', 'zh-Hant') else 285,
                    36, 630, '#254e75', 548)
    label = top + '<g stroke="white" stroke-width="82" paint-order="stroke" stroke-linejoin="round">' + head + '</g>' + sub
    return template.replace('__TITLE__', title).replace('__LETTERING__', label)


def strip(key, lang, title, lead, paper, sky, ink):
    picture = art(key)
    # Paint the canvas across the full strip instead of stretching the object.
    picture = re.sub(r'<(?:rect width="360" height="216"|path fill="url\(#(?:air|bg|dot)\)")[^>]*/>', '', picture)
    pattern = {'books': '', 'cad': 'grid', 'picker': 'dot'}[key]
    grid = f'<rect width="960" height="192" fill="url(#{pattern})"/>' if pattern else ''
    heading = lettering(title, lang, 48, 92, 52, 825, ink, 526, -.032 if title.isascii() else -.015)
    sub = lettering(lead, lang, 50, 146, 30, 575, ink, 532, -.012)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="192" viewBox="0 0 960 192" role="img">
<title>{title} · {lead}</title>
<defs>
 <clipPath id="panel"><rect width="960" height="192" rx="22"/></clipPath>
 <linearGradient id="canvas" x2=".96" y2=".31"><stop stop-color="{paper}"/><stop offset="1" stop-color="{sky}"/></linearGradient>
 <linearGradient id="veil"><stop offset=".48" stop-color="{paper}"/><stop offset=".76" stop-color="{paper}" stop-opacity="0"/></linearGradient>
</defs>
<g clip-path="url(#panel)">
 <rect width="960" height="192" fill="url(#canvas)"/>
 {grid}
 <g transform="translate(603 -1) scale(.90)">{picture}</g>
 <rect width="960" height="192" fill="url(#veil)"/>
 {heading}
 <g opacity=".82">{sub}</g>
</g>
</svg>
'''


def main():
    palettes = [
        ('books', '#ecf7ff', '#a1ddff', '#0b3673'),
        ('picker', '#fff8df', '#ffdf87', '#542e0d'),
        ('cad', '#e4faf6', '#a2e9df', '#0c4746')
    ]
    for lang, labels in LABELS.items():
        folder = DEST / lang
        folder.mkdir(exist_ok=True, parents=True)
        images = {'cover': cover(lang, *labels[0])}
        for (key, *colors), label in zip(palettes, labels[1:], strict=True):
            images[key] = strip(key, lang, *label, *colors)
        for key, data in images.items():
            data = '\n'.join(line for line in data.splitlines() if line.strip()) + '\n'
            XML.fromstring(data)
            (folder / f'{key}.svg').write_text(data, encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
