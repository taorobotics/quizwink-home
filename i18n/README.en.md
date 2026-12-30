<p align="center">
  <a href="https://quizwink.com/?lang=en"><img src="../.github/readme/en/cover.svg" width="1200" alt="Quizwink · Five open-source tools for textbooks, SVG icons, floor plans, whiteboards and presentations"></a>
</p>

<p align="center">
  <a href="../README.md">简体中文</a> ·
  <a href="README.zh-Hant.md">繁體中文</a> ·
  <strong>English</strong> ·
  <a href="README.ja.md">日本語</a>
</p>

<p align="center">Quizwink brings together five open-source tools. Browse textbooks, find SVG icons, draw floor plans, teach with a whiteboard and make slides.</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src="../.github/readme/en/books.svg" width="32%" alt="Textbook Shelf · Browse Chinese textbooks for grades 1–9, explore interactive diagrams and play vocabulary duels"></a>
  <a href="https://svg.quizwink.com/?lang=en"><img src="../.github/readme/en/picker.svg" width="32%" alt="SVG Picker · Find logos and interface icons, copy SVG code or download a collection"></a>
  <a href="https://cad.quizwink.com/?lang=en"><img src="../.github/readme/en/cad.svg" width="32%" alt="Lino CAD · Describe a floor plan in Chinese, preview it in 3D and export an editable DXF drawing"></a>
  <br>
  <a href="https://github.com/taorobotics/AI_Education"><img src="../.github/readme/en/books-source.svg" width="16%" alt="Textbook Shelf · Source"></a><a href="https://edu.quizwink.com/?lang=en#skill"><img src="../.github/readme/books-skills.svg" width="16%" alt="Textbook Shelf · Get Skill"></a>
  <a href="https://github.com/taorobotics/svg-picker"><img src="../.github/readme/en/picker-source.svg" width="16%" alt="SVG Picker · Source"></a><a href="https://svg.quizwink.com/?lang=en#skill"><img src="../.github/readme/picker-skills.svg" width="16%" alt="SVG Picker · Get Skill"></a>
  <a href="https://github.com/taorobotics/lino-cad"><img src="../.github/readme/en/cad-source.svg" width="16%" alt="Lino CAD · Source"></a><a href="https://cad.quizwink.com/?lang=en#skill"><img src="../.github/readme/cad-skills.svg" width="16%" alt="Lino CAD · Get Skill"></a>
</p>

<p align="center">
  <a href="https://class.quizwink.com/?lang=en"><img src="../.github/readme/en/class.svg" width="32%" alt="Lino Class · Open the classroom whiteboard to demonstrate the Pythagorean theorem or select notes to generate practice questions with AI"></a>
  <a href="https://slides.quizwink.com/?lang=en"><img src="../.github/readme/en/slides.svg" width="32%" alt="Lino Slides · Turn outlines or Markdown into editable PowerPoint slides and interactive web presentations"></a>
  <br>
  <a href="https://github.com/taorobotics/lino-class"><img src="../.github/readme/en/class-source.svg" width="16%" alt="Lino Class · Source"></a><a href="https://github.com/taorobotics/lino-class/blob/main/docs/GUIDE.en.md"><img src="../.github/readme/en/class-guide.svg" width="16%" alt="Lino Class · Teacher’s guide"></a>
  <a href="https://github.com/taorobotics/lino-slides"><img src="../.github/readme/en/slides-source.svg" width="16%" alt="Lino Slides · Source"></a><a href="https://slides.quizwink.com/?lang=en#skill"><img src="../.github/readme/slides-skills.svg" width="16%" alt="Lino Slides · Get Skill"></a>
</p>

<p align="center"><strong>Lino Class</strong> works in English, Japanese, Simplified Chinese and Traditional Chinese. Drag a vertex to explore the Pythagorean theorem. Review the questions, then present them or print a worksheet. <a href="https://github.com/taorobotics/lino-class/blob/main/docs/demo.en.gif">Watch the demo</a></p>

<h3 align="center"><img src="../.github/readme/rule-left.svg" width="58" alt="">&ensp;Sponsors&ensp;<img src="../.github/readme/rule-right.svg" width="58" alt=""></h3>

<p align="center">
  <a href="https://linoroute.com/"><img src="../.github/readme/en/linoroute-api.svg" width="49%" alt="LinoRoute · AI API Gateway · Explore the API"></a>
  <a href="https://shop.linoroute.com/"><img src="../.github/readme/en/linoroute-shop.svg" width="49%" alt="LinoRoute · AI Memberships · View plans"></a>
</p>

## <img src="../.github/readme/section-1.svg" alt="01" width="66" align="absmiddle"> One prompt to install all four Skills

Send the full prompt to your AI assistant to install all four Skills at once. For individual installation prompts and examples, select **Skills** under Textbook Shelf, SVG Picker, Lino CAD or Lino Slides.

```text
Install the four Skills below to look up Chinese textbooks, find SVG icons, draw floor plans and make presentations.
Check the current environment and read each SKILL.md to choose an installation method.
Preserve existing local edits. Test each Skill and give me one example prompt for each.
If any Skill cannot be installed or run, explain the specific reason.

https://github.com/taorobotics/AI_Education/tree/main/skills/textbook-shelf
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
https://github.com/taorobotics/lino-cad/tree/main/skills/lino-cad
https://github.com/taorobotics/lino-slides/tree/main/skills/lino-slides
```

## <img src="../.github/readme/section-2.svg" alt="02" width="66" align="absmiddle"> Development

**Preview the site** Open [site/index.html](../site/index.html) directly or run this command from the repository root and visit the [local preview](http://127.0.0.1:8080/).

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory site
```

**Update the artwork** Edit the homepage illustration layers in [index.html](../site/index.html) and the animations in [motion.css](../site/motion.css). The homepage and README share [class-motion.css](../site/class-motion.css) for Lino Class and [slides-motion.css](../site/slides-motion.css) for Lino Slides. Run these commands with Python 3.10 or later to rebuild the README artwork in all four languages.

```sh
python -m pip install "fonttools[woff]"
python tools/readme_art.py
```

**Update the fonts** After editing Chinese or Japanese text, put `NotoSansSC.ttf`, `NotoSansTC.ttf` and `NotoSansJP.ttf` in one directory. Replace `/path/to/fonts` with that path to rebuild the font subsets and artwork.

```sh
python tools/subset_fonts.py /path/to/fonts
python tools/readme_art.py
```

> On pushes to `main`, [GitHub Actions](../.github/workflows/pages.yml) publishes only `site/`. Animations start automatically and respect the system’s reduced motion setting. Links to all five tools and their repositories work with JavaScript disabled.

## <img src="../.github/readme/section-3.svg" alt="03" width="66" align="absmiddle"> Licensing

| Asset | License or source |
| :--- | :--- |
| Original code and illustrations | [MIT license](../LICENSE) |
| Typefaces | [Manrope](../site/fonts/OFL-Manrope.txt) and [Noto Sans SC, TC and JP](../site/fonts/OFL-NotoSansSC.txt) use SIL OFL 1.1. |
| GitHub icon | [TheSVG](https://thesvg.org/icon/github) via SVG Picker. |
| LinoRoute artwork | Brand assets from [SVG Picker](https://github.com/taorobotics/svg-picker). Trademarks belong to their respective owners. |
