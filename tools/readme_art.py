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
# Surface, rule and ink for the controls under the project cards.
ACCENTS = {
    'books': ('#ebf4ff', '#b9d7ff', '#1357b6'),
    'picker': ('#fff7df', '#f5d991', '#805000'),
    'cad': ('#e2f9f5', '#99dfd4', '#006b62'),
    'class': ('#eef4ff', '#b9cefc', '#2048ac'),
    'slides': ('#fff1ed', '#f5c9cb', '#5b41bd'),
    'hongbao': ('#fff2e7', '#ffc093', '#b42324'),
    'muse': ('#e9f5ff', '#aeddff', '#1655bc'),
    'film': ('#effae3', '#bee7ad', '#075d48'),
}
SPONSORS = {
    'zh': {
        'api': ('AI API 中转站', '用一个接口调用 GPT、', 'Claude、Gemini 等模型。', '查看接入方式'),
        'shop': ('AI 会员代充', '开通或续费 ChatGPT、', 'Claude、Gemini 会员。', '查看会员套餐'),
    },
    'zh-Hant': {
        'api': ('AI API 中轉站', '透過單一介面呼叫 GPT、', 'Claude、Gemini 等模型。', '查看串接方式'),
        'shop': ('AI 會員代儲', '開通或續訂 ChatGPT、', 'Claude、Gemini 會員。', '查看會員方案'),
    },
    'en': {
        'api': ('AI API Gateway', 'Use GPT, Claude and Gemini', 'through a single API.', 'Explore the API'),
        'shop': ('AI Memberships', 'Start or renew a ChatGPT,', 'Claude or Gemini plan.', 'View plans'),
    },
    'ja': {
        'api': ('AI API ゲートウェイ', 'ひとつの API から GPT、', 'Claude、Gemini を利用。', '接続方法を見る'),
        'shop': ('AI サブスク代行', 'ChatGPT、Claude、Gemini の', '新規契約や更新をサポート。', 'プランを見る'),
    },
}
# The type lives in the repository as variable WOFF2 subsets. Keep the same
# lettering in the illustrations on platforms without a local CJK font.
LABELS = {
    'zh': [
        ('开源工具箱', '从备课、绘图到视频创作'),
        ('九年义务教育·书架', '按年级和学科查课本，', '体验互动插图和双人单词 PK。', '打开书架'),
        ('SVG Picker', '搜索品牌标志和界面图标，', '复制 SVG 代码或批量下载。', '查找图标'),
        ('Lino CAD', '用中文描述户型，预览 3D 空间，', '导出可编辑的 DXF 图纸。', '开始绘图'),
        ('Lino Class', '拖动图形讲解勾股定理，', '框选板书，AI 支持四语出题。', '打开白板'),
        ('Lino Slides', '把大纲或 Markdown 做成', '可编辑的 PPTX 和互动网页。', '制作演示'),
        ('岁笺 · 红包封面', '用 AI 设计羊年红包封面，', '下载静态图或原版动画。', '做封面'),
        ('Muse Gallery', '查找 Muse Video 2 提示词，', '查看原片出处，复制模板。', '找灵感'),
        ('剪小叙', '在线编辑解说稿，导出 SRT。', '本地配音剪辑，生成 MP4。', '写解说'),
    ],
    'zh-Hant': [
        ('開源工具箱', '從備課、繪圖到影片創作'),
        ('九年義務教育·書架', '依年級和學科找課本，', '體驗互動插圖和雙人單字 PK。', '打開書架'),
        ('SVG Picker', '搜尋品牌標誌和介面圖示，', '複製 SVG 程式碼或批次下載。', '查找圖示'),
        ('Lino CAD', '用中文描述格局，預覽 3D 空間，', '匯出可編輯的 DXF 圖面。', '開始繪圖'),
        ('Lino Class', '拖曳圖形講解畢氏定理，', '框選板書，AI 支援四語出題。', '打開白板'),
        ('Lino Slides', '將大綱或 Markdown 製成', '可編輯的 PPTX 和互動網頁。', '製作簡報'),
        ('歲箋 · 紅包封面', '用 AI 設計羊年紅包封面，', '下載靜態圖或原版動畫。', '做封面'),
        ('Muse Gallery', '查找 Muse Video 2 提示詞，', '查看原片出處，複製範本。', '找靈感'),
        ('剪小敘', '線上編輯旁白稿，匯出 SRT。', '本機配音剪輯，輸出 MP4。', '寫旁白'),
    ],
    'en': [
        ('Open-source tools', 'Tools for teaching, design and video'),
        ('Textbook Shelf', 'Find textbooks for grades 1–9.', 'Explore diagrams and word duels.', 'Open shelf'),
        ('SVG Picker', 'Find logos and interface icons.', 'Copy SVG or download in bulk.', 'Find icons'),
        ('Lino CAD', 'Describe your layout in Chinese.', 'Preview in 3D and export DXF.', 'Open CAD'),
        ('Lino Class', 'Explore the Pythagorean theorem.', 'Create AI questions in four languages.', 'Open board'),
        ('Lino Slides', 'Turn outlines into editable PPTX', 'and interactive web slides.', 'Make slides'),
        ('Suijian', 'Create red packet art with AI.', 'Save a still or an original animation.', 'Design'),
        ('Muse Gallery', 'Find Muse Video 2 prompts.', 'View originals and copy templates.', 'Explore'),
        ('Jianxiaoxu', 'Write scripts and export SRT online.', 'Add voice and render MP4 locally.', 'Edit script'),
    ],
    'ja': [
        ('オープンソースの道具箱', '授業の準備から図面や動画の制作まで'),
        ('義務教育の本棚', '中国の小学・中学の教科書を検索。', '動く図解や英単語クイズも。', '本棚を開く'),
        ('SVG Picker', 'ロゴや UI アイコンを検索。', 'SVG をコピーして利用。', 'アイコン検索'),
        ('Lino CAD', '中国語で間取りを説明。', '3D で確認して DXF を書き出す。', '図面を描く'),
        ('Lino Class', '図形を動かして三平方の定理を解説。', 'AI が 4 言語で練習問題を作成。', '白板を開く'),
        ('Lino Slides', '構成案や Markdown から', 'PPTX とウェブ資料を作成。', 'スライド作成'),
        ('歳箋・紅包カバー', 'AI で未年の紅包カバーを作成。', '静止画や付属の動画を保存。', '作成する'),
        ('Muse Gallery', 'Muse Video 2 のプロンプトを検索。', '元の動画を確認し、テンプレートをコピー。', '動画を探す'),
        ('Jianxiaoxu', 'ブラウザで台本を編集し SRT 出力。', 'ローカルで音声を付けて MP4 に。', '台本作成'),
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
    if name in ('class', 'slides', 'hongbao', 'muse', 'film'):
        selector = 'classroom' if name == 'class' else name
        # Use one drawing and one motion sequence for the site and all four README cards.
        html = (SITE / 'index.html').read_text('utf-8')
        article = html.split(f'<article class="{selector}">', 1)[1].split('</article>', 1)[0]
        drawing = re.search(r'<svg\b[^>]*>(.*?)</svg>', article, re.S)[1]
        motion = (SITE / f'{name}-motion.css').read_text('utf-8')
        return f'<style>{motion}</style><g class="animated" fill="none">{drawing}</g>'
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
        'class': ('#2858dd', '#1745b6', 'white'),
        'slides': ('#5945da', '#4633b3', 'white'),
        'hongbao': ('#c82e32', '#9c1d21', 'white'),
        'muse': ('#105fd6', '#09469f', 'white'),
        'film': ('#075d48', '#003b32', 'white'),
    }[key]
    icon = {
        'books': '<path d="M12 6C9 4 5 4 2 5v14q5-1.8 10 1 5-2.8 10-1V5q-5-1.8-10 1Zm0 0v14"/>',
        'picker': '<rect x="3" y="3" width="7" height="7" rx="1.7"/><circle cx="17.5" cy="6.5" r="3.5"/><rect x="14" y="14" width="7" height="7" rx="1.7"/><path d="m6.5 13 4 8h-8z"/>',
        'cad': '<path d="M3 20V5h18v15ZM10 5v10h4m4 0h3M3 13h3"/>',
        'class': '<rect x="2.5" y="3" width="19" height="13.5" rx="2"/><path d="m9 16.5-3 5m9-5 3 5M7 12l4-4 3 3 3-3"/>',
        'slides': '<rect x="2.5" y="4" width="19" height="16" rx="2"/><path d="M6 8h5M6 11h2m4 5v-2m3 2v-5m3 5V8"/>',
        'muse': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M7 4v16M17 4v16M2 9h5m10 0h5M2 15h5m10 0h5M7 12h10"/>',
        'film': '<path d="M3 10v4m4-8v12m5-15v18m5-15v12m4-8v4"/>',
        'hongbao': '<rect x="4" y="2" width="16" height="20" rx="3"/><path d="M4 7Q12 15 20 7"/><circle cx="12" cy="12" r="2.4" fill="#c82e32"/>',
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


def action_link(key, lang, *, skill=False, guide=False):
    # Each half of a segmented control is a real, independent GitHub link.
    # Leave the inner edges square and use a fixed height even on phones.
    paper, line, ink = ACCENTS[key]
    text = 'Skills' if skill else {'zh': '源码', 'zh-Hant': '原始碼', 'en': 'Source', 'ja': 'ソース'}[lang]
    if guide:
        text = {'zh': '教师指南', 'zh-Hant': '教師指南', 'en': 'Guide', 'ja': 'ガイド'}[lang]
    right = skill or guide
    label = lettering(text, lang, 12, 5.4, 14, 730, ink, 52, center=True)
    if guide:
        icon = '<path d="M0-6Q-4-9-9-7V6Q-4 4 0 7Q4 4 9 6V-7Q4-9 0-6V7" stroke="currentColor" fill="none" stroke-width="1.6" stroke-linejoin="round"/>'
    elif skill:
        icon = '<path d="M0-8Q1-1 8 0Q1 1 0 8Q-1 1-8 0Q-1-1 0-8M7-10Q7-7 10-7Q7-7 7-4Q7-7 4-7Q7-7 7-10"/>'
    else:
        mark = art('github').replace('fill="#1b1f23"', 'fill="currentColor"')
        icon = f'<g transform="translate(-8.5 -8.5) scale(.0166)">{mark}</g>'
    symbol_x = -24 if not right and lang == 'zh' else -28
    # The Chinese guide has four full-width characters and a 12% slot in row one.
    compact = '.59' if guide and lang.startswith('zh') else ('.68' if lang == 'en' and not skill else '.8')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="44" role="img">
<title>{text}</title>
<style>
 @media(max-width:86px){{.symbol{{display:none}}.label{{transform:translate(-12px,0)}}}}
 @media(max-width:56px){{.label{{transform:scale(.88) translate(-12px,0)}}}}
 @media(max-width:46px){{.label{{transform:scale({compact}) translate(-12px,0)}}}}
</style>
<svg x="{'0' if right else '3.25%'}" width="96.75%" height="44" overflow="hidden">
 <rect x="{'-40%' if right else '.5'}" y="1" width="{'139.5%' if right else '140%'}" height="40"
       rx="12" fill="{paper}" stroke="{line}"/>
 {f'<path d="M.5 12v18" stroke="{line}" stroke-linecap="round"/>' if right else ''}
 <svg x="50%" y="21" overflow="visible">
  <g class="symbol" transform="translate({symbol_x} 0)" color="{ink}" fill="{ink}">{icon}</g>
  <g class="label">{label}</g>
 </svg>
</svg>
</svg>
'''


@lru_cache(None)
def sponsor_art(key):
    # Use the same logo and illustration layers as the corresponding homepage offer.
    html = (SITE / 'index.html').read_text('utf-8')
    offer = html.split(f'<a class="offer {key}"', 1)[1].split('</a>', 1)[0]
    logo, illustration = re.findall(r'<svg\b[^>]*>(.*?)</svg>', offer, re.S)
    return logo.strip(), illustration.strip()


def sponsor(lang, key, title, first, second, action):
    logo, drawing = sponsor_art(key)
    if key == 'api':
        paper, glow, line = '#ecf4ff', '#96c6ff', '#a3c9ff'
        ink, muted, button, caption = '#102956', '#324e78', '#1859df', '#fff'
    else:
        paper, glow, line = '#19191d', '#634b20', '#6a5530'
        ink, muted, button, caption = '#fffdfa', '#efe5d5', '#ffdb73', '#2f2106'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="528" height="246" viewBox="-4 0 528 246" fill="none" role="img">
<title>LinoRoute · {title}</title>
<desc>{first} {second}</desc>
<style>
 .compact{{display:none}}
 @media(max-width:295px){{.full{{display:none}}.compact{{display:inline}}}}
 @media(prefers-reduced-motion:no-preference){{
   .product{{animation:drift 6s ease-in-out infinite}}
   @keyframes drift{{50%{{transform:translateY(-5px)}}}}
 }}
</style>
<defs>
 <radialGradient id="light" cx=".89" cy=".62" r=".5" gradientTransform="translate(0 -.465) scale(1 1.75)">
  <stop stop-color="{glow}"/><stop offset="1" stop-color="{paper}"/>
 </radialGradient>
 <clipPath id="frame"><rect x="1" y="1" width="518" height="244" rx="22"/></clipPath>
 <g id="brand">
  <g transform="scale(.74)">{logo}</g>
  {lettering('LinoRoute', lang, 37, 22, 22, 800, ink, 148, -.04)}
 </g>
</defs>
<g clip-path="url(#frame)">
 <rect width="520" height="246" fill="url(#light)"/>
 <g transform="translate(76 24) scale(1.005)">{drawing}</g>
 <g class="full">
  <use href="#brand" transform="translate(26 23)"/>
  {lettering(title, lang, 25, 96, 32, 825, ink, 261, -.028)}
  {lettering(first, lang, 27, 131, 18, 540, muted, 255, -.012)}
  {lettering(second, lang, 27, 157, 18, 540, muted, 255, -.012)}
  <rect x="26" y="180" width="155" height="43" rx="12" fill="{button}"/>
  {lettering(action, lang, 103.5, 208, 17.5, 750, caption, 135, center=True)}
 </g>
 <g class="compact">
  <use href="#brand" transform="translate(25 24) scale(1.42)"/>
  {lettering(title, lang, 23, 128, 39, 850, ink, 274, -.035)}
  <rect x="24" y="161" width="218" height="62" rx="17" fill="{button}"/>
  {lettering(action, lang, 133, 201, 26, 740, caption, 197, center=True)}
 </g>
</g>
<rect x="1" y="1" width="518" height="244" rx="22" stroke="{line}" stroke-width="1.4"/>
</svg>
'''


def section(index, key):
    # Pair a native Markdown heading with a small, language-neutral illustration.
    drawings = (
        '''<path d="M11 44 35 29a6 6 0 0 1 6 0l24 15q4 3 0 6L41 64q-3 2-6 0L11 50q-4-3 0-6" fill="#1257c9"/>
        <path d="M11 36 35 22q3-2 6 0l24 14q4 3 0 6L41 56q-3 2-6 0L11 42q-4-3 0-6" fill="#95dcff"/>
        <path d="M11 28 35 14q3-2 6 0l24 14q4 3 0 6L41 48q-3 2-6 0L11 34q-4-3 0-6" fill="url(#paint)"/>
        <path d="M36 19Q38 29 53 30 38 32 36 42 34 32 20 30 34 29 36 19" fill="white"/>
        <path d="M55 6Q56 15 64 16 56 17 55 25 54 17 46 16 54 15 55 6" fill="#ffb21e" stroke="#fff" stroke-width="1.6"/>''',
        '''<rect x="10" y="15" width="54" height="44" rx="9" fill="#e2930c"/>
        <rect x="10" y="12" width="54" height="44" rx="9" fill="url(#paint)"/>
        <path d="M10 26h54v21q0 9-9 9H19q-9 0-9-9z" fill="#273e69"/>
        <circle cx="18" cy="19" r="2.6" fill="#fff"/><circle cx="26" cy="19" r="2.6" fill="#fff6c3"/>
        <path d="m20 34 8 7-8 7m15-1h8" stroke="white" stroke-width="3.8" stroke-linejoin="round" stroke-linecap="round"/>
        <g transform="translate(56 42) rotate(36)"><rect x="-5" y="-18" width="10" height="34" rx="3" fill="#ffc23a" stroke="#fff8e5" stroke-width="1.4"/>
        <path d="M-5 14H5L0 25Z" fill="#ffdda1"/><path d="M-2 21H2L0 25Z" fill="#16294b"/><path d="M-5-10H5" stroke="#fff" stroke-width="3"/></g>''',
        '''<g transform="rotate(-8 35 36)"><rect x="15" y="12" width="41" height="50" rx="7" fill="#067771"/>
        <rect x="15" y="9" width="41" height="50" rx="7" fill="url(#paint)"/>
        <path d="M24 21h22m-22 9h17m-17 9h10" stroke="white" stroke-width="3.5" stroke-linecap="round"/></g>
        <path d="m42 52-3 14 10-4 8 5 1-16" fill="#e3970e"/>
        <circle cx="50" cy="44" r="15" fill="#ffbf31" stroke="#fff" stroke-width="2.4"/>
        <path d="m43 44 5 5 9-10" stroke="white" fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>''',
    )
    colors = (('#55bbff', '#1162ef'), ('#ffe684', '#ffae12'), ('#51e6d7', '#05867e'))
    light, dark = colors[index - 1]
    paper, line, ink = ACCENTS[key]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="146" height="74" viewBox="0 0 146 74">
<defs><linearGradient id="paint" x1="0" y1="0" x2=".4" y2="1">
 <stop stop-color="{light}"/><stop offset="1" stop-color="{dark}"/>
</linearGradient></defs>
<rect x="1" y="1" width="144" height="72" rx="19" fill="{paper}" stroke="{line}" stroke-width="2"/>
{drawings[index - 1]}
{lettering(f'{index:02}', 'en', 102, 51, 38, 815, ink, 55, -.025, center=True)}
</svg>
'''


def save(path, data):
    data = '\n'.join(line for line in data.splitlines() if line.strip()) + '\n'
    XML.fromstring(data)
    path.write_text(data, encoding='utf-8', newline='\n')


def main():
    for key in ('books', 'picker', 'cad', 'slides', 'hongbao', 'muse', 'film'):
        save(DEST / f'{key}-skills.svg', action_link(key, 'en', skill=True))
    for index, key in enumerate(('books', 'picker', 'cad'), 1):
        save(DEST / f'section-{index}.svg', section(index, key))
    for lang, labels in LABELS.items():
        folder = DEST / lang
        folder.mkdir(exist_ok=True, parents=True)
        save(folder / 'cover.svg', cover(lang, *labels[0]))
        for key, label in zip(ACCENTS, labels[1:], strict=True):
            save(folder / f'{key}.svg', card(key, lang, *label))
            save(folder / f'{key}-source.svg', action_link(key, lang))
        save(folder / 'class-guide.svg', action_link('class', lang, guide=True))
        for key, copy in SPONSORS[lang].items():
            save(folder / f'linoroute-{key}.svg', sponsor(lang, key, *copy))


if __name__ == '__main__':
    main()
