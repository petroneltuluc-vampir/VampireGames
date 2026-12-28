/* ================= the deck =================
   Drawn here from scratch, with the four Bavarian suits: acorn, leaf, heart and bell.
   Unter wear lederhosen, Ober a coat or a dirndl, kings sit on a throne - and all of them are
   robots. The aces are robot pigs, because Bavarians call the ace "Sau". */
const PAL = {
  E: { ink: '#7a4a12', a: '#a8702a', d: '#5c360c', l: '#f0c98a', bg: '#fbeed6', eye: '#ffd34d' },
  G: { ink: '#1c7a37', a: '#2f9a4d', d: '#12502a', l: '#a5e2ae', bg: '#e4f5e2', eye: '#d6ff5c' },
  H: { ink: '#c4142b', a: '#d22b3c', d: '#7f0f20', l: '#ffaca6', bg: '#fde6e0', eye: '#ffd34d' },
  S: { ink: '#a86a00', a: '#e0a01c', d: '#7a4c00', l: '#ffe08a', bg: '#fff5cf', eye: '#4fe3ff' },
};
const M1 = '#f1f4f7', M2 = '#c3ccd5', M3 = '#87939f', LN = '#232b35', GOLD = '#f2bd3c', GOLD2 = '#b87a12', HIDE = '#8a5a2e', HIDE2 = '#5e3a19';
const O = `stroke="${LN}" stroke-width=".9" stroke-linejoin="round" stroke-linecap="round"`, NF = 'fill="none"';
const PIPS = {
  E: `<path d="M-6-1.4C-6.4 4.6-2.6 7.8 0 10 2.6 7.8 6.4 4.6 6-1.4Z" fill="#e2a03c" ${O}/><path d="M-2.8 1Q-2.6 4.4-.8 6.4" stroke="#fff0c8" stroke-width="1.3" stroke-linecap="round" ${NF}/><path d="M-7.6-1C-8-6.4-3.6-8 0-8S8-6.4 7.6-1Q0 1.4-7.6-1Z" fill="#7a4a12" ${O}/><path d="M-5.4-4.6L-2-1M-1.6-6.6L3.2-1M2.6-6.8L6.6-2.6M5.4-4.6L2-1M1.6-6.6L-3.2-1M-2.6-6.8L-6.6-2.6" stroke="#c08a48" stroke-width=".7"/><path d="M0-8Q0-10 1.8-10.4" stroke="${LN}" stroke-width="1.6" stroke-linecap="round" ${NF}/>`,
  G: `<path d="M0-10C2.6-5.4 9-3 9 2 9 5.8 5.6 7 3 6.2 1.8 5.8.8 5 0 4-.8 5-1.8 5.8-3 6.2-5.6 7-9 5.8-9 2-9-3-2.6-5.4 0-10Z" fill="#2f9a4d" ${O}/><path d="M0-6.4V10M0 2L-5 2.6M0-1.6L-4-2M0 2L5 2.6M0-1.6L4-2" stroke="#12502a" stroke-width="1.1" stroke-linecap="round" ${NF}/>`,
  H: `<path d="M0 9C-3 5.2-9.4 1.7-9.4-3.2-9.4-6.7-6.8-8.8-4.5-8.8-2.2-8.8-.7-7.4 0-5.3.7-7.4 2.2-8.8 4.5-8.8 6.8-8.8 9.4-6.7 9.4-3.2 9.4 1.7 3 5.2 0 9Z" fill="#d22b3c" ${O}/><path d="M-6.6-3.4Q-6.4-6-4.4-6.2" stroke="#ffc2bd" stroke-width="1.5" stroke-linecap="round" ${NF}/>`,
  S: `<circle cy=".6" r="8.4" fill="#f4c02e" ${O}/><path d="M-8.3-.6H8.3V2H-8.3Z" fill="#d22b3c" ${O}/><path d="M0 2V6.4" stroke="${LN}" stroke-width="1.7" stroke-linecap="round"/><circle cy="6" r="1.5" fill="${LN}"/><path d="M-5-3.6Q-3.4-6-.6-6.2" stroke="#fff4c4" stroke-width="1.5" stroke-linecap="round" ${NF}/><circle cy="-9" r="1.7" fill="none" ${O}/>`,
};
const pipAt = (s, x, y, k, flip) => `<g transform="translate(${x} ${y})${flip ? ' rotate(180)' : ''} scale(${k})">${PIPS[s]}</g>`;
const eyeAt = (x, y, r, c) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#1a222c" ${O}/><circle cx="${x}" cy="${y}" r="${r * .62}" fill="${c}"/><circle cx="${x - r * .22}" cy="${y - r * .25}" r="${r * .22}" fill="#fff"/>`;
const gear = (x, y, r, n, c, hole) => {
  let d = '';
  for (let i = 0; i < n * 4; i++) { const a = (i - .5) * Math.PI / (n * 2), q = i % 4 < 2 ? r : r * .76; d += `${i ? 'L' : 'M'}${(x + q * Math.cos(a)).toFixed(2)} ${(y + q * Math.sin(a)).toFixed(2)}`; }
  return `<path d="${d}Z" fill="${c}" ${O}/>` + (hole ? `<circle cx="${x}" cy="${y}" r="${r * .36}" fill="${hole}" ${O}/>` : '');
};
// a bendy robot arm or leg with a dark outline
const limb = (d, w, c) => `<path d="${d}" stroke="${LN}" stroke-width="${w + 1.7}" stroke-linecap="round" stroke-linejoin="round" ${NF}/><path d="${d}" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${NF}/>`;
const hand = (x, y) => `<circle cx="${x}" cy="${y}" r="3.1" fill="${M1}" ${O}/>`;
const visor = (s, y, look) => {
  const e = PAL[s].eye;
  return `<rect x="40" y="${y - 5}" width="20" height="10" rx="5" fill="#1a222c" ${O}/>` + {
    round: `<circle cx="45.4" cy="${y}" r="2.5" fill="${e}"/><circle cx="54.6" cy="${y}" r="2.5" fill="${e}"/>`,
    happy: `<path d="M42.8 ${y + 1.4}Q45.4 ${y - 2.8} 48 ${y + 1.4}M52 ${y + 1.4}Q54.6 ${y - 2.8} 57.2 ${y + 1.4}" stroke="${e}" stroke-width="1.9" stroke-linecap="round" ${NF}/>`,
    wink: `<circle cx="45.4" cy="${y}" r="2.5" fill="${e}"/><path d="M52 ${y}H57.2" stroke="${e}" stroke-width="1.9" stroke-linecap="round"/>`,
    stern: `<path d="M42.6 ${y - 1.8}L48.4 ${y}V${y + 2}H43.4ZM57.4 ${y - 1.8}L51.6 ${y}V${y + 2}H56.6Z" fill="${e}"/>` }[look];
};
function unter(s) {
  const p = PAL[s];
  let g = '';
  // boots, knitted socks, metal knees
  for (const x of [42.6, 57.4]) { const o = x < 50 ? -1 : 1; g += `<rect x="${x - 2.4}" y="100" width="4.8" height="12" fill="${M2}" ${O}/><circle cx="${x}" cy="107" r="3" fill="${M3}" ${O}/><rect x="${x - 4}" y="110.6" width="8" height="15" rx="2" fill="#fff" ${O}/><path d="M${x - 4} 113.4H${x + 4}M${x - 4} 116.2H${x + 4}" stroke="${p.a}" stroke-width="1.3"/><path d="M${x - 4 * o} 124H${x + 4 * o}Q${x + 9 * o} 126 ${x + 8.6 * o} 131H${x - 4.4 * o}Z" fill="${HIDE2}" ${O}/>`; }
  // shirt with checks in the suit colour, lederhosen, braces
  g += `<path d="M36 66Q36 62 41 61H59Q64 62 64 66V90H36Z" fill="#fff" ${O}/><path d="M41.6 61V90M47 61V90M53 61V90M58.4 61V90M36 68H64M36 74.4H64M36 80.8H64" stroke="${p.l}" stroke-width="1.5"/>`;
  g += `<path d="M34.6 86H65.4L66.4 104.6H52L50 97 48 104.6H33.6Z" fill="${HIDE}" ${O}/><path d="M42.6 87H57.4V93.6Q50 97 42.6 93.6Z" fill="${HIDE2}" ${O}/><circle cx="44.8" cy="89.4" r="1" fill="${GOLD}"/><circle cx="55.2" cy="89.4" r="1" fill="${GOLD}"/><path d="M36 102H46.6M53.4 102H64" stroke="${p.l}" stroke-width=".9"/>`;
  g += `<path d="M39.6 61.4L42 86H45.6L43.6 61.2ZM60.4 61.4L58 86H54.4L56.4 61.2ZM41.6 72.6H58.4V77H42Z" fill="${HIDE}" ${O}/>${gear(50, 74.8, 2.7, 6, GOLD)}`;
  // what he brings: a pretzel, an accordion, a gingerbread heart, a horn
  g += { E: limb('M36.6 65Q28 74 33 84', 4.4, M1) + limb('M63.4 65Q73 70 71 60', 4.4, M1) + `<g transform="translate(70 47)">${limb('M0 7Q-10 5-7.4-3.4-3.6-8.4 0-.6 3.6-8.4 7.4-3.4 10 5 0 7M-4.6 6.4L3.6-1M4.6 6.4L-3.6-1', 2.5, '#b5651d')}<path d="M-6-2.6l.1 0M6-2.6l.1 0M-7 2l.1 0M7 2l.1 0M-2 6.6l.1 0M3 6.4l.1 0" stroke="#fff" stroke-width="1.2" stroke-linecap="round"/></g>` + hand(33, 85) + hand(71, 58),
    G: limb('M36.6 65Q26 72 31 79', 4.4, M1) + limb('M63.4 65Q74 72 69 79', 4.4, M1) + `<path d="M36 70L64 70 64 87 36 87Z" fill="${p.l}" ${O}/><path d="M39 70V87M42.6 70V87M46.2 70V87M49.8 70V87M53.4 70V87M57 70V87M60.6 70V87" stroke="${p.d}" stroke-width="1"/><rect x="29" y="68.4" width="8.6" height="20" rx="2" fill="${p.a}" ${O}/><rect x="62.4" y="68.4" width="8.6" height="20" rx="2" fill="${p.a}" ${O}/><path d="M31.6 72h3M31.6 75.6h3M31.6 79.2h3M31.6 82.8h3" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/><path d="M65 71V86M68 71V86" stroke="${GOLD}" stroke-width="1"/>` + hand(29.6, 81) + hand(70.4, 81),
    H: limb('M36.6 65Q27 74 34 82', 4.4, M1) + limb('M63.4 65Q73 74 66 82', 4.4, M1) + `<path d="M41 62Q36 72 50 74 64 72 59 62" stroke="${p.d}" stroke-width="1.2" ${NF}/><g transform="translate(50 82) scale(1.42)"><path d="M0 9C-3 5.2-9.4 1.7-9.4-3.2-9.4-6.7-6.8-8.8-4.5-8.8-2.2-8.8-.7-7.4 0-5.3.7-7.4 2.2-8.8 4.5-8.8 6.8-8.8 9.4-6.7 9.4-3.2 9.4 1.7 3 5.2 0 9Z" fill="#8a4b1f" ${O}/><path d="M0 7C-3 3.8-7.8 1-7.8-3-7.8-5.8-6-7.2-4.4-7.2-2-7.2-.8-5.6 0-3.4.8-5.6 2-7.2 4.4-7.2 6-7.2 7.8-5.8 7.8-3 7.8 1 3 3.8 0 7Z" stroke="#fff" stroke-width="1" stroke-dasharray="1.4 1.2" ${NF}/><circle cx="-2.6" cy="-2" r="1.3" fill="#ffd34d"/><circle cx="2.6" cy="-2" r="1.3" fill="#ffd34d"/><path d="M-2.4 1.4Q0 3.4 2.4 1.4" stroke="#ffb9b2" stroke-width="1.1" stroke-linecap="round" ${NF}/></g>` + hand(35.4, 82.6) + hand(64.6, 82.6),
    S: limb('M36.6 65Q28 74 33 84', 4.4, M1) + `<path d="M57 52Q70 50 71 60 71.6 69 62 69" stroke="${LN}" stroke-width="4.6" ${NF}/><path d="M57 52Q70 50 71 60 71.6 69 62 69" stroke="${GOLD}" stroke-width="2.9" ${NF}/><path d="M64 65.6Q56 66 51 60.4V79Q56 72 64 72.4Z" fill="${GOLD}" ${O}/><ellipse cx="51.4" cy="69.6" rx="2.6" ry="9.4" fill="${GOLD2}" ${O}/>` + limb('M63.4 65Q76 74 72 64', 4, M1) + hand(33, 85) + hand(71.4, 62) }[s];
  // neck, head, hat
  g += `<rect x="46" y="55" width="8" height="7" fill="${M3}" ${O}/><path d="M42 62L50 58.6 58 62 54 65.4 50 62.6 46 65.4Z" fill="${p.a}" ${O}/>`;
  g += `<circle cx="36.6" cy="45" r="3" fill="${p.a}" ${O}/><circle cx="63.4" cy="45" r="3" fill="${p.a}" ${O}/><path d="M37.6 43Q37.6 32 50 32T62.4 43V48Q62.4 57 50 57T37.6 48Z" fill="${M1}" ${O}/><path d="M56 33.4Q61.6 36 61.6 43V48Q61.4 54 55 56 59 46 56 33.4Z" fill="${M2}" opacity=".85"/>`;
  g += visor(s, 44.6, { E: 'round', G: 'happy', H: 'wink', S: 'round' }[s]);
  g += { E: `<path d="M46.4 52.4Q50 55 53.6 52.4" stroke="${LN}" stroke-width="1.3" ${NF}/>`, G: `<path d="M45.6 51.8Q50 56.4 54.4 51.8Z" fill="#fff" ${O}/>`, H: `<path d="M46 52.4Q50 55.4 54.6 51.6" stroke="${LN}" stroke-width="1.3" ${NF}/>`, S: `<ellipse cx="55.4" cy="52.4" rx="2.4" ry="1.8" fill="${GOLD}" ${O}/>` }[s];
  g += `<path d="M59 30Q62 18 70 14.6 71 24 64.4 32Z" fill="${{ E: '#e9e1cf', G: '#fff', H: GOLD, S: '#d22b3c' }[s]}" ${O}/><path d="M61.6 30Q64 21 69 16.6" stroke="${LN}" stroke-width=".6" ${NF}/>`;
  g += `<path d="M40 32Q40 18 46 18.6 50 21 54 18.6 60 18 60 32Z" fill="${p.d}" ${O}/><path d="M40 27.6H60V32H40Z" fill="${p.l}" ${O}/><path d="M33 34.6Q35 30.6 41 31H59Q65 30.6 67 34.6 50 37.6 33 34.6Z" fill="${p.d}" ${O}/>`;
  return g;
}
function ober(s) {
  const p = PAL[s], lady = s === 'G' || s === 'H';
  let g = '';
  if (!lady) { // two gentlemen: the forester with his lantern, the band leader with his baton
    for (const x of [43, 57]) { const o = x < 50 ? -1 : 1; g += `<rect x="${x - 4.4}" y="104" width="8.8" height="22" rx="1.6" fill="${HIDE2}" ${O}/><path d="M${x - 4.4} 108.6H${x + 4.4}" stroke="${GOLD}" stroke-width="1.4"/><path d="M${x - 4.4 * o} 124H${x + 4.4 * o}Q${x + 9.6 * o} 126 ${x + 9 * o} 131H${x - 4.8 * o}Z" fill="${HIDE2}" ${O}/>`; }
    g += `<path d="M36 65Q38 61 43 60.6H57Q62 61 64 65L68.6 111Q59 114.6 52 111.6L50 92 48 111.6Q41 114.6 31.4 111Z" fill="${p.a}" ${O}/><path d="M43 60.6L50 80 57 60.6Z" fill="#fff" ${O}/><path d="M43 60.6L39 70 50 84 61 70 57 60.6 50 78Z" fill="${p.d}" ${O}/><path d="M50 84V92" stroke="${LN}" stroke-width=".9"/>`;
    g += `<rect x="34.4" y="87" width="31.2" height="5.4" fill="${HIDE2}" ${O}/><rect x="46.6" y="86.2" width="6.8" height="7" rx="1" fill="${GOLD}" ${O}/>` + [[43.4, 97], [43, 103], [56.6, 97], [57, 103]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="1.3" fill="${GOLD}" ${O}/>`).join('');
    g += limb('M37 66Q27 75 32 88', 5.4, p.a) + hand(32.6, 91);
    if (s === 'E') g += limb('M63 66Q74 74 71 64', 5.4, p.a) + `<path d="M70.6 60V47" stroke="${LN}" stroke-width="1.6"/><path d="M66 50H75.2L76.6 62.6H64.6Z" fill="${p.eye}" ${O}/><path d="M65.4 50L70.6 44.6 75.8 50Z" fill="${M3}" ${O}/><path d="M64 62.6H77.2V65.4H64Z" fill="${M3}" ${O}/><path d="M70.6 60.6Q67.6 57 70.6 53 73.6 57 70.6 60.6Z" fill="#ee7a2c"/>` + hand(70.8, 69);
    else g += `<path d="M71 58L77.6 34" stroke="${LN}" stroke-width="2.4" stroke-linecap="round"/><path d="M71 58L77.6 34" stroke="#fff" stroke-width="1.1" stroke-linecap="round"/>` + limb('M63 66Q74 72 71 60', 5.4, p.a) + hand(70.8, 58) + `<path d="M37.6 63L62 88" stroke="${LN}" stroke-width="5.4"/><path d="M37.6 63L62 88" stroke="#d22b3c" stroke-width="3.8"/>`;
  } else { // two ladies in a dirndl
    for (const x of [44.4, 55.6]) g += `<rect x="${x - 2.2}" y="114" width="4.4" height="12" fill="${M2}" ${O}/><path d="M${x - 4.4} 131Q${x - 4.6} 125 ${x} 125 ${x + 4.6} 125 ${x + 4.4} 131Z" fill="${p.d}" ${O}/>`;
    g += `<path d="M41 84Q28 100 26.6 117 50 122.6 73.4 117 72 100 59 84Z" fill="${p.d}" ${O}/><path d="M27.4 112Q50 117.6 72.6 112" stroke="${p.l}" stroke-width="1.3" ${NF}/><path d="M43 85Q36 101 36.4 116 50 119 63.6 116 64 101 57 85Z" fill="${p.l}" ${O}/><path d="M43 92Q41 104 41.6 116M50 88V117.4M57 92Q59 104 58.4 116" stroke="${p.a}" stroke-width=".8" ${NF}/>`;
    g += `<path d="M38 64Q43 59.6 50 60 57 59.6 62 64L59 86H41Z" fill="${p.a}" ${O}/><path d="M40 64Q44 59.4 50 59.8 56 59.4 60 64 55 69 50 69 45 69 40 64Z" fill="#fff" ${O}/><path d="M45.6 72.4L54.4 77M54.4 72.4L45.6 77M45.6 77L54.4 81.6M54.4 77L45.6 81.6" stroke="${GOLD}" stroke-width="1.1"/><path d="M40.6 84.4H59.4V88H40.6Z" fill="${p.d}" ${O}/><path d="M57 87L64 94.6 60 95 58.4 99 54 88Z" fill="${p.a}" ${O}/>`;
    g += `<ellipse cx="36" cy="67.6" rx="5.6" ry="5.2" fill="#fff" ${O}/><ellipse cx="64" cy="67.6" rx="5.6" ry="5.2" fill="#fff" ${O}/>`;
    if (s === 'G') g += limb('M34.6 72Q30 80 38 86', 3.6, M1) + limb('M65.4 72Q72 76 70.6 66', 3.6, M1) + `<path d="M71 62V48" stroke="#2f8f58" stroke-width="1.8"/><path d="M71 57Q76 56 76.6 52 72 52 71 57Z" fill="#3fae6d" ${O}/>${gear(71, 44, 5.8, 7, '#fff', GOLD)}` + hand(39, 87) + hand(70.6, 64);
    else g += limb('M34.6 72Q28 80 33 88', 3.6, M1) + limb('M65.4 72Q72 80 67 88', 3.6, M1) + `<path d="M36 90Q50 76 64 90" stroke="${LN}" stroke-width="3" ${NF}/><path d="M36 90Q50 76 64 90" stroke="#c98544" stroke-width="1.5" ${NF}/><circle cx="43" cy="89" r="4" fill="#d22b3c" ${O}/><circle cx="51" cy="87.6" r="4.4" fill="#e8642c" ${O}/><circle cx="58.4" cy="89.4" r="3.8" fill="#d22b3c" ${O}/><path d="M33.6 90.6H66.4L62.6 103H37.4Z" fill="#c98544" ${O}/><path d="M35 94.6H65M36.2 98.8H63.8M42 91V103M50 91V103M58 91V103" stroke="${HIDE2}" stroke-width=".8"/>` + hand(34, 90) + hand(66, 90);
  }
  // head
  g += `<rect x="46.4" y="54" width="7.2" height="8" fill="${M2}" ${O}/><path d="M46.4 57H53.6M46.4 59.6H53.6" stroke="${GOLD2}" stroke-width="1"/>`;
  if (lady) {
    const c = s === 'G' ? ['#b5651d', '#f0b35c'] : ['#4a2316', '#a5583a'], cable = (d, w) => `<path d="${d}" stroke="${LN}" stroke-width="${w + 1.6}" stroke-linecap="round" ${NF}/><path d="${d}" stroke="${c[0]}" stroke-width="${w}" stroke-linecap="round" ${NF}/><path d="${d}" stroke="${c[1]}" stroke-width="${w * .3}" stroke-linecap="round" ${NF}/>`;
    g += s === 'G' ? [[37.4, 50], [36.4, 56], [36.2, 62], [36.6, 68]].map(([x, yy], i) => `<ellipse cx="${x}" cy="${yy}" rx="${4 - i * .35}" ry="3.6" fill="${c[i % 2]}" ${O}/><ellipse cx="${100 - x}" cy="${yy}" rx="${4 - i * .35}" ry="3.6" fill="${c[i % 2]}" ${O}/>`).join('') + `<path d="M34 71.4L39 71.4 36.6 74ZM61 71.4L66 71.4 63.6 74Z" fill="${p.a}" ${O}/>` : `<circle cx="50" cy="22.4" r="7.4" fill="${c[0]}" ${O}/><path d="M46 22.4a4 4 0 1 1 4 4" stroke="${c[1]}" stroke-width="1.5" ${NF}/>`;
    g += `<path d="M39 42Q39 28 50 28T61 42Q61 51 56 55 50 59.4 44 55 39 51 39 42Z" fill="${M1}" ${O}/><path d="M56 30Q60.4 35 60.2 42 60 50 55 55 58 44 56 30Z" fill="${M2}" opacity=".7"/>`;
    g += cable('M50 28.6Q41 30 39.4 41', 4) + cable('M50 28.6Q59 30 60.6 41', 4);
    g += eyeAt(45.2, 42.6, 2.8, p.eye) + eyeAt(54.8, 42.6, 2.8, p.eye) + `<path d="M41.8 39.4L43.4 40.2M58.2 39.4L56.6 40.2" stroke="${LN}" stroke-width="1"/><circle cx="42.6" cy="48.6" r="2" fill="${p.l}"/><circle cx="57.4" cy="48.6" r="2" fill="${p.l}"/><path d="M47 51.4Q50 54.4 53 51.4 50 50.4 47 51.4Z" fill="${s === 'H' ? '#c4142b' : '#c2553d'}" ${O}/>`;
    g += s === 'G' ? gear(42, 28.6, 3.4, 7, '#fff', GOLD) + gear(50, 26.4, 4, 8, p.a, '#fff') + gear(58, 28.6, 3.4, 7, '#fff', GOLD) : `<path d="M42 31.4Q50 25 58 31.4" stroke="${LN}" stroke-width="3.4" ${NF}/><path d="M42 31.4Q50 25 58 31.4" stroke="${p.a}" stroke-width="2" ${NF}/>${gear(59, 30, 3.6, 7, GOLD, p.a)}`;
  } else {
    g += `<rect x="35.4" y="40" width="4" height="8.6" rx="1.6" fill="${p.a}" ${O}/><rect x="60.6" y="40" width="4" height="8.6" rx="1.6" fill="${p.a}" ${O}/><rect x="38.4" y="32" width="23.2" height="25" rx="6" fill="${M1}" ${O}/><path d="M55 32.6H57Q61 33 61 38V51Q61 56 56 56.4H55Z" fill="${M2}"/>` + visor(s, 42, s === 'E' ? 'stern' : 'happy');
    g += s === 'E' ? `<path d="M50 49.4Q44 47 39 52 41 58 50 53 59 58 61 52 56 47 50 49.4Z" fill="#e9862f" ${O}/>` : `<path d="M50 50Q46 47.6 42 50.6 38.6 53 36.6 49M50 50Q54 47.6 58 50.6 61.4 53 63.4 49" stroke="${LN}" stroke-width="2.6" stroke-linecap="round" ${NF}/><path d="M46.6 54.4H53.4" stroke="${LN}" stroke-width="1.1"/>`;
    g += s === 'E' ? `<path d="M33 33.6Q34 28.6 41 29H59Q66 28.6 67 33.6 50 37 33 33.6Z" fill="#3f6b3a" ${O}/><path d="M39.6 29.6Q40 17 50 17T60.4 29.6Q50 32 39.6 29.6Z" fill="#3f6b3a" ${O}/><path d="M39.8 26.4Q50 29.4 60.2 26.4V29.6Q50 32 39.6 29.6Z" fill="${p.l}" ${O}/><path d="M40.6 26Q33 20 34.6 11 43 14 43.6 25Z" fill="${HIDE}" ${O}/><path d="M42 25L36.6 13.6M43 24.6L39.6 15" stroke="#fff" stroke-width=".7"/>`
      : `<path d="M41 32.6L39.6 13.4H60.4L59 32.6Z" fill="#2c3440" ${O}/><path d="M40.4 26.6H59.6V31.4H40.6Z" fill="#d22b3c" ${O}/><path d="M34 33.4Q50 29.4 66 33.4 50 37 34 33.4Z" fill="#2c3440" ${O}/>${gear(56, 27.6, 3.4, 7, GOLD, '#fff')}`;
  }
  return g;
}
function konig(s) {
  const p = PAL[s];
  let g = '';
  // the throne
  g += `<path d="M27 122V42Q27 26 50 24 73 26 73 42V122Z" fill="${p.d}" ${O}/><path d="M31.6 122V44Q32 31 50 29 68 31 68.4 44V122Z" fill="${p.a}" ${O}/>` + [[36, 50], [64, 50], [36, 66], [64, 66]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="1.2" fill="${GOLD}"/>`).join('') + gear(27.6, 40, 4.4, 7, GOLD, p.a) + gear(72.4, 40, 4.4, 7, GOLD, p.a);
  g += `<rect x="23" y="121" width="54" height="11" rx="1.6" fill="${p.d}" ${O}/><path d="M23 125H77" stroke="${GOLD}" stroke-width="1.4"/>`;
  // boots and robe
  g += `<path d="M41 116H48V129H37Q37 124 41 123ZM59 116H52V129H63Q63 124 59 123Z" fill="${M3}" ${O}/>`;
  g += `<path d="M37 66Q33 70 30.6 90L27.6 117Q50 124 72.4 117L69.4 90Q67 70 63 66 50 60 37 66Z" fill="${{ E: '#3f6b3a', G: '#c4142b', H: '#2f4fa8', S: '#7a2a8a' }[s]}" ${O}/>`;
  g += `<path d="M44 66H56L60 119Q50 121.6 40 119Z" fill="#fff" ${O}/>` + [[47, 88], [53, 94], [46.4, 100], [53.6, 106], [46, 112]].map(([x, y]) => `<path d="M${x} ${y}v2.6M${x - 1.2} ${y + 2.2}l1.2 1.6 1.2-1.6" stroke="${LN}" stroke-width="1" ${NF}/>`).join('');
  g += `<path d="M34 68Q50 57 66 68L68.6 77Q50 66.4 31.4 77Z" fill="#fff" ${O}/>` + [[37, 71], [43.6, 68], [56.4, 68], [63, 71]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="1" fill="${LN}"/>`).join('');
  g += `<path d="M40 70Q50 84 60 70" stroke="${LN}" stroke-width="3" ${NF}/><path d="M40 70Q50 84 60 70" stroke="${GOLD}" stroke-width="1.7" ${NF}/><circle cx="50" cy="80.4" r="5.4" fill="#fff" ${O}/>${pipAt(s, 50, 80.4, .4)}`;
  // sceptre and orb
  g += `<path d="M72 98V52" stroke="${LN}" stroke-width="3.6" stroke-linecap="round"/><path d="M72 98V52" stroke="${GOLD}" stroke-width="2" stroke-linecap="round"/>` + { E: gear(72, 50, 5.4, 8, M2, p.a), G: `<path d="M72 42L77 50 72 58 67 50Z" fill="${p.l}" ${O}/>`, H: `<circle cx="72" cy="50" r="5" fill="${p.eye}" ${O}/><path d="M72 45V55M67 50H77" stroke="${GOLD2}" stroke-width="1"/>`, S: `<path d="M68 46V52Q68 56 72 56T76 52V46" stroke="${LN}" stroke-width="3" ${NF}/><path d="M68 46V52Q68 56 72 56T76 52V46" stroke="${M2}" stroke-width="1.5" ${NF}/>` }[s];
  g += limb('M65 76Q73 84 71.6 89', 5.6, p.a) + hand(72, 90) + limb('M35 76Q26 84 31 95', 5.6, p.a) + `<circle cx="31.6" cy="101" r="5.6" fill="${GOLD}" ${O}/><path d="M26 101H37.2M31.6 95.4V101" stroke="${GOLD2}" stroke-width="1.2"/><path d="M31.6 95.4V90.6M29.6 92.6H33.6" stroke="${LN}" stroke-width="1.3"/>` + hand(33.6, 105.6);
  // head, beard, crown
  g += `<rect x="35.6" y="43" width="4" height="8" rx="1.6" fill="${p.a}" ${O}/><rect x="60.4" y="43" width="4" height="8" rx="1.6" fill="${p.a}" ${O}/><rect x="38.6" y="35" width="22.8" height="24" rx="${{ E: 8, G: 3, H: 6, S: 2 }[s]}" fill="${M1}" ${O}/><path d="M55 35.6H59.6V58H55Z" fill="${M2}"/>`;
  g += { E: `<circle cx="45" cy="45" r="4.2" fill="none" stroke="${GOLD2}" stroke-width="1.3"/>` + eyeAt(45, 45, 2.8, p.eye) + eyeAt(55, 45, 2.8, p.eye), G: visor(s, 45, 'stern'), H: eyeAt(44.8, 44.6, 3, p.eye) + eyeAt(55.2, 44.6, 3, p.eye) + `<path d="M41.4 40.4Q44.6 38.6 47.6 40.6M58.6 40.4Q55.4 38.6 52.4 40.6" stroke="${LN}" stroke-width="1.4" ${NF}/>`, S: visor(s, 45, 'happy') }[s];
  const curl = (d, c) => `<g stroke="${LN}" stroke-width="3.5" stroke-linecap="round" ${NF}><path d="${d}"/></g><g stroke="${c}" stroke-width="2.1" stroke-linecap="round" ${NF}><path d="${d}"/></g>`;
  g += { E: curl('M41.6 52Q38 60 43.6 63M46 53Q42.4 62 47.4 67M50 53V69M54 53Q57.6 62 52.6 67M58.4 52Q62 60 56.4 63', '#d9d3c4'), G: `<path d="M39.6 51H60.4L58 62 50 69 42 62Z" fill="#39424e" ${O}/><path d="M43 55.4L50 58.6 57 55.4M44.6 60L50 63 55.4 60" stroke="${M2}" stroke-width="1" ${NF}/>`,
    H: [40, 44, 48, 52, 56].map((x, i) => `<rect x="${x}" y="51" width="4" height="${[8, 12, 15, 12, 8][i]}" rx="1.9" fill="${i % 2 ? GOLD : '#e3a52a'}" ${O}/>`).join(''), S: `<path d="M50 53Q43 49 38 54 34.6 58 31.6 53 33 62 41 60.6 47 59.6 50 55.6 53 59.6 59 60.6 67 62 68.4 53 65.4 58 62 54 57 49 50 53Z" fill="#e9862f" ${O}/>` }[s];
  if (s !== 'S') g += `<path d="M43.6 52Q50 47.6 56.4 52" stroke="${LN}" stroke-width="1.8" ${NF}/>`;
  g += { E: `<path d="M38 34L36 21 43 27 46 18 50 25 54 18 57 27 64 21 62 34Z" fill="${GOLD}" ${O}/>`, G: `<path d="M38 34V22H42.4V26H47.6V19H52.4V26H57.6V22H62V34Z" fill="${GOLD}" ${O}/>`,
    H: `<path d="M38 34Q34 22 42 24 43 17 50 19 57 17 58 24 66 22 62 34Z" fill="${p.a}" ${O}/><path d="M50 19V34M42 24Q44 28 43.6 34M58 24Q56 28 56.4 34" stroke="${GOLD}" stroke-width="1.5" ${NF}/><circle cx="50" cy="16.6" r="2.4" fill="${GOLD}" ${O}/>`, S: `<path d="M38 34L35 18 42.6 28 50 15 57.4 28 65 18 62 34Z" fill="${M2}" ${O}/><circle cx="35" cy="17.6" r="1.7" fill="#d22b3c" ${O}/><circle cx="50" cy="14.6" r="1.9" fill="#d22b3c" ${O}/><circle cx="65" cy="17.6" r="1.7" fill="#d22b3c" ${O}/>` }[s];
  g += `<rect x="37.2" y="32" width="25.6" height="4.8" rx="1.5" fill="${s === 'S' ? M2 : GOLD}" ${O}/><circle cx="43" cy="34.4" r="1.2" fill="#d22b3c"/><circle cx="50" cy="34.4" r="1.5" fill="${p.a}"/><circle cx="57" cy="34.4" r="1.2" fill="#d22b3c"/>`;
  return g;
}
const SPOTS = { 7: [[32, 28], [68, 28], [50, 50.5], [32, 72.5], [68, 72.5], [32, 117], [68, 117]], 8: [[32, 28], [68, 28], [50, 50.5], [32, 72.5], [68, 72.5], [50, 94.5], [32, 117], [68, 117]],
  9: [[32, 25], [68, 25], [32, 56.5], [68, 56.5], [50, 72.5], [32, 88.5], [68, 88.5], [32, 120], [68, 120]], 10: [[32, 25], [68, 25], [50, 40.5], [32, 56.5], [68, 56.5], [32, 88.5], [68, 88.5], [50, 104.5], [32, 120], [68, 120]] };
function sau(s) { // the ace: two big suit signs as on the old cards, and a robot pig
  const p = PAL[s], pk = { E: ['#f3b7a6', '#d98a78'], G: ['#f7c3c0', '#dd9592'], H: ['#ffb3b8', '#e58088'], S: ['#f9c7a8', '#df9a72'] }[s];
  let g = pipAt(s, 35.5, 34, 1.5) + pipAt(s, 66, 34, 1.5);
  g += '<g transform="translate(5 13.6) scale(.88)">' + gear(50, 99, 35, 18, p.bg) + `<path d="M81 104Q90 100 85 95 81 94 82 99" stroke="${pk[1]}" stroke-width="2.2" stroke-linecap="round" ${NF}/>`;
  // ears, head, side bolts
  g += `<path d="M30 84L25.6 66Q38 67 43 77ZM70 84L74.4 66Q62 67 57 77Z" fill="${pk[0]}" ${O}/><path d="M31.6 80L29.4 70.4Q36 71.4 39.4 77ZM68.4 80L70.6 70.4Q64 71.4 60.6 77Z" fill="${pk[1]}"/>`;
  g += `<circle cx="24.6" cy="101" r="4" fill="${M2}" ${O}/><circle cx="75.4" cy="101" r="4" fill="${M2}" ${O}/><path d="M26 100Q26 75 50 75T74 100Q74 124.6 50 124.6T26 100Z" fill="${pk[0]}" ${O}/><path d="M64 79Q73.4 85 73.4 100 73 118 58 123.6 70 104 64 79Z" fill="${pk[1]}" opacity=".6"/><path d="M50 75V87" stroke="${pk[1]}" stroke-width="1.2"/>` + [79, 84].map(y => `<circle cx="50" cy="${y}" r=".9" fill="${LN}"/>`).join('');
  // face
  g += s === 'G' ? `<path d="M33.6 93Q38.6 87 43.6 93M56.4 93Q61.4 87 66.4 93" stroke="${LN}" stroke-width="2.6" stroke-linecap="round" ${NF}/>` : s === 'H' ? eyeAt(39, 92, 5, p.eye) + `<path d="M56 93Q61 89 66 93" stroke="${LN}" stroke-width="2.6" stroke-linecap="round" ${NF}/>` : eyeAt(39, 92, 5, p.eye) + eyeAt(61, 92, 5, p.eye);
  g += `<ellipse cx="50" cy="105" rx="13" ry="9" fill="${M2}" ${O}/><ellipse cx="50" cy="104" rx="10.6" ry="6.8" fill="${M1}"/><ellipse cx="45.6" cy="104.6" rx="2.3" ry="3.3" fill="${LN}"/><ellipse cx="54.4" cy="104.6" rx="2.3" ry="3.3" fill="${LN}"/><path d="M42 116.6Q50 ${s === 'E' ? 119 : 122} 58 116.6" stroke="${LN}" stroke-width="1.7" stroke-linecap="round" ${NF}/><circle cx="33" cy="104" r="3" fill="${pk[1]}" opacity=".8"/><circle cx="67" cy="104" r="3" fill="${pk[1]}" opacity=".8"/>`;
  g += `<path d="M36 126Q50 118.6 64 126L62 131.6Q50 126 38 131.6Z" fill="${p.a}" ${O}/>` + (s === 'S' ? pipAt('S', 50, 131, .62) : gear(50, 128.6, 4.4, 8, GOLD, p.d)) + '</g>';
  return g;
}
function cardSVG(c) {
  const s = suitOf(c), r = rankOf(c), p = PAL[s];
  const ix = `<text x="10.4" y="20.6" text-anchor="middle" font-family="Georgia,'Noto Serif','Times New Roman',serif" font-weight="700" font-size="${r === 10 ? 18 : 19}"${r === 10 ? ' textLength="16" lengthAdjust="spacingAndGlyphs"' : ''} fill="${p.ink}">${RANKNAME[r]}</text>${pipAt(s, 10.4, 32, .76)}`;
  let art;
  if (r <= 10) art = SPOTS[r].map(([x, y]) => pipAt(s, x, y, .98, y > 73 && s !== 'S')).join('');
  else if (r === 14) art = sau(s);
  else {
    const id = 'k' + c, loz = `<g stroke="${p.a}" stroke-width=".6" opacity=".22" ${NF}>${[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map(i => `<path d="M20 ${-16 + i * 15}L80 ${24 + i * 15}M80 ${-16 + i * 15}L20 ${24 + i * 15}"/>`).join('')}</g>`;
    const y = r === 12 ? 20 : 121; // the old rule: an Ober has its sign at the top, an Unter at the bottom
    art = `<defs><clipPath id="${id}"><rect x="20.5" y="8.5" width="59" height="128"/></clipPath></defs><rect x="20" y="8" width="60" height="129" rx="3" fill="${p.bg}"/><g clip-path="url(#${id})">${loz}${r === 13 ? '' : `<path d="M20 131Q50 126 80 131V137H20Z" fill="${p.l}" ${O}/>`}${r === 11 ? unter(s) : r === 12 ? ober(s) : konig(s)}</g>` +
      (r === 13 ? '' : pipAt(s, 29, y, .82) + pipAt(s, 71, y, .82)) + `<rect x="20" y="8" width="60" height="129" rx="3" fill="none" stroke="${p.ink}" stroke-width="1.1"/>`;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 145" preserveAspectRatio="none"><rect width="100" height="145" fill="#fffdf7"/>${art}${ix}<g transform="rotate(180 50 72.5)">${ix}</g></svg>`;
}
