# Rastreio no site

## O que o FIJI Track faz e o que não faz

O FIJI Track (`rastreio.grupofiji.com.br`) lê as conversas que chegam no WhatsApp vindas de **anúncio de clique para WhatsApp** (CTWA). Ele usa o código do clique (`ctwa_clid`) que vem na primeira mensagem e manda o evento de conversa à Meta. Conversa sem esse código é ignorada (`ignored_no_ctwa`). Fonte: `docs/rastreamento-whatsapp/guia-rastrackdash.md`.

Quem chega pelo site e clica no botão do WhatsApp **não traz `ctwa_clid`**. Por isso o FIJI Track não mede o site. O site é medido pelo pixel da Meta.

## O pixel no modelo

- O `<body>` tem `data-pixel=""`. Vazio, nenhum rastreio é carregado (níveis 1 e 2).
- Com o número do pixel do cliente, o modelo mostra o aviso de cookies. O pixel só carrega depois do "Aceitar".
- Depois do aceite, o modelo manda `PageView` ao abrir e `Contact` a cada clique em link do WhatsApp.
- A escolha fica guardada no navegador da pessoa (`cookies-escolha`), para o aviso não voltar.

## LGPD

A orientação da ANPD sobre cookies (guia orientativo de outubro de 2022) trata cookie de publicidade como não necessário, que depende de consentimento [conhecimento do modelo, verificar no site da ANPD antes da primeira entrega com pixel]. Por isso o modelo pede o aceite antes do pixel.

Com pixel, a página `privacidade.html` precisa dizer quem controla os dados, quais dados são coletados, para quê, com quem são compartilhados (Meta), por quanto tempo, quais são os direitos da pessoa e como falar com o responsável. O modelo traz a estrutura em [colchetes]. O texto final é do Lúcio e a aprovação é do Anderson.

## O que medir no nível "site com operação"

| Medida | De onde vem |
|---|---|
| Visitas e de onde vieram | Pixel (`PageView`) e UTM nos links dos anúncios |
| Cliques no WhatsApp | Pixel (`Contact`) |
| Conversas vindas de anúncio CTWA | FIJI Track |
| Investimento e custo por resultado | FIJI Ads |

Link de anúncio que leva ao site leva UTM: `?utm_source=meta&utm_medium=pago&utm_campaign=<campanha>`.

## O que a Claude não faz

- Não entra no Gerenciador de Eventos nem na conta de anúncios do cliente.
- Não cria pixel, não liga API de conversões e não grava token. Token de API é segredo e fica só na VPS, nunca no site.
