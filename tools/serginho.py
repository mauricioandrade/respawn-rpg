"""Serginho, o ladino que era repositor de mercado. Mesmas medidas e vistas de herois.py.
Uso: python3 tools/serginho.py [pasta de saida, padrao assets/]"""
import sys
from herois import *
R.update({'skS':hexs('5e2e2c 9a5240 cf8462 ecab84 fbd0ac ffe8cf'),'hrS':hexs('07070b 101016 1b1b24 2b2b37 40404f'),
 'baS':hexs('0e0d12 1a181e 2a272d 3f3a3f 5e5454'),
 'lar':hexs('3a160e 6e2a14 a8481a d9702a f49a48 ffcf86'),'cre':hexs('6b5f4c 9c8f74 c9bd9e e8dfc4 f8f3e0'),
 'cafe':hexs('120c0c 221716 35251f 4d382e 6b5143'),'gra':hexs('101018 1d1d28 2d2e3c 434556 606377')})
sk='skS'; hr='hrS'
def cabeca(c,v,o):
    """rosto cheio, queixo largo, cabelo na maquina, com entradas, barba rala e bem rente"""
    c.T=(o[0],o[1],1); big=c.g[2]>1
    ponto=lambda x,y,r,l: c.px(x+o[0],y+o[1],r,l)
    if v=='u':
        for x in(30,50): c.e(x,39.8,1.7,2.6,sk)
        c.f([(32,36),(48,36),(48.4,42),(47,51),(33,51),(31.6,42)],sk,-.6)
        m=c.f([(30.8,39),(30.6,33),(32.2,28),(36.2,25),(43.8,25),(47.8,28),(49.4,33),(49.2,39),(47.6,43),(45,45.4),(40,46),(35,45.4),(32.4,43)],hr,.2,9)
        c.sh([(29,40),(51,40),(51,47),(29,47)],-1,m,False)
        c.T=(0,0,1); return
    S3=v=='s'
    F=[(30,32),(29.4,38),(29.2,44),(31.8,48.8),(36.4,50.4),(42.4,49.2),(46,44),(48,38),(47.4,31),(42,27),(33,27)] if S3 else [(30.4,32),(29.8,39),(30.2,45),(34.4,49.6),(40,50.8),(45.6,49.6),(49.8,45),(50.2,39),(49.6,32),(45,27),(35,27)]
    if S3: c.f([(36,27),(44,25.2),(48.2,29),(49.2,34),(48,39.6),(45.6,41.6),(43.4,38)],hr,-.2,7)
    else:
        for x in(30,50): c.e(x,40,1.8,2.7,sk,-.2)
    f=c.fill(c.poly(F),sk,8,bias=.6,dith=0,edge=False)
    c.sh([(43,30),(50,30),(50,45),(41,50),(37,49),(42,46),(44.5,40)] if S3 else [(47,30),(51,30),(51,45),(43,50),(39,49.6),(45,46.4),(47.4,41)],-1,f)
    x0=34 if S3 else 40
    # barba rala: a pele aparece por baixo dela
    B=[(46.4,37),(48.2,37.6),(47.4,42.6),(45.4,46),(41,48.8),(36.4,50),(32.4,48.2),(30.4,44.6),(30.6,43),(35,42.8),(39,42.8),(42.4,42.6),(44.6,40.6)] if S3 else [(30.2,37),(32,37.4),(33,40.8),(35.6,42.8),(40,42.4),(44.4,42.8),(47,40.8),(48,37.4),(50.2,37),(50,44.6),(45.8,49.6),(40,51),(34.2,49.6),(30,44.6)]
    b=c.poly(B)&f; c.shift(b,-1); yy,xx=np.mgrid[:c.h,:c.w]
    borda=b&~nd.binary_erosion(f,iterations=2 if big else 1)   # mais fechada no contorno do queixo
    fio=b&(((xx+yy)%2==0)|borda); c.flat(fio,'baS',2)
    if big: c.flat(b&~fio&((xx%4==1)&(yy%4==2)),'baS',3)
    if S3: c.e(46.8,40,1.9,2.8,sk,.1); ponto(46,40,sk,1)
    # olhos castanhos, meio apertados, sobrancelha reta e grossa
    if big:
        for s in(-1,1):
            x=40+s*4.9; c.flat(c.ell(x,39.8,2.3,1.35),'lin',3); c.flat(c.ell(x+.1,39.8,1.15,1.3),'lea',2); c.flat(c.ell(x+.1,39.8,.6,.7),'hr',0); c.flat(c.ell(x-.4,39.3,.35,.35),'lin',4)
            c.l([(x-s*2.4,39.2),(x,38.3),(x+s*2.6,39.2)],.8,hr,0); c.l([(x-1.8,41.5),(x+1.8,41.5)],.4,sk,1); c.l([(x-s*2.6,36.6),(x+s*.4,35.9),(x+s*3.2,36.8)],1.35,hr,1)
        c.l([(40.9,39),(41.4,42)],.5,sk,2); c.l([(38.4,42.9),(39.4,43.4),(40.8,43.4),(41.6,42.8)],.6,sk,1); c.flat(c.ell(39.7,42,.7,.6),sk,5)
        c.l([(37,45),(38.4,45.5),(41,45.6),(43.2,44.8)],1.1,sk,2); c.l([(37,44.8),(38.4,45.2),(41,45.3),(43.2,44.6)],.5,'crm',0)
    else:
        for x,n,d in(((31,2,0),(36,3,0)) if S3 else ((34,3,1),(44,3,0))):
            for k in range(n): ponto(x+k,36,hr,0); ponto(x+k,38,hr,0); ponto(x+k,39,'lin',4); ponto(x+k,40,'lin',4)
            q=x+(1 if n==3 else 0); ponto(q,39,hr,0); ponto(q,40,'lea',2); ponto(q+(1 if d else -1 if n==3 else 1),39,hr,1)
        ponto(32 if S3 else 40,42,sk,2); ponto(33 if S3 else 39,42,sk,4)
        a=32 if S3 else 38
        for k in range(4 if not S3 else 3): ponto(a+k,45,sk,2)
    # cabelo na maquina: capa fina, rente a cabeca, testa a mostra e entradas dos lados
    P=[(31.4,30.2),(32.4,27.4),(35,25.4),(40,24.4),(45.4,26),(48,29.6),(48.6,37.4),(46.4,38),(45.4,33.2),(43,31),(38,31.2),(34,30.4),(32,31.4)] if S3 else [(30.6,36),(30.4,31),(32.2,27.6),(35.8,25.2),(40,24.5),(44.2,25.2),(47.8,27.6),(49.6,31),(49.4,37.4),(48,34.6),(46.8,31.8),(43.8,30.6),(40,31.2),(36.2,30.6),(33.2,31.8),(32,34.6)]
    m=c.f(P,hr,.55,6)
    c.T=(0,0,1)
def estilete(c,h,a,k=1.):
    """a arma dele: um estilete de abrir caixa, do tamanho de uma adaga"""
    t=rot(h,a); c.l([t(0,3.4),t(0,-5)],3.4*k,'lar',3); c.l([t(-.8,3),t(-.8,-4.6)],1*k,'lar',5); c.px(*t(.4,-1),'gra',0)
    c.f([t(-1.5,-5),t(1.5,-5),t(1.5,-15),t(-1.5,-18.6)],'st',1.6,2,False); 
    for y in(-8,-11,-14): c.l([t(-1.4,y),t(1.4,y+1.2)],.6,'st',2)
def pernas(c,v,st,B,terra=False):
    pant,sho=('dn','pneuS') if terra else ('gra','cafe')
    if v=='s':
        for i,(x,dx,l) in enumerate(((42,st*5,max(0,-st)*2),(38,-st*5,max(0,st)*2))):
            f=x+dx; b=-.8 if i==0 else 0; y=B-l; m=((x+f)/2-1,77); c.limb((x-.5,66),m,4.7,3.9,pant,b); c.limb(m,(f,y-5),3.4,3,pant,b); c.f([(f-3,y-(5 if terra else 12)),(f+3.2,y-(5 if terra else 12)),(f+3.2,y),(f-6.4,y),(f-6.2,y-2.4),(f-2.6,y-4.6)],sho,.5+b,3,False)
            if not terra: c.l([(f-3,y-8),(f+3.2,y-8)],1.2,'lar',3)
    else:
        for s in(-1,1):
            l=2.4 if st*s>0 else 0; x=40+s*4.9; y=B-l; b=0 if s<0 else -.4; c.limb((x-s*.5,66),(x,77),4.8,4,pant,b); c.limb((x,77),(x+s*.3,y-5),3.5,3.2,pant,b); q=5 if terra else 12; c.f([(x-3.5,y-q),(x+3.5,y-q),(x+3.7,y-2),(x+s+3.7,y),(x+s-3.7,y),(x-3.7,y-2)],sho,.5+b,3,False)
            if not terra: c.l([(x-3.5,y-8),(x+3.5,y-8)],1.2,'lar',3)
R['pneuS']=R['gra']
def corpo(v,p):
    c=S(*p.get('size',(80,96))); c.g=p.get('g',(0,0,1)); st=p.get('st',0); bob=p.get('bob',0); ln=p.get('lean',0); sw=p.get('sw',st); B=91; big=c.g[2]>1; terra=p.get('terra',False)
    Y=lambda y:y+bob*(1 if y<78 else 0); larg=lambda y: 1.07+.17*math.exp(-((y-65)/8)**2); T=lambda q:[(40+(x-40)*larg(y)+ln*max(0,78-y)/40,Y(y)) for x,y in q]; H=(round(ln*.9),bob)
    if v=='s': hf=p.get('hf',(29+st*3,66)); hb=p.get('hb',(47-st*4,65)); sf,sb=(35.6,54.4),(45.6,54.4)
    else: hf=p.get('hf',(23,66-st*1.5)); hb=p.get('hb',(57,66+st*1.5)); sf,sb=(30.6,54.4),(49.4,54.4)
    hf=(hf[0],Y(hf[1])); hb=(hb[0],Y(hb[1])); sf=T([sf])[0]; sb=T([sb])[0]
    def braco(a,b,tras=False):
        bi=-.9 if tras else .1; el=((a[0]+b[0])/2+(3 if v=='s' or b[0]>40 else -3),(a[1]+b[1])/2+1.5)
        if p.get('ext') and not tras: el=lerp(a,b,.5)
        if terra:
            c.limb(el,b,2.7,2.3,sk,bi); w=lerp(a,el,.95); c.limb(a,w,4.4,4.3,'cre',bi+.2); u=(w[0]-a[0],w[1]-a[1]); n=math.hypot(*u) or 1; u=(u[0]/n,u[1]/n); c.l([(w[0]-u[1]*4.2,w[1]+u[0]*4.2),(w[0]+u[1]*4.2,w[1]-u[0]*4.2)],1.8,'cafe',2)
        else:
            c.limb(a,el,4.2,3.6,'cre',bi-.3); w=lerp(el,b,.8); c.limb(lerp(el,b,.1),w,3.5,2.9,'cafe',bi+.8); c.l([(w[0]-1.6,w[1]-1.4),(w[0]+1.6,w[1]+1.4)],1.2,'lar',3 if not tras else 2)
        hand(c,b,sk,-.2 if tras else .6)
    arm=not terra
    if arm and v!='u':  # capa curta, rasgada na barra
        K=[(41,51),(50,52),(54+sw,63),(57+sw*2,74),(53+sw*2,72),(52+sw,77),(47+sw,73),(43,75)] if v=='s' else [(30,51),(50,51),(55+sw,64),(57+sw,76),(52+sw,73),(49+sw,79),(40,74),(31+sw,79),(28+sw,73),(23+sw,76),(25+sw,64)]
        c.f(T(K),'lar',-1.4,6)
    if v=='s': 
        if arm: estilete(c,hb,p.get('wb',-.9))
        braco(sb,hb,True)
    pernas(c,v,st,B,terra)
    if terra:
        t=c.f(T([(32.6,51),(47.4,51),(48.4,60),(47.8,72),(33,72),(31.8,60)] if v=='s' else [(30.4,51),(49.6,51),(50,60),(49.4,72.4),(30.6,72.4),(30,60)]),'cre',.35,9)
        for q in([(35,62),(36,71)],[(45,60),(44.4,71)]): c.fold(T(q),-1,t,1.2)
        if v=='d':
            c.flat(c.poly(T([(36.8,50),(43.2,50),(40,57.6)])),sk,3); c.l(T([(40,57.6),(40,62.4)]),.9,'cre',1); c.px(40,Y(59),'cre',0)
            for s in(-1,1): c.f(T([(40+s*x,y) for x,y in((3,49),(8.4,49.6),(8,54.6),(4.6,56))]),'cafe',.8,2,False)
            c.f(T([(43,60),(48,60),(48,66),(45.4,67),(43,66)]),'cre',.9,2,False); c.f(T([(43.4,58.6),(48.4,58.2),(48.4,60.8),(43.4,61.2)]),'lin',1,1,False,False); c.l(T([(44.2,59.8),(47.6,59.6)]),.6,'gra',1)
        elif v=='s': c.f(T([(32.4,49.6),(46.6,49),(47,53.6),(39,55.6),(33,54.4)]),'cafe',.8,2); c.f(T([(33.6,58.6),(36.6,58.6),(36.6,61),(33.6,61)]),'lin',.8,1,False,False)
        else: c.f(T([(32,49),(48,49),(47.4,53.6),(40,55),(32.6,53.6)]),'cafe',.9,3)
        if v!='u': c.f(T([(33,71),(47.4,71),(47.6,73.4),(33,73.4)] if v=='s' else [(30.8,71),(49.2,71),(49.2,73.2),(30.8,73.2)]),'dn',.4,1,False)
        for a,b in(((sf,hf),) if v=='s' else ((sf,hf),(sb,hb))): braco(a,b)
    else:
        if v=='s':
            c.f(T([(32.6,51),(47,51),(47.8,60),(47,70),(33.6,70),(31.8,60)]),'cre',-.1,7)
            q=c.f(T([(36.8,51),(47.4,51),(48.4,60),(48.4,74+sw*.4),(42,72.4),(37.4,75.4),(36,62)]),'gra',.6,6); c.l(T([(36.8,52),(36,62),(37.4,75)]),1.1,'lar',3); c.l(T([(46.6,52),(35.6,66)]),1.8,'cafe',3)
            c.l(T([(32.8,68.6),(48,68.6)]),3,'cafe',2); c.e(36,Y(68.6),2.2,1.9,'lar',1.2); c.f(T([(42,69),(47,69),(47.4,75),(42,75)]),'cafe',1,2)
        elif v=='d':
            c.f(T([(30.8,51),(49.2,51),(49.4,60),(48.6,70),(31.4,70),(30.6,60)]),'cre',0,8)
            for s in(-1,1):
                M=lambda q:T([(40+s*x,y) for x,y in q]); q=c.f(M([(3.2,51),(9.4,51),(9.8,60),(9.6+sw*s*.3,74.6),(6,72.6),(2.4,75.6),(3.4,62)]),'gra',.8 if s<0 else .2,5); c.l(M([(3.2,52),(3.3,62),(2.4,75)]),1.1,'lar',3)
            c.flat(c.poly(T([(36.4,50),(43.6,50),(40,57.6)])),sk,3); c.l(T([(31.6,53),(47,66)]),1.8,'cafe',3)
            for k in range(3): x,y=lerp((34.6,55.6),(44,63.6),k/2); c.f(T([(x-1.4,y-1.6),(x+1.4,y-1.6),(x+1.4,y+2.2),(x-1.4,y+2.2)]),'lin',.8,1,False,False)   # etiquetas de preco no cinturao
            c.l(T([(31.2,68.6),(48.8,68.6)]),3.2,'cafe',2); c.e(40,Y(68.6),3,2.3,'lar',1.2); c.flat(c.ell(40,Y(68.6),1.3,.8),'cre',4)
            c.f(T([(45,69.4),(50.4,69.4),(50.8,76),(45,76)]),'cafe',1.1,2)
        else:
            q=c.f(T([(30,50),(50,50),(54+sw,63),(56+sw,76),(51+sw,73),(47+sw,79),(40+sw,74.6),(33+sw,79),(29+sw,73),(24+sw,76),(26+sw,63)]),'lar',.1,10)
            for a,k in(([(35,58),(32+sw,76)],-1),([(40,56),(40+sw,73)],-1),([(45,58),(48+sw,76)],-1),([(37.6,58),(36+sw,74)],1)): c.fold(T(a),k,q,1.4)
        # capuz abaixado
        if v=='s':
            estilete(c,hf,p.get('wa',.9)); braco(sf,hf)
            q=c.f(T([(32,49),(46,48.4),(52.4,53),(50.4,59.6),(43,57.4),(38,55),(33,57.4),(29.6,55)]),'lar',.5,5); c.l(T([(30,55),(33,57),(38,54.6),(43,57),(50,59.2)]),1,'lar',5,q); c.flat(c.poly(T([(32.6,50),(38.2,50),(35,54.6)])),sk,3)
        else:
            for a,b in((sf,hf),(sb,hb)): braco(a,b)
            if v=='d':
                for s in(-1,1): q=c.f(T([(40+s*x,y) for x,y in((3.4,49),(9.6,47.8),(15.8,54.6),(12,60.6),(6.8,57),(3,53))]),'lar',.7 if s<0 else 0,6); c.l(T([(40+s*x,y) for x,y in((15.6,55),(12,60.2),(6.8,56.8),(3.2,53))]),1.1,'lar',5,q)
                c.e(40,Y(56.4),1.8,1.8,'st',1.4)
            else: c.f(T([(29,48),(35,46),(45,46),(51,48),(56,55),(48,60),(40,62.6),(32,60),(24,55)]),'lar',.7,7); c.f(T([(33,48),(47,48),(45.6,56),(40,59.6),(34.4,56)]),'lar',-.9,4)
    cabeca(c,v,H)
    if v=='d' and arm: estilete(c,hf,p.get('wa',.5)); hand(c,hf,sk); estilete(c,hb,p.get('wb',-.5)); hand(c,hb,sk)
    if p.get('fx'): p['fx'](c)
    c.T=(0,0,1); return c.out()
G=dict(size=(128,96),g=(24,0,1))
def cortes(c):
    for k in(0,7): c.l([(2-k*.4,44+k),(10,54+k),(22,58+k)],2,'st',5); c.l([(4-k*.4,46+k),(12,55+k)],1,'st',6)
def brilho(x,y):
    def f(c): c.l([(x-4,y),(x+4,y)],1,'au',5); c.l([(x,y-4),(x,y+4)],1,'au',5)
    return f
# 0-1 guarda, 2-4 ataque, 5 dano, 6-7 preparando, 8 soltando
LUTA=[dict(hf=(25,61),wa=-1.1,hb=(43,58),wb=-1.3,st=.7,lean=-1),dict(hf=(25,61),wa=-1.1,hb=(43,58),wb=-1.3,st=.7,lean=-1,bob=1),
 dict(hf=(44,52),wa=.9,hb=(52,56),wb=.6,lean=3,st=.3),dict(hf=(19,58),wa=-1.5,hb=(26,64),wb=-1.7,lean=-7,ext=1,st=1,sw=2.4,fx=cortes),dict(hf=(24,66),wa=-2.2,hb=(40,62),wb=-1.9,lean=-4,st=.8,sw=1),
 dict(hf=(35,63),wa=.2,hb=(51,59),wb=.6,lean=6,st=-.5),
 dict(hf=(29,50),wa=-.3,hb=(41,50),wb=.3,lean=1,st=.5),dict(hf=(29,48),wa=-.3,hb=(41,48),wb=.3,lean=1,st=.5,sw=1.4,fx=brilho(35,28)),dict(hf=(18,53),wa=-1.5,hb=(51,52),wb=1.0,lean=-5,ext=1,st=1,sw=2)]
def anda(v,i,terra=False):
    st=[0,1,0,-1][i]; p=dict(st=st,bob=-1 if i==2 else 0,terra=terra)
    if v=='s' and not terra: p.update(hf=(27+st*2,65),wa=-2.0,hb=(47-st*2,64),wb=-2.2)
    if v=='d' and not terra: p.update(hf=(21.6,66+st),wa=-.35,hb=(58.4,66-st),wb=.35)
    return corpo(v,p)
def retrato(terra=False,k=2.3): return corpo('d',dict(size=(96,96),g=(48-40*k,48-38*k,k),hf=(20,76),hb=(60,76),terra=terra))
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('herois','retratos'): os.makedirs(f'{A}/{d}',exist_ok=True)
    sheet(anda).save(f'{A}/herois/serginho.png'); sheet(lambda v,i:anda(v,i,True)).save(f'{A}/herois/serginho_terra.png')
    retrato().save(f'{A}/retratos/serginho.png'); retrato(True).save(f'{A}/retratos/serginho_terra.png')
    b=Image.new('RGBA',(1152,96)); [b.paste(corpo('s',dict(LUTA[i],**G)),(i*128,0)) for i in range(9)]; b.save(f'{A}/herois/serginho_batalha.png')
