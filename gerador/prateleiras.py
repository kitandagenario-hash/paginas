#!/usr/bin/env python3
"""Páginas de prateleira (dor -> lista de cursos) para busca orgânica.
Uso: python3 gerador/prateleiras.py   (depois do gerar.py; o gerar.py já inclui as prateleiras no sitemap)"""
import json, html, os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = os.path.join(RAIZ, 'gerador')
SITE = 'https://afillink.com.br/'
cursos = {c['slug']: c for c in json.load(open(os.path.join(G, 'cursos.json'), encoding='utf-8'))}
prats = json.load(open(os.path.join(G, 'prateleiras.json'), encoding='utf-8'))
head_t = open(os.path.join(G, 'molde_head.html'), encoding='utf-8').read()
tail_t = open(os.path.join(G, 'molde_tail.html'), encoding='utf-8').read()
e = lambda s: html.escape(str(s), quote=True)

CSS = ('<style>.pg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,280px),1fr));gap:18px}'
       '.pc{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;text-decoration:none;color:var(--ink)}'
       '.pc:hover,.pc:focus-visible{border-color:var(--ac);outline:none}.pc .th{aspect-ratio:16/9;background:var(--dark)}.pc img{display:block;width:100%;height:100%;object-fit:cover}'
       '.pc .bd{padding:16px;display:flex;flex-direction:column;gap:6px;flex:1}.pc small{color:var(--mut)}.pc b{font-size:18px;line-height:1.25}.pc .pr{font-weight:800;font-size:20px}'
       '.pc .go{margin-top:auto;font-weight:700;color:var(--ac2)}</style>')


def card(s):
    c = cursos.get(s)
    if not c:
        return ''
    src = c.get('img', '') if str(c.get('img', '')).startswith('http') else '../' + str(c.get('img', ''))
    img = f'<img src="{e(src)}" alt="{e(c["titulo"])}" width="640" height="360" loading="lazy" decoding="async">' if c.get('img') else ''
    return (f'<a class="pc" href="../{s}/"><div class="th">{img}</div><div class="bd"><small>{e(c["cat"])}</small>'
            f'<b>{e(c["titulo"])}</b><span class="pr">{e(c["preco"])}</span><span>{e(c["parcela"])}</span><span class="go">Ver curso →</span></div></a>')


def pagina(p):
    url = SITE + p['slug'] + '/'
    lista = [s for s in p['cursos'] if s in cursos]
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": p['seo_titulo'],
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + s + '/', "name": cursos[s]['titulo']} for i, s in enumerate(lista)]}
    capa = next((cursos[s].get('hero') or cursos[s].get('img') for s in lista if cursos[s].get('hero') or cursos[s].get('img')), '')
    h = (head_t.replace('{{TITLE}}', e(p['seo_titulo'])).replace('{{DESC}}', e(p['seo_desc'])).replace('{{URL}}', url)
         .replace('{{OGT}}', e(p['seo_titulo'])).replace('{{IMG}}', e(capa))
         .replace('{{LD}}', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' + CSS)
         .replace('{{DARK}}', p['cor']).replace('{{AC}}', p['ac']).replace('{{AC2}}', p['ac2']))
    corpo = (f'<header class="hero"><div class="wrap" style="display:block"><h1>{p["h1"]}</h1><p>{e(p["lead"])}</p></div></header>'
             f'<section><div class="wrap"><p style="font-size:18px;max-width:52em">{e(p["texto"])}</p>'
             f'<div class="pg">{"".join(card(s) for s in lista)}</div></div></section>')
    t = (tail_t.replace('{{PRODUTOR}}', 'cada produtor indicado na página do curso').replace('{{PLAT}}', 'Hotmart ou Kiwify')
         .replace('{{SLUG}}', p['slug']).replace('{{VAL}}', '0'))
    os.makedirs(os.path.join(RAIZ, p['slug']), exist_ok=True)
    open(os.path.join(RAIZ, p['slug'], 'index.html'), 'w', encoding='utf-8').write(h + corpo + t)
    return len(lista)


if __name__ == '__main__':
    import regra_seo
    regra_seo.checar_todos([], prats)
    for p in prats:
        print(p['slug'], pagina(p), 'cursos')
