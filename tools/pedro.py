"""Pedro Polises, o mago das cartas. Mesmas medidas e vistas de herois.py.
Uso: python3 tools/pedro.py [pasta de saida, padrao assets/]"""
import sys
from mauricio import *   # aproveita as pernas e a bota
R.update({'skP':hexs('5c332e 9a5544 d08a68 f0b691 fdd8b8 ffeed8'),'cab':hexs('120c0c 231817 382724 50392f 6e5142'),
 'noi':hexs('080c1c 101934 1b2a52 2c4275 45609c'),'amb':hexs('4a2208 86430e c4711a eda23a ffd27c'),'col':hexs('1c1d28 343644 555868 7f8394 b0b4c0'),
 'cv':hexs('5a0a14 a01a24 e0383a ff7a62 ffd0b8'),'ca':hexs('6a4204 b47c0a f0bc1c ffe25a fffbd0'),'cz':hexs('0a2060 1846a8 2c7cec 6cb8ff d8f0ff'),'dn':hexs('14151c 24262f 383b47 525664 747988')})
sk='skP'; CARTAS=('cv','ca','cz')
def carta(c,x,y,r,a=0.,k=1.,brilho=False):
    """carta de cor chapada com moldura clara; a acesa solta um rastro"""
    t=rot((x,y),a); q=[t(-2.9*k,-4.2*k),t(2.9*k,-4.2*k),t(2.9*k,4.2*k),t(-2.9*k,4.2*k)]
    if brilho: c.flat(c.poly([t(-4.1*k,-5.4*k),t(4.1*k,-5.4*k),t(4.1*k,5.4*k),t(-4.1*k,5.4*k)],False),r,3)
    c.flat(c.poly(q,False),r,4); c.flat(c.poly([t(-2*k,-3.3*k),t(2*k,-3.3*k),t(2*k,3.3*k),t(-2*k,3.3*k)],False),r,2); c.flat(c.poly([t(0,-1.9*k),t(1.3*k,0),t(0,1.9*k),t(-1.3*k,0)],False),r,4)
def leque(c,h,a=0.,k=.95):
    for i,r in enumerate(CARTAS): u=a+(i-1)*.5; t=rot(h,u); carta(c,*t(0,-5.4*k),r,u,k)
def cabeca(c,v,o):
    """cabelo castanho escuro curto, penteado para cima; barba rala e sorriso largo"""
    c.T=(o[0],o[1],1); big=c.g[2]>1
    ponto=lambda x,y,r,l: c.px(x+o[0],y+o[1],r,l)
    if v=='u':
        for x in(30.2,49.8): c.e(x,39.8,1.9,2.8,sk)
        c.f([(33,38),(47,38),(46.6,51),(33.4,51)],sk,-.6)
        m=c.f([(31,40),(30.2,33),(31,27),(33.4,22.6),(36,23),(38,20),(41,21.6),(44,19.8),(45.6,22.6),(48.6,24.6),(49.8,31),(49,40),(45.6,43.6),(40,44.2),(34.4,43.6)],'cab',.4,8)
        c.sh([(29,37),(51,37),(51,46),(29,46)],-1,m,False)
        for q in([(35,24),(34,32)],[(40,22),(40.6,31)],[(45,23.6),(46,32)]): c.fold(q,1,m,1.2)
        c.T=(0,0,1); return
    S3=v=='s'
    F=[(30.6,32),(30,38),(30.6,43),(33,47.4),(36.8,49.8),(41.4,47.8),(45.6,43.6),(47.8,38),(47.4,31),(42,27),(33.4,27)] if S3 else [(31.4,32),(31.2,39),(32.2,44.4),(35.8,48.8),(40,50.2),(44.2,48.8),(47.8,44.4),(48.8,39),(48.6,32),(45,27),(35,27)]
    if S3: c.f([(38,25),(45,24),(49,29),(49.2,35),(47.6,40.6),(45.6,41.6),(43.8,37)],'cab',-.1,6)
    else:
        for x in(30.2,49.8): c.e(x,40,2,3,sk,-.1)
    f=c.fill(c.poly(F),sk,8,bias=.65,dith=0,edge=False)
    c.sh([(43,30),(50,30),(50,45),(41,50),(37,49),(42,46),(44.5,40)] if S3 else [(47,30),(51,30),(51,45),(43,50),(39,49.6),(45,46.4),(47.2,41)],-1,f)
    if S3: c.e(46.6,40,1.9,2.9,sk,.1); ponto(46,40,sk,1)
    # barba rala, so um sombreado de fios
    Bb=[(45,40),(46.4,41),(44.6,45.4),(41,49),(36.6,50.6),(32.4,48),(30.4,44),(33,42.8),(39,43),(42.6,42.8)] if S3 else [(30.8,38),(32.6,40.4),(34.6,43),(40,42.6),(45.4,43),(47.4,40.4),(49.2,38),(48.6,45),(44.6,49.6),(40,51),(35.4,49.6),(31.4,45)]
    b=c.poly(Bb)&f; yy,xx=np.mgrid[:c.h,:c.w]
    c.flat(b&((xx+2*yy)%4==0),'cab',3) if big else c.shift(b,-1)
    if big: c.flat(b&~nd.binary_erosion(f,iterations=3)&((xx+yy)%2==0),'cab',3)
    x0=35 if S3 else 40
    if big:
        for s in(-1,1):
            x=x0+s*4.9; c.flat(c.ell(x,39.4,2.4,1.45),'lin',4); c.flat(c.ell(x,39.4,1.2,1.4),'lea',1); c.flat(c.ell(x,39.4,.6,.75),'cab',0); c.flat(c.ell(x-.5,38.9,.4,.4),'lin',4)
            c.l([(x-2.5,38.8),(x,37.8),(x+2.5,38.8)],.8,'cab',0); c.l([(x-s*2.6,36.2),(x+s*.6,35.2),(x+s*3.2,36.2)],1.25,'cab',1); c.l([(x-2,41.2),(x,41.7),(x+2,41.2)],.4,sk,2)
        c.l([(40.9,39),(41.5,42)],.5,sk,2); c.l([(38.4,42.5),(39.5,43.1),(40.8,43.1),(41.6,42.4)],.6,sk,1); c.flat(c.ell(39.8,41.8,.7,.6),sk,5)
        c.flat(c.poly([(35.4,44.6),(40,45.2),(44.6,44.6),(43,47.4),(40,48.4),(37,47.4)]),sk,0); c.flat(c.poly([(36.2,45),(40,45.6),(43.8,45),(42.4,46.8),(40,47.3),(37.6,46.8)]),'lin',4); c.l([(38,48.8),(42,48.8)],.6,sk,2)
    else:
        for x,n,d in(((31,2,0),(36,3,0)) if S3 else ((34,3,1),(43,3,0))):
            for k in range(n): ponto(x+k,36,'cab',0); ponto(x+k,38,'cab',0); ponto(x+k,39,'lin',4); ponto(x+k,40,'lin',4)
            q=x+(1 if n==3 else 0); ponto(q,39,'cab',0); ponto(q,40,'lea',2)
        ponto(33 if S3 else 40,42,sk,2)
        a=32 if S3 else 38
        for k in range(3 if S3 else 4): ponto(a+k,45,'lin',4)
        ponto(a-1,44,sk,0); ponto(a+(3 if S3 else 4),44,sk,0)
        for k in range(3 if S3 else 4): ponto(a+k,46,sk,1)
    P=[(31.4,32.6),(31,27.6),(32,23),(35,23.4),(36,19.8),(39.4,21.4),(42.6,19.2),(44.6,22),(48,23.4),(49.2,29),(48.4,36),(46.4,36.4),(45.6,31.6),(43,28.8),(38,28.2),(34.4,29)] if S3 else [(31,37),(30.4,31),(31.2,26),(33.4,22.4),(36,22.8),(38,19.8),(41,21.4),(44.4,19.4),(46,22.4),(48.8,24.8),(49.8,30.6),(49,37),(47.8,33.4),(46.6,29.8),(43,28.2),(39,29),(35,28.4),(33,30.6),(32,33.6)]
    m=c.f(P,'cab',.5,6); d=-1 if S3 else 0
    for q in([(35,28),(36,23)],[(39.6,28.4),(41,22)],[(44.6,27.8),(45.6,22.6)]): c.fold([(x+d,y) for x,y in q],-1,m,1)
    for q in([(37.4,27.4),(38.4,21.6)],[(42.4,27.4),(43.8,21)]): c.fold([(x+d,y) for x,y in q],1,m,1)
    c.T=(0,0,1)
def corpo(v,p):
    c=S(*p.get('size',(80,96))); c.g=p.get('g',(0,0,1)); st=p.get('st',0); bob=p.get('bob',0); ln=p.get('lean',0); sw=p.get('sw',st); B=91; terra=p.get('terra',False)
    Y=lambda y:y+bob*(1 if y<78 else 0); T=lambda q:[(x+ln*max(0,78-y)/40,Y(y)) for x,y in q]; H=(round(ln*.9),bob)
    if v=='s': hf=p.get('hf',(28+st*3,66)); hb=p.get('hb',(48-st*4,65)); sf,sb=(35.4,54.4),(46.4,54.4)
    else: hf=p.get('hf',(23.4,66-st*1.5)); hb=p.get('hb',(56.6,66+st*1.5)); sf,sb=(29.2,54.4),(50.8,54.4)
    hf=(hf[0],Y(hf[1])); hb=(hb[0],Y(hb[1])); sf=T([sf])[0]; sb=T([sb])[0]
    def braco(a,b,tras=False):
        bi=-.9 if tras else .2; el=((a[0]+b[0])/2+(3 if v=='s' or b[0]>40 else -3),(a[1]+b[1])/2+1.5)
        if p.get('ext') and not tras: el=lerp(a,b,.5)
        if terra: c.limb(a,el,4.4,3.7,sk,bi); c.limb(el,b,3.4,2.5,sk,bi); w=lerp(a,el,.7); c.limb(a,w,5,4.9,'toga',bi+.2); hand(c,b,sk,-.2 if tras else .6); return
        c.limb(a,el,4.6,4,'col',bi+.5); c.limb(el,b,3.6,2.8,'col',bi+.5); w=lerp(el,b,.6); c.limb(w,b,3.1,2.6,'mad',bi); c.l([(w[0]-2.4,w[1]-1),(w[0]+2.4,w[1]+1)],1.2,'amb',3 if not tras else 2); hand(c,b,sk,-.2 if tras else .7)
    if not terra and v!='u':   # capa por tras, com o forro aparecendo
        K=[(40,50),(50,50.6),(55+sw,62),(60+sw*2.4,80),(55+sw*2,86),(49+sw*1.4,83),(44+sw,86),(41,70)] if v=='s' else [(28,51),(52,51),(57+sw,64),(60+sw*1.4,82),(53+sw,86.4),(46+sw,83),(40+sw,85),(34+sw,83),(27+sw,86.4),(20+sw*1.4,82),(23+sw,64)]
        m=c.f(T(K),'amb' if v=='d' else 'noi',-.6 if v=='d' else .5,8)
        if v=='s':
            for u in([(48,58),(51+sw*1.4,83)],[(51.6,58),(56+sw*2,83)]): c.fold(T(u),-1,m,1.4)
            c.l(T([(41.4,56),(41.6,70),(44.4+sw,85)]),1.4,'amb',3,m)
        else:
            for s in(-1,1):   # avesso escuro na borda de fora
                q=c.f(T([(40+s*x+sw*k,y) for x,y,k in((9.6,50.6,0),(14,57,.3),(17,66,1),(20,82,1.4),(14.6,86,1),(14.4,70,.8))]),'noi',.7 if s<0 else .2,5); c.fold(T([(40+s*15,62),(40+s*16.6+sw,82)]),-1,q,1.1)
    if v=='s': braco(sb,hb,True)
    if v=='s' and p.get('leque_tras'): leque(c,hb,p['leque_tras'])
    pernas(c,v,st,B,terra)
    if terra:
        t=c.f(T([(32.4,51),(47.6,51),(48,60),(46,73),(34,73),(31.4,59)] if v=='s' else [(29,51),(51,51),(50.4,60),(47.8,73),(32.2,73),(29.6,60)]),'toga',.3,9)
        for q in([(35.6,63),(37,71)],[(45,61),(44,71)]): c.fold(T(q),-1,t,1.2)
        if v=='d': c.flat(c.poly(T([(36.2,50),(43.8,50),(42.4,53),(40,54),(37.6,53)])),sk,3); c.l(T([(42.6,58.6),(45,59.6),(47.4,58.4)]),.9,'lin',3); c.l(T([(35,56),(45,56)]),.7,'dn',4)
        c.f(T([(33.8,72),(46.4,72),(46.4,74.4),(33.8,74.4)] if v=='s' else [(32,72),(48,72),(48,74.2),(32,74.2)]),'dn',.8,1,False)
        if v=='d':
            for s in(-1,1): c.l([(40+s*8.6,76),(40+s*8.8,84)],.8,'lin',3)   # listra da calca de treino
        for a,b in(((sf,hf),) if v=='s' else ((sf,hf),(sb,hb))): braco(a,b)
    else:
        if v!='u':
            t=c.f(T([(32.4,51),(47,51),(47.6,60),(46,73),(34,73),(31.4,59)] if v=='s' else [(30,51),(50,51),(49.6,60),(47.4,73),(32.6,73),(30.4,60)]),'col',.5,8)
            # colete com losangos de naipe
            q=c.f(T([(34.4,55),(44,53),(46.8,60),(46,75),(40,74),(35,76),(32.6,72),(32.4,61)] if v=='s' else [(33,53),(37,57.6),(40,61),(43,57.6),(47,53),(48.4,62),(47.4,73),(43,77),(40,74),(37,77),(32.6,73),(31.6,62)]),'noi',.8,6)
            if v=='d':
                for x,y,r in((40,65.4,'ca'),(35.6,62.6,'cv'),(44.4,62.6,'cz')): c.flat(c.poly(T([(x,y-2.4),(x+1.7,y),(x,y+2.4),(x-1.7,y)]),False),r,2)
                c.flat(c.poly(T([(36.6,50),(43.4,50),(40,55.6)])),sk,3)
            else: c.flat(c.poly(T([(37,61.4),(38.8,64),(37,66.6),(35.2,64)]),False),'ca',2)
            c.l(T([(33,71),(46.8,71)] if v=='s' else [(31.8,71),(48.2,71)]),2.8,'mad',2); c.e(*T([(35 if v=='s' else 40,71)])[0],2.4,2,'amb',1.2)
            c.f(T([(42,71),(46.6,71),(46.8,77),(42.2,77)] if v=='s' else [(43.6,71.6),(48.6,71.6),(48.8,77.4),(43.8,77.4)]),'mad',1,2)   # estojo do baralho
        for a,b in(((sf,hf),) if v=='s' else ((sf,hf),(sb,hb))): braco(a,b)
        if v=='u':
            m=c.f(T([(28,50),(52,50),(56+sw,64),(60+sw*1.4,82),(53+sw,86.4),(46+sw,83.4),(40+sw,86),(34+sw,83.4),(27+sw,86.4),(20+sw*1.4,82),(24+sw,64)]),'noi',.8,11)
            for u,k in(([(33,58),(28+sw,84)],-1),([(40,58),(40+sw,84)],-1),([(47,58),(52+sw,84)],-1),([(36.4,58),(34+sw,81)],1),([(43.6,58),(46+sw,81)],1)): c.fold(T(u),k,m,1.4)
            c.l(T([(20.6+sw*1.4,81),(27+sw,85.2),(34+sw,82.4),(40+sw,85),(46+sw,82.4),(53+sw,85.2),(59.4+sw*1.4,81)]),1.4,'amb',3,m)
            c.flat(c.poly(T([(40,60),(45,67),(40,74),(35,67)]),False),'amb',3); c.flat(c.poly(T([(40,62.6),(43.2,67),(40,71.4),(36.8,67)]),False),'noi',2)
            c.f(T([(30,50),(33,46.4),(47,46.4),(50,50),(47,54),(40,55),(33,54)]),'noi',1.4,4); c.l(T([(33.4,47),(40,48),(46.6,47)]),1.2,'amb',3)
        elif v=='d':   # gola alta aberta
            for s in(-1,1): q=c.f(T([(40+s*x,y) for x,y in((3.6,53.4),(6,48.4),(11,46.4),(14.4,52.4),(11.4,57.4),(6.6,57))]),'noi',1.2 if s<0 else .6,4); c.l(T([(40+s*x,y) for x,y in((3.8,53.4),(6.2,48.8),(10.8,47))]),1.2,'amb',3,q)
            c.l(T([(34,56.6),(40,59),(46,56.6)]),1,'amb',3); c.e(40,Y(59),1.7,1.7,'amb',1.4)
        else: q=c.f(T([(35.4,55.6),(37.6,50.4),(43,47),(50.6,47.4),(52,54),(46.4,58),(39,58)]),'noi',1.1,4); c.l(T([(36,55),(38,50.8),(43.2,47.8)]),1.2,'amb',3,q)
    cabeca(c,v,H)
    if not terra:
        if v=='d': leque(c,(hf[0],hf[1]-1),0); hand(c,hf,sk,.8); carta(c,hb[0]+1,hb[1]-4.4,'ca',.25,.95); hand(c,hb,sk,.8)
        if v=='s' and p.get('leque') is not None: leque(c,(hf[0]-.6,hf[1]-1),p['leque']); hand(c,hf,sk,.8)
    for x,y,r,a,b in p.get('cartas',()): carta(c,x,y,r,a,1.05,b)
    if p.get('fx'): p['fx'](c)
    c.T=(0,0,1); return c.out()
G=dict(size=(128,96),g=(24,0,1))
def rastro(r,*ps):
    def f(c):
        for q in ps: c.l([(float(a),float(b)) for a,b in q],1.5,r,3); c.l([(a,b) for a,b in q][:2],1,r,4)
    return f
# 0-1 guarda, 2-4 ataque (carta arremessada), 5 dano, 6-7 embaralhando, 8 soltando as tres
LUTA=[dict(hf=(24,61),leque=-.5,hb=(46,64),st=.7,lean=-1),dict(hf=(24,61),leque=-.5,hb=(46,64),st=.7,lean=-1,bob=1,sw=1.2),
 dict(hf=(42,50),leque=.6,hb=(52,60),lean=4,st=.3),dict(hf=(15,55),hb=(51,62),lean=-7,ext=1,st=1,sw=3,cartas=((1,50,'ca',-1.25,True),),fx=rastro('ca',((12,54),(6,51)),((16,51),(9,46),(4,45)))),dict(hf=(19,62),hb=(48,64),lean=-5,st=.8,sw=1.6,cartas=((-14,52,'ca',-1.5,True),),fx=rastro('ca',((-8,53),(0,56),(8,58)))),
 dict(hf=(34,64),leque=.2,hb=(53,59),lean=6,st=-.5),
 dict(hf=(28,60),hb=(38,62),lean=1,st=.5,cartas=((22,52,'cv',-.6,False),(29,46,'ca',0,False),(36,52,'cz',.6,False))),dict(hf=(28,59),hb=(38,61),lean=1,st=.5,sw=1.6,cartas=((19,45,'cv',-.5,False),(24,32,'ca',-.1,True),(17,58,'cz',-1.1,False))),
 dict(hf=(16,56),hb=(53,55),lean=-6,ext=1,st=1,sw=3,cartas=((3,40,'cv',-1,True),(-5,55,'ca',-1.5,True),(3,69,'cz',-2,True)))]
def anda(v,i,terra=False):
    st=[0,1,0,-1][i]; p=dict(st=st,bob=-1 if i==2 else 0,terra=terra)
    if v=='d' and not terra: p.update(hf=(22.6,65+st))
    if v=='s' and not terra: p.update(hf=(27+st*2,65),leque=-.7)
    return corpo(v,p)
def retrato(terra=False,k=2.3): return corpo('d',dict(size=(96,96),g=(48-40*k,48-37*k,k),hf=(12,92),hb=(68,92),terra=terra))
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('herois','retratos'): os.makedirs(f'{A}/{d}',exist_ok=True)
    sheet(anda).save(f'{A}/herois/pedro.png'); sheet(lambda v,i:anda(v,i,True)).save(f'{A}/herois/pedro_terra.png')
    retrato().save(f'{A}/retratos/pedro.png'); retrato(True).save(f'{A}/retratos/pedro_terra.png')
    b=Image.new('RGBA',(1152,96)); [b.paste(corpo('s',dict(LUTA[i],**G)),(i*128,0)) for i in range(9)]; b.save(f'{A}/herois/pedro_batalha.png')
