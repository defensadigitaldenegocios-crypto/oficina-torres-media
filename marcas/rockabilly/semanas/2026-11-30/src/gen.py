import os, asyncio
from playwright.async_api import async_playwright

R = '/home/claude/oficina-torres-media/marcas/rockabilly/assets'
F = 'file:///home/claude/redes-rockabilly/node_modules/@fontsource'
OUT = '/home/claude/redes-rockabilly/out'
SRC = '/home/claude/redes-rockabilly/src'
os.makedirs(OUT, exist_ok=True); os.makedirs(SRC, exist_ok=True)

def foto(n): return f'file://{R}/fotos/{n}'
LOGO_CREMA = f'file://{R}/rockandbilly-crema.png'
LOGO_ROJO = f'file://{R}/rockandbilly-rojo.png'
MASCOTA = f'file://{R}/malteada-feliz-1500.png'

GRAIN = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0'/></filter>"
         "<rect width='100%' height='100%' filter='url(%23n)'/></svg>")

CSS = f"""
@font-face{{font-family:'Yellowtail';src:url('{F}/yellowtail/files/yellowtail-latin-400-normal.woff2')}}
@font-face{{font-family:'League Gothic';src:url('{F}/league-gothic/files/league-gothic-latin-400-normal.woff2')}}
@font-face{{font-family:'Oswald';font-weight:400;src:url('{F}/oswald/files/oswald-latin-400-normal.woff2')}}
@font-face{{font-family:'Oswald';font-weight:600;src:url('{F}/oswald/files/oswald-latin-600-normal.woff2')}}
@font-face{{font-family:'Alfa Slab One';src:url('{F}/alfa-slab-one/files/alfa-slab-one-latin-400-normal.woff2')}}
:root{{--rojo:#A80E12;--rojo2:#C4161C;--crema:#F6ECD6;--negro:#151110;--menta:#7FD3C9}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;background:var(--negro)}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'Oswald';color:var(--crema)}}
.grain{{position:absolute;inset:0;background:url("{GRAIN}");opacity:.16;mix-blend-mode:multiply;pointer-events:none;z-index:50}}
.lg{{font-family:'League Gothic';text-transform:uppercase;line-height:.92;letter-spacing:1px}}
.yt{{font-family:'Yellowtail'}}
.alfa{{font-family:'Alfa Slab One'}}
.frame{{position:absolute;inset:34px;border:6px solid var(--crema);border-radius:26px;z-index:40;pointer-events:none}}
.frame:after{{content:'';position:absolute;inset:10px;border:2px solid var(--crema);border-radius:18px}}
.frame.r,.frame.r:after{{border-color:var(--rojo)}}
.checker{{background-color:#f3efe6;background-image:conic-gradient(#151110 25%,transparent 0 50%,#151110 0 75%,transparent 0);background-size:90px 90px}}
.rays{{background:repeating-conic-gradient(from 0deg at 50% 46%,var(--rojo2) 0 7.5deg,#B5121A 7.5deg 15deg)}}
.rays-c{{background:repeating-conic-gradient(from 0deg at 50% 46%,#F6ECD6 0 7.5deg,#EADBB8 7.5deg 15deg)}}
.photo{{position:absolute;background-size:cover;background-position:center}}
.page{{position:absolute;bottom:62px;right:74px;font-family:'Oswald';font-weight:600;font-size:30px;letter-spacing:4px;z-index:45}}
"""

def page(html, extra=''):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra}</style></head><body>{html}</body></html>"

def page(html, extra=''):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{extra}</style></head><body>{html}</body></html>"


CTA = """<div style='font-size:42px;line-height:1.3;font-weight:400'>Plaza Outlet Escobedo<br>Citadel San Nicolás</div>
<div class='alfa' style='font-size:50px;margin-top:20px'>WhatsApp 81 2418 8940</div>"""
slides = {}

# ================= A · Pendiente de diciembre (compartible) =================
CAL = "background:var(--crema);color:var(--negro);border-radius:10px;box-shadow:14px 16px 0 rgba(0,0,0,.55);overflow:hidden"
RINGS = "".join(f"<div style='position:absolute;top:-22px;left:{x}px;width:26px;height:56px;border-radius:14px;background:#2a2321;border:4px solid #8a8a8a'></div>" for x in (110,220,330,440,550,660))

slides['A1'] = page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='inset:0;background-image:url({foto('hotdog-polaco.jpg')});background-position:62% center;filter:brightness(.75)'></div>
  <div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,17,16,.45),rgba(21,17,16,.0) 50%,rgba(21,17,16,.8))'></div>
  <div style='position:absolute;left:130px;right:130px;top:110px;height:720px;{CAL};transform:rotate(-2deg);overflow:visible'>
    {RINGS}
    <div style='background:var(--rojo2);color:var(--crema);text-align:center;padding:46px 0 26px;border-radius:10px 10px 0 0'>
      <div class='lg' style='font-size:120px;letter-spacing:6px'>Diciembre</div>
    </div>
    <div style='padding:44px 60px;text-align:center'>
      <div class='alfa' style='font-size:40px;letter-spacing:6px;color:var(--rojo)'>PENDIENTE DEL AÑO</div>
      <div class='lg' style='font-size:128px;margin-top:26px;line-height:.95'>«A ver cuándo<br>nos vemos»</div>
      <div class='yt' style='font-size:78px;margin-top:30px;color:var(--rojo)'>se vence este mes</div>
    </div>
  </div>
  <div style='position:absolute;left:0;right:0;bottom:96px;text-align:center'>
    <div style='font-size:46px;font-weight:600;letter-spacing:4px'>MÁNDASELO A… &nbsp;→</div>
  </div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

def pendiente(n, a_quien, remate, img, pos='center'):
    return page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='left:0;top:0;width:1080px;height:860px;background-image:url({foto(img)});background-position:{pos}'></div>
  <div style='position:absolute;left:0;right:0;top:600px;height:260px;background:linear-gradient(0deg,var(--negro),rgba(21,17,16,0))'></div>
  <div style='position:absolute;top:90px;left:90px;width:240px;{CAL};text-align:center;transform:rotate(-4deg)'>
    <div class='lg' style='background:var(--rojo2);color:var(--crema);font-size:44px;padding:10px 0;letter-spacing:3px'>PENDIENTE</div>
    <div class='alfa' style='font-size:96px;line-height:1.15;padding-bottom:6px'>#{n-1}</div>
  </div>
  <div style='position:absolute;left:90px;right:90px;top:780px'>
    <div style='display:flex;align-items:flex-start;gap:34px'>
      <div style='flex:none;width:84px;height:84px;border:7px solid var(--crema);border-radius:10px;margin-top:14px'></div>
      <div>
        <div style='font-size:42px;font-weight:600;letter-spacing:4px;color:#F2C14E'>MÁNDASELO…</div>
        <div class='lg' style='font-size:104px;margin-top:8px'>{a_quien}</div>
      </div>
    </div>
    <div class='yt' style='font-size:66px;color:var(--crema);margin-top:26px;padding-left:118px'>{remate}</div>
  </div>
  <div class='page' style='color:var(--crema)'>{n}/5</div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

slides['A2'] = pendiente(2, 'Al que dijo «en<br>diciembre sí»', 'ya es diciembre, compa', 'hamburguesa-american-burguer.jpg', 'center 55%')
slides['A3'] = pendiente(3, 'A tu compa que no<br>ves desde la prepa', 'los nachos no se comen solos', 'nachos-rockabilly.jpg', 'center 50%')
slides['A4'] = pendiente(4, 'A la familia del<br>«la próxima»', 'la próxima ya llegó', 'pizza-peperonni.jpg', 'center 62%')

slides['A5'] = page(f"""
<div class='s rays'>
  <div style='position:absolute;left:100px;right:100px;top:100px;bottom:100px;{CAL};padding:0;text-align:center;overflow:visible'>
    {RINGS.replace('110px','90px')}
    <div class='lg' style='background:var(--rojo2);color:var(--crema);font-size:96px;padding:40px 0 20px;border-radius:10px 10px 0 0;letter-spacing:4px'>Pongan fecha</div>
    <div style='padding:40px 50px'>
      <div class='yt' style='font-size:84px;color:var(--rojo)'>mándaselo y quedan</div>
      <img src='{MASCOTA}' style='width:190px;margin-top:6px'>
      <div class='alfa' style='font-size:34px;letter-spacing:3px;margin:14px 0 14px'>PUNTO DE REUNIÓN</div>
      {CTA}
      <img src='{LOGO_ROJO}' style='width:280px;margin-top:24px'>
    </div>
  </div>
  <div class='grain'></div>
</div>""")

# ================= B · Diccionario del antojo =================
slides['B1'] = page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='inset:0;background-image:url({foto('hamburguesa-pizza.jpg')});background-position:42% center'></div>
  <div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,17,16,.92) 0%,rgba(21,17,16,.55) 34%,rgba(21,17,16,0) 55%,rgba(21,17,16,.0) 75%,rgba(21,17,16,.8) 100%)'></div>
  <div style='position:absolute;top:110px;left:0;right:0;text-align:center'>
    <div class='lg' style='font-size:170px;color:var(--crema);text-shadow:6px 6px 0 var(--rojo)'>Diccionario</div>
    <div class='yt' style='font-size:110px;color:#F2C14E;margin-top:-6px'>del antojo</div>
  </div>
  <div style='position:absolute;bottom:90px;left:90px;right:90px;display:flex;justify-content:space-between;align-items:flex-end'>
    <div style='background:var(--crema);color:var(--negro);padding:16px 30px;border-radius:8px;transform:rotate(-3deg);box-shadow:6px 6px 0 var(--rojo)'>
      <span class='alfa' style='font-size:38px;letter-spacing:2px'>EDICIÓN 1955</span></div>
    <img src='{LOGO_CREMA}' style='width:330px;filter:drop-shadow(3px 3px 0 #000)'>
  </div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

def entrada(n, palabra, tipo, defin, ej, img, pos='center'):
    return page(f"""
<div class='s' style='background:var(--crema)'>
  <div class='photo' style='left:0;top:0;width:1080px;height:700px;background-image:url({foto(img)});background-position:{pos}'></div>
  <div style='position:absolute;left:0;right:0;top:700px;height:14px;background:var(--rojo2)'></div>
  <div style='position:absolute;left:96px;right:96px;top:770px;color:var(--negro)'>
    <div style='display:flex;align-items:baseline;gap:24px'>
      <div class='lg' style='font-size:128px;color:var(--rojo)'>{palabra}</div>
      <div style='font-size:42px;font-style:italic'>{tipo}</div>
    </div>
    <div style='font-size:44px;line-height:1.3;margin-top:18px'>{defin}</div>
    <div class='yt' style='font-size:58px;margin-top:22px;color:#5b4a3e'>{ej}</div>
  </div>
  <div class='page' style='color:var(--rojo)'>{n}/5</div>
  <div class='frame r'></div><div class='grain'></div>
</div>""")

slides['B2'] = entrada(2, 'Hamburguesear', '(verbo)', 'Resolver cualquier plan con una burguer de pollo.', 'Ej.: «¿Qué hacemos hoy?» «Pues hamburguesear.»', 'hamburguesa-pollo.jpg', 'center 62%')
slides['B3'] = entrada(3, 'Malteadazo', '(sust.)', 'Primer trago de malteada de vainilla que te regresa a 1955.', 'Ej.: «Me di un malteadazo y vi a Elvis.»', 'malteada-vainilla.jpg', 'center 30%')
slides['B4'] = entrada(4, 'Bonelear', '(verbo)', 'Pedir boneless «para compartir» y no compartir ni uno.', 'Ej.: «Ya me bonelearon otra vez.»', 'bonneles-buffalo.jpg', 'center 58%')

slides['B5'] = page(f"""
<div class='s' style='background:var(--negro)'>
  <div style='position:absolute;left:96px;right:96px;top:150px;text-align:center'>
    <div class='lg' style='font-size:150px;color:var(--crema)'>¿Qué palabra<br><span style='color:#F2C14E'>le falta?</span></div>
    <div class='yt' style='font-size:80px;color:var(--crema);margin-top:18px'>escríbela en los comentarios</div>
    <div style='font-size:44px;margin-top:20px;color:var(--crema);font-weight:600;letter-spacing:2px'>Y GUARDA EL DICCIONARIO</div>
    <div style='width:140px;height:6px;background:var(--rojo2);margin:50px auto'></div>
    <div style='color:var(--crema)'>{CTA}</div>
    <img src='{LOGO_CREMA}' style='width:320px;margin-top:44px'>
  </div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

# ================= C · Ruta del domingo (planes) =================
def shield(num, w=420, fill='#F6ECD6', ink='#151110'):
    return f"""<svg width='{w}' height='{int(w*1.08)}' viewBox='0 0 200 216'>
<path d='M100 6 C125 22 160 20 190 10 C200 60 196 120 168 160 C150 186 124 200 100 210 C76 200 50 186 32 160 C4 120 0 60 10 10 C40 20 75 22 100 6 Z' fill='{fill}' stroke='{ink}' stroke-width='8'/>
<path d='M100 20 C122 33 152 33 179 25 C185 66 180 116 158 150 C142 174 122 186 100 196 C78 186 58 174 42 150 C20 116 15 66 21 25 C48 33 78 33 100 20 Z' fill='none' stroke='{ink}' stroke-width='3'/>
<rect x='22' y='44' width='156' height='40' fill='{ink}'/>
<text x='100' y='75' text-anchor='middle' font-family='League Gothic' font-size='34' fill='{fill}' letter-spacing='3'>RUTA</text>
<text x='100' y='170' text-anchor='middle' font-family='Alfa Slab One' font-size='76' fill='{ink}'>{num}</text>
</svg>"""

slides['C1'] = page(f"""
<div class='s checker'>
  <div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,17,16,.0),rgba(21,17,16,.15))'></div>
  <div style='position:absolute;left:80px;right:80px;top:90px;bottom:90px;background:var(--rojo2);border-radius:30px;box-shadow:14px 14px 0 var(--negro);text-align:center;padding-top:60px'>
    <div class='yt' style='font-size:104px;color:var(--crema)'>Ruta del domingo</div>
    <div style='margin-top:6px'>{shield('50', 330)}</div>
    <div class='lg' style='font-size:118px;color:var(--crema);margin-top:14px;line-height:.95'>¿Escobedo o<br>San Nicolás?</div>
    <div style='display:inline-block;margin-top:34px;background:var(--crema);color:var(--negro);padding:12px 34px;border-radius:10px'>
      <span style='font-size:42px;font-weight:600;letter-spacing:3px'>ELIGE TU SALIDA →</span></div>
  </div>
  <div class='grain'></div>
</div>""")

def salida(n, letra, lugar, dir1, dir2, img, pos='center'):
    return page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='inset:0;background-image:url({foto(img)});background-position:{pos}'></div>
  <div style='position:absolute;left:0;right:0;bottom:0;height:720px;background:linear-gradient(0deg,rgba(21,17,16,.97) 45%,rgba(21,17,16,0))'></div>
  <div style='position:absolute;top:90px;right:90px'>{shield(letra, 210)}</div>
  <div style='position:absolute;left:90px;right:90px;bottom:150px'>
    <div style='display:inline-block;background:#1E6B47;border:5px solid var(--crema);border-radius:14px;padding:14px 34px;box-shadow:6px 6px 0 rgba(0,0,0,.6)'>
      <div style='font-size:40px;font-weight:600;letter-spacing:4px;color:var(--crema)'>SALIDA {letra} →</div>
      <div class='lg' style='font-size:118px;color:var(--crema)'>{lugar}</div>
    </div>
    <div style='font-size:44px;color:var(--crema);margin-top:30px;line-height:1.3'>{dir1}<br>{dir2}</div>
  </div>
  <div class='page' style='color:var(--crema)'>{n}/5</div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

slides['C2'] = salida(2, 'E', 'Escobedo', 'Plaza Outlet Escobedo', 'Av. Manuel L. Barragán 220', 'tacos-pirata.jpg', 'center 45%')
slides['C3'] = salida(3, 'SN', 'San Nicolás', 'Citadel San Nicolás', 'Av. Rómulo Garza 410, Col. La Fe', 'papa-asada-rockabilly.jpg', '40% center')

slides['C4'] = page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='left:0;top:0;width:1080px;height:830px;background-image:url({foto('buffet-pizza2.jpg')});background-position:center'></div>
  <div style='position:absolute;left:0;right:0;top:640px;height:190px;background:linear-gradient(0deg,var(--negro),rgba(21,17,16,0))'></div>
  <div style='position:absolute;top:90px;left:90px;background:#F2C14E;color:var(--negro);padding:14px 30px;border:5px solid var(--negro);border-radius:12px;transform:rotate(-3deg)'>
    <span class='alfa' style='font-size:42px;letter-spacing:2px'>PARADA OBLIGADA</span></div>
  <div style='position:absolute;left:90px;right:90px;top:900px;text-align:center'>
    <div class='lg' style='font-size:130px;color:var(--crema)'>¿Van todos?</div>
    <div class='yt' style='font-size:80px;color:#F2C14E;margin-top:10px'>el buffet los pone de acuerdo</div>
  </div>
  <div class='page' style='color:var(--crema)'>4/5</div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

slides['C5'] = page(f"""
<div class='s checker'>
  <div style='position:absolute;left:100px;right:100px;top:120px;bottom:120px;background:var(--crema);color:var(--negro);border-radius:30px;box-shadow:14px 14px 0 var(--negro);text-align:center;padding-top:60px'>
    <div class='lg' style='font-size:120px;color:var(--rojo)'>Comenta tu salida</div>
    <div style='display:flex;justify-content:center;gap:50px;margin-top:30px'>{shield('E',190)}{shield('SN',190)}</div>
    <div class='yt' style='font-size:68px;margin-top:20px'>y etiqueta a quien maneja</div>
    <div style='width:140px;height:6px;background:var(--rojo);margin:30px auto'></div>
    <div class='alfa' style='font-size:50px'>WhatsApp 81 2418 8940</div>
    <img src='{LOGO_ROJO}' style='width:290px;margin-top:30px'>
  </div>
  <div class='grain'></div>
</div>""")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':1080,'height':1350})
        for k, html in slides.items():
            path = f'{SRC}/{k}.html'
            open(path,'w').write(html)
            await pg.goto('file://'+path)
            await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'{OUT}/{k}.png')
        await b.close()
    from PIL import Image
    for k in slides:
        Image.open(f'{OUT}/{k}.png').convert('RGB').save(f'{OUT}/{k}.jpg', quality=90)
        os.remove(f'{OUT}/{k}.png')
    for c in 'ABC':
        ims=[Image.open(f'{OUT}/{c}{i}.jpg').resize((432,540)) for i in range(1,6)]
        st=Image.new('RGB',(432*5+40,540),'white')
        for i,im in enumerate(ims): st.paste(im,(i*442,0))
        st.save(f'/home/claude/redes-rockabilly/tira_{c}.jpg',quality=85)
asyncio.run(main())
