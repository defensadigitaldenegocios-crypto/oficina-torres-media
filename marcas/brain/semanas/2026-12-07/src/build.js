// BRAIN+ · semana 2026-12-07 · 3 carruseles 1080x1350
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const D = __dirname;
const F = p => 'file://' + path.join(D, p);
const FONT = 'file://' + path.join(D, 'node_modules/@fontsource');
const LEY = 'Producto para mayores de 18 años. No consumir más de 1 unidad al día. No recomendado para niños, mujeres embarazadas o en lactancia, ni personas sensibles a la cafeína. No mezclar con alcohol. Aviso COFEPRIS 2619025018B00067.';

const CSS = `
@font-face{font-family:'Titan One';src:url(${FONT}/titan-one/files/titan-one-latin-400-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;}
@font-face{font-family:'Titan One';src:url(${FONT}/titan-one/files/titan-one-latin-ext-400-normal.woff2) format('woff2');unicode-range:U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF;}
@font-face{font-family:'Rubik';font-weight:800;src:url(${FONT}/rubik/files/rubik-latin-800-normal.woff2) format('woff2');}
@font-face{font-family:'Rubik';font-weight:500;src:url(${FONT}/rubik/files/rubik-latin-500-normal.woff2) format('woff2');}
*{margin:0;padding:0;box-sizing:border-box}
body{background:#111}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'Rubik';font-weight:800;color:#fff}
.bg{position:absolute;inset:0;z-index:0}
.z{position:absolute;z-index:2}
.t{font-family:'Titan One';color:#fff;-webkit-text-stroke:12px #000;paint-order:stroke fill;text-shadow:9px 9px 0 #000;line-height:1.02;letter-spacing:1px}
.ty{color:#ffd400}.tp{color:#ff2d87}.tw{color:#fff}
.b{font-size:44px;line-height:1.2}
.chip{display:inline-block;background:#000;color:#ffd400;border-radius:60px;padding:14px 34px;font-size:40px;border:5px solid #fff}
.logo{position:absolute;z-index:3;width:150px;top:40px;right:44px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.45))}
.foot{position:absolute;z-index:3;bottom:36px;left:56px;right:56px;display:flex;justify-content:space-between;font-size:30px;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.6)}
.can{position:absolute;z-index:1;filter:drop-shadow(26px 34px 30px rgba(0,0,0,.6)) drop-shadow(0 0 40px rgba(255,255,255,.35))}
.shine{position:absolute;z-index:1;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.95) 0,rgba(255,255,255,.35) 30%,rgba(255,255,255,0) 68%)}
.ley{position:absolute;z-index:3;left:56px;right:56px;bottom:84px;font-family:'Rubik';font-weight:500;font-size:22px;line-height:1.3;color:#fff;background:rgba(0,0,0,.72);padding:16px 22px;border-radius:16px}
.card{background:#fff;color:#000;border:7px solid #000;border-radius:34px;box-shadow:12px 12px 0 #000;padding:28px 34px}
.num{font-family:'Titan One';font-size:120px;color:#ffd400;-webkit-text-stroke:10px #000;paint-order:stroke fill;text-shadow:7px 7px 0 #000;line-height:1}
`;

// ---------- fondos psicodélicos ----------
const rays = (c1, c2, x = 50, y = 50, n = 10) =>
  `<div class="bg" style="background:repeating-conic-gradient(from 0deg at ${x}% ${y}%, ${c1} 0deg ${360 / n / 2}deg, ${c2} ${360 / n / 2}deg ${360 / n}deg)"></div>`;
const rings = (cs, x = 50, y = 50, w = 70) => {
  let stops = [], p = 0;
  cs.forEach(c => { stops.push(`${c} ${p}px ${p + w}px`); p += w; });
  return `<div class="bg" style="background:repeating-radial-gradient(circle at ${x}% ${y}%, ${stops.join(',')})"></div>`;
};
const halo = (x, y, r, c) => `<div class="bg" style="background:radial-gradient(circle at ${x}% ${y}%, ${c} 0, rgba(0,0,0,0) ${r}px)"></div>`;
const vignette = a => `<div class="bg" style="background:radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 40%, rgba(0,0,0,${a}) 100%)"></div>`;
// remolino SVG: espiral de bandas
const swirl = (cA, cB, cx = 540, cy = 675, turns = 5, bg = '#000') => {
  let paths = '';
  const arms = 8;
  for (let a = 0; a < arms; a++) {
    let d = '';
    for (let i = 0; i <= 220; i++) {
      const t = i / 220, ang = a * (2 * Math.PI / arms) + t * turns * Math.PI, r = 20 + t * 1200;
      d += (i ? 'L' : 'M') + (cx + r * Math.cos(ang)).toFixed(1) + ' ' + (cy + r * Math.sin(ang)).toFixed(1);
    }
    paths += `<path d="${d}" stroke="${a % 2 ? cA : cB}" stroke-width="${70}" fill="none" stroke-linecap="round"/>`;
  }
  return `<svg class="bg" width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="${bg}"/>${paths}</svg>`;
};

const can = (file, x, y, h, rot = 0) => {
  const ar = { 'lata-frente-creativity.png': 520 / 1368, 'lata-costado-formula.png': 510 / 1338, 'lata-trasera-nutrimental.png': 520 / 1368 }[file];
  const w = Math.round(h * ar);
  return `<div class="shine" style="left:${x - w * 0.6}px;top:${y + h * 0.1}px;width:${w * 2.2}px;height:${w * 2.2}px"></div>` +
    `<img class="can" src="${F(file)}" style="left:${x}px;top:${y}px;height:${h}px;width:${w}px;transform:rotate(${rot}deg)">`;
};
const logo = (pos = '') => `<img class="logo" src="${F('logo-tercer-ojo.png')}" style="${pos}">`;
const foot = (i, n, dark = false) => `<div class="foot" ${dark ? 'style="color:#000;text-shadow:none"' : ''}><span>@drinkbrainplus</span><span>${i}/${n}${i < n ? '  →' : ''}</span></div>`;
const ley = () => `<div class="ley">${LEY}</div>`;

// ---------- fondos nuevos semana 2026-12-07 ----------
// túnel de cuadros girados
const tunnel = (cs, cx = 540, cy = 675, n = 16, rotStep = 7, bg = '#000') => {
  let r = '';
  for (let i = n; i >= 1; i--) { const s = i * 130; r += `<rect x="${cx - s / 2}" y="${cy - s / 2}" width="${s}" height="${s}" fill="${cs[i % cs.length]}" transform="rotate(${i * rotStep} ${cx} ${cy})"/>`; }
  return `<svg class="bg" width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="${bg}"/>${r}</svg>`;
};
// semitono de puntos que crecen hacia un foco
const dots = (c, bg, fx = 540, fy = 675, step = 54) => {
  let d = '';
  for (let y = 0; y <= 1350; y += step) for (let x = (y / step % 2) * step / 2; x <= 1080; x += step) {
    const dist = Math.hypot(x - fx, y - fy), r = Math.max(2, 24 - dist / 42);
    d += `<circle cx="${x}" cy="${y}" r="${r.toFixed(1)}" fill="${c}"/>`;
  }
  return `<svg class="bg" width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="${bg}"/>${d}</svg>`;
};
// estrella de destello (sunburst con picos)
const burst = (c, cx, cy, r1, r2, n = 18, stroke = '#000') => {
  let p = '';
  for (let i = 0; i < n * 2; i++) { const a = i * Math.PI / n, r = i % 2 ? r1 : r2; p += (i ? 'L' : 'M') + (cx + r * Math.cos(a)).toFixed(1) + ' ' + (cy + r * Math.sin(a)).toFixed(1); }
  return `<svg class="bg" style="z-index:0" width="1080" height="1350" viewBox="0 0 1080 1350"><path d="${p}Z" fill="${c}" stroke="${stroke}" stroke-width="8"/></svg>`;
};
// tablero ondulado op-art
const checker = (c1, c2, sz = 90, amp = 30) => {
  let r = '';
  for (let j = -1; j * sz < 1450; j++) for (let i = -1; i * sz < 1180; i++) {
    if ((i + j) % 2) continue;
    const off = amp * Math.sin(j / 2.2), off2 = amp * Math.sin(i / 2.2);
    r += `<rect x="${i * sz + off}" y="${j * sz + off2}" width="${sz}" height="${sz}" fill="${c2}"/>`;
  }
  return `<svg class="bg" width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="${c1}"/>${r}</svg>`;
};
const box = (t, on = false) => `<div class="card" style="display:flex;align-items:center;gap:26px;margin-bottom:24px;padding:20px 30px"><span style="flex:none;width:62px;height:62px;border:7px solid #000;border-radius:12px;background:${on ? '#ff2d87' : '#fff'}"></span><span style="font-size:44px;line-height:1.1">${t}</span></div>`;
const step = (n, t, c = '#ffd400') => `<div class="card" style="display:flex;align-items:center;gap:26px;margin-bottom:28px;padding:18px 30px"><span class="num" style="font-size:100px;color:${c}">${n}</span><span style="font-size:46px;line-height:1.1">${t}</span></div>`;
const tile = (t, s, bgc) => `<div class="card" style="background:${bgc};padding:22px 24px;height:230px;display:flex;flex-direction:column;justify-content:center"><div style="font-size:42px;line-height:1.05">${t}</div><div style="font-family:Rubik;font-weight:500;font-size:40px;margin-top:10px">${s}</div></div>`;


// ---------- fondos nuevos semana 2026-12-07 ----------
// zigzag de chevrones horizontales
const zig = (cs, h = 90, amp = 60, per = 180) => {
  let r = '';
  for (let j = -2, k = 0; j * h < 1450; j++, k++) {
    let d = '';
    for (let x = -per; x <= 1080 + per; x += per / 2) d += (d ? 'L' : 'M') + x + ' ' + (j * h + ((x / (per / 2)) % 2 ? amp : 0));
    d += `L${1080 + per} ${j * h + 1500}L${-per} ${j * h + 1500}Z`;
    r += `<path d="${d}" fill="${cs[((k % cs.length) + cs.length) % cs.length]}"/>`;
  }
  return `<svg class="bg" width="1080" height="1350" viewBox="0 0 1080 1350">${r}</svg>`;
};
// cuatro cuadrantes, cada uno con rayos de su color
const quad = (pairs, cx = 540, cy = 675) => {
  const pos = [[0, 0], [cx, 0], [0, cy], [cx, cy]];
  return pos.map(([x, y], i) => `<div class="bg" style="left:${x}px;top:${y}px;width:${i % 2 ? 1080 - cx : cx}px;height:${i < 2 ? cy : 1350 - cy}px;background:repeating-conic-gradient(from 0deg at ${i % 2 ? 0 : 100}% ${i < 2 ? 100 : 0}%, ${pairs[i][0]} 0deg 6deg, ${pairs[i][1]} 6deg 12deg)"></div>`).join('') +
    `<div class="bg" style="left:${cx - 7}px;width:14px;background:#000"></div><div class="bg" style="top:${cy - 7}px;height:14px;background:#000"></div>`;
};
// lava: manchas suaves que se funden
const lava = (bg, blobs) => `<svg class="bg" width="1080" height="1350" viewBox="0 0 1080 1350"><defs><filter id="lv" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="38"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 40 -14"/></filter></defs><rect width="1080" height="1350" fill="${bg}"/><g filter="url(#lv)">${blobs.map(([x, y, r, c]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`).join('')}</g></svg>`;
const stroke8 = `-webkit-text-stroke:14px #000;paint-order:stroke fill;text-shadow:12px 12px 0 #000`;
const row = (n, t, c = '#ffd400', sub = '') => `<div class="card" style="display:flex;align-items:center;gap:24px;margin-bottom:22px;padding:14px 28px"><span class="num" style="font-size:92px;width:70px;text-align:center;color:${c}">${n}</span><span style="font-size:48px;line-height:1.05">${t}${sub ? `<span style="display:block;font-family:Rubik;font-weight:500;font-size:34px;margin-top:4px">${sub}</span>` : ''}</span></div>`;
const badge = (big, small, bgc, rot) => `<div class="card" style="background:${bgc};text-align:center;padding:20px 18px;transform:rotate(${rot}deg)"><div style="font-family:'Titan One';font-size:68px;line-height:1;color:#fff;${stroke8.replace('14px', '9px').replace('12px 12px', '6px 6px')};white-space:nowrap">${big}</div><div style="font-size:38px;line-height:1.1;margin-top:10px">${small}</div></div>`;

// ================= A · ¿Cuántos de estos 8 te sabes? (martes 8 dic) =================
const A = [
  `${zig(['#ffd400', '#ff2d87', '#000', '#ff2d87'], 110, 70, 200)}${halo(72, 60, 470, 'rgba(255,255,255,.85)')}${vignette(.35)}${logo()}
   <div class="z t" style="top:130px;left:50px;font-size:104px">8 ACTIVOS<br>EN UNA LATA.</div>
   <div class="z t ty" style="top:380px;left:50px;font-size:84px">¿CUÁNTOS<br>TE SABES?</div>
   <div class="z" style="left:70px;top:560px;font-family:'Titan One';font-size:520px;line-height:1;color:#ff2d87;${stroke8}">8</div>
   ${can('lata-frente-creativity.png', 640, 520, 760, 7)}
   <div class="z" style="left:56px;top:1150px"><span class="chip">Cuenta con los dedos y desliza →</span></div>
   ${foot(1, 5)}`,
  `${zig(['#000', '#ff2d87'], 120, 60, 240)}${vignette(.55)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:96px">LOS PRIMEROS<br><span class="ty">4...</span></div>
   <div class="z" style="top:430px;left:56px;width:600px">
     ${row('1', 'Alpha-GPC')}${row('2', 'Taurina', '#ff2d87')}${row('3', 'L-teanina')}${row('4', 'Ashwagandha', '#ff2d87')}
   </div>
   ${can('lata-costado-formula.png', 760, 470, 720, 5)}
   ${foot(2, 5)}`,
  `${zig(['#ffd400', '#000'], 120, 60, 240)}${vignette(.5)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:96px">...Y LOS<br><span class="tp">OTROS 4</span></div>
   <div class="z" style="top:430px;left:56px;width:620px">
     ${row('5', 'Electrolitos', '#ff2d87')}${row('6', 'Complejo B')}${row('7', 'Cafeína', '#ff2d87')}${row('8', 'Extracto de té verde', '#3ddc84')}
   </div>
   ${can('lata-trasera-nutrimental.png', 770, 470, 720, 4)}
   ${foot(3, 5)}`,
  `${rings(['#ff2d87', '#ffd400', '#000', '#ffd400'], 70, 62, 60)}${halo(70, 62, 430, 'rgba(255,255,255,.85)')}${vignette(.4)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:90px">Y TODO<br>ESTO <span class="ty">EN<br>355 mL</span></div>
   <div class="z" style="top:520px;left:56px;width:560px;display:grid;grid-template-columns:1fr 1fr;gap:30px">
     ${badge('0 g', 'azúcares añadidos', '#ffd400', -3)}${badge('200 mg', 'de cafeína', '#fff', 2)}
     ${badge('Uva', '+ té verde', '#3ddc84', 2)}${badge('MTY', 'Hecha en Monterrey', '#ff2d87', -2)}
   </div>
   ${can('lata-frente-creativity.png', 660, 420, 780, 6)}
   ${foot(4, 5)}`,
  `${zig(['#ff2d87', '#ffd400', '#000', '#ffd400'], 110, 70, 200)}${halo(74, 46, 460, 'rgba(255,255,255,.85)')}${vignette(.4)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:84px">COMENTA<br>CUÁNTOS<br><span class="ty">TE SABÍAS</span></div>
   <div class="z" style="left:56px;top:470px"><span class="chip" style="font-size:46px">Del 0 al 8</span></div>
   <div class="z card b" style="left:56px;top:590px;width:560px;font-size:42px">BRAIN+ Creativity. ¡Energía para la mente! En tu Smart Point o en:</div>
   <div class="z" style="left:56px;top:830px"><span class="chip">drinkbrainplus.com/tienda</span></div>
   ${can('lata-frente-creativity.png', 700, 330, 680, 6)}
   ${ley()}${foot(5, 5)}`,
];

// ================= B · ¿Cuál eres en diciembre? (jueves 10 dic) =================
const tipo = (n, t, s, c) => `<div class="card" style="padding:34px 36px;margin-bottom:60px"><div style="display:flex;align-items:center;gap:22px"><span class="num" style="font-size:140px;color:${c}">${n}</span><span style="font-size:62px;line-height:1.05">${t}</span></div><div style="font-family:Rubik;font-weight:500;font-size:46px;line-height:1.2;margin-top:16px">${s}</div></div>`;
const B = [
  `${quad([['#ff2d87', '#000'], ['#ffd400', '#ff2d87'], ['#ffd400', '#000'], ['#000', '#ff2d87']], 540, 760)}${halo(50, 56, 420, 'rgba(255,255,255,.9)')}${logo()}
   <div class="z" style="top:110px;left:0;right:0;text-align:center"><span class="t" style="font-size:118px">¿CUÁL</span><br><span class="t ty" style="font-size:118px">ERES EN</span><br><span class="t tp" style="font-size:110px">DICIEMBRE?</span></div>
   <div class="z num" style="left:90px;top:540px;font-size:170px">1</div><div class="z num" style="right:90px;top:540px;font-size:170px;color:#ff2d87">2</div>
   <div class="z num" style="left:90px;top:1000px;font-size:170px;color:#ff2d87">3</div><div class="z num" style="right:90px;top:1000px;font-size:170px">4</div>
   ${can('lata-frente-creativity.png', 540 - 140, 520, 740, 0)}
   ${foot(1, 5)}`,
  `${checker('#ffd400', '#ff2d87', 100, 26)}${vignette(.45)}${logo()}
   <div class="z" style="top:170px;left:56px;width:680px">
     ${tipo('1', 'El del cierre de año', 'Juntas, reportes y entregas antes del 20.', '#ff2d87')}
     ${tipo('2', 'El que no suelta el gym', 'Ni con posadas ni con frío falta al entreno.', '#ffd400')}
   </div>
   ${can('lata-costado-formula.png', 780, 620, 640, 5)}
   ${foot(2, 5)}`,
  `${checker('#ff2d87', '#000', 100, 26)}${vignette(.45)}${logo()}
   <div class="z" style="top:170px;left:56px;width:680px">
     ${tipo('3', 'El de los finales', 'Último empujón del semestre en la uni.', '#ffd400')}
     ${tipo('4', 'El del proyecto creativo', 'Diseña, edita, graba y crea. Diciembre es su lienzo.', '#ff2d87')}
   </div>
   ${can('lata-trasera-nutrimental.png', 790, 620, 640, 4)}
   ${foot(3, 5)}`,
  `${swirl('#ff2d87', '#ffd400', 720, 760, 5, '#000')}${halo(67, 56, 440, 'rgba(255,255,255,.9)')}${vignette(.3)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:94px">SEAS EL<br>QUE SEAS...</div>
   <div class="z card b" style="top:420px;left:56px;width:520px;font-size:46px">Tu BRAIN+ Creativity va contigo. Uva + té verde.</div>
   <div class="z" style="left:56px;top:700px"><span class="chip" style="font-size:44px">¡Energía para la mente!</span></div>
   ${can('lata-frente-creativity.png', 640, 400, 800, 5)}
   ${foot(4, 5)}`,
  `${quad([['#000', '#ffd400'], ['#ff2d87', '#000'], ['#ff2d87', '#ffd400'], ['#ffd400', '#000']], 540, 640)}${halo(74, 44, 460, 'rgba(255,255,255,.85)')}${vignette(.35)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:84px">COMENTA<br>TU NÚMERO<br><span class="ty">Y ETIQUETA<br>A TU 3</span></div>
   <div class="z card b" style="left:56px;top:620px;width:560px;font-size:42px">En tu Smart Point o en:</div>
   <div class="z" style="left:56px;top:760px"><span class="chip">drinkbrainplus.com/tienda</span></div>
   ${can('lata-frente-creativity.png', 700, 330, 680, 6)}
   ${ley()}${foot(5, 5)}`,
];

// ================= C · Aquí no hay cajero (sábado 12 dic) =================
const place = (n, t, s, c) => `<div class="card" style="display:flex;align-items:center;gap:22px;margin-bottom:22px;padding:14px 26px;border-style:dashed"><span class="num" style="font-size:88px;width:64px;text-align:center;color:${c}">${n}</span><span style="font-size:44px;line-height:1.05">${t}<span style="display:block;font-family:Rubik;font-weight:500;font-size:38px;margin-top:4px">${s}</span></span></div>`;
const C = [
  `${lava('#ff2d87', [[200, 250, 220, '#ffd400'], [880, 380, 260, '#000'], [300, 1150, 300, '#000'], [900, 1150, 240, '#ffd400'], [560, 720, 200, '#ffd400'], [80, 700, 160, '#000']])}${halo(70, 58, 420, 'rgba(255,255,255,.85)')}${logo()}
   <div class="z t" style="top:130px;left:50px;font-size:122px">AQUÍ NO<br>HAY <span class="ty">CAJERO</span></div>
   ${burst('#ffd400', 250, 820, 170, 215, 16)}
   <div class="z" style="left:105px;top:735px;width:290px;text-align:center;font-family:'Titan One';font-size:52px;line-height:1.05;color:#000">Y SÍ HAY<br>BRAIN+</div>
   ${can('lata-frente-creativity.png', 640, 440, 800, 7)}
   <div class="z" style="left:56px;top:1080px"><span class="chip">Desliza →</span></div>
   ${foot(1, 5)}`,
  `${lava('#000', [[150, 300, 240, '#ff2d87'], [950, 250, 200, '#ffd400'], [800, 1100, 280, '#ff2d87'], [200, 1200, 200, '#ffd400']])}${vignette(.3)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:92px">ASÍ SE<br>COMPRA EN UN<br><span class="ty">SMART POINT</span></div>
   <div class="z" style="top:520px;left:56px;width:620px">
     ${step('1', 'Llegas a tu Smart Point', '#ff2d87')}${step('2', 'Pagas con QR desde tu celular')}${step('3', 'Te llevas tu BRAIN+', '#ff2d87')}
   </div>
   ${can('lata-costado-formula.png', 770, 540, 680, 5)}
   ${foot(2, 5)}`,
  `${lava('#ffd400', [[150, 250, 230, '#ff2d87'], [980, 300, 220, '#000'], [880, 1150, 300, '#ff2d87'], [120, 1250, 220, '#000']])}${vignette(.3)}${logo()}
   <div class="z t" style="top:110px;left:56px;font-size:88px">¿DÓNDE<br><span class="tp">HAY UNO?</span></div>
   <div class="z" style="top:370px;left:56px;width:690px">
     ${place('1', 'BROSFIT GYM', 'Escobedo', '#ff2d87')}${place('2', 'Protein Shop Valle', 'Plaza Los Ríos, Del Valle, Monterrey', '#ffd400')}
     ${place('3', 'Hybrid GYM', 'San Jerónimo', '#ff2d87')}${place('4', 'Ludivina Lugo', 'Centro de Monterrey', '#ffd400')}
   </div>
   ${can('lata-frente-creativity.png', 800, 560, 640, 5)}
   ${foot(3, 5)}`,
  `${lava('#ff2d87', [[900, 260, 260, '#000'], [150, 500, 200, '#ffd400'], [700, 1200, 300, '#ffd400'], [100, 1200, 200, '#000']])}${halo(70, 58, 420, 'rgba(255,255,255,.85)')}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:92px">¿NINGUNO<br><span class="ty">TE QUEDA<br>CERCA?</span></div>
   <div class="z card b" style="left:56px;top:520px;width:540px">Pídela en línea en paquetes de 6, 12 y 24 latas:</div>
   <div class="z" style="left:56px;top:760px"><span class="chip">drinkbrainplus.com/tienda</span></div>
   ${can('lata-trasera-nutrimental.png', 680, 420, 800, 5)}
   ${foot(4, 5)}`,
  `${lava('#000', [[200, 260, 260, '#ffd400'], [950, 500, 240, '#ff2d87'], [600, 1150, 280, '#ff2d87'], [100, 900, 160, '#ffd400']])}${halo(74, 46, 440, 'rgba(255,255,255,.8)')}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:80px">MÁNDASELO<br>AL QUE SIEMPRE<br>PREGUNTA <span class="ty">«¿DÓNDE<br>LA VENDEN?»</span></div>
   <div class="z card b" style="left:56px;top:640px;width:560px;font-size:42px">Y guárdalo para tu próxima vuelta. Uva + té verde. ¡Energía para la mente!</div>
   ${can('lata-frente-creativity.png', 700, 330, 680, 6)}
   ${ley()}${foot(5, 5)}`,
];
(async () => {
  const sets = { A, B, C };
  fs.mkdirSync(path.join(D, 'out'), { recursive: true });
  fs.mkdirSync(path.join(D, 'src'), { recursive: true });
  let browser;
  try { browser = await chromium.launch(); } catch (e) { browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); }
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const [k, slides] of Object.entries(sets)) {
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>${slides.map((s, i) => `<div class="slide" id="s${i + 1}">${s}</div>`).join('')}</body></html>`;
    const f = path.join(D, 'src', `${k}.html`);
    fs.writeFileSync(f, html);
    await page.goto('file://' + f);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    for (let i = 1; i <= slides.length; i++) await page.locator('#s' + i).screenshot({ path: path.join(D, 'out', `${k}${i}.jpg`), type: 'jpeg', quality: 90 });
  }
  await browser.close();
  console.log('ok');
})();
