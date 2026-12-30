#!/usr/bin/env python3
"""Deixa a cópia da skill e o modelo prontos para o repositório público, sem IA.

Tira nome de cliente da FIJI e de site de referência, que só valem dentro da
FIJI. A versão oficial e completa continua no repositório particular
fiji-agentes. Termina com erro se sobrar algum nome proibido em qualquer
arquivo do repositório.
"""
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PROIBIDOS = r"gymbox|fabiano|caruaru|infopoint|alavancax|levi ?lab|levilab|massagardi"

TROCAS = [
    # skill
    (r"A regra nasceu do caso InfoPoint, de 22/10/2026\.", "A regra nasceu de um caso real, em 22/10/2026."),
    (r"Nasceu do caso InfoPoint \(22/10/2026\): o modelo fio de luz tinha o JavaScript da\nreferência traduzido linha por linha\.",
     "Nasceu de um caso real (22/10/2026): a primeira versão de um modelo saiu\nparecida demais com o site estudado."),
    (r"E a lição de 22/10/2026: o primeiro modelo fio de luz tinha o JavaScript da InfoPoint traduzido linha por linha e precisou ser reescrito\.",
     "E a lição de 22/10/2026: a primeira versão de um modelo saiu parecida demais com o site estudado e precisou ser reescrita."),
    (r" ou, em página de experiência, num arquivo novo escrito do zero como o protótipo da Gymbox \(`sites/gymbox-prototipo/`\)",
     " ou, em página de experiência, num arquivo novo escrito do zero"),
    (r"\(no protótipo da Gymbox, a classe `\.parado`\)", "(por exemplo, com a classe `.parado`)"),
    (r"Em uso no protótipo da Gymbox", "Em uso nas páginas de experiência"),
    (r" \(estrutura vista na Levi Lab, 10/11/2026\)", ""),
    (r" \(estrutura vista na AlavancaX, 10/11/2026\)", ""),
    (r"\(marca de alto padrão, como o conceito da Gymbox de 22/10/2026\)", "(marca de alto padrão)"),
    (r"(?m)^Referências já estudadas em .*\n", ""),
    (r"pela FIJI,\n\s+sem consultar aquele código\.", "pela FIJI."),
]

# Bloco do ATRIBUICAO.md que conta o caso com o nome do site.
BLOCO_ATRIBUICAO = (
    "## De onde vem o modelo de página\n\n"
    "A primeira versão do modelo (`sites/modelo-fio-de-luz/`), de 21/10/2026, saiu parecida demais com o site "
    "estudado na época, no movimento e na ordem das seções. Em 22/10/2026 a FIJI reescreveu o modelo do zero, "
    "sem abrir o código da referência, e daí nasceram a regra da cópia e o `scripts/conferir_copia.py`.\n\n"
    "Na versão atual, o fio de luz é um trilho fixo na lateral que enche com a rolagem em CSS (`animation-timeline`), "
    "com um script curto de reserva, e marca a seção da tela com `IntersectionObserver`. As seções são abertura, "
    "como funciona, resultados, depoimentos, planos, dúvidas e contato.\n\n"
)


def limpar(caminho):
    s = open(caminho, encoding="utf-8").read()
    novo = s
    for de, para in TROCAS:
        novo = re.sub(de, para, novo)
    if caminho.endswith("ATRIBUICAO.md"):
        novo = re.sub(r"## De onde vem o modelo de página\n.*?(?=## O que ficou de fora)", BLOCO_ATRIBUICAO, novo, flags=re.S)
    if caminho.endswith(".html"):
        # comentário de histórico no topo do modelo
        novo = re.sub(r"(?m)^ *Histórico: .*InfoPoint.*\n(?:^ {5}\S.*\n)*?", "", novo)
    if novo != s:
        open(caminho, "w", encoding="utf-8").write(novo)
        return True
    return False


def main():
    mudou = []
    for pasta in ("skill", "modelos"):
        for raiz, _, nomes in os.walk(os.path.join(RAIZ, pasta)):
            for n in nomes:
                if n.endswith((".md", ".py", ".js", ".html", ".svg")):
                    c = os.path.join(raiz, n)
                    if limpar(c):
                        mudou.append(os.path.relpath(c, RAIZ))
    sobra = []
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p != ".git"]
        for n in nomes:
            c = os.path.join(raiz, n)
            if n == os.path.basename(__file__):
                continue
            try:
                for i, linha in enumerate(open(c, encoding="utf-8", errors="ignore"), 1):
                    if re.search(PROIBIDOS, linha, re.I):
                        sobra.append(f"{os.path.relpath(c, RAIZ)}:{i}: {linha.strip()[:120]}")
            except OSError:
                pass
    for m in mudou:
        print("limpo:", m)
    if sobra:
        print("\n".join(sobra))
        print(f"RESULTADO: NOME PROIBIDO EM {len(sobra)} LINHA(S), não publicar")
        sys.exit(1)
    print("RESULTADO: PRONTO PARA O PÚBLICO, nenhum nome de cliente nem de referência")


if __name__ == "__main__":
    main()
