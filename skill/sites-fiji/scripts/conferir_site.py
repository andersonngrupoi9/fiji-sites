#!/usr/bin/env python3
"""Conferência de entrega de um site da FIJI, sem IA e sem internet.

Uso:
  python3 conferir_site.py caminho/index.html            # site de cliente, pronto para entregar
  python3 conferir_site.py caminho/index.html --modelo   # modelo com [colchetes], aceita os campos em aberto

A última linha sempre traz o resultado inteiro, para o Anderson colar só ela.
"""
import html.parser
import os
import re
import sys

OK, AVISO, ERRO = "✅", "⚠️ ", "❌"


class Leitor(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []          # (tag, attrs dict)
        self.texto = []         # texto visível
        self.estilo = []        # conteúdo de <style>
        self.scripts = []       # conteúdo de <script> inline
        self._em = None
        self.titulo = ""

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        self.tags.append((tag, a))
        if tag in ("style", "script", "title"):
            self._em = tag

    def handle_endtag(self, tag):
        if tag == self._em:
            self._em = None

    def handle_data(self, data):
        if self._em == "style":
            self.estilo.append(data)
        elif self._em == "script":
            self.scripts.append(data)
        elif self._em == "title":
            self.titulo += data
        else:
            self.texto.append(data)


def luminancia(hexa):
    hexa = hexa.lstrip("#")
    if len(hexa) == 3:
        hexa = "".join(c * 2 for c in hexa)
    canais = []
    for i in (0, 2, 4):
        c = int(hexa[i:i + 2], 16) / 255
        canais.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * canais[0] + 0.7152 * canais[1] + 0.0722 * canais[2]


def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# Pares de cor do modelo fio de luz: (texto, fundo, mínimo, onde aparece).
# 4,5 é o mínimo para texto normal e 3 para texto grande (WCAG AA).
PARES = [
    ("--tinta", "--fundo", 4.5, "texto principal"),
    ("--tinta-2", "--fundo", 4.5, "texto de apoio"),
    ("--tinta-2", "--branco", 4.5, "texto de apoio nos cartões"),
    ("--marca-forte", "--fundo", 4.5, "selo pequeno acima dos títulos"),
    ("--tinta", "--marca", 4.5, "texto do botão principal"),
    ("--branco", "--escuro", 4.5, "texto nas seções escuras"),
]


def conferir(caminho, modelo=False):
    bruto = open(caminho, encoding="utf-8").read()
    L = Leitor()
    L.feed(bruto)
    css = "\n".join(L.estilo)
    js = "\n".join(L.scripts)
    visivel = " ".join(L.texto)
    metas = {}
    for tag, a in L.tags:
        if tag == "meta":
            chave = a.get("property") or a.get("name")
            if chave:
                metas[chave.lower()] = a.get("content", "")
    links = [a for t, a in L.tags if t == "link"]
    linhas = []

    def marca(simbolo, texto):
        linhas.append((simbolo, texto))

    def aberto(v):
        return bool(re.search(r"\[[^\]]+\]", v or ""))

    # 1. Base
    html_tag = next((a for t, a in L.tags if t == "html"), {})
    marca(OK if html_tag.get("lang", "").lower().startswith("pt") else ERRO, "Idioma da página em português (lang=\"pt-BR\")")
    marca(OK if "viewport" in metas else ERRO, "Página ajustada ao celular (meta viewport)")

    # 2. Google
    t = L.titulo.strip()
    if not t:
        marca(ERRO, "Título para o Google (falta a tag title)")
    elif aberto(t) and not modelo:
        marca(ERRO, "Título para o Google ainda tem campo em [colchetes]")
    elif not modelo and not 20 <= len(t) <= 65:
        marca(AVISO, f"Título para o Google com {len(t)} letras (o ideal é de 20 a 65)")
    else:
        marca(OK, "Título para o Google")
    d = metas.get("description", "")
    if not d:
        marca(ERRO, "Descrição para o Google (falta a meta description)")
    elif aberto(d) and not modelo:
        marca(ERRO, "Descrição para o Google ainda tem campo em [colchetes]")
    elif not modelo and not 70 <= len(d) <= 160:
        marca(AVISO, f"Descrição para o Google com {len(d)} letras (o ideal é de 70 a 160)")
    else:
        marca(OK, "Descrição para o Google")

    # 3. Prévia no WhatsApp e ícone da aba
    faltam = [k for k in ("og:title", "og:description", "og:image", "og:type") if not metas.get(k)]
    imagem = metas.get("og:image", "")
    if faltam:
        marca(ERRO, "Prévia no WhatsApp: falta " + ", ".join(faltam))
    elif not modelo and not imagem.startswith("https://"):
        marca(ERRO, "Prévia no WhatsApp: a imagem (og:image) precisa de endereço completo com https://")
    else:
        marca(OK, "Prévia no WhatsApp (og:title, og:description, og:image e og:type)")
    icone = any("icon" in a.get("rel", "").lower() for a in links)
    marca(OK if icone else ERRO, "Ícone da aba (favicon)")

    # 4. Imagens com texto alternativo
    imgs = [a for t, a in L.tags if t == "img"]
    sem_alt = [a.get("src", "?") for a in imgs if "alt" not in a]
    alt_vazio = [a.get("src", "?") for a in imgs if "alt" in a and not a["alt"].strip()
                 and a.get("role") != "presentation" and a.get("aria-hidden") != "true"]
    sem_medida = [a.get("src", "?") for a in imgs if not (a.get("width") and a.get("height"))]
    if sem_alt:
        marca(ERRO, f"Imagens sem texto alternativo (alt): {len(sem_alt)}, por exemplo {sem_alt[0]}")
    elif alt_vazio:
        marca(AVISO, f"Imagens com alt vazio: {len(alt_vazio)}. Alt vazio só para enfeite, com aria-hidden=\"true\"")
    else:
        marca(OK, f"Texto alternativo em todas as imagens ({len(imgs)} imagens)")
    if sem_medida:
        marca(AVISO, f"Imagens sem width e height: {len(sem_medida)}. A página pula enquanto carrega")
    fundo_css = re.findall(r"background(?:-image)?\s*:[^;]*url\(", css + " ".join(a.get("style", "") for _, a in L.tags))
    if fundo_css and not modelo:
        marca(AVISO, f"Fotos colocadas como fundo no CSS: {len(fundo_css)}. Foto com conteúdo vai como <img> com alt")

    # 5. WhatsApp
    zaps = [a.get("href", "") for t, a in L.tags if t == "a" and re.search(r"wa\.me|api\.whatsapp\.com", a.get("href", ""))]
    if not zaps:
        marca(ERRO, "Botão de WhatsApp (nenhum link wa.me na página)")
    else:
        sem_texto = [z for z in zaps if "text=" not in z]
        numero_ruim = [z for z in zaps if not modelo and not re.search(r"wa\.me/55\d{10,11}(\?|$)|phone=55\d{10,11}", z)]
        if sem_texto:
            marca(ERRO, f"WhatsApp sem mensagem pronta (?text=): {len(sem_texto)} de {len(zaps)} links")
        elif numero_ruim:
            marca(ERRO, f"WhatsApp com número fora do padrão 55 + DDD + número: {numero_ruim[0]}")
        else:
            marca(OK, f"WhatsApp com número e mensagem pronta ({len(zaps)} links)")

    # 6. Campos em aberto
    restos = re.findall(r"\[[^\]\n]{1,60}\]", visivel)
    for tag, a in L.tags:
        for k, v in a.items():
            if k in ("href", "content", "alt", "title", "aria-label", "src", "data-pixel") and aberto(v):
                restos.append(f"{k}={v}")
    if restos and not modelo:
        marca(ERRO, f"Campos ainda em [colchetes]: {len(restos)}, por exemplo {restos[0]}")
    elif restos:
        marca(OK, f"Modelo com {len(restos)} campos em [colchetes] para preencher")
    else:
        marca(OK, "Nenhum campo em [colchetes] esquecido")

    # 7. Movimento reduzido
    anima = bool(re.search(r"@keyframes|transition|gsap|animate\(", css + js))
    reduz = "prefers-reduced-motion" in (css + js)
    if anima and not reduz:
        marca(ERRO, "Animação sem respeitar quem desliga movimento (prefers-reduced-motion)")
    else:
        marca(OK, "Respeita quem desliga movimento no celular (prefers-reduced-motion)")

    # 8. Contraste das cores do :root
    raiz = re.search(r":root\s*\{([^}]*)\}", css)
    cores = dict(re.findall(r"(--[\w-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\b", raiz.group(1))) if raiz else {}
    conferidos = 0
    for texto, fundo, minimo, onde in PARES:
        if texto in cores and fundo in cores:
            conferidos += 1
            r = contraste(cores[texto], cores[fundo])
            if r < minimo:
                marca(ERRO, f"Contraste baixo no {onde}: {texto} sobre {fundo} dá {r:.1f}, o mínimo é {minimo}")
    if conferidos and not any(s == ERRO and "Contraste" in x for s, x in linhas):
        marca(OK, f"Contraste das cores ({conferidos} pares conferidos)")
    elif not conferidos:
        marca(AVISO, "Contraste não conferido: as cores não estão nas variáveis do :root do modelo")

    # 9. Rastreio e LGPD
    pixel = re.search(r"fbq\(|connect\.facebook\.net|gtag\(|googletagmanager", bruto)
    pixel_por_aceite = bool(re.search(r"data-pixel", bruto)) and "aceite" in js.lower()
    if pixel and not pixel_por_aceite and not re.search(r"cookie|aceit", visivel, re.I):
        marca(ERRO, "Rastreio carregado sem aviso de cookies. Pela LGPD, o pixel só entra depois do aceite")
    else:
        pid = next((a.get("data-pixel", "") for t, a in L.tags if t == "body"), "")
        marca(OK, "Rastreio: " + ("pixel ligado, só depois do aceite" if pid and not aberto(pid) else "sem pixel (nível 1 e 2) ou aguardando o número do pixel"))

    # 10. Peso
    pasta = os.path.dirname(os.path.abspath(caminho))
    pesadas = []
    for tag, a in L.tags:
        src = a.get("src", "") if tag in ("img", "source") else ""
        if src and not re.match(r"https?:|data:", src):
            arq = os.path.join(pasta, src)
            if os.path.isfile(arq) and os.path.getsize(arq) > 300_000:
                pesadas.append(f"{src} ({os.path.getsize(arq) // 1000} KB)")
    if pesadas:
        marca(AVISO, f"Imagens acima de 300 KB: {', '.join(pesadas[:3])}. Converter para WebP")
    kb = len(bruto.encode()) // 1000
    marca(OK if kb < 200 else AVISO, f"Peso do HTML: {kb} KB")

    return linhas


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    modelo = "--modelo" in sys.argv
    if not args or not os.path.isfile(args[0]):
        print("Uso: python3 conferir_site.py caminho/index.html [--modelo]")
        print("RESULTADO: ARQUIVO NÃO ENCONTRADO")
        sys.exit(2)
    linhas = conferir(args[0], modelo)
    for s, t in linhas:
        print(f"{s} {t}")
    erros = [t for s, t in linhas if s == ERRO]
    avisos = [t for s, t in linhas if s == AVISO]
    if erros:
        print(f"RESULTADO: NÃO ENTREGAR, {len(erros)} erro(s) e {len(avisos)} aviso(s). Primeiro: {erros[0]}")
        sys.exit(1)
    rotulo = "MODELO OK" if modelo else "PRONTO PARA ENTREGAR"
    print(f"RESULTADO: {rotulo}" + (f", com {len(avisos)} aviso(s): {avisos[0]}" if avisos else ", sem avisos"))


if __name__ == "__main__":
    main()
