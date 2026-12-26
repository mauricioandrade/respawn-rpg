"""Rael, o guerreiro da serra circular. Mesmas medidas e vistas de herois.py.
Uso: python3 tools/rael.py [pasta de saida, padrao assets/]"""
import sys
from herois import *
R.update({'skR':hexs('4a2420 82442f b26e48 d99a6b f0bd8e ffdfb8'),'baR':hexs('0b0809 171011 261a19 3a2925 523c34'),
 'pre':hexs('08080d 13131b 20202b 31313f 484859'),'ama':hexs('4a2708 8a5210 c98a16 f2bd2e ffe06a fff5b8'),
 'fer':hexs('14161f 282c3a 444a5e 6b7288 9aa2b6 ccd3e0'),'cou':hexs('24120c 44241a 6b3c28 935a3b b98055'),'bota':hexs('130c0a 2a1a13 442b1f 634130 85604a')})
sk='skR'
def serra(c,h,a,giro=0.):
    """disco dentado na ponta de um cabo curto, com motor amarelo e protetor"""
    t=rot(h,a); m=t(0,-15)
    c.l([t(0,5),t(0,-9)],3,'pre',3); c.l([t(-.8,4),t(-.8,-8)],.9,'pre',4)
    n=13; P=[]
    for k in range(n):
        u=giro+2*math.pi*k/n
        for d,q in((0,8.4),(.3,11.2),(.42,8.4)): P.append((m[0]+q*math.cos(u+d),m[1]+q*math.sin(u+d)))
    c.f(P,'st',.7,3,False); c.flat(c.ell(*m,6.4),'st',3); c.flat(c.ell(m[0]-.8,m[1]-.8,5),'st',4)
    for k in range(3): u=giro+k*2.1; c.l([(m[0]+2.6*math.cos(u),m[1]+2.6*math.sin(u)),(m[0]+5.4*math.cos(u),m[1]+5.4*math.sin(u))],1,'st',2)
    c.f([t(-4,-7),t(4,-7),t(4.4,-13),t(2.4,-18),t(-2.4,-18),t(-4.4,-13)],'ama',.5,3); c.l([t(-2.6,-9.4),t(2.6,-9.4)],1.1,'pre',2); c.e(*m,1.9,1.9,'fer',1.6)
def cabeca(c,v,o):
    """careca, oculos retangulares pretos, barba cheia e comprida, sorriso aberto"""
    c.T=(o[0],o[1],1); big=c.g[2]>1
    ponto=lambda x,y,r,l: c.px(x+o[0],y+o[1],r,l)
    if v=='u':
        for x in(30,50): c.e(x,39.8,1.8,2.7,sk)
        c.f([(31,44),(49,44),(48,53),(40,55),(32,53)],'baR',-.4)
        m=c.f([(30.4,40),(30,34),(31.6,29),(35.4,26),(40,25.2),(44.6,26),(48.4,29),(50,34),(49.6,40),(47.4,47),(40,49),(32.6,47)],sk,.5,10)
        c.l([(33.6,43.6),(40,44.8),(46.4,43.6)],.9,sk,1,m); c.l([(34.4,46.4),(40,47.4),(45.6,46.4)],.8,sk,1,m); c.l([(30.2,38),(32,38.4)],1,'pre',1); c.l([(48,38.4),(49.8,38)],1,'pre',1)
        c.T=(0,0,1); return
    S3=v=='s'
    F=[(30,33),(29.4,39),(30,45),(33,49),(38,50),(44,47),(48,41),(49.6,34.6),(47.8,29),(43,25.8),(37,25.6),(32.2,28.4)] if S3 else [(30.2,33),(29.8,39),(30.6,45),(35,49.6),(40,50.6),(45,49.6),(49.4,45),(50.2,39),(50,34),(48.4,29),(44.6,26),(40,25.2),(35.4,26),(31.6,29)]
    if not S3:
        for x in(29.6,50.4): c.e(x,39.8,1.9,2.8,sk,-.1)
    f=c.fill(c.poly(F),sk,9,bias=.6,dith=0)
    c.sh([(45,24),(51,30),(51,46),(44,48),(47,40),(47.4,32)],-1,f)
    c.flat(c.ell(35.4 if not S3 else 36,29.4,2.2,1.3,-.5)&f,sk,5)
    # barba: desce larga ate o peito
    B=[(46,38),(48.4,38.6),(48.6,45),(46.6,51.4),(41.4,56),(35,57),(30.4,53.6),(28.8,47.6),(29.8,43.6),(33.4,42),(39,42.2),(43.4,42)] if S3 else [(29.8,38),(31.6,38.6),(33,42.2),(36.4,42.8),(40,42),(43.6,42.8),(47,42.2),(48.4,38.6),(50.2,38),(50.8,45),(48.8,51.6),(44.4,56),(40,57.4),(35.6,56),(31.2,51.6),(29.2,45)]
    b=c.f(B,'baR',.5,8)
    for q in([(34,48),(35,53.6)],[(40,50),(40,56)],[(46,48),(45,53.6)]): c.fold([(x-(1.6 if S3 else 0),y) for x,y in q],1,b,1)
    # sorriso
    x0=35.4 if S3 else 40
    if big:
        c.flat(c.poly([(x0-4.6,45),(x0,45.6),(x0+4.6,45),(x0+3,48.4),(x0,49.4),(x0-3,48.4)]),'baR',0); c.flat(c.poly([(x0-3.9,45.5),(x0,46),(x0+3.9,45.5),(x0+3,47.4),(x0-3,47.4)],False),'lin',4); c.l([(x0-2.2,49.2),(x0+2.2,49.2)],.8,sk,2)
    else:
        for k in range(-2,3) if not S3 else range(-2,2): ponto(int(x0)+k,46,'lin',4)
        for k in range(-1,2) if not S3 else range(-1,1): ponto(int(x0)+k,47,sk,1)
    # olhos, sobrancelhas e oculos
    for s in(-1,1):
        x=(x0+s*(3.9 if S3 else 4.9)); w=3 if S3 and s<0 else 3.9
        if big:
            c.flat(c.ell(x,39.4,2.2,1.2),'lin',4); c.flat(c.ell(x,39.4,1.15,1.15),'lea',1); c.flat(c.ell(x-.4,39,.35,.35),'lin',4); c.l([(x-2.4,39),(x,38.1),(x+2.4,39)],.8,'baR',0); c.l([(x-2,41),(x,41.4),(x+2,41)],.5,sk,1)
            c.l([(x-s*2.8,35.4),(x+s*.4,34.6),(x+s*3.4,35.8)],1.2,'baR',2)
            c.l([(x-3.9,36.8),(x+3.9,36.8),(x+3.6,42.4),(x-3.6,42.4),(x-3.9,36.8)],.9,'pre',1); c.l([(x-3,38),(x-1.6,37.8)],.5,'lin',4)
        else:
            q=round(x-.5); l,rr=(q-2,q+3) if w>3.5 else (q-1,q+1)
            for k in range(l,rr+1): ponto(k,37,'pre',1); ponto(k,42,'pre',2)
            for y in range(38,42): ponto(l,y,'pre',1); ponto(rr,y,'pre',1)
            for k in range(l+1,rr):
                for y in range(38,42): ponto(k,y,sk,4)
            for y in(39,40):
                ponto(q,y,'baR',0)
                if w>3.5: ponto(q+1,y,'baR',0)
            if w>3.5: ponto(l+1,38,'lin',4)
    if big: c.l([(x0-1.2,38),(x0+1.2,38)],.9,'pre',1); c.l([(x0+.8,39.4),(x0+1.6,42)],.5,sk,2); c.l([(x0-1.8,42.6),(x0,43.2),(x0+1.8,42.6)],.7,sk,1)
    else: ponto(int(x0)-(1 if S3 else 0),38,'pre',1); ponto(int(x0),41,sk,2)
    if S3: c.l([(43.4,38),(47,38.4)],1,'pre',1); c.e(47.2,40.4,1.9,2.8,sk,.2); ponto(46,40,sk,1)
    c.T=(0,0,1)
def pernas(c,v,st,B,terra):
    pant,sho=('dn','bota') if terra else ('pre','bota')
    q=6 if terra else 11
    if v=='s':
        for i,(x,dx,l) in enumerate(((43,st*5,max(0,-st)*2),(38,-st*5,max(0,st)*2))):
            f=x+dx; b=-.8 if i==0 else .1; y=B-l; m=((x+f)/2-1,78); c.limb((x-.5,68),m,5.2,4.4,pant,b); c.limb(m,(f,y-5),4.2,3.6,pant,b); c.f([(f-3.6,y-q),(f+3.8,y-q),(f+3.8,y),(f-7,y),(f-6.8,y-2.8),(f-3,y-4.8)],sho,.5+b,3,False)
            if not terra: c.f([(f-4.2,y-13),(f+4,y-13),(f+3.6,y-8.6),(f-.4,y-7),(f-4,y-8.6)],'fer',.4+b,3)
    else:
        for s in(-1,1):
            l=2.4 if st*s>0 else 0; x=40+s*5.8; y=B-l; b=.1 if s<0 else -.4; c.limb((x-s*.5,68),(x,78),5.2,4.6,pant,b); c.limb((x,78),(x+s*.3,y-5),4.3,3.8,pant,b); c.f([(x-4,y-q),(x+4,y-q),(x+4.2,y-2),(x+s+4.2,y),(x+s-4.2,y),(x-4.2,y-2)],sho,.5+b,3,False)
            if not terra: c.f([(x-4.4,y-13),(x+4.4,y-13),(x+4,y-8.6),(x,y-7),(x-4,y-8.6)],'fer',.4+b,3)
def coracao(c,x,y,k):
    for s in(-1,1): c.flat(c.ell(x+s*k*.5,y-k*.2,k*.62,k*.6),'crm',3)
    c.flat(c.poly([(x-k*1.05,y),(x+k*1.05,y),(x,y+k*1.2)],False),'crm',3); c.px(x-k*.6,y-k*.4,'crm',4)
def corpo(v,p):
    c=S(*p.get('size',(80,96))); c.g=p.get('g',(0,0,1)); st=p.get('st',0); bob=p.get('bob',0); ln=p.get('lean',0); B=91; terra=p.get('terra',False); g=p.get('giro',0)
    Y=lambda y:y+bob*(1 if y<78 else 0); T=lambda q:[(x+ln*max(0,80-y)/40,Y(y)) for x,y in q]; H=(round(ln*.9),bob)
    if v=='s': hf=p.get('hf',(27+st*3,67)); hb=p.get('hb',(50-st*4,67)); sf,sb=(35.6,55.6),(47,55.6)
    else: hf=p.get('hf',(20.4,66-st*1.5)); hb=p.get('hb',(59.6,68+st*1.5)); sf,sb=(27.6,55.6),(52.4,55.6)
    hf=(hf[0],Y(hf[1])); hb=(hb[0],Y(hb[1])); sf=T([sf])[0]; sb=T([sb])[0]
    def braco(a,b,tras=False):
        bi=-.9 if tras else .2; el=((a[0]+b[0])/2+(3 if v=='s' or b[0]>40 else -3),(a[1]+b[1])/2+1.5)
        if p.get('ext') and not tras: el=lerp(a,b,.5)
        c.limb(a,el,4.6,3.9,sk,bi); c.limb(el,b,3.7,3.1,sk,bi); w=lerp(a,el,.75); c.limb(a,w,5.2,5,'pre',bi+.3)
        if terra: hand(c,b,sk,-.2 if tras else .6)
        else:
            u=lerp(el,b,.55); c.limb(u,b,3.7,3.3,'cou',bi+.4); c.l([(u[0]-2.6,u[1]-1),(u[0]+2.6,u[1]+1)],1.3,'ama',3 if not tras else 2); c.e(b[0],b[1],2.9,2.8,'cou',bi+1,2)
    if v=='s':
        braco(sb,hb,True)
    pernas(c,v,st,B,terra)
    # tronco largo, com barriga
    P=[(33,51),(47.6,51),(51.6,58),(52.4,66),(50,74),(34,75),(28.4,69),(29.6,59)] if v=='s' else [(29.6,51.4),(50.4,51.4),(53.4,59),(54.4,67),(51.4,74.6),(28.6,74.6),(25.6,67),(26.6,59)]
    t=c.f(T(P),'pre',.5,10)
    if terra:
        for q in([(33,64),(35,72)],[(47,64),(45.6,72)]): c.fold(T(q),-1,t,1.2)
        if v=='d': c.f(T([(43.6,59.4),(48.4,59),(48.8,64.4),(44,64.8)]),'lin',1.4,1,False,False); c.l(T([(45,63.6),(46.2,60.4),(47.4,63.4)]),.8,'pre',1)
        c.f(T([(33,73),(50,72.6),(50,75),(33.4,75.6)] if v=='s' else [(28.6,73),(51.4,73),(51.2,75.4),(28.8,75.4)]),'dn',.4,1,False)
        for a,b in(((sf,hf),) if v=='s' else ((sf,hf),(sb,hb))): braco(a,b)
    else:
        if v!='u':  # avental de couro de marceneiro
            q=c.f(T([(32.6,57.4),(43,57),(45,64),(45,79),(39,81.4),(30.4,79),(28.6,68),(30,61)] if v=='s' else [(32.8,57),(47.2,57),(50.4,64),(50.6,78),(45,81.6),(35,81.6),(29.4,78),(29.6,64)]),'cou',.5,8)
            c.l(T([(33,58.4),(43,58)] if v=='s' else [(33,58.2),(47,58.2)]),1.3,'ama',3)
            for l in(([(44,57),(47.4,51)],) if v=='s' else ([(33.6,58),(32,51)],[(46.4,58),(48,51)])): c.l(T(l),2.2,'cou',3)
            c.fold(T([(40,76),(40,81)] if v=='d' else [(37,75),(37,80)]),-1,q,1.2)
        else:
            c.l(T([(31,52),(48,71)]),2.4,'cou',3); c.l(T([(49,52),(32,71)]),2.4,'cou',3); c.e(40,Y(61.6),2.2,2.2,'ama',.8)
        c.l(T([(28.8,70.6),(51.4,70)] if v=='s' else [(26.6,70.4),(53.4,70.4)]),3.6,'bota',2)
        if v=='s': c.e(*T([(31.4,70.6)])[0],2.6,2.4,'ama',1); c.f(T([(43,71),(49,71),(49.4,78),(43,78)]),'bota',1.3,2)
        elif v=='d': c.e(40,Y(70.4),4.2,3.6,'ama',.8); coracao(c,40,Y(70),2)
        if v=='s': serra(c,hf,p.get('wa',-.8),g)
        for a,b in(((sf,hf),) if v=='s' else ((sf,hf),(sb,hb))): braco(a,b)
        # ombreiras de ferro com a borda dentada
        for x,s in(((41,-1),) if v=='s' else ((27.6,-1),(52.4,1))):
            o=c.f(T([(x-6.6,57),(x-6,51.4),(x-1,48.8),(x+4,49.8),(x+6.6,54),(x+6.4,58),(x+3.2,56.4),(x+1.4,59.4),(x-1.4,56.8),(x-3.4,59.4)]),'fer',.5 if s<0 else 0,5,False); c.l(T([(x-5.4,53.6),(x,51.4),(x+5.4,53.6)]),1.1,'ama',3,o)
    cabeca(c,v,H)
    if v=='d' and not terra: serra(c,hf,p.get('wa',.12),g); c.e(hf[0],hf[1],3,2.8,'cou',1.2,2)
    if p.get('fx'): p['fx'](c)
    c.T=(0,0,1); return c.out()
G=dict(size=(128,96),g=(24,0,1))
def corte(c):
    q=[(9,36),(-3,44),(-9,56),(-8,70),(1,80)]; q=[(float(a),float(b)) for a,b in np.array(spline([(2,-20)]+q+[(30,90)],6))[6:31]]; c.l(q,2.6,'crm',3); c.l([(x+2,y) for x,y in q[5:20]],1.2,'st',6)
    for x,y in((-14,44),(-17,56),(-12,68),(-15,76),(-3,82)): c.px(x,y,'fire',4); c.px(x+1,y-1,'fire',3)
def faisca(x,y):
    def f(c):
        for a,b in((-6,-3),(-3,-7),(3,-6),(6,-2),(-7,2),(5,4)): c.l([(x+a*.5,y+b*.5),(x+a,y+b)],1,'fire',4)
    return f
# 0-1 guarda, 2-4 ataque, 5 dano, 6-7 preparando, 8 soltando
LUTA=[dict(hf=(24,65),wa=-.75,hb=(42,66),st=.7,lean=-1),dict(hf=(24,65),wa=-.75,hb=(42,66),st=.7,lean=-1,bob=1,giro=.24),
 dict(hf=(45,47),wa=.5,hb=(54,58),lean=4,st=.3,giro=.1),dict(hf=(17,61),wa=-1.75,hb=(26,67),lean=-7,ext=1,st=1,giro=.3,fx=corte),dict(hf=(20,70),wa=-2.1,hb=(38,68),lean=-5,st=.8,giro=.2),
 dict(hf=(33,67),wa=-.2,hb=(55,62),lean=6,st=-.5),
 dict(hf=(25,56),wa=-.1,hb=(36,62),lean=1,st=.5),dict(hf=(25,54),wa=-.1,hb=(36,60),lean=1,st=.5,giro=.24,fx=faisca(23,37)),dict(hf=(17,58),wa=-1.45,hb=(54,58),lean=-5,ext=1,st=1,giro=.12)]
def anda(v,i,terra=False):
    st=[0,1,0,-1][i]; p=dict(st=st,bob=-1 if i==2 else 0,terra=terra,giro=i*.12)
    if v=='s' and not terra: p.update(hf=(26+st*2,68),wa=-.75)
    return corpo(v,p)
def retrato(terra=False,k=2.1): return corpo('d',dict(size=(96,96),g=(48-40*k,48-39*k,k),hf=(14,84),hb=(66,84),wa=-9,terra=terra))
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('herois','retratos'): os.makedirs(f'{A}/{d}',exist_ok=True)
    sheet(anda).save(f'{A}/herois/rael.png'); sheet(lambda v,i:anda(v,i,True)).save(f'{A}/herois/rael_terra.png')
    retrato().save(f'{A}/retratos/rael.png'); retrato(True).save(f'{A}/retratos/rael_terra.png')
    b=Image.new('RGBA',(1152,96)); [b.paste(corpo('s',dict(LUTA[i],**G)),(i*128,0)) for i in range(9)]; b.save(f'{A}/herois/rael_batalha.png')
