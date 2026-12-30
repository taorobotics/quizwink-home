<p align="center">
  <a href="https://quizwink.com/?lang=en"><img src="../.github/readme/en/cover.svg" width="1200" alt="Quizwink · Open-source tools for textbooks, SVG icons and floor plans"></a>
</p>

<p align="center">
  <a href="../README.md">简体中文</a> ·
  <a href="README.zh-Hant.md">繁體中文</a> ·
  <strong>English</strong> ·
  <a href="README.ja.md">日本語</a>
</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src="../.github/readme/en/books.svg" width="960" alt="Textbook Shelf · Browse Chinese textbooks for grades 1–9, explore interactive diagrams and play vocabulary duels"></a>
</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src="../.github/readme/web.svg" width="15" alt=""> <strong>Read</strong></a> 
  <a href="https://github.com/taorobotics/AI_Education"><img src="../.github/readme/code.svg" width="15" alt=""> Source</a> 
  <a href="https://edu.quizwink.com/?lang=en#skill"><img src="../.github/readme/skill.svg" width="15" alt=""> Get Skill</a>
</p>

<p align="center">
  <a href="https://svg.quizwink.com/?lang=en"><img src="../.github/readme/en/picker.svg" width="960" alt="SVG Picker · Find logos and interface icons, copy SVG code or download a collection"></a>
</p>

<p align="center">
  <a href="https://svg.quizwink.com/?lang=en"><img src="../.github/readme/web.svg" width="15" alt=""> <strong>Find icons</strong></a> 
  <a href="https://github.com/taorobotics/svg-picker"><img src="../.github/readme/code.svg" width="15" alt=""> Source</a> 
  <a href="https://svg.quizwink.com/?lang=en#skill"><img src="../.github/readme/skill.svg" width="15" alt=""> Get Skill</a>
</p>

<p align="center">
  <a href="https://cad.quizwink.com/?lang=en"><img src="../.github/readme/en/cad.svg" width="960" alt="Lino CAD · Describe a floor plan in Chinese, preview it in 3D and export an editable DXF drawing"></a>
</p>

<p align="center">
  <a href="https://cad.quizwink.com/?lang=en"><img src="../.github/readme/web.svg" width="15" alt=""> <strong>Draw</strong></a> 
  <a href="https://github.com/taorobotics/lino-cad"><img src="../.github/readme/code.svg" width="15" alt=""> Source</a> 
  <a href="https://cad.quizwink.com/?lang=en#skill"><img src="../.github/readme/skill.svg" width="15" alt=""> Get Skill</a>
</p>

<h3 align="center">Sponsors</h3>

<p align="center">
  <a href="https://linoroute.com/"><img src="../.github/readme/linoroute-gateway.svg" width="49%" alt="LinoRoute · AI API Gateway"></a>
  <a href="https://shop.linoroute.com/"><img src="../.github/readme/linoroute-membership.svg" width="49%" alt="LinoRoute · AI Memberships"></a>
</p>

<p align="center">
  <a href="https://linoroute.com/"><strong>AI API Gateway</strong></a>　·　
  <a href="https://shop.linoroute.com/"><strong>AI Memberships</strong></a>
</p>

---

<details>
<summary><strong>One prompt for all three Skills</strong></summary>

```text
Install these three Skills in my current AI assistant to look up Chinese textbooks,
find SVG icons and draw floor plans. Read each SKILL.md first.
Use the installation method for this platform and preserve existing local edits.
Check that each Skill works and give me one example prompt per Skill.
If you cannot install a Skill here, explain why and give me manual steps.

https://github.com/taorobotics/AI_Education/tree/main/skills/textbook-shelf
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
https://github.com/taorobotics/lino-cad/tree/main/skills/lino-cad
```

</details>

<details>
<summary><strong>Local preview and illustrations</strong></summary>

Open [site/index.html](../site/index.html) directly or run the following from the repository root and visit the [local preview](http://127.0.0.1:8080/).

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory site
```

The homepage uses HTML, CSS, JavaScript and SVG. Animations start automatically and respect the system’s reduced motion preference. All three tools and their repositories remain accessible with JavaScript disabled. GitHub Actions publishes only `site/` on pushes to `main`.

Edit the illustration layers in [index.html](../site/index.html) and the animations in [motion.css](../site/motion.css). After changing Chinese or Japanese copy, place `NotoSansSC.ttf`, `NotoSansTC.ttf` and `NotoSansJP.ttf` in the same folder and rebuild the subsets with Python 3.10 or later. For README artwork alone, install the dependencies and run just the last command.

```sh
python -m pip install "fonttools[woff]"
python tools/subset_fonts.py /path/to/fonts
python tools/readme_art.py
```

</details>

<details>
<summary><strong>License and credits</strong></summary>

Original code and illustrations use the [MIT license](../LICENSE). [Manrope](../site/fonts/OFL-Manrope.txt) and [Noto Sans SC, TC and JP](../site/fonts/OFL-NotoSansSC.txt) use SIL OFL 1.1. The GitHub icon comes from [TheSVG](https://thesvg.org/icon/github) via SVG Picker. LinoRoute artwork comes from [SVG Picker](https://github.com/taorobotics/svg-picker). Trademarks belong to their respective owners.

</details>
