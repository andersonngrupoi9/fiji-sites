#!/usr/bin/env python3
"""Confere se um site da FIJI copiou texto, código ou imagem de uma referência. Sem IA e sem internet.

Uso:
    python3 skills/sites-fiji/scripts/conferir_copia.py <site.html ou pasta do site> <referência.html ou pasta da referência>

Nasceu de um caso real (22/10/2026): a primeira versão de um modelo saiu
parecida demais com o site estudado. Estrutura se estuda; texto, código e
imagem não se levam.

O que confere:
  1. Texto: trecho de 8 palavras seguidas igual ao da referência.
  2. Código: no JavaScript, sequência de 24 pedaços igual (nomes locais trocados
     por "n", porque renomear variável não esconde a cópia: os números, as
     propriedades e a ordem continuam); no CSS, 6 declarações seguidas iguais.
  3. Imagem: arquivo com o mesmo conteúdo nas duas pastas.

A última linha traz o resultado inteiro. Código de saída 1 quando há cópia.
"""
import hashlib
import html
import os
import re
import sys
from html.parser import HTMLParser

N_TEXTO = 8
N_CODIGO = 12
EXT_CODIGO = (".js", ".mjs", ".css")
EXT_IMAGEM = (".png", ".jpg", ".jpeg", ".webp", ".avif", ".gif", ".svg", ".mp4", ".webm")
# Trechos comuns a qualquer site, que não contam como cópia.
COMUNS = [
    "prefers-reduced-motion", "box-sizing:border-box", "-webkit-font-smoothing",
]
IGNORAR_PASTAS = {"node_modules", ".git", "vendor", "_next/static/chunks/framework", "wp-includes"}


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.texto, self.js, self.css, self._em = [], [], [], None

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            tipo = dict(attrs).get("type", "")
            self._em = None if "json" in tipo else tag
        elif tag in ("br", "p", "div", "li", "h1", "h2", "h3", "h4", "section", "a", "button"):
            self.texto.append("\n")
        a = dict(attrs)
        for k in ("alt", "title", "placeholder", "aria-label", "content"):
            if a.get(k) and k != "content":
                self.texto.append("\n" + a[k] + "\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._em = None

    def handle_data(self, data):
        if self._em == "script":
            self.js.append(data)
        elif self._em == "style":
            self.css.append(data)
        else:
            self.texto.append(data)


def arquivos(caminho):
    if os.path.isfile(caminho):
        return [caminho]
    lista = []
    for raiz, pastas, nomes in os.walk(caminho):
        pastas[:] = [p for p in pastas if p not in IGNORAR_PASTAS and not p.startswith(".")]
        for n in nomes:
            lista.append(os.path.join(raiz, n))
    return lista


def ler(caminho):
    texto, js, css, imagens = [], [], [], {}
    for arq in arquivos(caminho):
        low = arq.lower()
        try:
            if low.endswith((".html", ".htm")):
                p = Leitor()
                p.feed(open(arq, encoding="utf-8", errors="ignore").read())
                texto.append("".join(p.texto))
                js.append("\n".join(p.js))
                css.append("\n".join(p.css))
            elif low.endswith((".js", ".mjs")) and os.path.getsize(arq) < 3_000_000:
                js.append(open(arq, encoding="utf-8", errors="ignore").read())
            elif low.endswith(".css") and os.path.getsize(arq) < 3_000_000:
                css.append(open(arq, encoding="utf-8", errors="ignore").read())
            elif low.endswith(EXT_IMAGEM):
                imagens[hashlib.sha256(open(arq, "rb").read()).hexdigest()] = arq
        except OSError:
            continue
    return "\n".join(texto), "\n".join(js), "\n".join(css), imagens


def palavras(t):
    t = html.unescape(t).lower()
    return re.findall(r"[a-zà-ú0-9]+", t)


def janelas(seq, n):
    return {tuple(seq[i:i + n]) for i in range(len(seq) - n + 1)}


PALAVRAS_JS = {"function", "return", "const", "let", "var", "if", "else", "for", "while", "new", "this",
               "true", "false", "null", "of", "in", "typeof", "break", "continue", "do", "switch", "case"}


def pedacos_js(c):
    """Nomes locais viram "n", para renomear variável não esconder a cópia.
    Propriedades depois do ponto, números e palavras da linguagem ficam."""
    c = re.sub(r"/\*.*?\*/", " ", c, flags=re.S)
    c = re.sub(r"(?m)(^|[^:])//[^\n]*", r"\1 ", c)
    toks = re.findall(r"[A-Za-z_$][\w$]*|\d+\.?\d*|'[^'\n]*'|\"[^\"\n]*\"|`[^`]*`|[{}()\[\];,.=+\-*/<>!?:&|%]", c)
    out, anterior = [], ""
    for t in toks:
        if re.match(r"[A-Za-z_$]", t) and t not in PALAVRAS_JS and anterior != ".":
            out.append("n")
        else:
            out.append(t)
        anterior = t
    return out


def pedacos_css(c):
    """Cada declaração vira um pedaço (propriedade:valor sem espaço). Nomes de classe saem."""
    c = re.sub(r"/\*.*?\*/", " ", c, flags=re.S).lower()
    decl = []
    for bloco in re.findall(r"\{([^{}]*)\}", c):
        for d in bloco.split(";"):
            d = re.sub(r"\s+", "", d)
            if ":" in d and not any(x in d for x in COMUNS):
                decl.append(d)
    return decl


def trechos_iguais(seq_site, comuns_set, n, juntar=" "):
    """Junta as janelas iguais seguidas em trechos legíveis."""
    trechos, atual = [], None
    for i in range(len(seq_site) - n + 1):
        if tuple(seq_site[i:i + n]) in comuns_set:
            if atual and i <= atual[1]:
                atual[1] = i + n
            else:
                if atual:
                    trechos.append(atual)
                atual = [i, i + n]
    if atual:
        trechos.append(atual)
    return [(juntar.join(seq_site[a:b]), b - a) for a, b in trechos]


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    site, ref = sys.argv[1], sys.argv[2]
    t_site, js_site, css_site, i_site = ler(site)
    t_ref, js_ref, css_ref, i_ref = ler(ref)

    erros = 0
    # 1. Texto
    ps, pr = palavras(t_site), palavras(t_ref)
    iguais = janelas(ps, N_TEXTO) & janelas(pr, N_TEXTO)
    tt = trechos_iguais(ps, iguais, N_TEXTO)
    if tt:
        erros += len(tt)
        print(f"❌ Texto igual ao da referência: {len(tt)} trecho(s)")
        for t, _ in tt[:8]:
            print(f"   • \"{t[:140]}\"")
    else:
        print(f"✅ Texto: nenhum trecho de {N_TEXTO} palavras igual")

    # 2. Código: JavaScript em sequências de N_CODIGO*2 pedaços, CSS em sequências de 6 declarações.
    for nome, ks, kr, n, minimo in (
        ("JavaScript", pedacos_js(js_site), pedacos_js(js_ref), N_CODIGO * 2, 80),
        ("CSS", pedacos_css(css_site), pedacos_css(css_ref), 6, 30),
    ):
        ig = janelas(ks, n) & janelas(kr, n)
        tc = trechos_iguais(ks, ig, n, juntar=" " if nome == "JavaScript" else "; ")
        total_c = sum(x for _, x in tc)
        pct = (100 * total_c / len(ks)) if ks else 0
        if tc and (total_c >= minimo or pct >= 10):
            erros += 1
            print(f"❌ {nome} igual ao da referência: {len(tc)} trecho(s), {pct:.0f}% do {nome} do site")
            for t, x in sorted(tc, key=lambda y: -y[1])[:4]:
                print(f"   • ({x} pedaços) {t[:160]}")
        elif tc:
            print(f"⚠️ {nome}: {len(tc)} trecho(s) curto(s) igual(is), {pct:.1f}% do {nome}. Conferir se é padrão comum (base de CSS, receita da documentação da biblioteca)")
        else:
            print(f"✅ {nome}: nenhuma sequência igual")

    # 3. Imagem
    mesmas = [i_site[h] for h in i_site if h in i_ref]
    if mesmas:
        erros += len(mesmas)
        print(f"❌ Imagem igual à da referência: {len(mesmas)}")
        for m in mesmas[:8]:
            print(f"   • {m}")
    else:
        print("✅ Imagem: nenhum arquivo igual")

    if erros:
        print(f"RESULTADO: COPIADO, {erros} problema(s). Reescrever do zero o que foi apontado antes de qualquer entrega.")
        sys.exit(1)
    print("RESULTADO: SEM CÓPIA da referência em texto, código e imagem.")


if __name__ == "__main__":
    main()
