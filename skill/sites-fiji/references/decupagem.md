# Modo Decupar e Recriar

Pedido típico: "copia a estrutura desse site", "quero uma página igual a essa", "faz no estilo daquela", "quero esse efeito 3D".

A FIJI copia **a estrutura**: a sequência das seções, o papel de cada uma, a fórmula das chamadas, o ritmo, o estilo (proporção, peso, espaço, contraste) e a técnica do movimento e do 3D. A FIJI **não leva** texto, marca, logo, foto, vídeo, ilustração nem código da referência. O site do cliente é escrito do zero, no modelo da FIJI, com o conteúdo real do cliente.

Por quê: texto, imagem e código têm dono (direito autoral). Copiar site de concorrente de cliente também é risco de concorrência desleal, assunto do Lúcio. E a lição de 22/10/2026: a primeira versão de um modelo saiu parecida demais com o site estudado e precisou ser reescrita. Desde então o `scripts/conferir_copia.py` impede a entrega.

## O que pode e o que não pode

| Da referência | Pode levar? | Como |
|---|---|---|
| Ordem das seções e o papel de cada uma | Sim | Vira o roteiro da página do cliente |
| Fórmula da chamada ("resultado + prazo + sem a dor") | Sim | Escrita de novo com o fato do cliente |
| Frase, título ou texto igual | Não | `conferir_copia.py` barra 8 palavras seguidas iguais |
| Proporção, ritmo, espaço, peso das fontes | Sim | Vira o sistema de design do cliente, nas cores dele |
| Mesma fonte | Só se for aberta (Google Fonts) | Fonte paga ou feita para a marca, não |
| Paleta idêntica | Não, se for a identidade do dono | A cor sai da marca do cliente |
| Técnica do efeito (cena presa, máscara que abre, palavra que acende, 3D) | Sim | Refeita do zero pela tabela de `3d-e-movimento.md` |
| Código, mesmo renomeado | Não | `conferir_copia.py` compara o JavaScript sem os nomes, e o CSS por declaração |
| Foto, vídeo, ícone, ilustração, modelo 3D | Não | Do cliente, comprada com licença ou feita pela FIJI |
| Marca, logo, nome de produto | Nunca | Nem em protótipo |
| Site do próprio cliente (migração, refazer) | Sim, com autorização escrita | Aí o texto e as fotos são do cliente |

## Passo 1, observar

1. Abrir a referência no navegador do app (`mcp__Claude_Browser__preview_start` com `url`). Site fora da lista liberada pode pedir permissão ao Anderson.
2. Ver em 1280 px e em 375 px (`resize_window`). Rolar do topo ao fim com a roda do mouse (`computer` com `scroll`), para carregar as imagens e revelar as cenas presas. Rolagem por script engana, porque pula o efeito da rolagem suave.
3. Abrir menu, abas, acordeões e carrosséis. Separar o que é disparado por **rolagem, clique, passar o mouse ou tempo**. Imitar com clique uma cena que anda com a rolagem é outro produto.
4. Tirar print do topo, de cada cena e da página inteira, no computador e no celular, com nome que diga a largura e o momento (`01-topo-1280.png`, `04-cena-presa-meio-375.png`).

## Passo 2, decupar

1. Com a página rolada até o fim, rodar o `scripts/decupar.js` pelo `javascript_tool` (colar o arquivo inteiro). Ele só lê a página e devolve um JSON.
2. Repetir em 375 px.
3. Guardar os dois JSON e os prints em `~/Documents/ChatGPT/Fiji Processos/referencias/<site>/decupagem-AAAA-MM-DD/`, ao lado da cópia de estudo. Nunca no repositório `fiji-sites`, que é público.
4. Gerar a ficha:

```bash
D="$HOME/Documents/ChatGPT/Fiji Processos/referencias/<site>/decupagem-AAAA-MM-DD"
python3 skills/sites-fiji/scripts/ficha_decupagem.py "$D/decupagem-1280.json" "$D/decupagem-375.json" > "$D/ficha.md"
```

5. Completar a ficha olhando a página: o papel certo de cada seção (o script só sugere), a fórmula de cada chamada, a sensação em 3 palavras, os efeitos vistos e os 3 porquês de a página funcionar.

A ficha guarda amostras curtas do texto da referência só para estudo. Ela nunca é colada no site.

### O que o JSON traz

- **Seções:** ordem, altura, palavras, títulos, botões com destino, imagens, vídeos, canvas, cena presa e formulário.
- **Chamadas:** todos os títulos h1, h2 e h3 em ordem, e os botões mais repetidos.
- **Estilo:** fonte, peso, tamanho e entrelinha do título, do texto e do botão, cores de texto e de fundo mais usadas, variáveis do `:root`, largura máxima e cantos.
- **Movimento:** GSAP, ScrollTrigger, Lenis, Locomotive, three.js, Spline, Lottie, Framer, AOS, carrossel, canvas com WebGL, vídeo de fundo, animações em CSS, rolagem ligada à animação em CSS e transformação 3D em CSS.
- **Construção:** Next.js, WordPress, Webflow, Framer ou Elementor, pixel da Meta, Google e os serviços carregados.

### Limite

Só aparece o que chega ao navegador. O que roda no servidor (banco, regra de cadastro, pagamento) continua invisível. O decupar.js não passa por login nem por bloqueio de robô, e a Claude não tenta.

## Passo 3, recriar

1. **Cliente no segundo cérebro.** Ler a pasta do cliente em `01-Clientes/`. Sem cliente, fazer a entrevista de `entrevista.md`.
2. **Roteiro.** Preencher a tabela "Para o cliente" da ficha: para cada seção da referência, o que entra do cliente. Seção sem conteúdo real do cliente sai. Depois montar o roteiro completo pelo `roteiro-de-pagina.md`.
3. **Sistema de design.** Pelo `sistema-de-design.md`, com a proporção e o ritmo da referência e as cores e fontes do cliente.
4. **Movimento.** Cada efeito da ficha vira uma linha da tabela de `3d-e-movimento.md`, refeito do zero.
5. **Montagem.** No modelo fio de luz (`sites/modelo-fio-de-luz/`) ou, em página de experiência, num arquivo novo escrito do zero. Nunca abrir o código da referência ao lado enquanto escreve.
6. **Conferência de cópia,** antes da autocrítica:

```bash
python3 skills/sites-fiji/scripts/conferir_copia.py sites/<cliente> "<pasta da referência salva>"
```

Sem cópia salva da referência, salvar antes o HTML público da página (`curl -sL <endereço> -o <pasta>/index.html`, numa pasta nova e vazia fora do repositório). `RESULTADO: COPIADO` impede a entrega. O que for apontado é reescrito do zero, e não só renomeado.

7. Seguir os passos 4 e 5 do método (autocrítica e entrega).

## Onde fica cada coisa

| O quê | Onde |
|---|---|
| Ficha de decupagem e prints | `Fiji Processos/referencias/<site>/decupagem-AAAA-MM-DD/`, e nota no vault em `04-Swipe-file/AAAA-MM-DD-site-<site>.md` |
| Modelo e skill sem nomes de cliente | Repositório público `andersonngrupoi9/fiji-sites`, atualizado pelo `scripts/trazer-skill.sh` de lá, que roda a limpeza e trava se sobrar nome |
| Cópia do código público da referência, só para estudo | `~/Documents/ChatGPT/Fiji Processos/referencias/<site>/`, fora de qualquer repositório |
| Site do cliente | `sites/<cliente>/` |

