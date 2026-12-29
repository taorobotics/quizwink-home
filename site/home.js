(() => {
  const words = {
    'zh-Hant': {
      title:'開源工具箱', lead:'讀課本、找圖示、畫平面圖，打開瀏覽器就能用。',
      book:'九年義務教育·書架', edu:'依年級和學科找課本，體驗互動插圖和雙人同螢幕單字 PK。',
      svg:'搜尋品牌標誌和介面圖示，複製 SVG 程式碼或批次下載。',
      cad:'用中文描述格局，預覽三維空間，匯出可編輯的 DXF 圖面。',
      eduCTA:'打開書架', svgCTA:'查找圖示', cadCTA:'開始繪圖', source:'原始碼',
      sponsor:'贊助商', api:'API 中轉站', shop:'AI 代儲'
    },
    en: {
      title:'Open-source tools', lead:'Read textbooks, find icons and draw floor plans in your browser.',
      book:'Textbook Shelf', edu:'Browse Chinese textbooks for grades 1–9, explore interactive diagrams and play vocabulary duels.',
      svg:'Search for logos and interface icons. Copy the SVG code or download a collection.',
      cad:'Describe a floor plan in Chinese, preview it in 3D and export an editable DXF file.',
      eduCTA:'Open shelf', svgCTA:'Find icons', cadCTA:'Open CAD', source:'Source',
      sponsor:'Sponsors', api:'API Gateway', shop:'AI Top-ups'
    },
    ja: {
      title:'オープンソースの道具箱', lead:'教科書の閲覧、アイコン検索、間取り作成をブラウザで。',
      book:'義務教育の本棚', edu:'中国の小学・中学の教科書を学年と教科で検索。動く図解や二人対戦の英単語クイズも楽しめます。',
      svg:'ブランドロゴや UI アイコンを検索し、SVG コードをコピーしたり、まとめてダウンロードしたりできます。',
      cad:'中国語で間取りを説明し、3D で確認して、編集可能な DXF 図面を書き出せます。',
      eduCTA:'本棚を開く', svgCTA:'アイコン検索', cadCTA:'図面を描く', source:'ソース',
      sponsor:'スポンサー', api:'API ゲートウェイ', shop:'AI チャージ'
    }
  };
  const select = document.querySelector('select');
  const url = new URL(location.href);
  const initial = url.searchParams.get('lang');
  const locale = Object.hasOwn(words, initial) ? initial : 'zh-CN';
  select.value = locale;
  document.documentElement.lang = locale;
  if (locale !== 'zh-CN') {
    document.querySelectorAll('[data-i]').forEach(el => {
      el.textContent = words[locale][el.dataset.i];
    });
    document.title = 'Quizwink · ' + words[locale].title;
    document.querySelector('meta[name=description]').content = words[locale].lead;
  }
  for (const link of document.querySelectorAll('[data-site]')) {
    const key = link.dataset.site;
    const onDomain = ['quizwink.com', 'www.quizwink.com'].includes(location.hostname);
    const dest = new URL(onDomain ? 'https://' + key + '.quizwink.com/' : link.href);
    if (key !== 'edu' && locale !== 'zh-CN') {
      dest.searchParams.set('lang', key === 'svg' && locale === 'zh-Hant' ? 'zh-TW' : locale);
    }
    link.href = dest.href;
  }
  select.addEventListener('change', () => {
    if (select.value === 'zh-CN') url.searchParams.delete('lang');
    else url.searchParams.set('lang', select.value);
    location.assign(url.href);
  });
  window.addEventListener('pageshow', () => { select.value = locale; });
})();
