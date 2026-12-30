# Sistema de design (passo 2)

Este arquivo faz o papel da skill UI/UX Pro Max do material original: a Claude escolhe dentro de um sistema, em vez de inventar. A escolha pensa em **quem é o cliente do cliente**, não no que é bonito no vazio.

## 1. Paleta

O modelo usa nove variáveis no `:root`. Trocar só os valores, nunca os nomes, porque o script de conferência lê esses nomes.

| Variável | Papel | Regra |
|---|---|---|
| `--fundo` | Fundo claro da página | Quase branco, puxado para a cor da marca (quente ou frio) |
| `--branco` | Cartões | `#fff` |
| `--tinta` | Texto principal | Quase preto, contraste de 4,5 ou mais com `--fundo` e com `--marca` |
| `--tinta-2` | Texto de apoio | Cinza, contraste de 4,5 ou mais com `--fundo` e `--branco` |
| `--linha` | Bordas | Bem clara |
| `--marca` | Cor da marca, botão principal e fio de luz | A cor do logo do cliente |
| `--marca-forte` | Texto pequeno na cor da marca | Versão escura da marca, contraste de 4,5 ou mais com `--fundo` |
| `--marca-clara` | Grifo do título, etiqueta do plano indicado e brilho do botão final | Versão bem clara da marca |
| `--escuro`, `--escuro-2` | Seções escuras | Quase preto |

**Para a FIJI e o Anderson** a paleta é laranja, preto e branco, sem outras cores. É a paleta que já está no modelo.

**Para cliente** a marca vem do logo. Sem logo, escolher pela emoção do serviço: saúde e confiança em azul ou verde, comida e varejo em vermelho ou laranja, luxo e jurídico em preto com dourado contido, criança em cores claras e quentes.

Para achar a versão escura com contraste, a Claude escurece a marca e mede:

```bash
python3 -c "import sys; sys.path.insert(0,'skills/sites-fiji/scripts'); import conferir_site as c; print(round(c.contraste('#a95408','#faf8f5'),2))"
```

## 2. Par de fontes (todas do Google Fonts)

| Par | Título | Texto | Combina com |
|---|---|---|---|
| Moderno local | Sora | Sora | Provedor, tecnologia, serviço (padrão do modelo) |
| Clássico confiável | DM Serif Display | DM Sans | Clínica, advocacia, contabilidade |
| Editorial | Fraunces | Inter | Restaurante, café, moda, arquitetura |
| Amigável | Plus Jakarta Sans | Plus Jakarta Sans | Escola, pet, varejo de bairro |
| Forte | Outfit | Inter | Academia, construtora, automotivo |

No máximo duas famílias e quatro pesos. Carregar com `display=swap` e `media="print" onload`, como no modelo, para a fonte não travar a página.

## 3. Escala de espaço

4, 8, 12, 16, 24, 32, 48, 64, 96 e 128 px. Seção com 96 a 128 px em cima e embaixo no computador, e cerca de 72 px no celular. Margem lateral de 22 px no celular.

## 4. Escala de tipo

Razão de 1,25. Título principal com `clamp(2.3rem, 5.6vw, 4.1rem)`, título de seção com `clamp(1.8rem, 4.2vw, 2.9rem)`, texto de 1rem com altura de linha 1,6, e selo pequeno de 0,75rem em maiúsculas. Linha de texto com no máximo 65 caracteres (`max-width` perto de 620 px).

## 5. Movimento

- Entrada discreta: o texto sobe de 12 a 24 px com fade, escalonado por seção.
- Hover suave nos botões (sobe 2 px).
- O fio de luz é um trilho fixo na lateral (barra fina sob o menu no celular) que enche com a rolagem, feito em CSS, com um script curto de reserva. A luz some com movimento reduzido, e os marcos de seção continuam.
- `prefers-reduced-motion` sempre respeitado. Quem desliga animação vê a página parada e completa.

## Saída do passo 2

O bloco `:root` preenchido e quatro linhas: a paleta e por quê, o par de fontes e por quê, o que muda no espaço, e o que muda no movimento.
