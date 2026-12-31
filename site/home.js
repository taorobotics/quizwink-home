(() => {
  const words = {
    'zh-Hant': {
      title:'開源工具箱', lead:'從備課、繪圖到影片創作，八個開源工具，打開瀏覽器就能用。',
      book:'九年義務教育·書架', edu:'依年級和學科找課本，\n體驗互動插圖和雙人單字 PK。',
      svg:'搜尋品牌標誌和介面圖示，\n複製 SVG 程式碼或批次下載。',
      cad:'用中文描述格局，預覽 3D 空間，\n匯出可編輯的 DXF 圖面。',
      classroom:'拖曳圖形講解畢氏定理，\n框選板書，AI 支援四語出題。', classCTA:'打開白板',
      slides:'將大綱或 Markdown 製成\n可編輯的 PPTX 和互動網頁。', slidesCTA:'製作簡報',
      hongbaoTitle:'歲箋 · 紅包封面', hongbao:'用 AI 設計羊年紅包封面，\n下載靜態圖或原版動畫。', hongbaoCTA:'做封面',
      muse:'查找 Muse Video 2 提示詞，\n查看原片出處，複製範本。', museCTA:'找靈感',
      filmTitle:'剪小敘', film:'線上編輯旁白稿，匯出 SRT。\n本機配音剪輯，輸出 MP4。', filmCTA:'寫旁白',
      eduCTA:'打開書架', svgCTA:'查找圖示', cadCTA:'開始繪圖', source:'原始碼',
      sponsor:'贊助商', api:'AI API 中轉站', shop:'AI 會員代儲',
      apiInfo:'透過單一介面呼叫 GPT、Claude、Gemini 等模型。', apiCTA:'查看串接方式',
      shopInfo:'開通或續訂 ChatGPT、Claude、Gemini 會員。', shopCTA:'查看會員方案'
    },
    en: {
      title:'Open-source tools', lead:'Eight tools for teaching, design and video creation, all in your browser.',
      book:'Textbook Shelf', edu:'Explore Chinese textbooks for grades 1–9, interactive diagrams and word games.',
      svg:'Search for logos and interface icons. Copy the SVG code or download a collection.',
      cad:'Describe a floor plan in Chinese, preview it in 3D and export an editable DXF file.',
      classroom:'Explore the Pythagorean theorem. Create AI questions in four languages.', classCTA:'Open board',
      slides:'Turn outlines or Markdown into editable PowerPoint slides and interactive web presentations.', slidesCTA:'Make slides',
      hongbaoTitle:'Suijian', hongbao:'Create red packet art with AI. Save a still or an original animation.', hongbaoCTA:'Design',
      muse:'Find Muse Video 2 prompts, view the original posts and copy templates.', museCTA:'Explore',
      filmTitle:'Jianxiaoxu', film:'Write scripts and export SRT online. Add voice and render MP4 locally.', filmCTA:'Edit script',
      eduCTA:'Open shelf', svgCTA:'Find icons', cadCTA:'Open CAD', source:'Source',
      sponsor:'Sponsors', api:'AI API Gateway', shop:'AI Memberships',
      apiInfo:'Use GPT, Claude and Gemini through one API.', apiCTA:'Explore the API',
      shopInfo:'Start or renew a ChatGPT, Claude or Gemini subscription.', shopCTA:'View plans'
    },
    ja: {
      title:'オープンソースの道具箱', lead:'授業の準備から図面や動画の制作まで、ブラウザで使える 8 つのツール。',
      book:'義務教育の本棚', edu:'中国の小学・中学の教科書を学年と教科で検索。動く図解や二人対戦の英単語クイズも楽しめます。',
      svg:'ブランドロゴや UI アイコンを検索し、SVG コードをコピーしたり、まとめてダウンロードしたりできます。',
      cad:'中国語で間取りを説明し、3D で確認して、編集可能な DXF 図面を書き出せます。',
      classroom:'図形を動かして三平方の定理を解説。AI が 4 言語で練習問題を作成。', classCTA:'白板を開く',
      slides:'構成案や Markdown から、編集できる PPTX とインタラクティブなウェブ資料を作成。', slidesCTA:'スライド作成',
      hongbaoTitle:'歳箋・紅包カバー', hongbao:'AI で未年の紅包カバーを作成。静止画や付属の動画を保存。', hongbaoCTA:'作成する',
      muse:'Muse Video 2 のプロンプトを検索。元の動画を確認し、テンプレートをコピー。', museCTA:'動画を探す',
      filmTitle:'Jianxiaoxu', film:'ブラウザで台本を編集し SRT 出力。ローカルで音声を付けて MP4 に。', filmCTA:'台本作成',
      eduCTA:'本棚を開く', svgCTA:'アイコン検索', cadCTA:'図面を描く', source:'ソース',
      sponsor:'スポンサー', api:'AI API ゲートウェイ', shop:'AI サブスク代行',
      apiInfo:'ひとつの API から GPT、Claude、Gemini を利用できます。', apiCTA:'接続方法を見る',
      shopInfo:'ChatGPT、Claude、Gemini の新規契約や更新をサポート。', shopCTA:'プランを見る'
    }
  };
  const url = new URL(location.href);
  const initial = url.searchParams.get('lang');
  const locale = Object.hasOwn(words, initial) ? initial : 'zh-CN';
  document.documentElement.lang = locale;
  if (locale !== 'zh-CN') {
    document.querySelectorAll('[data-i]').forEach(el => {
      el.textContent = words[locale][el.dataset.i];
    });
    document.title = 'Quizwink · ' + words[locale].title;
    document.querySelector('meta[name=description]').content = words[locale].lead;
    document.querySelector('meta[property="og:description"]').content = words[locale].lead;
    document.querySelector('meta[property="og:title"]').content = document.title;
  }
  if (locale.startsWith('zh')) {
    const lead = document.querySelector('[data-i=lead]');
    const segments = lead.textContent.split(/，(?=打)/);
    if (segments.length === 2) {
      const tail = document.createElement('span');
      tail.textContent = segments[1];
      lead.replaceChildren(segments[0] + '，', tail);
    }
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

  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const canAnimate = () => !reduced.matches && !document.hidden;
  function syncMotion() {
    const moving = canAnimate();
    document.documentElement.classList.toggle('moving', moving);
    if (moving) document.documentElement.classList.add('animated');
    else document.querySelectorAll('[data-depth]').forEach(layer => layer.style.removeProperty('translate'));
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
      if (!finePointer.matches || event.pointerType !== 'mouse' || !canAnimate()) return;
      if (event.target.closest('.code')) return clear();
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        if (!canAnimate()) return;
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
  if (canAnimate()) {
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
          if (!canAnimate()) continue;
          target.classList.add('enter');
          setTimeout(() => target.classList.remove('enter'), 1500);
        }
      }
    }, {rootMargin:'12px'});
    document.querySelectorAll('.scene, .pitch-art, .sky, .headline, .brand').forEach(el => observer.observe(el));
  }
  reduced.addEventListener('change', syncMotion);
  document.addEventListener('visibilitychange', syncMotion);

  const onDomain = ['quizwink.com', 'www.quizwink.com'].includes(location.hostname);
  for (const link of document.querySelectorAll('[data-site]')) {
    const key = link.dataset.site;
    if (key === 'hongbao' && !onDomain) {
      // Keep the bundled editor reachable in local copies and previews under a subpath.
      link.setAttribute('href', 'hongbao/index.html' + (locale === 'zh-CN' ? '' : '?lang=' + locale));
      continue;
    }
    const dest = new URL(onDomain ? 'https://' + key + '.quizwink.com/' : link.href);
    if (key === 'class') {
      dest.searchParams.set('lang', locale === 'zh-CN' ? 'zh' : locale);
    } else if (key !== 'edu' && locale !== 'zh-CN') {
      dest.searchParams.set('lang', key === 'svg' && locale === 'zh-Hant' ? 'zh-TW' : locale);
    }
    link.href = dest.href;
  }
  const language = document.querySelector('.language');
  const trigger = language.querySelector('summary');
  const choices = Array.from(language.querySelectorAll('a'));
  for (const link of choices) {
    const dest = new URL(url);
    if (link.lang === 'zh-CN') dest.searchParams.delete('lang');
    else dest.searchParams.set('lang', link.lang);
    link.href = dest.href;
    if (link.lang === locale) {
      link.setAttribute('aria-current', 'page');
      trigger.querySelector('span').textContent = link.textContent;
    }
  }
  language.addEventListener('keydown', event => {
    if (event.key === 'Escape' && language.open) {
      language.open = false;
      trigger.focus();
      return;
    }
    if (!['ArrowDown', 'ArrowUp', 'Home', 'End'].includes(event.key)) return;
    event.preventDefault();
    language.open = true;
    const i = choices.indexOf(document.activeElement);
    const end = choices.length - 1;
    if (event.key === 'Home') choices[0].focus();
    else if (event.key === 'End') choices[end].focus();
    else if (event.key === 'ArrowUp') choices[i <= 0 ? end : i - 1].focus();
    else choices[i === end ? 0 : i + 1].focus();
  });
  function closeOutside(event) {
    if (language.open && !language.contains(event.target)) language.open = false;
  }
  document.addEventListener('pointerdown', closeOutside);
  document.addEventListener('focusin', closeOutside);
  window.addEventListener('pageshow', () => { language.open = false; });
})();
