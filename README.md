# André Sagat Muaythai GYM

Site estático da academia, publicado pelo [GitHub Pages](https://andrelcezar.github.io/andresagat/) a partir da branch `main`.

## Testar localmente

Execute `python3 -m http.server 8000` na raiz e abra `http://localhost:8000/`.

## Horários e preços

Turmas, horários e mensalidades ficam em `planos.json`. Depois de editar, rode `python3 scripts/build-planos.py`: ele atualiza os cartões da seção "Horários e Planos" e as opções do formulário de matrícula em `index.html`. A verificação do repositório falha se os dois ficarem fora de sincronia. Taxa de matrícula e aula avulsa ficam direto no HTML.

## Matrícula e aula experimental

O visitante revisa e envia sua mensagem pelo WhatsApp. A equipe responde com a disponibilidade e orienta sobre matrícula e Nextfit. Revise o telefone e a grade ao alterar o atendimento.

## Indexação

O sitemap público está em `/andresagat/sitemap.xml`. Envie seu endereço no Google Search Console da propriedade correspondente. Um `robots.txt` válido para o domínio precisa ser publicado na raiz do host do GitHub Pages ou de um domínio próprio.
