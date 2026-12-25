#!/usr/bin/env python3
"""Artigos (dicas) da Afil: lê gerador/artigos.json e monta /<slug>/ de cada artigo e a lista /dicas/.
Roda sozinho pelo gerar.py (no fim). Também pode rodar direto: python3 gerador/artigos.py
Cada artigo responde uma busca real pela dor do leitor e leva para a página do produto (link interno),
nunca direto ao checkout. O botão da oferta usa a classe "oft" (não "btn") para não contar como clique de compra."""
import json, html, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = os.path.join(RAIZ, 'gerador')
SITE = 'https://afillink.com.br/'
e = lambda s: html.escape(str(s), quote=True)

CSS = ('<style>.art{max-width:760px;margin:auto;padding:0 20px}.art p,.art li{font-size:18px;line-height:1.65}.art h2{font-size:clamp(26px,3.6vw,34px);margin-top:1.4em}'
       '.art ol,.art ul{padding-left:24px}.art li{margin:6px 0}.meta{color:#aaa69d;font-size:14px;margin-top:10px}'
       '.dica{background:var(--card);border-left:5px solid var(--ac);border-radius:8px;padding:14px 18px;margin:22px 0}'
       '.pr{background:#0d0f11;color:#f1efe9;border-radius:10px;padding:16px 18px;white-space:pre-wrap;font:15px/1.55 ui-monospace,Menlo,monospace;overflow-x:auto}'
       '.of{display:grid;grid-template-columns:minmax(0,180px) minmax(0,1fr);gap:20px;align-items:center;background:var(--card);border:2px solid var(--ac);border-radius:14px;padding:20px;margin:30px 0}'
       '.of img{width:100%;height:auto;border-radius:10px;display:block}.of b{display:block;font-size:20px;margin-bottom:6px}.of p{margin:0 0 12px;font-size:17px}'
       '.oft{display:inline-block;background:var(--ac);color:#1a0b06;font-weight:800;text-decoration:none;padding:13px 22px;border-radius:8px;min-height:44px}'
       '.oft:hover,.oft:focus-visible{background:var(--ac2);outline:3px solid var(--ink);outline-offset:2px}.of small{display:block;margin-top:8px;color:var(--mut)}'
       '.hero .ah{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:14px}'
       '@media(max-width:600px){.of{grid-template-columns:minmax(0,1fr)}}</style>')


def carregar():
    cursos = {c['slug']: c for c in json.load(open(os.path.join(G, 'cursos.json'), encoding='utf-8'))}
    artigos = json.load(open(os.path.join(G, 'artigos.json'), encoding='utf-8'))
    head_t = open(os.path.join(G, 'molde_head.html'), encoding='utf-8').read()
    tail_t = open(os.path.join(G, 'molde_tail.html'), encoding='utf-8').read()
    return cursos, artigos, head_t, tail_t


def img_abs(u):
    return u if (not u or u.startswith('http')) else SITE + u


def oferta(c, texto):
    c.setdefault('plat', 'plataforma do produtor')
    img = img_abs(c.get('img') or c.get('hero', ''))
    tipo = 'o ebook' if c['slug'].startswith('ebook-') else 'o curso'
    tag = (f'<img src="{e(img)}" alt="{e(c["titulo"])}" width="640" height="360" loading="lazy" decoding="async">' if img else '')
    return (f'<aside class="of">{tag}'
            f'<div><b>{e(c["titulo"])}</b><p>{e(texto)}</p>'
            f'<a class="oft" href="../{c["slug"]}/">Ver {tipo}: {e(c["preco"])}</a>'
            f'<small>Pagamento pela {e(c["plat"])} · Garantia de 7 dias</small></div></aside>')


def bloco(b, cursos, art):
    k, v = b[0], (b[1] if len(b) > 1 else None)
    if k == 'h2':
        return f'<h2>{e(v)}</h2>'
    if k == 'p':
        return f'<p>{e(v)}</p>'
    if k in ('ul', 'ol'):
        itens = ''
        for i in v:
            if isinstance(i, list):
                itens += f'<li><b>{e(i[0])}</b> {e(i[1])}</li>'
            else:
                itens += f'<li>{e(i)}</li>'
        return f'<{k}>{itens}</{k}>'
    if k == 'links':
        itens = ''.join(f'<li><a href="../{e(sl)}/"><b>{e(lb)}</b></a> {e(tx)}</li>' for lb, sl, tx in v)
        return f'<ul>{itens}</ul>'
    if k == 'dica':
        return f'<p class="dica">{e(v)}</p>'
    if k == 'prompt':
        return f'<pre class="pr">{e(v)}</pre>'
    if k == 'oferta':
        slug = v or art['produto']
        c = cursos.get(slug)
        if not c:
            return ''
        texto = b[2] if len(b) > 2 else art['oferta_texto']
        return oferta(c, texto)
    raise ValueError('bloco desconhecido: ' + k)


def pagina(a, cursos, head_t, tail_t):
    prod = cursos[a['produto']]
    url = SITE + a['slug'] + '/'
    img = img_abs(a.get('img') or prod.get('hero') or prod.get('img', ''))
    prod.setdefault('ac', '#f28c00'); prod.setdefault('ac2', '#d97a00'); prod.setdefault('cor', '#111827')
    prod.setdefault('plat', 'plataforma do produtor'); prod.setdefault('produtor', 'o produtor indicado na página do curso')
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": a['titulo'], "description": a['seo_desc'],
           "image": [img], "datePublished": a['data'], "dateModified": a.get('atualizado', a['data']), "inLanguage": "pt-BR",
           "author": {"@type": "Organization", "name": "Afil", "url": SITE},
           "publisher": {"@type": "Organization", "name": "Afil", "logo": {"@type": "ImageObject", "url": SITE + "icon-512.png"}},
           "mainEntityOfPage": url},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Afil", "item": SITE},
              {"@type": "ListItem", "position": 2, "name": "Dicas", "item": SITE + "dicas/"},
              {"@type": "ListItem", "position": 3, "name": a['titulo'], "item": url}]}]
    if a.get('faq'):
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a['faq']]})
    lds = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
    h = (head_t.replace('{{TITLE}}', e(a['seo_titulo'])).replace('{{DESC}}', e(a['seo_desc'])).replace('{{URL}}', url)
         .replace('{{OGT}}', e(a['titulo'])).replace('{{IMG}}', e(img)).replace('{{LD}}', lds + CSS)
         .replace('{{DARK}}', prod['cor']).replace('{{AC}}', prod['ac']).replace('{{AC2}}', prod['ac2']))
    data_br = '/'.join(reversed(a.get('atualizado', a['data']).split('-')))
    topo = (f'<header class="hero"><div class="wrap"><div><h1>{a["h1"]}</h1><p>{e(a["lead"])}</p>'
            f'<p class="meta">Dicas da Afil · atualizado em {data_br}</p></div>'
            f'<img class="ah" src="{e(img)}" alt="{e(a.get("alt") or prod.get("alt_hero") or a["titulo"])}" width="1200" height="896" fetchpriority="high" decoding="async"></div></header>')
    corpo = ''.join(bloco(b, cursos, a) for b in a['corpo'])
    faq = ''
    if a.get('faq'):
        faq = ('<section class="faq"><div class="art"><h2>Perguntas frequentes</h2>' +
               ''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in a['faq']) + '</div></section>')
    fim = f'<section><div class="art">{oferta(prod, a["oferta_texto"])}<p><a href="../dicas/">Ver mais dicas</a> · <a href="../">Ver todos os cursos e ebooks</a></p></div></section>'
    t = (tail_t.replace('{{PRODUTOR}}', e(prod['produtor'])).replace('{{PLAT}}', prod['plat'])
         .replace('{{SLUG}}', a['slug']).replace('{{VAL}}', '0'))
    os.makedirs(os.path.join(RAIZ, a['slug']), exist_ok=True)
    open(os.path.join(RAIZ, a['slug'], 'index.html'), 'w', encoding='utf-8').write(
        h + topo + f'<section><div class="art">{corpo}</div></section>' + faq + fim + t)


def indice(artigos, cursos, head_t, tail_t):
    url = SITE + 'dicas/'
    desc = 'Dicas e tutoriais da Afil: respostas passo a passo para o que mais se procura em receitas, IA, carro, obra e idiomas.'
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Dicas da Afil",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + a['slug'] + '/', "name": a['titulo']} for i, a in enumerate(artigos)]}
    h = (head_t.replace('{{TITLE}}', 'Dicas e tutoriais passo a passo | Afil').replace('{{DESC}}', e(desc)).replace('{{URL}}', url)
         .replace('{{OGT}}', 'Dicas e tutoriais da Afil').replace('{{IMG}}', e(SITE + 'icon-512.png'))
         .replace('{{LD}}', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' + CSS)
         .replace('{{DARK}}', '#111827').replace('{{AC}}', '#f28c00').replace('{{AC2}}', '#d97a00'))
    itens = ''.join(f'<a class="rc" href="../{a["slug"]}/"><small>{e(cursos[a["produto"]]["cat"])}</small><b>{e(a["titulo"])}</b><span>{e(a["lead"])}</span></a>' for a in artigos)
    corpo = (f'<header class="hero"><div class="wrap" style="display:block"><h1>Dicas e <span>tutoriais</span></h1>'
             f'<p>Respostas diretas para o que mais se procura, com o passo a passo e o material certo para ir além.</p></div></header>'
             f'<section><div class="wrap"><div class="rg">{itens}</div></div></section>')
    t = (tail_t.replace('{{PRODUTOR}}', 'cada produtor indicado na página do produto').replace('{{PLAT}}', 'Hotmart ou Kiwify')
         .replace('{{SLUG}}', 'dicas').replace('{{VAL}}', '0'))
    os.makedirs(os.path.join(RAIZ, 'dicas'), exist_ok=True)
    open(os.path.join(RAIZ, 'dicas', 'index.html'), 'w', encoding='utf-8').write(h + corpo + t)


def gerar_todos():
    cursos, artigos, head_t, tail_t = carregar()
    import regra_seo
    regra_seo.checar_todos(artigos, [])
    for a in artigos:
        assert len(a['seo_titulo']) <= 62 and len(a['seo_desc']) <= 158, ('título ou descrição longos', a['slug'])
        assert a['produto'] in cursos, ('produto não existe', a['slug'])
        assert a['slug'] not in cursos, ('slug igual a produto', a['slug'])
        pagina(a, cursos, head_t, tail_t)
    indice(artigos, cursos, head_t, tail_t)
    print(f'{len(artigos)} artigos e a lista /dicas/ gerados')


if __name__ == '__main__':
    gerar_todos()
