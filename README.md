# FIJI Sites

Repositório público do especialista em sites da FIJI: o modelo próprio de página e a skill que cria site, monta o roteiro da página e estuda páginas prontas para recriar só a estrutura.

**Público desde 30/12/2026.** Aqui fica só o que é da FIJI: o método, os scripts e o modelo. Sites de cliente, protótipos e fichas de páginas estudadas ficam no repositório particular da FIJI.

## O especialista

A skill `sites-fiji` (versão oficial no repositório `fiji-agentes`, em `skills/sites-fiji/`; cópia em `skill/sites-fiji/`, trazida por `bash scripts/trazer-skill.sh`) trabalha em três modos:

| Modo | O que faz |
|---|---|
| Criar | Site ou página do cliente no modelo fio de luz, em cinco passos, conferido por `conferir_site.py` |
| Roteiro | A sequência da página cena por cena (papel, chamada, prova, visual, movimento e ação), antes do design |
| Decupar e Recriar | Estuda uma página pronta pelo `decupar.js` no navegador, gera a ficha pelo `ficha_decupagem.py` e recria a estrutura do zero para o cliente, conferida pelo `conferir_copia.py` |

## A regra da cópia

A FIJI copia a **estrutura**: a ordem das seções, o papel de cada uma, a fórmula das chamadas, o ritmo, o estilo e a técnica do movimento e do 3D. **Texto, marca, foto, vídeo e código da referência nunca entram** no site do cliente. O `conferir_copia.py` compara texto (8 palavras seguidas), JavaScript (mesmo renomeado), CSS e imagens, e `RESULTADO: COPIADO` impede a entrega. A regra nasceu de um caso real, em 22/10/2026.

A cópia do código das páginas estudadas nunca entra neste repositório.

## Pastas

| Pasta | O quê |
|---|---|
| `modelos/fio-de-luz/` | Modelo de página única para negócio local, escrito do zero, HTML único sem biblioteca |
| `skill/sites-fiji/` | Cópia da skill, sem nomes de cliente nem de site estudado (`scripts/limpar-para-publico.py`) |
| `scripts/` | `trazer-skill.sh` (traz a skill e roda a limpeza) e `limpar-para-publico.py` (trava: não publica se sobrar nome proibido) |

## Conferências

```bash
python3 skill/sites-fiji/scripts/conferir_site.py <pasta do site>/index.html
python3 skill/sites-fiji/scripts/conferir_copia.py <pasta do site> "<pasta da referência>"
```

A última linha de cada uma traz o resultado inteiro.

## O que falta decidir

- Onde os sites ficam no ar (VPS da FIJI ou Vercel), em `skill/sites-fiji/references/proposta-e-escopo.md`.
- Vender site depende de aditivo, porque os contratos v2 excluem site (Lúcio).
- three.js só entra depois do sim do Anderson ao crivo de 03/12/2026.
