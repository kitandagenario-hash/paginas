"""Regra de SEO do Genario (25/12/2026), obrigatória em toda página indexada (curso, ebook, artigo, prateleira).

1. A mesma frase de busca, idêntica, fica no link (slug), no título, no H1 e na descrição.
2. O título começa pela frase e segue com um complemento que diz qual pergunta a página responde
   (ex.: "Unha de gel descolando: causas e como evitar | Afil").
3. A descrição e o primeiro parágrafo (artigos) começam pela frase e respondem direto, sem abrir com outra pergunta.
4. Páginas de venda, ebooks e artigos não podem ter títulos parecidos entre si: use um termo parecido que também tenha busca.
5. O termo é escolhido no Google Trends, pelo que está em alta.

Cada item dos JSON tem o campo "frase". O build para se alguma regra mecânica falhar."""
import re, unicodedata

def norm(s):
    s = unicodedata.normalize('NFD', re.sub(r'<[^>]+>', '', s).lower()).encode('ascii', 'ignore').decode()
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s).split())

def slugify(f):
    return norm(f).replace(' ', '-')

PARADAS = set('a o as os de da do das dos e em no na nos nas para com por um uma que como sem ao 2026 2027 seu sua curso cursos'.split())

def palavras(f):
    return set(norm(f).split()) - PARADAS

def checar(item, artigo=False):
    s, f = item['slug'], item.get('frase')
    erros = []
    if not f:
        return [f'{s}: falta o campo "frase"']
    nf = norm(f)
    if slugify(f) != s: erros.append(f'{s}: link diferente da frase "{f}"')
    t = item.get('seo_titulo', '')
    if not norm(t).startswith(nf): erros.append(f'{s}: título não começa com a frase')
    if len(t) > 62 or not t.endswith(' | Afil'): erros.append(f'{s}: título longo ou sem " | Afil"')
    d = item.get('seo_desc', '')
    if nf not in norm(d): erros.append(f'{s}: descrição sem a frase')
    if len(d) > 158: erros.append(f'{s}: descrição com mais de 158 caracteres')
    if nf not in norm(item.get('h1', '')): erros.append(f'{s}: H1 sem a frase')
    if artigo:
        if not norm(d).startswith(nf): erros.append(f'{s}: descrição do artigo não começa com a frase')
        if not norm(item.get('lead', '')).startswith(nf): erros.append(f'{s}: 1º parágrafo não começa com a frase')
    return erros

def checar_todos(itens_artigo, outros):
    erros = []
    for i in outros: erros += checar(i)
    for a in itens_artigo: erros += checar(a, artigo=True)
    todos = list(outros) + list(itens_artigo)
    vistos = {}
    for i in todos:
        if not i.get('frase'): continue
        k = frozenset(palavras(i['frase']))
        if k in vistos: erros.append(f'{i["slug"]}: frase igual à de {vistos[k]} (títulos parecidos)')
        vistos[k] = i['slug']
    if erros:
        raise SystemExit('Regra de SEO quebrada:\n' + '\n'.join(erros))
