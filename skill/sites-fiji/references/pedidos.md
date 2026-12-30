# Pedidos prontos

São os pedidos do material original, adaptados ao modelo da FIJI. Servem para a Claude seguir a si mesma e para o Anderson colar numa conversa nova.

## Pedido de montagem (passos 2 e 3)

> Use a skill sites-fiji. Antes de escrever qualquer código, feche o sistema de design pelo `references/sistema-de-design.md`: paleta, par de fontes, escala de espaço e escala de tipo. Escolha pensando em quem é o cliente do cliente, não no que é bonito no vazio.
>
> Depois copie o modelo fio de luz para `sites/<cliente>/` e monte a página inteira no mesmo sistema. Tire as seções que não têm conteúdo real.
>
> Movimento discreto, como já está no modelo, respeitando `prefers-reduced-motion`.
>
> Celular primeiro: o Anderson vai abrir no celular antes de mostrar ao cliente.
>
> Sem texto de mentira. Escreva o texto real do negócio com os nomes, serviços e números da ficha. O que não tiver fonte fica em [colchetes].
>
> O negócio é: [cidade, serviço, para quem vende, por que escolhem, preço médio]

## Pedido de autocrítica (passo 4)

> Abra a página no navegador do app, em 375 px e em 1280 px. Aponte os 5 pontos mais fracos do que você acabou de fazer, sem bajulação, e corrija os 5.

Onde a Claude procura os pontos fracos, nesta ordem:

1. A promessa da primeira dobra se entende em 5 segundos?
2. O botão do WhatsApp aparece sem rolar, no celular?
3. Tem algum texto genérico que serviria para qualquer concorrente?
4. Alguma seção repete outra ou não leva ao botão?
5. Algo quebra, sobrepõe ou rola para o lado em 375 px?
6. O trilho do fio de luz cobre algum texto ou botão, e cada marco leva a uma seção que existe?
7. A prova (número, depoimento, selo) aparece antes do preço?

## Pedido de entrega (passo 5)

> Deixe pronto para entregar pela `references/lista-de-entrega.md`: título e descrição para o Google, imagem de prévia para o WhatsApp, favicon, alt em toda imagem, contraste acessível e o botão de WhatsApp com mensagem já escrita. Depois rode `skills/sites-fiji/scripts/conferir_site.py` e corrija até sair "PRONTO PARA ENTREGAR".
