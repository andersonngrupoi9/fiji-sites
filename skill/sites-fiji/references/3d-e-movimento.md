# Movimento e 3D

Catálogo dos efeitos que aparecem em site premiado e de como a FIJI refaz cada um, do zero. A ficha de decupagem aponta o efeito; esta tabela diz como fazer.

## Regra de ouro

1. Movimento serve à história do roteiro. Efeito que não ajuda a entender ou a sentir sai.
2. No celular tudo tem que funcionar, ou ter uma versão mais simples. Testar em 375 px.
3. `prefers-reduced-motion`: quem desliga animação vê a página parada e completa (por exemplo, com a classe `.parado`).
4. Peso: a primeira tela abre em até 2,5 segundos no 4G. Cena 3D pesada carrega depois da primeira tela.
5. Código escrito do zero. Nunca colar código da referência, nem renomeado.

## Bibliotecas

| Biblioteca | Situação na FIJI | Quando usar |
|---|---|---|
| CSS puro (`transition`, `@keyframes`, `animation-timeline`) | Livre | Entrada de texto, hover, barra que enche com a rolagem |
| `IntersectionObserver` | Livre | Disparar entrada ao aparecer, marcar a seção da tela |
| GSAP 3.12.5 e ScrollTrigger, pelo cdnjs | Em uso nas páginas de experiência | Cena presa, rolagem lateral, máscara que abre, sequência longa |
| Lenis 1.1.13, pelo unpkg | Em uso nas páginas de experiência | Rolagem suave, só em página de experiência |
| three.js | **Esperando o sim do Anderson** ao crivo de 03/12/2026 (`06-Pesquisas/2026-12-03-crivo-slides-prontos-3d.md`), com hash conferido e sem CDN | Cena 3D de verdade (objeto que gira, câmera que anda) |
| Spline, Lottie, Framer, Webflow | Fora | Exigem conta, pacote ou plataforma de terceiro |

Qualquer biblioteca nova passa antes pela skill `seguranca-skills-fiji`.

## Os efeitos

| Efeito | O que dispara | Como a FIJI faz | Celular |
|---|---|---|---|
| Texto que sobe com fade | Aparecer na tela | CSS + `IntersectionObserver`, 12 a 24 px, escalonado | Igual |
| Máscara que abre (caixa vira tela cheia) | Rolagem | `clip-path: inset()` animado pelo ScrollTrigger com `scrub` | Caixa maior no início |
| Cena presa | Rolagem | ScrollTrigger com `pin`, duração em altura de tela | Duração menor |
| Rolagem lateral | Rolagem vertical | Trilho com `x` animado e `containerAnimation` para o que vive dentro | Cartões mais estreitos |
| Palavras que acendem | Rolagem | Cada palavra num `span`, opacidade de 0,14 a 1 em sequência, sem `transition` (briga com o `scrub`) | Igual |
| Número que conta | Aparecer ou rolagem | `requestAnimationFrame` ou `gsap.to` num objeto, só com número real e com fonte | Igual |
| Parallax de foto | Rolagem | `transform: translateY` com `scrub`, no máximo 10% da altura | Desligar ou reduzir |
| Zoom lento da foto | Rolagem | `scale` de 1,2 para 1, nunca acima de 1,25 (pixela) | Igual |
| Trilho de progresso | Rolagem | CSS `animation-timeline: scroll()` com reserva em script | Barra fina no topo |
| Cartão que inclina (3D falso) | Passar o mouse | CSS `perspective` + `rotateX/rotateY` pelo ponteiro, até 8 graus | Desligar (não há mouse) |
| Cartão que vira | Clique ou rolagem | `transform-style: preserve-3d` + `backface-visibility: hidden` | Igual |
| Profundidade em camadas | Rolagem ou mouse | Camadas com `translateZ` dentro de um `perspective` | Reduzir |
| Objeto 3D girando | Rolagem | Sem three.js: sequência de imagens em canvas (o objeto fotografado ou renderizado em 60 a 120 quadros, o quadro muda com a rolagem). Com three.js aprovado: modelo `.glb` próprio | Sequência com menos quadros |
| Mundo 3D com câmera que anda | Rolagem | Só com three.js aprovado. Uma cena persistente, a rolagem move a câmera por capítulos | Versão em imagem parada |
| Vídeo que anda com a rolagem | Rolagem | Sequência de imagens em canvas (vídeo com `currentTime` engasga no iPhone) | Igual, com menos quadros |
| Cursor que segue | Mouse | Elemento fixo com `transform` por `requestAnimationFrame` | Desligar |

## Sequência de imagens (3D sem biblioteca)

O jeito mais leve e seguro de ter um objeto que gira ou um vídeo que anda com a rolagem:

1. Gerar os quadros (60 a 120) em WebP, 1600 px de largura no computador e 900 px no celular, cada um abaixo de 60 KB.
2. Um `canvas` preso na tela; a rolagem da cena vira o número do quadro (`Math.round(progresso * (total - 1))`).
3. Carregar os 10 primeiros quadros antes, e o resto depois de a primeira tela abrir.
4. Com movimento reduzido, mostrar só o quadro do meio.

Os quadros vêm de foto ou vídeo do cliente, de render feito pela FIJI ou de modelo comprado com licença anotada. Nunca da referência.

## Conferir

- No navegador do app, em 375 px e em 1280 px, rolando com a roda (`computer` com `scroll`), do início ao fim e de volta.
- Nenhuma cena trava, nenhum texto some de vez, nenhuma rolagem para o lado.
- Console sem erro.
- Movimento reduzido ligado (`matchMedia` emulado ou a classe `.parado`): página completa e parada.
