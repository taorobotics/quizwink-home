<p align="center">
  <a href="https://quizwink.com/"><img src=".github/readme/zh/cover.svg" width="1200" alt="Quizwink · 开源工具箱，读课本、找图标、画户型"></a>
</p>

<p align="center">
  <strong>简体中文</strong> ·
  <a href="i18n/README.zh-Hant.md">繁體中文</a> ·
  <a href="i18n/README.en.md">English</a> ·
  <a href="i18n/README.ja.md">日本語</a>
</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src=".github/readme/zh/books.svg" width="960" alt="九年义务教育·书架，按年级和学科找课本，体验互动插图和双人单词 PK"></a>
</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src=".github/readme/web.svg" width="15" alt=""> <strong>打开书架</strong></a> 
  <a href="https://github.com/taorobotics/AI_Education"><img src=".github/readme/code.svg" width="15" alt=""> 源码</a> 
  <a href="https://edu.quizwink.com/#skill"><img src=".github/readme/skill.svg" width="15" alt=""> 安装 Skill</a>
</p>

<p align="center">
  <a href="https://svg.quizwink.com/"><img src=".github/readme/zh/picker.svg" width="960" alt="SVG Picker，搜索品牌标志和界面图标，复制 SVG 或批量下载"></a>
</p>

<p align="center">
  <a href="https://svg.quizwink.com/"><img src=".github/readme/web.svg" width="15" alt=""> <strong>查找图标</strong></a> 
  <a href="https://github.com/taorobotics/svg-picker"><img src=".github/readme/code.svg" width="15" alt=""> 源码</a> 
  <a href="https://svg.quizwink.com/#skill"><img src=".github/readme/skill.svg" width="15" alt=""> 安装 Skill</a>
</p>

<p align="center">
  <a href="https://cad.quizwink.com/"><img src=".github/readme/zh/cad.svg" width="960" alt="Lino CAD，用中文描述户型，预览 3D 空间，导出 DXF 图纸"></a>
</p>

<p align="center">
  <a href="https://cad.quizwink.com/"><img src=".github/readme/web.svg" width="15" alt=""> <strong>开始绘图</strong></a> 
  <a href="https://github.com/taorobotics/lino-cad"><img src=".github/readme/code.svg" width="15" alt=""> 源码</a> 
  <a href="https://cad.quizwink.com/#skill"><img src=".github/readme/skill.svg" width="15" alt=""> 安装 Skill</a>
</p>

<h3 align="center">赞助商</h3>

<p align="center">
  <a href="https://linoroute.com/"><img src=".github/readme/linoroute-gateway.svg" width="49%" alt="LinoRoute · AI API 中转站"></a>
  <a href="https://shop.linoroute.com/"><img src=".github/readme/linoroute-membership.svg" width="49%" alt="LinoRoute · AI 会员代充"></a>
</p>

<p align="center">
  <a href="https://linoroute.com/"><strong>AI API 中转站</strong></a>　·　
  <a href="https://shop.linoroute.com/"><strong>AI 会员代充</strong></a>
</p>

---

<details>
<summary><strong>用一段提示词安装三个 Skills</strong></summary>

```text
请在当前 AI 助手中安装以下三个 Skills，分别用于查课本、找 SVG 图标和画户型图。
先阅读各自的 SKILL.md，按当前平台的方式安装，保留已有的本地修改。
安装后检查每个 Skill 是否可用，各给我一句可以直接试用的提示词。
如果当前平台无法安装，请告诉我具体原因和手动安装方法。

https://github.com/taorobotics/AI_Education/tree/main/skills/textbook-shelf
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
https://github.com/taorobotics/lino-cad/tree/main/skills/lino-cad
```

</details>

<details>
<summary><strong>本地预览与插画维护</strong></summary>

直接打开 [site/index.html](site/index.html)，或在仓库根目录运行下面的命令，再访问 [本地首页](http://127.0.0.1:8080/)。

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory site
```

首页使用原生 HTML、CSS、JavaScript 和 SVG。动效随页面自动启动，遵循系统的“减少动态效果”设置。关闭 JavaScript 后仍可打开三个项目和源码。推送到 `main` 后，GitHub Actions 只发布 `site/` 目录。

插画图层在 [index.html](site/index.html)，动效在 [motion.css](site/motion.css)。修改中日文文案后，把 `NotoSansSC.ttf`、`NotoSansTC.ttf` 和 `NotoSansJP.ttf` 放在同一目录，使用 Python 3.10 或更高版本更新字体子集。只改 README 插画时，安装依赖后仅需运行最后一条命令。

```sh
python -m pip install "fonttools[woff]"
python tools/subset_fonts.py /path/to/fonts
python tools/readme_art.py
```

</details>

<details>
<summary><strong>许可与素材来源</strong></summary>

原创代码和插画采用 [MIT](LICENSE) 许可。[Manrope](site/fonts/OFL-Manrope.txt) 和 [Noto Sans SC、TC、JP](site/fonts/OFL-NotoSansSC.txt) 字体采用 SIL OFL 1.1。GitHub 图标来自 SVG Picker 收录的 [TheSVG](https://thesvg.org/icon/github)。LinoRoute 插画沿用 [SVG Picker](https://github.com/taorobotics/svg-picker) 的品牌素材，商标归各自权利人所有。

</details>
