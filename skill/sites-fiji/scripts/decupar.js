// Decupagem de página, Sites FIJI.
// Roda dentro do navegador do app (javascript_tool), na página de referência já aberta
// e já rolada até o fim (para carregar o que aparece com a rolagem).
// Só lê. Não envia nada para fora, não clica e não muda a página.
// Devolve o JSON em texto com a ordem das seções, as chamadas, os botões, o estilo,
// o movimento e as bibliotecas. Guardar o JSON em Fiji Processos/referencias/<site>/decupagem-AAAA-MM-DD/
// e passar ao scripts/ficha_decupagem.py.
(() => {
  const vis = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 2 && r.height > 2 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.01;
  };
  const txt = (el) => (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim();
  const corta = (t, n) => (t.length > n ? t.slice(0, n) + '…' : t);
  const topo = (el) => el.getBoundingClientRect().top + scrollY;

  // 1. Seções: filhos grandes do main (ou do body), em ordem de altura na página.
  const raiz = document.querySelector('main') || document.body;
  // Construtores (Elementor, Framer, Webflow) embrulham a página em camadas: descer
  // enquanto um bloco só ocupar quase a página inteira.
  const alturaPagina = document.documentElement.scrollHeight;
  const grandes = (el) => [...el.children].filter((c) => vis(c) && c.getBoundingClientRect().height > 120);
  let blocos = grandes(raiz);
  for (let nivel = 0; nivel < 8; nivel++) {
    const maior = [...blocos].sort((a, b) => b.getBoundingClientRect().height - a.getBoundingClientRect().height)[0];
    if (!maior || blocos.length > 3 || maior.getBoundingClientRect().height < alturaPagina * 0.6) break;
    const filhos = grandes(maior);
    if (filhos.length < 2) { blocos = filhos.length ? filhos : blocos; if (!filhos.length) break; continue; }
    blocos = blocos.filter((b) => b !== maior).concat(filhos);
  }
  const secoes = blocos
    .sort((a, b) => topo(a) - topo(b))
    .map((el, i) => {
      const s = getComputedStyle(el);
      const t = txt(el);
      const titulos = [...el.querySelectorAll('h1,h2,h3')].filter(vis).map((h) => h.tagName.toLowerCase() + ': ' + corta(txt(h), 140));
      const botoes = [...el.querySelectorAll('a,button')]
        .filter(vis)
        .map((b) => ({ texto: corta(txt(b), 60), destino: b.getAttribute('href') || '' }))
        .filter((b) => b.texto && (/wa\.me|whatsapp|#|http|checkout|pay|comprar|quero|agend|fale|baixar|garant/i.test(b.destino + ' ' + b.texto)));
      return {
        ordem: i + 1,
        marca: el.id || el.getAttribute('data-framer-name') || el.className?.toString().split(' ')[0] || el.tagName.toLowerCase(),
        altura_px: Math.round(el.getBoundingClientRect().height),
        fundo: s.backgroundColor,
        palavras: t ? t.split(' ').length : 0,
        titulos: titulos.slice(0, 4),
        primeira_frase: corta(t, 220),
        botoes: botoes.slice(0, 4),
        imagens: el.querySelectorAll('img,picture,svg image').length,
        videos: el.querySelectorAll('video,iframe[src*="youtube"],iframe[src*="vimeo"]').length,
        canvas: el.querySelectorAll('canvas').length,
        fixo_ou_preso: [...el.querySelectorAll('*')].slice(0, 400).some((n) => /sticky|fixed/.test(getComputedStyle(n).position)),
        formulario: el.querySelectorAll('form,input[type=email],input[type=tel]').length > 0,
      };
    });

  // 2. Estilo: fontes e cores mais usadas.
  const conta = (lista) => Object.entries(lista.reduce((m, v) => ((m[v] = (m[v] || 0) + 1), m), {})).sort((a, b) => b[1] - a[1]);
  const amostra = [...document.querySelectorAll('h1,h2,h3,p,li,a,button,span')].filter(vis).slice(0, 1500);
  const fonte = (sel) => {
    const el = [...document.querySelectorAll(sel)].find(vis);
    if (!el) return null;
    const s = getComputedStyle(el);
    return { familia: s.fontFamily, peso: s.fontWeight, tamanho: s.fontSize, entrelinha: s.lineHeight, espacamento: s.letterSpacing, caixa: s.textTransform };
  };
  const estilo = {
    fonte_h1: fonte('h1'),
    fonte_h2: fonte('h2'),
    fonte_texto: fonte('p'),
    fonte_botao: fonte('a[class*=btn],a[class*=button],button'),
    cores_texto: conta(amostra.map((e) => getComputedStyle(e).color)).slice(0, 6),
    cores_fundo: conta([...document.querySelectorAll('body,section,header,footer,div')].filter(vis).slice(0, 1500).map((e) => getComputedStyle(e).backgroundColor).filter((c) => c !== 'rgba(0, 0, 0, 0)')).slice(0, 8),
    variaveis_root: (() => {
      const out = {};
      for (const folha of document.styleSheets) {
        let regras;
        try { regras = folha.cssRules; } catch (e) { continue; }
        for (const r of regras || []) {
          if (r.selectorText === ':root' && r.style) for (const p of r.style) if (p.startsWith('--') && !/^--(wp-|wp--|swiper|iti|e-|elementor|tw-)/.test(p)) out[p] = r.style.getPropertyValue(p).trim();
        }
      }
      return Object.fromEntries(Object.entries(out).slice(0, 60));
    })(),
    largura_maxima: (() => {
      const w = [...document.querySelectorAll('div,section')].filter(vis).map((e) => getComputedStyle(e).maxWidth).filter((v) => v.endsWith('px'));
      return conta(w).slice(0, 3);
    })(),
    raio_dos_cantos: conta(amostra.map((e) => getComputedStyle(e).borderRadius).filter((v) => v !== '0px')).slice(0, 3),
  };

  // 3. Movimento, 3D e bibliotecas.
  const scripts = [...document.scripts].map((s) => s.src).filter(Boolean);
  const tem = (re) => scripts.some((s) => re.test(s));
  const gl = [...document.querySelectorAll('canvas')].map((c) => {
    let tipo = '2d ou vazio';
    try { if (c.getContext('webgl2') || c.getContext('webgl')) tipo = 'webgl (provável)'; } catch (e) {}
    const r = c.getBoundingClientRect();
    return { largura: Math.round(r.width), altura: Math.round(r.height), tipo };
  });
  const animacoesCss = (() => {
    const nomes = new Set();
    let timeline = false;
    for (const folha of document.styleSheets) {
      let regras;
      try { regras = folha.cssRules; } catch (e) { continue; }
      for (const r of regras || []) {
        if (r.type === 7 && r.name) nomes.add(r.name);
        if (r.cssText && /animation-timeline|view-timeline|scroll-timeline/.test(r.cssText)) timeline = true;
      }
    }
    return { keyframes: [...nomes].slice(0, 30), rolagem_em_css: timeline };
  })();
  const movimento = {
    gsap: !!window.gsap || tem(/gsap/i),
    scrolltrigger: !!window.ScrollTrigger || tem(/ScrollTrigger/i),
    lenis_rolagem_suave: !!window.lenis || !!window.Lenis || document.documentElement.classList.contains('lenis') || tem(/lenis/i),
    locomotive: tem(/locomotive/i) || !!document.querySelector('[data-scroll-container]'),
    three_js: !!window.THREE || tem(/three(\.module)?(\.min)?\.js/i),
    spline: tem(/spline/i) || !!document.querySelector('spline-viewer'),
    lottie: tem(/lottie|bodymovin/i) || !!document.querySelector('lottie-player,dotlottie-player'),
    framer_motion: !!document.querySelector('[data-framer-name],[data-framer-component-type]'),
    aos: tem(/aos/i) || !!document.querySelector('[data-aos]'),
    swiper_carrossel: tem(/swiper|splide|glide|slick/i) || !!document.querySelector('.swiper,.splide'),
    canvas: gl,
    videos_de_fundo: [...document.querySelectorAll('video')].filter((v) => v.autoplay || v.muted || v.loop).length,
    animacoes_css: animacoesCss,
    transformacoes_3d_css: amostra.concat([...document.querySelectorAll('div')].slice(0, 800)).some((e) => {
      const s = getComputedStyle(e);
      return (s.perspective && s.perspective !== 'none') || s.transformStyle === 'preserve-3d' || /matrix3d|rotate[XY]|translateZ/.test(s.transform);
    }),
  };

  // 4. Construção e rastreio (para saber com o que foi feito, não para copiar).
  const gerador = document.querySelector('meta[name=generator]')?.content || '';
  const construcao = {
    gerador,
    next_js: !!document.getElementById('__next') || !!window.__NEXT_DATA__ || tem(/_next\//),
    wordpress: /wordpress/i.test(gerador) || tem(/wp-content|wp-includes/),
    webflow: !!document.documentElement.getAttribute('data-wf-site'),
    framer: /framer/i.test(gerador) || tem(/framer/i),
    elementor: !!document.querySelector('[class*=elementor]'),
    pixel_meta: typeof window.fbq === 'function' || tem(/fbevents/),
    google_tag: typeof window.gtag === 'function' || tem(/googletagmanager|gtag/),
    scripts_externos: [...new Set(scripts.map((s) => { try { return new URL(s).host; } catch (e) { return ''; } }))].filter(Boolean).slice(0, 25),
  };

  // 5. Chamadas: todos os títulos em ordem, e os botões da página inteira.
  const chamadas = [...document.querySelectorAll('h1,h2,h3')].filter(vis).sort((a, b) => topo(a) - topo(b)).map((h) => h.tagName.toLowerCase() + ': ' + corta(txt(h), 160)).slice(0, 60);
  const botoes = conta([...document.querySelectorAll('a,button')].filter(vis).map((b) => corta(txt(b), 50)).filter((t) => t && t.split(' ').length <= 8)).slice(0, 25);

  return JSON.stringify({
    endereco: location.href,
    lido_em: new Date().toISOString(),
    janela: innerWidth + 'x' + innerHeight,
    altura_da_pagina_px: document.documentElement.scrollHeight,
    titulo: document.title,
    descricao: document.querySelector('meta[name=description]')?.content || '',
    idioma: document.documentElement.lang,
    secoes,
    chamadas,
    botoes,
    estilo,
    movimento,
    construcao,
  });
})();
