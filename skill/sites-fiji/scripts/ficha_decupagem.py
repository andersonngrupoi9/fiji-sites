#!/usr/bin/env python3
"""Transforma o JSON do decupar.js na ficha de decupagem em Markdown, sem IA.

Uso:
    python3 skills/sites-fiji/scripts/ficha_decupagem.py decupagem.json [decupagem-celular.json] > ficha.md

A ficha sai com o papel de cada seção sugerido por palavras-chave e marcado
"(conferir)". Quem decupa olha a página e corrige o papel, a fórmula de cada
chamada e o porquê. O texto da referência aparece só como amostra curta de
estudo e nunca vai para o site do cliente.
"""
import json
import re
import sys

PAPEIS = [
    ("oferta e preço", r"r\$|pre[çc]o|planos?\b(?! de)|investimento|parcel|/m[eê]s|garanta a sua|comprar|checkout"),
    ("o que vem dentro", r"o que vem|o que voc[eê] recebe|inclu[ií]|ferramentas|m[óo]dulos|benef[ií]cios|o que tem"),
    ("prova", r"depoimento|quem j[áa]|avalia[çc]|resultados?\b|\+\s?\d|anos de|estrelas|cases?\b"),
    ("garantia e segurança", r"garantia|seguran[çc]a|sem risco|voc[eê] decide|privacidade"),
    ("dúvidas e objeções", r"d[úu]vidas|perguntas|faq|e se\b|funciona para"),
    ("como funciona", r"como funciona|passo|etapa|antes de come[çc]ar|voc[eê] precisa|requisitos|m[ée]todo|do .* ao"),
    ("problema", r"cansad|problema|dif[ií]cil|perde|sem tempo|chega de"),
    ("captura", r"e-?mail|cadastr|lista de espera|receba|inscreva"),
    ("conteúdo extra", r"entender|saiba mais|leia|artigos?|a fundo"),
    ("chamada final", r"agende|fale com|whatsapp|comece|vamos|entre em contato|visita|siga|instagram"),
]


def papel(secao, i, total):
    if i == 0:
        return "abertura (promessa e primeira imagem)"
    titulos = " ".join(secao.get("titulos", [])).lower()
    frase = (secao.get("primeira_frase", "") or "").lower()
    if i == total - 1 and re.search(dict(PAPEIS)["chamada final"], titulos + " " + frase):
        return "chamada final"
    for alvo in (titulos, frase[:120]):
        for nome, padrao in PAPEIS:
            if alvo and re.search(padrao, alvo):
                return nome
    if re.match(r"\s*\d+\s", frase):
        return "como funciona"
    if secao.get("formulario"):
        return "captura"
    if i == total - 1:
        return "rodapé ou chamada final"
    if secao.get("imagens", 0) >= 4:
        return "galeria ou vitrine"
    return "a definir"


def movimento_da_secao(s):
    partes = []
    if s.get("fixo_ou_preso"):
        partes.append("cena presa na rolagem")
    if s.get("canvas"):
        partes.append(f"{s['canvas']} canvas")
    if s.get("videos"):
        partes.append(f"{s['videos']} vídeo")
    return ", ".join(partes) or "conferir olhando"


def amostra(t, n=90):
    t = (t or "").replace("|", "/")
    return t if len(t) <= n else t[:n] + "…"


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    cel = json.load(open(sys.argv[2], encoding="utf-8")) if len(sys.argv) > 2 else None
    secoes = d.get("secoes", [])
    mov = d.get("movimento", {})
    con = d.get("construcao", {})
    est = d.get("estilo", {})
    out = []
    w = out.append
    w(f"# Decupagem: {d.get('titulo') or d.get('endereco')}\n")
    w(f"- **Endereço:** {d.get('endereco')}")
    w(f"- **Lido em:** {d.get('lido_em', '')[:10]}, janela {d.get('janela')}, página com {d.get('altura_da_pagina_px')} px de altura")
    if cel:
        w(f"- **Celular:** janela {cel.get('janela')}, página com {cel.get('altura_da_pagina_px')} px, {len(cel.get('secoes', []))} seções")
    w("- **Aviso:** texto, marca, foto e código são do dono do site. Esta ficha guarda só a estrutura para estudo. O site do cliente é escrito do zero.\n")

    w("## 1. Sequência da página\n")
    w("| # | Papel (conferir) | Altura | Palavras | Título da seção (amostra) | Botão | Movimento |")
    w("|---|---|---|---|---|---|---|")
    for i, s in enumerate(secoes):
        tit = amostra(s["titulos"][0] if s.get("titulos") else s.get("primeira_frase", ""), 70)
        bot = amostra(s["botoes"][0]["texto"], 30) if s.get("botoes") else ""
        w(f"| {i+1} | {papel(s, i, len(secoes))} | {s.get('altura_px')} | {s.get('palavras')} | {tit} | {bot} | {movimento_da_secao(s)} |")
    w("")
    w("**Ritmo:** " + " → ".join(papel(s, i, len(secoes)).split(" (")[0] for i, s in enumerate(secoes)))
    w("")

    w("## 2. Chamadas, como fórmula\n")
    w("Cada título vira a fórmula por trás dele. A fórmula é o que se leva. As palavras ficam.\n")
    w("| Título (amostra de estudo) | Fórmula (preencher) |")
    w("|---|---|")
    for c in d.get("chamadas", [])[:20]:
        w(f"| {amostra(c, 100)} | [ex.: resultado + prazo + sem a dor] |")
    w("")
    if d.get("botoes"):
        w("**Botões mais repetidos:** " + "; ".join(f"{amostra(b, 40)} ({n}x)" for b, n in d["botoes"][:8]))
        w("")

    w("## 3. Estilo\n")
    for rot, chave in (("Título principal", "fonte_h1"), ("Título de seção", "fonte_h2"), ("Texto", "fonte_texto"), ("Botão", "fonte_botao")):
        f = est.get(chave)
        if f:
            w(f"- **{rot}:** {f['familia'].split(',')[0]}, peso {f['peso']}, {f['tamanho']}, entrelinha {f['entrelinha']}, espaçamento {f['espacamento']}, caixa {f['caixa']}")
    if est.get("cores_fundo"):
        w("- **Fundos mais usados:** " + ", ".join(c for c, _ in est["cores_fundo"][:5]))
    if est.get("cores_texto"):
        w("- **Cores de texto:** " + ", ".join(c for c, _ in est["cores_texto"][:4]))
    if est.get("largura_maxima"):
        w("- **Largura máxima:** " + ", ".join(v for v, _ in est["largura_maxima"]))
    if est.get("raio_dos_cantos"):
        w("- **Cantos:** " + ", ".join(v for v, _ in est["raio_dos_cantos"]))
    w("- **Sensação em 3 palavras:** [preencher olhando]\n")

    w("## 4. Movimento e 3D\n")
    sim = [n for n, v in mov.items() if v is True]
    w("- **Bibliotecas e recursos achados:** " + (", ".join(sim) if sim else "nenhuma biblioteca de movimento achada"))
    if mov.get("canvas"):
        w("- **Canvas:** " + "; ".join(f"{c['largura']}x{c['altura']} {c['tipo']}" for c in mov["canvas"]))
    ac = mov.get("animacoes_css", {})
    if ac.get("keyframes"):
        w("- **Animações em CSS:** " + ", ".join(ac["keyframes"][:12]))
    if ac.get("rolagem_em_css"):
        w("- **Rolagem ligada à animação em CSS** (animation-timeline)")
    w("- **Efeitos vistos (preencher com a tabela de `references/3d-e-movimento.md`):** [efeito, o que dispara (rolagem, clique, passar o mouse, tempo), como a FIJI refaz]\n")

    w("## 5. Construção e rastreio\n")
    feito = [n for n in ("next_js", "wordpress", "webflow", "framer", "elementor") if con.get(n)]
    w("- **Feito em:** " + (", ".join(feito) if feito else "HTML próprio ou não identificado") + (f" (gerador: {con['gerador']})" if con.get("gerador") else ""))
    w(f"- **Pixel da Meta:** {'sim' if con.get('pixel_meta') else 'não achado'}; **Google:** {'sim' if con.get('google_tag') else 'não achado'}")
    if con.get("scripts_externos"):
        w("- **Serviços carregados:** " + ", ".join(con["scripts_externos"][:12]))
    w("")

    w("## 6. Por que funciona (preencher)\n")
    w("1. [o que segura nos primeiros 5 segundos]")
    w("2. [onde a prova aparece em relação ao preço ou ao botão]")
    w("3. [qual objeção a página derruba antes de pedir a ação]\n")

    w("## 7. Para o cliente (preencher no modo Recriar)\n")
    w("| Seção da referência | Papel | O que entra do cliente | Fonte do dado no segundo cérebro |")
    w("|---|---|---|---|")
    for i, s in enumerate(secoes):
        w(f"| {i+1} | {papel(s, i, len(secoes)).split(' (')[0]} | [conteúdo real do cliente ou sai] | [nota] |")
    print("\n".join(out))


if __name__ == "__main__":
    main()
