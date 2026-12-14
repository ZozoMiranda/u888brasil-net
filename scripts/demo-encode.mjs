import fs from 'node:fs';

const jogos = JSON.parse(fs.readFileSync(new URL('../src/data/jogos.json', import.meta.url)));
const k = 53;
const enc = (s) => Buffer.from([...s].map((ch) => String.fromCharCode(ch.charCodeAt(0) ^ k)).join(''), 'latin1').toString('base64');

const H1 = 'static-live.hacksawgaming.com';
const H2 = 'www.demoslotsfun.com';
const shuffle = (arr, seed) => {
  const a = [...arr];
  let x = seed;
  for (let i = a.length - 1; i > 0; i--) { x = (x * 9301 + 49297) % 233280; const j = Math.floor((x / 233280) * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
};

const b = [], c = [], e = [], s = [], n = {};
jogos.forEach((j, i) => {
  const fb = new URL(j.demoFallback);
  if (fb.hostname !== H2) throw new Error('host de fallback inesperado: ' + j.slug);
  s.push(j.slug);
  n[j.slug] = j.nome;
  b.push(enc(`${j.gameId}/${j.version}/index.html`));
  e.push(enc(fb.pathname.slice(1)));
  const params = [
    'language=pt', 'channel=@', `gameid=${j.gameId}`, 'mode=2', 'token=demo', 'lobbyurl=',
    'currency=BRL', 'partner=demo', 'env=https://rgs-demo.hacksawgaming.com/api', `_r=${(i * 7 + 3) % 10}`,
  ];
  c.push(enc(shuffle(params, 17 + i * 31).join('&')));
});

const dir = new URL('../src/demo/', import.meta.url);
fs.mkdirSync(dir, { recursive: true });
const w = (f, body) => fs.writeFileSync(new URL(f, dir), body + '\n');
w('k.ts', `const k = ${k};\nexport const x = (d: string) => atob(d).split('').map((ch) => String.fromCharCode(ch.charCodeAt(0) ^ k)).join('');`);
w('a.ts', `export const a = ${JSON.stringify([enc(H1.replace(/\./g, '~')), enc(H2.replace(/\./g, '~'))])};`);
w('b.ts', `export const b = ${JSON.stringify(b)};`);
w('c.ts', `export const c = ${JSON.stringify(c)};`);
w('e.ts', `export const e = ${JSON.stringify(e)};`);
w('s.ts', `export const s = ${JSON.stringify(s)};\nexport const n: Record<string, string> = ${JSON.stringify(n)};`);
w('mount.ts', `import { x } from './k';
import { a } from './a';
import { b } from './b';
import { c } from './c';
import { e } from './e';
import { s, n } from './s';

const h = (i: number) => x(a[i]).replace(/~/g, '.');

export const has = (id: string) => s.indexOf(id) > -1;
export const name = (id: string) => n[id];
export function build(id: string, ch: string) {
  const i = s.indexOf(id);
  return \`https://\${h(0)}/\${x(b[i])}?\${x(c[i]).replace('@', ch)}\`;
}
export function alt(id: string) {
  const i = s.indexOf(id);
  return \`https://\${h(1)}/\${x(e[i])}\`;
}`);
console.log('demo: ' + s.length + ' jogos');
