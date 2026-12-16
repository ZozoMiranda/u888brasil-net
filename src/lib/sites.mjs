
export const SITES = {
  guia: {
    id: 'guia', url: 'https://guiau888.com', ga: 'G-ECERCC68WX', dominio: 'guiau888.com', nome: 'Guia U888',
    jogosBase: '/jogos/', jogosLabel: 'Jogos',
    og: '/img/og/og-guia-u888.webp',
    nav: [['Cadastro', '/cadastro/'], ['Depósito', '/deposito/'], ['Saque PIX', '/saque-pix/'], ['Bônus', '/bonus/'], ['Jogos', '/jogos/'], ['FAQ', '/#faq']],
  },
  mundo: {
    id: 'mundo', url: 'https://mundou888.com', ga: 'G-6ZQV5FMYMZ', dominio: 'mundou888.com', nome: 'Mundo U888',
    jogosBase: '/slots/', jogosLabel: 'Slots',
    og: '/img/og/og-mundo-u888.webp',
    nav: [['Slots', '/slots/'], ['Design', '/design/'], ['Demos grátis', '/#demos'], ['Como avaliar', '/#avaliar'], ['FAQ', '/#faq']],
  },
  jogos: {
    id: 'jogos', url: 'https://u888jogos.net', ga: 'G-6G348Y8T37', dominio: 'u888jogos.net', nome: 'Jogos U888',
    jogosBase: '/', jogosLabel: 'Jogos',
    og: '/img/og/og-jogos-u888.webp',
    nav: [['Wild Bandito', '/wild-bandito/'], ['Sweet Bonanza', '/sweet-bonanza/'], ['Dragon Hatch', '/dragon-hatch/'], ['Free spins', '/slots-com-free-spins/'], ['Jogo responsável', '/jogo-responsavel/']],
  },
};
// páginas de conta vivem no Guia; o Mundo aponta para lá
export const GUIA = 'https://guiau888.com';

// link comercial: u888.com com UTM de origem por domínio (trocar por link de afiliado com sub-ID quando houver)
export const affFor = (id) => `https://u888.com/?utm_source=${{ guia: 'guiau888', mundo: 'mundou888', jogos: 'u888jogos' }[id]}&utm_medium=seo&utm_campaign=editorial`;
