"""Converte os docs da Lara (txt) em páginas do u888jogos.net. Uso: python3 -I scripts/build_jogosnet.py <pasta_txt>"""
import json, sys, pathlib
SRC = pathlib.Path(sys.argv[1])
code = (pathlib.Path(__file__).parent / 'build_content.py').read_text().split('arts = json.load')[0]
g = {'__file__': str(pathlib.Path(__file__).parent / 'build_content.py')}
sys.argv = ['x', '/dev/null']; exec(code, g)
OUT = pathlib.Path(__file__).resolve().parent.parent / 'src' / 'data' / 'jogosnet'
PAGES = [  # arquivo, slug, tipo, demo
    ('como-jogar-slots', '', 'home', None),
    ('wild-bandito', 'wild-bandito', 'jogo', 'wild-bandito'),
    ('sweet-bonanza', 'sweet-bonanza', 'jogo', 'sweet-bonanza'),
    ('dragon-hatch', 'dragon-hatch', 'jogo', 'dragon-hatch'),
    ('free-spins', 'slots-com-free-spins', 'artigo', None),
]
for f, slug, tipo, demo in PAGES:
    meta, blocks = g['parse'](open(SRC / f'{f}.txt', encoding='utf-8-sig').read())
    secs = g['sections'](blocks)
    d = {'slug': slug, 'tipo': tipo, 'demo': demo, 'meta': meta, 'secoes': secs}
    (OUT / f'{slug or "home"}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    print(slug or 'home', tipo, meta.get('title'), '|', [s['h2'] for s in secs][:12])
