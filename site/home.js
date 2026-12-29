(() => {
  const words = {
    'zh-Hant': {
      title:'開源工具箱', lead:'讀課本、找圖示、畫平面圖，打開瀏覽器就能用。',
      book:'九年義務教育·書架', edu:'依年級和學科找課本，\n體驗互動插圖和雙人單字 PK。',
      svg:'搜尋品牌標誌和介面圖示，\n複製 SVG 程式碼或批次下載。',
      cad:'用中文描述格局，預覽 3D 空間，\n匯出可編輯的 DXF 圖面。',
      eduCTA:'打開書架', svgCTA:'查找圖示', cadCTA:'開始繪圖', source:'原始碼',
      sponsor:'贊助商', api:'AI API 中轉站', shop:'AI 會員代儲',
      apiInfo:'透過單一介面呼叫 GPT、Claude、Gemini 等模型。', apiCTA:'查看串接方式',
      shopInfo:'開通或續訂 ChatGPT、Claude、Gemini 會員。', shopCTA:'查看會員方案',
      pause:'暫停動效', play:'播放動效'
    },
    en: {
      title:'Open-source tools', lead:'Read textbooks, find icons and draw floor plans in your browser.',
      book:'Textbook Shelf', edu:'Browse Chinese textbooks for grades 1–9, explore interactive diagrams and play vocabulary duels.',
      svg:'Search for logos and interface icons. Copy the SVG code or download a collection.',
      cad:'Describe a floor plan in Chinese, preview it in 3D and export an editable DXF file.',
      eduCTA:'Open shelf', svgCTA:'Find icons', cadCTA:'Open CAD', source:'Source',
      sponsor:'Sponsors', api:'AI API Gateway', shop:'AI Memberships',
      apiInfo:'Use GPT, Claude and Gemini through one API.', apiCTA:'Explore the API',
      shopInfo:'Start or renew a ChatGPT, Claude or Gemini subscription.', shopCTA:'View plans',
      pause:'Pause motion', play:'Play motion'
    },
    ja: {
      title:'オープンソースの道具箱', lead:'教科書の閲覧、アイコン検索、間取り作成をブラウザで。',
      book:'義務教育の本棚', edu:'中国の小学・中学の教科書を学年と教科で検索。動く図解や二人対戦の英単語クイズも楽しめます。',
      svg:'ブランドロゴや UI アイコンを検索し、SVG コードをコピーしたり、まとめてダウンロードしたりできます。',
      cad:'中国語で間取りを説明し、3D で確認して、編集可能な DXF 図面を書き出せます。',
      eduCTA:'本棚を開く', svgCTA:'アイコン検索', cadCTA:'図面を描く', source:'ソース',
      sponsor:'スポンサー', api:'AI API ゲートウェイ', shop:'AI サブスク代行',
      apiInfo:'ひとつの API から GPT、Claude、Gemini を利用できます。', apiCTA:'接続方法を見る',
      shopInfo:'ChatGPT、Claude、Gemini の新規契約や更新をサポート。', shopCTA:'プランを見る',
      pause:'アニメーションを停止', play:'アニメーションを再生'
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
  const heading = document.querySelector('h1');
  const title = heading.textContent;
  heading.setAttribute('aria-label', title);
  const parts = locale === 'en' ? title.split(/( )/) : Array.from(title);
  heading.replaceChildren(...parts.map((part, i) => {
    const unit = document.createElement('span');
    unit.textContent = part === ' ' ? '\u00a0' : part;
    unit.setAttribute('aria-hidden', 'true');
    unit.style.animationDelay = (i * 50) + 'ms';
    return unit;
  }));

  const motion = document.querySelector('.motion-switch');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const labels = words[locale] || {play:'播放动效', pause:'暂停动效'};
  let paused = false;
  try { paused = localStorage.getItem('quizwink.motion') === 'paused'; } catch {}
  function syncMotion() {
    motion.hidden = reduced.matches;
    document.documentElement.classList.toggle('moving', !reduced.matches && !paused);
    if (reduced.matches || paused) resetDepth();
    else document.documentElement.classList.add('animated');
    motion.title = paused ? labels.play : labels.pause;
    motion.setAttribute('aria-label', motion.title);
  }
  function resetDepth() {
    document.querySelectorAll('[data-depth]').forEach(layer => layer.style.removeProperty('translate'));
  }

  // Offset the illustration layers only. Keep the hit area and type still.
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)');
  for (const panel of document.querySelectorAll('article, .offer')) {
    const layers = Array.from(panel.querySelectorAll('[data-depth]'));
    let frame = 0;
    function clear() {
      cancelAnimationFrame(frame);
      layers.forEach(layer => layer.style.removeProperty('translate'));
    }
    panel.addEventListener('pointermove', event => {
      if (!finePointer.matches || event.pointerType !== 'mouse' || reduced.matches || paused) return;
      if (event.target.closest('.code')) return clear();
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        if (paused || reduced.matches) return;
        const box = panel.getBoundingClientRect();
        const x = (event.clientX - box.left) / box.width - .5;
        const y = (event.clientY - box.top) / box.height - .5;
        for (const layer of layers) {
          const depth = Number(layer.dataset.depth);
          layer.style.translate = (x * depth).toFixed(2) + 'px ' + (y * depth).toFixed(2) + 'px';
        }
      });
    }, {passive:true});
    panel.addEventListener('pointerleave', clear);
    panel.addEventListener('pointercancel', clear);
  }
  syncMotion();
  if (!paused && !reduced.matches) {
    document.documentElement.classList.add('arrive');
    setTimeout(() => document.documentElement.classList.remove('arrive'), 1700);
  }
  // Play each scene's introduction when it comes into view, including on phones.
  if ('IntersectionObserver' in window) {
    const seen = new WeakSet();
    const observer = new IntersectionObserver(entries => {
      for (const {target, isIntersecting} of entries) {
        target.classList.toggle('offscreen', !isIntersecting);
        if (isIntersecting && !seen.has(target) && target.matches('.scene')) {
          seen.add(target);
          if (paused || reduced.matches) continue;
          target.classList.add('enter');
          setTimeout(() => target.classList.remove('enter'), 1500);
        }
      }
    }, {rootMargin:'12px'});
    document.querySelectorAll('.scene, .pitch-art, .sky, .headline, .brand').forEach(el => observer.observe(el));
  }
  reduced.addEventListener('change', syncMotion);
  motion.addEventListener('click', () => {
    paused = !paused;
    try { localStorage.setItem('quizwink.motion', paused ? 'paused' : 'play'); } catch {}
    syncMotion();
  });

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
