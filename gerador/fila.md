# Fila da Afil (rodadas automáticas)

## Regras de toda rodada
- REGRA DE SEO OBRIGATÓRIA (Genario, 25/12; vale para curso, ebook, artigo e prateleira; o gerar.py PARA se quebrar, ver gerador/regra_seo.py):
  1. A mesma frase de busca, idêntica, no link (slug), no título, no H1 e na descrição. Cada ficha tem o campo "frase"; o slug é a frase sem acento, com hífens.
  2. Título = frase + ": " + complemento que diz qual pergunta a página responde + " | Afil" (até 62 caracteres). Ex.: "Unha de gel descolando: causas e como evitar | Afil".
  3. Descrição (até 158) e 1º parágrafo ("lead") de TODA página (curso, ebook, artigo, prateleira) começam pela frase e já dão a resposta direta, sem abrir com outra pergunta; a dor do cliente vem depois, como afirmação. Única pergunta aceita: a própria frase no início seguida da resposta ("Quando é o Dia das Mães 2027? Domingo, 9 de maio..."). Ex.: "Unha de gel descolando é quase sempre falha na preparação: cutícula na placa, oleosidade ou gel encostado na pele. Saiba como evitar." Toda ficha guarda a resposta no campo "resposta" (tabela de controle).
  4. Páginas de venda, ebooks e artigos não podem ter títulos parecidos entre si: quando dois disputam o mesmo termo, um usa um termo parecido que também tenha busca.
  5. A frase é escolhida no Google Trends (a mais buscada) e conferida na busca do Google (o que ele põe em negrito é a resposta esperada). Todo assunto novo ganha ebook e artigo.
  6. Página que já tem impressões no Search Console mantém o link; endereço trocado de artigo ou prateleira ganha página de redirecionamento que passa ?parâmetros; ebook ou curso com link trocado guarda o antigo no campo "antigo" e o gerar.py publica a página completa nos dois endereços, com canonical para o novo (pode estar em anúncio).
- Links internos sempre limpos, sem ?utm_ (vitrine, relacionados, entre páginas). Cada curso novo precisa de seo_titulo (até 60 caracteres, palavra-chave + dor), seo_desc (até 155), h2_dor e seo_texto (termos que a pessoa digita no Google, em frase natural) no cursos.json. Endereços novos de 14/12: /curso-ar-condicionado-automotivo/, /curso-alongamento-de-unhas/, /curso-mecanica-industrial/ (os antigos só redirecionam; não subir cópia velha por cima).
- Título, descrição e link (slug) sempre otimizados para busca e escritos a partir da DOR do cliente ("rolo para dor nas costas", não "rolo para exercícios").
- Só usar no site o que está na página do produtor (módulos, bônus, preço, garantia). Nada de depoimento, nota ou número inventado; números do produtor vão como "o produtor informa".
- Imagens: material oficial do produtor (capa, mockup) ou imagem gerada por IA sem imitar marca/pessoa real. Sempre abrir a página no ar e olhar o que pode melhorar.
- Toda afiliação nova: cadastrar o pixel 2017930229642840 (Kiwify: afiliação > Pixels; Hotmart: Ferramentas > Pixel de rastreamento).
- Comissão abaixo de ~R$ 150: só orgânico (site/Google). Acima: candidato a anúncio (decisão do Genario/coordenador).
- Nunca digitar senha, nunca aceitar termos novos sem o Genario ter liberado, nunca mexer em orçamento.
- Fotos (obrigatório, todo curso novo entra com foto): gerar 2 fotos no OpenArt (projeto Personal Project, modelo nano-banana-2, proporção 4:3, 1K, 20 créditos cada): (1) topo: um PROFISSIONAL TRABALHANDO no tema, com aparência profissional e EPI quando fizer sentido (pedido do Genario, 22/12: nada de pessoa com aparência pobre ou cena de problema no topo), (2) o RESULTADO/profissão em ação. Prompt em inglês, pessoas brasileiras, foto realista, e terminar com: "Photorealistic editorial photograph, Brazil, natural light, shallow depth of field, realistic skin and hands, no text, no letters, no logos, no watermark, no brand names." No cursos.json preencher: "hero" = URL do PNG do profissional trabalhando (cdn.openart.ai/openart-ai/...png), "foto2" = URL do PNG do resultado, "img" = thumbnailUrl (.webp) do resultado (capa 16:9 da vitrine), "alt_hero", "alt_foto2" (descrição curta em português do que aparece) e "legenda" (uma frase do que o curso entrega, sem prometer ganho). O gerar.py PARA e lista os cursos sem essas 3 fotos; não usar --sem-foto sem ok do coordenador. Conferir a página no ar com print.
- Home (index.html) por áreas (14/12, pedido do Genario): a home é montada INTEIRA pelo gerar.py a partir de gerador/molde_home.html + gerador/secoes.json (áreas, ordem, texto e capa de cada área). Não editar index.html à mão nem subir cópia antiga: a próxima rodada reescreve. Curso novo entra na área pela "cat" (cats listadas em secoes.json); para forçar outra área, pôr "secao": "<id>" na ficha. Cat nova que não esteja em nenhuma área cai em "Mais cursos": nesse caso, incluir a cat na área certa em secoes.json. Mudança de visual da home = mexer em molde_home.html.
- Fluxo: adicionar o curso em gerador/cursos.json -> gerar as fotos (item acima) -> `python3 gerador/gerar.py` -> enviar a pasta do curso + index.html + sitemap.xml (e gerar.py, molde_home.html e secoes.json só se mudarem) pelo upload do GitHub (github.com/kitandagenario-hash/paginas/upload/main/<pasta>).

## Pendentes (afiliações já ativas, falta página)
- Nenhuma afiliação ativa sem página (conferido na Kiwify em 20/12; Hotmart sem acesso desde 16/12).
- Aguardando produtor (pedidos 20/12, liberados pelo Genario): Curso Completo Calheiro Profissional (XMupazdy, R$ 395/448, comissão 30%) e Universo dos Penteados (KFXCQXL8, comissão 40%). Quando aprovar: pegar link em products/affiliate/<id>?tab=links e salvar pixel.
- Conferir/cadastrar o pixel 2017930229642840 na Hotmart para: Violão 374980, Guitarra 180527, Manicure 166734, +500 Treinos 4025924, 30 Dias 928522, Receitas 531261, STC 262665, Epóxi 174021 (Ferramentas > Pixel de rastreamento > Página de pagamento e de produto Hotmart)
- Publicados em 14/12: Celular, Pacote Office, Excel/Power BI, Violão, Guitarra, Manicure e Pedicure, +500 Treinos, 30 Dias, Receitas, STC, Epóxi (botões vão direto ao checkout)
- Observação: Manicure e Pedicure (Faby) — checkout de afiliado R$ 149; a página da produtora mostra promoção de R$ 59 em outra oferta.

## Removidos
- 14/12: 30 Dias Para Emagrecer (928522) e Receitas Para Secar (531261): Hotmart mostra "produto não está mais disponível"; páginas viraram redirecionamento para a vitrine.

## Próximas buscas de cursos (Kiwify marketplace e Hotmart Mercado de afiliação)
- Profissões e dores: eletricista, refrigeração/ar split, solda, energia solar, motos, funilaria, pintura automotiva, marcenaria, confeitaria, salgados, costura, barbeiro, cílios, sobrancelha, estética, drywall, CNC, AutoCAD, inglês para trabalho, concursos.
- Conferir sempre as ofertas reais (aba Ofertas/Links), não o "Receba até".

## Páginas de prateleira (dor -> cursos)
- "moto injetada falhando", "ar-condicionado do carro não gela", "como ganhar mais na oficina", "renda extra com profissão", "currículo sem informática".

## 14/12 – Kiwify publicados
- curso-de-automaquiagem, curso-manutencao-maquina-de-costura, curso-de-costura-do-zero, curso-confeitaria-pet-petiscos-para-caes (pixel 2017930229642840 salvo em todos; links = checkout).
- PENDENTE: confeitaria-pet sem imagem (páginas do produtor quebradas) → gerar imagem IA (bolo/petisco para cães).
- Próximos nichos Kiwify: eletricista, barbeiro, sobrancelha, inglês, marcenaria, drywall.

## 14/12 manhã – mais 5 Kiwify publicados (pixel salvo)
- curso-de-drywall (R$597, comissão R$238,80 – candidato a anúncio), curso-de-ingles-online (Talkers R$297), curso-visagismo-barbearia (R$297), curso-design-de-sobrancelhas (R$39,90), curso-de-barbeiro (R$39,90).
- PENDENTE imagem: drywall, inglês, visagismo, barbeiro (páginas do produtor sem imagem acessível).
- Aguardando aprovação do produtor: Marcenaria 4.0 (EKioZGc5, R$197) e Desprogressiva Fácil (IUCchahw, R$97) → quando aprovar, pegar links em products/affiliate/<id>?tab=links e salvar pixel.

## 14/12 10h – mais 5 Kiwify publicados (pixel salvo)
- curso-de-eletricista-residencial (R$38), curso-instalador-solar-e-eletricista (R$47,99), curso-limpeza-de-pele (R$39,90), curso-forro-e-divisoria-drywall (R$177,70), curso-de-ingles-com-filmes-e-series (R$997,50, comissão R$299 – candidato a anúncio).
- Aguardando produtor: Inglês sem Escala (HH6SThEg), Bella Brow (XWb2FZtI), Marcenaria 4.0, Desprogressiva.
- Hotmart: afiliação exige marcar "Termos de Uso" — aguardando autorização do Genario. Primeiro da fila: Curso de Eletricista (Rafaela Mendes, ID 1138056, R$229,95).
- Pulado: Injeção Eletrônica Honda (Kiwify) – sem oferta de venda para afiliado.

## Prateleiras (páginas de dor -> lista de cursos) – 14/12
- Definidas em gerador/prateleiras.json; gerar com `python3 gerador/prateleiras.py` DEPOIS do gerar.py (o gerar.py já põe as prateleiras no sitemap).
- Publicadas: cursos-para-renda-extra, cursos-de-beleza-para-trabalhar-em-casa, cursos-de-construcao-civil-online, cursos-de-ingles-para-destravar-a-fala, cursos-baratos-com-certificado.
- Ao publicar curso novo, incluir o slug na prateleira certa. Os links das prateleiras aparecem sozinhos na home (bloco "Procurando por objetivo?").


## 14/12 tarde – Hotmart (Termos de Uso autorizados pelo Genario em todas as afiliações)
- Publicados com pixel e fotos IA: curso-de-eletricista-online (ID 1138056, R$229,95), curso-ar-condicionado-split (ID 1485300, R$97; produtor proíbe usar a marca "TOP REFRIGERISTA" — não usar no título/slug), curso-de-autocad (ID 2118888, R$497, comissão até R$268 – candidato a anúncio).
- Checkout Hotmart de afiliado: pay.hotmart.com/<código>?off=<oferta>&checkoutMode=10&ref=<hotlink> (código/oferta pelo botão "Comprar agora" do Mercado; hotlink em app.hotmart.com/hotlinks/<ID>).
- Kiwify ainda pendentes (14h): HH6SThEg, XWb2FZtI, EKioZGc5, IUCchahw. No PC de casa a Kiwify logada é dashboard.kiwify.com (sem .br).
- 14/12 17h: Hotmart ordenado por "Mais quentes" + nota ≥4: publicados receitas-de-salgados-para-vender (ID 783427, R$97) e curso-de-maquiagem-profissional (ID 1397486, R$39,90). Pedido pendente: Kit Festa Lucrativo (ID 1479497, R$997, comissão até R$359). Fora: Flores Realísticas (exige 3 conquistas de vendas). Sobrancelhas Perfeitas (ID 92138, 4,9★ com 3.077 avaliações) deu "você já é afiliado" mas sem hotlink/pixel — revisar.

## 16/12 madrugada – 2 Kiwify publicados (pixel salvo, aprovação na hora)
- curso-extensao-de-cilios (Escola dos Cílios 3.0, Monevo, KLMXmrH1, checkout R$39,90, comissão R$29,93) e curso-nail-designer-unhas-em-gel (Nail Designer, Monevo, rDTmsDD5, checkout R$39,90, comissão R$29,93). Só orgânico.
- O marketplace da Kiwify não mostra antes do pedido se a aprovação é automática. Com histórico de aprovar na hora: Monevo (monevobr.com / JS Marketing) e FCA Cursos.
- Candidatos vistos, sem pedido de afiliação (aprovação automática não confirmada): Curso de Pintura Residencial Profissional (qBGbrekm, oferta R$97, comissão R$67,90), Curso de Micro Pintura automotiva (XHBPF2Or, ofertas de R$17 a R$147, 75%), Aprenda Funilaria – O Solda Man (F9oPZCHX, R$247,90, só 10%).
- Continuam pendentes do produtor: Bella Brow, Inglês sem Escala, Desprogressiva Fácil, Marcenaria 4.0, La Liberté, Domine a Fotografia, Manutenções em Roçadeiras e Motosserras. Clube da Artesã: bloqueado.
- Molde tem a tag de conversão do Google Ads (AW-996847413), mas cerca de 30 páginas publicadas antes dela ainda estão sem a tag no ar; basta gerar e subir todas as pastas.

## SEO e artigos (16/12, Genario deixou o SEO do afillink com o Claude)
- Home mostra no máximo 4 artigos (pedido do Genario 17/12); o resto só em /dicas/ e no sitemap.
- Artigos (dicas): gerador/artigos.json -> páginas na raiz (/<slug>/) e a lista /dicas/, montados pelo gerar.py (chama artigos.py no fim). Cada artigo responde uma busca real pela DOR do leitor, sem promessa de ganho, e oferece o produto ligado ("produto" e, se quiser, "produtos_extra"). O botão da oferta vai para a página do produto e usa a classe "oft" (nunca "btn", que conta como clique de compra nos anúncios).
- Produto com artigo ganha o bloco "Leia também" (inclusive páginas manuais, entre <!--dicas--> e <!--/dicas-->). A home lista os artigos no bloco "Dicas e tutoriais". O sitemap inclui /dicas/ e os artigos.
- Limites: seo_titulo até 62 caracteres, seo_desc até 158 (o artigos.py para se passar). Ebooks (slug ebook-*) saem com dados de Produto; cursos com dados de Curso; todas as páginas com breadcrumb.
- Ícone da aba: favicon.ico, favicon.svg, apple-touch-icon.png e icon-192/512.png na raiz; os moldes já têm as tags. Página manual nova: copiar as 3 tags <link rel="icon"...> do molde_head.html.

## 16/12 tarde – rodada sem curso novo (links testados, 1 página corrigida)
- Links de compra: os 37 cursos abriram no checkout certo, com a nossa marcação de afiliado. Nenhum quebrado, nenhuma afiliação cancelada.
- Corrigido: curso-de-ingles-online (Talkers) dizia "pagamento único, sem mensalidade", mas o checkout cobra R$ 297 POR ANO (cartão ou Pix Automático). Ao publicar curso, olhar se o checkout mostra "/ ano" ou "/ mês".
- Kiwify: 150 produtos checados (mecânica, pintura, solda, motos, confeitaria, excel, inglês, cabelo, concurso etc.) e todos aparecem como "precisa de aprovação do produtor", até os que aprovaram na hora (Monevo, FCA). Não existe filtro de aprovação automática; o que vale é o histórico do produtor. Monevo: todos os cursos já estão na Afil.
- FCA: restam 2 cursos de barbeiro (xjnvCsyQ, ofertas de R$ 37,90 a R$ 147,90; AZ8resx4, R$ 71,90), sem pedido: a página de vendas (cursobarbeiro.fcacursos.com) está fora do ar e já temos curso de barbeiro.
- Candidato bom, aprovação manual (depende de ok do Genario para pedir): Curso Completo Calheiro Profissional (XMupazdy, R$ 395, comissão R$ 118,50).
- Continuam pendentes do produtor: Bella Brow e Inglês sem Escala (vistos como "Pendente"); nenhuma afiliação nova foi ativada.
- Hotmart: não deu para usar nesta rodada (Browser 1 e 2 deslogados; o computador da rodada com a conexão caindo).
- Sem a tag do Google Ads (AW-996847413): curso-alongamento-de-unhas, curso-injecao-eletronica-moto e curso-mecanica-industrial. São páginas manuais, o gerar.py não coloca a tag nelas.

## 17/12 madrugada – rodada sem curso novo (Hotmart deslogada)
- Links de compra: os 37 produtos abriram no checkout certo e os preços batem com o site. Nos links go.hotmart.com a nossa marcação (ref) chega ao checkout; na Kiwify as afiliações publicadas aparecem como "Ativo". Site: 51 páginas e 112 imagens no ar, nada quebrado.
- Hotmart: pede login nos 4 navegadores conectados. Enquanto o Genario não entrar na conta, não dá para buscar curso, pedir afiliação nem conferir pixel lá.
- O computador da rodada está muito lento (páginas levam minutos) e cai da conexão. Kiwify e GitHub funcionaram logados no outro PC.
- Kiwify: nenhuma afiliação nova aprovada. Pendentes: Bella Brow, Inglês sem Escala, Desprogressiva Fácil, Marcenaria 4.0, La Liberté, Domine a Fotografia, Roçadeiras e Motosserras. Bloqueada: Clube da Artesã.
- Busca por produtor na Kiwify (quem já nos aprovou): sem pedido, porque a ficha não mostra se a aprovação é automática. Melhor candidato: Universo dos Penteados (Samara Duarte, KFXCQXL8, preço máximo R$ 297, comissão até R$ 118,80), depende de ok do Genario para pedir com aprovação manual. Iebis Apollo tem cursos avulsos de moto (Bomba de Combustível até R$ 147, Sistema de Ignição Yamaha até R$ 150, Multímetro Digital até R$ 125). Fora: Manual da Confeitaria Pet (comissão até R$ 16,75 e capa com personagem de marca) e Método Secar em 20 Dias (Monevo, promessa de resultado em saúde).

## 19-20/12 – rodada
- 19/12: Chrome do PC travando e caindo; nada publicado. Links testados por fora: 20 Kiwify e 8 pay.hotmart.com ativos; os 9 go.hotmart.com não puderam ser testados (robots).
- 20/12: Genario liberou os pedidos manuais. Pedidos enviados: Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8), ambos "Pendente".
- Bella Brow (XWb2FZtI) foi aprovada: publicada em curso-brow-lamination-e-design-de-sobrancelhas (checkout dE1MtuP, R$ 97 ou 12x R$ 10,03, pagamento único, acesso 1 ano, comissão 50% ≈ R$ 48,50 → só orgânico). Pixel 2017930229642840 salvo. Existe outra oferta de R$ 57 (TVxEZTj), não usada. Regras do produtor: não prometer renda/faturamento; proibido anúncio de pesquisa no Google com "Instituto Beatriz Oliveira" ou "Beatriz Oliveira". Imagens: oficiais do site do produtor (hotlink institutobeatrizoliveira.com.br); kit de divulgação em institutobeatrizoliveira.com.br/kit (Google Drive).
- 20/12: os 9 links go.hotmart.com testados no Chrome: todos abrem o checkout com a nossa ref e o preço do site (Office R$197, Excel R$197, Violão R$998, Guitarra R$597, Manicure R$149, +500 Treinos R$37, STC R$257, Epóxi R$97, Alongamento R$49).
- Continuam pendentes do produtor: Inglês sem Escala, Desprogressiva Fácil, Marcenaria 4.0, La Liberté, Domine a Fotografia, Roçadeiras e Motosserras. Bloqueada: Clube da Artesã.

## 21/12 tarde – rodada sem curso novo (rodou na nuvem, sem o Chrome do Genario)
- Sem navegador nesta rodada: não deu para entrar na Kiwify/Hotmart, pedir afiliação, conferir pixel nem ver se Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) foram aprovados.
- Links testados por leitura de página: 31 Kiwify abrem o checkout com o produto certo (sem erro de afiliado); 9 pay.hotmart.com abrem com produto e preço; go.hotmart.com: só +500 Treinos testado (OK), os outros 8 bloqueados para leitura automática. Home no ar com 48 cursos. Nenhum link quebrado.

## 22/12 manhã – rodada sem curso novo e sem teste (rodou na nuvem, sem o Chrome do Genario)
- Sem navegador: não deu para entrar na Kiwify/Hotmart, publicar, conferir pixel nem ver se Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) foram aprovados.
- Leitura automática dos checkouts (pay.kiwify.com.br, pay/go.hotmart.com) e do afillink.com.br bloqueada pela permissão de rede desta rodada: nenhum link testado. Último teste OK: 21/12.

## 22/12 tarde – rodada sem curso novo e sem teste (de novo na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts e afillink.com.br bloqueados pela rede da rodada e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 21/12.
- Página de produto (22/12, pedido do Genario): H1 "Curso Online de <span>Nome</span> — Do Zero à Prática" ou "E-book Completo: <span>Nome</span> — Guia Prático"; botões "Comprar agora" em todos (fixo no gerar.py), com o preço em destaque logo acima (sai de "filtro_preco"); preencher no cursos.json "filtro_preco" (ex.: "R$ 597 à vista ou 10x de R$ 71,75", vazio se não souber), "certificado" (true só se a página oficial confirmar) e "garantia" (dias). A linha de filtro acima dos botões sai do gerar.py.

## 23/12 manhã – rodada sem curso novo e sem teste (de novo na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts e afillink.com.br bloqueados pela rede da rodada e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 21/12.

## 23/12 tarde – rodada sem curso novo (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Links testados por leitura de página (parte em cópia de 15 a 22/12): 50 checkouts abriram com o produto certo, nenhum aviso de indisponível/afiliado inválido. Não lidos: 2 Kiwify (aMmV33r, ZSLIxxh, limite de leitura) e 5 go.hotmart (Excel S92302552X, Violão D108818574U, Guitarra A108810747D, STC B74847263P, Manicure I51377236S – bloqueio da leitura automática). Home no ar OK.

## 25/12 manhã – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 23/12 tarde.

## 25/12 tarde – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 23/12 tarde.

## 27/12 tarde – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 23/12 tarde.

## 28/12 manhã – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 23/12 tarde.

## 28/12 tarde – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 23/12 tarde.

## 29/12 tarde – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 23/12 tarde.

## 30/12 tarde – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 23/12 tarde.

## 31/12 manhã – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada (proxy 403) e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 23/12 tarde.

## 31/12 tarde – rodada sem curso novo (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Links testados por leitura de página (parte em cópia de 15 a 23/12): 50 checkouts (Kiwify e pay.hotmart) abriram com o produto certo, nenhum aviso de indisponível/afiliado inválido. go.hotmart: Office (B90067358R) redireciona ao checkout (302); os outros 7 bloqueados para leitura automática. Home no ar com 61 cursos. Nenhum link quebrado.

## 01/01 manhã – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada (proxy 403) e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 31/12 tarde.

## 01/01 tarde – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada (proxy 403) e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 31/12 tarde.

## 02/01 manhã – rodada sem curso novo e sem teste (na nuvem, sem o Chrome do Genario)
- Sem navegador: nada publicado, pixel não conferido, Calheiro (XMupazdy) e Universo dos Penteados (KFXCQXL8) sem verificação.
- Checkouts (pay.kiwify, pay/go.hotmart) e afillink.com.br bloqueados pela rede da rodada (proxy 403) e pela leitura de páginas (permissão não respondida). Nenhum link testado. Último teste OK: 31/12 tarde.
