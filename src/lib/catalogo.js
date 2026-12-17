// Catálogo de demos: todas as demos da rede, em qualquer site. Só o texto é exclusivo de cada site.
import extra from '../data/demos-extra.json';
import { jogos } from './site.js';
export const hacksaw = jogos.map((j) => ({ slug: j.slug, nome: j.nome, estudio: j.estudio, rtp: j.rtp, vol: j.volatilidade }));
export const extras = extra;
export const todos = [...extra, ...hacksaw];
