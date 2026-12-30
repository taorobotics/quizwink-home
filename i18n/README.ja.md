<p align="center">
  <a href="https://quizwink.com/?lang=ja"><img src="../.github/readme/ja/cover.svg" width="1200" alt="Quizwink · オープンソースの道具箱。教科書の閲覧、アイコン検索、間取り作成"></a>
</p>

<p align="center">
  <a href="../README.md">简体中文</a> ·
  <a href="README.zh-Hant.md">繁體中文</a> ·
  <a href="README.en.md">English</a> ·
  <strong>日本語</strong>
</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src="../.github/readme/ja/books.svg" width="960" alt="義務教育の本棚。中国の小中学校の教科書を検索し、動く図解や二人対戦の英単語クイズを楽しめます。"></a>
</p>

<p align="center">
  <a href="https://edu.quizwink.com/"><img src="../.github/readme/web.svg" width="15" alt=""> <strong>本棚を開く</strong></a> 
  <a href="https://github.com/taorobotics/AI_Education"><img src="../.github/readme/code.svg" width="15" alt=""> ソース</a> 
  <a href="https://edu.quizwink.com/?lang=ja#skill"><img src="../.github/readme/skill.svg" width="15" alt=""> スキル</a>
</p>

<p align="center">
  <a href="https://svg.quizwink.com/?lang=ja"><img src="../.github/readme/ja/picker.svg" width="960" alt="SVG Picker。ロゴやアイコンを検索し、SVG コードをコピーしたり、まとめてダウンロードしたりできます。"></a>
</p>

<p align="center">
  <a href="https://svg.quizwink.com/?lang=ja"><img src="../.github/readme/web.svg" width="15" alt=""> <strong>SVG 検索</strong></a> 
  <a href="https://github.com/taorobotics/svg-picker"><img src="../.github/readme/code.svg" width="15" alt=""> ソース</a> 
  <a href="https://svg.quizwink.com/?lang=ja#skill"><img src="../.github/readme/skill.svg" width="15" alt=""> スキル</a>
</p>

<p align="center">
  <a href="https://cad.quizwink.com/?lang=ja"><img src="../.github/readme/ja/cad.svg" width="960" alt="Lino CAD。中国語で間取りを説明し、3D で確認して、DXF 図面を書き出せます。"></a>
</p>

<p align="center">
  <a href="https://cad.quizwink.com/?lang=ja"><img src="../.github/readme/web.svg" width="15" alt=""> <strong>図面を描く</strong></a> 
  <a href="https://github.com/taorobotics/lino-cad"><img src="../.github/readme/code.svg" width="15" alt=""> ソース</a> 
  <a href="https://cad.quizwink.com/?lang=ja#skill"><img src="../.github/readme/skill.svg" width="15" alt=""> スキル</a>
</p>

<h3 align="center">スポンサー</h3>

<p align="center">
  <a href="https://linoroute.com/"><img src="../.github/readme/linoroute-gateway.svg" width="49%" alt="LinoRoute · API ゲートウェイ"></a>
  <a href="https://shop.linoroute.com/"><img src="../.github/readme/linoroute-membership.svg" width="49%" alt="LinoRoute · AI サブスク代行"></a>
</p>

<p align="center">
  <a href="https://linoroute.com/"><strong>API ゲートウェイ</strong></a>　·　
  <a href="https://shop.linoroute.com/"><strong>AI サブスク代行</strong></a>
</p>

---

<details>
<summary><strong>3 つのスキルをまとめて導入</strong></summary>

```text
この AI アシスタントに、教科書の検索、SVG アイコンの検索、間取りの作成に使う
次の 3 つのスキルをインストールしてください。各 SKILL.md を読み、
ローカルの変更を残したまま、この環境に合った手順でインストールしてください。
動作を確認し、すぐに試せるプロンプトを 1 つずつ教えてください。
インストールできない場合は、理由と手動での導入手順を教えてください。

https://github.com/taorobotics/AI_Education/tree/main/skills/textbook-shelf
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
https://github.com/taorobotics/lino-cad/tree/main/skills/lino-cad
```

</details>

<details>
<summary><strong>ローカルでの確認と画像の更新</strong></summary>

[site/index.html](../site/index.html) を直接開くか、リポジトリのルートで次のコマンドを実行し、[ローカルのページ](http://127.0.0.1:8080/) を開きます。

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory site
```

トップページは HTML、CSS、JavaScript、SVG で構成されています。アニメーションは自動で始まり、OS の視差効果を減らす設定に従います。JavaScript を無効にしても、各ツールとソースコードにアクセスできます。`main` にプッシュすると GitHub Actions が `site/` のみを公開します。

イラストのレイヤーは [index.html](../site/index.html)、動きは [motion.css](../site/motion.css) で調整します。中国語や日本語の文言を変更したら、`NotoSansSC.ttf`、`NotoSansTC.ttf`、`NotoSansJP.ttf` を同じディレクトリに置き、Python 3.10 以降でフォントのサブセットを作り直します。README のイラストだけを更新する場合は依存パッケージをインストールしてから最後のコマンドだけを実行します。

```sh
python -m pip install "fonttools[woff]"
python tools/subset_fonts.py /path/to/fonts
python tools/readme_art.py
```

</details>

<details>
<summary><strong>ライセンスとクレジット</strong></summary>

独自のコードとイラストには [MIT ライセンス](../LICENSE)、[Manrope](../site/fonts/OFL-Manrope.txt) と [Noto Sans SC、TC、JP](../site/fonts/OFL-NotoSansSC.txt) には SIL OFL 1.1 が適用されます。GitHub アイコンは SVG Picker に収録された [TheSVG](https://thesvg.org/icon/github)、LinoRoute のイラストは [SVG Picker](https://github.com/taorobotics/svg-picker) のブランド素材を使用しています。各商標はそれぞれの権利者に帰属します。

</details>
