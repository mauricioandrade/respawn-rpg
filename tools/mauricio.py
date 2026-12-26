"""Mauricio Joker, o Juiz Carrasco. Mesmas medidas e vistas de herois.py.
Uso: python3 tools/mauricio.py [pasta de saida, padrao assets/]"""
import sys
from herois import *
R.update({'skM':hexs('5a302c 964f40 cb8562 eab089 fbd3ae ffeacf'),'hrM':hexs('0b090d 17131a 262029 3a313c 544855'),
 'toga':hexs('09080e 14121b 211e2b 332e40 4b4459'),'bor':hexs('22060f 4a0f1c 7a1b2a a92f38 cf5548 ee8a6c'),
 'lat':hexs('3f2310 7a4d1c b98230 e3b850 ffe48c fff8cf'),'mad':hexs('22100c 47221a 71392a 9c573b c98055'),
 'bota':hexs('0c0a0e 1c181e 302a30 494046 685c62'),'pap':hexs('7a6a58 b09c80 d8c8a6 f1e6cb fffbee')})
sk='skM'
def martelo(c,h,a):
    """malhete de juiz do tamanho de um machado: bate de um lado, corta do outro"""
    t=rot(h,a); c.l([t(0,9),t(0,-19)],2.8,'mad',2); c.l([t(-.7,8),t(-.7,-18)],.9,'mad',4); c.l([t(-1.6,9),t(1.6,9)],2,'lat',3)
    # lamina virada para o inimigo
    c.f([t(-3,-21),t(-8,-23),t(-12.4,-28),t(-14.4,-19),t(-12.4,-9.4),t(-8,-14.6),t(-3,-16)],'st',-1.2,3,False); c.l([t(-12.2,-27),t(-14,-19),t(-12.2,-10.4)],1.5,'st',5); c.l([t(-9,-20.6),t(-9,-17)],.9,'st',1)
    c.f([t(-4,-24),t(8.6,-24),t(8.6,-13),t(-4,-13)],'mad',.8,5,False)
    for x in(-2.6,7.2): c.l([t(x,-23.8),t(x,-13.2)],1.8,'lat',3); c.l([t(x-.5,-23),t(x-.5,-18.4)],.7,'lat',5)
def processo(c,x,y,a=0.,k=1.):
    """pasta de autos, amarrada com fita"""
    t=rot((x,y),a); c.f([t(-5*k,-6.4*k),t(5*k,-6.4*k),t(5*k,6.4*k),t(-5*k,6.4*k)],'bor',.5,3,False); c.l([t(5*k,-5.8*k),t(5*k,6*k)],1.6,'pap',4); c.l([t(-3.6*k,6.2*k),t(5*k,6.2*k)],1.3,'pap',3)
    c.l([t(-5*k,0),t(5*k,0)],1.1,'lat',4); c.l([t(-.4,-6.2*k),t(-.4,6.2*k)],1,'lat',3)
def cabeca(c,v,o):
    """cabelo preto curto com volume em cima, oculos escuros quadrados, bigode fino"""
    c.T=(o[0],o[1],1); big=c.g[2]>1
    ponto=lambda x,y,r,l: c.px(x+o[0],y+o[1],r,l)
    if v=='u':
        for x in(30.4,49.6): c.e(x,39.8,1.7,2.6,sk)
        c.f([(33,38),(47,38),(46.6,51),(33.4,51)],sk,-.6)
        m=c.f([(30.8,40),(30,33),(31.4,26.4),(35.6,22.4),(41,21.4),(46,23),(49.4,27.6),(50,33),(49.2,40),(46,44.6),(40,45.4),(34,44.6)],'hrM',.4,8)
        c.sh([(29,38),(51,38),(51,47),(29,47)],-1,m,False)
        for q in([(35,24),(34,32)],[(40,23),(41,31)],[(45.6,25),(46.4,32)]): c.fold(q,1,m,1.2)
        c.l([(30.4,38),(32,38.4)],1,'toga',0); c.l([(48,38.4),(49.6,38)],1,'toga',0); c.T=(0,0,1); return
    S3=v=='s'
    F=[(30.4,32),(29.8,38),(30.4,43),(32.8,47),(36.6,49.2),(41.4,47.4),(45.8,43.4),(47.8,38),(47.4,31),(42,27),(33.4,27)] if S3 else [(31,32),(30.8,39),(32,44.2),(35.8,48.4),(40,49.6),(44.2,48.4),(48,44.2),(49.2,39),(49,32),(45,27),(35,27)]
    if S3: c.f([(37,25),(45,23.6),(49.2,29),(49.6,35),(48,41),(45.4,43),(43.4,37)],'hrM',-.1,6)
    else:
        for x in(30.2,49.8): c.e(x,39.8,1.8,2.7,sk,-.1)
    f=c.fill(c.poly(F),sk,8,bias=.6,dith=0,edge=False)
    c.sh([(43,30),(50,30),(50,45),(41,50),(37,49),(42,46),(44.5,40)] if S3 else [(47,30),(51,30),(51,45),(43,50),(39,49.6),(45,46.4),(47.2,41)],-1,f)
    if S3: c.e(46.6,40,1.8,2.7,sk,.1); ponto(46,40,sk,1)
    x0=35 if S3 else 40
    # oculos escuros: as lentes tapam os olhos
    if big:
        for s in(-1,1):
            x=x0+s*5; c.flat(c.poly([(x-4.4,36.6),(x+4.4,36.6),(x+4.1,41),(x+2.6,42.6),(x-2.6,42.6),(x-4.1,41)],False),'toga',0); c.flat(c.poly([(x-3.5,37.6),(x+3.5,37.6),(x+3.2,40.7),(x+2.2,41.7),(x-2.2,41.7),(x-3.2,40.7)],False),'toga',2); c.l([(x-2.6,40.6),(x-.2,38)],.8,'toga',4); c.l([(x-1,41),(x+.8,39)],.4,'toga',4)
            c.l([(x-s*2.6,35.4),(x+s*.6,34.6),(x+s*3.6,35.6)],1.1,'hrM',1)
        c.l([(38.6,37.6),(41.4,37.6)],1.1,'toga',0); c.l([(30.6,37.6),(31.6,37.6)],1,'toga',0); c.l([(48.4,37.6),(49.4,37.6)],1,'toga',0)
        c.l([(41,40.4),(41.6,42.6)],.5,sk,2); c.l([(38.5,43),(39.6,43.5),(40.8,43.5),(41.6,42.9)],.6,sk,1); c.flat(c.ell(39.8,42.2,.7,.6),sk,5)
        c.f([(35.4,45.6),(37.4,44.4),(39.4,44),(40,44.4),(40.6,44),(42.6,44.4),(44.6,45.6),(42.6,45.5),(40,45.3),(37.4,45.5)],'hrM',.4,2)
        c.l([(36.8,46.6),(38.6,47.2),(41.2,47.2),(43.6,46.3)],.6,sk,0); c.l([(38.6,48),(41.6,47.9)],.6,sk,2)
    else:
        for x,n in(((30,4),(35,6)) if S3 else ((33,6),(41,6))):
            for k in range(n):
                for y in range(37,41): ponto(x+k,y,'toga',0 if y in(37,) else 1)
            ponto(x+1,38,'toga',4); ponto(x+2 if n>4 else x+1,39,'toga',3)
            for k in range(1,n-1): ponto(x+k,41,'toga',1)
        ponto(34 if S3 else 39,38,'toga',0); ponto(34 if S3 else 40,38,'toga',0)
        ponto(33 if S3 else 40,42,sk,2)
        for k in range(5 if S3 else 6): ponto((31 if S3 else 37)+k,44,'hrM',1)
        for k in range(3 if S3 else 4): ponto((32 if S3 else 38)+k,46,sk,1)
    if S3: c.l([(41,37.6),(46,38.4)],1.1,'toga',0)
    P=[(31,33),(30.6,28),(33,23.6),(38,20.8),(44,21.6),(48.6,25.8),(49.4,32),(48,37),(46,37),(45.4,32.4),(42.6,29.6),(37.4,30.6),(33.4,29.8)] if S3 else [(30.8,37),(30,31),(31.4,25.8),(35,22),(40.4,20.6),(45.6,22),(49,26.4),(50,31.6),(49.2,37),(48,33.6),(46.4,30),(42.6,29),(38.4,30.4),(35,29.4),(33,30.8),(32,34)]
    m=c.f(P,'hrM',.5,7); d=-1 if S3 else 0
    for q in([(34.6,29),(36,24),(40,22)],[(39.4,29.4),(41,24.6),(45,23.4)],[(45,28.6),(45.6,25.6)]): c.fold([(x+d,y) for x,y in q],-1,m,1)
    for q in([(36.8,28.6),(38,24.6)],[(42.6,27.4),(43.6,24.8)]): c.fold([(x+d,y) for x,y in q],1,m,1)
    c.T=(0,0,1)
def pernas(c,v,st,B,terra):
    pant,sho=('dn','bota') if terra else ('toga','bota')
    q=5 if terra else 13
    if v=='s':
        for i,(x,dx,l) in enumerate(((42,st*5,max(0,-st)*2),(38,-st*5,max(0,st)*2))):
            f=x+dx; b=-.8 if i==0 else 0; y=B-l; m=((x+f)/2-1,77); c.limb((x-.5,66),m,4.2,3.6,pant,b); c.limb(m,(f,y-5),3.5,3.1,pant,b); c.f([(f-3.2,y-q),(f+3.4,y-q),(f+3.4,y),(f-6.6,y),(f-6.4,y-2.4),(f-2.8,y-4.6)],sho,.6+b,3,False)
    else:
        for s in(-1,1):
            l=2.4 if st*s>0 else 0; x=40+s*4.9; y=B-l; b=0 if s<0 else -.4; c.limb((x-s*.5,66),(x,77),4.3,3.7,pant,b); c.limb((x,77),(x+s*.3,y-5),3.6,3.3,pant,b); c.f([(x-3.6,y-q),(x+3.6,y-q),(x+3.8,y-2),(x+s+3.8,y),(x+s-3.8,y),(x-3.8,y-2)],sho,.6+b,3,False)
def corpo(v,p):
    c=S(*p.get('size',(80,96))); c.g=p.get('g',(0,0,1)); st=p.get('st',0); bob=p.get('bob',0); ln=p.get('lean',0); sw=p.get('sw',st); B=91; terra=p.get('terra',False)
    Y=lambda y:y+bob*(1 if y<78 else 0); T=lambda q:[(x+ln*max(0,78-y)/40,Y(y)) for x,y in q]; H=(round(ln*.9),bob)
    if v=='s': hf=p.get('hf',(28+st*3,66)); hb=p.get('hb',(48-st*4,65)); sf,sb=(35.4,54.4),(46,54.4)
    else: hf=p.get('hf',(22,67-st*1.5)); hb=p.get('hb',(56.4,66+st*1.5)); sf,sb=(29.6,54.4),(50.4,54.4)
    hf=(hf[0],Y(hf[1])); hb=(hb[0],Y(hb[1])); sf=T([sf])[0]; sb=T([sb])[0]
    def braco(a,b,tras=False):
        """manga ate o cotovelo; o antebraco mostra as tatuagens"""
        bi=-.9 if tras else .2; el=((a[0]+b[0])/2+(3 if v=='s' or b[0]>40 else -3),(a[1]+b[1])/2+1.5)
        if p.get('ext') and not tras: el=lerp(a,b,.5)
        c.limb(a,el,4,3.4,sk,bi); m=c.limb(el,b,3.2,2.5,sk,bi)
        for k,d in((.12,-1.4),(.3,.8),(.42,-1),(.6,.9),(.72,-.8)): x,y=lerp(el,b,k); c.flat(c.ell(x+d,y,1.25,.85,k*5)&m,'ind',2)
        if terra: w=lerp(a,el,.8); c.limb(a,w,4.7,4.6,'bor',bi+.4)
        else:
            w=lerp(a,el,.95); u=(w[0]-a[0],w[1]-a[1]); n=math.hypot(*u) or 1; u=(u[0]/n,u[1]/n); q=[(a[0]-u[1]*4.4,a[1]+u[0]*4.4),(w[0]-u[1]*7,w[1]+u[0]*7),(w[0]+u[1]*7,w[1]-u[0]*7),(a[0]+u[1]*4.4,a[1]-u[0]*4.4)]
            c.f(q,'toga',bi+.6,5); c.l([q[1],q[2]],1.8,'bor',3); c.l([lerp(q[1],a,.1),lerp(q[2],a,.1)],.8,'lat',3)
        hand(c,b,sk,-.2 if tras else .6)
    if v=='s':
        if p.get('livro') and p.get('livro_tras'): processo(c,*p['livro'])
        braco(sb,hb,True)
    pernas(c,v,st,B,terra)
    if terra:
        t=c.f(T([(32.6,51),(47.4,51),(48,60),(46.4,73),(34,73),(32,60)] if v=='s' else [(29.6,51),(50.4,51),(50,60),(48.4,73),(31.6,73),(30,60)]),'bor',.7,9)
        for q in([(35.6,63),(37,71)],[(45,61),(44,71)]): c.fold(T(q),-1,t,1.2)
        if v=='d':
            c.flat(c.poly(T([(36.4,50),(43.6,50),(42.4,53),(40,53.8),(37.6,53)])),sk,3)
            for x,y,k in((44.6,57.4,1.5),(46,60.6,1.7),(43.4,61.6,1.7),(41,64.4,1.8),(44.6,65,1.9),(38,66.4,1.5),(41.4,68,1.8),(35.4,67.6,1.2),(45.4,69,1.6)): c.flat(c.ell(*T([(x,y)])[0],k,k*.7,x)&t,'toga',1)
        elif v=='s':
            for x,y,k in((33.8,60,1.1),(35,63,1.5),(33.6,66,1.4),(36,68,1.5)): c.flat(c.ell(*T([(x,y)])[0],k,k*.7,y)&t,'toga',1)
        c.f(T([(33.6,72),(46.8,72),(46.8,74.4),(33.6,74.4)] if v=='s' else [(31.4,72),(48.6,72),(48.6,74.2),(31.4,74.2)]),'dn',.4,1,False)
        for a,b in(((sf,hf),) if v=='s' else ((sf,hf),(sb,hb))): braco(a,b)
    else:
        # toga aberta na frente, forro bordo
        if v=='s':
            c.f(T([(33,51),(46,51),(46.6,60),(46,72),(34,72),(32,60)]),'bor',-.2,7)
            q=c.f(T([(37,50.6),(47.6,51),(50+sw*.6,62),(53+sw*1.6,83),(46+sw,85),(38.6+sw*.5,83.4),(37.4,68),(36,58)]),'toga',.8,8); c.l(T([(37,52),(36.4,59),(37.6,68),(38.8+sw*.5,83)]),1.7,'bor',3); c.l(T([(38.4,53),(38,60),(39,69),(40.2+sw*.5,83)]),.7,'lat',3)
            for u in([(43,60),(44+sw,82)],[(48,62),(49.6+sw*1.4,82)]): c.fold(T(u),-1,q,1.3)
            c.l(T([(33,68.4),(37,68.8)]),2.8,'mad',2)
        elif v=='d':
            c.f(T([(32,51),(48,51),(47.6,62),(47,73),(33,73),(32.4,62)]),'bor',.3,8); c.l(T([(33,68.6),(47,68.6)]),3,'mad',2); c.e(40,Y(68.6),2.6,2.1,'lat',1)
            for s in(-1,1):
                M=lambda u:T([(40+s*x,y) for x,y in u]); q=c.f(M([(4,50.6),(10.4,51),(11,62),(13.6+sw*s*.6,83.4),(9,85.4),(5+sw*s*.4,83.6),(4.8,68),(3.4,57)]),'toga',.9 if s<0 else .4,6); c.l(M([(3.8,52),(3.6,58),(5,68),(5.2+sw*s*.4,83.4)]),1.7,'bor',4); c.l(M([(5.3,53),(5.1,59),(6.5,68),(6.8+sw*s*.4,83.6)]),.7,'lat',3); c.fold(M([(9,62),(10.4,82)]),-1,q,1.3)
            for a in(-1,1): c.l(T([(40+a*3,51),(40+a*.8,59.6)]),.6,'st',2)   # corrente com a placa de militar
            c.f(T([(38.6,59),(41.4,59),(41.4,63),(38.6,63)]),'st',1.4,2)
            for w,y in((3.8,52),(3,55)): c.f(T([(40-w,y-1.6),(40+w,y-1.6),(40+w*.8,y+2.4),(40,y+3),(40-w*.8,y+2.4)]),'lin',.9,2)   # jabo
        else:
            q=c.f(T([(29.6,51),(50.4,51),(51.4,62),(54.4+sw,83),(47+sw*.6,85.4),(40+sw,84),(33+sw*.6,85.4),(25.6+sw,83),(28.6,62)]),'toga',.7,10); c.l(T([(26.4+sw,82),(33+sw*.6,84.2),(40+sw,82.8),(47+sw*.6,84.2),(53.6+sw,82)]),1.6,'bor',3,q)
            for u in([(34,60),(32+sw,82)],[(40,58),(40+sw,82)],[(46,60),(48+sw,82)]): c.fold(T(u),-1,q,1.3)
            c.l(T([(40,57),(40,67)]),1.2,'lat',3); c.l(T([(35.4,59),(44.6,59)]),1.2,'lat',3)   # balanca nas costas
            for x in(35.4,44.6): c.l(T([(x,59),(x-1.6,63)]),.6,'lat',2); c.l(T([(x,59),(x+1.6,63)]),.6,'lat',2); c.f(T([(x-2.4,63),(x+2.4,63),(x,65.4)]),'lat',.6,2)
        if v=='s': martelo(c,hf,p.get('wa',-.8))
        for a,b in(((sf,hf),) if v=='s' else ((sf,hf),(sb,hb))): braco(a,b)
        # gola larga da toga
        if v=='s': c.f(T([(32.4,49.4),(46,48.6),(50,52),(48.6,56.6),(41,55),(34,55.6)]),'bor',.8,4); c.l(T([(34,55.2),(41,54.6),(48.4,56.2)]),.9,'lat',4); c.f(T([(32,50.4),(35.6,50.4),(35.4,57.4),(32.6,57)]),'lin',.9,2)
        elif v=='d':
            for s in(-1,1): c.f(T([(40+s*x,y) for x,y in((4,49),(9,49),(14,53),(12.4,57.4),(7.4,55.4),(4.4,53.6))]),'bor',1 if s<0 else .5,4); c.l(T([(40+s*x,y) for x,y in((13.6,54),(12.2,57),(7.4,55),(4.6,53.4))]),.9,'lat',4)
        else: c.f(T([(29,50),(35,48.4),(45,48.4),(51,50),(54,54),(47,57),(40,58),(33,57),(26,54)]),'bor',.8,5)
    cabeca(c,v,H)
    if v=='d' and not terra:
        martelo(c,hf,p.get('wa',3.0)); hand(c,hf,sk); processo(c,hb[0]+.6,hb[1]-2.4,.12,.85); hand(c,(hb[0]+2,hb[1]+1),sk)
    if p.get('livro') and not p.get('livro_tras'): processo(c,*p['livro'])
    if p.get('fx'): p['fx'](c)
    c.T=(0,0,1); return c.out()
G=dict(size=(128,96),g=(24,0,1))
def golpe(c):
    q=[(float(a),float(b)) for a,b in np.array(spline([(6,-18),(12,34),(-6,40),(-15,54),(-14,70),(-3,82),(30,90)],6))[6:31]]; c.l(q,2.4,'lat',4); c.l([(x+2,y) for x,y in q[5:20]],1.2,'lat',5)
def maldicao(x,y):
    def f(c):
        for k in range(6): a=k*1.047; c.l([(x+7*math.cos(a),y+7*math.sin(a)),(x+9.4*math.cos(a),y+9.4*math.sin(a))],1,'bor',4)
    return f
# 0-1 guarda, 2-4 ataque, 5 dano, 6-7 preparando (ergue os autos), 8 soltando (arremessa)
LUTA=[dict(hf=(22,64),wa=-.4,hb=(43,62),st=.7,lean=-1),dict(hf=(22,64),wa=-.4,hb=(43,62),st=.7,lean=-1,bob=1),
 dict(hf=(42,47),wa=.7,hb=(52,56),lean=4,st=.3),dict(hf=(22,60),wa=-1.6,hb=(28,66),lean=-7,ext=1,st=1,sw=2.4,fx=golpe),dict(hf=(24,69),wa=-2.0,hb=(40,65),lean=-5,st=.8,sw=1),
 dict(hf=(30,68),wa=-.5,hb=(52,60),lean=6,st=-.5),
 dict(hf=(28,49),wa=2.9,hb=(50,62),lean=1,st=.5,livro=(26,41,-.15)),dict(hf=(28,47),wa=2.9,hb=(50,62),lean=1,st=.5,sw=1.4,livro=(26,39,-.15),fx=maldicao(26,39)),dict(hf=(19,56),wa=2.6,hb=(51,56),lean=-6,ext=1,st=1,sw=2,livro=(4,52,-.7))]
def anda(v,i,terra=False):
    st=[0,1,0,-1][i]; p=dict(st=st,bob=-1 if i==2 else 0,terra=terra)
    if v=='d' and not terra: p.update(hf=(20,60+st))
    if v=='s' and not terra: p.update(hf=(26+st*2,66),wa=-.42)
    return corpo(v,p)
def retrato(terra=False,k=2.3): return corpo('d',dict(size=(96,96),g=(48-40*k,48-37.4*k,k),hf=(14,84),hb=(66,90),wa=-9,terra=terra))
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('herois','retratos'): os.makedirs(f'{A}/{d}',exist_ok=True)
    sheet(anda).save(f'{A}/herois/mauricio.png'); sheet(lambda v,i:anda(v,i,True)).save(f'{A}/herois/mauricio_terra.png')
    retrato().save(f'{A}/retratos/mauricio.png'); retrato(True).save(f'{A}/retratos/mauricio_terra.png')
    b=Image.new('RGBA',(1152,96)); [b.paste(corpo('s',dict(LUTA[i],**G)),(i*128,0)) for i in range(9)]; b.save(f'{A}/herois/mauricio_batalha.png')
