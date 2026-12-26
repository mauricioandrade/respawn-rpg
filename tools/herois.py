"""Herois em 80x96 (pe em y=91, centro x=40). Vistas: d frente, s 3/4 esquerda, u costas."""
from pixelkit import *
import os, math
R.update({
 'skB':hexs('6b3440 a85a4a d98a63 f4b688 ffdcb4 fff0d6'),'skD':hexs('5e2f35 995041 cc7f58 eaa87b fccf9f ffe6c4'),'skA':hexs('48222b 7a3f34 a9623f cb8653 e6ab76 f7cb9b'),
 'hr':hexs('0e0b16 1a1524 2a2236 40365a 62568a'),'hrD':hexs('100b10 1f161b 33252b 4b3839 6b5350'),
 'vio':hexs('1d1238 33205f 4f3391 7350c2 9f7ee6 cdb8ff'),'ind':hexs('100f2a 1b1c47 2b2f6b 414a95 6472c0'),
 'au':hexs('55261a 96501f d08a2b f5c04a ffe58a fffbd6'),'crm':hexs('3f0f24 751a33 b02c3c dc4e46 f98864'),
 'st':hexs('171c33 2f3a5c 53648c 8297bd b7c9e4 e6f1fc ffffff'),'cob':hexs('0c1640 16296e 2347a6 3a70d6 6ba4f2 aad4ff'),
 'coal':hexs('0c0d18 181a2b 282c44 3d4464 5a6488 8490b0'),'tq':hexs('073038 0c5a62 159488 38d3b4 8cf5d6 e4fff5'),
 'lin':hexs('5b5a80 8f92b6 c1c6dd e8ebf6 ffffff'),'lea':hexs('24121a 45232a 713e36 a0644a cb9268'),'dn':hexs('10152c 1d2749 2f406f 4a6296 7290bf'),
})
def lerp(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
class S(Cv):
    g=(0,0,1)   # deslocamento e escala globais (retratos e quadros largos)
    def _t(s,p): gx,gy,k=s.g; return [(x*k+gx,y*k+gy) for x,y in Cv._t(s,p)]
    def stroke(s,p,w=1.0): return Cv.stroke(s,p,w*s.g[2])
    def fill(s,m,r,bulge=6,**k): return Cv.fill(s,m,r,bulge*s.g[2],**k)
    def px(s,x,y,r,l):
        gx,gy,k=s.g
        if k==1: return Cv.px(s,x+gx,y+gy,r,l)
        if getattr(s,'face',0): return
        T=s.T; s.T=(0,0,1); s.flat(s.ell(x+.5,y+.5,.62),r,l); s.T=T
    def f(s,p,r,b=0,bul=4,sm=True,edge=True): return s.fill(s.poly(p,sm),r,bul,bias=b,dith=0,edge=edge)
    def e(s,x,y,rx,ry,r,b=0,bul=4,rot=0): return s.fill(s.ell(x,y,rx,ry,rot),r,bul,bias=b,dith=0)
    def l(s,p,w,r,v,clip=None):
        m=s.stroke(p,w); 
        if clip is not None: m=m&clip
        return s.flat(m,r,v)
    def sh(s,p,k,clip,sm=True): s.shift(s.poly(p,sm),k,clip)
    def fold(s,p,k,clip,w=1.1): s.shift(s.stroke(p,w),k,clip)
    def limb(s,a,b,wa,wb,r,bias=0):
        d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/d,(b[0]-a[0])/d
        m=s.poly([(a[0]+nx*wa,a[1]+ny*wa),(b[0]+nx*wb,b[1]+ny*wb),(b[0]-nx*wb,b[1]-ny*wb),(a[0]-nx*wa,a[1]-ny*wa)],False)|s.ell(*a,wa)|s.ell(*b,wb)
        return s.fill(m,r,min(wa,wb)*1.2,bias=bias,dith=0)
    def out(s):
        """contorno colorido: tom mais escuro do vizinho"""
        o=np.asarray(s.render(False)).copy(); a=o[...,3]>0; base=o.copy()
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
            for y,x in zip(*np.where(a)):
                Y,X=y+dy,x+dx
                if 0<=Y<s.h and 0<=X<s.w and not a[Y,X]:
                    r=s.ramp[y,x]
                    if r=='glow': continue
                    c=np.array(R[r][0])*.62; 
                    if o[Y,X,3]==0 or c.sum()<o[Y,X,:3].sum(): o[Y,X]=(*c.astype(np.uint8),255)
        return Image.fromarray(o)
R['glow']=hexs('38d3b4 8cf5d6 e4fff5 f98a24 ffc845 fff3a6')
SKN={'binga':'skB','dodo':'skD','daniel':'skA'}

# ---------------- cabeca ----------------
FD=[(31,33),(30.8,39),(32.4,43.5),(36.5,47),(40,48.2),(43.5,47),(47.6,43.5),(49.2,39),(49,33),(45,27),(35,27)]
FS=[(30.2,33),(29.6,38),(30,42),(32.5,46.2),(36,48),(41,46.8),(45.5,43),(47.5,38),(47,31),(42,27),(33,27)]
def eyes(c,who,v,y,blink=False):
    sk=SKN[who]; ir={'binga':('lea',2),'dodo':('lea',2),'daniel':('tq',2)}[who]
    k={'k':('hr',0),'p':('hr',1),'i':ir,'w':('lin',4),'l':('lin',3),'s':(sk,2)}
    L=['kkk','wpk','wip','.ii'] ; Rr=['kkk','kpw','piw','ii.']
    if who=='daniel': L=['kkk','kkk','wip','.i.']; Rr=['kkk','kkk','piw','.i.']
    L=[r for r in L]; 
    if v=='d': c.stamp(34,y,(['kkk','wpp','wpi','.ii'] if who!='daniel' else ['kkk','kkk','wpi','.ii']),k); c.stamp(44,y,(['kkk','ppw','ipw','ii.'] if who!='daniel' else ['kkk','kkk','ipw','ii.']),k)
    else: c.stamp(31,y,['kk','pw','pw','i.'] if who!='daniel' else ['kk','kk','pw','i.'],k); c.stamp(37,y,['kkk','ppw','ipw','ii.'] if who!='daniel' else ['kkk','kkk','ipw','ii.'],k)
def head(c,who,v,o=(0,0)):
    c.T=(o[0],o[1],1); sk=SKN[who]; ox,oy=o; hr='hrD' if who=='dodo' else 'hr'
    dx,dy=int(round(ox)),int(round(oy))
    st=c.stamp; px=c.px
    c.face=1
    c.px=lambda x,y,r,l:px(x+dx,y+dy,r,l)
    if v=='u':
        for x in(30.4,49.6): c.e(x,39.5,1.7,2.6,sk)
        c.f([(35,40),(45,40),(45,51),(35,51)],sk,-1.2)
        if who=='dodo': c.f([(30.5,40),(49.5,40),(48,48),(43,50),(37,50),(32,48)],'hrD',-.6)
        P={'binga':[(30,42),(28.5,34),(31,26),(40,23),(49,26),(51.5,34),(50,42),(48,46),(46,44.5),(43.5,48),(41,45.5),(38,48.5),(36,45),(32.5,46.5)],
           'dodo':[(30.5,41),(29.5,33),(31,26),(34,21),(40,19),(46,20.6),(49,26),(50.4,33),(49.5,41),(46,44.5),(40,45.5),(34,44.5)],
           'daniel':[(30.5,41),(29,33),(31,26),(36,22),(44,22),(49,26),(51,33),(49.5,41),(46,44.5),(40,45),(34,44.5)]}[who]
        m=c.f(P,hr,0,9)
        for q in([(36,27),(34,36),(35,43)],[(41,26),(41,38)],[(45,28),(47,36),(45,43)]): c.fold(q,-1,m)
        c.fold([(33,30),(38,27.5),(43,28)],1,m,1.4)
        if who=='daniel': curl(c,m,30,23,50,43)
    else:
        S3=v=='s'
        # cabelo de tras
        if S3: m=c.f([(33,26),(42,22),(50,27),(52.5,35),(50.5,43),(47,46.5),(44,44),(42,34)] if who=='binga' else [(34,26),(43,23),(48.6,27),(50,35),(48.4,42),(46,45),(43,40)],hr,-.4,7)
        else: 
            if who=='binga': c.f([(29,30),(28.6,38),(30,45),(33,43),(33,30)],hr,-.3); c.f([(51,30),(51.4,38),(50,45),(47,43),(47,30)],hr,-.9)
            for x in(30.2,49.8): c.e(x,39.8,1.7,2.6,sk,-.3)
        f=c.fill(c.poly(FS if S3 else FD),sk,7,bias=.75 if who=='binga' else .55,dith=0,edge=False)
        c.sh([(43,30),(50,30),(50,44),(41,49),(37,48.6),(42,45),(44.5,40)] if S3 else [(46.6,30),(50,30),(50,44),(42,49),(38,48.6),(44,46),(47,41)],-1,f)
        if S3: c.e(46.6,39.8,1.8,2.7,sk,0); c.px(46,40,sk,1)
        # bochecha e nariz
        if S3: px_n=[(33,42)]; mouth=(33,45)
        else: px_n=[(40,42)]; mouth=(39,45)
        for x,y in px_n: c.px(x,y,sk,2); c.px(x-1 if S3 else x+1,y,sk,2)
        if who!='daniel' :
            for x in((42,41) if S3 else (33,46)): c.px(x,43,'skB' if who=='binga' else 'skD',2) if False else None
        # barba
        if who=='dodo':
            b=c.poly([(30,42),(32,43),(34,42.2),(37,43),(41,42),(44,38.5),(46,37),(48,40),(47,46),(42,51.5),(36,52.5),(31.5,49)] if S3 else [(30.8,38),(32.4,40.5),(34.5,43),(38,42.4),(40,43),(42,42.4),(45.5,43),(47.6,40.5),(49.2,38),(49,45),(46,50),(40,53),(34,50),(31,45)])
            c.fill(b,'hrD',6,bias=-.5,dith=0)
            for q in([(35,47),(36,51)],[(40,48),(40,52)],[(44,46),(43,50)]): c.fold(q,-1,b)
            x,y=mouth; x=x-1 if S3 else 38
            for i in range(4): c.px(x+i,45,'lin',4 if i in(1,2) else 3)
            for i in range(4): c.px(x+i,46,'crm',1)
        elif who=='daniel':
            b=c.poly([(30,43.6),(33,43),(38,43.6),(39,45),(37,47),(41,46),(45,41),(46,37.5),(47.6,39),(46,44),(42,48.6),(36,49.6),(32,47.6)] if S3 else [(30.8,38.5),(32.6,43),(35,45.6),(36,43.6),(40,42.9),(44,43.6),(45,45.6),(47.4,43),(49.2,38.5),(49,43.4),(45,48.4),(40,49.8),(35,48.4),(31,43.4)])
            c.fill(b,'hr',4,bias=0,dith=0)
            x=32 if S3 else 38
            for i in range(4): c.px(x+i,45,sk,3 if i in(1,2) else 2); 
            for i in(1,2): c.px(x+i,46,sk,1)
        else:
            x=32 if S3 else 39
            for i in range(3): c.px(x+i,45,sk,0 if i==1 else 1)
        eyes(c,who,v,38)
        # sobrancelhas
        if S3: br=[(30,36,2),(36,36,4)]
        else: br=[(33,36,4),(44,36,4)]
        for i,(x,y,n) in enumerate(br):
            for j in range(n):
                inner=(j==n-1) if i==0 else (j==0)
                yy=y+(1 if inner and who=='daniel' else 0)
                c.px(x+j,yy,hr,0)
                if who=='dodo': c.px(x+j,yy-1,hr,1)
        # cabelo da frente
        if who=='binga':
            P=[(29.5,37),(28.5,30),(32,24.5),(40,22.5),(47,25),(49,32),(47.6,39),(45.5,33.5),(43,37.5),(40.5,33),(37.5,38),(35.5,33.5),(32.8,37.6),(31.4,34)] if S3 else [(30,41),(28.6,33),(31,26),(40,22.5),(49,26),(51.4,33),(50,41),(48,35.5),(46,37.6),(43.6,33.6),(41,37.8),(38.2,33.6),(35.4,37.6),(33.4,34.6),(31.8,38)]
            m=c.f(P,hr,.1,8); 
            for q in([(37,27),(35.5,33)],[(43,27),(43.5,33)],[(40,26),(40.6,34)]): c.fold(q,-1,m)
            c.fold([(32,30),(36,28.6),(41,28.8)],1,m,1.3)
        elif who=='dodo':
            P=[(30,35),(28.8,28),(28.4,23.6),(32,20.6),(35,17.6),(40,19),(44.6,18.6),(48,22.6),(49.2,30),(48.4,38),(46.5,38),(46,32),(42.5,29.5),(36,30),(32,31)] if S3 else [(30.8,39),(29.8,31),(30.4,25),(33,20.8),(37,19.6),(39.4,16.4),(43,19),(46.8,20),(49.6,25),(50.2,31),(49.2,39),(48,33),(45,29.6),(40,28.8),(35,29.6),(32,33)]
            m=c.f(P,hr,.2,8)
            for q in([(36,18),(34,24),(35,29)],[(41,17),(40,23),(41,28)],[(46,19),(46,25),(46,30)]): c.fold(q,-1,m,1.2)
            for q in([(38,18),(37,24)],[(43.5,18.5),(43,24)],[(33,22),(32,27)]): c.fold(q,1,m,1.2)
        else:
            P=[(31,33),(29.6,28),(33,23.5),(39,21.5),(46,23),(50,28),(51,35),(48.6,40),(46.6,38),(46,32.5),(42,29.4),(36,28.8)] if S3 else [(30.6,39),(29,32),(31,26),(36,22.4),(44,22.4),(49,26),(51,32),(49.4,39),(48,33),(45.5,29.6),(40,28.4),(34.5,29.6),(32,33)]
            m=c.poly(P)
            for x,y in((31,28),(34,24.5),(38.5,22.5),(43,22.5),(47,25),(50,29.5)): m|=c.ell(x,y,2.5)
            c.fill(m,hr,7,dith=0,bias=.1); curl(c,m,29,21,52,40)
    if c.g[2]>1 and v=='d': bigface(c,who)
    c.stamp,c.px=st,px; c.face=0
def bigface(c,who):
    """rosto detalhado dos retratos"""
    sk=SKN[who]; L=c.l; ir={'binga':'lea','dodo':'lea','daniel':'tq'}[who]; m=lambda p,s:[(40+s*(x-40),y) for x,y in p]
    hr='hrD' if who=='dodo' else 'hr'
    for s in(-1,1):
        L(m([(42.6,38.4),(45,37.2),(47.6,38.6)],s),.5,sk,1)
        w=c.flat(c.poly(m([(42.8,40.4),(44,38.8),(46.4,38.6),(47.8,40),(46.6,41.7),(44.2,41.8)],s)),'lin',3)
        i=c.ell(40+s*5.2,40.2,1.45,1.75); c.flat(i&w,ir,2); c.flat(c.ell(40+s*5.2,40.9,1,.8)&i&w,ir,3); c.flat(c.ell(40+s*5.2,40,.75,.95)&w,'hr',0)
        T=c.T; c.flat(c.ell(40+s*5.2-.6,39.5,.42,.42),'lin',4)
        L(m([(42.5,40.3),(43.8,38.7),(46.3,38.3),(48.1,39.7)],s),.85,'hr',0); L(m([(44.2,42.2),(46.6,42)],s),.4,sk,1)
        if who=='daniel': L(m([(42.4,39.5),(45,38.7),(48,39.2)],s),1.0,'hr',0)
        b={'binga':[(42.6,36.6),(45.4,35.6),(48,36.6)],'dodo':[(42.4,36.4),(45.6,35),(48.4,36.6)],'daniel':[(42.2,37.4),(45,36),(48.2,35.8)]}[who]; L(m(b,s),1.15 if who=='binga' else 1.6,hr,0)
    L([(41.2,39.6),(41.5,42)],.5,sk,2); L([(38.6,43.3),(39.4,43.7),(40.8,43.7),(41.5,43.2)],.55,sk,1); c.flat(c.ell(39.7,42.6,.5,.6),sk,5)
    if who=='binga': L([(37.6,45.6),(39.4,45.8),(41.2,45.7),(42.6,45.1)],.55,sk,0); L([(39,46.9),(41.2,46.8)],.5,sk,2)
    elif who=='dodo':
        q=c.f([(36.8,45),(43.2,45),(42,47),(40,47.5),(38,47)],'crm',-1.2,2,True,False); L([(37.4,45.4),(42.6,45.4)],.9,'lin',4); L([(36.8,44.7),(40,45),(43.2,44.7)],.5,'hrD',0)
    else: L([(37.4,45.9),(39,45.4),(41,45.4),(42.6,45.9)],.6,'crm',0); L([(38.4,46.7),(41.6,46.7)],.9,sk,2)
def curl(c,m,x0,y0,x1,y1):
    rng=np.random.default_rng(3)
    for i in range(26):
        x,y=rng.uniform(x0,x1),rng.uniform(y0,y1); c.shift(c.ell(x+.6,y+.6,1.5)&m,-1); c.shift(c.ell(x-.3,y-.4,.9)&m,2)

def hat(c,v,o,sw=0):
    c.T=(o[0],o[1]-2.4,1)
    tip=(52+sw,5) if v!='u' else (28-sw,5)
    f=(lambda x:x) if v!='u' else (lambda x:80-x)
    m=c.f([(f(30.5),30),(f(32.5),22),(f(36.5),14),(f(43),8),(f(50),5),(tip[0]+(2 if v!='u' else -2),9),(f(47.5),12.6),(f(47.6),18),(f(50),30)],'vio',.15,8)
    c.fold([(f(39),12),(f(37),20),(f(37),27)],1,m,1.6); c.fold([(f(44),12),(f(45),20),(f(46),28)],-1,m,1.6); c.fold([(f(40),11),(f(45),13)],-1,m,1.2)
    c.e(tip[0]+(1.6 if v!='u' else -1.6),10,1.5,1.7,'au',.6)
    b=c.f([(16,33.5),(22,29),(31,28),(40,27.4),(49,28),(58,28.4),(64,31.6),(58,34.6),(49,35.2),(40,35.4),(31,35.8),(22,36)],'vio',.25,5)
    c.sh([(20,34),(40,33.5),(63,32),(60,37),(20,38)],-2,b,False); c.l([(17,33.8),(24,35.4),(40,34.9),(56,34.2),(63,31.8)],1.1,'au',3,b)
    c.l([(f(31),28),(40,29.6),(f(49.4),28)],2.6,'crm',2); c.l([(f(31),27),(40,28.6),(f(49.4),27)],1,'crm',3)
    if v!='u':
        x=40 if v=='d' else 36; c.e(x,28.6,2.3,2.3,'au',.6); c.flat(c.ell(x,28.6,1.1),'tq',4)

# ---------------- armas ----------------
def rot(h,a): 
    ca,sa=math.cos(a),math.sin(a); return lambda x,y:(h[0]+x*ca-y*sa,h[1]+x*sa+y*ca)
def staff(c,h,a,fire=1):
    t=rot(h,a); c.l([t(0,24),t(.5,8),t(0,-14)],2.2,'lea',2); c.l([t(-.6,22),t(-.2,-14)],.9,'lea',4)
    for y in(-13,-3,9): c.l([t(-1.6,y),t(1.6,y)],1.6,'au',3)
    c.l([t(0,-14),t(-4,-18),t(-4.4,-24),t(-1,-27)],2,'au',2); c.l([t(0,-14),t(4,-17.5),t(5,-22),t(3.6,-25)],2,'au',3)
    x,y=t(.4,-21); c.e(x,y,3,3.2,'crm',.9); c.px(x-1,y-1,'lin',4)
    if fire: 
        x,y=t(0,-27); c.fill(c.poly([(x-2.5,y+1),(x-1.6,y-3),(x+.6,y-7),(x+2.6,y-2),(x+2,y+1.6)]),'fire',3,bias=-1,dith=0,edge=False)
def sword(c,h,a):
    t=rot(h,a); b=c.fill(c.poly([t(-3,-6),t(-2.8,-31),t(0,-37),t(2.8,-31),t(3,-6)],False),'st',2.4,bias=1,dith=0); c.l([t(0,-8),t(0,-31)],1,'cob',3)
    c.l([t(-6.5,-5.6),t(0,-4.2),t(6.5,-5.6)],2.6,'au',3); c.l([t(-6,-6.4),t(6,-6.4)],.9,'au',4); c.l([t(0,-3),t(0,4)],2.2,'lea',2); x,y=t(0,6); c.e(x,y,2,2,'cob',.6); x,y=t(0,-5); c.flat(c.ell(x,y,1.2),'cob',4)
def shield(c,x,y,s=1,back=False):
    q=lambda p:[(x+a*s,y+b) for a,b in p]
    c.f(q([(-9,-10),(0,-12),(9,-10),(9,2),(5,9),(0,13),(-5,9),(-9,2)]),'st' ,.4,3)
    if back: c.f(q([(-7,-8),(0,-9.6),(7,-8),(7,2),(0,10.4),(-7,2)]),'lea',0,4); return
    m=c.f(q([(-7,-8),(0,-9.8),(7,-8),(7,1.6),(4,7),(0,10.4),(-4,7),(-7,1.6)]),'cob',0,8,edge=False); c.sh(q([(0,-12),(9,-12),(9,14),(0,14)]),-1,m,False)
    # livro aberto dourado
    c.f(q([(-5,-3.4),(-1,-2),(0,-1.4),(0,4),(-5,2.4)]),'au',1,2,False,False); c.f(q([(5,-3.4),(1,-2),(0,-1.4),(0,4),(5,2.4)]),'au',.2,2,False,False); c.l(q([(0,-2),(0,4.4)]),1,'au',1)
def ghost(c,x,y,s=1,face=1):
    m=c.fill(c.poly([(x-6*s,y+1),(x-5.4*s,y-5*s),(x,y-8.4*s),(x+5.4*s,y-5*s),(x+6.4*s,y+2*s),(x+8*s,y+8*s),(x+4*s,y+6.6*s),(x+3*s,y+11*s),(x,y+7*s),(x-3.6*s,y+9.4*s),(x-5*s,y+5*s)]),'tq',6*s,bias=1,dith=0,edge=False)
    for d in(-3.4,1): c.flat(c.ell(x+d*s,y-1.5*s,1.25*s,1.9*s),'tq',0)
    c.flat(c.ell(x-1.2*s,y+2.4*s,1.3*s,.8*s),'tq',1)
def book(c,x,y,glow=True):
    c.f([(x-7,y-3),(x,y-1),(x+7,y-3),(x+7,y+3.4),(x,y+5.4),(x-7,y+3.4)],'lea',.2,2,False); c.f([(x-6,y-3.8),(x-.4,y-2),(x-.4,y+3.6),(x-6,y+2)],'lin',.5,2,False,False); c.f([(x+6,y-3.8),(x+.4,y-2),(x+.4,y+3.6),(x+6,y+2)],'lin',-.1,2,False,False)
    for j in range(2):
        for i in range(4): c.px(x-5+i,y-1+j*2,'tq',2); c.px(x+2+i,y-1+j*2,'tq',2)

# ---------------- corpos ----------------
def hand(c,p,r,b=.6): c.e(p[0],p[1],2.1,2.1,r,b,2)
def boots(c,who,v,st,B):
    """st: passo -1..1. devolve nada; desenha pernas"""
    pant,sho=('dn','lea') if who!='dodo' else ('st','st')
    if v=='s':
        for i,(x,dx,lift) in enumerate(((42,st*5,max(0,-st)*2),(38,-st*5,max(0,st)*2))):
            fx=x+dx; b=-.8 if i==0 else 0; y=B-lift
            c.limb((x-.5,66),((x+fx)/2-1,77),3.7,3.2,pant,b); c.limb(((x+fx)/2-1,77),(fx,y-5),3.1,2.8,sho if who=='dodo' else pant,b)
            m=c.f([(fx-2.8,y-10),(fx+3,y-10),(fx+3.2,y),(fx-6,y),(fx-6,y-2.4),(fx-2.6,y-4.6)],sho,.4+b,3,False)
            if who=='dodo': c.e((x+fx)/2-1.4,76,3.3,3.1,'au' if False else 'st',1+b); c.l([(fx-3,y-10),(fx+3,y-10)],1.3,'au',3)
            else: c.l([(fx-3,y-9.4),(fx+3.2,y-9.4)],1.6,'lea',4 if i else 3)
    else:
        for s in(-1,1):
            lift=2.4 if st*s>0 else 0; x=40+s*4.6; y=B-lift; b=0 if s<0 else -.4
            c.limb((x-s*.5,66),(x,77),3.8,3.3,pant,b); c.limb((x,77),(x+s*.3,y-5),3.2,3,sho if who=='dodo' else pant,b)
            c.f([(x-3.2,y-10),(x+3.2,y-10),(x+3.6,y-2),(x+s*1+3.6,y),(x+s*1-3.6,y),(x-3.6,y-2)],sho,.4+b,3,False)
            if who=='dodo': c.e(x,76,3.5,3.2,'st',1+b); c.px(x-1,75,'st',6); c.l([(x-3.2,y-10),(x+3.2,y-10)],1.3,'au',3)
            else: c.l([(x-3.4,y-9.4),(x+3.4,y-9.4)],1.6,'lea',4)

def hero(who,v,p):
    """p: st passo, bob, hf/hb maos (frente/tras), wa angulo da arma, lean, fx"""
    c=S(*p.get('size',(80,96))); c.g=p.get('g',(0,0,1)); st=p.get('st',0); bob=p.get('bob',0); B=91; ln=p.get('lean',0); sw=p.get('sw',st); sk=SKN[who]
    Y=lambda y:y+bob*(1 if y<78 else 0)
    T=lambda pts:[(x+ln*max(0,(78-y))/40,Y(y)) for x,y in pts]
    H=(round(ln*.9),bob)
    m=lambda pts,s:[(40+s*(x-40),y) for x,y in pts]
    if v=='s': hf=p.get('hf',(29+st*3,66)); hb=p.get('hb',(47-st*4,65)); shf=(36,54); shb=(45,54)
    else: hf=p.get('hf',(26,66-st*1.5)); hb=p.get('hb',(54,66+st*1.5)); shf=(31.5,54); shb=(48.5,54)
    hf=(hf[0],hf[1]+bob); hb=(hb[0],hb[1]+bob); shf=T([shf])[0]; shb=T([shb])[0]
    wa=p.get('wa',0); sleeveR={'binga':'vio','dodo':'st','daniel':'coal'}[who]
    def arm(a,b,back=False,ew=3.1):
        el=((a[0]+b[0])/2+(3 if v=='s' else (3 if b[0]>40 else -3)),(a[1]+b[1])/2+1.5); bi=-.9 if back else .1
        if p.get('ext') : el=lerp(a,b,.5)
        if who=='binga':
            hand(c,b,sk,-.2 if back else .6); d=math.hypot(b[0]-a[0],b[1]-a[1]); u=((b[0]-el[0]),(b[1]-el[1])); n=math.hypot(*u) or 1; u=(u[0]/n,u[1]/n); w=lerp(el,b,.8)
            M=c.poly([(a[0]-3.6,a[1]-2),(a[0]+3.6,a[1]-2),(el[0]+4,el[1]),(w[0]-u[1]*5.6,w[1]+u[0]*5.6),(w[0]+u[1]*5.6,w[1]-u[0]*5.6),(el[0]-4,el[1])],True)
            M|=c.ell(*a,3.7); c.fill(M,'vio',4.5,bias=bi,dith=0); c.l([(w[0]-u[1]*5,w[1]+u[0]*5),(w[0]+u[1]*5,w[1]-u[0]*5)],1.7,'au',3 if not back else 2,M|c.poly([(0,0),(80,0),(80,96),(0,96)],False)); hand(c,b,sk,-.2 if back else .6)
        elif who=='dodo':
            c.limb(a,el,3.4,3,'cob',bi); c.limb(el,lerp(el,b,.8),3.2,3.4,'st',bi+.4); c.e(el[0],el[1],2.8,2.8,'st',.9+bi); c.e(*b,2.7,2.7,'st',.5+bi); w=lerp(el,b,.55); 
        else:
            c.limb(a,el,3.5,3.4,'coal',bi+.2); M=c.limb(el,lerp(el,b,.62),3.4,4,'coal',bi+.2); w=lerp(el,b,.62)
            c.limb(w,b,2,1.9,'lin',-1 if back else -.3); u=((b[0]-el[0]),(b[1]-el[1])); n=math.hypot(*u) or 1; u=(u[0]/n,u[1]/n)
            c.l([(w[0]-u[1]*3.8,w[1]+u[0]*3.8),(w[0]+u[1]*3.8,w[1]-u[0]*3.8)],1.4,'tq',3 if not back else 2); hand(c,b,sk,-.2 if back else .6)
    # ===== camadas de tras =====
    if who=='binga':
        if v=='u' : staff(c,hf if False else hb,wa)
        if v=='s': arm(shb,hb,True)
    if who=='dodo':
        if v!='u':
            K=[(41,51),(50,52),(55+sw,66),(60+sw*2,86),(52+sw,88),(44,86)] if v=='s' else [(30,51),(50,51),(56+sw,70),(59+sw,87),(50,85),(40,88),(30,85),(21+sw,87),(24+sw,70)]
            q=c.f(T(K),'crm',-.6,6); 
            for a in([(50,60),(55+sw,84)],[(47,62),(49+sw,85)]) if v=='s' else ([(27,66),(24+sw,85)],[(53,66),(56+sw,85)]): c.fold(a,-1,q)
        if v=='s': arm(shb,hb,True); shield(c,hb[0]+1,hb[1],.62)
        if v=='u': 
            sword(c,hb,wa); shield(c,hf[0]-1,hf[1]-1,.7,True)
    if who=='daniel':
        gh=p.get('gh',(62,30+p.get('gy',0))); 
        if v=='u': gh=(80-gh[0],gh[1])
        if v!='u': 
            K=[(41,51),(49,52),(53+sw,68),(56+sw*2,86),(48+sw,87),(42,84)] if v=='s' else [(31,52),(49,52),(54+sw,70),(56+sw,86),(47,84),(33,84),(24+sw,86),(26+sw,70)]
            c.f(T(K),'coal',-.6,6)
        ghost(c,gh[0],gh[1],p.get('gs',.95))
        if v=='s': arm(shb,hb,True); book(c,hb[0]+1,hb[1]-4) if p.get('bk',1) else None
    boots(c,who,v,st,B)
    # ===== tronco =====
    if who=='binga':
        if v=='s':
            rb=c.f(T([(34,51),(46,51),(47,62),(50+sw,74),(53+sw*1.6,87),(44+sw,88.5),(40+sw,88),(39,76),(37.4-sw*.4,88),(30-sw,87),(33,74),(34.6,62)]),'vio',0,8)
            c.fold(T([(45,68),(48+sw,86)]),-1,rb,1.6); c.fold(T([(41,68),(42+sw,86)]),-1,rb); c.fold(T([(36,68),(33.4-sw,86)]),1,rb); c.fold(T([(43,68),(45+sw,86)]),1,rb)
            c.f(T([(35,66),(39.4,66),(39.4,82),(37,85),(33.4-sw*.5,82)]),'ind',.8,3,False); c.l(T([(39.4,67),(39.4,82),(37,85),(33.4-sw*.5,82)]),1.1,'au',3)
            c.l(T([(30-sw,86),(37.4-sw*.4,87)]),1.6,'au',3,rb); c.l(T([(40+sw,87),(46+sw,87.6),(53+sw*1.6,86)]),1.7,'au',3,rb)
            c.f(T([(34.4,61.5),(47,61.5),(47.4,66),(34.2,66)]),'crm',.5,2,False); c.e(37,Y(63.8),1.9,1.9,'au',.8); c.f(T([(43,64),(48,64),(48.6,70),(43,70)]),'lea',.6,2)
        else:
            rb=c.f(T([(33,51),(47,51),(47.6,62),(52+sw*.6,75),(56+sw,87),(47+sw*.5,89),(43,87),(41.5,76),(38.5,76),(37,87),(33+sw*.5,89),(24+sw,87),(28+sw*.6,75),(32.4,62)] if v=='d' else [(33,51),(47,51),(47.6,62),(52+sw*.6,75),(56+sw,87),(40+sw*.5,89.5),(24+sw,87),(28+sw*.6,75),(32.4,62)]),'vio',0,9)
            for a,k in(([(35,68),(30+sw,86)],-1),([(32,70),(27.6+sw,86)],1),([(46,68),(50.4+sw,87)],-1),([(43.6,68),(46+sw*.5,87)],-1),([(37,68),(34+sw*.5,87)],1)): c.fold(T(a),k,rb,1.5)
            if v=='u': c.fold(T([(40,60),(40+sw*.4,88)]),-1,rb,1.4)
            c.l(T([(24+sw,86),(33+sw*.5,88),(37,86.4)] if v=='d' else [(24+sw,86),(40+sw*.5,88.4),(56+sw,86)]),1.8,'au',3,rb)
            if v=='d':
                c.l(T([(43,86.4),(47+sw*.5,88),(56+sw,86)]),1.8,'au',2,rb)
                q=c.f(T([(36.6,65),(43.4,65),(44,81),(40,85.6),(36,81)]),'ind',.8,3,False); c.l(T([(36.4,66),(36,81),(40,85.6),(44,81),(43.6,66)]),1.1,'au',3)
                c.stamp(38,int(Y(72)),['..a..','.aAa.','aAWAa','.aAa.','..a..'],{'a':('au',2),'A':('au',3),'W':('au',5)})
            c.f(T([(32.4,61.5),(47.6,61.5),(48.2,66.4),(31.8,66.4)]),'crm',.5,2,False)
            if v=='d': c.e(40,Y(64),2.4,2.4,'au',.8); c.flat(c.ell(40,Y(64),1),'tq',4); c.f(T([(46,65),(50.6,65),(51.4,71),(46,71)]),'lea',.6,2); c.px(48,Y(68),'au',4)
        # murca (capinha)
        if v=='s': 
            arm(shf,hf) if not p.get('stf') else None
            q=c.f(T([(33,49),(46,49),(51,56),(48,60.5),(41,58),(35,61),(29.4,58),(30,53)]),'vio',.7,6); c.l(T([(29.6,57.6),(35,60.6),(41,57.6),(48,60),(51,56)]),1.3,'au',3,q); c.e(35,Y(52.4),1.7,1.7,'crm',1)
            c.f(T([(32.6,47.4),(45.6,47),(46.6,52),(32.6,52.4)]),'ind',1,2)
        else:
            for a,b in((shf,hf),(shb,hb)): arm(a,b,back=b is hb and v=='d' and False)
            q=c.f(T([(32,48.6),(48,48.6),(55,55),(52,61),(46,58),(40,62.5),(34,58),(28,61),(25,55)]),'vio',.7,7); c.l(T([(25,56),(28,60.6),(34,57.6),(40,62),(46,57.6),(52,60.6),(55,56)]),1.4,'au',3,q)
            for x,y in((31,54.5),(49,54.5)): c.px(x,Y(y),'au',4); c.px(x-1,Y(y),'au',2); c.px(x+1,Y(y),'au',2); c.px(x,Y(y)-1,'au',2); c.px(x,Y(y)+1,'au',2)
            c.f(T([(32.6,47),(47.4,47),(46.6,52),(40,54),(33.4,52)]),'ind',1,2)
            if v=='d': c.e(40,Y(53.4),2,2,'crm',1.1); c.px(39,Y(52.4),'lin',4)
        head(c,who,v,H); hat(c,v,H,p.get('hs',st*.8))
        if v=='d': staff(c,hf,wa); hand(c,hf,sk)
        if v=='s': 
            if p.get('stf'): staff(c,hf,wa); arm(shf,hf)
            else: staff(c,hf,wa); hand(c,hf,sk)
        if v=='u': pass
    elif who=='dodo':
        if v=='s':
            t=c.f(T([(33,51),(47,51),(48,60),(46,68),(35,68),(32,61)]),'st',.5,7); c.sh(T([(43,50),(49,50),(49,69),(41,69)]),-1,t,False)
            c.l(T([(33,59.6),(38,62),(47.6,59.6)]),1.2,'st',1,t); c.f(T([(33,53),(37,53.6),(37.4,59),(34,59.6)]),'cob',.6,2); c.px(35,Y(56),'au',4);c.px(35,Y(57),'au',3)
            c.f(T([(33.6,66),(47,66),(50,76),(43,78),(41,72),(37,78),(31,75)]),'cob',.2,4,False); c.l(T([(31,74.6),(37,77.4),(41,71.6),(43,77.4),(50,75.6)]),1.3,'au',3)
            c.l(T([(33.6,66),(47,66)]),3,'lea',2); c.e(37,Y(66),2.1,2.1,'au',.8)
        else:
            t=c.f(T([(31,51),(49,51),(50,59),(47,68),(33,68),(30,59)]),'st',.5,9); c.sh(T([(43.5,50),(51,50),(51,69),(42,69)]),-1,t,False)
            if v=='d':
                c.l(T([(40,52),(40,66)]),1,'st',2,t); c.l(T([(31,58),(35.6,61),(40,60),(44.4,61),(49,58)]),1.2,'st',1,t); c.l(T([(32,57),(35.6,60),(39,59)]),1,'st',6,t)
                c.f(T([(36,53),(44,53),(43.4,59),(40,62),(36.6,59)]),'cob',.6,3); c.stamp(38,int(Y(55)),['a...a','aa.aa','aaAaa','.aAa.'],{'a':('au',3),'A':('au',5)})
            c.f(T([(32.6,66),(47.4,66),(51,75),(45,79),(41,74),(39,74),(35,79),(29,75)]),'cob',.2,4,False); c.l(T([(29,74.6),(35,78.4),(39,73.6),(41,73.6),(45,78.4),(51,74.6)]),1.4,'au',3)
            c.l(T([(32.6,66),(47.4,66)]),3.2,'lea',2); 
            if v=='d': c.e(40,Y(66),2.5,2.5,'au',.8)
        def paul(x,s,b=0):
            c.e(x+s*1.4,Y(59),5.4,3.8,'st',b-.3,3); q=c.e(x,Y(53.6),7.4,5.8,'st',b+.7,6); c.l([(x-7,Y(56)),(x,Y(58.6)),(x+7,Y(56))],1.4,'au',3 if b>=0 else 2,q); c.e(x-.4,Y(52),1.7,1.7,'cob',1.2+b)
        if v=='s':
            if p.get('stf'): arm(shf,hf); sword(c,hf,wa); c.e(*hf,2.7,2.7,'st',.8)
            else: sword(c,hf,wa); arm(shf,hf)
            paul(47,1,-.8); paul(36,-1)
            c.f(T([(32,47),(46,47),(47.6,52.4),(39,54.4),(31.4,52.6)]),'st',.8,2); c.l(T([(31.6,52),(39,53.8),(47,52)]),1,'au',3)
        else:
            if v=='u':
                q=c.f(T([(31,50),(49,50),(54+sw,68),(58+sw,87),(50+sw,85.5),(40+sw,88.6),(30+sw,85.5),(22+sw,87),(26+sw,68)]),'crm',.4,10)
                for a,k in(([(35,58),(30+sw,85)],-1),([(40,56),(40+sw,88)],-1),([(45,58),(50+sw,85)],-1),([(37.6,58),(35+sw,86)],1),([(31,60),(26+sw,85)],1)): c.fold(T(a),k,q,1.4)
                c.l(T([(22+sw,86),(30+sw,84.6),(40+sw,87.6),(50+sw,84.6),(58+sw,86)]),1.6,'au',3,q)
            arm(shf,hf); arm(shb,hb); paul(27.4,-1); paul(52.6,1,-.4)
            c.f(T([(32,46.6),(48,46.6),(49,52.4),(40,54.6),(31,52.4)]),'st',.8,2); c.l(T([(31.4,52),(40,54),(48.6,52)]),1.1,'au',3)
            if v=='d': sword(c,hf,wa); c.e(*hf,2.7,2.7,'st',.8); shield(c,hb[0]+2,hb[1]-1,.95)
        head(c,who,v,H)
    else:
        if v=='s':
            c.f(T([(34,51),(45,51),(45.6,68),(34.6,68)]),'coal',0,5); 
            q=c.f(T([(40,50.6),(47,51.4),(49,62),(50+sw,74),(52+sw*1.5,86),(43+sw,87.4),(39.6,80),(39,64)]),'coal',.4,7); c.fold(T([(44,66),(46+sw,85)]),-1,q,1.4); c.l(T([(39.6,51),(39,64),(39.6,80),(43+sw,87)]),1.2,'tq',3); c.l(T([(44+sw,84),(46.6+sw,81),(49+sw,84.6),(51+sw,81)]),1,'tq',2)
            c.f(T([(35,51),(37,51),(35.4,64),(34.4,78),(31.4-sw,83),(32.4,66)]),'coal',1.1,3); c.l(T([(37,51.6),(35.4,64),(34.4,78),(31.6-sw,83)]),1,'tq',3)
            c.l(T([(34.4,65),(47,65)]),2.6,'tq',1); c.l(T([(34.4,64.4),(47,64.4)]),1,'tq',2)
        else:
            if v=='d':
                t=c.f(T([(34,51),(46,51),(46.4,69),(33.6,69)]),'coal',-.2,6)
                c.l(T([(33.6,65),(46.4,65)]),3.2,'tq',1); c.l(T([(33.6,64.2),(46.4,64.2)]),1,'tq',2); c.f(T([(37,66),(41,66),(41.6,78),(38,80)]),'tq',-1.7,2,False)
                for s in(-1,1):
                    q=c.f(T(m([(36,50.6),(31,51.4),(30,62),(28+sw*s,74),(25+sw*s,86),(33+sw*s,87.6),(36,80),(35.6,64)],-s if False else (1 if s<0 else -1))),'coal',.5 if s<0 else 0,6); k=1 if s<0 else -1
                    M=lambda pts:T([(40+k*(x-40),y) for x,y in pts])
                    c.fold(M([(32,66),(30,85)]),-1,q,1.4); c.l(M([(36.4,51),(35.8,64),(36.2,80),(33,87.2)]),1.3,'tq',3); c.l(M([(26.6,83.4),(28.4,80.6),(30.4,84),(32.4,81)]),1,'tq',2)
            else:
                q=c.f(T([(31,50.6),(49,50.6),(50,62),(53+sw,75),(56+sw,86),(40+sw,88.6),(24+sw,86),(27+sw,75),(30,62)]),'coal',.4,10)
                for a,k in(([(40,66),(40+sw,88)],-1),([(34,68),(30+sw,85)],-1),([(46,68),(50+sw,85)],-1),([(37,68),(35+sw,86)],1)): c.fold(T(a),k,q,1.5)
                c.l(T([(24.6+sw,84),(40+sw,86.6),(55.4+sw,84)]),1.2,'tq',3,q); c.l(T([(31,64.6),(49,64.6)]),1.8,'tq',1)
                c.l(T([(40,54),(36,57.6),(40,61),(44,57.6),(40,54)]),1.1,'tq',3); c.px(40,Y(57),'tq',5); c.px(40,Y(58),'tq',4)
        if v=='s': arm(shf,hf)
        else: arm(shf,hf); arm(shb,hb)
        # gola alta + contas
        if v=='d':
            for s in(1,-1): c.f(T(m([(39,52),(33,46),(29,47),(28.6,52),(33,56),(38,57)],s)),'coal',1.6 if s>0 else .9,3)
            for i in range(9):
                a=math.pi*(i/8); c.e(40+math.cos(a)*6.6,Y(53+math.sin(a)*7),1.3,1.3,'tq' if i%2 else 'lin',.8,2)
            c.e(40,Y(61.6),1.9,2.4,'tq',1.2)
        elif v=='s':
            c.f(T([(33,51),(33.6,47),(45,45.6),(49.6,47),(49,53),(41,56),(35,56)]),'coal',1.5,4)
            for i in range(6): 
                a=math.pi*(.15+i*.14); c.e(38+math.cos(a)*5.4,Y(54+math.sin(a)*6),1.3,1.3,'tq' if i%2 else 'lin',.8,2)
        else: c.f(T([(30,48),(35,45.6),(45,45.6),(50,48),(49,53),(40,55),(31,53)]),'coal',1.5,4)
        head(c,who,v,H)
        # headset no pescoco
        if v=='d':
            for s in(1,-1): c.e(40+s*8.6,Y(49.4),2.2,2.8,'coal',1.8); c.flat(c.ell(40+s*8.8,Y(49.4),1,1.5),'tq',4)
        if v=='s': c.e(43.6,Y(49.6),2.5,2.9,'coal',1.8); c.flat(c.ell(43.6,Y(49.6),1.2,1.6),'tq',4)
        if v!='u' and v!='s' and p.get('bk',1): book(c,hb[0]+1,hb[1]-3); hand(c,(hb[0]-1,hb[1]+2),sk)
    c.T=(0,0,1)
    fx=p.get('fx')
    if fx: fx(c)
    return c.out()

# ---------------- animacoes ----------------
def walk(who,v,i):
    st=[0,1,0,-1][i]; p={'st':st,'bob':-1 if st==0 and i else 0,'gy':[0,-1,-2,-1][i]}
    if i==0: p['bob']=0
    if v=='s':
        if who=='binga': p.update(hf=(22+st,65),wa=-.08+st*.04)
        if who=='dodo': p.update(hf=(30+st*3,66),wa=-1.05+st*.1,hb=(47-st*2,64))
        if who=='daniel': p.update(hb=(26,62) if False else (47-st*3,64),bk=0)
    else:
        if who=='binga': p.update(hf=(22,65),wa=0,hb=(55,66+st)) if v=='d' else p.update(hb=(57,65),wa=0,hf=(25,66+st))
        if who=='dodo': p.update(hf=(22,66+st),wa=-.5) if v=='d' else p.update(hb=(57,66+st),wa=.5)
    return hero(who,v,p)
def slash(c):
    t=np.linspace(-2.9,-.2,14)
    for r,w,l in((33,4,3),(34,2.4,5)): c.flat(c.stroke([(38-abs(math.cos(a/1.0))*0+math.cos(a+math.pi*1.02)*-r*-1*-1,60+math.sin(a)*r*.95) for a in t if a<-.9],w),'st',l)
def burst(x,y,s):
    def f(c):
        c.fill(c.poly([(x-7*s,y),(x-4*s,y-3*s),(x-4*s,y-7*s),(x,y-4*s),(x+5*s,y-7*s),(x+4*s,y-1*s),(x+8*s,y+2*s),(x+3*s,y+3*s),(x+1*s,y+7*s),(x-2*s,y+3*s),(x-6*s,y+5*s)]),'fire',5,bias=-.4,dith=0,edge=False); c.flat(c.ell(x,y,2.4*s),'fire',5)
    return f
def battle(who,i):
    """128x96. 0-1 guarda, 2-4 ataque, 5 dano, 6-7 canalizando, 8 soltando a magia"""
    P={'binga':[dict(hf=(26,64),wa=-.1),dict(hf=(26,64),wa=-.1,bob=1),dict(hf=(24,50),wa=.12,lean=2,stf=1,hb=(50,60)),dict(hf=(22,58),wa=-.75,lean=-4,stf=1,ext=1,st=.8,fx=burst(10,30,1.1)),dict(hf=(24,62),wa=-.4,lean=-2,stf=1,st=.5),dict(hf=(34,62),wa=.5,lean=6,st=-.5,stf=1),
         dict(hf=(25,49),wa=.02,lean=1,stf=1,hb=(53,52),fx=burst(25,22,.8)),dict(hf=(25,47),wa=.02,lean=1,stf=1,hb=(54,49),sw=1,fx=burst(25,20,1.15)),dict(hf=(19,55),wa=-1.0,lean=-5,stf=1,ext=1,st=1,sw=2,hb=(54,52),fx=burst(0,41,1.2))],
       'dodo':[dict(hf=(29,64),wa=-.55,hb=(46,63),st=.5),dict(hf=(29,64),wa=-.55,hb=(46,63),st=.5,bob=1),dict(hf=(46,46),wa=.9,lean=4,stf=1,st=.3),dict(hf=(24,60),wa=-1.45,lean=-6,stf=1,ext=1,st=1,sw=2),dict(hf=(27,67),wa=-2.1,lean=-4,stf=1,st=.8),dict(hf=(36,64),wa=-.2,lean=6,st=-.5),
         dict(hf=(23,50),wa=-.04,lean=1,stf=1,hb=(47,62),st=.4),dict(hf=(23,48),wa=-.04,lean=1,stf=1,hb=(47,62),st=.4,sw=1.2),dict(hf=(22,52),wa=-1.15,lean=-5,stf=1,ext=1,st=1,sw=2,hb=(50,60))],
       'daniel':[dict(hf=(28,61),hb=(48,63),gy=0),dict(hf=(28,61),hb=(48,63),gy=2,bob=1),dict(hf=(35,40),lean=3,gh=(58,20),gs=1.1,bk=0),dict(hf=(20,56),lean=-4,ext=1,st=.8,gh=(12,38),gs=1.35,bk=0),dict(hf=(24,58),lean=-2,st=.5,gh=(30,20),bk=0),dict(hf=(34,62),lean=6,st=-.5,gh=(66,24),bk=0),
         dict(hf=(27,43),hb=(53,45),lean=1,gh=(62,16),gs=1.05,bk=0),dict(hf=(26,40),hb=(54,42),lean=1,gh=(62,12),gs=1.2,bk=0,sw=1),dict(hf=(17,52),hb=(27,47),lean=-5,ext=1,st=.9,sw=2,gh=(8,22),gs=1.15,bk=0)]}[who][i]
    return hero(who,'s',dict(P,size=(128,96),g=(24,0,1)))

# ---------------- roupas da Terra ----------------
def terra(who,v,i):
    c=S(80,96); st=[0,1,0,-1][i]; bob=-1 if i==2 else 0; sk=SKN[who]; Y=lambda y:y+bob
    top={'binga':'crm','dodo':'lin','daniel':'coal'}[who]; boots(c,'x',v,st,91) if who!='daniel' else boots(c,'x',v,st,91)
    P=lambda q:[(x,Y(y)) for x,y in q]
    if v=='s': A=[((45,54),(47-st*4,66),True)]; F=[((37,54),(35+st*4,66),False)]
    else: A=[]; F=[((32,54),(27.6,67-st*1.5),False),((48,54),(52.4,67+st*1.5),False)]
    def arm(a,b,back):
        a=(a[0],Y(a[1])); b=(b[0],Y(b[1])); bi=-.9 if back else .2; el=lerp(a,b,.5)
        if who!='dodo': c.limb(el,b,2.1,1.9,sk,bi); c.limb(a,el,3.6,3.6,top,bi)
        else: c.limb(a,b,3.5,2.8,top,bi)
        hand(c,b,sk,-.2 if back else .6)
    for a in A: arm(*a)
    t=c.f(P([(33,51),(47,51),(47.6,60),(47,70),(34,70),(32.6,60)] if v=='s' else [(31.6,51),(48.4,51),(48.4,60),(48,70),(32,70),(31.6,60)]),top,.3 if who!='daniel' else .5,8)
    c.fold(P([(44,60),(43,69)]),-1,t,1.4)
    if who=='binga': c.l(P([(31,60),(49,60)]),2.6,'au',3,t); c.l(P([(31,61),(49,61)]),.9,'au',2,t); (c.f(P([(43,54),(46.6,54),(46.6,57),(43,57)]),'lin',1,2,False) if v=='d' else 0)
    if who=='dodo' and v!='u': x=40 if v=='d' else 36; c.f(P([(x-1.4,52),(x+1.4,52),(x+2.2,63),(x,66.4),(x-2.2,63)]),'cob',.3,2,False)
    if who=='daniel' and v=='d': c.stamp(37,int(Y(57)),['.ttttt.','tktttkt','ttttttt','.tktkt.','.t.t.t.'],{'t':('tq',3),'k':('coal',0)})
    if who!='daniel': c.l(P([(33.4,70),(47.4,70)]),2,'lea',1)
    for a in F: arm(*a)
    c.f(P([(35,48),(45,48),(46.6,52),(40,54),(33.6,52)]),top if who!='daniel' else 'coal',1.2,2)
    head(c,who,v,(0,bob))
    if who=='binga':  # bone do posto
        o=(0,bob); c.T=(0,bob,1)
        m=c.f([(30,32),(30,26),(34,21.6),(40,20.4),(46,21.6),(50,26),(50,32),(40,30)],'crm',.6,8)
        if v=='d': c.f([(31,31.6),(40,29.4),(49,31.6),(47.6,35),(40,33.6),(32.4,35)],'crm',-.6,2); c.e(40,26,2.6,2.2,'au',1)
        elif v=='s': c.f([(32,30),(23,33),(24,35),(36,33.6)],'crm',-.6,2); c.e(35,26,2,2,'au',1)
        c.T=(0,0,1)
    if who=='daniel' and v!='u':
        c.T=(0,bob,1); x=40 if v=='d' else 40.5
        if v=='d':
            c.l([(30.4,38),(31,27),(36,21.4),(44,21.4),(49,27),(49.6,38)],2,'coal',3)
            for s in(-1,1): c.e(40+s*10.4,39.4,2.8,3.8,'coal',1.2); c.flat(c.ell(40+s*11,39.4,1.1,2),'tq',4)
        else: c.l([(46,38),(45,27),(41,21)],2,'coal',3); c.e(46,39,3.2,3.8,'coal',1.2); c.flat(c.ell(46,39,1.5,2),'tq',4)
        c.T=(0,0,1)
    return c.out()

def portrait(who):
    k=2.35; pose={'binga':dict(hf=(20,70),hb=(57,70),wa=.02),'dodo':dict(hf=(14,74),hb=(64,86),wa=-.05),'daniel':dict(hf=(24,74),hb=(56,78),bk=0,gh=(58,33),gs=.7)}[who]
    y0={'binga':36.5,'dodo':36,'daniel':38}[who]
    return hero(who,'d',dict(pose,size=(96,96),g=(48-40*k,48-y0*k,k)))

def sheet(fn):
    """320x384: 4 passos por linha; linhas baixo, esquerda, direita, cima"""
    im=Image.new('RGBA',(320,384))
    for j,v in enumerate('dssu'):
        for i in range(4):
            a=fn(v,i); a=a.transpose(Image.FLIP_LEFT_RIGHT) if j==2 else a; im.paste(a,(i*80,j*96))
    return im
if __name__=='__main__':
    A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for d in('herois','retratos'): os.makedirs(f'{A}/{d}',exist_ok=True)
    for w in SKN:
        sheet(lambda v,i:walk(w,v,i)).save(f'{A}/herois/{w}.png'); sheet(lambda v,i:terra(w,v,i)).save(f'{A}/herois/{w}_terra.png')
        b=Image.new('RGBA',(1152,96)); [b.paste(battle(w,i),(i*128,0)) for i in range(9)]; b.save(f'{A}/herois/{w}_batalha.png')
        portrait(w).save(f'{A}/retratos/{w}.png')
