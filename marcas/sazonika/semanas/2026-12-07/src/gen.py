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

# ================= A · Los 4 asadores (miércoles)
def tile(n,bg,col,q='?'):
    return f'<div style="background:{bg};color:{col};border-radius:30px;display:flex;align-items:center;justify-content:space-between;padding:0 40px"><span class="h" style="font-size:190px;line-height:1">{n}</span><span class="h" style="font-size:120px;opacity:.55">{q}</span></div>'
slides['A1']=page(f'''
<div style="position:relative;z-index:2;margin-top:24px">
<div class="h" style="font-size:118px;line-height:1.0">En toda asada<br>hay <span class="am">4 asadores.</span></div>
<div class="p" style="margin-top:22px;font-size:50px"><b>¿Cuál eres tú?</b> Sé honesto.</div></div>
<div style="position:absolute;left:84px;right:84px;bottom:150px;height:520px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:24px;z-index:2">
{tile(1,'#F4EFE6','#121110')}{tile(2,'#C8161D','#F4EFE6')}{tile(3,'#F2B33D','#121110')}{tile(4,'#2a2624','#F4EFE6')}</div>''',num='1/5')

def tipo(n,t,txt,acc,tc):
    return f'''<div style="display:flex;gap:34px;align-items:flex-start;margin-top:44px">
<span style="flex:none;width:140px;height:140px;border-radius:50%;background:{acc};color:{tc};display:grid;place-items:center;font:700 90px Oswald">{n}</span>
<div><div class="h" style="font-size:76px;line-height:1.04">{t}</div><div class="p" style="font-size:44px;margin-top:12px;max-width:700px">{txt}</div></div></div>'''
slides['A2']=page(f'''
<div class="mid">
{tipo(1,'El de «con sal<br>basta».','Jura que la carne no necesita nada más.','#121110','#F4EFE6')}
{tipo(2,'El que no suelta<br>las pinzas.','Nadie más toca el asador. Nadie.','#C8161D','#F4EFE6')}
</div>''','cream',num='2/5')
slides['A3']=page(f'''
<div class="mid">
{tipo(3,'El del<br><span class="am">secreto.</span>','Le preguntan qué le puso a la carne y solo sonríe.','#F2B33D','#121110')}
{tipo(4,'El que solo<br>llega a comer.','Y siempre pide la receta.','#F4EFE6','#121110')}
</div>''',num='3/5')
slides['A4']=page(f'''
<div style="position:relative;z-index:2;margin-top:30px">
<div class="p b" style="font-size:40px;letter-spacing:.12em;text-transform:uppercase;opacity:.85">El secreto del 3</div>
<div class="h" style="font-size:112px;line-height:1.03;margin-top:20px">No es solo<br>un sazonador.</div>
<div class="p" style="margin-top:28px;font-size:46px;max-width:620px">Es un <b>intensificador de sabores:</b> realza el sabor natural de la carne.</div></div>
<img src="{M}mockup.png" style="position:absolute;right:-250px;bottom:-50px;width:720px;transform:rotate(-6deg);filter:drop-shadow(0 30px 60px rgba(0,0,0,.55))">''','red',num='4/5')
slides['A5']=page(f'''
<div class="mid">
<div class="h" style="font-size:118px;line-height:1.03">¿Cuál eres:<br><span class="rd">1, 2, 3 o 4?</span></div>
<div class="p b" style="margin-top:40px;font-size:52px">Comenta tu número.</div>
<div class="p" style="margin-top:20px;font-size:46px">Y etiqueta al <b>«con sal basta»</b> de tu familia.</div>
<div class="p" style="margin-top:30px;font-size:42px">1 sobre de 30 g rinde aprox. 1 kg de carne.</div>
<div><div class="btn" style="margin-top:44px;background:#121110;color:#F4EFE6">sazonika.mx</div></div></div>''','amber',num='5/5',swipe=False)

# ================= B · Con frío también se asa (viernes)
slides['B1']=page(f'''
<div style="position:absolute;left:0;right:0;bottom:0;height:640px;background:url({M}grill.png) center 70%/cover;z-index:1"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(180deg,#F4EFE6 0%,rgba(244,239,230,0) 30%);z-index:1"></div>
<div style="position:relative;z-index:2;margin-top:20px">
<span class="k" style="background:#121110;color:#F4EFE6">Frente frío en N.L.</span>
<div class="h" style="font-size:124px;line-height:1.0;margin-top:28px">Bajó la<br>temperatura.<br><span class="rd">La asada no<br>se cancela.</span></div></div>
<div class="swipe" style="color:#F4EFE6;opacity:1;text-shadow:0 2px 10px rgba(0,0,0,.8)">Desliza &rarr;</div>''','cream',num='1/5',swipe=False)

def tip(n,t,txt):
    return f'''<div style="border-top:4px solid rgba(244,239,230,.2);padding-top:36px;margin-top:40px">
<div style="display:flex;align-items:baseline;gap:28px"><span class="h am" style="font-size:110px;line-height:.9">{n}</span><span class="h" style="font-size:76px;line-height:1.05">{t}</span></div>
<div class="p" style="font-size:46px;margin-top:16px">{txt}</div></div>'''
slides['B2']=page(f'''
<div class="mid">
<div class="h" style="font-size:72px;opacity:.9">4 ajustes para asar con frío</div>
{tip('01','Prende antes.','Con frío el carbón tarda más en agarrar brasa. Dale tiempo.')}
{tip('02','Tapa el asador.','Entre volteada y volteada, para no perder calor.')}
</div>''',num='2/5')
slides['B3']=page(f'''
<div class="mid">
{tip('03','Saca la carne antes.','Que no llegue helada del refri a la parrilla.').replace('rgba(244,239,230,.2)','rgba(18,17,16,.15)').replace('class="h am"','class="h rd"')}
{tip('04','Sazona bien.','Espolvorea Sazonika y cubre los dos lados antes de ponerla al fuego.').replace('rgba(244,239,230,.2)','rgba(18,17,16,.15)').replace('class="h am"','class="h rd"')}
</div>''','cream',num='3/5')
ic=''.join(f'<div style="text-align:center"><img src="{M}ic-{i}.png" style="width:150px;height:150px;border-radius:50%"><div style="font:800 30px Barlow;margin-top:10px;text-transform:uppercase;letter-spacing:.06em">{t}</div></div>' for i,t in [('res','Res'),('steaks','Steaks'),('pollo','Pollo'),('hamburguesas','Burgers')])
slides['B4']=page(f'''
<div style="position:relative;z-index:2;margin-top:24px">
<div class="h" style="font-size:100px;line-height:1.04">Afuera hace frío.<br><span class="am">En la parrilla, no.</span></div>
<div class="p" style="margin-top:24px;font-size:44px;max-width:900px">Un <b>intensificador de sabores</b> que realza el sabor natural de la carne.</div>
<div style="display:flex;justify-content:space-between;margin-top:44px;max-width:860px">{ic}</div></div>
<img src="{M}mockup.png" style="position:absolute;left:50%;transform:translateX(-50%);bottom:-90px;width:600px;filter:drop-shadow(0 30px 60px rgba(0,0,0,.6));z-index:1">''','red',num='4/5',swipe=False)
slides['B5']=page(f'''
<div class="mid">
<div class="h" style="font-size:110px;line-height:1.04">Guárdalo<br>para el <span class="rd">sábado.</span></div>
<div class="p" style="margin-top:36px;font-size:48px">Y mándaselo al que ya quería <b>cancelar la asada</b> por el frío.</div>
<div class="p" style="margin-top:30px;font-size:42px">Ristra de 10: <b>envío gratis</b> a todo México.</div>
<div><div class="btn" style="margin-top:44px;background:#121110;color:#F4EFE6">sazonika.mx</div></div></div>''','amber',num='5/5',swipe=False)

# ================= C · ¿Qué municipio? (sábado)
mun=[('Monterrey',0),('San Nicolás',0),('Escobedo',1),('Guadalupe',0),('Apodaca',0),('San Pedro',0),('Santa Catarina',0),('García',0),('Juárez',0)]
lst=''.join(f'<div class="h" style="font-size:64px;line-height:1.12;color:{"#C8161D" if h else "rgba(244,239,230,.32)"}">{m}{" ✓" if h else ""}</div>' for m,h in mun)
slides['C1']=page(f'''
<div style="position:relative;z-index:2;margin-top:20px">
<div class="h" style="font-size:108px;line-height:1.02">¿Qué municipio<br>hace la <span class="am">mejor<br>asada?</span></div></div>
<div style="position:absolute;right:84px;bottom:140px;text-align:right;z-index:2">{lst}</div>
<div style="position:absolute;left:84px;bottom:150px;z-index:2;max-width:380px" class="p"><b>Escobedo</b> ya<br>dio su voto.</div>''',num='1/5')
slides['C2']=page(f'''
<div style="position:relative;z-index:2;margin-top:24px">
<span class="k" style="background:#C8161D;color:#F4EFE6">Escobedo, N.L.</span>
<div class="h" style="font-size:74px;line-height:1.1;margin-top:28px">«Se nota la diferencia,<br>muy recomendable.»</div>
<div class="p" style="font-size:40px;margin-top:14px">Luis R. · lo usa en asados y hamburguesas</div></div>
<img src="{M}review-2.png" style="position:absolute;left:84px;right:84px;bottom:110px;width:912px;border-radius:28px;box-shadow:0 20px 50px rgba(0,0,0,.18);z-index:2">''','cream',num='2/5',swipe=False)
def voto(m,q,n):
    return f'<div style="border-left:10px solid #F2B33D;padding:8px 0 8px 34px;margin-top:40px"><div style="font:800 30px Barlow;letter-spacing:.14em;text-transform:uppercase;opacity:.8">{m}</div><div class="p" style="font-size:52px;margin-top:6px">«{q}»</div><div style="font:600 32px Barlow;opacity:.75;margin-top:6px">{n}</div></div>'
slides['C3']=page(f'''
<div class="mid">
<div class="h" style="font-size:88px;line-height:1.04">Tres municipios.<br><span class="am">La misma palabra.</span></div>
{voto('Monterrey','…realmente marca la <b>diferencia.</b>','Chef Roberto G.')}
{voto('Escobedo','Se nota la <b>diferencia.</b>','Luis R.')}
{voto('San Nicolás','…sí se nota la <b>diferencia.</b>','Andrea G.')}
</div>''',num='3/5')
slides['C4']=page(f'''
<div style="position:absolute;inset:0;background:url({M}grill.png) center 60%/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,17,16,.97) 0%,rgba(18,17,16,.93) 40%,rgba(18,17,16,0) 66%)"></div>
<div style="position:relative;z-index:2;margin-top:24px">
<div class="h" style="font-size:104px;line-height:1.02">Hecho en<br><span class="am">Nuevo León.</span></div>
<div class="p" style="margin-top:22px;font-size:44px;max-width:860px">Para la asada de <b>cualquier municipio:</b> un intensificador que realza el sabor de la carne.</div></div>''',num='4/5',swipe=False)
slides['C5']=page(f'''
<div class="mid">
<div class="h" style="font-size:112px;line-height:1.04">¿De dónde es<br>tu <span class="rd">asada?</span></div>
<div class="p b" style="margin-top:40px;font-size:52px">Comenta tu municipio.</div>
<div class="p" style="margin-top:20px;font-size:46px">A ver cuál junta más votos.</div>
<div class="p" style="margin-top:30px;font-size:42px">1 sobre de 30 g rinde aprox. 1 kg de carne.</div>
<div><div class="btn" style="margin-top:44px;background:#121110;color:#F4EFE6">sazonika.mx</div></div></div>''','amber',num='5/5',swipe=False)

os.makedirs(os.path.join(S,'html'),exist_ok=True)
os.makedirs(os.path.join(S,'out'),exist_ok=True)
for k,v in slides.items():
    open(os.path.join(S,'html',k+'.html'),'w').write(v)
print(len(slides))
