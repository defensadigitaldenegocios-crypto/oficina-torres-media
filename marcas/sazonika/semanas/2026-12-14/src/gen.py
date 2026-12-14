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

# ================= A · Adivina en 3 pistas (miércoles) — sin logo hasta la revelación
def bar(n,txt,on):
    bg='#F2B33D' if on else 'rgba(244,239,230,.08)'
    col='#121110' if on else 'rgba(244,239,230,.45)'
    return f'<div style="display:flex;align-items:center;gap:30px;background:{bg};color:{col};border-radius:24px;padding:26px 36px;margin-top:22px"><span class="h" style="font-size:44px;letter-spacing:.04em">Pista {n}</span><span style="font:600 40px Barlow">{txt}</span></div>'
slides['A1']=page(f'''
<div class="h" style="position:absolute;right:90px;top:440px;font-size:400px;line-height:1;color:#C8161D;z-index:1">?</div>
<div style="position:relative;z-index:2;margin-top:40px">
<div class="h" style="font-size:136px;line-height:.98">Adivina<br>en <span class="am">3 pistas.</span></div>
<div class="p" style="margin-top:26px;font-size:50px;max-width:560px">Está en la carne de los que <b>siempre</b> ganan la asada.</div></div>
<div style="position:absolute;left:84px;right:84px;bottom:150px;z-index:2">
{bar(1,'??????????',False)}{bar(2,'??????????',False)}{bar(3,'??????????',False)}</div>''',num='1/5',logo=None)

slides['A2']=page(f'''
<div class="mid">
<span class="k" style="background:#121110;color:#F4EFE6;align-self:flex-start">Pista 1</span>
<div class="h rd" style="font-size:330px;line-height:.95;margin-top:30px">30 g</div>
<div class="h" style="font-size:84px;line-height:1.05;margin-top:20px">Cabe en la bolsa<br>del pantalón.</div>
<div class="p" style="margin-top:24px">Y aun así es lo que más se nota en la parrilla.</div>
</div>''','cream',num='2/5',logo=None)

slides['A3']=page(f'''
<div class="mid">
<span class="k" style="background:#F2B33D;color:#121110;align-self:flex-start">Pista 2</span>
<div class="h am" style="font-size:330px;line-height:.95;margin-top:30px">1 kg</div>
<div class="h" style="font-size:84px;line-height:1.05;margin-top:20px">Con uno solo<br>sazonas aprox.<br>un kilo de carne.</div>
</div>''',num='3/5',logo=None)

slides['A4']=page(f'''
<div style="position:absolute;inset:0;background:url({M}nl.png) center 40%/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,17,16,0) 35%,rgba(18,17,16,.85) 62%,rgba(18,17,16,.97) 100%)"></div>
<div style="position:absolute;left:84px;right:84px;bottom:150px;z-index:2">
<span class="k" style="background:#C8161D;color:#F4EFE6">Pista 3</span>
<div class="h" style="font-size:96px;line-height:1.04;margin-top:26px">Nació a la sombra<br>del <span class="am">Cerro de la Silla.</span></div>
<div class="p" style="margin-top:16px;font-size:44px">Hecho en Nuevo León. ¿Ya sabes qué es?</div></div>
<div class="swipe" style="opacity:1">Desliza para la respuesta &rarr;</div>''',num='',logo=None,swipe=False,style='color:#F4EFE6')

slides['A5']=page(f'''
<div style="position:relative;z-index:2;margin-top:30px">
<div class="h" style="font-size:128px;line-height:1">Es Sazonika.</div>
<div class="p" style="margin-top:22px;font-size:46px;max-width:880px">Original · Umami Blend. No es solo un sazonador: es un <b>intensificador de sabores.</b></div>
<div class="p b" style="margin-top:28px;font-size:50px">¿En qué pista lo adivinaste? <br>Comenta 1, 2 o 3.</div></div>
<img src="{M}mockup.png" style="position:absolute;right:-120px;bottom:-60px;width:700px;transform:rotate(-6deg);filter:drop-shadow(0 30px 50px rgba(0,0,0,.35));z-index:1">
<div style="position:absolute;left:84px;bottom:90px;z-index:2"><div class="btn" style="background:#121110;color:#F4EFE6">sazonika.mx</div></div>''','amber',num='5/5',swipe=False)

# ================= B · ¿Y si este 24 el pavo se queda sin chamba? (viernes)
slides['B1']=page(f'''
<div style="position:absolute;inset:0;background:url({M}grill.png) center 70%/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,17,16,.96) 0%,rgba(18,17,16,.9) 38%,rgba(18,17,16,0) 64%)"></div>
<div style="position:relative;z-index:2;margin-top:20px">
<span class="k" style="background:#C8161D;color:#F4EFE6">Nochebuena</span>
<div class="h" style="font-size:120px;line-height:1;margin-top:28px">¿Y si este 24<br>el pavo se queda<br><span class="am">sin chamba?</span></div></div>
<div class="swipe" style="opacity:1;text-shadow:0 2px 10px rgba(0,0,0,.8)">Desliza &rarr;</div>''',num='1/5',swipe=False)

def opc(ic,n,t,txt,tc):
    return f'''<div style="display:flex;gap:40px;align-items:center;margin-top:52px">
<img src="{M}ic-{ic}.png" style="flex:none;width:200px;height:200px;border-radius:50%">
<div><div style="font:800 30px Barlow;letter-spacing:.14em;text-transform:uppercase;color:{tc}">Opción {n}</div>
<div class="h" style="font-size:80px;line-height:1.04;margin-top:6px">{t}</div><div class="p" style="font-size:44px;margin-top:8px">{txt}</div></div></div>'''
slides['B2']=page(f'''
<div class="mid">
<div class="h" style="font-size:78px;line-height:1.05">La cena del 24,<br><span class="rd">a la parrilla.</span></div>
{opc('steaks',1,'Steaks','Para el centro de la mesa.','#C8161D')}
{opc('pollo',2,'Pollo','Para los que no comen res.','#C8161D')}
</div>''','cream',num='2/5')
slides['B3']=page(f'''
<div class="mid">
{opc('hamburguesas',3,'Hamburguesas','Para los primos chicos.','#F2B33D')}
{opc('res',4,'Res para tacos','Para el recalentado del 25.','#F2B33D')}
</div>''',num='3/5')
slides['B4']=page(f'''
<div style="position:relative;z-index:2;margin-top:24px">
<div class="h" style="font-size:108px;line-height:1.02">Un solo sobre<br><span class="am">para todo el menú.</span></div>
<div class="p" style="margin-top:24px;font-size:46px;max-width:880px">Un <b>intensificador de sabores</b> que realza el sabor natural de la carne.</div></div>
<img src="{M}mockup.png" style="position:absolute;left:50%;transform:translateX(-50%);bottom:30px;width:660px;filter:drop-shadow(0 30px 60px rgba(0,0,0,.6));z-index:1">''','red',num='4/5',swipe=False)
slides['B5']=page(f'''
<div class="mid">
<div class="h" style="font-size:104px;line-height:1.04">Mándaselo a<br>quien <span class="rd">cocina el 24.</span></div>
<div class="p b" style="margin-top:40px;font-size:52px">Y comenta: ¿pavo o parrilla?</div>
<div class="p" style="margin-top:30px;font-size:42px">1 sobre de 30 g rinde aprox. 1 kg de carne.</div>
<div><div class="btn" style="margin-top:44px;background:#121110;color:#F4EFE6">sazonika.mx</div></div></div>''','amber',num='5/5',swipe=False)

# ================= C · El regalo para el asador de la familia (sábado)
slides['C1']=page(f'''
<div style="position:relative;z-index:2;margin-top:30px">
<div class="h" style="font-size:96px;line-height:1.04">Hay alguien en<br>tu familia que<br>siempre está en<br><span class="rd">la parrilla.</span></div></div>
<div style="position:absolute;right:70px;bottom:130px;width:620px;height:420px;background:#C8161D;color:#F4EFE6;border-radius:28px 28px 28px 28px;transform:rotate(-7deg);box-shadow:0 30px 60px rgba(0,0,0,.25);padding:56px 60px 0 120px;z-index:2;clip-path:polygon(70px 0,100% 0,100% 100%,70px 100%,0 50%)">
<div style="position:absolute;left:62px;top:50%;width:34px;height:34px;margin-top:-17px;border-radius:50%;background:#F4EFE6"></div>
<div style="font:800 30px Barlow;letter-spacing:.14em;text-transform:uppercase;opacity:.85">Para:</div>
<div class="h" style="font-size:66px;line-height:1.05;margin-top:6px">El asador<br>de la familia</div>
<div style="font:800 30px Barlow;letter-spacing:.14em;text-transform:uppercase;opacity:.85;margin-top:26px">De: <span style="display:inline-block;width:240px;border-bottom:4px solid rgba(244,239,230,.7)"></span></div></div>''','cream',num='1/5')
slides['C2']=page(f'''
<div class="mid">
<div class="h" style="font-size:96px;line-height:1.08;color:rgba(244,239,230,.4)"><s>Ya tiene mandil.</s><br><s>Ya tiene pinzas.</s><br><s>Ya tiene hielera.</s></div>
<div class="h" style="font-size:124px;line-height:1.02;margin-top:44px">Este año,<br><span class="am">regálale sabor.</span></div>
</div>''',num='2/5')
slides['C3']=page(f'''
<div style="position:relative;z-index:2;margin-top:24px">
<span class="k" style="background:#121110;color:#F4EFE6">Palabra de chef</span>
<div class="h" style="font-size:76px;line-height:1.08;margin-top:28px">«Realmente marca<br>la diferencia.»</div>
<div class="p" style="font-size:40px;margin-top:12px">Chef Roberto G. · Monterrey, N.L.</div></div>
<img src="{M}review-1.png" style="position:absolute;left:190px;bottom:80px;width:700px;border-radius:28px;box-shadow:0 20px 50px rgba(0,0,0,.18);z-index:2">''','cream',num='3/5',swipe=False)
slides['C4']=page(f'''
<div style="position:relative;z-index:2;margin-top:24px">
<div class="h" style="font-size:100px;line-height:1.02">Cabe en el<br><span class="am">intercambio.</span></div>
<div class="p" style="margin-top:22px;font-size:44px;max-width:900px">Sobre de 30 g · rinde aprox. 1 kg · Hecho en Nuevo León.</div>
<div class="p" style="margin-top:16px;font-size:44px;max-width:900px">En sazonika.mx: paquetes de 3, 6 y ristra de 10.</div></div>
<img src="{M}mockup.png" style="position:absolute;left:50%;transform:translateX(-50%);bottom:30px;width:640px;filter:drop-shadow(0 30px 60px rgba(0,0,0,.6));z-index:1">''','red',num='4/5',swipe=False)
slides['C5']=page(f'''
<div class="mid">
<div class="h" style="font-size:108px;line-height:1.04">Etiqueta al<br><span class="rd">asador</span> de<br>tu familia.</div>
<div class="p" style="margin-top:36px;font-size:48px">Que alguien capte la indirecta.</div>
<div class="p" style="margin-top:26px;font-size:42px">Ristra de 10: <b>envío gratis</b> a todo México.</div>
<div><div class="btn" style="margin-top:44px;background:#121110;color:#F4EFE6">sazonika.mx</div></div></div>''','amber',num='5/5',swipe=False)

os.makedirs(os.path.join(S,'html'),exist_ok=True)
os.makedirs(os.path.join(S,'out'),exist_ok=True)
for k,v in slides.items():
    open(os.path.join(S,'html',k+'.html'),'w').write(v)
print(len(slides))
