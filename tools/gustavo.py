"""Gustavo Grobau, o arqueiro ruim de mira. Mesmas medidas e vistas de herois.py.
Uso: python3 tools/gustavo.py [pasta de saida, padrao assets/]"""
import sys
from herois import *
R.update({'skG':hexs('5a2c22 924a32 c8774e e6a071 f8c797 ffe2bd'),'hrG':hexs('140c0a 26170f 3d2618 593a24 7a5436'),
 'vd':hexs('0f2418 1c3f26 2f6136 4c8a45 7db35c b9dc8a'),'cr':hexs('2a1410 4d2719 7a4326 a8663a d0935a f0c48c'),
 'pal':hexs('5c3a16 91652a c7974a e8c677 fbe8ac'),'lente':hexs('0a0a14 191a2c 2c3150 5668a0 a9c4ee')})
sk='skG'; hr='hrG'
def cabeca(c,v,o):
    c.T=(o[0],o[1],1); big=c.g[2]>1
    if v=='u':
        for x in(30.6,49.4): c.e(x,39.5,1.7,2.6,sk)
        c.f([(35,40),(45,40),(45,51),(35,51)],sk,-1)
        m=c.f([(30.8,40),(30,33),(31.5,27),(36,23),(44,23),(48.5,27),(50,33),(49.2,40),(46,44),(40,45),(34,44)],hr,.1,9)
        c.sh([(29,36),(51,36),(51,46),(29,46)],-1,m,False)
        for q in([(36,25),(35,33)],[(40.5,23),(40.5,34)],[(45,24),(46,33)]): c.fold(q,1,m,1.2)
        c.T=(0,0,1); return
    S3=v=='s'
    if S3: m=c.f([(34,26),(43,22.6),(48.6,27),(50,34),(48.6,41),(46,44),(43,39)],hr,-.6,7)
    else:
        for x in(30.4,49.6): c.e(x,39.8,1.7,2.6,sk,-.2)
    f=c.fill(c.poly(FS if S3 else FD),sk,7,bias=.6,dith=0,edge=False)
    c.sh([(43,30),(50,30),(50,44),(41,49),(37,48.6),(42,45),(44.5,40)] if S3 else [(46.6,30),(50,30),(50,44),(42,49),(38,48.6),(44,46),(47,41)],-1,f)
    if S3: c.e(46.6,39.8,1.8,2.7,sk,0)
    # barba cheia e aparada, com bigode
    b=c.poly([(30,42.4),(32,42.6),(34,42),(38,42.6),(41.6,42),(44,38.4),(45,35),(47.4,35),(47.6,41),(45,46),(41,49.6),(35.6,50.4),(31.4,47.6)] if S3 else [(30.9,35),(32.6,36),(33.4,41),(36,42.6),(40,42),(44,42.6),(46.6,41),(47.4,36),(49.1,35),(49.2,43),(46.4,47.6),(43,50.2),(40,50.8),(37,50.2),(33.6,47.6),(30.8,43)])
    c.fill(b,hr,6,bias=-.1,dith=0)
    x0=34.4 if S3 else 40
    # sorriso
    if big:
        c.flat(c.poly([(x0-4,44),(x0+4,44),(x0+2.8,46.6),(x0,47.3),(x0-2.8,46.6)]),'crm',1); c.flat(c.poly([(x0-3.7,44.2),(x0+3.7,44.2),(x0+2.6,45.8),(x0-2.6,45.8)],False),'lin',4)
        for i in(-2,-1,0,1,2): c.l([(x0+i*1.2,44.3),(x0+i*1.2,45.6)],.16,'lin',2)
        c.l([(x0-4.4,43.5),(x0,43.9),(x0+4.4,43.5)],.5,hr,0)
    else:
        a=int(x0-2); 
        for i in range(5 if not S3 else 4): c.px(a+i,45,'lin',4)
        for i in range(1,4 if not S3 else 3): c.px(a+i,46,'crm',1)
    # nariz
    if big: c.l([(38.7,42),(39.4,42.6),(40.6,42.6),(41.3,42)],.55,sk,1); c.flat(c.ell(39.7,41,.6,.7),sk,5)
    else: c.px(32 if S3 else 40,42,sk,2); c.px(33 if S3 else 39,41,sk,4)
    # cabelo curto jogado para tras: laterais baixas, volume em cima
    if S3:
        l=c.f([(42.4,30),(46,28),(49,31),(48.6,37.6),(45.4,38),(44.6,33.6)],hr,-1,4)
        P=[(30.6,31.6),(29.6,27.6),(31,23.8),(35.4,22),(41,21.4),(46.2,23.4),(48.6,27.6),(47.6,31),(44,30.4),(40,28.4),(35,29),(32.6,30)]
    else:
        for s in(-1,1): c.f([(40+s*x,y) for x,y in((8.2,29),(9.8,29),(9.9,36.4),(8.4,36),(7.8,32))],hr,-1,3)
        P=[(31,32),(30,27.6),(31.8,23.8),(35.6,21.8),(41,20.8),(46.4,21.8),(49.8,26),(49.2,32),(47.4,30),(43.4,28),(38.6,28.4),(35,29.8),(33,30.2)]
    m=c.f(P,hr,.05,8)
    for q in([(35,28.4),(35.4,22)],[(39.4,27.4),(40.6,20.6)],[(44,28),(45.4,22)]): c.fold([(x-(1 if S3 else 0),y) for x,y in q],-1,m,1.1)
    for q in([(37,27),(38,21)],[(42,27),(43.4,21)]): c.fold([(x-(1 if S3 else 0),y) for x,y in q],1,m,1.1)
    # oculos aviador
    L=[(33.4,39.0,2.6),(39.6,39.0,3.5)] if S3 else [(35.6,39.0,3.9),(44.4,39.0,3.9)]
    for i,(x,y,w) in enumerate(L):
        g=[(x-w,y-2.5),(x+w,y-2.5),(x+w,y+.4),(x+w*.35,y+3),(x-w*.55,y+2.8),(x-w,y+.6)] if (i==0) else [(x-w,y-2.5),(x+w,y-2.5),(x+w,y+.6),(x+w*.55,y+2.8),(x-w*.35,y+3),(x-w,y+.4)]
        if big:
            d=-1 if i==0 else 1; x=40+d*4.55; w=3.75; g=[(x-d*w*.8,y-2.2),(x+d*w*.2,y-2.6),(x+d*w,y-2),(x+d*w*1.02,y+.4),(x+d*w*.6,y+2.9),(x-d*w*.1,y+3),(x-d*w*.75,y+1)]
            c.flat(c.poly([(x+(a-x)*1.13,y+(b2-y)*1.15) for a,b2 in g]),'au',1); q=c.flat(c.poly(g),'lente',0)
            c.flat(c.poly([(x-w,y+.4),(x+w,y+.4),(x+w,y+4),(x-w,y+4)],False)&q,'lente',1); c.flat(c.poly([(x-w*.75,y-2),(x-w*.1,y-2),(x-w*.62,y+1.6),(x-w*.95,y+.8)],False)&q,'lente',3)
            c.l([(x+w*.25,y-1.6),(x-w*.1,y+1)],.5,'lente',4,q)
        else:
            q=c.flat(c.poly(g),'lente',0); c.shift(c.poly([(x-w,y),(x+w,y),(x+w,y+4),(x-w,y+4)],False)&q,1); c.px(x-w*.5,y-1,'lente',4); c.px(x-w*.5-1,y,'lente',3); 
            for k in range(int(round(2*w))+1): c.px(x-w+k,y-3,'au',3)
    c.l([(36.2,37.4),(37.2,37.2)] if S3 else [(39.2,37.6),(40.8,37.6)],.7 if big else 1,'au',3)
    if S3: c.l([(43,37),(46.4,37.8)],1,'au',2)
    if big:
        c.l([(36.6,36.3),(43.4,36.3)],.5,'au',2)
        for s in(-1,1): c.l([(40+s*2.6,35.5),(40+s*5,34.4),(40+s*8,35)],1.1,hr,0)
    c.T=(0,0,1)
def arco(c,h,a,puxa=0,flecha=True,cor='cr'):
    """arco na mao h; puxa = quanto a corda recua (para a direita)"""
    t=rot(h,a); pts=[t(-3.4+9.4*abs(u)**1.8,u*(21-puxa*.18)) for u in np.linspace(-1,1,17)]
    n=t(6+puxa,0); c.l([pts[0],n,pts[-1]],.8,'lin',3); c.l(pts,2.8,cor,2); c.l([(x-.4,y-.4) for x,y in pts[3:-3]],1,cor,4)
    for i in(0,1,-1,-2): c.e(*pts[i],1.5,1.5,'au',.6,2)
    c.l([t(-3.4,-3),t(-3.4,3)],3,'crm',2)
    if flecha:
        c.l([t(-15,0),n],1.2,'pal',2); c.f([t(-19,0),t(-14,-2.2),t(-14,2.2)],'st',1.4,2,False); q=t(3+puxa,0); c.l([t(2.4+puxa,-1.6),t(5+puxa,-1.2)],1,'crm',3); c.l([t(2.4+puxa,1.6),t(5+puxa,1.2)],1,'crm',3)
def aljava(c,x,y,a=.35):
    t=rot((x,y),a)
    for d,k in((-2,0),(0.4,-1.8),(2.6,.4)): c.l([t(d,-7),t(d,-13+k)],1,'pal',2); c.f([t(d-1.5,-15+k),t(d+1.5,-15+k),t(d+1.2,-11+k),t(d-1.2,-11+k)],'crm' if d!=0.4 else 'lin',.6,2,False)
    c.f([t(-4,-8),t(4,-8),t(3.4,10),t(-3.4,10)],'cr',-.2,4,False); c.l([t(-4,-7),t(4,-7)],1.7,'au',3); c.l([t(-3.4,5),t(3.4,5)],1.2,'au',2)
def corpo(v,p):
    c=S(*p.get('size',(80,96))); c.g=p.get('g',(0,0,1)); st=p.get('st',0); bob=p.get('bob',0); ln=p.get('lean',0); sw=p.get('sw',st); B=91; big=c.g[2]>1
    Y=lambda y:y+bob*(1 if y<78 else 0); T=lambda q:[(x+ln*max(0,78-y)/40,Y(y)) for x,y in q]; H=(round(ln*.9),bob)
    if v=='s': hf=p.get('hf',(29+st*3,66)); hb=p.get('hb',(47-st*4,65)); sf,sb=(36,54),(45,54)
    else: hf=p.get('hf',(26,66-st*1.5)); hb=p.get('hb',(54,66+st*1.5)); sf,sb=(31.5,54),(48.5,54)
    hf=(hf[0],Y(hf[1])); hb=(hb[0],Y(hb[1])); sf=T([sf])[0]; sb=T([sb])[0]
    def braco(a,b,tras=False,cot=None):
        bi=-.9 if tras else .1; el=cot or ((a[0]+b[0])/2+(3 if v=='s' or b[0]>40 else -3),(a[1]+b[1])/2+1.5)
        if p.get('ext') and not tras: el=lerp(a,b,.5)
        c.limb(a,el,3.8,3.4,'lin',bi-.4); w=lerp(el,b,.75); c.limb(lerp(el,b,.15),w,3.2,2.7,'cr',bi+.4); c.l([(w[0]-1.6,w[1]-1.4),(w[0]+1.6,w[1]+1.4)],1.2,'au',2 if tras else 3); hand(c,b,sk,-.2 if tras else .6)
    aim=p.get('mira')
    # ---- atras ----
    if v!='u':
        K=[(41,51),(49,52),(54+sw,66),(57+sw*2,82),(50+sw,83),(43,80)] if v=='s' else [(30,51),(50,51),(54.6+sw,68),(56.6+sw,82),(48,80),(40,83),(32,80),(23.4+sw,82),(25.4+sw,68)]
        q=c.f(T(K),'vd',-1,6); c.fold(T([(48,60),(51+sw,80)]),-1,q)
        aljava(c,*T([(50,50) if v=='s' else (52,50)])[0],.45)
    if v=='s' and not aim: braco(sb,hb,True)
    boots(c,'gustavo',v,st,B)
    # ---- tronco: camisa clara aberta, colete de couro ----
    if v=='s':
        t=c.f(T([(33,51),(46.6,51),(47,60),(46.6,69),(34,69),(32.6,60)]),'lin',-.2,7)
        q=c.f(T([(38.4,51),(47,51),(48,60),(48,74+sw*.4),(38.6,75),(37.6,62)]),'cr',.2,6); c.fold(T([(44,58),(44,73)]),-1,q); c.l(T([(38.4,52),(37.8,62),(38.6,74.6)]),1.1,'au',3)
        c.f(T([(33,51),(35,51),(34,62),(34,74),(31,73),(32,60)]),'cr',.5,3)
        c.flat(c.poly(T([(33.6,50),(38.6,50),(35.4,57.4)])),sk,3); c.l(T([(33.4,52),(35.4,56.4),(38.6,52)]),.9,'st',5)
        c.l(T([(33,68.4),(47.6,68.4)]),2.8,'lea',2); c.e(36.4,Y(68.4),2.4,2,'au',1)
        c.l(T([(46.6,52),(36,66)]),1.6,'lea',3)
    elif v=='d':
        t=c.f(T([(32,51),(48,51),(48,60),(47.4,69),(32.6,69),(32,60)]),'lin',0,8)
        for s in(-1,1):
            M=lambda q:T([(40+s*x,y) for x,y in q]); q=c.f(M([(3.6,51),(8.4,51),(8.8,60),(8.6+sw*s*.3,75),(2.6,76),(3.4,62)]),'cr',.4 if s<0 else -.1,5); c.l(M([(3.6,52),(3.3,62),(2.6,75.6)]),1.1,'au',3); c.fold(M([(6.4,58),(6.2,73)]),-1,q)
        c.flat(c.poly(T([(36.6,50),(43.4,50),(40,59)])),sk,3); c.shift(c.poly(T([(40,50),(43.4,50),(40,59)])),-1,c.a)
        c.l(T([(36.2,50),(37.4,53),(40,55),(42.6,53),(43.8,50)]),1 if not big else .8,'st',5)
        c.l(T([(32,68.4),(48,68.4)]),3,'lea',2); c.e(40,Y(68.4),3.2,2.4,'au',1); c.flat(c.ell(40,Y(68.4),1.4,.9),'crm',3)
        c.l(T([(47.4,52.6),(41.4,60),(34,67)]),1.7,'lea',3)
    if v=='u':
        q=c.f(T([(31,50),(49,50),(52+sw,66),(56+sw,82),(48+sw,80.6),(40+sw,83.6),(32+sw,80.6),(24+sw,82),(28+sw,66)]),'vd',.3,10)
        for a,k in(([(35,58),(31+sw,80)],-1),([(40,56),(40+sw,83)],-1),([(45,58),(49+sw,80)],-1),([(37.6,58),(35+sw,81)],1)): c.fold(T(a),k,q,1.4)
    # ---- ombros: capuz verde abaixado ----
    if v=='s':
        if not aim: arco(c,hf,p.get('wa',0),0,p.get('fl',0)); braco(sf,hf)
        else:
            arco(c,hf,p.get('wa',0),p.get('puxa',0),p.get('fl',1)); braco(sf,hf); 
        q=c.f(T([(33,49),(46,48.6),(52,53),(50,59.6),(43,57.6),(38,55),(33,57.6),(30,55)]),'vd',.6,5); c.l(T([(30.4,55),(33,57.2),(38,54.8),(43,57.2),(50,59.2)]),1,'au',3,q)
        c.flat(c.poly(T([(33,50),(38.4,50),(35.2,55)])),sk,3); c.l(T([(33,51.4),(35.2,55),(38.4,51.2)]),.9,'st',5)
        if aim: braco(sb,hb,False,p.get('cot'))
    else:
        for a,b in((sf,hf),(sb,hb)): braco(a,b)
        if v=='d':
            for s in(-1,1):
                q=c.f(T([(40+s*x,y) for x,y in((3.4,49),(9,48),(15,54.6),(11.6,60.4),(6.6,57),(3,53))]),'vd',.8 if s<0 else .1,6); c.l(T([(40+s*x,y) for x,y in((15,55),(11.6,60),(6.6,56.8),(3.2,53))]),1.1,'au',3,q)
        else:
            c.f(T([(30,48),(36,46),(44,46),(50,48),(55,55),(47,60),(40,62.4),(33,60),(25,55)]),'vd',.8,7); c.f(T([(34,48),(46,48),(45,56),(40,59.4),(35,56)]),'vd',-.8,4); aljava(c,*T([(46,60)])[0],.5); c.l(T([(33,50),(47,66)]),1.4,'lea',3)
    cabeca(c,v,H)
    if v=='d': arco(c,hf,p.get('wa',0),0,0); hand(c,hf,sk)
    if p.get('fx'): p['fx'](c)
    c.T=(0,0,1); return c.out()
def boots(c,who,v,st,B):
    if v=='s':
        for i,(x,dx,l) in enumerate(((42,st*5,max(0,-st)*2),(38,-st*5,max(0,st)*2))):
            f=x+dx; b=-.8 if i==0 else 0; y=B-l; m=((x+f)/2-1,77); c.limb((x-.5,66),m,3.7,3.2,'dn',b); c.limb(m,(f,y-5),3.1,2.8,'dn',b); c.f([(f-3,y-12),(f+3.2,y-12),(f+3.2,y),(f-6.4,y),(f-6.2,y-2.4),(f-2.6,y-4.6)],'cr',.3+b,3,False); c.l([(f-3,y-11.4),(f+3.2,y-11.4)],1.6,'au',2)
    else:
        for s in(-1,1):
            l=2.4 if st*s>0 else 0; x=40+s*4.6; y=B-l; b=0 if s<0 else -.4; c.limb((x-s*.5,66),(x,77),3.8,3.3,'dn',b); c.limb((x,77),(x+s*.3,y-5),3.2,3,'dn',b); c.f([(x-3.4,y-12),(x+3.4,y-12),(x+3.6,y-2),(x+s+3.6,y),(x+s-3.6,y),(x-3.6,y-2)],'cr',.3+b,3,False); c.l([(x-3.4,y-11.4),(x+3.4,y-11.4)],1.6,'au',2)
G=dict(size=(128,96),g=(24,0,1))
def clarao(c):
    for x,y in((1,50),(5,44),(5,56)): c.px(x,y,'au',4)
    c.l([(-3,50),(5,50)],1,'au',5); c.l([(1,46),(1,54)],1,'au',5)
# 0-1 guarda, 2-4 ataque, 5 dano, 6-7 mirando com calma, 8 soltando
LUTA=[dict(hf=(26,63),hb=(46,63),st=.5),dict(hf=(26,63),hb=(46,63),st=.5,bob=1),
 dict(hf=(20,53),hb=(41,51),mira=1,puxa=12,ext=1,lean=2,st=.8,cot=(53,52)),dict(hf=(19,54),hb=(48,50),mira=1,puxa=0,fl=0,ext=1,lean=-2,st=.8,cot=(54,55)),
 dict(hf=(23,60),hb=(46,58),mira=1,fl=0,st=.6,lean=-1,cot=(51,60)),dict(hf=(34,64),hb=(50,58),wa=.4,lean=6,st=-.5),
 dict(hf=(20,51),hb=(41,49),mira=1,puxa=12,ext=1,lean=3,st=1,cot=(53,50)),dict(hf=(20,50),hb=(42,48),mira=1,puxa=13,ext=1,lean=3,st=1,sw=1.6,cot=(54,49),fx=clarao),
 dict(hf=(18,54),hb=(51,48),mira=1,puxa=0,fl=0,ext=1,lean=-4,st=1,sw=2,cot=(55,54))]
def anda(v,i):
    st=[0,1,0,-1][i]; p=dict(st=st,bob=-1 if i==2 else 0)
    if v=='s': p.update(hf=(26+st,64))
    if v=='d': p.update(hf=(22,64+st))
    return corpo(v,p)
def corpo_terra(v,p):
    """camisa xadrez verde aberta por cima da camiseta branca, calca jeans e tenis"""
    c=S(*p.get('size',(80,96))); c.g=p.get('g',(0,0,1)); st=p.get('st',0); bob=p.get('bob',0); B=91; Y=lambda y:y+bob*(1 if y<78 else 0); T=lambda q:[(x,Y(y)) for x,y in q]
    if v=='s': hf,hb,sf,sb=(29+st*3,66),(47-st*4,65),(36,54),(45,54)
    else: hf,hb,sf,sb=(25.4,66-st*1.5),(54.6,66+st*1.5),(31.5,54),(48.5,54)
    hf,hb,sf,sb=T([hf,hb,sf,sb])
    def braco(a,b,tras=False):
        bi=-.9 if tras else .1; el=((a[0]+b[0])/2+(3 if v=='s' or b[0]>40 else -3),(a[1]+b[1])/2+1.5); c.limb(el,b,2.6,2.2,sk,bi); w=lerp(el,b,.45); c.limb(a,el,3.9,3.6,'vd',bi); c.limb(el,w,3.5,3.4,'vd',bi+.3)
        c.l([(w[0]-3,w[1]),(w[0]+3,w[1]+.4)],1.6,'vd',4 if not tras else 3); m=lerp(a,el,.55); c.l([(m[0]-3.2,m[1]),(m[0]+3.2,m[1])],.8,'vd',1); hand(c,b,sk,-.2 if tras else .6)
    if v=='s': braco(sb,hb,True)
    for i,s in enumerate((1,-1)):
        b=(-.8 if i==0 else 0) if v=='s' else (0 if s<0 else -.4)
        if v=='s': x=42 if i==0 else 38; f=x+(st*5 if i==0 else -st*5); y=B-(max(0,-st) if i==0 else max(0,st))*2; m=((x+f)/2-1,77); pe=[(f-3,y-5),(f+3.2,y-5),(f+3.2,y),(f-6.4,y),(f-6.2,y-2.4)]
        else: x=40+s*4.6; f=x+s*.3; y=B-(2.4 if st*s>0 else 0); m=(x,77); pe=[(x-3.3,y-5),(x+3.3,y-5),(x+3.5,y-2),(x+s+3.5,y),(x+s-3.5,y),(x-3.5,y-2)]
        c.limb((x-.4,66),m,4,3.4,'dn',b); c.limb(m,(f,y-5),3.3,3.1,'dn',b); c.f(pe,'lin',.2+b,3,False); c.l([(pe[-1][0],y-.4),(pe[2][0],y-.4)],1.2,'st',2)
    if v=='s':
        c.f(T([(33,51),(46.6,51),(47,60),(46.6,71),(34,71),(32.6,60)]),'lin',.2,7); q=c.f(T([(38,51),(47,51),(48,60),(48,73.6),(38.4,74.4),(37.2,62)]),'vd',.3,7); x=(38.6,47.6)
        for y in(57,63,69): c.l(T([(x[0],y),(x[1],y)]),1,'vd',1,q)
        for a in(41,45): c.l(T([(a,52),(a,74)]),.8,'vd',4,q)
        c.f(T([(35,49.6),(46.6,49),(47,53.4),(39,55.4)]),'vd',.9,2); c.flat(c.poly(T([(33.4,50),(37.6,50),(34.8,54.6)])),sk,3); c.l(T([(33.2,52),(35.2,56),(38,52)]),.9,'st',5); braco(sf,hf)
    else:
        if v=='d': c.f(T([(32,51),(48,51),(48,71),(32,71)]),'lin',.3,8)
        for s in((-1,1) if v=='d' else (0,)):
            P=[(40+s*x,y) for x,y in((3.4,51),(8.6,51),(9,60),(9,74),(3.4,74.6),(3.8,62))] if s else [(31,51),(49,51),(49.4,60),(49,74.4),(31,74.4),(30.6,60)]
            q=c.f(T(P),'vd',(.5 if s<0 else 0) if s else .2,6); a,b=min(x for x,_ in P),max(x for x,_ in P)
            for y in(56,62,68): c.l(T([(a,y),(b,y)]),1,'vd',1,q)
            for x in((40+s*6.2,) if s else (35,40,45)): c.l(T([(x,52),(x,74)]),.8,'vd',4,q)
        if v=='d':
            c.flat(c.poly(T([(36.8,50),(43.2,50),(40,56)])),sk,3); c.l(T([(36.2,50),(37.4,54),(40,56.4),(42.6,54),(43.8,50)]),1,'st',5)
            for s in(-1,1): c.f(T([(40+s*x,y) for x,y in((3,49),(8.6,49.6),(8,55),(4.6,56.6))]),'vd',.9,2,False)
        else: c.f(T([(32,49),(48,49),(47.4,53.6),(40,55),(32.6,53.6)]),'vd',.9,3)
        for a,b in((sf,hf),(sb,hb)): braco(a,b)
    cabeca(c,v,(0,bob)); c.T=(0,0,1); return c.out()
def terra(v,i): return corpo_terra(v,dict(st=[0,1,0,-1][i],bob=-1 if i==2 else 0))
def retrato_terra(k=2.35): return corpo_terra('d',dict(size=(96,96),g=(48-40*k,48-37.5*k,k)))
def retrato(k=2.35): return corpo('d',dict(size=(96,96),g=(48-40*k,48-37.5*k,k),hf=(12,78),hb=(60,80)))
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    sheet(anda).save(f'{A}/herois/gustavo.png'); retrato().save(f'{A}/retratos/gustavo.png'); sheet(terra).save(f'{A}/herois/gustavo_terra.png'); retrato_terra().save(f'{A}/retratos/gustavo_terra.png')
    b=Image.new('RGBA',(1152,96)); [b.paste(corpo('s',dict(LUTA[i],**G)),(i*128,0)) for i in range(9)]; b.save(f'{A}/herois/gustavo_batalha.png')
