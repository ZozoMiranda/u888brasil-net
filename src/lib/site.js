import { SITES, affFor, GUIA } from './sites.mjs';
import jogos from '../data/jogos.json';
import editorial from '../data/editorial.json';
export const SITE = SITES[import.meta.env.SITE_ID || 'guia'];
export const AFF = affFor(SITE.id);
export { GUIA, jogos, editorial };
export const isGuia = SITE.id === 'guia';
export const contaUrl = (p) => (isGuia ? p : GUIA + p);
export const abs = (p) => SITE.url + p;
