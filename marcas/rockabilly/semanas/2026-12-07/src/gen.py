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

CTA = """<div style='font-size:42px;line-height:1.3;font-weight:400'>Plaza Outlet Escobedo<br>Citadel San Nicolás</div>
<div class='alfa' style='font-size:50px;margin-top:20px'>WhatsApp 81 2418 8940</div>"""
slides = {}
AMA = '#F2C14E'

# ================= A · Querido amigo secreto (compartible) =================
def tag(inner, rot=-6, w=520):
    return f"""<div style='position:relative;width:{w}px;background:var(--crema);color:var(--negro);
 clip-path:polygon(70px 0,100% 0,100% 100%,70px 100%,0 50%);padding:34px 40px 34px 110px;transform:rotate({rot}deg);
 filter:drop-shadow(10px 12px 0 rgba(0,0,0,.5))'>
 <div style='position:absolute;left:34px;top:50%;width:30px;height:30px;margin-top:-15px;border-radius:50%;background:var(--negro)'></div>
 {inner}</div>"""

def bow(x, y, s=1):
    return f"""<div style='position:absolute;left:{x}px;top:{y}px;transform:scale({s});transform-origin:top left;z-index:30'>
 <div style='position:absolute;left:0;top:0;width:110px;height:80px;border:22px solid var(--rojo2);border-radius:60px 10px 10px 60px;transform:rotate(-18deg)'></div>
 <div style='position:absolute;left:120px;top:0;width:110px;height:80px;border:22px solid var(--rojo2);border-radius:10px 60px 60px 10px;transform:rotate(18deg)'></div>
 <div style='position:absolute;left:92px;top:14px;width:48px;height:52px;border-radius:12px;background:#8E0B0F'></div></div>"""

slides['A1'] = page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='inset:0;background-image:url({foto('hamburguesa-rockabilly.jpg')});background-position:center 62%'></div>
  <div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,17,16,.88) 0%,rgba(21,17,16,.35) 38%,rgba(21,17,16,0) 55%,rgba(21,17,16,.85) 100%)'></div>
  <div style='position:absolute;top:110px;left:0;right:0;text-align:center'>
    <div class='yt' style='font-size:120px;color:{AMA};line-height:1'>Querido</div>
    <div class='lg' style='font-size:176px;color:var(--crema);text-shadow:7px 7px 0 var(--rojo)'>amigo secreto:</div>
  </div>
  <div style='position:absolute;left:110px;top:560px'>
    {tag("<div style='font-size:34px;font-weight:600;letter-spacing:3px'>PISTA OFICIAL</div><div class='lg' style='font-size:84px;color:var(--rojo);margin-top:6px'>No quiero<br>calcetines</div>", -7, 470)}
  </div>
  <div style='position:absolute;left:0;right:0;bottom:100px;text-align:center'>
    <div style='font-size:46px;font-weight:600;letter-spacing:4px'>MÁNDASELO A TU AMIGO SECRETO →</div>
  </div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

def pista(n, no, si, img, pos='center'):
    return page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='left:0;top:0;width:1080px;height:830px;background-image:url({foto(img)});background-position:{pos}'></div>
  <div style='position:absolute;left:0;right:0;top:620px;height:210px;background:linear-gradient(0deg,var(--negro),rgba(21,17,16,0))'></div>
  <div style='position:absolute;top:0;bottom:0;left:820px;width:70px;background:var(--rojo2);box-shadow:inset 6px 0 0 #8E0B0F,inset -6px 0 0 #8E0B0F'></div>
  {bow(740, 70, 1)}
  <div style='position:absolute;left:90px;top:96px;background:var(--crema);color:var(--negro);padding:12px 28px;border-radius:8px;transform:rotate(-4deg);box-shadow:6px 6px 0 rgba(0,0,0,.55)'>
    <span class='alfa' style='font-size:40px;letter-spacing:2px'>PISTA #{n-1}</span></div>
  <div style='position:absolute;left:90px;right:90px;top:820px'>
    <div class='lg' style='font-size:92px;color:#bdb2a0;display:inline-block;position:relative'>{no}
      <div style='position:absolute;left:-10px;right:-10px;top:46%;height:12px;background:var(--rojo2);transform:rotate(-3deg)'></div></div>
    <div style='display:flex;align-items:baseline;gap:22px;margin-top:22px'>
      <div class='yt' style='font-size:96px;color:{AMA};flex:none'>Sí:</div>
      <div class='lg' style='font-size:112px;color:var(--crema)'>{si}</div>
    </div>
  </div>
  <div class='page' style='color:var(--crema)'>{n}/5</div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

slides['A2'] = pista(2, 'Ni otra taza', 'Bacon Texas<br>Burguer', 'hamburguesa-bacon-texas-burguer.jpg', '40% center')
slides['A3'] = pista(3, 'Ni calcetines de reno', 'Nachos para<br>los dos', 'nachos-rockabilly.jpg', 'center 50%')
slides['A4'] = pista(4, 'Ni el perfume del súper', 'Malteada de<br>chocolate', 'malteada-chocolate.jpg', 'center 40%')

slides['A5'] = page(f"""
<div class='s rays'>
  <div style='position:absolute;left:100px;right:100px;top:110px;bottom:110px;background:var(--crema);color:var(--negro);border-radius:26px;box-shadow:14px 16px 0 rgba(0,0,0,.5);text-align:center;padding-top:70px'>
    <div style='position:absolute;top:0;bottom:0;left:50%;width:60px;margin-left:-30px;background:var(--rojo2);opacity:.12'></div>
    <div class='lg' style='font-size:118px;color:var(--rojo);position:relative'>Mándaselo a tu<br>amigo secreto</div>
    <div class='yt' style='font-size:74px;margin-top:16px;position:relative'>o déjalo de pista en el grupo</div>
    <img src='{MASCOTA}' style='width:200px;margin-top:20px;position:relative'>
    <div style='position:relative;margin-top:10px'>{CTA}</div>
    <img src='{LOGO_ROJO}' style='width:260px;margin-top:26px;position:relative'>
  </div>
  <div class='grain'></div>
</div>""")

# ================= B · Frío afuera, antojo adentro (antojo) =================
def termo(level, h=760):
    # level 0-1
    tube = h-170
    fill = int(tube*level)
    ticks = ''.join(f"<div style='position:absolute;left:84px;top:{40+int(tube*i/10)}px;width:{34 if i%5==0 else 20}px;height:5px;background:var(--negro)'></div>" for i in range(11))
    return f"""<div style='position:relative;width:170px;height:{h}px;background:var(--crema);border:6px solid var(--negro);border-radius:85px;box-shadow:10px 12px 0 rgba(0,0,0,.5)'>
 <div style='position:absolute;left:52px;top:34px;width:42px;height:{tube+20}px;border-radius:21px;background:#e3d6bb;border:4px solid var(--negro);overflow:hidden'>
   <div style='position:absolute;left:0;right:0;bottom:0;height:{fill+20}px;background:var(--rojo2)'></div></div>
 {ticks}
 <div style='position:absolute;left:28px;bottom:24px;width:96px;height:96px;border-radius:50%;background:var(--rojo2);border:5px solid var(--negro)'></div>
</div>"""

slides['B1'] = page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='inset:0;background-image:url({foto('papa-asada-rockabilly.jpg')});background-position:46% center'></div>
  <div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,17,16,.92) 0%,rgba(21,17,16,.5) 36%,rgba(21,17,16,0) 58%,rgba(21,17,16,.75) 100%)'></div>
  <div style='position:absolute;top:104px;left:96px;right:300px'>
    <div class='lg' style='font-size:200px;color:#BFE3F0;text-shadow:7px 7px 0 #1d3f63'>Frío<br>afuera</div>
    <div class='yt' style='font-size:118px;color:{AMA};margin-top:-4px;line-height:1'>antojo adentro</div>
  </div>
  <div style='position:absolute;right:100px;top:110px;text-align:center'>
    {termo(.95, 640)}
    <div class='alfa' style='font-size:28px;letter-spacing:2px;margin-top:22px;background:var(--crema);color:var(--negro);padding:8px 14px;border-radius:6px'>ANTOJÓMETRO</div>
  </div>
  <div style='position:absolute;left:96px;bottom:100px'>
    <img src='{LOGO_CREMA}' style='width:300px;filter:drop-shadow(3px 3px 0 #000)'></div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

def frio(n, linea1, linea2, img, pos='center', nivel=''):
    return page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='inset:0;background-image:url({foto(img)});background-position:{pos}'></div>
  <div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(21,17,16,.0) 45%,rgba(21,17,16,.95) 78%)'></div>
  <div style='position:absolute;top:96px;right:96px;background:var(--crema);color:var(--negro);border:5px solid var(--negro);border-radius:12px;padding:10px 22px;text-align:center;transform:rotate(3deg);box-shadow:6px 6px 0 rgba(0,0,0,.5)'>
    <div style='font-size:26px;font-weight:600;letter-spacing:3px'>ANTOJÓMETRO</div>
    <div class='alfa' style='font-size:64px;color:var(--rojo);line-height:1.1'>{nivel}</div></div>
  <div style='position:absolute;left:90px;right:90px;bottom:150px'>
    <div style='font-size:48px;font-weight:600;letter-spacing:3px;color:#BFE3F0'>{linea1}</div>
    <div class='lg' style='font-size:128px;color:var(--crema);margin-top:10px'>{linea2}</div>
  </div>
  <div class='page' style='color:var(--crema)'>{n}/5</div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

slides['B2'] = frio(2, 'CHAMARRA: PUESTA.', 'Hot dog polaco:<br>en la mano.', 'hotdog-polaco.jpg', '58% center', '8/10')
slides['B3'] = frio(3, 'SI SE EMPAÑAN LOS LENTES…', 'Fue el vapor de los<br>tacos de trompo.', 'tacos-trompo.jpg', '50% center', '9/10')
slides['B4'] = frio(4, 'CUANDO TU MAMÁ DICE «ABRÍGATE»:', 'La Pizza Burguer<br>cuenta como capa.', 'hamburguesa-pizza.jpg', '44% center', '10/10')

slides['B5'] = page(f"""
<div class='s' style='background:#1d2b3a'>
  <div style='position:absolute;inset:0;background:repeating-linear-gradient(45deg,rgba(255,255,255,.035) 0 22px,transparent 22px 44px)'></div>
  <div style='position:absolute;left:96px;top:150px;width:170px'>{termo(1, 700)}</div>
  <div style='position:absolute;left:330px;right:90px;top:150px'>
    <div class='lg' style='font-size:136px;color:var(--crema)'>¿Cuál es tu<br><span style='color:{AMA}'>combo<br>anti-frío?</span></div>
    <div class='yt' style='font-size:66px;color:#BFE3F0;margin-top:20px;line-height:1.1'>coméntalo y guarda esto para el próximo frente frío</div>
  </div>
  <div style='position:absolute;left:90px;right:90px;bottom:120px;text-align:center;color:var(--crema)'>
    <div style='width:140px;height:6px;background:var(--rojo2);margin:0 auto 34px'></div>
    {CTA}
  </div>
  <div class='frame'></div><div class='grain'></div>
</div>""")

# ================= C · Hoy nadie lava trastes (planes) =================
NEON = "color:#FFF4E0;text-shadow:0 0 6px #fff,0 0 18px #FF3B3B,0 0 38px #FF2020,0 0 70px #C4161C"
slides['C1'] = page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='inset:0;background-image:url({foto('buffet-pizza2.jpg')});background-position:center;filter:brightness(.6) saturate(1.1)'></div>
  <div style='position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,rgba(21,17,16,.2),rgba(21,17,16,.85) 75%)'></div>
  <div style='position:absolute;left:90px;right:90px;top:190px;height:640px;border:8px solid #FF5A5A;border-radius:40px;box-shadow:0 0 18px #FF2020,inset 0 0 18px #FF2020'></div>
  <div style='position:absolute;left:0;right:0;top:250px;text-align:center'>
    <div class='yt' style='font-size:110px;color:#9FF2E6;text-shadow:0 0 8px #fff,0 0 26px #2BD9C4,0 0 50px #19A896'>Domingo oficial</div>
    <div class='lg' style='font-size:210px;{NEON};margin-top:14px;line-height:.9'>Hoy nadie<br>lava trastes</div>
  </div>
  <div style='position:absolute;left:0;right:0;bottom:110px;text-align:center'>
    <div style='display:inline-block;background:var(--crema);color:var(--negro);padding:14px 36px;border-radius:10px'>
      <span style='font-size:42px;font-weight:600;letter-spacing:3px'>LEE EL REGLAMENTO →</span></div>
  </div>
  <div class='grain'></div>
</div>""")

def regla(n, titulo, sub, img, pos='center'):
    return page(f"""
<div class='s' style='background:var(--negro)'>
  <div class='photo' style='left:0;top:0;width:1080px;height:900px;background-image:url({foto(img)});background-position:{pos}'></div>
  <div style='position:absolute;left:0;right:0;top:720px;height:180px;background:linear-gradient(0deg,var(--negro),rgba(21,17,16,0))'></div>
  <div style='position:absolute;left:80px;right:80px;top:800px;background:var(--crema);color:var(--negro);border-radius:26px;border:8px solid var(--rojo2);box-shadow:0 0 0 6px var(--crema),14px 16px 0 6px rgba(0,0,0,.6);padding:40px 56px 46px'>
    <div style='display:flex;align-items:center;gap:26px'>
      <div class='alfa' style='background:var(--rojo2);color:var(--crema);font-size:40px;padding:6px 22px;border-radius:8px;letter-spacing:2px'>REGLA {n-1}</div>
      <div style='flex:1;height:5px;background:var(--negro)'></div>
    </div>
    <div class='lg' style='font-size:136px;margin-top:22px;color:var(--negro)'>{titulo}</div>
    <div class='yt' style='font-size:64px;color:var(--rojo);margin-top:8px'>{sub}</div>
  </div>
  <div class='page' style='color:var(--crema);bottom:56px'>{n}/5</div>
  <div class='grain'></div>
</div>""")

slides['C2'] = regla(2, 'Nadie cocina', 'ni «nomás unos huevitos»', 'pizza-peperonni.jpg', 'center 62%')
slides['C3'] = regla(3, 'Nadie lava', 'ni el sartén de anoche', 'tacos-pirata.jpg', 'center 46%')
slides['C4'] = regla(4, 'Cada quien escoge', 'y nadie discute', 'boneless-pizza.jpg', 'center 45%')

slides['C5'] = page(f"""
<div class='s checker'>
  <div style='position:absolute;left:96px;right:96px;top:110px;bottom:110px;background:var(--negro);border-radius:30px;border:8px solid #FF5A5A;box-shadow:0 0 18px #FF2020,14px 14px 0 var(--rojo);text-align:center;padding-top:70px;color:var(--crema)'>
    <div class='lg' style='font-size:118px;{NEON}'>Etiqueta al que<br>siempre lava</div>
    <div class='yt' style='font-size:84px;color:#9FF2E6;margin-top:20px;text-shadow:0 0 22px #2BD9C4'>hoy descansa</div>
    <div style='width:140px;height:6px;background:var(--rojo2);margin:40px auto'></div>
    {CTA}
    <img src='{LOGO_CREMA}' style='width:280px;margin-top:40px'>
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
