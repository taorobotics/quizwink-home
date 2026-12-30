<p align="center">
  <a href="https://quizwink.com/"><img src=".github/readme/zh/cover.svg" width="1200" alt="Quizwink · 五个开源工具，读课本、找图标、画户型、用白板授课、制作演示文稿"></a>
</p>

<p align="center">
  <strong>简体中文</strong> ·
  <a href="i18n/README.zh-Hant.md">繁體中文</a> ·
  <a href="i18n/README.en.md">English</a> ·
  <a href="i18n/README.ja.md">日本語</a>
</p>

<p align="center">Quizwink 收录五个开源工具，方便你查课本、找 SVG 图标、画户型图、用白板授课、制作演示文稿。</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src=".github/readme/zh/books.svg" width="32%" alt="九年义务教育·书架，按年级和学科找课本，体验互动插图和双人单词 PK"></a>
  <a href="https://svg.quizwink.com/"><img src=".github/readme/zh/picker.svg" width="32%" alt="SVG Picker，搜索品牌标志和界面图标，复制 SVG 或批量下载"></a>
  <a href="https://cad.quizwink.com/"><img src=".github/readme/zh/cad.svg" width="32%" alt="Lino CAD，用中文描述户型，预览 3D 空间，导出 DXF 图纸"></a>
  <br>
  <a href="https://github.com/taorobotics/AI_Education"><img src=".github/readme/zh/books-source.svg" width="16%" alt="九年义务教育·书架 · 源码"></a><a href="https://edu.quizwink.com/#skill"><img src=".github/readme/books-skills.svg" width="16%" alt="九年义务教育·书架 · 安装 Skill"></a>
  <a href="https://github.com/taorobotics/svg-picker"><img src=".github/readme/zh/picker-source.svg" width="16%" alt="SVG Picker · 源码"></a><a href="https://svg.quizwink.com/#skill"><img src=".github/readme/picker-skills.svg" width="16%" alt="SVG Picker · 安装 Skill"></a>
  <a href="https://github.com/taorobotics/lino-cad"><img src=".github/readme/zh/cad-source.svg" width="16%" alt="Lino CAD · 源码"></a><a href="https://cad.quizwink.com/#skill"><img src=".github/readme/cad-skills.svg" width="16%" alt="Lino CAD · 安装 Skill"></a>
</p>

<p align="center">
  <a href="https://class.quizwink.com/?lang=zh"><img src=".github/readme/zh/class.svg" width="32%" alt="Lino Class · 打开课堂白板，拖动图形讲解勾股定理，框选板书让 AI 出题"></a>
  <a href="https://slides.quizwink.com/"><img src=".github/readme/zh/slides.svg" width="32%" alt="Lino Slides，把大纲或 Markdown 做成可编辑的 PPTX 和互动网页"></a>
  <br>
  <a href="https://github.com/taorobotics/lino-class"><img src=".github/readme/zh/class-source.svg" width="16%" alt="Lino Class · 源码"></a><a href="https://github.com/taorobotics/lino-class/blob/main/docs/GUIDE.md"><img src=".github/readme/zh/class-guide.svg" width="16%" alt="Lino Class · 教师指南"></a>
  <a href="https://github.com/taorobotics/lino-slides"><img src=".github/readme/zh/slides-source.svg" width="16%" alt="Lino Slides · 源码"></a><a href="https://slides.quizwink.com/#skill"><img src=".github/readme/slides-skills.svg" width="16%" alt="Lino Slides · 安装 Skill"></a>
</p>

<p align="center"><strong>Lino Class</strong> 可用简体中文、繁体中文、英语或日语出题。拖动图形演示勾股定理，核对答案后即可授课，或打印学生练习单。 <a href="https://github.com/taorobotics/lino-class/blob/main/docs/demo.gif">看操作演示</a></p>

<h3 align="center"><img src=".github/readme/rule-left.svg" width="58" alt="">&ensp;赞助商&ensp;<img src=".github/readme/rule-right.svg" width="58" alt=""></h3>

<p align="center">
  <a href="https://linoroute.com/"><img src=".github/readme/zh/linoroute-api.svg" width="49%" alt="LinoRoute · AI API 中转站，查看接入方式"></a>
  <a href="https://shop.linoroute.com/"><img src=".github/readme/zh/linoroute-shop.svg" width="49%" alt="LinoRoute · AI 会员代充，查看会员套餐"></a>
</p>

## <img src=".github/readme/section-1.svg" alt="01" width="66" align="absmiddle"> 四个 Skills 的安装提示词

把下方提示词发给 AI 助手，可一次安装四个 Skills。也可以点击书架、SVG Picker、Lino CAD 或 Lino Slides 下方的 **Skills**，查看各自的安装提示词和使用示例。

```text
请帮我安装以下四个 Skills，分别用于查课本、找 SVG 图标、画户型图和做演示文稿。
先识别当前运行环境，阅读各自的 SKILL.md，选择适合的安装方式，保留已有的本地修改。
安装后逐一验证能否正常使用，并为每个 Skill 提供一句试用提示词。
如果有任何 Skill 无法安装或运行，请说明具体原因。

https://github.com/taorobotics/AI_Education/tree/main/skills/textbook-shelf
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
https://github.com/taorobotics/lino-cad/tree/main/skills/lino-cad
https://github.com/taorobotics/lino-slides/tree/main/skills/lino-slides
```

## <img src=".github/readme/section-2.svg" alt="02" width="66" align="absmiddle"> 本地预览与维护

**预览首页**　直接打开 [site/index.html](site/index.html)，或在仓库根目录运行以下命令，再访问 [本地首页](http://127.0.0.1:8080/)。

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory site
```

**更新插画**　在 [index.html](site/index.html) 编辑首页插画图层，在 [motion.css](site/motion.css) 调整动效。首页和 README 中的 Lino Class 插画共用 [class-motion.css](site/class-motion.css)，Lino Slides 插画共用 [slides-motion.css](site/slides-motion.css)。使用 Python 3.10 或更高版本运行以下命令，重新生成四种语言的 README 插画。

```sh
python -m pip install "fonttools[woff]"
python tools/readme_art.py
```

**更新字体**　修改中日文文案后，将 `NotoSansSC.ttf`、`NotoSansTC.ttf` 和 `NotoSansJP.ttf` 放在同一目录。把下方的 `/path/to/fonts` 换成该目录，再生成字体子集和插画。

```sh
python tools/subset_fonts.py /path/to/fonts
python tools/readme_art.py
```

> 推送到 `main` 后，[GitHub Actions](.github/workflows/pages.yml) 只发布 `site/`。首页动效自动播放，并遵循系统的“减少动态效果”设置。关闭 JavaScript 后，仍可通过首页链接打开五个工具并查看各自的源码。

## <img src=".github/readme/section-3.svg" alt="03" width="66" align="absmiddle"> 许可与素材来源

| 内容 | 许可与来源 |
| :--- | :--- |
| 原创代码与插画 | [MIT 许可证](LICENSE) |
| 界面字体 | [Manrope](site/fonts/OFL-Manrope.txt) 和 [Noto Sans SC、TC、JP](site/fonts/OFL-NotoSansSC.txt) 均采用 SIL OFL 1.1。 |
| GitHub 图标 | 来自 SVG Picker 收录的 [TheSVG](https://thesvg.org/icon/github)。 |
| LinoRoute 插画 | 沿用 [SVG Picker](https://github.com/taorobotics/svg-picker) 的品牌素材，商标归各自权利人所有。 |
