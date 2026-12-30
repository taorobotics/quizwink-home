<p align="center">
  <a href="https://quizwink.com/?lang=zh-Hant"><img src="../.github/readme/zh-Hant/cover.svg" width="1200" alt="Quizwink · 開源工具箱，讀課本、找圖示、畫平面圖"></a>
</p>

<p align="center">
  <a href="../README.md">简体中文</a> ·
  <strong>繁體中文</strong> ·
  <a href="README.en.md">English</a> ·
  <a href="README.ja.md">日本語</a>
</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src="../.github/readme/zh-Hant/books.svg" width="960" alt="九年義務教育·書架，依年級和學科查找課本，體驗互動插圖和雙人單字 PK"></a>
</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src="../.github/readme/web.svg" width="15" alt=""> <strong>打開書架</strong></a> 
  <a href="https://github.com/taorobotics/AI_Education"><img src="../.github/readme/code.svg" width="15" alt=""> 原始碼</a> 
  <a href="https://edu.quizwink.com/?lang=zh-Hant#skill"><img src="../.github/readme/skill.svg" width="15" alt=""> 安裝 Skill</a>
</p>

<p align="center">
  <a href="https://svg.quizwink.com/?lang=zh-TW"><img src="../.github/readme/zh-Hant/picker.svg" width="960" alt="SVG Picker，搜尋品牌標誌和介面圖示，複製 SVG 或批次下載"></a>
</p>

<p align="center">
  <a href="https://svg.quizwink.com/?lang=zh-TW"><img src="../.github/readme/web.svg" width="15" alt=""> <strong>查找圖示</strong></a> 
  <a href="https://github.com/taorobotics/svg-picker"><img src="../.github/readme/code.svg" width="15" alt=""> 原始碼</a> 
  <a href="https://svg.quizwink.com/?lang=zh-TW#skill"><img src="../.github/readme/skill.svg" width="15" alt=""> 安裝 Skill</a>
</p>

<p align="center">
  <a href="https://cad.quizwink.com/?lang=zh-Hant"><img src="../.github/readme/zh-Hant/cad.svg" width="960" alt="Lino CAD，用中文描述格局，預覽 3D 空間，匯出 DXF 圖面"></a>
</p>

<p align="center">
  <a href="https://cad.quizwink.com/?lang=zh-Hant"><img src="../.github/readme/web.svg" width="15" alt=""> <strong>開始繪圖</strong></a> 
  <a href="https://github.com/taorobotics/lino-cad"><img src="../.github/readme/code.svg" width="15" alt=""> 原始碼</a> 
  <a href="https://cad.quizwink.com/?lang=zh-Hant#skill"><img src="../.github/readme/skill.svg" width="15" alt=""> 安裝 Skill</a>
</p>

<h3 align="center">贊助商</h3>

<p align="center">
  <a href="https://linoroute.com/"><img src="../.github/readme/linoroute-gateway.svg" width="49%" alt="LinoRoute · AI API 中轉站"></a>
  <a href="https://shop.linoroute.com/"><img src="../.github/readme/linoroute-membership.svg" width="49%" alt="LinoRoute · AI 會員代儲"></a>
</p>

<p align="center">
  <a href="https://linoroute.com/"><strong>AI API 中轉站</strong></a>　·　
  <a href="https://shop.linoroute.com/"><strong>AI 會員代儲</strong></a>
</p>

---

<details>
<summary><strong>用一段提示詞安裝三個 Skills</strong></summary>

```text
請在目前的 AI 助理中安裝以下三個 Skills，分別用來查課本、找 SVG 圖示和畫平面圖。
先閱讀各自的 SKILL.md，依照目前平台的方式安裝，保留現有的本機修改。
安裝後檢查每個 Skill 是否可用，並各給我一句可以直接試用的提示詞。
如果目前的平台無法安裝，請說明原因和手動安裝方法。

https://github.com/taorobotics/AI_Education/tree/main/skills/textbook-shelf
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
https://github.com/taorobotics/lino-cad/tree/main/skills/lino-cad
```

</details>

<details>
<summary><strong>本機預覽與插畫維護</strong></summary>

直接開啟 [site/index.html](../site/index.html)，或在專案根目錄執行以下指令，再開啟 [本機首頁](http://127.0.0.1:8080/)。

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory site
```

首頁使用原生 HTML、CSS、JavaScript 和 SVG。動效會自動啟動，並遵循系統的「減少動態效果」設定。停用 JavaScript 後仍可開啟三個專案和原始碼。推送到 `main` 後，GitHub Actions 只發布 `site/` 目錄。

插畫圖層在 [index.html](../site/index.html)，動效在 [motion.css](../site/motion.css)。修改中日文文案後，將 `NotoSansSC.ttf`、`NotoSansTC.ttf` 和 `NotoSansJP.ttf` 放在同一目錄，用 Python 3.10 或更新版本建立字型子集。若只修改 README 插畫，安裝相依套件後只需執行最後一行。

```sh
python -m pip install "fonttools[woff]"
python tools/subset_fonts.py /path/to/fonts
python tools/readme_art.py
```

</details>

<details>
<summary><strong>授權與素材來源</strong></summary>

原創程式碼和插畫採用 [MIT](../LICENSE) 授權。[Manrope](../site/fonts/OFL-Manrope.txt) 和 [Noto Sans SC、TC、JP](../site/fonts/OFL-NotoSansSC.txt) 字型採用 SIL OFL 1.1。GitHub 圖示來自 SVG Picker 收錄的 [TheSVG](https://thesvg.org/icon/github)。LinoRoute 插畫沿用 [SVG Picker](https://github.com/taorobotics/svg-picker) 的品牌素材，商標歸各自權利人所有。

</details>
