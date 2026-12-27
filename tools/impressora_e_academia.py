"""Arte dos prologos do Anderson (loja de impressoras) e do Pedro (academia) e das salas que so eles visitam.
Uso: python3 tools/impressora_e_academia.py [pasta de saida, padrao assets/]"""
import sys
from serraria_e_concurso import *
R.update({'lima':hexs('24400e 45701a 74a82c a8d84e dcf69a'),'coral':hexs('5a1626 9a2c3c d8505a f68a84 ffc8bc'),'neon':hexs('0a2c44 125c86 1f9acc 62d0f4 c8f4ff'),
 'plast':hexs('23262f 474c5a 7c8394 b2b8c6 e2e6ee'),'chama':hexs('5a1424 a8261f f98a24 ffc845 fff3a6'),'veneno':hexs('17301f 2a5a2c 4f9a38 8edb4a dcff9a')})

# ---------- alunos: 80x96, pe em y=91; 2 quadros ----------
def aluno(i,jeito,size=(80,96),g=(0,0,1)):
    """Alunos inventados da academia: 0 magro de regata, 1 de rabo de cavalo, 2 senhor de faixa na testa."""
    roupa,calca,pele,cab=(('lima','terno','skC','hrD'),('coral','cal' if 'cal' in R else 'jean','skC','cast'),('neon','jean','skC','st'))[jeito]
    c=S(*size); c.g=g; big=g[2]>1; bob=i%2; Y=lambda y:y+bob; T=lambda q:[(x,Y(y)) for x,y in q]; larg=(0,0,2.4)[jeito]
    if jeito==1: c.f(T([(48,26),(56,30),(58,44),(54,52),(51,42)]),cab,-.3,6)
    for s in(-1,1):
        x=40+s*(4.6+larg*.5); c.limb((x-s*.4,68),(x,79),3.8+larg*.4,3.2,calca,0 if s<0 else -.5); c.limb((x,79),(x,87),2.6,2.2,'skC' if jeito!=1 else calca,0); c.f([(x-3.6,86),(x+3.6,86),(x+4+s,91),(x-4+s,91)],'lin',.3,3,False); c.l([(x-3.4+s,90.4),(x+3.6+s,90.4)],1,roupa,2)
    q=c.f(T([(32-larg,51),(48+larg,51),(48+larg*1.6,60),(47+larg*1.4,71),(33-larg*1.4,71),(32-larg*1.6,60)]),roupa,.3,9); c.l(T([(33-larg,70),(47+larg,70)]),1.8,calca,1); c.f(T([(36.4,50),(43.6,50),(42,54.6),(38,54.6)]),'skC',.5,2,False)
    for s in(-1,1):
        a,b,d=(40+s*(8.4+larg),53.6),(40+s*(12+larg),62),(40+s*(10.6+larg),70); c.limb(T([a])[0],T([b])[0],2.8+larg*.3,2.5,'skC',.3 if s<0 else -.2); c.limb(T([b])[0],T([d])[0],2.4,2,'skC',.2 if s<0 else -.3); hand(c,T([(d[0],d[1]+1.4)])[0],'skC')
    if jeito==0: c.f(T([(26.4,68.6),(33,68.6),(33,73),(26.4,73)]),'st',.3,3,False); c.f(T([(47,68.6),(53.6,68.6),(53.6,73),(47,73)]),'st',.1,3,False)
    c.T=(0,bob,1)
    for x in(30,50): c.e(x,39.8,1.8,2.6,'skC',-.2)
    f=c.fill(c.poly(FD),'skC',7,bias=.6,dith=0,edge=False); c.sh([(46.6,30),(50,30),(50,44),(42,49),(38,48.6),(44,46),(47,41)],-1,f)
    if jeito==0: c.f([(29.6,37),(28.6,29),(33,22),(37,24),(40,19.6),(43,23.6),(48,21.6),(51.4,29),(50.4,37),(47,31),(33,31)],cab,.5,6)
    elif jeito==1: c.f([(29.4,42),(28.6,32),(33,24),(40,21.6),(47,24),(51.4,32),(50.6,42),(48,33),(40,28.6),(32,33)],cab,.5,7)
    else:
        for s in(-1,1): c.f([(40+s*10.4,33),(40+s*11.6,41),(40+s*9.4,42),(40+s*9,33)],cab,.3,3,False)
        c.f([(29.4,31.6),(50.6,31.6),(50.4,35),(29.6,35)],'coral',.4,4,False)
    olhos(c,big,cab if jeito!=2 else 'st',cilio=jeito==1)
    if jeito==2: c.f([(34.6,46),(37,43.8),(40,44.4),(43,43.8),(45.4,46),(40,45.8)],'st',.8,3)
    if big: c.l([(38.4,46.6),(40,47.2),(41.6,46.6)],.8,'skC',0); c.l([(39,42.6),(41,42.6)],.6,'skC',1)
    c.T=(0,0,1); return c.out()

# ---------- texturas: loja de impressoras ----------
def moldura(a,r,l): d=ImageDraw.Draw(a); d.rectangle([0,0,a.width-1,a.height-1],outline=esc(r,l)); return d
def impressora():
    """frente da multifuncional que nunca funciona, 80x64"""
    a=fundo(80,64,'plast',3); d=moldura(a,'plast',1); d.rectangle([1,1,78,13],fill=esc('plast',4)); d.line([(1,14),(78,14)],fill=esc('plast',1))
    d.rectangle([5,19,36,31],fill=esc('plast',0)); d.rectangle([6,20,35,30],fill=esc('neon',0)); q=np.asarray(a).copy(); m=letras('ERR'); cola3(q,m,9,21,R['coral'][2]); a=Image.fromarray(q); d=ImageDraw.Draw(a)
    for k,r in enumerate(('green','au','refA')): d.ellipse([42+k*8,20,46+k*8,24],fill=esc(r,3),outline=esc('plast',0))
    for k in range(6): d.rectangle([42+(k%3)*8,27+(k//3)*4,46+(k%3)*8,28+(k//3)*4],fill=esc('plast',1))
    d.rectangle([68,19,74,31],fill=esc('refA',2),outline=esc('plast',0)); d.rectangle([8,38,71,44],fill=esc('plast',0)); d.rectangle([12,41,67,44],fill=esc('lonaB',4))
    for y in(49,56): d.rectangle([4,y,75,y+5],fill=esc('plast',2),outline=esc('plast',1)); d.rectangle([34,y+2,45,y+3],fill=esc('plast',0))
    return a
def janela_chuva(i):
    """vidro com temporal la fora; no quadro 1, um relampago, 48x48"""
    a=fundo(48,48,'plast',1); d=ImageDraw.Draw(a); d.rectangle([4,4,43,43],fill=((14,18,40),(150,170,230))[i]); g=np.random.default_rng(700+i)
    if i: d.line([(28,4),(24,14),(30,18),(22,30),(26,32),(20,43)],fill=(255,255,240),width=2)
    d.rectangle([4,36,12,43],fill=((8,10,24),(60,70,110))[i]); d.rectangle([13,32,22,43],fill=((10,12,28),(70,80,124))[i]); d.rectangle([34,34,43,43],fill=((8,10,24),(60,70,110))[i])
    for k in range(34): x,y=int(g.integers(5,43)),int(g.integers(4,38)); d.line([(x,y),(x-1,y+4)],fill=((60,80,130),(214,226,255))[i])
    d.rectangle([22,4,25,43],fill=esc('plast',2)); d.rectangle([0,0,47,47],outline=esc('plast',0)); d.rectangle([3,3,44,44],outline=esc('plast',0)); return a
def pagina_erro():
    """a unica pagina que saiu, 32x40"""
    a=fundo(32,40,'lonaB',4); d=moldura(a,'lonaB',1); q=np.asarray(a).copy(); m=letras('ERRO'); cola3(q,m[:,:31],1,14,R['coral'][1]); a=Image.fromarray(q); d=ImageDraw.Draw(a); [d.line([(5,y),(26-(y*5)%9,y)],fill=esc('lonaB',2)) for y in(5,8,27,30,33)]; return a
def quadro_chamados():
    """chamados da assistencia, 80x56"""
    a=fundo(80,56,'lonaB',4); d=moldura(a,'plast',1); d.rectangle([1,1,78,12],fill=esc('neon',1)); txt(d,8,3,'CHAMADOS',esc('lin',4))
    for k in range(4):
        y=17+k*9; d.rectangle([5,y,10,y+5],outline=esc('terno',1)); d.line([(14,y+3),(70-(k*11)%23,y+3)],fill=esc('terno',2)); d.line([(6,y+3),(7,y+5),(11,y-1)],fill=esc('refA',2)) if k<1 else None
    return a
def cartuchos():
    """prateleira com cartuchos das tres cores e um lugar vazio, 80x40"""
    a=fundo(80,40,'plast',1); d=moldura(a,'plast',0)
    for j in range(2):
        for k in range(5):
            x,y=5+k*15,4+j*18; r=((R['neon'][2]),(224,52,156),(242,200,30),(20,20,31))[(k+j)%4]
            if j==1 and k==2: continue
            d.rectangle([x,y,x+10,y+12],fill=tuple(int(v) for v in r),outline=esc('plast',0)); d.rectangle([x+2,y+2,x+8,y+5],fill=esc('lonaB',4))
        d.rectangle([1,17+j*18,78,19+j*18],fill=esc('plast',3))
    return a
def estante(r=('coral','neon','lima','au')):
    """estante de frascos e livros do alquimista, 80x64"""
    a=fundo(80,64,'wood',0); d=moldura(a,'wood',2); d.rectangle([1,1,78,62],outline=esc('wood',3)); g=np.random.default_rng(710)
    for j in range(3):
        y=20+j*20; x=5
        while x<70:
            k=int(g.integers(0,3)); c=r[int(g.integers(0,4))]
            if k==0: d.ellipse([x,y-9,x+8,y-1],fill=esc(c,2)); d.rectangle([x+3,y-13,x+5,y-8],fill=esc(c,3)); d.point((x+2,y-6),fill=esc(c,4)); x+=11
            elif k==1: d.rectangle([x,y-12,x+4,y-1],fill=esc(c,1)); d.line([(x+1,y-10),(x+3,y-10)],fill=esc('au',3)); x+=6
            else: d.polygon([(x+3,y-12),(x+5,y-12),(x+5,y-7),(x+8,y-1),(x,y-1),(x+3,y-7)],fill=esc(c,2)); d.line([(x+3,y-12),(x+5,y-12)],fill=esc('lin',4)); x+=11
        d.rectangle([2,y,77,y+2],fill=esc('wood',3))
    return a
def alambique():
    """alambique de cobre com serpentina, 72x64"""
    c=S(72,64); c.f([(12,60),(44,60),(40,50),(16,50)],'st',.2,3,False); c.e(28,38,15,14,'au',.3,8); c.f([(22,27),(34,27),(32,16),(24,16)],'au',.4,4,False); c.l([(28,16),(34,8),(48,10),(56,24)],3.4,'au',2); c.l([(28,15),(34,7),(48,9)],1,'au',4)
    c.f([(49,34),(63,34),(66,58),(46,58)],'plast',.7,5,False); c.f([(48,46),(64,46),(65.4,57),(46.6,57)],'veneno',.6,4,False); c.l([(56,24),(56,36)],2.4,'au',2); c.e(23,33,3,3,'au',1.4); return c.out()
def engrenagem(ferrugem):
    """engrenagem da porta, 80x80: enferrujada ou limpa"""
    r='au' if not ferrugem else 'cast'; c=S(80,80); p=[]
    for k in range(12):
        a=k/12*2*math.pi
        for da,q in((-.17,30),(-.12,37),(.12,37),(.17,30)): p.append((40+q*math.cos(a+da),40+q*math.sin(a+da)))
    c.f(p,r,.4,7,False); c.e(40,40,23,23,r,-.6,6); c.e(40,40,19,19,r,.5,8)
    for k in range(6): a=k/6*2*math.pi; c.flat(c.ell(40+12.6*math.cos(a),40+12.6*math.sin(a),3.6),r,0)
    c.e(40,40,5.4,5.4,'st',.6); a=np.asarray(c.out()).copy()
    if ferrugem: m=(noise(720,2.2).repeat(3,0).repeat(3,1)[:80,:80]>.95)&(a[...,3]>0); a[m,:3]=(176,92,48)
    return Image.fromarray(a)

# ---------- texturas: academia ----------
def placa_academia():
    """letreiro, 128x24"""
    a=fundo(128,24,'terno',0); d=moldura(a,'coral',2); d.rectangle([2,2,125,21],outline=esc('coral',1)); q=np.asarray(a).copy(); m=letras('ACADEMIA BORA'); cola3(q,m,12,9,esc('coral',1)); cola3(q,m,12,8,R['coral'][4]); return Image.fromarray(q)
def cartaz_ajuda():
    """o conselho que ele repete o dia inteiro, 72x56"""
    a=fundo(72,56,'au',3); d=moldura(a,'terno',0); d.rectangle([1,1,70,54],outline=esc('terno',1)); k=esc('terno',0); txt(d,20,6,'PESO',k); txt(d,24,17,'SEM',k); txt(d,12,28,'AJUDA?',esc('coral',1)); txt(d,20,41,'NÃO!',esc('coral',1)); return a
def espelho():
    """espelho comprido da academia, 96x56"""
    a=fundo(96,56,'neon',1); d=moldura(a,'plast',3)
    for x in range(0,150,1):
        for y in range(2,54): 
            u=x-y
            if 2<=x<94: a.putpixel((x,y),tuple(int(v) for v in (np.array(R['plast'][2])*(1.18 if (u//9)%7 in(1,2) else 1.0)).clip(0,255)))
    return a
def halteres():
    """estante de halteres, 88x40"""
    a=Image.new('RGBA',(88,40)); d=ImageDraw.Draw(a)
    for j in range(2):
        d.rectangle([0,16+j*18,87,19+j*18],fill=(*esc('plast',1),255))
        for k in range(4):
            x,y=4+k*21,5+j*18; r=('coral','neon','lima','au')[(k+j)%4]; d.rectangle([x+4,y+4,x+13,y+6],fill=(*esc('plast',3),255)); d.rectangle([x,y,x+5,y+10],fill=(*esc(r,2),255),outline=(*esc(r,0),255)); d.rectangle([x+12,y,x+17,y+10],fill=(*esc(r,2),255),outline=(*esc(r,0),255))
    d.rectangle([0,0,2,39],fill=(*esc('plast',0),255)); d.rectangle([85,0,87,39],fill=(*esc('plast',0),255)); return a
def relogio_parede(i):
    """relogio redondo: 18h, 20h, 22h; 28x28"""
    c=S(28,28); c.e(14,14,13,13,'plast',-.6,3); c.flat(c.ell(14,14,10.6),'lin',4); h=(18,20,22)[i]; a=h/12*2*math.pi-math.pi/2; c.l([(14,14),(14+6*math.cos(a),14+6*math.sin(a))],2,'terno',0); c.l([(14,14),(14,5)],1.2,'terno',0); return c.out()

# ---------- texturas: salas do outro mundo ----------
def boneco_palha():
    """boneco de treino, 56x80, pe em y=80"""
    c=S(56,80); c.l([(28,34),(28,80)],4,'wood',2); c.l([(6,36),(50,36)],4,'wood',3); c.f([(18,28),(38,28),(41,56),(28,61),(15,56)],'au',.1,8); c.l([(17,38),(39,38)],2,'wood',1); c.l([(16,50),(40,50)],2,'wood',1)
    c.e(28,17,10,10.5,'au',.3,7); c.l([(19,24),(37,24)],2.4,'wood',1)
    for s in(-1,1): c.l([(28+s*4-1.6,14.4),(28+s*4+1.6,17.6)],1.2,'terno',0); c.l([(28+s*4+1.6,14.4),(28+s*4-1.6,17.6)],1.2,'terno',0); c.f([(28+s*20,32),(28+s*27,30),(28+s*28,36),(28+s*27,42),(28+s*20,40)],'au',.4,4)
    c.l([(24,22),(32,21)],1.2,'terno',0); return c.out()
def alvo_palha():
    """alvo redondo num cavalete, 56x64"""
    c=S(56,64); c.l([(14,30),(6,63)],3,'wood',2); c.l([(42,30),(50,63)],3,'wood',2); c.e(28,26,24,24,'au',-.2,4)
    for q,r in((20,'refA'),(14,'lonaB'),(8.4,'refA')): c.flat(c.ell(28,26,q),r,3 if r=='lonaB' else 2)
    c.e(28,26,3.4,3.4,'au',1); return c.out()
def disco_pedra():
    """face do peso de pedra, com o numero gravado, 48x48"""
    c=S(48,48); r='stone' if 'stone' in R else 'st'; c.e(24,24,23,23,r,.1,8); c.e(24,24,17,17,r,-.4,5); c.e(24,24,4,4,'wood',.2); a=np.asarray(c.out()).copy(); m=letras('100'); a[8:16,12:36][m]=(*esc(r,0),255); return Image.fromarray(a)
def placa_taverna():
    """tabua com caneca e carta, 88x28"""
    a=fundo(88,28,'wood',1); d=moldura(a,'wood',0); d.rectangle([2,2,85,25],outline=esc('wood',3)); q=np.asarray(a).copy(); m=letras('TAVERNA'); cola3(q,m,25,11,esc('wood',0)); cola3(q,m,24,10,R['au'][4]); a=Image.fromarray(q); d=ImageDraw.Draw(a); d.rectangle([7,9,14,19],fill=esc('au',3)); d.rectangle([7,7,14,9],fill=esc('lin',4)); d.rectangle([15,11,17,16],outline=esc('au',2)); return a
def cartas_mesa():
    """partida largada no meio, vista de cima, 64x48"""
    c=S(64,48)
    for x,y,a,r in((14,16,-.4,'crm'),(24,12,-.1,'au'),(34,13,.2,'refB'),(46,30,.9,'crm'),(16,34,1.4,'refB')):
        u,v=(math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a)); P=lambda p,q:(x+u[0]*p+v[0]*q,y+u[1]*p+v[1]*q); c.f([P(-5.4,-7.6),P(5.4,-7.6),P(5.4,7.6),P(-5.4,7.6)],'lin',.4,2,False); c.f([P(-4,-6.2),P(4,-6.2),P(4,6.2),P(-4,6.2)],r,.5,3,False); c.f([P(0,-3),P(2.2,0),P(0,3),P(-2.2,0)],'lin',.8,2,False)
    for x,y in((34,32),(38,35),(33,37)): c.e(x,y,2.6,2,'au',.8)
    return c.out()

# ---------- sons ----------
def trovao(p,sr=22050):
    """estalo do raio na impressora e o trovao indo embora"""
    t=np.arange(int(sr*2.8))/sr; g=np.random.default_rng(16); r=g.normal(size=t.size); z=np.sign(np.sin(2*np.pi*118*t+4*np.sin(2*np.pi*31*t)))*np.exp(-t*5)*.35*(nd.gaussian_filter1d(g.normal(size=t.size),40)*8>-.4)
    s=r*np.exp(-t*26)*.9+z+nd.gaussian_filter1d(r,14)*np.exp(-t*1.4)*3.4*(1+.5*np.sin(2*np.pi*3.1*t)); grava(p,np.tanh(s)*.85*np.clip((2.8-t)/.5,0,1))
def imprimindo(p,sr=22050):
    """o carro da impressora indo e voltando"""
    t=np.arange(int(sr*1.5))/sr; g=np.random.default_rng(17); f=np.where((t%.5)<.25,310,262); s=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.09*((t%.05)<.03); s+=nd.gaussian_filter1d(g.normal(size=t.size),2)*.12*((t%.25)<.2); grava(p,s*np.minimum(1,np.minimum(t/.04,(1.5-t)/.1)))
def bipe_erro(p,sr=22050):
    """tres bipes de ma vontade"""
    t=np.arange(int(sr*.6))/sr; grava(p,nd.gaussian_filter1d(np.sign(np.sin(2*np.pi*np.where(t<.4,640,420)*t))*.16*((t%.2)<.12),2))
def barra(p,sr=22050):
    """anilhas batendo e um silencio que diz tudo"""
    t=np.arange(int(sr*2.4))/sr; g=np.random.default_rng(18); s=np.zeros_like(t)
    for t0,k in((0,.5),(.28,.35),(.8,1.0),(.98,.5)):
        u=np.clip(t-t0,0,None); e=t>=t0; s+=e*k*(sum(a*np.sin(2*np.pi*f*u)*np.exp(-u*d) for f,a,d in((186,.6,9),(523,.35,7),(1240,.22,12),(2110,.12,18)))+nd.gaussian_filter1d(g.normal(size=t.size),3)*np.exp(-u*40))
    grava(p,np.tanh(1.3*s)*.8)
def som_disco(p,sr=22050):
    """uma anilha entrando na barra; serve tambem para a grade batendo"""
    t=np.arange(int(sr*.5))/sr; g=np.random.default_rng(20); grava(p,np.tanh(1.3*(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((186,.5,14),(523,.35,11),(1240,.2,18)))+nd.gaussian_filter1d(g.normal(size=t.size),3)*np.exp(-t*45)))*.7)
def ranger(p,sr=22050):
    """engrenagem velha voltando a girar"""
    t=np.arange(int(sr*1.6))/sr; g=np.random.default_rng(19); f=70+30*np.sin(2*np.pi*2.4*t); s=np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/sr))*.22*(.6+.4*np.sin(2*np.pi*9*t))+nd.gaussian_filter1d(g.normal(size=t.size),4)*.5*((t%.2)<.05); grava(p,s*np.minimum(1,np.minimum(t/.05,(1.6-t)/.3)))

if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('npcs','retratos','texturas','sons'): os.makedirs(f'{A}/{d}',exist_ok=True)
    k=2.1
    for j in range(3): fila([aluno(i,j) for i in(0,1)]).save(f'{A}/npcs/aluno_{j+1}.png'); aluno(0,j,(96,96),(48-40*k,48-38*k,k)).save(f'{A}/retratos/aluno_{j+1}.png')
    q=Image.new('RGBA',(96,96)); q.paste(impressora().resize((96,77),0),(0,14)); q.save(f'{A}/retratos/impressora.png')
    T=dict(impressora=impressora(),janela_chuva=fila([janela_chuva(i) for i in(0,1)]),pagina_erro=pagina_erro(),quadro_chamados=quadro_chamados(),cartuchos=cartuchos(),estante_frascos=estante(),alambique=alambique(),engrenagem_enferrujada=engrenagem(True),engrenagem_limpa=engrenagem(False),
     placa_academia=placa_academia(),cartaz_ajuda=cartaz_ajuda(),espelho=espelho(),halteres=halteres(),relogio_parede=fila([relogio_parede(i) for i in range(3)]),boneco_palha=boneco_palha(),alvo_palha=alvo_palha(),disco_pedra=disco_pedra(),placa_taverna=placa_taverna(),cartas_mesa=cartas_mesa())
    for n,q in T.items(): q.save(f'{A}/texturas/{n}.png')
    for n,f in(('trovao',trovao),('imprimindo',imprimindo),('bipe_erro',bipe_erro),('barra',barra),('disco',som_disco),('ranger',ranger)): f(f'{A}/sons/{n}.wav')
