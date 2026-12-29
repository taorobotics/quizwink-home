<div align="center">
  <img src="site/mark.svg" width="60" alt="Quizwink">
  <h1>Quizwink 开源工具箱</h1>
  <p>读课本、找图标、画户型，打开浏览器就能用。</p>
  <p><a href="https://taorobotics.github.io/quizwink-home/">简体中文</a> · <a href="https://taorobotics.github.io/quizwink-home/?lang=zh-Hant">繁體中文</a> · <a href="https://taorobotics.github.io/quizwink-home/?lang=en">English</a> · <a href="https://taorobotics.github.io/quizwink-home/?lang=ja">日本語</a></p>
</div>

| [九年义务教育·书架](https://taorobotics.github.io/AI_Education/) | [SVG Picker](https://taorobotics.github.io/svg-picker/) | [Lino CAD](https://taorobotics.github.io/lino-cad/) |
| :---: | :---: | :---: |
| [![翻开的课本与校园](site/books.svg)](https://taorobotics.github.io/AI_Education/) | [![钢笔与贝塞尔曲线](site/picker.svg)](https://taorobotics.github.io/svg-picker/) | [![三维户型](site/cad.svg)](https://taorobotics.github.io/lino-cad/) |
| [课本、互动插图与课堂 PK 源码](https://github.com/taorobotics/AI_Education) | [SVG 图标库源码](https://github.com/taorobotics/svg-picker) | [户型绘图与三维预览源码](https://github.com/taorobotics/lino-cad) |

## 本地预览

打开 `site/index.html` 即可浏览。也可以在项目根目录运行以下命令，访问 [本地首页](http://127.0.0.1:8080/)。

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory site
```

页面使用原生 HTML、CSS、JavaScript 和 SVG。字体和插图都来自站内，关闭 JavaScript 后仍可访问三个工具和源码。推送至 `main` 后，GitHub Actions 只发布 `site/` 目录。

## 插图与字体

鼠标移到插图上，可以看到书页展开、钢笔图标和户型图的分层效果。手机滚动到每幅插图时会播放一次入场动画。页头的暂停键会记住选择，也可以在系统设置中开启“减少动态效果”。

插图图层在 [index.html](site/index.html) 内，动画在 [motion.css](site/motion.css) 中。页面只加载当前语言需要的字体。修改中日文文案后，可用 FontTools 和 Brotli 重新生成字体子集。将可变字体 `NotoSansSC.ttf`、`NotoSansTC.ttf`、`NotoSansJP.ttf` 放在同一目录后运行以下命令。

```sh
python tools/subset_fonts.py /path/to/fonts
```

## 赞助商

[LinoRoute API 中转站](https://linoroute.com/)　·　[LinoRoute AI 代充](https://shop.linoroute.com/)

## 许可

原创代码和插图采用 [MIT](LICENSE)。[Manrope](site/fonts/OFL-Manrope.txt) 与 [Noto Sans SC、TC、JP](site/fonts/OFL-NotoSansSC.txt) 字体按各自的 SIL OFL 1.1 授权。GitHub 图标来自 [SVG Picker 收录的 TheSVG](https://thesvg.org/icon/github)。LinoRoute 赞助插图沿用 [SVG Picker](https://github.com/taorobotics/svg-picker) 中的品牌素材，品牌标志归各自权利人所有。
