# Lista de entrega (passo 5)

O script `scripts/conferir_site.py` confere os itens marcados com (script). A Claude confere os outros olhando a página no navegador do app.

## Google

- [ ] Título de 20 a 65 letras, com nome do cliente e a promessa (script)
- [ ] Descrição de 70 a 160 letras, com o que faz, onde e para quem (script)
- [ ] `canonical` com o domínio final
- [ ] Um único `h1`, e os títulos de seção em `h2`

## WhatsApp e redes

- [ ] `og:title`, `og:description`, `og:type` e `og:image` (script)
- [ ] Imagem de prévia `previa.jpg` com 1200 x 630 px, logo e promessa legíveis, endereço completo com https:// (script)
- [ ] Botão do WhatsApp com número 55 + DDD + número e mensagem pronta em `?text=` (script)
- [ ] A mensagem pronta diz que veio do site, para o atendimento reconhecer

## Ícone

- [ ] `favicon.svg` com a cor da marca (script)
- [ ] `icone-180.png` para quem salva no celular

## Acessibilidade

- [ ] `lang="pt-BR"` (script)
- [ ] Alt em toda imagem. Alt descreve o que a foto mostra, não repete o título (script)
- [ ] Contraste de 4,5 ou mais no texto (script, pelas cores do `:root`)
- [ ] Menu do celular com `aria-label`
- [ ] Movimento reduzido respeitado (script)

## Velocidade

- [ ] Fotos em WebP, abaixo de 300 KB cada (script avisa)
- [ ] Foto do topo com `fetchpriority="high"`, as outras com `loading="lazy"`
- [ ] `width` e `height` em toda imagem (script avisa)

## Conteúdo

- [ ] Nenhum campo em [colchetes] esquecido (script)
- [ ] Todo número com fonte, todo depoimento com autorização
- [ ] Rodapé com nome, CNPJ e cidade do cliente
- [ ] Português revisado: acento, vírgula, sem hífen ligando oração

## Rastreio (só no nível "site com operação")

- [ ] `data-pixel` preenchido com o número do pixel do cliente
- [ ] Pixel carrega só depois do aceite (script)
- [ ] `privacidade.html` preenchida e revisada pelo Lúcio
- [ ] Teste no Gerenciador de Eventos da Meta: `PageView` depois do aceite e `Contact` no clique do WhatsApp (o Anderson confere, a Claude não entra na conta)

## Fim

A conferência só termina com a última linha "RESULTADO: PRONTO PARA ENTREGAR". Essa linha vai no resumo para o Anderson.
