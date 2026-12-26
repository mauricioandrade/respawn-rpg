"""Anderson Cagnin, o quimico das tintas. Mesmas medidas e vistas de herois.py.
Uso: python3 tools/anderson.py [pasta de saida, padrao assets/]"""
import sys
from mauricio import *   # aproveita as pernas e a bota
R.update({'skC':hexs('4e2822 88492f b8754c dda06e f4c795 ffe5bf'),'bon':hexs('5f6078 9496aa c4c6d2 e8e9ee ffffff'),
 'jal':hexs('4c5a70 8494a8 b6c3cf dfe7ea fbfdfc'),'cam':hexs('453f45 706870 9a9196 c2b9b8 e2dbd6'),
 'cia':hexs('04304a 08618c 10a0d0 45d3f2 a8f2ff'),'mag':hexs('4a0636 8c1062 d02490 f25cba ffb3e2'),'amr':hexs('5a3a04 a07008 e0b010 fbdc3c fff6a8'),'luv':hexs('0c1016 1b222c 2f3a47 4a5968 6c7d8c')})
sk='skC'; TINTAS=('cia','mag','amr')
def frasco(c,x,y,r,k=1.,a=0.):
    """balao de laboratorio com tinta que brilha"""
    t=rot((x,y),a); c.f([t(-1.5*k,-7*k),t(1.5*k,-7*k),t(1.6*k,-3.4*k),t(4.6*k,2.6*k),t(3.4*k,5*k),t(-3.4*k,5*k),t(-4.6*k,2.6*k),t(-1.6*k,-3.4*k)],r,.9,3,False)
    c.l([t(-1.4*k,-5.6*k),t(1.4*k,-5.6*k)],1.6*k,'bon',3); c.l([t(-1.6*k,-7.6*k),t(1.6*k,-7.6*k)],1.6*k,'mad',3); c.l([t(-2.4*k,2*k),t(-1*k,-1*k)],.9,r,4)
def cabeca(c,v,o,vira=0):
    """bone branco, cabelo preto curto dos lados, bigode fino e cavanhaque pequeno"""
    c.T=(o[0],o[1],1); big=c.g[2]>1
    ponto=lambda x,y,r,l: c.px(x+o[0],y+o[1],r,l)
    if v=='u':
        for x in(30.4,49.6): c.e(x,39.8,1.7,2.6,sk)
        c.f([(33,38),(47,38),(46.4,51),(33.6,51)],sk,-.6)
        c.f([(30.8,34),(49.2,34),(48.8,40),(46,43.6),(40,44.4),(34,43.6),(31.2,40)],'hrM',.3,5)
        m=c.f([(30,37),(29.8,31),(31.8,25),(36,21.6),(40,20.8),(44,21.6),(48.2,25),(50.2,31),(50,37),(45,38),(40,38.4),(35,38)],'bon',.2,10)
        c.flat(c.poly([(35.6,38),(36.6,34.4),(40,33),(43.4,34.4),(44.4,38)])&m,'hrM',1); c.l([(35,37.4),(40,38),(45,37.4)],1.4,'bon',2)
        for q in([(40,21.4),(40,32)],[(35.6,22.6),(33.6,34)],[(44.4,22.6),(46.4,34)]): c.fold(q,-1,m,.9)
        c.e(40,21,1.2,.9,'bon',.6,1); c.T=(0,0,1); return
    S3=v=='s'
    F=[(30.4,32),(29.8,38),(30.6,43),(33,47),(36.6,49.4),(41,47.2),(45.4,43),(47.6,38),(47.4,31),(42,27),(33.4,27)] if S3 else [(31.2,32),(31,39),(32.4,44),(36,48.2),(40,49.8),(44,48.2),(47.6,44),(49,39),(48.8,32),(45,27),(35,27)]
    if S3: c.f([(42,30),(48.6,30),(49.2,36),(47.8,41),(45.4,42.6),(43.6,38)],'hrM',.1,5)
    else:
        for x in(30.4,49.6): c.e(x,39.8,1.8,2.7,sk,-.1)
    f=c.fill(c.poly(F),sk,8,bias=.6,dith=0,edge=False)
    c.sh([(43,30),(50,30),(50,45),(41,50),(37,49),(42,46),(44.5,40)] if S3 else [(47,30),(51,30),(51,45),(43,50),(39,49.6),(45,46.4),(47.2,41)],-1,f)
    if S3: c.e(46.4,40,1.8,2.7,sk,.1); ponto(46,40,sk,1); c.l([(44.2,34),(44.4,38.6)],1.6,'hrM',1)
    else:
        for x in(31.8,48.2): c.l([(x,33),(x,38)],1.8,'hrM',1)
    x0=35 if S3 else 40
    if big:
        for s in(-1,1):
            x=x0+s*4.9; c.flat(c.ell(x,39.6,2.4,1.6),'lin',4); c.flat(c.ell(x-.5,39.6,1.25,1.5),'lea',1); c.flat(c.ell(x-.5,39.6,.6,.8),'hrM',0); c.flat(c.ell(x-.9,39,.4,.4),'lin',4)
            c.l([(x-2.5,38.9),(x,37.8),(x+2.5,38.9)],.9,'hrM',0); c.l([(x-s*2.8,36.6),(x+s*.6,35.7),(x+s*3.2,36.6)],1.15,'hrM',1); c.l([(x-1.8,41.6),(x+1.8,41.4)],.4,sk,2)
        c.l([(40.9,39),(41.5,42)],.5,sk,2); c.l([(38.4,42.7),(39.5,43.3),(40.8,43.3),(41.6,42.6)],.6,sk,1); c.flat(c.ell(39.8,41.9,.7,.6),sk,5)
        c.f([(34.8,44.2),(37.2,43.8),(39.4,43.6),(40,44),(40.6,43.6),(42.8,43.8),(45.2,44.2),(42.8,45.2),(40,45.1),(37.2,45.2)],'hrM',.4,2)
        c.l([(35.6,45.2),(37.4,46.6),(40,47.2),(42.6,46.6),(44.6,45)],.8,sk,0); c.l([(37.8,46.5),(40,46.9),(42.2,46.5)],.5,'lin',4); c.l([(38.6,47.9),(41.4,47.9)],.5,sk,2)
        c.f([(37.4,48.6),(40,48.2),(42.6,48.6),(41.6,50.4),(38.4,50.4)],'hrM',.4,2)
    else:
        for x,n,d in(((31,2,0),(36,3,0)) if S3 else ((34,3,1),(43,3,0))):
            for k in range(n): ponto(x+k,37,'hrM',0); ponto(x+k,39,'lin',4); ponto(x+k,40,'lin',4)
            q=x+(1 if n==3 else 0); ponto(q,39,'hrM',0); ponto(q,40,'hrM',1)
        ponto(33 if S3 else 40,42,sk,2)
        for k in range(5 if S3 else 6): ponto((31 if S3 else 37)+k,44,'hrM',1)
        for k in range(3): ponto((32 if S3 else 39)+k,46,sk,1)
        for k in range(2): ponto((33 if S3 else 39)+k,48,'hrM',1)
    # bone
    if S3:
        m=c.f([(31,33),(30.8,28),(33.4,23.6),(38,21),(43.4,21.2),(47.8,24.6),(49.6,30),(49.4,35),(45,34.6),(38,33.6)],'bon',.3,10)
        for q in([(39,21.4),(36,27),(35.6,33)],[(44,22),(45.6,28),(45.4,34)]): c.fold(q,-1,m,.9)
        c.sh([(30,31.6),(50,33),(50,36),(30,35)],-1,m,False); b=c.f([(38,31.4),(33,30.6),(26,31),(21.4,33.4),(22,35.6),(28,34.8),(35,35.6),(38.6,35)],'bon',.2,3); c.l([(23,35),(28,34.4),(35,35.2)],.8,'bon',1,b)
    else:
        m=c.f([(30,34),(29.8,29),(31.8,24.4),(36,21.4),(40,20.6),(44,21.4),(48.2,24.4),(50.2,29),(50,34),(40,32.6)],'bon',.3,10)
        for q in([(40,21),(40,31)],[(36,22),(34,31)],[(44,22),(46,31)]): c.fold(q,-1,m,.9)
        b=c.f([(29.4,33.6),(33,31.2),(40,30.2),(47,31.2),(50.6,33.6),(49,35.8),(44.6,34.6),(40,34.2),(35.4,34.6),(31,35.8)],'bon',.6,3); c.l([(31,35.2),(35.4,34.1),(40,33.7),(44.6,34.1),(49,35.2)],.8,'bon',1,b)
        if big: c.l([(38.8,27.6),(40,26.4),(41.2,27.6),(40,28.8),(38.8,27.6)],.6,'cia',2)
    c.e(40.6 if S3 else 40,20.9,1.2,.9,'bon',.6,1)
    c.T=(0,0,1)
def corpo(v,p):
    c=S(*p.get('size',(80,96))); c.g=p.get('g',(0,0,1)); st=p.get('st',0); bob=p.get('bob',0); ln=p.get('lean',0); sw=p.get('sw',st); B=91; terra=p.get('terra',False)
    Y=lambda y:y+bob*(1 if y<78 else 0); T=lambda q:[(x+ln*max(0,78-y)/40,Y(y)) for x,y in q]; H=(round(ln*.9),bob)
    if v=='s': hf=p.get('hf',(29+st*3,66)); hb=p.get('hb',(47-st*4,65)); sf,sb=(35.8,54.4),(45.4,54.4)
    else: hf=p.get('hf',(25,66-st*1.5)); hb=p.get('hb',(55,66+st*1.5)); sf,sb=(31,54.4),(49,54.4)
    hf=(hf[0],Y(hf[1])); hb=(hb[0],Y(hb[1])); sf=T([sf])[0]; sb=T([sb])[0]
    def braco(a,b,tras=False):
        bi=-.9 if tras else .2; el=((a[0]+b[0])/2+(3 if v=='s' or b[0]>40 else -3),(a[1]+b[1])/2+1.5)
        if p.get('ext') and not tras: el=lerp(a,b,.5)
        pano='cam' if terra else 'jal'
        if terra: c.limb(el,b,2.6,2.2,sk,bi); w=lerp(el,b,.25)
        else: w=lerp(el,b,.7); c.limb(w,b,2.6,2.4,'luv',bi+.4)
        c.limb(a,el,3.9,3.4,pano,bi); c.limb(el,w,3.4,3,pano,bi)
        if terra: hand(c,b,sk,-.2 if tras else .6)
        else: c.e(b[0],b[1],2.5,2.4,'luv',bi+1,2)
    if v=='s':
        if not terra:   # cartuchos nas costas
            for k,r in enumerate(TINTAS): x=50.6+k*3; c.f(T([(x-1.8,51+k),(x+1.8,51+k),(x+1.8,67+k),(x-1.8,67+k)]),r,.6,2,False); c.l(T([(x-1.8,51+k),(x+1.8,51+k)]),1.6,'luv',3)
        braco(sb,hb,True)
    pernas(c,v,st,B,terra)
    if terra:
        t=c.f(T([(33,51),(47,51),(47.6,60),(46.4,73),(34,73),(32.4,60)] if v=='s' else [(30.8,51),(49.2,51),(49,60),(48,73),(32,73),(31,60)]),'cam',.6,9)
        for q in([(35.6,60),(37,71)],[(45,58),(44,71)]): c.fold(T(q),-1,t,1.2)
        if v=='d':
            c.flat(c.poly(T([(36,50),(44,50),(40,58.6)])),sk,3); c.l(T([(40,58.6),(40,64)]),.8,'cam',1)
            for s in(-1,1): c.l(T([(40+s*4,50.6),(40+s*3.2,56),(40+s*.8,61.4)]),.9,'st',4)
            c.f(T([(38.8,61),(41.2,61),(41.2,64),(38.8,64)]),'luv',1,1)
        c.f(T([(33.6,72),(46.8,72),(46.8,74.4),(33.6,74.4)] if v=='s' else [(31.8,72),(48.2,72),(48.2,74.2),(31.8,74.2)]),'dn',.4,1,False)
        for a,b in(((sf,hf),) if v=='s' else ((sf,hf),(sb,hb))): braco(a,b)
    else:
        if v=='s':
            c.f(T([(33,51),(46,51),(46.6,60),(46,71),(34,71),(32.4,60)]),'cam',.3,7); c.l(T([(33.6,52),(34.4,58),(36.4,61)]),.9,'st',4)
            q=c.f(T([(37.4,50.6),(47,51),(48.8,62),(50+sw*1.4,79),(44+sw,80.6),(38.6+sw*.5,79),(37.6,66),(36.6,58)]),'jal',.4,8); c.l(T([(37.4,52),(36.8,59),(37.8,67),(38.8+sw*.5,78.6)]),1,'jal',1)
            c.fold(T([(44,60),(45+sw,79)]),-1,q,1.2)
        elif v=='d':
            c.f(T([(32,51),(48,51),(47.6,62),(47,73),(33,73),(32.4,62)]),'cam',.3,8); c.flat(c.poly(T([(36.6,50),(43.4,50),(40,57.6)])),sk,3)
            for s in(-1,1): c.l(T([(40+s*4,50.6),(40+s*3.2,56),(40+s*.8,60.6)]),.9,'st',4)
            for s in(-1,1):
                M=lambda u:T([(40+s*x,y) for x,y in u]); q=c.f(M([(4.4,50.6),(9.2,51),(9.6,62),(11.4+sw*s*.6,79),(7.6,80.6),(5+sw*s*.4,79),(4.8,66),(3.8,57)]),'jal',.7 if s<0 else .3,5); c.l(M([(4.2,52),(3.9,58),(5,67),(5.2+sw*s*.4,78.8)]),1,'jal',1); c.f(M([(4,49.6),(7.4,50),(8,56),(5.4,59.4),(4,56)]),'jal',1,2)
        else:
            q=c.f(T([(30.6,51),(49.4,51),(50.4,62),(52+sw,79),(46+sw*.6,80.8),(40+sw,79.6),(34+sw*.6,80.8),(28+sw,79),(29.6,62)]),'jal',.4,10); c.l(T([(40,68),(40+sw,79.4)]),1,'jal',1)
        # cinto de frascos
        c.l(T([(33,69),(47.4,69)] if v=='s' else [(31,69),(49,69)]),2.8,'luv',2)
        if v=='s':
            for x,r in((35.4,'cia'),(39.6,'mag'),(43.8,'amr')): frasco(c,*T([(x,71.6)])[0],r,.52)
        elif v=='d':
            for x,r in((33.6,'cia'),(40,'mag'),(46.4,'amr')): frasco(c,*T([(x,71.6)])[0],r,.55)
        else:   # os tres cartuchos de tinta
            for k,r in enumerate(TINTAS): x=34.4+k*5.6; c.f(T([(x-2.4,52),(x+2.4,52),(x+2.4,67),(x-2.4,67)]),r,.6,3,False); c.l(T([(x-2.4,52),(x+2.4,52)]),1.8,'luv',3); c.l(T([(x-1,54.6),(x-1,63)]),.8,r,4)
            c.l(T([(31.4,59.6),(48.6,59.6)]),1.6,'luv',2)
        if v=='s' and p.get('f',1): frasco(c,hf[0]-1,hf[1]-4,p.get('cor','mag'),1.05,p.get('wa',-.2))
        for a,b in(((sf,hf),) if v=='s' else ((sf,hf),(sb,hb))): braco(a,b)
        if v=='s': c.f(T([(36,49.4),(46,49),(48,52),(42,54.4),(37.6,57.4)]),'jal',1,3)
    cabeca(c,v,H)
    if v=='d' and not terra:
        for h,r,s in((hf,'cia',-1),(hb,'mag',1)): frasco(c,h[0]+s,h[1]-4.6,r,1.05,s*.15); c.e(h[0],h[1],2.5,2.4,'luv',1,2)
    if p.get('alto'): frasco(c,*p['alto'])
    if p.get('fx'): p['fx'](c)
    c.T=(0,0,1); return c.out()
G=dict(size=(128,96),g=(24,0,1))
def bolhas(pts):
    def f(c):
        for x,y,q,r in pts: c.flat(c.ell(x,y,q,q),r,3); c.px(x-q*.4,y-q*.4,r,4)
    return f
def aura(c):
    for x,y,r in((25,60,'cia'),(23,46,'mag'),(52,42,'amr'),(56,56,'cia'),(55,70,'mag'),(24,74,'amr')): c.l([(x,y+3),(x,y-3)],1.4,r,3); c.px(x,y-5,r,4)
# 0-1 guarda, 2-4 ataque (arremesso), 5 dano, 6-7 bebendo a formula, 8 soltando
LUTA=[dict(hf=(25,61),hb=(43,62),st=.7,lean=-1),dict(hf=(25,61),hb=(43,62),st=.7,lean=-1,bob=1),
 dict(hf=(50,44),hb=(33,62),lean=5,st=.3,wa=.5),dict(hf=(17,54),hb=(48,62),lean=-7,ext=1,st=1,sw=2.4,f=0,alto=(4,48,'mag',1.05,-1),fx=bolhas(((12,43,1.4,'mag'),(16,38,1,'mag')))),dict(hf=(21,63),hb=(44,64),lean=-5,st=.8,sw=1,f=0,fx=bolhas(((-6,58,5,'mag'),(-13,50,3,'mag'),(-2,48,2.4,'cia'),(-14,64,2.2,'amr'),(-4,69,3,'mag'),(2,60,1.6,'amr')))),
 dict(hf=(35,63),hb=(51,59),lean=6,st=-.5),
 dict(hf=(28,54),hb=(47,63),lean=2,st=.4,f=0,alto=(28,48,'cia',1,.9)),dict(hf=(28,52),hb=(47,62),lean=3,st=.4,sw=1.2,f=0,alto=(28,46,'cia',1,1.1),fx=aura),dict(hf=(17,55),hb=(50,53),lean=-5,ext=1,st=1,sw=2,cor='amr',wa=-.6,fx=bolhas(((10,40,1.6,'amr'),(14,35,1.1,'amr'),(8,34,1,'amr'))))]
def anda(v,i,terra=False):
    st=[0,1,0,-1][i]; return corpo(v,dict(st=st,bob=-1 if i==2 else 0,terra=terra))
def retrato(terra=False,k=2.3): return corpo('d',dict(size=(96,96),g=(48-40*k,48-37*k,k),hf=(16,90),hb=(64,90),terra=terra))
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('herois','retratos'): os.makedirs(f'{A}/{d}',exist_ok=True)
    sheet(anda).save(f'{A}/herois/anderson.png'); sheet(lambda v,i:anda(v,i,True)).save(f'{A}/herois/anderson_terra.png')
    retrato().save(f'{A}/retratos/anderson.png'); retrato(True).save(f'{A}/retratos/anderson_terra.png')
    b=Image.new('RGBA',(1152,96)); [b.paste(corpo('s',dict(LUTA[i],**G)),(i*128,0)) for i in range(9)]; b.save(f'{A}/herois/anderson_batalha.png')
