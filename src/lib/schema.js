import { SITE } from './site.js';
export const faqLd = (items) => ({ '@type': 'FAQPage', mainEntity: items.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })) });
export const crumbLd = (items) => ({ '@type': 'BreadcrumbList', itemListElement: items.map(([n, h], i) => ({ '@type': 'ListItem', position: i + 1, name: n, item: SITE.url + h })) });
export const howToLd = (name, totalTime, steps) => ({ '@type': 'HowTo', name, totalTime, step: steps.map(([n, t], i) => ({ '@type': 'HowToStep', position: i + 1, name: n, text: t })) });
export const itemListLd = (jogos) => ({ '@type': 'ItemList', name: 'Slots com demo grátis', itemListElement: jogos.map((j, i) => ({ '@type': 'ListItem', position: i + 1, url: `${SITE.url}${SITE.jogosBase}${j.slug}/`, name: j.nome })) });
export const gameLd = (j, url) => ({ '@type': 'VideoGame', name: j.nome, url, genre: 'Slot online', gamePlatform: ['Web', 'Mobile'], datePublished: String(j.ano), publisher: { '@type': 'Organization', name: j.estudio }, image: SITE.url + `/img/jogos/${j.slug}.webp`, inLanguage: 'pt-BR' });
