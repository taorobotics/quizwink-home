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
  <a href="https://edu.quizwink.com/"><img src="../.github/readme/ja/books.svg" width="32%" alt="義務教育の本棚。中国の小中学校の教科書を検索し、動く図解や二人対戦の英単語クイズを楽しめます。"></a>
  <a href="https://svg.quizwink.com/?lang=ja"><img src="../.github/readme/ja/picker.svg" width="32%" alt="SVG Picker。ロゴやアイコンを検索し、SVG コードをコピーしたり、まとめてダウンロードしたりできます。"></a>
  <a href="https://cad.quizwink.com/?lang=ja"><img src="../.github/readme/ja/cad.svg" width="32%" alt="Lino CAD。中国語で間取りを説明し、3D で確認して、DXF 図面を書き出せます。"></a>
  <br>
  <a href="https://github.com/taorobotics/AI_Education"><img src="../.github/readme/ja/books-source.svg" width="16%" alt="義務教育の本棚 · ソース"></a><a href="https://edu.quizwink.com/?lang=ja#skill"><img src="../.github/readme/books-skills.svg" width="16%" alt="義務教育の本棚 · スキル"></a>
  <a href="https://github.com/taorobotics/svg-picker"><img src="../.github/readme/ja/picker-source.svg" width="16%" alt="SVG Picker · ソース"></a><a href="https://svg.quizwink.com/?lang=ja#skill"><img src="../.github/readme/picker-skills.svg" width="16%" alt="SVG Picker · スキル"></a>
  <a href="https://github.com/taorobotics/lino-cad"><img src="../.github/readme/ja/cad-source.svg" width="16%" alt="Lino CAD · ソース"></a><a href="https://cad.quizwink.com/?lang=ja#skill"><img src="../.github/readme/cad-skills.svg" width="16%" alt="Lino CAD · スキル"></a>
</p>

<h3 align="center"><img src="../.github/readme/rule-left.svg" width="58" alt="">&ensp;スポンサー&ensp;<img src="../.github/readme/rule-right.svg" width="58" alt=""></h3>

<p align="center">
  <a href="https://linoroute.com/"><img src="../.github/readme/ja/linoroute-api.svg" width="49%" alt="LinoRoute · AI API ゲートウェイの接続方法"></a>
  <a href="https://shop.linoroute.com/"><img src="../.github/readme/ja/linoroute-shop.svg" width="49%" alt="LinoRoute · AI サブスク代行のプラン"></a>
</p>

## <img src="../.github/readme/section-1.svg" alt="01" width="66" align="absmiddle"> 3 つのスキルをまとめて導入するプロンプト

以下のプロンプトを全文コピーして AI アシスタントに送ってください。各プロジェクトのカード下にある **Skills** を選ぶと、個別の導入プロンプトと使用例を確認できます。

```text
教科書の検索、SVG アイコンの検索、間取りの作成に使う次の 3 つのスキルをインストールしてください。
現在の実行環境を確認し、各 SKILL.md を読んで適切な導入方法を選び、ローカルの変更は残してください。
導入後は各スキルの動作を確認し、すぐに試せるプロンプトを 1 つずつ教えてください。
インストールや実行ができないスキルがあれば、具体的な理由を教えてください。

https://github.com/taorobotics/AI_Education/tree/main/skills/textbook-shelf
https://github.com/taorobotics/svg-picker/tree/main/skills/svg-picker
https://github.com/taorobotics/lino-cad/tree/main/skills/lino-cad
```

## <img src="../.github/readme/section-2.svg" alt="02" width="66" align="absmiddle"> 開発ガイド

**ローカルで確認**　[site/index.html](../site/index.html) を直接開くか、リポジトリのルートで次のコマンドを実行してから [ローカルのページ](http://127.0.0.1:8080/) を開きます。

```sh
python -m http.server 8080 --bind 127.0.0.1 --directory site
```

**イラストの更新**　トップページのイラストのレイヤーは [index.html](../site/index.html)、動きは [motion.css](../site/motion.css) で調整します。Python 3.10 以降で次のコマンドを実行すると、4 言語の README 用イラストを再生成できます。

```sh
python -m pip install "fonttools[woff]"
python tools/readme_art.py
```

**フォントの更新**　中国語や日本語の文言を変えたら、`NotoSansSC.ttf`、`NotoSansTC.ttf`、`NotoSansJP.ttf` を同じディレクトリに置きます。`/path/to/fonts` をそのパスに置き換え、フォントのサブセットとイラストを作り直します。

```sh
python tools/subset_fonts.py /path/to/fonts
python tools/readme_art.py
```

> `main` にプッシュすると、[GitHub Actions](../.github/workflows/pages.yml) が `site/` のみを公開します。アニメーションは自動で始まり、OS の視差効果を減らす設定に従います。JavaScript を無効にしても、各ツールとソースコードにアクセスできます。

## <img src="../.github/readme/section-3.svg" alt="03" width="66" align="absmiddle"> 利用条件と出典

| 素材 | ライセンスと出典 |
| :--- | :--- |
| 独自のコードとイラスト | [MIT ライセンス](../LICENSE) |
| フォント | [Manrope](../site/fonts/OFL-Manrope.txt) と [Noto Sans SC、TC、JP](../site/fonts/OFL-NotoSansSC.txt) は SIL OFL 1.1 を適用。 |
| GitHub アイコン | SVG Picker に収録された [TheSVG](https://thesvg.org/icon/github) のアイコン。 |
| LinoRoute のイラスト | [SVG Picker](https://github.com/taorobotics/svg-picker) のブランド素材を使用。各商標はそれぞれの権利者に帰属します。 |
