import os
S=os.path.dirname(os.path.abspath(__file__))
M='file:///home/claude/oficina-torres-media/marcas/sazonika/assets/'
F='file://'+S+'/node_modules/@fontsource/'
CSS=f"""
@font-face{{font-family:Oswald;font-weight:700;src:url({F}oswald/files/oswald-latin-700-normal.woff2)}}
@font-face{{font-family:Barlow;font-weight:400;src:url({F}barlow/files/barlow-latin-400-normal.woff2)}}
@font-face{{font-family:Barlow;font-weight:600;src:url({F}barlow/files/barlow-latin-600-normal.woff2)}}
@font-face{{font-family:Barlow;font-weight:800;src:url({F}barlow/files/barlow-latin-800-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:Barlow,sans-serif;color:#F4EFE6}}
.s{{position:relative;width:1080px;height:1350px;padding:84px;display:flex;flex-direction:column;overflow:hidden}}
.dark{{background:radial-gradient(ellipse at 80% 85%,rgba(200,22,29,.45) 0%,rgba(200,22,29,0) 55%),radial-gradient(ellipse at 15% 0%,rgba(242,179,61,.16) 0%,rgba(242,179,61,0) 45%),#121110}}
.cream{{background:#F4EFE6;color:#121110}}
.red{{background:radial-gradient(ellipse at 50% 110%,#7d0c11 0%,#C8161D 60%)}}
.amber{{background:#F2B33D;color:#121110}}
.top{{display:flex;justify-content:space-between;align-items:center;height:96px;position:relative;z-index:3}}
.top img{{height:84px}}
.n{{font:600 30px Barlow;letter-spacing:.08em;opacity:.75}}
.h{{font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:1.02}}
.mid{{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:90px;position:relative;z-index:2}}
.k{{display:inline-block;font:800 26px Barlow;letter-spacing:.14em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.swipe{{position:absolute;left:84px;bottom:70px;font:600 30px Barlow;letter-spacing:.06em;opacity:.8;z-index:3}}
.p{{font:400 46px/1.3 Barlow}}
.b{{font-weight:800}}
.am{{color:#F2B33D}}.rd{{color:#C8161D}}
.btn{{display:inline-block;font:800 52px Barlow;padding:24px 44px;border-radius:18px}}
"""
def page(body,cls='dark',num='',logo='logo-color.png',swipe=True,style=''):
    lg=f'<img src="{M}{logo}">' if logo else '<span></span>'
    sw='<div class="swipe">Desliza &rarr;</div>' if swipe else ''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s {cls}" style="{style}"><div class="top">{lg}<span class="n">{num}</span></div>{body}{sw}</div></body></html>'
slides={}

# ================= A · La prueba de la mitad (miércoles)
slides['A1']=page(f'''
<div style="position:absolute;left:0;right:0;bottom:0;height:560px;display:flex;z-index:1">
<div style="flex:1;background:#F4EFE6;color:#121110;display:flex;flex-direction:column;align-items:center;justify-content:center">
<div class="h" style="font-size:300px;line-height:.85">A</div><div class="h" style="font-size:150px;line-height:1;color:#C8161D">?</div></div>
<div style="flex:1;background:#C8161D;display:flex;flex-direction:column;align-items:center;justify-content:center">
<div class="h" style="font-size:300px;line-height:.85">B</div><div class="h am" style="font-size:150px;line-height:1">?</div></div></div>
<div style="position:relative;z-index:2;margin-top:30px">
<span class="k" style="background:#F2B33D;color:#121110">Para tu próxima asada</span>
<div class="h" style="font-size:150px;line-height:1.0;margin-top:30px">La prueba<br>de la <span class="am">mitad.</span></div>
<div class="p" style="margin-top:24px;font-size:44px">Tus invitados escogen <b>sin saber.</b></div></div>''',num='1/5',swipe=False)

def paso(n,tit,txt,cls,acc,num,extra=''):
    return page(f'''
<div class="mid">
<div style="display:flex;align-items:center;gap:30px">
<span style="flex:none;width:150px;height:150px;border-radius:50%;background:{acc};color:{'#121110' if acc=='#F2B33D' else '#F4EFE6'};display:grid;place-items:center;font:700 96px Oswald">{n}</span>
<span class="p b" style="font-size:40px;letter-spacing:.12em;text-transform:uppercase;opacity:.7">Paso {n} de 3</span></div>
<div class="h" style="font-size:126px;line-height:1.03;margin-top:46px">{tit}</div>
<div class="p" style="margin-top:40px;font-size:50px;max-width:880px">{txt}</div>{extra}</div>''',cls,num=num)

slides['A2']=paso(1,'Parte la<br>carne en dos.','<b>Mitad A:</b> como siempre la preparas.<br><b>Mitad B:</b> con Sazonika Original.','cream','#C8161D','2/5')
slides['A3']=paso(2,'Ásalas<br><span class="am">igualito.</span>','Mismo fuego, mismo tiempo, mismo corte. Y <b>no le digas a nadie</b> cuál es cuál.','dark','#F2B33D','3/5')
slides['A4']=page(f'''
<div style="position:relative;z-index:2;margin-top:30px">
<div style="display:flex;align-items:center;gap:30px">
<span style="flex:none;width:150px;height:150px;border-radius:50%;background:#121110;color:#F2B33D;display:grid;place-items:center;font:700 96px Oswald">3</span>
<span class="p b" style="font-size:40px;letter-spacing:.12em;text-transform:uppercase;opacity:.8">Paso 3 de 3</span></div>
<div class="h" style="font-size:112px;line-height:1.03;margin-top:40px">Que escojan<br>a ciegas.</div>
<div class="p" style="margin-top:30px;font-size:46px;max-width:860px">Un <b>intensificador de sabores</b> realza lo que ya trae la carne. Que decida el paladar.</div></div>
<img src="{M}mockup.png" style="position:absolute;right:-230px;bottom:-60px;width:700px;transform:rotate(-5deg);filter:drop-shadow(0 30px 60px rgba(0,0,0,.55))">''','red',num='4/5')
slides['A5']=page(f'''
<div class="mid">
<div class="h" style="font-size:124px;line-height:1.03">¿Cuál ganó:<br><span class="rd">la A o la B?</span></div>
<div class="p b" style="margin-top:40px;font-size:52px">Haz la prueba y comenta el resultado.</div>
<div class="p" style="margin-top:34px;font-size:44px">Para la mitad B: 1 sobre de 30 g<br>rinde aprox. 1 kg de carne.</div>
<div><div class="btn" style="margin-top:48px;background:#121110;color:#F4EFE6">sazonika.mx</div></div></div>''','amber',num='5/5',swipe=False)

# ================= B · Los 4 sábados de diciembre (viernes)
slides['B1']=page(f'''
<div style="position:absolute;inset:0;background:url({M}grill.png) center 65%/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,17,16,.95) 0%,rgba(18,17,16,.85) 42%,rgba(18,17,16,.1) 72%,rgba(18,17,16,.55) 100%)"></div>
<div style="position:relative;z-index:2;margin-top:30px">
<div class="h" style="font-size:132px;line-height:1.0">Diciembre<br>trae <span class="am">4 sábados.</span></div>
<div class="p" style="margin-top:30px;font-size:50px;max-width:860px">Ya te armamos <b>el menú de asada</b> para cada uno.</div>
<div class="k" style="margin-top:34px;background:#C8161D;color:#F4EFE6">Guárdalo</div></div>''',num='1/5')

def sab(d,ic,t,sub,hl=False):
    bg='#C8161D' if hl else '#fff'; col='#F4EFE6' if hl else '#121110'
    return f'''<div style="display:flex;align-items:center;gap:30px;background:{bg};color:{col};border-radius:28px;padding:22px 34px;box-shadow:0 12px 30px rgba(0,0,0,.08)">
<div style="width:150px;flex:none;text-align:center"><div style="font:800 26px Barlow;letter-spacing:.14em;opacity:.7">SÁB</div><div class="h" style="font-size:100px;line-height:.95">{d}</div></div>
<img src="{M}ic-{ic}.png" style="width:130px;height:130px;border-radius:50%;flex:none">
<div><div style="font:800 52px Barlow;line-height:1.05">{t}</div><div style="font:400 36px Barlow;opacity:.8;margin-top:6px">{sub}</div></div></div>'''
slides['B2']=page(f'''
<div class="mid" style="padding-bottom:110px">
<div class="h" style="font-size:96px">El menú de <span class="rd">diciembre</span></div>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:40px">
{sab(5,'steaks','Steaks','Para arrancar el mes')}
{sab(12,'hamburguesas','Hamburguesas','Para los que llegan con hambre')}
{sab(19,'pollo','Pollo a la parrilla','Para variarle')}
{sab(26,'parrilla','Parrillada','De todo un poco',True)}
</div></div>''','cream',num='2/5')

def pasito(n,t):
    return f'<div style="display:flex;gap:30px;align-items:center;margin-top:40px"><span class="h am" style="font-size:150px;line-height:.85;width:110px;flex:none">{n}</span><span class="p" style="font-size:50px">{t}</span></div>'
slides['B3']=page(f'''
<div class="mid">
<div class="h" style="font-size:104px;line-height:1.04">Mismo truco<br>los 4 sábados:</div>
{pasito(1,'<b>Espolvorea</b> Sazonika sobre la carne.')}
{pasito(2,'<b>Cubre bien</b> los dos lados.')}
{pasito(3,'<b>A la parrilla</b> y a esperar la pregunta.')}
</div>''',num='3/5')

slides['B4']=page(f'''
<div style="position:relative;z-index:2;margin-top:30px">
<div class="h" style="font-size:104px;line-height:1.04">Un solo sobre<br><span class="am">para todo el menú.</span></div>
<div class="p" style="margin-top:28px;font-size:46px;max-width:880px">Res, hamburguesas, pollo y parrilla. No es solo un sazonador: es un <b>intensificador de sabores.</b></div></div>
<img src="{M}mockup.png" style="position:absolute;left:50%;transform:translateX(-50%);bottom:-40px;width:760px;filter:drop-shadow(0 30px 60px rgba(0,0,0,.6))">''','red',num='4/5',swipe=False)

slides['B5']=page(f'''
<div class="mid">
<div class="h" style="font-size:112px;line-height:1.04">¿Qué sábado<br>te toca <span class="rd">asar?</span></div>
<div class="p b" style="margin-top:36px;font-size:52px">Comenta 5, 12, 19 o 26.</div>
<div class="p" style="margin-top:30px;font-size:44px">Y mándaselo a quien organiza las asadas.</div>
<div class="p" style="margin-top:34px;font-size:42px">Ristra de 10: <b>envío gratis</b> a todo México.</div>
<div><div class="btn" style="margin-top:44px;background:#121110;color:#F4EFE6">sazonika.mx</div></div></div>''','amber',num='5/5',swipe=False)

# ================= C · Comercios (domingo)
slides['C1']=page(f'''
<div style="position:absolute;inset:0;background:url({M}nl.png) center 60%/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,17,16,1) 0%,rgba(18,17,16,.93) 45%,rgba(18,17,16,.2) 75%,rgba(18,17,16,.5) 100%)"></div>
<div style="position:relative;z-index:2;margin-top:24px">
<span class="k" style="background:#F2B33D;color:#121110">Carnicerías · tienditas · minisúper</span>
<div class="h" style="font-size:108px;line-height:1.03;margin-top:32px">Ese espacio<br>junto a la caja<br><span class="am">puede trabajar<br>para ti.</span></div></div>''',num='1/5')

def caja(t,s,bg,col):
    return f'<div style="flex:1;background:{bg};color:{col};border-radius:30px;padding:40px 36px"><div style="font:800 30px Barlow;letter-spacing:.14em;text-transform:uppercase;opacity:.75">{t}</div><div class="h" style="font-size:78px;line-height:1.05;margin-top:18px">{s}</div></div>'
slides['C2']=page(f'''
<div class="mid">
<div class="h" style="font-size:110px;line-height:1.03">Sin invertir<br><span class="rd">un peso.</span></div>
<div style="display:flex;gap:26px;margin-top:50px">
{caja('Tú pones','El espacio','#121110','#F4EFE6')}
{caja('Nosotros','El producto','#C8161D','#F4EFE6')}</div>
<div class="p" style="margin-top:46px;font-size:48px">Te dejamos ristras de 10 sobres <b>a consignación.</b> Solo pagas lo que vendes.</div></div>''','cream',num='2/5')

def stat(big,small,acc,fs=130):
    return f'<div style="display:flex;align-items:center;gap:30px;border-bottom:3px solid rgba(244,239,230,.18);padding:30px 0"><span class="h" style="font-size:{fs}px;line-height:.9;color:{acc};width:380px;flex:none">{big}</span><span class="p" style="font-size:46px">{small}</span></div>'
slides['C3']=page(f'''
<div class="mid">
<div class="h" style="font-size:96px;margin-bottom:20px">Los números</div>
{stat('$29','precio al público por sobre','#F4EFE6')}
{stat('20%','para tu negocio: <b>$5.80</b> por sobre','#F2B33D')}
{stat('Semanal','liquidación: solo pagas lo vendido','#C8161D',96)}
</div>''',num='3/5')

blk=''.join('<div style="display:flex;gap:10px">'+''.join('<div style="width:34px;height:70px;border-radius:8px;background:#F4EFE6"></div>' for _ in range(10))+'</div>' for _ in range(2))
sem=''.join(f'<div style="display:flex;flex-direction:column;gap:12px;align-items:center"><div style="font:800 28px Barlow;letter-spacing:.1em">SEM {i}</div><div style="display:flex;flex-direction:column;gap:10px">'+''.join('<div style="display:flex;gap:6px">'+''.join('<div style="width:14px;height:44px;border-radius:4px;background:#F4EFE6"></div>' for _ in range(10))+'</div>' for _ in range(2))+'</div></div>' for i in range(1,5))
slides['C4']=page(f'''
<div class="mid">
<div class="p b" style="font-size:44px;opacity:.9">Ejemplo: 2 ristras por semana</div>
<div style="display:flex;justify-content:space-between;margin-top:40px">{sem}</div>
<div class="p" style="font-size:46px;margin-top:56px">Tu negocio gana</div>
<div class="h am" style="font-size:250px;line-height:.95">$464</div>
<div class="h" style="font-size:76px">al mes</div>
<div style="font:600 32px Barlow;opacity:.85;margin-top:36px">Ejemplo ilustrativo, no es una venta garantizada.</div></div>''','red',num='4/5')

slides['C5']=page(f'''
<div class="mid">
<div class="h" style="font-size:108px;line-height:1.04">Etiqueta a tu<br>carnicero de<br><span class="rd">confianza.</span></div>
<div class="p" style="margin-top:40px;font-size:46px">O escríbele a <b>Valeria</b> por WhatsApp:</div>
<div class="h" style="font-size:112px;margin-top:14px">81 8113 9153</div>
<div class="p b" style="margin-top:34px;font-size:42px">Hecho en Nuevo León · @sazonika.mty</div></div>''','amber',num='5/5',swipe=False)

os.makedirs(os.path.join(S,'html'),exist_ok=True)
for k,v in slides.items():
    open(os.path.join(S,'html',k+'.html'),'w').write(v)
print(len(slides))
