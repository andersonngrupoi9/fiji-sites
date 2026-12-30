---
name: sites-fiji
description: Especialista da FIJI em site, landing page e página de cliente, em três modos. Criar: site sobre o modelo próprio "fio de luz" (HTML único, sem framework), em cinco passos (entrevista, sistema de design antes do código, montagem com texto real, autocrítica dos 5 pontos fracos e entrega conferida por script) e proposta em três níveis. Roteiro: a sequência da página cena por cena, com papel, chamada, prova, visual, movimento e ação, antes do design. Decupar e Recriar: estuda uma página pronta (ordem das seções, fórmula das chamadas, estilo, movimento, 3D e com o que foi feita) por script no navegador e recria a estrutura do zero para o cliente, sem levar texto, marca, foto nem código, conferido pelo detector de cópia. Use sempre que o pedido envolver site, landing page, página de vendas, página de captura, página de cliente, roteiro ou estrutura de página, copiar, clonar ou se inspirar num site, "igual a esse site", efeito de rolagem, site imersivo, 3D em site, botão de WhatsApp em página, prévia de link no WhatsApp, SEO de página, pixel em site ou proposta de site, mesmo que a palavra site não apareça. Não use para loja virtual com carrinho, sistema com login ou site que o cliente vai editar sozinho.
metadata:
  version: "1.1.0"
  data: "2026-12-30"
  status: "rascunho, aguardando a decisão do Anderson sobre vender site e a primeira página real"
---

# Sites FIJI

A Claude escreve o código, o design e os ajustes técnicos. **Quem decide a promessa, aprova o texto e coloca no ar é o Anderson.** Nenhum site vai para o ar, nenhum domínio é comprado e nenhuma mensagem vai ao cliente sem o Anderson mandar.

O método vem do material "O site de 10 mil" (Alison Araújo), adaptado à FIJI. As ferramentas do material (Next.js, Framer Motion, UI/UX Pro Max e 21st.dev) **não** são usadas, pelos motivos em `ATRIBUICAO.md`. A análise completa está no vault, em `06-Pesquisas/Sites com IA, análise do material O site de 10 mil.md`.

## Os três modos

| Modo | Quando | Guia |
|---|---|---|
| **Criar** | Site ou página nova do cliente | Os cinco passos abaixo |
| **Roteiro** | "Qual a sequência", "monta a estrutura", ou antes de qualquer página longa | `references/roteiro-de-pagina.md` |
| **Decupar e Recriar** | "Copia esse site", "igual a essa página", "quero esse efeito" | `references/decupagem.md`, com `scripts/decupar.js`, `scripts/ficha_decupagem.py` e `scripts/conferir_copia.py` |

O movimento e o 3D dos três modos seguem `references/3d-e-movimento.md`.

**A regra da cópia.** A FIJI copia a estrutura (sequência, papel de cada seção, fórmula das chamadas, ritmo, estilo e técnica do movimento). Texto, marca, foto, vídeo e código da referência nunca vão para o site do cliente. Todo site feito a partir de referência passa pelo `conferir_copia.py` antes da autocrítica, e `RESULTADO: COPIADO` impede a entrega. A regra nasceu de um caso real, em 22/10/2026.

## Antes de qualquer site

1. **O cliente existe no segundo cérebro?** Buscar em `01-Clientes/` (conector segundo-cerebro-fiji, `buscar_cliente`). Se o cliente não estiver lá, dizer "não encontrei no segundo cérebro" e fazer a entrevista inteira.
2. **Serve para esta ferramenta?** Se o pedido tem carrinho e pagamento, login, área do cliente, ou o cliente quer trocar texto sozinho, parar e recomendar outro caminho (`references/proposta-e-escopo.md`, seção "Quando não serve").
3. **Está no contrato?** Os contratos v2 da FIJI põem "site e landing page" fora do escopo de todos os planos. Site para cliente da carteira precisa de aditivo ou proposta própria, redigida pelo Lúcio (skill `juridico-fiji`). A Claude avisa isso antes de começar.
4. **Só informação real.** Nenhum número, prêmio, depoimento ou fato entra no site sem fonte. Campo sem dado continua em [colchetes] e entra na lista de pendências.

## Os cinco passos

| Passo | O que a Claude faz | Saída |
|---|---|---|
| **1. Entrevista** | Faz as perguntas de `references/entrevista.md`, uma rodada só, e lê o que o vault já tem do cliente | Ficha do negócio com o fio da história |
| **2. Sistema de design** | Fecha paleta, par de fontes, escala de espaço e de tipo **antes do código**, pelo `references/sistema-de-design.md` | Bloco `:root` pronto e uma linha com o porquê de cada escolha |
| **3. Montagem** | Copia o modelo para `sites/<cliente>/`, troca as cores, preenche o texto real e tira as seções que não servem | `sites/<cliente>/index.html` |
| **4. Autocrítica** | Abre no navegador do app em 375 px e em 1280 px, aponta os 5 pontos mais fracos sem bajulação e corrige os 5 | Lista dos 5 pontos com o que mudou |
| **5. Entrega** | Cumpre `references/lista-de-entrega.md` e roda a conferência até sair "PRONTO PARA ENTREGAR" | Site conferido e lista de pendências para o Anderson |

Os pedidos prontos de cada passo, no texto que funciona, estão em `references/pedidos.md`.

### Passo 3 em detalhe

```bash
mkdir -p sites/<cliente> && cp sites/modelo-fio-de-luz/index.html sites/modelo-fio-de-luz/favicon.svg sites/modelo-fio-de-luz/privacidade.html sites/<cliente>/
```

- `<cliente>` é o nome curto, minúsculo e sem acento (ex.: `clinica-boa-vista`).
- O fio da história (topo até o botão do WhatsApp) é a pergunta do Marketing de Escolha: **por que alguém escolhe este cliente e não outro?** O título da abertura, os três passos e os números saem dessa resposta.
- Seção sem conteúdo real sai inteira. Página menor e verdadeira vence página cheia e inventada.
- Foto vai como `<img>` com `alt`, `width` e `height`, em WebP, dentro de `.foto`. A foto do topo leva `fetchpriority="high"`, as outras `loading="lazy"`. Foto do Nordeste e de Pernambuco, real, de preferência do próprio cliente.
- O modelo não usa biblioteca de animação: o movimento é CSS e um script curto. Não trocar por framework.
- Seção que sai leva junto o marco dela no trilho (`.trilho`) e o link no menu.

### Passo 5, a conferência

```bash
python3 skills/sites-fiji/scripts/conferir_site.py sites/<cliente>/index.html
```

O script não usa IA nem internet. Ele confere idioma, celular, título e descrição do Google, prévia do WhatsApp, ícone da aba, alt das imagens, WhatsApp com mensagem pronta, campos esquecidos em [colchetes], movimento reduzido, contraste das cores do `:root`, pixel só depois do aceite e peso. A última linha traz o resultado inteiro. Erro (❌) impede a entrega. Aviso (⚠️) vai para a lista do Anderson.

O que o script não confere, a Claude confere olhando: texto sem erro de português, promessa da primeira dobra clara em 5 segundos, botão do WhatsApp abrindo no celular, menu do celular abrindo e fechando, e página sem rolagem para o lado em 375 px.

## Rastreio (só no nível "site com operação")

Detalhes em `references/rastreio.md`. O resumo:

- O **FIJI Track não rastreia clique de site.** Ele só lê conversa que chega de anúncio de clique para WhatsApp (CTWA). Conversa vinda do site é ignorada por ele.
- No site, o rastreio é o **pixel da Meta**: preencher `data-pixel` no `<body>` com o número do pixel do cliente. O modelo só carrega o pixel depois que a pessoa aceita os cookies e manda o evento `Contact` no clique do WhatsApp.
- Com pixel, a página `privacidade.html` precisa estar preenchida e revisada pelo Lúcio.
- O número do pixel não é segredo, mas token de API é. A Claude nunca grava token, chave ou senha em site, repositório ou vault.

## Publicar

A hospedagem ainda não foi decidida pelo Anderson. As duas opções estão em `references/proposta-e-escopo.md`, seção "Onde o site fica". Até a decisão, a Claude entrega a pasta `sites/<cliente>/` conferida e não publica nada. Quando a VPS for escolhida, a publicação segue a skill `publicar-na-vps`: bloco idempotente para o Anderson colar como root, com teste e palavra de confirmação no fim.

## Proposta

A proposta tem três níveis (página única, institucional e site com operação), descritos em `references/proposta-e-escopo.md`. **Os valores não ficam nesta skill nem no vault** (regra 9 do repositório). O Anderson define o preço de cada proposta.

## Resumo para o Anderson

Depois de cada site, entregar no máximo 150 palavras, com acento e rótulos em negrito:

- **Site:** cliente, pasta e nível.
- **Conferência:** a última linha do script.
- **Os 5 pontos corrigidos:** uma linha cada.
- **Falta do cliente:** fotos, números, depoimentos e dados que ficaram em [colchetes].
- **O que fazer:** uma linha.
