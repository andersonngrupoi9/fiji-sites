# Atribuição

## De onde vem o método

O método em cinco passos (design antes do código, texto real, autocrítica dos 5 pontos fracos, lista de entrega e proposta em três níveis) vem do material público "O site de 10 mil, passo a passo", de Alison Araújo (@aalisonaraujo), lido em 22/10/2026. Nenhum texto nem código do material foi copiado. Os pedidos foram reescritos para a FIJI.

## De onde vem o modelo de página

A primeira versão do modelo (`sites/modelo-fio-de-luz/`), de 21/10/2026, saiu parecida demais com o site estudado na época, no movimento e na ordem das seções. Em 22/10/2026 a FIJI reescreveu o modelo do zero, sem abrir o código da referência, e daí nasceram a regra da cópia e o `scripts/conferir_copia.py`.

Na versão atual, o fio de luz é um trilho fixo na lateral que enche com a rolagem em CSS (`animation-timeline`), com um script curto de reserva, e marca a seção da tela com `IntersectionObserver`. As seções são abertura, como funciona, resultados, depoimentos, planos, dúvidas e contato.

## O que ficou de fora, e por quê

| Ferramenta do material | Por que a FIJI não usa |
|---|---|
| Next.js com React e TypeScript | Exige Node, build e hospedagem que rode o projeto. O modelo da FIJI é um arquivo HTML, que qualquer servidor entrega |
| Framer Motion | Só funciona com React. O modelo já anima com CSS e um script curto |
| Skill UI/UX Pro Max (`ui-ux-pro-max-cli`) | Pacote de terceiro instalado no Mac inteiro, sem conferência de origem. A FIJI usa o próprio `references/sistema-de-design.md` |
| 21st.dev | Limite de 2 cópias por dia e licença diferente por componente. O modelo já tem as seções |

## Bibliotecas do modelo

- Nenhuma biblioteca de animação. O GSAP saiu na reescrita de 22/10/2026.
- Fontes do Google Fonts, licença aberta (SIL Open Font License).

## Modo Decupar e Recriar (30/12/2026)

O passo a passo de observar antes de construir (ver em várias larguras, rolar com a roda, separar o que é rolagem, clique, mouse e tempo, ler o valor declarado em vez de adivinhar pelo print) foi adaptado das ideias do AI Website Cloner Template (JCodesMore, licença MIT), lido na cópia de 26/10/2026 em `~/Documents/ChatGPT/fiji-site-clonado`. Nada foi instalado e nenhum código dele foi copiado. A diferença de propósito: ele recria o site com o texto e as imagens do original; a FIJI recria só a estrutura, com o conteúdo do cliente.

Também foram lidas só como ideia, sem instalar e sem copiar: a lista de skills de landing page e de 3D por rolagem achada em 30/12/2026 (rampstackco/claude-skills, openclaudia/openclaudia-skills, tsogjavklann/awwwards-3d, MengTo/Skills "build-threejs-scroll-worlds") e os extratores de estilo (dembrandt, extract-design-system). O `decupar.js`, o `ficha_decupagem.py`, o `conferir_copia.py` e as tabelas de `roteiro-de-pagina.md` e `3d-e-movimento.md` foram escritos pela FIJI.
