"""Docs novos da Lara (16/12) -> páginas de u888brasil.net e u888play.org.
Uso: python3 -I scripts/build_novos.py <pasta_txt>"""
import json, sys, pathlib
SRC = pathlib.Path(sys.argv[1])
code = (pathlib.Path(__file__).parent / 'build_content.py').read_text().split('arts = json.load')[0]
g = {'__file__': str(pathlib.Path(__file__).parent / 'build_content.py')}
sys.argv = ['x', '/dev/null']; exec(code, g)
OUT = pathlib.Path(__file__).resolve().parent.parent / 'src' / 'data' / 'jogosnet'
# ajustes de conformidade (Portaria SPA/MF 1.231/2024): sem promessa de ganho, horário pagante só para desmentir
FIX = {
 'aviator': [
  ('META DESCRIPTION: Veja como jogar e ganhar no Aviator: regras, cash out, aposta dupla, demo, RTP e hacks.', 'META DESCRIPTION: Aviator, o jogo do aviãozinho: regras, cash out, aposta dupla, RTP de 97%, demo e por que hacks e sinais não funcionam.'),
  ('H1: Aviator: Como Jogar o Jogo do Aviãozinho, Regras, Cash Out e Estratégias Reais', 'H1: Aviator: Como Jogar o Jogo do Aviãozinho, Regras, Cash Out e Gestão de Risco'),
  ('H2: Como jogar Aviator e ganhar sempre?', 'H2: Dá para ganhar sempre no Aviator? Não'),
  ('H3: Como jogar Aviator e ganhar sempre?', 'H3: Dá para ganhar sempre no Aviator?')],
 'fortune-rabbit': [
  ('Fortune Spins, símbolos de prêmio e horário pagante.', 'Fortune Spins, símbolos de prêmio e o mito do horário pagante.'),
  ('H2: Quais São os Horários Pagantes do Fortune Rabbit?', 'H2: Existem horários pagantes no Fortune Rabbit? Não'),
  ('H3: Como fazer o coelho pagar?', 'H3: Como o coelho paga os prêmios?')],
 'ratinho': [
  ('ganho máximo e horário pagante e demo.', 'ganho máximo, demo e o mito do horário pagante.'),
  ('H2: Quais São os Horários Pagantes no Ratinho Sortudo?', 'H2: Existem horários pagantes no Ratinho Sortudo? Não'),
  ('H2: Como Jogar o Ratinho Sortudo Dicas', 'H2: Como jogar o Ratinho Sortudo: passo a passo')],
 'apostas': [], 'zeus': [],
}
PAGES = [  # arquivo, site, slug, tipo, demo
 ('apostas', 'brasil', '', 'home', None),
 ('aviator', 'brasil', 'aviator', 'artigo', None),
 ('fortune-rabbit', 'brasil', 'fortune-rabbit', 'jogo', 'fortune-rabbit'),
 ('zeus', 'play', '', 'home', 'gates-of-olympus'),
 ('ratinho', 'play', 'ratinho-sortudo', 'jogo', 'ratinho-sortudo'),
]
for f, site, slug, tipo, demo in PAGES:
    txt = open(SRC / f'{f}.txt', encoding='utf-8-sig').read()
    for a, b in FIX[f]:
        assert a in txt, (f, a); txt = txt.replace(a, b)
    meta, blocks = g['parse'](txt)
    secs = g['sections'](blocks)
    d = {'site': site, 'slug': slug, 'tipo': tipo, 'demo': demo, 'meta': meta, 'secoes': secs}
    if f == 'aviator': d['og'] = '/img/og/og-aviator.webp'
    d['nome'] = {'apostas': 'Apostas online passo a passo', 'aviator': 'Aviator', 'fortune-rabbit': 'Fortune Rabbit', 'zeus': 'Slots de Zeus', 'ratinho': 'Ratinho Sortudo'}[f]
    (OUT / f'{site}-{slug or "home"}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    print(site, slug or 'home', tipo, len(meta.get('title', '')), meta.get('title'), '|', [s['h2'] for s in secs])

# Tabelas de 3 colunas cujo 1º cabeçalho veio vazio no doc: reconstrói a partir do texto bruto.
T3 = [  # arquivo, saída, cabeçalho bruto (1ª linha), cabeçalhos finais, nº de linhas de cabeçalho no bruto, início do parágrafo seguinte
 ('apostas', 'brasil-home', 'MODALIDADE', ['Modalidade', 'Como funciona', 'Ponto de atenção'], 2, 'Cada modalidade funciona'),
 ('apostas', 'brasil-home', 'O QUE SIGNIFICA?', ['Termo', 'O que significa', 'Exemplo prático'], 2, 'H2: Como saber se uma bet'),
 ('aviator', 'brasil-aviator', 'COMO FUNCIONA', ['Estilo', 'Como funciona', 'O que esperar'], 2, 'A escolha entre esses estilos'),
]
import re
for f, out, h0, head, nh, end in T3:
    L = [l.strip() for l in open(SRC / f'{f}.txt', encoding='utf-8-sig').read().replace('\r', '').split('\n') if l.strip()]
    i = L.index(h0); j = next(k for k in range(i, len(L)) if L[k].startswith(end))
    cells = [g['clean'](x) for x in L[i + nh:j]]
    if f == 'apostas' and h0 == 'MODALIDADE': pass
    rows = [cells[k:k + 3] for k in range(0, len(cells), 3)]
    assert all(len(r) == 3 for r in rows), (f, rows)
    p = OUT / f'{out}.json'; d = json.loads(p.read_text())
    for s in d['secoes']:
        bl = s['blocks']; txt = [json.dumps(b, ensure_ascii=False) for b in bl]
        a = next((k for k, t in enumerate(txt) if g['clean'](L[i + nh]) in t or h0.title() in t or h0 in t), None)
        if a is None: continue
        e = next((k for k in range(a, len(bl)) if bl[k].get('x', '').startswith(end.replace('H2: ', ''))), len(bl))
        s['blocks'] = bl[:a] + [{'t': 'table', 'head': head, 'rows': rows}] + bl[e:]
        print('tabela', out, head[1], len(rows), 'blocos', a, e); break
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')

# Fortune Rabbit x Fortune Tiger: a comparação estava dentro do FAQ (o FAQ só renderiza perguntas e respostas). Vira seção própria.
L = [l.strip() for l in open(SRC / 'fortune-rabbit.txt', encoding='utf-8-sig').read().replace('\r', '').split('\n') if l.strip()]
q = L.index('H3: Fortune Rabbit é melhor que Fortune Tiger?'); i = L.index('CARACTERÍSTICA', q); j = next(k for k in range(i, len(L)) if L[k].startswith('O Rabbit tem'))
cells = [g['clean'](x) for x in L[i + 3:j]]
rows = [cells[k:k + 3] for k in range(0, len(cells), 3)]; assert all(len(r) == 3 for r in rows)
p = OUT / 'brasil-fortune-rabbit.json'; d = json.loads(p.read_text())
k = next(n for n, x in enumerate(d['secoes']) if x['h2'] and 'Perguntas' in x['h2'])
faq = d['secoes'][k]['blocks']
a = next(n for n, b in enumerate(faq) if b['t'] == 'h3' and 'Fortune Tiger' in b['x'])
e = next(n for n in range(a + 1, len(faq)) if faq[n]['t'] == 'h3')
intro = faq[a + 1]['x'] if faq[a + 1]['t'] == 'p' else ''
fim = next((b['x'] for b in faq[a:e] if b['t'] == 'p' and b['x'].startswith('O Rabbit tem')), '')
d['secoes'][k]['blocks'] = faq[:a] + faq[e:]
d['secoes'].insert(k, {'h2': 'Fortune Rabbit ou Fortune Tiger?', 'blocks': [{'t': 'p', 'x': intro}, {'t': 'table', 'head': ['Característica', 'Fortune Rabbit', 'Fortune Tiger'], 'rows': rows}, {'t': 'p', 'x': fim}]})
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
print('rabbit x tiger', len(rows), intro[:60], '|', fim[:50])
