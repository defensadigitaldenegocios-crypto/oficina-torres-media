// BRAIN+ · semana 2026-11-30 · 3 carruseles 1080x1350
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

// ---------- fondos nuevos semana 2026-11-30 ----------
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

// ================= A · Lo checamos en 2027 (martes 1 dic) =================
const A = [
  `${tunnel(['#ffd400', '#ff2d87', '#000'], 760, 820, 14, 6, '#ffd400')}${halo(70, 62, 460, 'rgba(255,255,255,.8)')}${vignette(.35)}${logo()}
   <div class="z t" style="top:140px;left:50px;font-size:112px">¿ESO?<br>LO CHECAMOS<br>EN <span class="tp">2027</span></div>
   ${can('lata-frente-creativity.png', 650, 480, 740, 8)}
   <div class="z card b" style="left:56px;top:720px;width:500px;background:#000;color:#fff;border-color:#fff">El clásico de diciembre. ¿Te suena?</div>
   <div class="z" style="left:56px;top:960px"><span class="chip">Desliza →</span></div>
   ${foot(1, 5)}`,
  `${checker('#ff2d87', '#000', 96, 28)}${vignette(.55)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:100px">LA LISTA DE<br><span class="ty">DICIEMBRE</span></div>
   <div class="z" style="top:420px;left:56px;width:640px">
     ${box('Cerrar el proyecto')}${box('El regalo del intercambio')}${box('La presentación de fin de año')}${box('Los pendientes de todo el año')}
   </div>
   ${can('lata-costado-formula.png', 740, 520, 680, 5)}
   ${foot(2, 5)}`,
  `${rays('#ffd400', '#ff2d87', 68, 58, 20)}${halo(68, 58, 460, 'rgba(255,255,255,.9)')}${vignette(.35)}${logo()}
   <div class="z t" style="top:130px;left:56px;font-size:96px">Y PARA LO<br>QUE <span class="tp">SÍ</span> SALE<br>ESTE MES...</div>
   <div class="z card b" style="top:620px;left:56px;width:500px">Tu BRAIN+ Creativity. Uva + té verde.</div>
   <div class="z" style="left:56px;top:880px"><span class="chip" style="font-size:44px">¡Energía para la mente!</span></div>
   ${can('lata-frente-creativity.png', 640, 400, 780, 5)}
   ${foot(3, 5)}`,
  `${dots('#ff2d87', '#000', 780, 800)}${halo(72, 60, 420, 'rgba(255,212,0,.7)')}${vignette(.45)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:96px">¿QUÉ TRAE<br><span class="ty">LA LATA?</span></div>
   <div class="z" style="top:420px;left:56px;width:600px;display:grid;grid-template-columns:1fr 1fr;gap:26px">
     ${[['8', 'activos'], ['200 mg', 'de cafeína'], ['0 g', 'azúcares añadidos'], ['355 mL', 'por lata']].map(([n, t], i) => `<div class="card" style="text-align:center;padding:22px 12px;background:${i % 3 ? '#fff' : '#ffd400'}"><div class="num" style="font-size:${n.length > 3 ? 62 : 110}px;white-space:nowrap;color:#ff2d87">${n}</div><div style="font-size:40px;line-height:1.1;margin-top:10px">${t}</div></div>`).join('')}
   </div>
   ${can('lata-trasera-nutrimental.png', 770, 450, 740, 3)}
   ${foot(4, 5)}`,
  `${tunnel(['#ff2d87', '#ffd400', '#000'], 780, 640, 14, -6, '#000')}${halo(72, 48, 460, 'rgba(255,255,255,.8)')}${vignette(.4)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:84px">ETIQUETA AL<br>QUE YA DIJO<br><span class="ty">«EN 2027»</span></div>
   <div class="z" style="left:56px;top:520px"><span class="chip">drinkbrainplus.com/tienda</span></div>
   <div class="z card b" style="left:56px;top:640px;width:560px;font-size:42px">O búscala en tu Smart Point. Pagas con QR.</div>
   ${can('lata-frente-creativity.png', 700, 340, 680, 6)}
   ${ley()}${foot(5, 5)}`,
];

// ================= B · Enero ya viene / negocios (jueves 3 dic) =================
const B = [
  `${dots('#ffd400', '#000', 540, 620, 50)}${burst('#ff2d87', 540, 620, 300, 420, 20)}${vignette(.4)}${logo()}
   <div class="z t" style="top:130px;left:50px;right:50px;font-size:120px;text-align:center">ENERO<br><span class="ty">YA VIENE</span></div>
   ${can('lata-frente-creativity.png', 410, 470, 600, -3)}
   <div class="z" style="left:0;right:0;top:1090px;text-align:center"><span class="card b" style="display:inline-block;background:#ffd400">¿Tu negocio ya está listo?</span></div>
   ${foot(1, 5)}`,
  `${checker('#ffd400', '#ff2d87', 110, 34)}${vignette(.45)}${logo()}
   <div class="z t" style="top:130px;left:56px;font-size:96px">AÑO NUEVO,<br><span class="tp">PROPÓSITOS</span><br>NUEVOS</div>
   <div class="z card b" style="top:560px;left:56px;width:560px">Gyms, cafés, barberías y oficinas arrancan el año con todo.</div>
   <div class="z card b" style="top:870px;left:56px;width:560px;background:#000;color:#fff;border-color:#fff">¿Y el tuyo qué les va a ofrecer?</div>
   ${can('lata-costado-formula.png', 720, 470, 720, 5)}
   ${foot(2, 5)}`,
  `${tunnel(['#000', '#ff2d87', '#ffd400'], 800, 760, 14, 8, '#000')}${halo(74, 56, 420, 'rgba(255,255,255,.75)')}${vignette(.35)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:96px">PON UN<br><span class="ty">SMART POINT</span></div>
   <div class="z" style="top:430px;left:56px;width:620px">
     ${step('1', 'Tu cliente escanea el QR')}${step('2', 'Paga desde su celular', '#ff2d87')}${step('3', '¡Se lleva su BRAIN+!')}
   </div>
   ${can('lata-frente-creativity.png', 730, 470, 720, 4)}
   ${foot(3, 5)}`,
  `${rays('#ff2d87', '#000', 50, 100, 22)}${halo(50, 100, 520, 'rgba(255,212,0,.85)')}${vignette(.4)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:90px">ELLOS YA<br><span class="ty">LO TIENEN</span></div>
   <div class="z" style="top:430px;left:56px;width:660px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
     ${tile('BROSFIT GYM', 'Escobedo', '#fff')}${tile('Protein Shop Valle', 'Del Valle', '#ffd400')}${tile('Hybrid GYM', 'San Jerónimo', '#ffd400')}${tile('Ludivina Lugo', 'Centro de MTY', '#fff')}
   </div>
   <div class="z t" style="top:1000px;left:56px;font-size:76px">¿SIGUES <span class="tp">TÚ?</span></div>
   ${can('lata-frente-creativity.png', 770, 470, 680, 5)}
   ${foot(4, 5)}`,
  `${burst('#ffd400', 780, 700, 330, 470, 22)}${dots('#ff2d87', 'rgba(0,0,0,0)', 780, 700)}<div class="bg" style="background:#000;z-index:-1"></div>${vignette(.35)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:90px">ESCRÍBENOS<br><span class="ty">HOY</span></div>
   <div class="z" style="left:56px;top:380px"><span class="chip" style="font-size:58px;padding:18px 40px">WhatsApp 81 2909 0049</span></div>
   <div class="z card b" style="left:56px;top:560px;width:540px">Mándaselo al dueño de tu gym, café o barbería.</div>
   ${can('lata-frente-creativity.png', 700, 420, 660, 6)}
   ${ley()}${foot(5, 5)}`,
];

// ================= C · No todos lo ven / reto del tercer ojo (sábado 5 dic) =================
const bigEye = (x, y, w) => `<img src="${F('logo-tercer-ojo.png')}" style="position:absolute;z-index:1;left:${x}px;top:${y}px;width:${w}px;filter:drop-shadow(0 0 60px rgba(255,255,255,.7)) drop-shadow(14px 18px 0 #000)">`;
const C = [
  `${rays('#ff2d87', '#ffd400', 50, 44, 28)}${rings(['rgba(0,0,0,0)', 'rgba(0,0,0,.18)'], 50, 44, 50)}${halo(50, 44, 420, 'rgba(255,255,255,.9)')}${vignette(.45)}
   ${bigEye(300, 330, 480)}
   <div class="z t" style="top:100px;left:0;right:0;text-align:center;font-size:124px">NO TODOS<br></div>
   <div class="z t" style="top:830px;left:0;right:0;text-align:center;font-size:124px"><span class="tp">LO VEN</span></div>
   ${can('lata-frente-creativity.png', 810, 690, 530, 6)}
   <div class="z" style="left:56px;top:1080px"><span class="chip">¿Tú sí? Desliza →</span></div>
   ${foot(1, 5)}`,
  `${swirl('#ff2d87', '#ffd400', 1080, 1350, 5, '#000')}${vignette(.6)}${logo()}
   <div class="z t" style="top:130px;left:56px;font-size:92px">SI TÚ ERES<br>DE LOS QUE<br><span class="ty">VEN MÁS ALLÁ...</span></div>
   <div class="z card b" style="top:640px;left:56px;width:520px;background:#ff2d87;color:#fff">...este reto es tuyo.</div>
   ${can('lata-frente-creativity.png', 680, 450, 760, -5)}
   ${foot(2, 5)}`,
  `${checker('#000', '#ff2d87', 100, 30)}${halo(50, 50, 520, 'rgba(255,212,0,.75)')}${vignette(.4)}${logo()}
   <div class="z" style="top:200px;left:56px;width:680px">
     <div class="t" style="font-size:96px">ALINEA<br><span class="ty">LA LATA.</span></div>
     <div class="t" style="font-size:80px;margin-top:40px">ENFOCA TU<br><span class="tp">CREATIVIDAD.</span></div>
     <div class="t" style="font-size:74px;margin-top:40px">MUÉSTRANOS<br>TU <span class="ty">TERCER OJO.</span></div>
   </div>
   ${can('lata-frente-creativity.png', 730, 380, 800, 3)}
   ${foot(3, 5)}`,
  `${tunnel(['#ffd400', '#ff2d87', '#fff'], 800, 820, 14, 5, '#ffd400')}${vignette(.4)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:100px">CÓMO<br><span class="tp">ENTRAR</span></div>
   <div class="z" style="top:430px;left:56px;width:640px">
     ${step('1', 'Pon la lata frente a tu cara', '#ff2d87')}${step('2', 'Tómate la foto')}${step('3', 'Súbela y etiqueta a @drinkbrainplus', '#ff2d87')}
   </div>
   ${can('lata-costado-formula.png', 760, 560, 680, 4)}
   ${foot(4, 5)}`,
  `${dots('#ffd400', '#ff2d87', 800, 520, 52)}${halo(74, 40, 440, 'rgba(255,255,255,.85)')}${vignette(.4)}${logo()}
   <div class="z t" style="top:120px;left:56px;font-size:86px">ETIQUETA A 3<br>QUE <span class="ty">VEN MÁS<br>ALLÁ</span></div>
   <div class="z card b" style="left:56px;top:560px;width:560px">¿Sin lata? En tu Smart Point o en línea:</div>
   <div class="z" style="left:56px;top:770px"><span class="chip">drinkbrainplus.com/tienda</span></div>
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
