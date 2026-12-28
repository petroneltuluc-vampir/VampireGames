const PIPS = {
  H: '<path d="M0 8.7C-3 5-9.2 1.6-9.2-3.2-9.2-6.6-6.7-8.6-4.4-8.6-2.2-8.6-.7-7.2 0-5.2.7-7.2 2.2-8.6 4.4-8.6 6.7-8.6 9.2-6.6 9.2-3.2 9.2 1.6 3 5 0 8.7Z"/>',
  D: '<path d="M0-9.8Q3.2-4 7.6 0 3.2 4 0 9.8-3.2 4-7.6 0-3.2-4 0-9.8Z"/>',
  S: '<path d="M0-9.2C3-5 9.2-1.6 9.2 3 9.2 6 7 7.6 4.8 7.6 3 7.6 1.6 6.6.9 5.2 1.1 7.6 1.9 8.9 3.4 9.6H-3.4C-1.9 8.9-1.1 7.6-.9 5.2-1.6 6.6-3 7.6-4.8 7.6-7 7.6-9.2 6-9.2 3-9.2-1.6-3-5 0-9.2Z"/>',
  C: '<path d="M0-9.4A4.4 4.4 0 0 1 3.5-2.4 4.5 4.5 0 1 1 1 4.6C1.1 7.4 1.9 8.9 3.4 9.6H-3.4C-1.9 8.9-1.1 7.4-1 4.6A4.5 4.5 0 1 1-3.5-2.4 4.4 4.4 0 0 1 0-9.4Z"/>',
};
const PAL = {
  H: { ink: '#c4142b', a: '#d22b3c', d: '#7f0f20', l: '#ff9c97', bg: '#fde6e0', eye: '#ffd34d' },
  D: { ink: '#c4142b', a: '#ee7a2c', d: '#94380f', l: '#ffd09a', bg: '#fff0d8', eye: '#4fe3ff' },
  S: { ink: '#16181d', a: '#3557b7', d: '#15265c', l: '#9dbcff', bg: '#e4ebfc', eye: '#7df0ff' },
  C: { ink: '#16181d', a: '#1f8f6a', d: '#0c4735', l: '#8fe3bf', bg: '#def4e8', eye: '#d6ff5c' },
};
const M1 = '#f1f4f7', M2 = '#c3ccd5', M3 = '#87939f', LN = '#232b35', GOLD = '#f2bd3c', GOLD2 = '#b87a12';
const O = `stroke="${LN}" stroke-width=".9" stroke-linejoin="round" stroke-linecap="round"`, NF = 'fill="none"';
const pipAt = (s, x, y, k, col, flip) => `<g transform="translate(${x} ${y})${flip ? ' rotate(180)' : ''} scale(${k})" fill="${col || PAL[s].ink}">${PIPS[s]}</g>`;
const eyeAt = (x, y, r, c) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#1a222c" ${O}/><circle cx="${x}" cy="${y}" r="${r * .62}" fill="${c}"/><circle cx="${x - r * .22}" cy="${y - r * .25}" r="${r * .22}" fill="#fff"/>`;
const gear = (x, y, r, n, c, hole) => {
  let d = '';
  for (let i = 0; i < n * 4; i++) { const a = (i - .5) * Math.PI / (n * 2), q = i % 4 < 2 ? r : r * .76; d += `${i ? 'L' : 'M'}${(x + q * Math.cos(a)).toFixed(2)} ${(y + q * Math.sin(a)).toFixed(2)}`; }
  return `<path d="${d}Z" fill="${c}" ${O}/>` + (hole ? `<circle cx="${x}" cy="${y}" r="${r * .36}" fill="${hole}" ${O}/>` : '');
};
const spark = (x, y, r, c) => `<path d="M${x} ${y - r}L${x + r * .28} ${y - r * .28} ${x + r} ${y} ${x + r * .28} ${y + r * .28} ${x} ${y + r} ${x - r * .28} ${y + r * .28} ${x - r} ${y} ${x - r * .28} ${y - r * .28}Z" fill="${c}"/>`;

/* A court card shows the top half of the robot twice, once upside down. Head around y 36, chest to y 73. */
function king(s) {
  const p = PAL[s];
  let g = '';
  // what he holds
  if (s === 'H') g += `<path d="M73 73V26" stroke="${LN}" stroke-width="3.4"/><path d="M73 73V26" stroke="${GOLD}" stroke-width="1.8"/>${gear(73, 24, 6.4, 8, GOLD, p.a)}`;
  if (s === 'D') g += `<path d="M73.5 73V30" stroke="${LN}" stroke-width="3.4"/><path d="M73.5 73V30" stroke="${M2}" stroke-width="1.8"/><path d="M73.5 17L79 25 73.5 33 68 25Z" fill="${p.eye}" ${O}/><path d="M73.5 17V33M68 25H79" stroke="#fff" stroke-width=".6"/>`;
  if (s === 'S') g += `<path d="M73.5 73V28" stroke="${LN}" stroke-width="3.6"/><path d="M73.5 73V28" stroke="${M3}" stroke-width="2"/><path d="M70 28V22.5L67.5 18.5V24Q67.5 30 73.5 30 79.5 30 79.5 24V18.5L77 22.5V28" fill="${M2}" ${O}/>`;
  if (s === 'C') g += `<path d="M73.5 73V30" stroke="${LN}" stroke-width="3.4"/><path d="M73.5 73V30" stroke="#a8703a" stroke-width="1.9"/><circle cx="73.5" cy="24.5" r="6" fill="${p.l}" ${O}/><path d="M73.5 30V20M73.5 27L70 23M73.5 25L77 21.5" stroke="${p.d}" stroke-width="1" ${NF}/>`;
  // robe, armour, collar
  g += `<path d="M22 75Q22 56 35 52L50 49 65 52Q78 56 78 75Z" fill="${p.a}" ${O}/><path d="M22 75Q22 64 27 58L36 75ZM78 75Q78 64 73 58L64 75Z" fill="${p.d}" ${O}/>`;
  g += `<path d="M39 75L36 53 50 49 64 53 61 75Z" fill="${M2}" ${O}/><path d="M39 75L36 53 43 51 45 75Z" fill="${M1}"/><path d="M40 70H60" stroke="${M3}" stroke-width=".8"/>`;
  g += `<circle cx="50" cy="64" r="6.4" fill="${p.d}" ${O}/><circle cx="50" cy="64" r="5" fill="#fff"/>${pipAt(s, 50, 64.1, .4)}`;
  g += `<path d="M29 55Q50 44 71 55L68 59.5Q50 50 32 59.5Z" fill="#fff" ${O}/>` + [35, 42.5, 50, 57.5, 65].map((x, i) => `<circle cx="${x}" cy="${[55.2, 52.4, 51.5, 52.4, 55.2][i]}" r="1" fill="${LN}"/>`).join('');
  // hand on the staff
  g += `<rect x="69.4" y="57" width="8.4" height="7.2" rx="2.4" fill="${M1}" ${O}/><path d="M69.8 59.4H77.4M69.8 61.8H77.4" stroke="${M3}" stroke-width=".7"/>`;
  // head
  g += `<rect x="45.5" y="44" width="9" height="7" fill="${M3}" ${O}/>`;
  const hw = { H: 5, D: 3, S: 2, C: 8 }[s];
  g += `<rect x="35.6" y="33" width="4" height="8" rx="1.6" fill="${p.a}" ${O}/><rect x="60.4" y="33" width="4" height="8" rx="1.6" fill="${p.a}" ${O}/>`;
  g += `<rect x="38.6" y="26" width="22.8" height="21" rx="${hw}" fill="${M1}" ${O}/><path d="M55 26.6H${61 - hw / 3}V46H55Z" fill="${M2}"/>`;
  if (s === 'H') g += eyeAt(44.8, 34, 3, p.eye) + eyeAt(55.2, 34, 3, p.eye) + `<path d="M41 29.6L48 31M59 29.6L52 31" stroke="${LN}" stroke-width="1.4"/>`;
  if (s === 'D') g += `<rect x="41" y="31" width="18" height="6" rx="3" fill="#1a222c" ${O}/><rect x="43" y="32.6" width="5.4" height="2.8" rx="1.4" fill="${p.eye}"/><rect x="51.6" y="32.6" width="5.4" height="2.8" rx="1.4" fill="${p.eye}"/>`;
  if (s === 'S') g += `<path d="M41 32L48.4 34.4 47.6 37.2H42ZM59 32L51.6 34.4 52.4 37.2H58Z" fill="${p.eye}" ${O}/>`;
  if (s === 'C') g += eyeAt(45, 34.2, 2.6, p.eye) + `<circle cx="55.4" cy="34.2" r="4.2" fill="none" stroke="${GOLD2}" stroke-width="1.3"/>` + eyeAt(55.4, 34.2, 2.9, p.eye) + `<path d="M59.4 35.6Q62.4 40 60.6 46" stroke="${GOLD2}" stroke-width=".7" ${NF}/>`;
  // beards: pipes, grille, plates, cables
  if (s === 'H') g += [40, 44, 48, 52, 56].map((x, i) => `<rect x="${x}" y="40" width="4" height="${[8, 11, 13, 11, 8][i]}" rx="1.9" fill="${i % 2 ? GOLD : '#e3a52a'}" ${O}/>`).join('');
  if (s === 'D') g += `<path d="M40 40H60L58 50 50 55 42 50Z" fill="${M3}" ${O}/><path d="M42 43H58M42.6 46H57.4M44 49H56M46 40V52M50 40V54M54 40V52" stroke="${M1}" stroke-width=".8"/>`;
  if (s === 'S') g += `<path d="M39 40H61L57 49 53 47.4 50 56 47 47.4 43 49Z" fill="#39424e" ${O}/><path d="M43 42.4L50 45 57 42.4" stroke="${M2}" stroke-width=".9" ${NF}/>`;
  if (s === 'C') g += `<g stroke="${LN}" stroke-width="3.4" stroke-linecap="round" ${NF}><path d="M42 41Q38 48 43 50M46.6 42Q43 50 47 54M50 42V55.4M53.4 42Q57 50 53 54M58 41Q62 48 57 50"/></g><g stroke="#e9862f" stroke-width="2" stroke-linecap="round" ${NF}><path d="M42 41Q38 48 43 50M46.6 42Q43 50 47 54M50 42V55.4M53.4 42Q57 50 53 54M58 41Q62 48 57 50"/></g>`;
  g += `<path d="M44 40.6Q50 37.6 56 40.6" stroke="${LN}" stroke-width="1.6" ${NF}/>`;
  // crowns
  const base = `<rect x="37.6" y="23.4" width="24.8" height="4.4" rx="1.4" fill="${GOLD}" ${O}/><circle cx="43" cy="25.6" r="1.1" fill="${p.a}"/><circle cx="50" cy="25.6" r="1.3" fill="${p.eye}"/><circle cx="57" cy="25.6" r="1.1" fill="${p.a}"/>`;
  g += { H: `<path d="M38 24L35.6 15 43 20 50 12.6 57 20 64.4 15 62 24Z" fill="${GOLD}" ${O}/>`,
    D: `<path d="M38 24V16H42V19.6H48V14.4H52V19.6H58V16H62V24Z" fill="${GOLD}" ${O}/>`,
    S: `<path d="M38 24L38.6 14 44 21 46.6 13 50 20 53.4 13 56 21 61.4 14 62 24Z" fill="${M2}" ${O}/>`,
    C: `<path d="M38 24Q36 15.6 43 17 45 13 50 13 55 13 57 17 64 15.6 62 24Z" fill="${p.a}" ${O}/><path d="M50 13V24M43 17Q44 20 43.6 24M57 17Q56 20 56.4 24" stroke="${GOLD}" stroke-width="1.2" ${NF}/>` }[s] + base;
  if (s === 'S') g = g.replace(base, base.replace(GOLD, M2));
  return g;
}
function queen(s) {
  const p = PAL[s], hair = { H: ['#8e1f63', '#d65aa0'], D: ['#a34a12', '#ffb35c'], S: ['#2a2f63', '#7d8df0'], C: ['#0f5a55', '#5fd6c4'] }[s];
  const cable = (d, w = 4) => `<path d="${d}" stroke="${LN}" stroke-width="${w + 1.5}" stroke-linecap="round" ${NF}/><path d="${d}" stroke="${hair[0]}" stroke-width="${w}" stroke-linecap="round" ${NF}/><path d="${d}" stroke="${hair[1]}" stroke-width="${w * .3}" stroke-linecap="round" ${NF}/>`;
  let g = '';
  // hair behind the head, made of cables
  if (s === 'H') g += cable('M42 22Q31 27 33.4 47', 5) + cable('M58 22Q69 27 66.6 47', 5) + cable('M44 20Q35 28 38 46', 5) + cable('M56 20Q65 28 62 46', 5);
  if (s === 'D') g += `<circle cx="35.4" cy="24.4" r="6.8" fill="${hair[0]}" ${O}/><circle cx="64.6" cy="24.4" r="6.8" fill="${hair[0]}" ${O}/><path d="M31.6 24.4a3.8 3.8 0 1 1 3.8 3.8M60.8 24.4a3.8 3.8 0 1 1 3.8 3.8" stroke="${hair[1]}" stroke-width="1.4" ${NF}/>` + cable('M40 24Q37 32 38.6 40', 4) + cable('M60 24Q63 32 61.4 40', 4);
  if (s === 'S') g += cable('M43 21Q28 30 34 44T30 62', 4.6) + cable('M57 21Q72 30 66 44T70 62', 4.6) + cable('M45 20Q34 30 39 44T36 58', 4.6) + cable('M55 20Q66 30 61 44T64 58', 4.6);
  if (s === 'C') g += cable('M43 22Q34 28 36 38', 4.6) + cable('M57 22Q66 28 64 38', 4.6) + [[36, 41], [35.4, 47], [35.8, 53], [36.8, 58.6]].map(([x, y], i) => `<ellipse cx="${x}" cy="${y}" rx="${4.2 - i * .4}" ry="3.6" fill="${i % 2 ? hair[1] : hair[0]}" ${O}/><ellipse cx="${100 - x}" cy="${y}" rx="${4.2 - i * .4}" ry="3.6" fill="${i % 2 ? hair[1] : hair[0]}" ${O}/>`).join('');
  // gown with big round sleeves and a jewelled bodice
  g += `<path d="M24 75Q23 60 33 57L43 54H57L67 57Q77 60 76 75Z" fill="${p.a}" ${O}/><path d="M24 75Q23 60 33 57 40 60 38 75ZM76 75Q77 60 67 57 60 60 62 75Z" fill="${p.d}" ${O}/><path d="M28 75Q27.6 66 32 61.4M72 75Q72.4 66 68 61.4" stroke="${p.l}" stroke-width="1" ${NF}/>`;
  g += `<path d="M41 57Q50 63 59 57L58 75H42Z" fill="${p.l}" ${O}/><path d="M50 60.4V75M42.4 66Q50 70 57.6 66" stroke="${p.d}" stroke-width=".7" ${NF}/>`;
  // neck rings and collar
  g += `<rect x="46.6" y="45" width="6.8" height="10" fill="${M2}" ${O}/><path d="M46.6 48H53.4M46.6 51H53.4" stroke="${GOLD2}" stroke-width="1.2"/>`;
  g += { H: `<path d="M35 59Q38 51 45 52.6L50 57.4 55 52.6Q62 51 65 59L57 58.4 50 62.6 43 58.4Z" fill="#fff" ${O}/>`,
    D: [38, 42, 46, 50, 54, 58, 62].map((x, i) => `<circle cx="${x}" cy="${[56.4, 57.6, 58.6, 59, 58.6, 57.6, 56.4][i]}" r="2.5" fill="${i % 2 ? GOLD : '#fff'}" ${O}/>`).join(''),
    S: `<path d="M36 60L38 50.6 44.6 56 50 61 55.4 56 62 50.6 64 60 50 65Z" fill="${M2}" ${O}/><path d="M38 50.6L42 60M62 50.6L58 60" stroke="${p.a}" stroke-width=".9"/>`,
    C: `<path d="M37 58.6Q39 52.6 43 57 45 53 50 58.4 55 53 57 57 61 52.6 63 58.6 57 62.6 50 61.6 43 62.6 37 58.6Z" fill="${p.l}" ${O}/>` }[s];
  g += `<circle cx="50" cy="62.4" r="2.6" fill="${p.eye}" ${O}/>`;
  // face: smooth porcelain metal
  g += `<path d="M39.4 32Q39.4 21.6 50 21.6T60.6 32Q60.6 41 55 45.4 50 48.4 45 45.4 39.4 41 39.4 32Z" fill="${M1}" ${O}/><path d="M56 23.4Q60 26.4 60 32 60 40.6 54.6 45 58 38 56 23.4Z" fill="${M2}" opacity=".8"/>`;
  g += `<circle cx="42.8" cy="39" r="1.8" fill="${p.l}"/><circle cx="57.2" cy="39" r="1.8" fill="${p.l}"/>`;
  const lash = `<path d="M40.8 32L39.2 30.4M42.2 30.4L41.2 28.4M59.2 32L60.8 30.4M57.8 30.4L58.8 28.4" stroke="${LN}" stroke-width="1"/>`;
  if (s === 'S') g += `<path d="M41.4 34.4Q45 30 48.4 34.4 45 36.6 41.4 34.4ZM51.6 34.4Q55 30 58.6 34.4 55 36.6 51.6 34.4Z" fill="#1a222c" ${O}/><circle cx="45" cy="33.8" r="1.4" fill="${p.eye}"/><circle cx="55" cy="33.8" r="1.4" fill="${p.eye}"/>` + lash;
  else if (s === 'C') g += eyeAt(45, 34, 2.9, p.eye) + `<path d="M51.8 34.4Q55 31.4 58.2 34.4" stroke="${LN}" stroke-width="1.5" ${NF}/>` + lash;
  else g += eyeAt(45, 34, 2.9, p.eye) + eyeAt(55, 34, 2.9, p.eye) + lash;
  g += `<path d="M47.6 41Q50 39.8 52.4 41 50 44 47.6 41Z" fill="${p.a}" stroke="${p.d}" stroke-width=".6"/><path d="M50 36V38.4" stroke="${M3}" stroke-width=".9"/>`;
  // fringe and crown
  g += { H: cable('M41 28Q44 20.6 54 21.6', 3.4) + cable('M59 28.4Q58.6 23.6 52 22', 3), D: cable('M41 27.4Q46 23.6 50 21.4 54 23.6 59 27.4', 3), S: cable('M50 21Q44 24 41 30', 3.2) + cable('M50 21Q56 24 59 30', 3.2), C: cable('M41 29Q42 21.6 50 21.4 58 21.6 59 29', 3.4) }[s];
  g += { H: `<path d="M41 20.6L39.6 14.6 45 17.4 50 11.6 55 17.4 60.4 14.6 59 20.6Q50 17.6 41 20.6Z" fill="${GOLD}" ${O}/>${pipAt('H', 50, 16.4, .19, p.a)}`,
    D: `<path d="M41 21Q50 15 59 21L58 17.4 54 17.6 50 11.8 46 17.6 42 17.4Z" fill="${GOLD}" ${O}/><circle cx="50" cy="16.4" r="1.4" fill="${p.eye}"/>`,
    S: `<path d="M40.4 21Q50 13.6 59.6 21" stroke="${LN}" stroke-width="3.4" ${NF}/><path d="M40.4 21Q50 13.6 59.6 21" stroke="${M2}" stroke-width="2" ${NF}/><path d="M50 10L52.4 15.6 50 19 47.6 15.6Z" fill="${p.eye}" ${O}/>`,
    C: gear(43, 18.4, 3.6, 7, GOLD, '#fff') + gear(57, 18.4, 3.6, 7, GOLD, '#fff') + gear(50, 15.8, 4.6, 8, p.l, p.a) }[s];
  // what she holds: a flower of gears, a fan, a crescent mirror, a small bird
  g += `<path d="M69 75Q72 68 71.6 62" stroke="${LN}" stroke-width="5.4" stroke-linecap="round" ${NF}/><path d="M69 75Q72 68 71.6 62" stroke="${M1}" stroke-width="3.8" stroke-linecap="round" ${NF}/>`;
  g += { H: `<path d="M72 63V47" stroke="#2f8f58" stroke-width="1.8"/><path d="M72 56Q77 55 77.6 51 73 51 72 56Z" fill="#3fae6d" ${O}/>${gear(72, 43.4, 5.6, 7, p.l, GOLD)}`,
    D: `<path d="M71.6 62L62.4 47Q71 40.6 79.4 47Z" fill="${p.l}" ${O}/><path d="M71.6 62L66.6 44.4M71.6 62V43M71.6 62L76 44.4" stroke="${p.d}" stroke-width=".8"/>`,
    S: `<path d="M72 63V54" stroke="${LN}" stroke-width="2.6"/><circle cx="72" cy="47.6" r="6.4" fill="${M2}" ${O}/><circle cx="72" cy="47.6" r="4.6" fill="${p.eye}"/><path d="M69.6 49.6L74.4 45" stroke="#fff" stroke-width="1.1"/>`,
    C: `<path d="M66 54Q66 47.6 71.6 47.6 77.4 47.6 77 54 76 59 71 59 66.6 58.6 66 54Z" fill="${GOLD}" ${O}/><path d="M69 53Q73 50.6 76.4 54.6 72 57.4 69 53Z" fill="${GOLD2}"/><path d="M66.6 51.4L63 52.6 66.2 54Z" fill="#e9862f" ${O}/><circle cx="68.8" cy="50.8" r="1.1" fill="#1a222c"/><path d="M71.6 47.6V44.4" stroke="${LN}" stroke-width=".9"/><circle cx="71.6" cy="43.8" r="1.1" fill="${p.a}"/>` }[s];
  g += `<circle cx="71.6" cy="62.4" r="3" fill="${M1}" ${O}/>`;
  return g;
}
function jack(s) {
  const p = PAL[s];
  let g = '';
  // over his shoulder: big spanner, banner, telescope, lute
  if (s === 'H') g += `<g transform="rotate(24 72 48)"><rect x="70.2" y="28" width="4.4" height="48" rx="1.6" fill="${M2}" ${O}/><path d="M67 27Q66 19 70.6 17.6V23.6H74.2V17.6Q78.8 19 77.8 27 74.6 31 70.2 31Z" fill="${M2}" ${O}/></g>`;
  if (s === 'D') g += `<path d="M73 75V17" stroke="${LN}" stroke-width="3"/><path d="M73 75V17" stroke="#a8703a" stroke-width="1.5"/><path d="M72 18Q64 15 57 19 60 23 57 27 64 24 72 28Z" fill="${p.a}" ${O}/>${pipAt('D', 66, 21.6, .28, '#fff')}`;
  if (s === 'S') g += `<g transform="rotate(38 70 50)"><rect x="66.6" y="40" width="7" height="22" rx="1" fill="${GOLD2}" ${O}/><rect x="65.6" y="28" width="9" height="13" rx="1" fill="${GOLD}" ${O}/><rect x="64.6" y="25.4" width="11" height="3.6" rx="1.2" fill="${p.eye}" ${O}/></g>`;
  // coat
  g += `<path d="M24 75Q24 58 36 54.6L50 51 64 54.6Q76 58 76 75Z" fill="${p.a}" ${O}/><path d="M50 52L42 54 45 75H55L58 54Z" fill="${M1}" ${O}/>`;
  g += { H: `<path d="M45 61H55M45.4 66H54.6M45.6 71H54.4" stroke="${GOLD2}" stroke-width="1.5"/>`, D: `<path d="M50 56L54 60 50 64 46 60ZM50 65L54 69 50 73 46 69Z" fill="${p.a}" ${O}/>`,
    S: `<path d="M44.8 58L55 64M44.8 64L55.2 70" stroke="${p.a}" stroke-width="2.2"/>`, C: `<circle cx="50" cy="60" r="1.5" fill="${GOLD}" ${O}/><circle cx="50" cy="66" r="1.5" fill="${GOLD}" ${O}/><circle cx="50" cy="72" r="1.5" fill="${GOLD}" ${O}/>` }[s];
  g += `<path d="M26.4 70Q27 62 34 58.6 38.6 62 37.6 70ZM73.6 70Q73 62 66 58.6 61.4 62 62.4 70Z" fill="${M2}" ${O}/><circle cx="32.4" cy="65.6" r="1.1" fill="${M3}"/><circle cx="67.6" cy="65.6" r="1.1" fill="${M3}"/>`;
  if (s === 'C') g += `<g transform="rotate(-32 60 66)"><ellipse cx="56" cy="67" rx="10" ry="7" fill="#c98544" ${O}/><circle cx="56" cy="67" r="2.6" fill="#4a2a10"/><rect x="65" y="65" width="19" height="3.4" fill="#8a5426" ${O}/><path d="M50 66.2H84M50 67.6H84" stroke="#fff3d6" stroke-width=".4"/></g>`;
  // scarf
  g += `<path d="M38 54Q50 47.6 62 54 61 59 50 59.4 39 59 38 54Z" fill="${p.d}" ${O}/><path d="M42 54.6Q50 51.6 58 54.6" stroke="${p.l}" stroke-width="1" ${NF}/>`;
  // head: a round, friendly helmet
  g += `<circle cx="36.8" cy="38" r="3.2" fill="${p.a}" ${O}/><circle cx="63.2" cy="38" r="3.2" fill="${p.a}" ${O}/>`;
  g += `<path d="M37.6 37Q37.6 25 50 25T62.4 37V42Q62.4 50.4 50 50.4T37.6 42Z" fill="${M1}" ${O}/><path d="M56 26.4Q61.6 29.6 61.6 37V42Q61.4 47.6 55 49.4 59 40 56 26.4Z" fill="${M2}" opacity=".85"/>`;
  g += `<rect x="40" y="32.6" width="20" height="10" rx="5" fill="#1a222c" ${O}/>`;
  g += { H: `<circle cx="45.4" cy="37.6" r="2.5" fill="${p.eye}"/><circle cx="54.6" cy="37.6" r="2.5" fill="${p.eye}"/>`, D: `<path d="M43 38.8Q45.4 35 47.8 38.8M52.2 38.8Q54.6 35 57 38.8" stroke="${p.eye}" stroke-width="1.9" stroke-linecap="round" ${NF}/>`,
    S: `<rect x="43.6" y="36.4" width="4" height="2.8" fill="${p.eye}"/><rect x="52.4" y="36.4" width="4" height="2.8" fill="${p.eye}"/>`, C: `<circle cx="45.4" cy="37.6" r="2.5" fill="${p.eye}"/><path d="M52 37.6H57.2" stroke="${p.eye}" stroke-width="1.9" stroke-linecap="round"/>` }[s];
  g += { H: `<path d="M46.4 46Q50 48.4 53.6 46" stroke="${LN}" stroke-width="1.2" ${NF}/>`, D: `<path d="M45.6 45.4Q50 50 54.4 45.4Z" fill="#fff" ${O}/>`, S: `<path d="M46.6 46.6H53.4M48.2 45.4V47.8M50 45.4V47.8M51.8 45.4V47.8" stroke="${LN}" stroke-width=".9"/>`, C: `<circle cx="50" cy="46.6" r="1.5" fill="${LN}"/>` }[s];
  // hats
  g += { H: `<path d="M36 30Q38 19 50 19 61 19 64 28.6 50 23.6 36 30Z" fill="${p.a}" ${O}/><path d="M59 22Q66 11 74 14.6 71 23 62 26" fill="${GOLD}" ${O}/><path d="M61 23.6Q67 17.6 72 16" stroke="${GOLD2}" stroke-width=".8" ${NF}/>`,
    D: `<path d="M35.6 29.6L44 16.4Q50 19 60 15 64.6 22 64 29.6 50 23.6 35.6 29.6Z" fill="${p.d}" ${O}/><path d="M36 29Q50 23 64 29L63.6 25.8Q50 20.6 37.8 26Z" fill="${GOLD}" ${O}/><path d="M44 16.4L40 11.6" stroke="${LN}" stroke-width="1.1"/><circle cx="39.6" cy="11.4" r="1.7" fill="${p.eye}" ${O}/>`,
    S: `<path d="M34 28.6Q34.6 21 50 20.4 65.4 21 66 28.6 50 23.4 34 28.6Z" fill="${p.a}" ${O}/><path d="M41 21.8Q43 14.6 50 14.6T59 21.8Q50 19.6 41 21.8Z" fill="${p.d}" ${O}/><circle cx="50" cy="13.6" r="2" fill="${p.eye}" ${O}/>`,
    C: `<path d="M36.4 29Q40 15 60 17.6 71 20 69 27 62 22.6 58 25 48 22 36.4 29Z" fill="${p.a}" ${O}/><path d="M36.4 29Q48 22 62 26" stroke="${p.d}" stroke-width="2" ${NF}/>${pipAt('C', 45, 21.8, .28, GOLD)}` }[s];
  return g;
}
function courtArt(s, r) {
  const p = PAL[s], fig = r === 11 ? jack(s) : r === 12 ? queen(s) : king(s), id = 'c' + s + r;
  const traces = `<g stroke="${p.a}" stroke-width=".7" opacity=".4" ${NF}><path d="M21 30H27L31 26V17M21 44H26L30 40M79 37H75M79 50L75 54M24 14V20L28 24"/></g><g fill="${p.a}" opacity=".5"><circle cx="30.4" cy="39.4" r="1.1"/><circle cx="28.4" cy="24.4" r="1.1"/></g>`;
  const half = `<g clip-path="url(#${id})">${traces}${fig}</g>`;
  return `<defs><clipPath id="${id}"><rect x="20.6" y="8.6" width="58.8" height="63.9"/></clipPath></defs><rect x="20" y="8" width="60" height="129" rx="3" fill="${p.bg}"/>` +
    half + `<g transform="rotate(180 50 72.5)">${half}</g>` +
    `<rect x="20" y="70.6" width="60" height="3.8" fill="${GOLD}" ${O}/>` + [26, 34, 42, 58, 66, 74].map(x => `<circle cx="${x}" cy="72.5" r=".9" fill="${GOLD2}"/>`).join('') + gear(50, 72.5, 5, 8, GOLD, p.a) +
    `<rect x="20" y="8" width="60" height="129" rx="3" fill="none" stroke="${p.ink}" stroke-width="1.1"/>`;
}
const SPOTS = { 2: [[50, 28], [50, 117]], 3: [[50, 28], [50, 72.5], [50, 117]], 4: [[30, 28], [70, 28], [30, 117], [70, 117]], 5: [[30, 28], [70, 28], [50, 72.5], [30, 117], [70, 117]], 6: [[30, 28], [70, 28], [30, 72.5], [70, 72.5], [30, 117], [70, 117]],
  7: [[30, 28], [70, 28], [50, 50], [30, 72.5], [70, 72.5], [30, 117], [70, 117]], 8: [[30, 28], [70, 28], [50, 50], [30, 72.5], [70, 72.5], [50, 95], [30, 117], [70, 117]],
  9: [[32, 25], [68, 25], [32, 56.5], [68, 56.5], [50, 72.5], [32, 88.5], [68, 88.5], [32, 120], [68, 120]], 10: [[32, 25], [68, 25], [50, 40.5], [32, 56.5], [68, 56.5], [32, 88.5], [68, 88.5], [50, 104.5], [32, 120], [68, 120]] };
function aceArt(s) {
  const p = PAL[s], ey = { H: 66, D: 71, S: 76, C: 78 }[s], dx = s === 'D' ? 5.6 : 7.4;
  return gear(50, 72.5, 32, 16, p.bg) + `<circle cx="50" cy="72.5" r="22.6" fill="#fffdf7" ${O}/>` +
    `<path d="M50 ${s === 'H' ? 55 : 46}V37" stroke="${LN}" stroke-width="1.6"/><circle cx="50" cy="35.6" r="3" fill="${GOLD}" ${O}/>` +
    pipAt(s, 50, 72.5, 2.45) + eyeAt(50 - dx, ey, s === 'D' ? 3.8 : 4.6, p.eye) + eyeAt(50 + dx, ey, s === 'D' ? 3.8 : 4.6, p.eye) +
    (s === 'S' || s === 'C' ? '' : `<path d="M45.6 ${ey + 8}Q50 ${ey + 11.6} 54.4 ${ey + 8}" stroke="#fff" stroke-width="1.6" stroke-linecap="round" ${NF}/>`);
}
function cardSVG(c) {
  const s = suitOf(c), r = rankOf(c), p = PAL[s];
  const ix = `<text x="${r === 10 ? 10.6 : 10.4}" y="21.6" text-anchor="middle" font-family="Georgia,'Noto Serif','Times New Roman',serif" font-weight="700" font-size="19"${r === 10 ? ' textLength="16" lengthAdjust="spacingAndGlyphs"' : ''} fill="${p.ink}">${RANKNAME[r]}</text>${pipAt(s, 10.4, 31.6, .68)}`;
  const art = r <= 10 ? SPOTS[r].map(([x, y]) => pipAt(s, x, y, .98, null, y > 73)).join('') : r === 14 ? aceArt(s) : courtArt(s, r);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 145" preserveAspectRatio="none"><rect width="100" height="145" fill="#fffdf7"/>${art}${ix}<g transform="rotate(180 50 72.5)">${ix}</g></svg>`;
}
