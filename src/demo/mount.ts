import { x } from './k';
import { a, hi } from './a';
import { b } from './b';
import { c } from './c';
import { e } from './e';
import { s, n } from './s';

const h = (i: number) => x(a[i]).replace(/~/g, '.');

export const has = (id: string) => s.indexOf(id) > -1;
export const name = (id: string) => n[id];
export function build(id: string, ch: string) {
  const i = s.indexOf(id);
  return `https://${h(hi[i])}/${x(b[i])}?${x(c[i]).replace('@', ch)}`;
}
export function alt(id: string) {
  const i = s.indexOf(id);
  return `https://${h(1)}/${x(e[i])}`;
}
