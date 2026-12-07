exec(open('/home/claude/redes-brosfit/base.py').read())
INK='#151515'; BONE='#f1ece2'
import math

# ---------- A · Lotería del gym ----------
def ico(k, s=220):
    c = {
    'tupper': f'<rect x="30" y="70" width="140" height="80" rx="16" fill="{BONE}" stroke="{INK}" stroke-width="6"/><rect x="22" y="54" width="156" height="26" rx="10" fill="{RED}" stroke="{INK}" stroke-width="6"/><rect x="30" y="100" width="140" height="12" fill="#d8cfbf"/><path d="M60 40c0-12 10-12 10-24M100 40c0-12 10-12 10-24M140 40c0-12 10-12 10-24" stroke="#8d877d" stroke-width="5" fill="none" stroke-linecap="round"/>',
    'olla': f'<path d="M36 80h128v54c0 18-14 30-32 30H68c-18 0-32-12-32-30z" fill="{RED}" stroke="{INK}" stroke-width="6"/><rect x="26" y="70" width="148" height="18" rx="8" fill="{BONE}" stroke="{INK}" stroke-width="6"/><rect x="16" y="94" width="22" height="12" rx="5" fill="{INK}"/><rect x="162" y="94" width="22" height="12" rx="5" fill="{INK}"/><path d="M70 58c-8-12 8-18 0-34M100 58c-8-12 8-18 0-34M130 58c-8-12 8-18 0-34" stroke="#8d877d" stroke-width="6" fill="none" stroke-linecap="round"/>',
    'excusa': f'<path d="M24 34h152a14 14 0 0 1 14 14v70a14 14 0 0 1-14 14H90l-36 30v-30H24a14 14 0 0 1-14-14V48a14 14 0 0 1 14-14z" fill="{BONE}" stroke="{INK}" stroke-width="6"/><text x="100" y="98" text-anchor="middle" font-family="Anton" font-size="40" fill="{RED}">AHORITA</text>',
    'fantasma': f'<path d="M40 170V86a60 60 0 0 1 120 0v84l-20-16-20 16-20-16-20 16-20-16z" fill="{BONE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><circle cx="78" cy="88" r="10" fill="{INK}"/><circle cx="122" cy="88" r="10" fill="{INK}"/><ellipse cx="100" cy="122" rx="12" ry="16" fill="{RED}"/>',
    'lunes': f'<rect x="30" y="36" width="140" height="130" rx="14" fill="{BONE}" stroke="{INK}" stroke-width="6"/><rect x="30" y="36" width="140" height="38" rx="14" fill="{RED}" stroke="{INK}" stroke-width="6"/><rect x="58" y="22" width="12" height="28" rx="5" fill="{INK}"/><rect x="130" y="22" width="12" height="28" rx="5" fill="{INK}"/><text x="100" y="150" text-anchor="middle" font-family="Anton" font-size="70" fill="{INK}">L</text>',
    'pesa': f'<g transform="translate(-10,60)"><rect x="40" y="34" width="140" height="12" rx="4" fill="{INK}"/><rect x="18" y="4" width="28" height="72" rx="6" fill="{BONE}" stroke="{INK}" stroke-width="5"/><rect x="174" y="4" width="28" height="72" rx="6" fill="{BONE}" stroke="{INK}" stroke-width="5"/><rect x="0" y="18" width="20" height="44" rx="5" fill="{INK}"/><rect x="200" y="18" width="20" height="44" rx="5" fill="{INK}"/></g>',
    }[k]
    return f'<svg width="{s}" height="{s}" viewBox="0 0 200 200">{c}</svg>'

def carta(num, name, k, w=400, rot=0, hot=False):
    h = int(w*1.5)
    inner_bg = RED if hot else '#e9e1d2'
    return f'''<div style="width:{w}px;height:{h}px;background:{BONE};border-radius:{int(w*.05)}px;padding:{int(w*.05)}px;transform:rotate({rot}deg);box-shadow:0 26px 50px rgba(0,0,0,.55);flex:none;color:{INK}">
<div style="width:100%;height:100%;border:{max(4,int(w*.012))}px solid {INK};border-radius:{int(w*.03)}px;display:flex;flex-direction:column;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center;padding:{int(w*.03)}px {int(w*.05)}px 0"><span class="h" style="font-size:{int(w*.15)}px;color:{RED if not hot else INK}">{num}</span></div>
<div style="flex:1;margin:{int(w*.02)}px {int(w*.06)}px;background:{inner_bg};border-radius:{int(w*.03)}px;display:flex;align-items:center;justify-content:center">{ico(k, int(w*.62))}</div>
<div class="h" style="text-align:center;white-space:nowrap;font-size:{int(w*(.115 if len(name)<=10 else .095))}px;padding:{int(w*.025)}px 0 {int(w*.045)}px;letter-spacing:1px">{name}</div>
</div></div>'''

page('A1', f"""<div class="wrap">
<div class="kick">Edición diciembre</div>
<div class="h" style="font-size:168px;margin-top:16px">LOTERÍA<br>DEL <span class="red">GYM</span></div>
<div style="display:flex;justify-content:center;margin-top:46px;height:500px;position:relative">
<div style="position:absolute;left:40px;top:40px">{carta(1,'EL TUPPER','tupper',300,-10)}</div>
<div style="position:absolute;left:306px;top:0;z-index:2">{carta(5,'EL LUNES','lunes',300,0)}</div>
<div style="position:absolute;left:572px;top:40px">{carta(4,'EL FANTASMA','fantasma',300,10)}</div>
</div>
<div class="body" style="margin-top:20px;font-size:52px">¿Qué carta te va a salir <span class="hl">este mes?</span></div>
</div>""", 1, 5, gx='85%', gy='18%')

def par(n, pill, c1, c2, gx, gy):
    cols = ''.join(f'''<div style="width:420px;display:flex;flex-direction:column;align-items:center">
{carta(a,b,k,400,0,hot)}<div style="font-size:44px;line-height:1.12;text-align:center;margin-top:30px;font-weight:700;color:#e6dfd3">«{v}»</div></div>''' for a,b,k,v,hot in (c1,c2))
    page('A%d'%n, f"""<div class="wrap">
<div class="pill" style="align-self:flex-start">{pill}</div>
<div style="display:flex;justify-content:space-between;margin-top:40px">{cols}</div>
</div>""", n, 5, gx=gx, gy=gy)

par(2,'CORRE Y SE VA…',(1,'EL TUPPER','tupper','Fue a la posada y regresó con tres',False),(2,'EL RECALENTADO','olla','Sigue en la estufa desde el 12',False),'20%','70%')
par(3,'LA QUE NO FALLA',(3,'LA EXCUSA','excusa','Hace frío. Ahorita no.',False),(4,'EL FANTASMA','fantasma','Dicen que entrena. Nadie lo ha visto.',False),'80%','65%')
par(4,'Y LA QUE GANA',(5,'EL LUNES','lunes','Siempre viene… pero nunca llega',False),(6,'EL QUE SÍ VA','pesa','Posada en la noche, gym en la mañana',True),'25%','60%')

page('A5', f"""<div class="wrap">
<div class="h" style="font-size:190px;line-height:.9"><span class="red">¡LOTERÍA!</span></div>
<div class="body" style="margin-top:30px;font-size:52px">Llena tu tabla con la carta 6 y <span class="hl">llega a enero entrenando.</span></div>
<div class="h" style="font-size:66px;margin:44px 0 40px">ETIQUETA A TU COMPA<br>CON SU <span class="red">CARTA</span></div>
<div class="cta" style="align-self:flex-start">{WA}<div><small>Escríbenos por WhatsApp</small>81 2909 0049</div></div>
<div style="font-size:40px;color:#e6dfd3;margin-top:22px">o mándanos DM aquí en <span class="red" style="font-weight:800">@brosfitgym</span></div>
</div>""", 5, 5, gx='85%', gy='15%')

# ---------- B · Vuelo a enero ----------
def barcode(w=150, h=300):
    import random; random.seed(7)
    bars=''; x=0
    while x < h:
        t = random.choice([3,4,6,9]); bars += f'<rect x="0" y="{x}" width="{w}" height="{t}" fill="{INK}"/>'; x += t + random.choice([3,5,7])
    return f'<svg width="{w}" height="{h}">{bars}</svg>'

def campo(lbl, val, size=60, color=INK):
    return f'<div><div style="font-size:26px;letter-spacing:4px;color:#7a746a;font-weight:800">{lbl}</div><div class="h" style="font-size:{size}px;color:{color};line-height:1.05;margin-top:4px">{val}</div></div>'

def pase(w=912, stamp=False):
    st = f'''<div style="position:absolute;left:150px;top:120px;transform:rotate(-14deg);border:10px solid {RED};color:{RED};border-radius:18px;padding:6px 34px;font-family:Anton;font-size:120px;letter-spacing:6px;background:rgba(241,236,226,.82)">PERDIDO</div>''' if stamp else ''
    return f'''<div style="width:{w}px;display:flex;border-radius:24px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.5);position:relative;color:{INK}">
<div style="flex:1;background:{BONE};padding:0 0 34px">
<div style="background:{RED};color:#fff;padding:20px 40px;display:flex;justify-content:space-between;align-items:center"><span class="h" style="font-size:44px;letter-spacing:3px">PASE DE ABORDAR</span><svg width="64" height="64" viewBox="0 0 24 24"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z" fill="#fff"/></svg></div>
<div style="display:flex;align-items:center;gap:30px;padding:30px 40px 10px">
<div><div style="font-size:26px;letter-spacing:4px;color:#7a746a;font-weight:800">DE</div><div class="h" style="font-size:120px;line-height:1">DIC</div></div>
<svg width="120" height="40" viewBox="0 0 120 40"><path d="M4 20h100" stroke="{RED}" stroke-width="6" stroke-dasharray="12 10"/><path d="M98 6l16 14-16 14" stroke="{RED}" stroke-width="6" fill="none"/></svg>
<div><div style="font-size:26px;letter-spacing:4px;color:#7a746a;font-weight:800">A</div><div class="h" style="font-size:120px;line-height:1;color:{RED}">ENE</div></div></div>
<div style="display:flex;gap:50px;padding:16px 40px 0">{campo('PASAJERO','TÚ',54)}{campo('VUELO','LAE-2027',54)}{campo('PUERTA','BROSFIT',54,RED)}</div>
<div style="padding:24px 40px 0">{campo('EL ABORDAJE CIERRA','31 DE DICIEMBRE',62)}</div>
</div>
<div style="width:200px;background:#e3dac9;border-left:6px dashed #9b9488;display:flex;align-items:center;justify-content:center">{barcode(120,380)}</div>
{st}</div>'''

page('B1', f"""<div class="wrap">
<div class="kick">Llega a enero entrenando</div>
<div class="h" style="font-size:120px;margin-top:18px">TU VUELO A ENERO<br><span class="red">YA ESTÁ ABORDANDO</span></div>
<div style="margin-top:56px;transform:rotate(-2deg)">{pase()}</div>
<div style="margin-top:50px;font-size:42px;color:#bdb6aa">¿Lo tomas o lo pierdes? Desliza →</div>
</div>""", 1, 5, gx='80%', gy='70%')

def item(t, ok, size=52):
    ic = (f'<svg width="60" height="60" viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="{RED}"/><path d="M11 21l6 6 12-13" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>' if ok else
          '<svg width="60" height="60" viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="#3a3a3a"/><path d="M13 13l14 14M27 13L13 27" stroke="#a59e93" stroke-width="5" stroke-linecap="round"/></svg>')
    return f'<div style="display:flex;gap:24px;align-items:center;margin-top:24px">{ic}<div style="font-size:{size}px;line-height:1.1;font-weight:{800 if ok else 700};{"" if ok else "color:#c9c2b6;text-decoration:line-through;text-decoration-color:"+RED}">{t}</div></div>'

def tag(t, red):
    return f'<div style="display:inline-block;background:{RED if red else "#3a3a3a"};color:#fff;font-family:Anton;font-size:44px;letter-spacing:3px;padding:10px 26px;border-radius:12px">{t}</div>'

page('B2', f"""<div class="wrap">
<div class="pill" style="align-self:flex-start">REVISIÓN DE EQUIPAJE</div>
<div class="h" style="font-size:96px;margin:26px 0 30px">¿QUÉ SUBE<br><span class="red">CONTIGO?</span></div>
<div class="card" style="border:4px solid {RED}">{tag('PERMITIDO',True)}{item('Tus tenis',True)}{item('Una botella de agua',True)}{item('Ganas de no esperar a enero',True)}</div>
<div class="card" style="margin-top:28px">{tag('NO PASA',False)}{item('«El lunes empiezo»',False)}{item('«Ya pa qué, en enero sí»',False)}</div>
</div>""", 2, 5, gx='85%', gy='30%')

def fila(vuelo, fechas, dest, estado, hot=False):
    return f'''<div style="display:grid;grid-template-columns:150px 230px 1fr;gap:20px;align-items:center;padding:26px 30px;border-top:2px solid #333;{'background:rgba(214,69,61,.16)' if hot else ''}">
<span class="h" style="font-size:52px;color:{RED}">{vuelo}</span><span class="h" style="font-size:48px">{fechas}</span>
<div><div style="font-size:46px;font-weight:800;line-height:1.05">{dest}</div><div style="font-size:32px;letter-spacing:3px;color:{'#f1ece2' if hot else '#8fd18a'};font-weight:800;margin-top:6px">● {estado}</div></div></div>'''

page('B3', f"""<div class="wrap">
<div class="pill" style="align-self:flex-start">TU ITINERARIO</div>
<div class="h" style="font-size:96px;margin:26px 0 34px">3 ESCALAS<br>Y <span class="red">LLEGAS</span></div>
<div style="background:#1d1d1d;border:3px solid #333;border-radius:24px;overflow:hidden">
<div style="display:grid;grid-template-columns:150px 230px 1fr;gap:20px;padding:20px 30px;font-size:28px;letter-spacing:4px;color:#8d877d;font-weight:800"><span>ESCALA</span><span>FECHAS</span><span>DESTINO</span></div>
{fila('01','14–20 DIC','Retoma la rutina','A TIEMPO')}
{fila('02','21–27 DIC','Navidad sin soltarla','A TIEMPO')}
{fila('03','28–31 DIC','Cierra el año entrenando','A TIEMPO')}
{fila('★','1 ENE','Llegas con el hábito hecho','DESTINO',True)}
</div></div>""", 3, 5, gx='20%', gy='70%')

page('B4', f"""<div class="wrap">
<div class="kick">Aviso a los pasajeros</div>
<div class="h" style="font-size:112px;margin-top:18px">LOS QUE ESPERAN<br>A ENERO <span class="red">PIERDEN<br>ESTE VUELO</span></div>
<div style="margin-top:50px;transform:rotate(2deg)">{pase(912, True)}</div>
<div class="body" style="margin-top:50px;font-size:48px">Y el 7 de enero empiezan <span class="hl">desde cero.</span></div>
</div>""", 4, 5, gx='85%', gy='20%')

page('B5', f"""<div class="wrap">
<div class="h" style="font-size:96px">TODAVÍA HAY<br><span class="red">LUGAR</span></div>
<div class="body" style="margin:30px 0 30px;font-size:48px">El abordaje cierra el 31. Sube esta semana y llega a enero entrenando.</div>
<div class="h" style="font-size:64px;margin-bottom:40px">MÁNDASELO A TU<br>COMPAÑERO <span class="red">DE ASIENTO</span></div>
{ctablock()}</div>""", 5, 5, gx='15%', gy='20%')

# ---------- C · Señales de regreso ----------
def senal(kind, s=420):
    if kind == 'retorno':
        return f'''<svg width="{s}" height="{s}" viewBox="0 0 200 200"><rect x="40" y="40" width="120" height="120" rx="12" transform="rotate(45 100 100)" fill="{BONE}" stroke="{INK}" stroke-width="5"/><rect x="47" y="47" width="106" height="106" rx="8" transform="rotate(45 100 100)" fill="none" stroke="{RED}" stroke-width="6"/>
<path d="M118 140V88a20 20 0 0 0-40 0v18" stroke="{INK}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M62 98l16 22 16-22z" fill="{INK}"/></svg>'''
    if kind == 'curva':
        return f'''<svg width="{s}" height="{s}" viewBox="0 0 200 200"><rect x="40" y="40" width="120" height="120" rx="12" transform="rotate(45 100 100)" fill="{BONE}" stroke="{INK}" stroke-width="5"/><rect x="47" y="47" width="106" height="106" rx="8" transform="rotate(45 100 100)" fill="none" stroke="{RED}" stroke-width="6"/>
<path d="M86 150v-26c0-14 28-18 28-34V66" stroke="{INK}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M98 66l16-22 16 22z" fill="{INK}"/></svg>'''
    if kind == 'alto':
        pts = ' '.join(f"{100+92*math.cos(math.radians(22.5+45*i)):.1f},{100+92*math.sin(math.radians(22.5+45*i)):.1f}" for i in range(8))
        pts2 = ' '.join(f"{100+82*math.cos(math.radians(22.5+45*i)):.1f},{100+82*math.sin(math.radians(22.5+45*i)):.1f}" for i in range(8))
        return f'<svg width="{s}" height="{s}" viewBox="0 0 200 200"><polygon points="{pts}" fill="{RED}"/><polygon points="{pts2}" fill="none" stroke="#fff" stroke-width="5"/><text x="100" y="124" text-anchor="middle" font-family="Anton" font-size="66" fill="#fff" letter-spacing="2">ALTO</text></svg>'
    if kind == 'derecho':
        return f'''<svg width="{s}" height="{int(s*1.15)}" viewBox="0 0 200 230"><rect x="94" y="170" width="12" height="60" fill="#6b665e"/><rect x="20" y="10" width="160" height="170" rx="14" fill="{BONE}" stroke="{INK}" stroke-width="5"/><rect x="28" y="18" width="144" height="154" rx="9" fill="none" stroke="{RED}" stroke-width="5"/>
<path d="M100 150V58" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M70 72l30-36 30 36z" fill="{INK}"/></svg>'''

page('C1', f"""<div class="wrap">
<div class="kick">Si faltaste esta semana</div>
<div style="display:flex;align-items:center;justify-content:space-between;margin-top:18px">
<div class="h" style="font-size:150px">TE<br><span class="red">DESVIASTE.</span></div></div>
<div style="display:flex;justify-content:flex-end;margin:-30px -20px -10px 0">{senal('retorno',400)}</div>
<div class="h" style="font-size:110px;line-height:1.05">NO PASA NADA:<br>HAY <span style="display:inline-block;background:#d6453d;color:#fff;line-height:1;padding:10px 20px 6px;margin-top:18px">RETORNO</span></div>
<div style="margin-top:40px;font-size:42px;color:#bdb6aa">Sigue las señales →</div>
</div>""", 1, 5, gx='80%', gy='35%')

def sign_slide(n, kind, pill, titulo, texto, gx, gy, s=470):
    page('C%d'%n, f"""<div class="wrap">
<div class="pill" style="align-self:flex-start">{pill}</div>
<div style="display:flex;justify-content:center;margin:40px 0 40px">{senal(kind,s)}</div>
<div class="h" style="font-size:100px">{titulo}</div>
<div class="body" style="margin-top:28px;font-size:56px">{texto}</div>
</div>""", n, 5, gx=gx, gy=gy)

sign_slide(2,'curva','SEÑAL 1','CURVA <span class="red">PELIGROSA</span>','«Ya perdí la semana, mejor en enero.» <span class="hl">Aquí se salen muchos.</span>','20%','65%')
sign_slide(3,'alto','SEÑAL 2','NO LO <span class="red">COMPENSES</span>','Nada de doble rutina para «reponer». Regresa con una normal y ya.','80%','60%')
sign_slide(4,'derecho','SEÑAL 3','SIGA DERECHO: <span class="red">LUNES 14</span>','Un día a la vez. Sin culpa. Faltar una semana no borra lo que ya hiciste.','25%','60%', 400)

page('C5', f"""<div class="wrap">
<div style="display:flex;align-items:center;gap:30px">{senal('retorno',230)}
<div class="h" style="font-size:84px;flex:1">GUARDA ESTO<br>PARA EL DÍA<br><span class="red">QUE FALTES</span></div></div>
<div class="body" style="margin:34px 0 40px;font-size:46px">Y si te cuesta volver, aquí te recibimos. Llega a enero entrenando.</div>
{ctablock()}</div>""", 5, 5, gx='85%', gy='15%')
