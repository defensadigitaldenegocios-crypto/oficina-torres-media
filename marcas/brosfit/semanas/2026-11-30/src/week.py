exec(open('/home/claude/redes-brosfit/base.py').read())
INK='#151515'; BONE='#f1ece2'

# ---------- A · Calendario de excusas ----------
def door(num, w=150, open_=False, txt=None):
    h = int(w*1.25)
    fill = RED if open_ else '#262626'
    inner = f'<span class="h" style="font-size:{int(w*.42)}px;color:{"#fff" if open_ else BONE}">{num}</span>'
    return f'''<div style="width:{w}px;height:{h}px;border-radius:14px;background:{fill};border:3px solid {RED if open_ else '#3d3d3d'};position:relative;display:flex;align-items:center;justify-content:center;flex:none;padding-right:{int(w*.14)}px">
<div style="position:absolute;right:{int(w*.09)}px;top:39%;width:{max(6,int(w*.05))}px;height:22%;border-radius:4px;background:{BONE if open_ else '#6b665e'}"></div>{inner}</div>'''

def ex_row(num, text):
    return f'''<div class="card" style="display:flex;align-items:center;gap:36px;padding:40px 40px;margin-top:30px">
{door(num, 124, True)}<div style="font-size:58px;line-height:1.12;font-weight:800">«{text}»</div></div>'''

grid = ''.join(door(n, 112, open_=(n==1)) for n in [1,2,3,4,5,6,7])
page('A1', f"""<div class="wrap">
<div class="kick">Edición diciembre · Ya empezó</div>
<div class="h" style="font-size:150px;margin-top:22px">CALENDARIO<br>DE <span class="red">EXCUSAS</span></div>
<div class="body" style="margin-top:34px;max-width:880px;font-size:54px">24 puertitas. Una excusa diaria. <span class="hl">¿Cuántas ya abriste?</span></div>
<div style="display:flex;gap:16px;margin-top:54px;flex-wrap:nowrap">{grid}</div>
<div style="margin-top:30px;font-size:40px;color:#bdb6aa">Desliza y abre las puertas →</div>
</div>""", 1, 5, gx='85%', gy='18%')

def semana(n, kick, titulo, rows, gx, gy):
    page('A%d'%n, f"""<div class="wrap">
<div class="pill" style="align-self:flex-start">{kick}</div>
<div class="h" style="font-size:96px;margin:28px 0 14px">{titulo}</div>
{''.join(ex_row(a,b) for a,b in rows)}
</div>""", n, 5, gx=gx, gy=gy)

semana(2,'SEMANA 1 · PUERTAS 1 A 7','YA <span class="red">ABRISTE</span> ESTAS',
       [(1,'Hace mucho frío'),(4,'Ya casi es posada, ¿pa qué?'),(7,'Mejor cuando caiga la quincena')],'20%','60%')
semana(3,'SEMANA 2 · PUERTAS 8 A 14','LAS QUE <span class="red">VIENEN</span>',
       [(9,'Ando con lo del intercambio'),(12,'Ya arrancó el Guadalupe-Reyes'),(14,'Me desvelé en la pre-posada')],'80%','55%')
semana(4,'SEMANAS 3 Y 4 · PUERTAS 15 A 24','LAS <span class="red">CLÁSICAS</span>',
       [(17,'Primero me gasto el aguinaldo'),(20,'Todavía hay tamales en la casa'),(24,'Ya pa qué. En enero sí.')],'25%','60%')

page('A5', f"""<div class="wrap">
<div style="display:flex;align-items:center;gap:40px">{door(25, 190, True)}
<div><div class="kick" style="font-size:30px">Puerta escondida</div><div class="h" style="font-size:92px;margin-top:10px">ESTA NO ES<br><span class="red">EXCUSA</span></div></div></div>
<div class="body" style="margin-top:36px;font-size:50px">Detrás dice: <span class="hl">ve hoy.</span> Cierra diciembre entrenando y llega a enero con el hábito hecho.</div>
<div class="h" style="font-size:54px;margin:34px 0 30px">COMENTA EL NÚMERO DE LA PUERTA QUE <span class="red">MÁS USAS</span></div>
<div class="cta" style="align-self:flex-start">{WA}<div><small>Escríbenos por WhatsApp</small>81 2909 0049</div></div>
<div style="font-size:40px;color:#e6dfd3;margin-top:22px">o mándanos DM aquí en <span class="red" style="font-weight:800">@brosfitgym</span></div>
</div>""", 5, 5, gx='85%', gy='15%')

# ---------- B · Maratón Guadalupe-Reyes ----------
def bib(w=860, big=230):
    pin = lambda x,y: f'<div style="position:absolute;{x};{y};width:26px;height:26px;border-radius:50%;background:#151515;border:4px solid #8d877d"></div>'
    return f'''<div style="width:{w}px;background:{BONE};color:{INK};border-radius:18px;position:relative;transform:rotate(-2deg);box-shadow:0 30px 60px rgba(0,0,0,.5);overflow:hidden">
{pin('left:26px','top:26px')}{pin('right:26px','top:26px')}{pin('left:26px','bottom:26px')}{pin('right:26px','bottom:26px')}
<div style="background:{RED};color:#fff;text-align:center;padding:22px 0 18px;font-family:Anton;font-size:52px;letter-spacing:3px">MARATÓN GUADALUPE-REYES</div>
<div style="text-align:center;font-family:Anton;font-size:{big}px;line-height:1.05;letter-spacing:6px">1212</div>
<div style="display:flex;justify-content:space-between;padding:0 70px 30px;font-size:38px;font-weight:800;letter-spacing:3px"><span>12 DIC → 6 ENE</span><span style="color:{RED}">26 DÍAS</span></div>
</div>'''

page('B1', f"""<div class="wrap">
<div class="kick">Llega a enero entrenando</div>
<div class="h" style="font-size:112px;margin-top:20px">EL MARATÓN MÁS<br>LARGO DE MÉXICO<br><span class="red">ARRANCA EL 12</span></div>
<div style="margin-top:56px;display:flex;justify-content:center">{bib()}</div>
<div style="margin-top:44px;font-size:40px;color:#bdb6aa">¿Lo vas a correr entrenando o sobreviviendo? →</div>
</div>""", 1, 5, gx='80%', gy='70%')

def cp(fecha, nombre, nota, meta=False, salida=False):
    dot = RED if (meta or salida) else BONE
    return f'''<div style="display:flex;align-items:center;gap:36px;position:relative;height:138px">
<div style="width:56px;height:56px;border-radius:50%;background:{dot};border:8px solid #151515;box-shadow:0 0 0 4px {dot};flex:none;z-index:2"></div>
<div style="width:230px" class="h"><span style="font-size:58px;{'color:'+RED if meta or salida else ''}">{fecha}</span></div>
<div><div style="font-size:50px;font-weight:800;line-height:1.05">{nombre}</div><div style="font-size:40px;color:#a59e93;margin-top:6px">{nota}</div></div></div>'''

page('B2', f"""<div class="wrap">
<div class="pill" style="align-self:flex-start">LA RUTA</div>
<div class="h" style="font-size:92px;margin:26px 0 34px">26 DÍAS.<br><span class="red">CERO DESCANSOS</span> DE COMIDA.</div>
<div style="position:relative">
<div style="position:absolute;left:24px;top:60px;bottom:60px;border-left:8px dashed #555"></div>
{cp('12 DIC','Salida','Arranca el maratón',salida=True)}
{cp('16 DIC','Posadas','Puesto de tamales cada km')}
{cp('24 DIC','Nochebuena','Cena + recalentado')}
{cp('31 DIC','Año Nuevo','Uvas y otra cena')}
{cp('6 ENE','Meta','Rosca de Reyes',meta=True)}
</div></div>""", 2, 5, gx='85%', gy='30%')

def item(t, ok):
    ic = (f'<svg width="58" height="58" viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="{RED}"/><path d="M11 21l6 6 12-13" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>' if ok else
          '<svg width="58" height="58" viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="#3a3a3a"/><path d="M13 13l14 14M27 13L13 27" stroke="#a59e93" stroke-width="5" stroke-linecap="round"/></svg>')
    return f'<div style="display:flex;gap:22px;align-items:flex-start;margin-top:26px">{ic}<div style="font-size:52px;line-height:1.12;font-weight:{800 if ok else 700};{"" if ok else "color:#c9c2b6"}">{t}</div></div>'

page('B3', f"""<div class="wrap">
<div class="pill" style="align-self:flex-start">HAY DOS FORMAS DE CORRERLO</div>
<div class="card" style="margin-top:34px">
<div class="h" style="font-size:76px;color:#a59e93">SIN ENTRENAR</div>
<div style="height:6px"></div>{item('Diciembre se le va en «ahorita»',False)}{item('El 7 de enero empieza… otra vez',False)}
</div>
<div class="card" style="margin-top:30px;border:4px solid {RED}">
<div class="h" style="font-size:76px"><span class="red">ENTRENANDO</span></div>
{item('Va a las posadas y no suelta la rutina',True)}{item('En enero no empieza: sigue',True)}
</div></div>""", 3, 5, gx='20%', gy='70%')

days = ['L','M','M','J','V','S','D']; mark=[0,2,4]
strip = ''.join(f'''<div style="flex:1;height:150px;border-radius:18px;background:{RED if i in mark else '#262626'};border:2px solid {RED if i in mark else '#3a3a3a'};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">
<span class="h" style="font-size:52px">{d}</span>{'<svg width="70" viewBox="0 0 220 80"><rect x="40" y="34" width="140" height="12" rx="4" fill="#fff"/><rect x="18" y="8" width="26" height="64" rx="6" fill="#fff"/><rect x="176" y="8" width="26" height="64" rx="6" fill="#fff"/></svg>' if i in mark else '<span style="font-size:30px;color:#6b665e">·</span>'}</div>''' for i,d in enumerate(days))
page('B4', f"""<div class="wrap">
<div class="kick">Salida anticipada</div>
<div class="h" style="font-size:118px;margin-top:20px">LOS QUE LO<br>TERMINAN <span class="red">SALEN<br>ANTES DEL 12</span></div>
<div class="body" style="margin-top:36px;font-size:50px">Todavía estás a tiempo de calentar. El plan cabe en una línea:</div>
<div style="display:flex;gap:12px;margin-top:40px">{strip}</div>
<div class="h" style="font-size:60px;margin-top:34px">3 ENTRENOS ESTA SEMANA. <span class="red">ASÍ DE SIMPLE.</span></div>
</div>""", 4, 5, gx='85%', gy='20%')

page('B5', f"""<div class="wrap">
<div style="display:flex;justify-content:center">{bib(700,170)}</div>
<div class="h" style="font-size:84px;margin:50px 0 18px">ARMA TU <span class="red">EQUIPO</span></div>
<div class="body" style="margin-bottom:36px;font-size:46px">Mándaselo a tu compa de posadas y lleguen juntos a enero entrenando.</div>
{ctablock()}</div>""", 5, 5, gx='15%', gy='20%')

# ---------- C · Esto o esto, edición diciembre ----------
def icon(k, s=170):
    if k=='pinata':
        import math
        pts=[]
        for i in range(10):
            r=70 if i%2==0 else 34; a=math.pi/2+i*math.pi/5
            pts.append(f"{75+r*math.cos(a):.1f},{80-r*math.sin(a):.1f}")
        return f'<svg width="{s}" height="{s}" viewBox="0 0 150 150"><path d="M75 0v12" stroke="#bdb6aa" stroke-width="4"/><polygon points="{" ".join(pts)}" fill="{RED}" stroke="{BONE}" stroke-width="5" stroke-linejoin="round"/><circle cx="75" cy="80" r="16" fill="{BONE}"/></svg>'
    if k=='dumb':
        return f'<svg width="{s}" height="{s}" viewBox="0 0 220 220"><g transform="translate(0,70)">' + f'<rect x="40" y="34" width="140" height="12" rx="4" fill="#bdb6aa"/><rect x="18" y="8" width="26" height="64" rx="6" fill="{RED}"/><rect x="176" y="8" width="26" height="64" rx="6" fill="{RED}"/><rect x="2" y="20" width="18" height="40" rx="5" fill="{BONE}"/><rect x="200" y="20" width="18" height="40" rx="5" fill="{BONE}"/></g></svg>'
    if k=='moon':
        return f'<svg width="{s}" height="{s}" viewBox="0 0 150 150"><path d="M98 18a58 58 0 1 0 34 92A48 48 0 0 1 98 18z" fill="{BONE}"/><text x="96" y="62" font-family="Anton" font-size="30" fill="{RED}">Z</text><text x="114" y="40" font-family="Anton" font-size="22" fill="{RED}">Z</text></svg>'
    if k=='termo':
        return f'<svg width="{s}" height="{s}" viewBox="0 0 150 150"><rect x="50" y="10" width="50" height="18" rx="5" fill="#bdb6aa"/><rect x="42" y="28" width="66" height="114" rx="18" fill="{BONE}"/><rect x="42" y="64" width="66" height="22" fill="{RED}"/></svg>'
    if k=='tenis':
        return f'<svg width="{s}" height="{s}" viewBox="0 0 150 150"><path d="M14 104V60c0-6 6-10 12-8l28 10c8 3 14 0 18-6l8-10 34 28c10 8 22 10 30 14 4 2 6 6 6 10v6z" fill="{BONE}"/><rect x="10" y="104" width="134" height="20" rx="8" fill="{RED}"/><path d="M60 70l10-8M70 78l10-8M80 86l10-8" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></svg>'
    if k=='music':
        return f'<svg width="{s}" height="{s}" viewBox="0 0 150 150"><path d="M58 30l66-14v86" stroke="{BONE}" stroke-width="10" fill="none"/><path d="M58 30v86" stroke="{BONE}" stroke-width="10"/><ellipse cx="44" cy="118" rx="20" ry="15" fill="{RED}"/><ellipse cx="110" cy="104" rx="20" ry="15" fill="{RED}"/></svg>'

def opt(letter, txt, ic, red=False):
    bg = RED if red else '#232323'
    return f'''<div style="flex:1;background:{bg};border-radius:28px;border:3px solid {RED if red else '#3a3a3a'};padding:50px 30px 56px;min-height:780px;justify-content:center;display:flex;flex-direction:column;align-items:center;text-align:center">
<div class="h" style="font-size:120px;line-height:1;{'' if red else 'color:'+RED}">{letter}</div>
<div style="margin:30px 0 30px">{icon(ic,210)}</div>
<div style="font-size:52px;line-height:1.1;font-weight:800">{txt}</div></div>'''

def ronda(n, a, ai, b, bi, gx, gy):
    page('C%d'%n, f"""<div class="wrap">
<div style="display:flex;align-items:center;gap:20px"><div class="pill">RONDA {n-1} / 3</div><div class="kick" style="font-size:30px">Elige rápido</div></div>
<div style="display:flex;gap:28px;margin-top:40px;position:relative">{opt('A',a,ai)}{opt('B',b,bi,True)}
<div style="position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);width:120px;height:120px;border-radius:50%;background:{BONE};color:{INK};display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:52px;box-shadow:0 0 0 10px #151515">VS</div></div>
</div>""", n, 5, gx=gx, gy=gy)

page('C1', f"""<div class="wrap">
<div class="kick">Edición diciembre</div>
<div style="display:flex;align-items:center;gap:34px;margin-top:26px">
<div class="h" style="font-size:230px;line-height:.9">ESTO</div>
<div style="width:120px;height:120px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:64px;color:#fff">O</div></div>
<div class="h red" style="font-size:230px;line-height:.9">ESTO</div>
<div class="body" style="margin-top:44px;max-width:880px;font-size:54px">3 rondas. Sin pensarle. Al final comentas tus <span class="hl">3 letras.</span></div>
<div style="display:flex;gap:24px;margin-top:50px">{''.join(f'<div style="width:130px;height:130px;border-radius:24px;border:4px solid {RED};display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:72px;color:#6b665e">?</div>' for _ in range(3))}</div>
</div>""", 1, 5, gx='80%', gy='25%')

ronda(2,'Entrenar antes de la posada','dumb','Entrenar al día siguiente de la posada','moon','20%','65%')
ronda(3,'Pedir un termo en el intercambio','termo','Pedir unos tenis en el intercambio','tenis','80%','65%')
ronda(4,'Bailar toda la posada','music','Ser el que rompe la piñata','pinata','25%','60%')

page('C5', f"""<div class="wrap">
<div class="kick">Resultado</div>
<div class="h" style="font-size:108px;margin-top:20px">TODAS LAS<br>LETRAS <span class="red">CUENTAN</span></div>
<div class="body" style="margin:30px 0 22px;font-size:48px">La única opción que no existe: <span class="hl">dejarlo para enero.</span></div>
<div class="h" style="font-size:56px;margin-bottom:36px">COMENTA TUS 3 LETRAS <span class="red">(EJ. A B B)</span></div>
{ctablock()}</div>""", 5, 5, gx='85%', gy='15%')
