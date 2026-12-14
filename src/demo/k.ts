const k = 53;
export const x = (d: string) => atob(d).split('').map((ch) => String.fromCharCode(ch.charCodeAt(0) ^ k)).join('');
