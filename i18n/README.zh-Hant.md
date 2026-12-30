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
  <a href="https://edu.quizwink.com/"><img src="../.github/readme/zh-Hant/books.svg" width="32%" alt="九年義務教育·書架，依年級和學科查找課本，體驗互動插圖和雙人單字 PK"></a>
  <a href="https://svg.quizwink.com/?lang=zh-TW"><img src="../.github/readme/zh-Hant/picker.svg" width="32%" alt="SVG Picker，搜尋品牌標誌和介面圖示，複製 SVG 或批次下載"></a>
  <a href="https://cad.quizwink.com/?lang=zh-Hant"><img src="../.github/readme/zh-Hant/cad.svg" width="32%" alt="Lino CAD，用中文描述格局，預覽 3D 空間，匯出 DXF 圖面"></a>
  <br>
  <a href="https://github.com/taorobotics/AI_Education"><img src="../.github/readme/zh-Hant/books-source.svg" width="16%" alt="九年義務教育·書架 · 原始碼"></a><a href="https://edu.quizwink.com/?lang=zh-Hant#skill"><img src="../.github/readme/books-skills.svg" width="16%" alt="九年義務教育·書架 · 安裝 Skill"></a>
  <a href="https://github.com/taorobotics/svg-picker"><img src="../.github/readme/zh-Hant/picker-source.svg" width="16%" alt="SVG Picker · 原始碼"></a><a href="https://svg.quizwink.com/?lang=zh-TW#skill"><img src="../.github/readme/picker-skills.svg" width="16%" alt="SVG Picker · 安裝 Skill"></a>
  <a href="https://github.com/taorobotics/lino-cad"><img src="../.github/readme/zh-Hant/cad-source.svg" width="16%" alt="Lino CAD · 原始碼"></a><a href="https://cad.quizwink.com/?lang=zh-Hant#skill"><img src="../.github/readme/cad-skills.svg" width="16%" alt="Lino CAD · 安裝 Skill"></a>
</p>

<h3 align="center"><img src="../.github/readme/rule-left.svg" width="58" alt="">&ensp;贊助商&ensp;<img src="../.github/readme/rule-right.svg" width="58" alt=""></h3>

<p align="center">
  <a href="https://linoroute.com/"><img src="../.github/readme/zh-Hant/linoroute-api.svg" width="49%" alt="LinoRoute · AI API 中轉站，查看串接方式"></a>
  <a href="https://shop.linoroute.com/"><img src="../.github/readme/zh-Hant/linoroute-shop.svg" width="49%" alt="LinoRoute · AI 會員代儲，查看會員方案"></a>
</p>

## <img src="../.github/readme/section-1.svg" alt="01" width="66" align="absmiddle"> 安裝三個 Skills

複製整段提示詞，傳給支援 Skills 的 AI 助理。若只想安裝其中一個，請點選對應專案下方的 **Skills**。

```text
請在目前的 AI 助理中安裝以下三個 Skills，分別用來查課本、找 SVG 圖示和畫平面圖。
先閱讀各自的 SKILL.md，依照目前平台的方式安裝，保留現有的本機修改。
安裝後檢查每個 Skill 是否可用，並各給我一句可以直接試用的提示詞。
如果目前的平台無法安裝，請說明原因和手動安裝方法。

https://github.com/taorobotics/AI_Education/tree/main/skills/textbook-shelf
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
https://github.com/taorobotics/lino-cad/tree/main/skills/lino-cad
```

## <img src="../.github/readme/section-2.svg" alt="02" width="66" align="absmiddle"> 本機預覽與維護

**預覽首頁**　直接開啟 [site/index.html](../site/index.html)，或在專案根目錄執行下列指令，再開啟 [本機首頁](http://127.0.0.1:8080/)。

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory site
```

**更新插畫**　在 [index.html](../site/index.html) 編輯首頁插畫圖層，在 [motion.css](../site/motion.css) 調整動效。使用 Python 3.10 或更新版本執行下列指令，重新產生四種語言的 README 插畫。

```sh
python -m pip install "fonttools[woff]"
python tools/readme_art.py
```

**更新字型**　修改中日文文案後，將 `NotoSansSC.ttf`、`NotoSansTC.ttf` 和 `NotoSansJP.ttf` 放在同一個目錄。將下方的 `/path/to/fonts` 換成該目錄，再產生字型子集和插畫。

```sh
python tools/subset_fonts.py /path/to/fonts
python tools/readme_art.py
```

> 推送至 `main` 後，[GitHub Actions](../.github/workflows/pages.yml) 只發布 `site/`。首頁動效自動播放，並遵循系統的「減少動態效果」設定。停用 JavaScript 後仍可開啟三個專案和原始碼。

## <img src="../.github/readme/section-3.svg" alt="03" width="66" align="absmiddle"> 授權與素材來源

| 內容 | 授權與來源 |
| :--- | :--- |
| 原創程式碼與插畫 | [MIT 授權條款](../LICENSE) |
| 介面字型 | [Manrope](../site/fonts/OFL-Manrope.txt) 和 [Noto Sans SC、TC、JP](../site/fonts/OFL-NotoSansSC.txt) 均採用 SIL OFL 1.1。 |
| GitHub 圖示 | 來自 SVG Picker 收錄的 [TheSVG](https://thesvg.org/icon/github)。 |
| LinoRoute 插畫 | 沿用 [SVG Picker](https://github.com/taorobotics/svg-picker) 的品牌素材，商標歸各自權利人所有。 |
