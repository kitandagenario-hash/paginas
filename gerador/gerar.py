#!/usr/bin/env python3
"""Gerador da Afil: lê cursos.json e monta as páginas de curso, a vitrine e o sitemap.
Uso: python3 gerador/gerar.py   (rodar na raiz do repositório)
Entradas com "manual": true já têm página feita à mão; entram só na vitrine e no sitemap."""
import json, html, os, re, datetime

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = os.path.join(RAIZ, 'gerador')
SITE = 'https://afillink.com.br/'
cursos = json.load(open(os.path.join(G, 'cursos.json'), encoding='utf-8'))
por_slug = {c['slug']: c for c in cursos}
head_t = open(os.path.join(G, 'molde_head.html'), encoding='utf-8').read()
tail_t = open(os.path.join(G, 'molde_tail.html'), encoding='utf-8').read()
e = lambda s: html.escape(str(s), quote=True)
abs_img = lambda u: u if (not u or u.startswith('http')) else SITE + u
rel_img = lambda u: u if (not u or u.startswith('http')) else '../' + u
AP = os.path.join(G, 'artigos.json')
artigos = json.load(open(AP, encoding='utf-8')) if os.path.exists(AP) else []
eh_ebook = lambda c: c.get('tipo') == 'ebook' or c['slug'].startswith('ebook-')


def migalha(nome, url):
    """BreadcrumbList (Início > página) para o Google mostrar o caminho no resultado."""
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Afil", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": nome, "item": url}]}
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'


def dicas_de(slug):
    return [a for a in artigos if slug in ([a['produto']] + a.get('produtos_extra', []))]


def bloco_dicas(slug):
    """Links das páginas de produto para os artigos que falam do mesmo assunto (link interno para SEO)."""
    ds = dicas_de(slug)
    if not ds:
        return ''
    links = ''.join(f'<a class="rc" href="../{a["slug"]}/"><small>Dica</small><b>{e(a["titulo"])}</b><span>Ler o artigo</span></a>' for a in ds)
    return ('<section class="rel"><div class="wrap"><h2 style="font-size:clamp(24px,3.5vw,34px)">Leia também</h2>'
            f'<div class="rg">{links}</div></div></section>')


def card_rel(slug, origem):
    c = por_slug.get(slug)
    if not c:
        return ''
    return (f'<a class="rc" href="../{slug}/"><small>{e(c["cat"])}</small>'
            f'<b>{e(c["titulo"])}</b><span>{e(c["preco"])}</span></a>')


CSS_CRO = '<style>p.flt,.hero p.flt{font-size:14.5px;font-weight:600;line-height:1.45;margin:16px 0 10px;max-width:40em}.hero p.flt{color:#ece9e2}.box p.flt{color:var(--ink);margin:0 0 14px}.end p.flt{margin:0 auto 14px;color:#1a0b06}.pz{margin:4px 0 14px;line-height:1.2}.pz b{display:block;font-family:Archivo,sans-serif;font-stretch:112%;font-weight:800;font-size:44px;line-height:1.05}.hero .pz b{color:var(--ac)}.pz span{display:block;font-size:16px;font-weight:600;margin-top:2px}.hero .pz span{color:#ece9e2}.end .pz b,.end .pz span{color:#1a0b06}@media(max-width:760px){.pz b{font-size:38px}.hero{padding:22px 0 36px}.hero .wrap{gap:20px}.hero h1{font-size:30px}.hero p{font-size:17px}.hero .ph,.hero img.pi{order:1}}</style>\n'


def filtro(c):
    """Linha de filtro acima de cada botão: deixa claro que é produto pago, o formato, o preço e a garantia (pedido do Genario, 22/12)."""
    if eh_ebook(c):
        partes = ['Acesso imediato', 'E-book digital (PDF)', 'Conteúdo completo e pago']
    else:
        partes = ['Acesso imediato', 'Curso online pago']
        if c.get('certificado'):
            partes.append('Certificado incluso')
        partes.append(f"Garantia de {c.get('garantia', 7)} dias")
    return ' • '.join(partes)


def preco_destaque(c):
    """Preço grande logo acima do botão (pedido do Genario, 22/12: quem clica já sabe quanto custa).
    Usa "filtro_preco" (ex.: "R$ 597 à vista ou 10x de R$ 71,75"); vazio = não mostra (preço a confirmar)."""
    pr = c.get('filtro_preco', '')
    m = re.match(r'(R\$ [\d.,]+)\s*(.*)$', pr)
    if not m:
        return ''
    sub = m.group(2) or (c.get('parcela', '') if eh_ebook(c) else '')
    return f'<div class="pz"><b>{e(m.group(1))}</b>' + (f'<span>{e(sub)}</span>' if sub else '') + '</div>'


def pagina(c):
    url = SITE + c['slug'] + '/'
    link = c['link'] + ('&' if '?' in c['link'] else '?') + 'src=' + c.get('src', c['slug'][:20])
    imgs = ([x for x in (c.get('hero'), c.get('foto2')) if x] or abs_img(c.get('img', '')))
    if eh_ebook(c):
        # ebook próprio: Product (dados de produto para a busca do Google)
        ld = {"@context": "https://schema.org", "@type": "Product", "name": c['titulo'], "description": c['seo_desc'],
              "image": imgs, "brand": {"@type": "Brand", "name": "Afil"}, "category": "Ebook",
              "offers": {"@type": "Offer", "price": f"{c['valor']:.2f}", "priceCurrency": "BRL", "url": url,
                         "availability": "https://schema.org/InStock", "itemCondition": "https://schema.org/NewCondition"}}
    else:
        ld = {"@context": "https://schema.org", "@type": "Course", "name": c['titulo'], "description": c['seo_desc'],
              "inLanguage": "pt-BR", "provider": {"@type": "Organization", "name": c['produtor']}, "image": imgs,
              "offers": {"@type": "Offer", "price": f"{c['valor']:.2f}", "priceCurrency": "BRL", "url": url, "category": "Paid"}}
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faq']]}
    h = (head_t.replace('{{TITLE}}', e(c['seo_titulo'])).replace('{{DESC}}', e(c['seo_desc']))
         .replace('{{URL}}', url).replace('{{OGT}}', e(c['titulo'])).replace('{{IMG}}', e(c.get('hero') or abs_img(c.get('img', ''))))
         .replace('{{LD}}', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' + ('<script type="application/ld+json">' + json.dumps(fq, ensure_ascii=False) + '</script>' if c.get('faq') else '') + migalha(c['titulo'], url))
         .replace('{{DARK}}', c['cor']).replace('{{AC}}', c['ac']).replace('{{AC2}}', c['ac2']))
    if c.get('hero'):
        img = f'<img class="ph" src="{e(c["hero"])}" alt="{e(c.get("alt_hero", c["titulo"]))}" width="1200" height="896" fetchpriority="high" decoding="async">'
    else:
        img = f'<img class="pi" src="{e(rel_img(c["img"]))}" alt="{e(c["titulo"])}" loading="eager" onerror="this.remove()">' if c.get('img') else ''
    shot = ''
    if c.get('foto2'):
        shot = (f'<section class="shot"><div class="wrap"><figure><img src="{e(c["foto2"])}" alt="{e(c.get("alt_foto2", c["titulo"]))}" width="1200" height="896" loading="lazy" decoding="async">'
                f'<figcaption>{e(c.get("legenda", ""))}</figcaption></figure></div></section>')
    dores = ''.join(f'<div><b>{e(a)}</b>{e(b)}</div>' for a, b in c['dores'])
    cols = ''.join(f'<div><h3>{e(t)}</h3><ol>' + ''.join(f'<li>{e(i)}</li>' for i in its) + '</ol></div>' for t, its in c['aprende'])
    inc = ''.join(f'<li>{e(i)}</li>' for i in c['inclui'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c['faq'])
    gal = ''
    if c.get('galeria'):
        gal = '<div class="gal">' + ''.join(f'<img src="{e(u)}" alt="{e(c["titulo"])}" loading="lazy">' for u in c['galeria']) + '</div>'
    plat = c['plat']
    ebook = eh_ebook(c)
    cta = 'Comprar agora'  # todos os botões (pedido do Genario, 22/12)
    pz = preco_destaque(c)
    gar = c.get('garantia', 7)
    flt = f'<p class="flt">{e(filtro(c))}</p>'
    corpo = CSS_CRO + f'''<header class="hero"><div class="wrap"><div>
<h1>{c['h1']}</h1>
<p>{e(c['lead'])}</p>
{flt}{pz}<a class="btn" href="{e(link)}_topo">{e(cta)}</a>
<small>Pagamento seguro pela {plat}</small>
</div>{img}</div></header>
<section><div class="wrap"><h2>{e(c.get('h2_dor', 'Você se reconhece em alguma destas?'))}</h2>{('<p style="font-size:18px;max-width:52em">' + e(c['seo_texto']) + '</p>') if c.get('seo_texto') else ''}<div class="cards">{dores}</div></div></section>
<section class="dk" id="aprender"><div class="wrap"><h2>O que você vai aprender</h2><div class="cols">{cols}</div>{gal}</div></section>
<section id="conteudo"><div class="wrap"><h2>{'O que vem no e-book' if ebook else 'O que vem com a inscrição'}</h2><ul class="ck">{inc}</ul></div></section>
<section class="dk" id="autor"><div class="wrap" style="max-width:860px"><h2>Quem ensina</h2><p style="font-size:19px">{e(c['quem'])}</p></div></section>
{shot}<section class="price" id="garantia"><div class="wrap">
<div class="box"><div style="font-size:18px">{'E-book completo' if ebook else 'Inscrição'}</div><div class="big">{e(c['preco'])}</div><p>{e(c['parcela'])}</p>{flt}<a class="btn" href="{e(link)}_preco">{e(cta)}</a></div>
<div class="seal"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="46" fill="var(--ac)"/><circle cx="50" cy="50" r="36" fill="none" stroke="#111" stroke-width="3"/><text x="50" y="47" text-anchor="middle" font-size="26" font-weight="800" fill="#111" font-family="Archivo,sans-serif">{gar}</text><text x="50" y="66" text-anchor="middle" font-size="12" font-weight="800" fill="#111" font-family="Archivo,sans-serif">DIAS</text></svg>
<div><h2 style="font-size:28px;margin-bottom:.3em">Garantia de {gar} dias</h2>Pediu o reembolso dentro de {gar} dias pela própria {plat}, recebe o valor de volta, sem precisar explicar o motivo.</div></div>
</div></section>
<section class="faq" id="perguntas"><div class="wrap" style="max-width:820px"><h2>Perguntas frequentes</h2>{faq}</div></section>
<section class="end"><div class="wrap"><h2>{e(c['fim'])}</h2>{flt}{pz}<a class="btn" href="{e(link)}_fim">{e(cta)}</a></div></section>
'''
    rels = ''.join(card_rel(s, c['slug']) for s in c.get('rel', []))
    rel_dicas = bloco_dicas(c['slug'])
    rel = ('<section class="rel"><div class="wrap"><h2 style="font-size:clamp(24px,3.5vw,34px)">Quem se interessa por isto também viu</h2>'
           f'<div class="rg">{rels}</div></div></section>') if rels else ''
    t = tail_t.replace('{{PRODUTOR}}', e(c['produtor'])).replace('{{PLAT}}', plat).replace('{{SLUG}}', c['slug']).replace('{{VAL}}', str(c['valor']))
    os.makedirs(os.path.join(RAIZ, c['slug']), exist_ok=True)
    open(os.path.join(RAIZ, c['slug'], 'index.html'), 'w', encoding='utf-8').write(h + corpo + rel + rel_dicas + t)
    # Endereço antigo (link trocado pela regra de SEO): página completa, com canonical para o novo,
    # porque pode estar em anúncio. Fica fora do sitemap.
    if c.get('antigo'):
        os.makedirs(os.path.join(RAIZ, c['antigo']), exist_ok=True)
        open(os.path.join(RAIZ, c['antigo'], 'index.html'), 'w', encoding='utf-8').write(h + corpo + rel + rel_dicas + t)


HOME_FOTO = 'https://cdn.openart.ai/openart-ai/production/2026-12/create-image/caxULmNgMGhq7NDngh79/image_1797217908542_06284795_1797217908778_96d6a103.png'


def secoes():
    """Agrupa os cursos nas áreas da home (gerador/secoes.json). Curso com "secao" usa essa área;
    sem "secao", entra pela "cat"; o que não casar vai para "Mais cursos" (nenhum curso some da home)."""
    defs = json.load(open(os.path.join(G, 'secoes.json'), encoding='utf-8'))
    por_id = {d['id']: d for d in defs}
    por_cat = {cat: d['id'] for d in defs for cat in d.get('cats', [])}
    grupos = {d['id']: [] for d in defs}
    outros = []
    for c in cursos:
        sid = c.get('secao') if c.get('secao') in por_id else por_cat.get(c['cat'])
        (grupos[sid] if sid else outros).append(c)
    lista = [(d, grupos[d['id']]) for d in defs if grupos[d['id']]]
    if outros:
        lista.append(({'id': 'outros', 'nome': 'Mais cursos', 'desc': 'Outros cursos selecionados pela Afil.', 'capa': ''}, outros))
    return lista


def partes_titulo(t):
    """Título do card em duas partes (nome + complemento), para nada ser cortado com reticências (pedido do Genario, 22/12).
    Divide no primeiro ': ' ou ' – '; sem divisor, o título vai inteiro."""
    m = re.match(r'^(.+?)(?::\s+|\s+[–-]\s+)(.+)$', t)
    return (m.group(1), m.group(2)) if m else (t, '')


def card_home(c):
    img = (f'<img src="{e(c["img"])}" alt="{e(c["titulo"])}" width="640" height="360" loading="lazy" decoding="async">' if c.get('img') else '')
    t1, t2 = partes_titulo(c['titulo'])
    st = f'<span class="st">{e(t2)}</span>' if t2 else ''
    return (f'<a class="p" href="{c["slug"]}/"><div class="th" style="background:{e(c["cor"])}">{img}<em>{e(c["cat"])}</em></div>'
            f'<div class="bd"><b>{e(t1)}</b>{st}<span class="pr">{e(c["preco"])}</span><span class="in">{e(c["parcela"])}</span>'
            f'<span class="go">Ver curso</span></div></a>')


def vitrine():
    """Monta a home inteira a partir de gerador/molde_home.html: áreas (secoes.json) com os cards de cada uma.
    Não editar index.html à mão: a próxima rodada do gerador reescreve o arquivo."""
    molde = open(os.path.join(G, 'molde_home.html'), encoding='utf-8').read()
    lista = secoes()
    itens = []
    for d, cs in lista:
        for c in cs:
            itens.append({"s": c['slug'], "c": c['cat'], "g": d['id'], "gn": d['nome'], "t": c['titulo'], "pr": c['preco'],
                          "in": c['parcela'], "col": c['cor'], "k": c.get('busca', ''), "img": c.get('img', '')})
    catbar = ''.join(f'<a href="./#{d["id"]}">{e(d["nome"])}</a>' for d, cs in lista)
    areas = ''
    for d, cs in lista:
        capa = por_slug.get(d.get('capa', '')) or cs[0]
        foto = capa.get('img') or next((x.get('img') for x in cs if x.get('img')), '')
        img = f'<img src="{e(foto)}" alt="" width="640" height="480" loading="lazy" decoding="async">' if foto else ''
        n = len(cs)
        areas += f'<a class="at" href="#{d["id"]}">{img}<span><b>{e(d["nome"])}</b><small>{n} curso{"s" if n > 1 else ""}</small></span></a>'
    secs = ''
    for d, cs in lista:
        n = len(cs)
        secs += (f'<section class="sec" id="{d["id"]}"><div class="wrap"><div class="sh"><h2>{e(d["nome"])}</h2>'
                 f'<span class="n">{n} curso{"s" if n > 1 else ""}</span></div><p class="sd">{e(d.get("desc", ""))}</p>'
                 f'<div class="grid">{"".join(card_home(c) for c in cs)}</div></div></section>\n')
    obj = ''
    pp = os.path.join(G, 'prateleiras.json')
    if os.path.exists(pp):
        prats = json.load(open(pp, encoding='utf-8'))
        if prats:
            links = ''.join(f'<a href="{p["slug"]}/">{e(re.sub(r"<[^>]+>", "", p["h1"]))}</a>' for p in prats)
            obj = (f'<section class="obj"><div class="wrap"><h2>Procurando por objetivo?</h2>'
                   f'<p class="sub">Listas de cursos separadas pelo que você quer resolver.</p><div class="og">{links}</div></div></section>')
    if artigos:
        # Home: no máximo 4 artigos (pedido do Genario, 17/12). Os outros ficam só em /dicas/ e no sitemap, para a busca orgânica.
        links = ''.join(f'<a href="{a["slug"]}/">{e(a["titulo"])}</a>' for a in artigos[:4])
        obj += (f'<section class="obj"><div class="wrap"><h2>Dicas e tutoriais</h2>'
                f'<p class="sub">Respostas para o que mais se procura, com o passo a passo. <a href="dicas/">Ver todas as dicas</a></p><div class="og">{links}</div></div></section>')
    h = (molde.replace('{{HERO_IMG}}', HOME_FOTO).replace('{{N_CURSOS}}', str(len(itens))).replace('{{N_AREAS}}', str(len(lista)))
         .replace('{{CATBAR}}', catbar).replace('{{AREAS}}', areas).replace('{{SECOES}}', secs).replace('{{OBJ}}', obj)
         .replace('{{P}}', json.dumps(itens, ensure_ascii=False).replace('</', '<\\/')))
    open(os.path.join(RAIZ, 'index.html'), 'w', encoding='utf-8').write(h)


def sitemap():
    hoje = datetime.date.today().isoformat()
    pp = os.path.join(G, 'prateleiras.json')
    prats = [p['slug'] + '/' for p in json.load(open(pp, encoding='utf-8'))] if os.path.exists(pp) else []
    urls = [''] + [c['slug'] + '/' for c in cursos] + prats + (['dicas/'] + [a['slug'] + '/' for a in artigos] if artigos else []) + ['privacidade/']
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
           ''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{hoje}</lastmod></url>\n' for u in urls) + '</urlset>\n')
    open(os.path.join(RAIZ, 'sitemap.xml'), 'w').write(xml)


def dicas_manuais():
    """Páginas feitas à mão ("manual": true) também ganham o bloco "Leia também" (entre marcadores, refeito a cada rodada)."""
    for c in cursos:
        if not c.get('manual'):
            continue
        f = os.path.join(RAIZ, c['slug'], 'index.html')
        if not os.path.exists(f):
            continue
        s_ = open(f, encoding='utf-8').read()
        s_ = re.sub(r'<!--dicas-->.*?<!--/dicas-->', '', s_, flags=re.S)
        b = bloco_dicas(c['slug'])
        if b and '<footer' in s_:
            i = s_.index('<footer')
            css = ('<style>.rg{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:16px}.rc{display:flex;flex-direction:column;gap:6px;'
                   'background:var(--card,#fff);border:1px solid var(--line,#ddd);border-radius:12px;padding:18px;text-decoration:none;color:inherit}.rc b{font-size:19px}.rc span{font-weight:600}</style>')
            s_ = s_[:i] + '<!--dicas-->' + css + b + '<!--/dicas-->' + s_[i:]
        open(f, 'w', encoding='utf-8').write(s_)


def sem_foto():
    """Cursos que ainda não têm as 3 fotos obrigatórias (topo, resultado e capa da vitrine)."""
    return [c['slug'] for c in cursos if not (c.get('hero') and c.get('foto2') and c.get('img'))]


if __name__ == '__main__':
    import sys
    faltam = sem_foto()
    if faltam and '--sem-foto' not in sys.argv:
        print('PARADO: curso sem foto. Gere as fotos antes de publicar (passo "Fotos" em gerador/fila.md):')
        for s_ in faltam:
            print('  -', s_)
        sys.exit(1)
    # Regra de SEO (25/12): frase idêntica no link, título, H1 e descrição; sem frases repetidas. Ver regra_seo.py.
    import regra_seo
    _pp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prateleiras.json')
    regra_seo.checar_todos(artigos, cursos + (json.load(open(_pp, encoding='utf-8')) if os.path.exists(_pp) else []))
    n = 0
    for c in cursos:
        if not c.get('manual'):
            pagina(c); n += 1
    vitrine(); sitemap()
    if artigos:
        import artigos as art_mod
        art_mod.gerar_todos()
    dicas_manuais()
    print(f'{n} páginas geradas, vitrine com {len(cursos)} cursos')
