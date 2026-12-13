import { SITES, affFor, GUIA } from './sites.mjs';
import jogos from '../data/jogos.json';
import editorial from '../data/editorial.json';
export const SITE = SITES[import.meta.env.SITE_ID || 'guia'];
export const AFF = affFor(SITE.id);
export { GUIA, jogos, editorial };
export const isGuia = SITE.id === 'guia';
export const contaUrl = (p) => (isGuia ? p : GUIA + p);
export const abs = (p) => SITE.url + p;
export const demoUrl = (j, channel = 'desktop') =>
  `https://static-live.hacksawgaming.com/${j.gameId}/${j.version}/index.html?language=pt&channel=${channel}&gameid=${j.gameId}&mode=2&token=demo&lobbyurl=&currency=BRL&partner=demo&env=https://rgs-demo.hacksawgaming.com/api`;
