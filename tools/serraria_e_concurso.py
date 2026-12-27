"""Arte dos prologos do Rael (serraria) e do Mauricio (quarto de estudo) e das salas que so eles visitam.
Uso: python3 tools/serraria_e_concurso.py [pasta de saida, padrao assets/]"""
import sys
from beco_e_estoque import *
R.update({'vest':hexs('0f3a34 17605a 24908a 4cc0ae 98ecd4'),'cast':hexs('24100e 45201a 6e3626 965036 c27850'),
 'xad':hexs('1c1a3a 2c2f62 42509a 6a82cc a0bcf0'),'cera':hexs('3c0610 7a1020 b81e30 e44a48 ff9a84')})

# ---------- cliente e marido: 80x96, pe em y=91; 2 quadros ----------
def olhos(c,big,hr,cor='hr',cilio=False):
    for s in(-1,1):
        x=40+s*4.6
        if big:
            c.flat(c.ell(x,39.6,2,1.9),'lin',4); c.flat(c.ell(x-.3,39.7,1.1,1.2),cor,1); c.px(x-1,39,'lin',4); c.l([(x-2.3,37.8),(x+2.3,37.8)],1 if cilio else .8,hr,0); c.l([(x-2.4,35),(x+2.4,35)],.8 if cilio else 1.5,hr,0)
            if cilio: c.l([(x+s*2.2,37.8),(x+s*3.2,36.9)],.7,hr,0)
        else:
            for k in(-1,0,1): c.px(x+k,38 if cilio else 37,hr,0); c.px(x+k,39,'lin',4); c.px(x+k,40,'lin',4)
            c.px(x,39,cor,1); c.px(x,40,cor,1)
def cliente_serraria(i=0,size=(80,96),g=(0,0,1)):
    """Cliente da serraria: vestido, casaquinho, bolsa e alianca. Veio so buscar umas tabuas."""
    c=S(*size); c.g=g; big=g[2]>1; bob=i%2; Y=lambda y:y+bob; T=lambda q:[(x,Y(y)) for x,y in q]
    c.f(T([(29,32),(27,44),(28,58),(34,62),(46,62),(52,58),(53,44),(51,32),(40,22)]),'cast',-.6,8)
    for s in(-1,1): x=40+s*3.6; c.limb((x,76),(x,87),2.6,2.2,'skC',.2); c.f([(x-2.8,87),(x+2.8,87),(x+3+s,91),(x-3+s,91)],'crm',.6,2,False)
    q=c.f(T([(33,51),(47,51),(46.6,62),(54,82),(47,84),(40,83),(33,84),(26,82),(33.4,62)]),'vest',.3,9)
    for a,b in(((37,66),(34,82)),((42.6,66),(45.6,82))): c.fold(T([a,b]),-1,q,1.3)
    c.l(T([(33.4,62.4),(46.6,62.4)]),2,'lin',3); c.f(T([(36.4,50),(43.6,50),(40,55)]),'skC',.5,2,False)
    for a,b,d,k in(((32.6,53),(28,62),(33,68),.2),((47.4,53),(52,62),(52,70),-.2)): c.limb(T([a])[0],T([b])[0],3.2,2.8,'lonaB',k); c.limb(T([b])[0],T([d])[0],2.6,2,'lonaB',k); hand(c,T([(d[0],d[1]+1.6)])[0],'skC')
    c.l(T([(51,68),(49,75)]),1,'lea',2); c.l(T([(53,68),(56,75)]),1,'lea',2); c.f(T([(47.6,74),(57.6,74),(59,83),(46.6,83)]),'lea',.4,4); c.px(52.6,Y(77),'au',4); c.px(33,Y(70),'au',4)
    c.T=(0,bob,1)
    f=c.fill(c.poly(FD),'skC',7,bias=.6,dith=0,edge=False); c.sh([(46.6,30),(50,30),(50,44),(42,49),(38,48.6),(44,46),(47,41)],-1,f)
    m=c.f([(29.6,44),(28.4,34),(31,26),(36,22),(44,22),(49.4,26),(51.6,34),(50.6,44),(48.6,36),(45,30),(38,28.6),(33,33),(31.4,40)],'cast',.4,7); c.fold([(38,28),(41,23)],-1,m); c.fold([(34,30),(36,25)],1,m)
    olhos(c,big,'cast','green',True)
    if big: c.l([(38.8,42.8),(40,43.4),(41.2,42.8)],.6,'skC',1); c.f([(37.4,45.6),(42.6,45.6),(41.4,47.2),(38.6,47.2)],'crm',1,1,True,False); c.px(31.4,45,'au',4); c.px(48.8,45,'au',4)
    else: c.px(40,42,'skC',2); [c.px(40+k,45,'crm',2) for k in(-1,0,1)]
    c.T=(0,0,1); return c.out()
def marido(i=0,size=(80,96),g=(0,0,1)):
    """Marido da cliente: grandalhao de bigode e camisa xadrez, de bracos cruzados."""
    c=S(*size); c.g=g; big=g[2]>1; bob=i%2; Y=lambda y:y+bob; T=lambda q:[(x,Y(y)) for x,y in q]
    for s in(-1,1): x=40+s*6; c.limb((x-s*.4,70),(x,86),5,4.4,'cal' if 'cal' in R else 'jean',0 if s<0 else -.5); c.f([(x-4.6,85),(x+4.6,85),(x+5+s,91),(x-5+s,91)],'lea',.2,3,False)
    q=c.f(T([(27,51),(53,51),(57,60),(54,76),(26,76),(23,60)]),'xad',.3,10)
    for x in(30,36,44,50): c.l(T([(x,53),(x,75)]),1,'xad',0,q)
    for y in(57,71): c.l(T([(24,y),(56,y)]),1,'xad',4,q)
    c.l(T([(27,75),(53,75)]),2.4,'lea',1); c.f(T([(38,73.6),(42,73.6),(42,77),(38,77)]),'au',1,1,False)
    for a,b,d,k in(((27,54),(23,64),(43,65),.3),((53,54),(57,64),(37,68),0)): c.limb(T([a])[0],T([b])[0],5,4.6,'xad',k); c.limb(T([b])[0],T([d])[0],4,3.4,'skC',k)
    hand(c,(45,Y(65)),'skC'); hand(c,(35,Y(68.4)),'skC'); c.px(36,Y(68),'au',4)
    c.f(T([(35,48),(45,48),(46,53),(34,53)]),'skC',-.4,3,False); c.T=(0,bob,1)
    for x in(29.8,50.2): c.e(x,39.8,1.9,2.8,'skC',-.2)
    f=c.fill(c.poly([(30,30),(50,30),(50.6,42),(47,49),(40,51),(33,49),(29.4,42)]),'skC',7,bias=.5,dith=0,edge=False); c.sh([(46.6,30),(50.4,30),(50.4,44),(42,51),(38,50),(44,47),(47,41)],-1,f)
    m=c.f([(29.6,38),(28.8,30),(32,24.6),(40,22.4),(48,24.6),(51.2,30),(50.4,38),(48.4,31),(40,29),(31.6,31)],'hrD',.4,6); olhos(c,big,'hrD')
    c.l([(36.8,36.6),(34.4,35)],1.8 if big else 1.2,'hrD',0); c.l([(43.2,36.6),(45.6,35)],1.8 if big else 1.2,'hrD',0)
    if big: c.l([(38.4,42.4),(40,43.4),(41.6,42.4)],.7,'skC',1)
    c.f([(33,46.6),(35.6,43.6),(40,44),(44.4,43.6),(47,46.6),(43.6,46.8),(40,46),(36.4,46.8)],'hrD',.7,3); c.l([(37.4,48.6),(42.6,48.6)],.8,'skC',0); c.T=(0,0,1); return c.out()

# ---------- texturas ----------
def fundo(w,h,r,l): return Image.new('RGB',(w,h),esc(r,l))
def txt(d,x,y,s,cor): d.fontmode='1'; d.text((x,y),s,font=F,fill=cor)
def serra_circular():
    """lamina grande da serraria, 80x80"""
    c=S(80,80); p=[]
    for k in range(24): a=k/24*2*math.pi; p+=[(40+38*math.cos(a),40+38*math.sin(a)),(40+32*math.cos(a+.2),40+32*math.sin(a+.2))]
    c.f(p,'st',.4,5,False); c.flat(c.ell(40,40,30),'st',3); c.e(40,40,27,27,'st',.2,14); c.flat(c.ell(40,40,9),'st',1); c.e(40,40,7,7,'crm',.4); c.e(40,40,2.4,2.4,'st',1.4)
    for a in(.5,2.6,4.7): c.e(40+18*math.cos(a),40+18*math.sin(a),2.4,2.4,'st',-2)
    c.l([(20,28),(29,19)],1.6,'st',5); return c.out()
def machado():
    """machado cravado num toco, visto de lado, 48x48"""
    c=S(48,48); c.l([(16,40),(34,8)],3.4,'wood',3); c.f([(9,34),(19,31),(24,39),(20,46),(8,44)],'st',.5,4,False); c.l([(8.6,35),(8,44)],1.6,'st',5); return c.out()
def ponta_tora():
    """ponta cortada de uma tora, com os aneis, 32x32 e fundo transparente"""
    a=Image.new('RGBA',(32,32)); d=ImageDraw.Draw(a)
    for r,l in((15,1),(13,4),(10,3),(8,4),(5,3),(3,4),(1,2)): d.ellipse([16-r,16-r,15+r,15+r],fill=(*esc('wood',l),255))
    d.line([(16,16),(24,9)],fill=(*esc('wood',2),255)); return a
def casca():
    """casca de tora, 32x32"""
    yy,xx=np.mgrid[:32,:32]; v=1.7+noise(71,1.4)*1.1+np.sin(yy*.8+noise(72,4)*7)*.5; v[(yy+(xx//11)*3)%8==0]-=.8; return img(tex('wood',np.clip(v,.2,3.6)))
def placa_serraria():
    a=fundo(96,24,'wood',1); d=ImageDraw.Draw(a); d.rectangle([0,0,95,23],outline=esc('wood',0)); d.rectangle([2,2,93,21],outline=esc('wood',3)); q=np.asarray(a).copy(); m=letras('SERRARIA'); cola3(q,m,17,9,esc('wood',0)); cola3(q,m,16,8,R['au'][4]); return Image.fromarray(q)
def quadro_pedidos():
    """lousa de pedidos da serraria, 80x56"""
    a=fundo(80,56,'lousa',1); d=ImageDraw.Draw(a); d.rectangle([0,0,79,55],outline=esc('taco',3)); d.rectangle([1,1,78,54],outline=esc('taco',2)); g=esc('giz',2)
    txt(d,10,6,'PEDIDOS',esc('giz',3)); txt(d,6,20,'6 tábuas',g); txt(d,6,31,'2 portas',g); txt(d,6,42,'1 berço',g); d.line([(5,24),(70,24)],fill=esc('giz',0)); d.line([(5,35),(70,35)],fill=esc('giz',0)); return a
def janela_dia():
    """janela da serraria com mato la fora, 48x48"""
    a=fundo(48,48,'taco',2); d=ImageDraw.Draw(a)
    for y in range(4,44): t=(y-4)/40; d.line([(4,y),(43,y)],fill=(int(120+110*t),int(180+50*t),int(236-30*t)))
    for x,r,l in((6,10,1),(20,13,2),(36,11,1),(44,8,2)): d.ellipse([x-r,40-r,x+r,40+r],fill=esc('green',l))
    d.rectangle([0,44,47,47],fill=esc('taco',3)); d.rectangle([22,4,25,43],fill=esc('taco',3)); d.rectangle([4,22,43,24],fill=esc('taco',3)); d.rectangle([0,0,47,47],outline=esc('taco',0)); d.rectangle([3,3,44,44],outline=esc('taco',1)); return a
def relogio(h):
    """radio-relogio, 40x20"""
    a=fundo(40,20,'terno',0); d=ImageDraw.Draw(a); d.rectangle([0,0,39,19],outline=esc('terno',2)); d.rectangle([2,3,37,16],fill=(24,4,8)); q=np.asarray(a).copy(); m=letras(h); cola3(q,m,20-m.shape[1]//2,6,(255,70,56)); return Image.fromarray(q)
def apostila(r,s):
    """lombada de apostila grossa, 40x8"""
    a=fundo(40,8,r,2); d=ImageDraw.Draw(a); d.line([(0,0),(39,0)],fill=esc(r,4)); d.line([(0,7),(39,7)],fill=esc(r,0)); d.rectangle([32,1,39,6],fill=esc('lonaB',3)); [d.line([(32,y),(39,y)],fill=esc('lonaB',1)) for y in(2,4)]; d.rectangle([4,2,4+s,5],fill=esc(r,4)); d.line([(6,3),(2+s,3)],fill=esc(r,1)); return a
def edital():
    """edital pregado na parede, 56x64"""
    a=fundo(56,64,'lonaB',3); d=ImageDraw.Draw(a); d.rectangle([0,0,55,63],outline=esc('lonaB',1)); txt(d,4,5,'EDITAL',esc('terno',1)); d.rectangle([4,15,51,16],fill=esc('refA',2))
    for y in range(20,44,3): d.line([(5,y),(50-(y*7)%11,y)],fill=esc('lonaB',1))
    txt(d,4,48,'1 VAGA',esc('refA',2)); d.ellipse([1,44,11,59],outline=esc('refA',2)); return a
def calendario():
    """folhinha com os dias riscados ate a prova, 40x40"""
    a=fundo(40,40,'lonaB',4); d=ImageDraw.Draw(a); d.rectangle([0,0,39,8],fill=esc('refA',2)); d.rectangle([0,0,39,39],outline=esc('terno',1))
    for j in range(5):
        for k in range(6):
            x,y=4+k*6,12+j*5; d.rectangle([x,y,x+3,y+2],fill=esc('lonaB',1))
            if j*6+k<27: d.line([(x-1,y-1),(x+4,y+3)],fill=esc('refA',2))
    d.ellipse([19,29,29,37],outline=esc('refA',1)); return a
def caneca():
    """caneca de cafe, 20x20"""
    c=S(20,20); c.l([(13,8),(17,9),(16.6,13),(13,14)],1.8,'lin',3); c.f([(3,5),(14,5),(13.4,17),(3.8,17)],'lin',.2,4,False); c.flat(c.ell(8.5,5.4,5.2,1.6),'lea',0); c.l([(6,10),(8.4,13),(11,9.6)],1.4,'crm',2); return c.out()
def procurados():
    """mural do posto da guarda, 96x56: tres cartazes, um deles vazio"""
    a=fundo(96,56,'wood',2); d=ImageDraw.Draw(a); [d.line([(0,y),(95,y)],fill=esc('wood',1)) for y in range(8,56,12)]; d.rectangle([0,0,95,55],outline=esc('wood',0)); d.rectangle([1,1,94,54],outline=esc('wood',4))
    for k,(x,y) in enumerate(((7,8),(35,11),(64,7))):
        d.rectangle([x+1,y+1,x+25,y+37],fill=esc('wood',0)); d.rectangle([x,y,x+24,y+36],fill=esc('lonaB',3-k%2)); d.rectangle([x+4,y+4,x+20,y+20],fill=esc('lonaB',1)); d.point((x+12,y+1),fill=esc('st',4)); d.line([(x+4,y+25),(x+20,y+25)],fill=esc('terno',1)); d.line([(x+6,y+29),(x+18,y+29)],fill=esc('refA',2)); d.line([(x+8,y+32),(x+16,y+32)],fill=esc('refA',2))
    e=esc('terno',0); d.ellipse([13,16,25,27],fill=e); d.polygon([(14,17),(16,11),(19,16)],fill=e); d.polygon([(20,16),(23,11),(25,17)],fill=e)       # lobo
    d.ellipse([42,17,54,30],fill=e); d.rectangle([44,27,52,30],fill=e); d.line([(43,25),(41,21)],fill=esc('lin',4)); d.line([(53,25),(55,21)],fill=esc('lin',4))   # javali
    txt(d,73,13,'?',esc('refA',2)); return a
def lacre():
    """lacre de cera com fita, 48x64"""
    c=S(48,64)
    for s in(-1,1): c.f([(24+s*2,30),(24+s*9,30),(24+s*15,60),(24+s*9,56),(24+s*5,62)],'crm',.2 if s<0 else -.4,3,False)
    c.f([(24+(17+(1.8 if k%2 else -.8))*math.cos(k/14*2*math.pi),24+(17+(1.8 if k%2 else -.8))*math.sin(k/14*2*math.pi)) for k in range(14)],'cera',.3,6); c.e(24,24,12,12,'cera',-.9,3); c.e(24,24,10.6,10.6,'cera',.5,5)
    c.l([(24,17),(24,31)],1.8,'cera',0); c.l([(17,20),(31,20)],1.8,'cera',0); c.l([(20,31),(28,31)],1.8,'cera',0)
    for s in(-1,1): c.l([(24+s*7,20),(24+s*9,26),(24+s*4,26),(24+s*7,20)],1.2,'cera',0)
    return c.out()
def balanca():
    """balanca da justica num pedestal, torta, 72x96"""
    c=S(72,96); c.f([(20,84),(52,84),(56,95),(16,95)],'stone' if 'stone' in R else 'st',.4,4,False); c.f([(26,76),(46,76),(48,84),(24,84)],'st',.2,4,False); c.f([(33.6,20),(38.4,20),(40,76),(32,76)],'au',.2,3,False); c.e(36,16,4,4,'au',.8)
    c.l([(8,30),(36,22),(64,14)],3,'au',2); c.l([(8,29),(64,13)],1,'au',4)
    for x,y in((9,30),(63,14)):
        for s in(-1,1): c.l([(x,y),(x+s*8,y+26)],1,'au',1)
        c.f([(x-9,y+26),(x+9,y+26),(x+5,y+32),(x-5,y+32)],'au',.4,3,False)
    c.f([(3,55),(15,55),(13,49),(6,48)],'lonaB',.4,2,False); return c.out()

# ---------- sons ----------
def motor(t,f,sr=22050):
    """motosserra: dente de serra grosso com a frequencia f (vetor)"""
    g=np.random.default_rng(12); fase=np.cumsum(f)/sr; s=2*(fase%1)-1; return np.tanh(1.8*(s+.5*(2*((fase*2.01)%1)-1)))*.3+nd.gaussian_filter1d(g.normal(size=t.size),1.4)*.16
def serrada(p,sr=22050):
    """uma passada na madeira"""
    t=np.arange(int(sr*.42))/sr; f=82+58*np.sin(np.pi*t/.42); grava(p,motor(t,f)*np.minimum(1,np.minimum(t/.03,(.42-t)/.1))*.8)
def tiro_e_silencio(p,sr=22050):
    """a serra ligada, um estouro e a serra parando sozinha"""
    a,b=.9,2.3; t=np.arange(int(sr*(a+b)))/sr; q=np.clip((t-a)/b,0,1); f=96*(1-q)**1.6+7; s=motor(t,f)*np.where(t<a,.5,.5*(1-q)**.8); s*=np.where(q>.6,np.clip(np.sin(2*np.pi*np.cumsum(f)/sr*.5)*4,0,1),1)
    g=np.random.default_rng(13); u=np.clip(t-a,0,None); e=(t>=a); s+=e*(nd.gaussian_filter1d(g.normal(size=t.size),1.2)*np.exp(-u*17)*1.6+np.sin(2*np.pi*58*u)*np.exp(-u*9)*.7+nd.gaussian_filter1d(g.normal(size=t.size),9)*np.exp(-u*3.2)*.8); grava(p,np.tanh(s)*.85)
def martelo(p,sr=22050):
    """batida seca de malhete"""
    t=np.arange(int(sr*.4))/sr; g=np.random.default_rng(14); s=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((210,.7,26),(470,.4,38),(1180,.16,60))); grava(p,np.tanh(1.5*(s+nd.gaussian_filter1d(g.normal(size=t.size),2)*np.exp(-t*90)*.8))*.8)
def despertador(p,sr=22050):
    """toca, toca, e ninguem desliga"""
    t=np.arange(int(sr*3.2))/sr; k=(t%.8<.42)&((t%.8)%.14<.08); s=np.sign(np.sin(2*np.pi*1960*t))*.1*k; grava(p,nd.gaussian_filter1d(s*1.0,1)*np.clip((3.2-t)/1.2,0,1))
def pagina(p,sr=22050):
    """uma apostila pesada caindo na pilha"""
    t=np.arange(int(sr*.45))/sr; g=np.random.default_rng(15); r=nd.gaussian_filter1d(g.normal(size=t.size),1.5); u=np.clip(t-.22,0,None); grava(p,r*np.exp(-((t-.1)/.06)**2)*.3+(t>.22)*(np.sin(2*np.pi*88*u)*np.exp(-u*24)*.6+nd.gaussian_filter1d(g.normal(size=t.size),5)*np.exp(-u*30)))

if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('npcs','retratos','texturas','sons'): os.makedirs(f'{A}/{d}',exist_ok=True)
    k=2.1
    for n,f in(('cliente_serraria',cliente_serraria),('marido',marido)): fila([f(i) for i in(0,1)]).save(f'{A}/npcs/{n}.png'); f(0,(96,96),(48-40*k,48-38*k,k)).save(f'{A}/retratos/{n}.png')
    T=dict(serra_circular=serra_circular(),machado=machado(),ponta_tora=ponta_tora(),casca=casca().convert('RGB'),placa_serraria=placa_serraria(),quadro_pedidos=quadro_pedidos(),janela_dia=janela_dia(),relogio=fila([relogio(h) for h in('22h','1h','3h','5h')]),
     apostila=fila([apostila(r,s) for r,s in(('refB',18),('refA',22),('green',14),('loiro',20))],True),edital=edital(),calendario=calendario(),caneca=caneca(),procurados=procurados(),lacre=lacre(),balanca=balanca())
    for n,q in T.items(): q.save(f'{A}/texturas/{n}.png')
    serrada(f'{A}/sons/serrada.wav'); tiro_e_silencio(f'{A}/sons/tiro_e_silencio.wav'); martelo(f'{A}/sons/malhete.wav'); despertador(f'{A}/sons/despertador.wav'); pagina(f'{A}/sons/apostila.wav')
