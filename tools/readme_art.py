"""Rebuild the self-contained GitHub illustrations with the website's fonts.

Run with Python 3.10+, fonttools and brotli. No network or system fonts needed.
"""
from functools import lru_cache
from pathlib import Path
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
        ('九年义务教育·书架', '按年级和学科查课本，', '体验互动插图和双人单词 PK。', '打开书架'),
        ('SVG Picker', '搜索品牌标志和界面图标，', '复制 SVG 代码或批量下载。', '查找图标'),
        ('Lino CAD', '用中文描述户型，预览 3D 空间，', '导出可编辑的 DXF 图纸。', '开始绘图'),
    ],
    'zh-Hant': [
        ('開源工具箱', '讀課本、找圖示、畫平面圖'),
        ('九年義務教育·書架', '依年級和學科找課本，', '體驗互動插圖和雙人單字 PK。', '打開書架'),
        ('SVG Picker', '搜尋品牌標誌和介面圖示，', '複製 SVG 程式碼或批次下載。', '查找圖示'),
        ('Lino CAD', '用中文描述格局，預覽 3D 空間，', '匯出可編輯的 DXF 圖面。', '開始繪圖'),
    ],
    'en': [
        ('Open-source tools', 'Textbooks, icons and floor plans'),
        ('Textbook Shelf', 'Find textbooks for grades 1–9.', 'Explore diagrams and word duels.', 'Open shelf'),
        ('SVG Picker', 'Find logos and interface icons.', 'Copy SVG or download in bulk.', 'Find icons'),
        ('Lino CAD', 'Describe your layout in Chinese.', 'Preview in 3D and export DXF.', 'Open CAD'),
    ],
    'ja': [
        ('オープンソースの道具箱', '教科書・アイコン・間取り図'),
        ('義務教育の本棚', '中国の小学・中学の教科書を検索。', '動く図解や英単語クイズも。', '本棚を開く'),
        ('SVG Picker', 'ロゴや UI アイコンを検索。', 'SVG をコピーして利用。', 'アイコン検索'),
        ('Lino CAD', '中国語で間取りを説明。', '3D で確認して DXF を書き出す。', '図面を描く'),
    ],
}


@lru_cache(None)
def face(name, weight):
    font = TTFont(SITE / f'fonts/{name}.woff2')
    return font.getGlyphSet(location={'wght': weight}), font.getBestCmap(), font['head'].unitsPerEm


def lettering(text, lang, x, y, size, weight, color, limit, tracking=0, *, center=False):
    offset = 0
    parts = []
    for char in text:
        family = 'manrope' if lang == 'en' or ord(char) < 256 else 'noto-sans-' + LANGS[lang]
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
    if center:
        x = round(x - offset * size / 2, 3)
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


def card(key, lang, title, line1, line2, action):
    # Each card is a single website link. Keep the source and Skill links
    # outside it so they can open different destinations on GitHub.
    accent, shadow, ink = {
        'books': ('#1766e1', '#0e50bd', 'white'),
        'picker': ('#ffca2b', '#e7ae14', '#342506'),
        'cad': ('#07867e', '#056962', 'white'),
    }[key]
    icon = {
        'books': '<path d="M12 6C9 4 5 4 2 5v14q5-1.8 10 1 5-2.8 10-1V5q-5-1.8-10 1Zm0 0v14"/>',
        'picker': '<rect x="3" y="3" width="7" height="7" rx="1.7"/><circle cx="17.5" cy="6.5" r="3.5"/><rect x="14" y="14" width="7" height="7" rx="1.7"/><path d="m6.5 13 4 8h-8z"/>',
        'cad': '<path d="M3 20V5h18v15ZM10 5v10h4m4 0h3M3 13h3"/>',
    }[key]
    track = -.035 if title.isascii() else -.015
    heading = lettering(title, lang, 28, 246, 29, 820, '#102748', 304, track)
    first = lettering(line1, lang, 28, 285, 19, 520, '#476282', 304, -.012)
    second = lettering(line2, lang, 28, 315, 19, 520, '#476282', 304, -.012)
    button = lettering(action, lang, 195, 384, 21, 780, ink, 200, center=True)
    compact_title = lettering(title, lang, 180, 266, 46, 820, '#102748', 330, track, center=True)
    compact_action = lettering(action, lang, 180, 370, 41, 780, ink, 280, center=True)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="372" height="432" viewBox="-6 0 372 432" role="img">
<title>{title} · {action}</title>
<desc>{line1} {line2}</desc>
<style>
 .compact{{display:none}}
 @media(max-width:193px){{.full{{display:none}}.compact{{display:inline}}}}
</style>
<defs>
 <clipPath id="illustration"><rect x="7" y="7" width="346" height="191" rx="19"/></clipPath>
</defs>
<rect x="1" y="3" width="358" height="428" rx="25" fill="#7ca0ca" opacity=".22"/>
<rect x="1" y="1" width="358" height="427" rx="25" fill="#fff" stroke="#d3e3f5" stroke-width="1.4"/>
<g clip-path="url(#illustration)">
 <g transform="translate(7 -1) scale(.962)">{art(key)}</g>
</g>
<g class="full">
 {heading}
 {first}
 {second}
 <rect x="28" y="351" width="304" height="52" rx="14" fill="{shadow}"/>
 <rect x="28" y="348" width="304" height="52" rx="14" fill="{accent}"/>
 <g transform="translate({116 if lang.startswith('zh') else 95} 363)" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
 {button}
</g>
<g class="compact">
 {compact_title}
 <rect x="22" y="301" width="316" height="101" rx="21" fill="{accent}"/>
 {compact_action}
</g>
</svg>
'''


def action_link(lang, skill=False):
    # Fixed-height targets below each card stay tappable when the README narrows.
    text = 'Skill' if skill else {'zh': '源码', 'zh-Hant': '原始碼', 'en': 'Source', 'ja': 'ソース'}[lang]
    name = 'skill' if skill else 'code'
    icon = (DEST / f'{name}.svg').read_text('utf-8').split('>', 1)[1].split('</svg>')[0].strip()
    label = lettering(text, lang, 12, 6, 14, 670, 'currentColor', 54, center=True)
    symbol_x = -30 if skill or lang == 'zh' else -36
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="40" role="img">
<title>{text}</title>
<style>
 svg{{color:#246fc2}}
 @media(prefers-color-scheme:dark){{svg{{color:#69b6ff}}}}
 @media(min-width:100px){{.group{{transform:translateX({'-15' if skill else '15'}%)}}}}
 @media(max-width:86px){{.symbol{{display:none}}.label{{transform:translate(-12px,0)}}}}
 @media(max-width:56px){{.label{{transform:translate(-9px,0) scale(.78)}}}}
</style>
<svg x="50%" y="50%" overflow="visible">
 <g class="group">
  <g class="symbol" transform="translate({symbol_x} -8) scale(.71)" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
  <g class="label">{label}</g>
 </g>
</svg>
</svg>
'''


def save(path, data):
    data = '\n'.join(line for line in data.splitlines() if line.strip()) + '\n'
    XML.fromstring(data)
    path.write_text(data, encoding='utf-8', newline='\n')


def main():
    save(DEST / 'install.svg', action_link('en', skill=True))
    for lang, labels in LABELS.items():
        folder = DEST / lang
        folder.mkdir(exist_ok=True, parents=True)
        save(folder / 'cover.svg', cover(lang, *labels[0]))
        save(folder / 'source.svg', action_link(lang))
        for key, label in zip(('books', 'picker', 'cad'), labels[1:], strict=True):
            save(folder / f'{key}.svg', card(key, lang, *label))


if __name__ == '__main__':
    main()
