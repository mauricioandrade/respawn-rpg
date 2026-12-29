"""Inimigos da regiao 3 (Deserto de Oleo Negro): cinco comuns, as duas folhas de casco quente e o chefe Verme da Refinaria.
12 quadros por folha (ver tools/quadros.py), pe a 4 px da borda de baixo; cada um tem o seu tamanho de quadro.
Uso: python3 tools/inimigos_deserto.py [pasta de saida]"""
import os,sys
from inimigos_escola import *
from inimigos_regiao3 import pingo,poca,corpo_anel,barril,com
G=123
R.update({
 'liv':hexs('200812 4c101c 8a1c26 c43630 ec6a48 ffb07c'),
 'pix':hexs('07070d 12121d 20202f 353650 5c5f86 b4b9e0'),
 'ver':hexs('1c0c12 44201c 74382a a45a3a cf8a58 f0c48c'),
 'car':hexs('2a0e1a 5e2434 94434a c47464 e6a88c fcdcc0'),
 'dia':hexs('26060e 5c1018 98201e d0401f f47a34 ffc478'),
 'cou':hexs('1a0c0c 40201a 6c3a28 965a3c bf8658 e8bc8c'),
 'aca':hexs('12242c 1e4450 34707a 58a0a4 94cec8 dcf6ea'),
 'enf':hexs('200e0c 48201a 7c3c22 b0622e d89850 f8d494'),
})
def T(w,h,ox,k=1.0): c=S(w,h); c.g=(ox,h-5-G*k,k); return c
def pernao(c,a,j,p,r,q=0,w=4.5):
    """perna de inseto: coxa grossa, canela com espinhos, garra"""
    c.limb(a,j,w,w*.8,r,q); c.limb(j,p,w*.72,w*.34,r,q+.2); g=math.degrees(math.atan2(p[1]-j[1],p[0]-j[0])); u=giro(*j,g); L=math.hypot(p[0]-j[0],p[1]-j[1])
    for t in(.3,.6): c.f([u(L*t-2.4,-w*.4),u(L*t+2.4,-w*.4),u(L*t+3,-w*.4-5)],r,q+.6,1,False)
    c.e(*j,w*.8,w*.8,r,q+.4,3); c.f([u(L-3,-2),u(L-3,2),(p[0]+5,p[1])],r,q+1,1,False)
def olho_mau(c,x,y,k,i,r='faro',a=0):
    c.flat(c.ell(x,y,k*1.45,k*1.3),'coal',0)
    if i==5: xis(c,x,y,k*.9,r,3)
    else: c.flat(c.ell(x,y,k,k*.86),r,2); c.flat(c.ell(x+.4,y,k*.6,k*.5),r,4); c.l([(x-k*1.5,y-k*1.4+a),(x+k*1.5,y-k*.6-a)],k*.7,'coal',1)
def fumaca(c,x,y,n,s=0,r='st'):
    for k in range(n): c.e(x-k*3.2+s*k*.3,y-k*6,3.4+k*1.3,3+k*1.1,r,-.9+k*.3,4)
def fogo(c,x,y,h,w,s,r='fire'):
    for f,n in((1,1),(.7,2),(.42,4)): c.flat(c.poly([(x-w*f,y),(x-w*1.05*f+s*.2,y-h*.35*f),(x-w*.35*f+s*.5,y-h*.55*f),(x-w*.1*f+s,y-h*f),(x+w*.35*f+s*.6,y-h*.55*f),(x+w*.75*f+s*.7,y-h*.72*f),(x+w*f+s*.2,y-h*.25*f),(x+w*.8*f,y)]),r,n)
def vira(cy,dy): return lambda p:[(x,2*cy-y+dy) for x,y in p]

# ---------- besouro de betume: carro de demolicao com chifre ----------
def besouro(i):
    P=[dict(x=64,y=0,a=0,h=(0,0),j=2,w=0,r=0),dict(x=64,y=2.4,a=0,h=(0,1),j=4,w=0,r=3),dict(x=52,y=7,a=8,h=(-5,3),j=2,w=0,r=-6),dict(x=82,y=-6,a=-9,h=(5,0),j=12,w=1,r=10),
       dict(x=80,y=4,a=5,h=(4,3),j=7,w=.35,r=5),dict(x=54,y=-3,a=-16,h=(-4,-3),j=11,w=0,r=-8),dict(x=60,y=8,a=9,h=(2,6),j=9,w=0,r=0),dict(x=62,y=0,a=0,h=(0,3),j=10,w=0,r=0)]
    P=pose(P,i); fim=queda(i); c=T(192,144,18); x,y,r=P['x'],87+P['y'],P['r']; u=giro(x,y,P['a']); f=lambda *p:[u(*q) for q in p]
    if fim==2: c.af=vira(87,-5)
    def pernas(q):
        for a,j,p in((-24,-40,-47),(2,-6,-13),(24,38,45)):
            s=u(a,10); z=8 if q<0 else 0
            if fim==2: pernao(c,s,(s[0]+(j-a)*.7+z,s[1]+17),(s[0]+(j-a)*.2+z,s[1]+27),'pix',q,5)
            else: pernao(c,s,(x+j+z-r*.3,y+(9 if a else 15)),(x+p+z,G-(3 if q<0 else 0)),'pix',q,5.4)
    pernas(-.9)
    if P['w']>.2:
        w=P['w']; c.f(f((-2,-32),(-24,-32-36*w),(-56,-30-34*w),(-62,-24-16*w),(-38,-22)),'fan2',-.3,3); c.f(f((-6,-26),(-40,-28-20*w),(-72,-22-12*w),(-70,-10),(-34,-12)),'fan2',.6,3); [c.l(f((-10,-24),(-40+k*4,-24-12*w+k*6),(-64+k*3,-20-8*w+k*6)),1,'fan2',1) for k in range(3)]
    m=c.f(f((-42,8),(-34,20),(0,24),(28,20),(36,6)),'enf',-.6,7); [c.l(f((a,13),(a+3,23)),1.6,'enf',0,m) for a in range(-28,30,9)]
    # casco de piche: lombo alto, quilha com espinhos
    for a,h in((-36,-26),(-24,-35),(-10,-40),(5,-40),(18,-35)): c.f(f((a-5,h+7),(a+5,h+5),(a-7,h-11)),'pix',.7,3,False)
    m=c.f(f((-46,10),(-50,-6),(-40,-27),(-16,-40),(10,-40),(30,-28),(38,-4),(30,12),(-12,15)),'pix',.5,17)
    c.l(f((-46,0),(-14,5),(36,-2)),2,'pix',0,m); c.l(f((-3,-41),(-7,-18),(-4,6)),2,'pix',0,m); c.l(f((-1,-40),(-5,-18),(-2,5)),1.1,'pix',4,m)
    for a,b in((-32,-20),(-20,-22),(12,-20),(22,-14)): c.l(f((a,b-8),(a-3,b+3),(a-1,b+16)),1.5,'pix',1,m)
    c.flat(c.poly(f((-37,-20),(-22,-32),(-15,-32),(-31,-14)))&m,'pix',5); c.flat(c.ell(*u(12,-31),6,2.6)&m,'pix',5); c.l(f((-10,-33),(-16,-20)),1.4,'pix',4,m)
    # rachaduras com brasa por baixo
    for p in(((-34,-12),(-28,-8),(-22,-3),(-24,3)),((4,-22),(8,-14),(14,-8),(11,-2),(16,2)),((14,-8),(22,-11),(27,-6)),((-14,-24),(-19,-14),(-13,-8))): c.l(f(*p),2.2,'coal',0,m); c.l(f(*p),1.1,'fire',2,m)
    for k in range(11): a=-46+k*7.6; c.flat(c.poly(f((a,6),(a+3.4,6),(a+1.7,13)),False)&m,'fire',1 if k%2 else 2)
    for a,h in((-36,11),(-19,7),(2,12),(19,8)): pingo(c,*u(a,13),h+r*.3,2.8) if fim!=2 else None
    pernas(.2)
    # cabeca: farois, para-choque de dentes e chifre enorme
    h_=u(44,2); hx,hy=h_[0]+P['h'][0],h_[1]+P['h'][1]; v=giro(hx,hy,P['a']); j=giro(*v(0,8),P['a']+P['j']*1.6)
    c.f([j(-4,-2),j(10,0),j(20,-1),j(25,-9),j(25,3),j(14,8),j(0,7)],'st',-1.6,4); [c.f([j(d-2,0),j(d+2,0),j(d+.8,-8)],'bone',.4,1,False) for d in(6,12,18)]
    c.f([v(-13,-13),v(4,-16),v(16,-7),v(19,3),v(12,11),v(-4,13),v(-14,8)],'pix',.7,9)
    c.f([v(-2,-12),v(8,-14),v(22,-25),v(29,-42),v(23,-58),v(38,-44),v(37,-26),v(25,-10),v(14,-3)],'pix',.9,6); c.l([v(10,-13),v(26,-24),v(34,-41),v(29,-52)],1.4,'pix',5); [c.l([v(a,b),v(a+6,b+4)],1.4,'pix',1) for a,b in((14,-17),(21,-23),(26,-31))]
    c.f([v(2,5),v(21,1),v(25,6),v(20,11),v(1,11)],'st',-1.1,4); [c.f([v(d-2.2,9),v(d+2.2,9),v(d+.4,18)],'bone',.6,1,False) for d in(5,11,17,22)]
    c.f([v(-8,-13),v(3,-13),v(20,-5),v(20,3),v(8,2),v(-7,1)],'pix',-.4,4)
    for a,b,k in((1,-4,1.0),(13,-2.4,.8)):
        c.flat(c.poly([v(a-7*k,b-5*k),v(a+7*k,b-.6*k),v(a+5*k,b+4*k),v(a-4*k,b+3*k)],False),'coal',0)
        if i==5: xis(c,*v(a,b),2.6*k,'fire',2)
        else: c.flat(c.poly([v(a-5*k,b-2.8*k),v(a+6*k,b+.6*k),v(a+2.4*k,b+2.8*k),v(a-2.6*k,b+1.6*k)],False),'fire',2); c.flat(c.ell(*v(a+1*k,b+.8*k),2.1*k,1.2*k),'fire',4)
    c.l([v(-9,-11),v(5,-9),v(19,-3)],3,'pix',3); c.l([v(-9,-12.4),v(5,-10.4),v(19,-4.4)],1,'pix',5)
    return c.out()

# ---------- escaravelho blindado: tanque de sucata com tenazes ----------
def blindado(i):
    P=[dict(x=74,y=0,a=0,m=7,h=(0,0),r=0),dict(x=74,y=2,a=0,m=11,h=(0,1),r=3),dict(x=66,y=5,a=5,m=27,h=(-5,1),r=-5),dict(x=84,y=0,a=-6,m=0,h=(8,0),r=9),
       dict(x=82,y=4,a=3,m=5,h=(6,2),r=5),dict(x=64,y=-1,a=-11,m=24,h=(-4,-2),r=-7),dict(x=70,y=9,a=8,m=18,h=(1,7),r=0),dict(x=72,y=0,a=0,m=20,h=(0,2),r=0)]
    P=pose(P,i); fim=queda(i); c=T(236,152,14); x,y,r=P['x'],80+P['y'],P['r']; u=giro(x,y,P['a']); f=lambda *p:[u(*q) for q in p]
    if fim==2: c.af=vira(80,-7)
    def pernas(q):
        for a,j,p in((-34,-54,-62),(-6,-16,-24),(24,40,46)):
            s=u(a,16); z=10 if q<0 else 0
            if fim==2: pernao(c,s,(s[0]+(j-a)*.7+z,s[1]+20),(s[0]+(j-a)*.2+z,s[1]+32),'enf',q,6.4)
            else: pernao(c,s,(x+j+z-r*.3,y+14),(x+p+z,G-(3 if q<0 else 0)),'enf',q,7)
    pernas(-1)
    # escapamentos
    for a,b,h in((-46,-25,24),(-35,-36,20)):
        e=u(a,b); t=(e[0]-9,e[1]-h); c.limb(e,t,6,5,'ferr' if 'ferr' in R else 'st',.1); c.e(t[0],t[1],6.4,3.4,'st',.4,3); c.flat(c.ell(t[0],t[1]-.4,3.8,1.7),'coal',0)
        if fim<2: fumaca(c,t[0]-2,t[1]-6,3 if i in(2,3) else 2,r)
    m=c.f(f((-52,12),(-42,26),(0,31),(32,25),(42,10)),'enf',-.7,8); [c.l(f((a,16),(a+3,30)),2,'enf',0,m) for a in range(-38,36,10)]
    # espetos soldados no lombo
    for a,h in((-30,-39),(-14,-46),(4,-47),(21,-41),(34,-29)): c.f(f((a-6,h+8),(a+6,h+8),(a-5+a*.12,h-15)),'st',.4,4,False)
    m=c.f(f((-56,14),(-60,-4),(-49,-30),(-22,-46),(12,-46),(37,-30),(46,-4),(38,15),(-10,19)),'aca',.3,20)
    for a,b in((-38,-38),(-12,-47),(15,-46)): c.l(f((a-12,17),(a-9,-8),(a,b)),2.6,'aca',0,m); c.l(f((a-9,17),(a-6,-8),(a+3,b)),1.3,'aca',4,m)
    c.l(f((-58,4),(-10,9),(45,3)),2.4,'aca',1,m)
    pl=c.f(f((-52,-8),(-28,-14),(-25,7),(-54,8)),'enf',.4,6,False); pl|=c.f(f((-6,-38),(18,-36),(17,-15),(-8,-16)),'enf',.7,6,False); pl|=c.f(f((12,-8),(41,-11),(40,11),(11,13)),'enf',.2,6,False)
    for a,b in((-48,-5),(-31,-10),(-29,4),(-50,4),(-2,-34),(14,-33),(13,-19),(-4,-20),(16,-4),(37,-7),(36,8),(15,9)): c.e(*u(a,b),1.9,1.9,'st',1,1)
    for p in(((-44,-2),(-38,2),(-34,-3)),((2,-31),(8,-26),(6,-21)),((22,0),(29,4))): c.l(f(*p),1.4,'enf',0)
    g=u(-29,-25); c.f([(g[0],g[1]-9),(g[0]+8,g[1]+6),(g[0]-8,g[1]+6)],'ama',.6,4,False); c.l([(g[0],g[1]-4),(g[0],g[1]+1)],2,'coal',0); c.px(g[0],g[1]+4,'coal',0)
    if fim!=2: [pingo(c,*u(a,17),h+r*.3,2.6) for a,h in((-44,9),(-18,13),(6,8),(28,12))]
    pernas(.1)
    # cabeca com viseira de solda e tenazes gigantes
    h_=u(50,2); hx,hy=h_[0]+P['h'][0],h_[1]+P['h'][1]; k=P['m']
    def tenaz(z,q):
        g=P['a']+z*(k*1.05)+(-4 if z<0 else 4); t=giro(hx+8,hy+6+z*5,g); s=lambda d,e:t(d,e*z)
        c.f([s(-6,-5),s(10,9),s(30,13),s(48,6),s(56,-6),s(46,0),s(38,-1),s(35,3),s(29,0),s(26,4),s(19,-1),s(8,-4)],'st',q,6); c.l([s(8,6),s(29,10),s(46,4)],1.4,'st',5 if q>0 else 3); c.e(*s(0,0),6,6,'enf',q,4); c.e(*s(0,0),2.2,2.2,'st',1,1)
    tenaz(-1,-.7)
    c.f([(hx-15,hy-17),(hx+3,hy-19),(hx+16,hy-7),(hx+17,hy+9),(hx+3,hy+18),(hx-15,hy+13)],'aca',.4,10); c.f([(hx-11,hy-17),(hx-3,hy-33),(hx+3,hy-18)],'st',.5,4,False)
    c.f([(hx-6,hy-10),(hx+17,hy-7),(hx+19,hy+3),(hx-6,hy+2)],'coal',.7,4,False)
    if i==5: xis(c,hx+2,hy-4,3,'fire',3); xis(c,hx+11,hy-3,2.6,'fire',3)
    else: c.l([(hx-3,hy-5),(hx+15,hy-2.6)],4.6,'fire',1); c.l([(hx-1,hy-4.6),(hx+14,hy-2.6)],2.4,'fire',3); c.l([(hx+3,hy-4.2),(hx+11,hy-3)],1.2,'fire',5)
    for d in(0,6,12): c.l([(hx+d,hy+7),(hx+d,hy+13)],1.8,'coal',0)
    tenaz(1,.6)
    return c.out()

# ---------- minhoca de graxa: garganta de dentes que sai do oleo ----------
def goela(c,x,y,a,b,i,k=1.0,lin='ros',petalas=0,r='ver'):
    """boca redonda; b = abertura"""
    u=giro(x,y,a,k); ex,ey=6+b*.5,11+b*.55
    def presa(g):
        g=math.radians(g); C_,S_=math.cos(g),math.sin(g); b_=(C_*(ex+1),S_*(ey+2)); z=giro(*u(*b_),a,k); h=9+b*.12
        c.e(*z(C_*2,S_*2),8.4*k,7.4*k,r,.1 if S_<.3 else -.5,5); tubo(c,[z(0,0),z(C_*h+2,S_*h),z(C_*h+13,S_*(h+3)),z(C_*h*.4+25,S_*h*.35)],5.4*k,.9,'bone',.4 if S_<.3 else -.3,4)
    if petalas: [presa(g) for g in(-125,-62,62,125)]
    c.e(x,y,(ex+4)*k,(ey+4)*k,r,.9,4,math.radians(a)); c.flat(c.ell(x,y,ex*k,ey*k,math.radians(a)),'crm',0)
    for z,n,l in((1,14,.42),(.62,10,.4)):
        for t in range(n):
            g=math.radians(t*360/n+z*20); w=math.radians(360/n*.36); p=lambda s,h:u(math.cos(h)*ex*s,math.sin(h)*ey*s); c.flat(c.poly([p(z,g-w),p(z-l,g),p(z,g+w)],False),'bone',4 if z==1 else 2)
def minhoca(i):
    P=[dict(p=[(56,128),(44,98),(54,66),(74,44),(96,46)],b=8,s=0,g=0),dict(p=[(56,128),(43,99),(53,69),(74,47),(97,50)],b=11,s=3,g=0),dict(p=[(56,128),(44,102),(38,72),(46,42),(66,32)],b=3,s=-6,g=0),
       dict(p=[(58,128),(54,98),(70,72),(94,66),(120,78)],b=20,s=9,g=1),dict(p=[(58,128),(52,100),(68,80),(92,76),(114,86)],b=12,s=5,g=.6),dict(p=[(56,128),(40,102),(34,74),(42,48),(58,38)],b=13,s=-8,g=0),
       dict(p=[(56,128),(48,106),(62,88),(84,84),(106,93)],b=9,s=2,g=0),dict(p=[(48,128),(40,114),(66,108),(96,108),(124,111)],b=11,s=0,g=0)]
    P=pose(P,i); fim=queda(i); c=T(208,148,16); s=P['s']; poca(c,60,52,G-2)
    corpo_anel(c,[(16,130),(10,112),(17,98),(8,88+s*.6)],10,3,'ver',3,-.7); c.f([(5,90+s*.6),(11,90+s*.6),(6,76+s)],'bone',.2,2,False)
    p=corpo_anel(c,P['p'],22,17,'ver',4); n=len(p)
    for k in range(2,n-4,4):       # ferroes no lombo e barriga clara
        a=math.degrees(math.atan2(p[k+1][1]-p[k][1],p[k+1][0]-p[k][0])); w=22-5*k/n; q=giro(*p[k],a); c.f([q(-5,-w+2),q(5,-w+2),q(-5,-w-11)],'bone',.1,3,False); c.l([q(1,w*.35),q(2,w*.85)],2.4,'ver',4)
    for k in(6,14,21):
        if k<n-5: a=math.degrees(math.atan2(p[k+1][1]-p[k][1],p[k+1][0]-p[k][0])); q=giro(*p[k],a); m=c.f([q(-9,-20),q(7,-21),q(10,-10),q(5,-3),q(3,5),q(0,-4),q(-4,-1),q(-6,9),q(-9,-3)],'pix',.5,5); c.l([q(-6,-15),q(4,-16)],1.4,'pix',5,m)
    (hx,hy),(qx,qy)=p[-1],p[-7]; a=math.degrees(math.atan2(hy-qy,hx-qx))*.8; u=giro(hx,hy,a)
    c.f([u(-14,-19),u(2,-22),u(14,-17),u(18,0),u(14,17),u(0,22),u(-14,18)],'ver',.5,14)
    for d,e in((-8,-22),(3,-24)): c.f([u(d-4,e+5),u(d+4,e+5),u(d-7,e-13)],'bone',.4,3,False)
    c.f([u(-13,-17),u(2,-21),u(0,-32),u(-8,-31)],'enf',.6,5); c.f([u(-6,-31),u(-1.4,-32),u(-3,-45),u(-6,-44)],'enf',.8,2,False)      # funil enferrujado
    goela(c,*u(13,2),a,P['b'],i)
    for d,e,k in((-3,-11,3),(5,-15,2.4),(-7,-3,2.2)): olho_mau(c,*u(d,e),k,i,'ama',0)
    if fim<2:
        for d,h in((6,12),(12,17)): pingo(c,*u(d,18+P['b']*.3),h+s*.4,2.4)
    if P['g']>.4:
        for k in range(7): z=u(30+k*7*P['g'],2+k*k*.45); c.e(*z,7.4-k*.7,6-k*.55,'pix',.8,4); c.px(z[0]-1.6,z[1]-2,'pix',5)
    m=c.f([(8,G+1),(22,G-6),(40,G-4),(58,G-7),(80,G-4),(98,G-5),(112,G+1)],'pix',.3,3); c.l([(26,G-3),(42,G-2)],1.4,'pix',5,m); c.l([(70,G-3),(86,G-2)],1.2,'pix',4,m)
    return corta_chao(c.out(),144)

# ---------- diabrete da brasa: frentista do inferno ----------
def asa_couro(c,x,y,ab,q,k=1.0,r='dia'):
    """ab = -1 fechada ... 1 aberta"""
    u=giro(x,y,-18*ab,k); T_=[(-14,-34-14*ab),(-40-6*ab,-40-12*ab),(-58-6*ab,-20-6*ab),(-56-4*ab,6),(-38,18)]
    m=c.f([u(0,2),u(-6,-16),u(*T_[0]),u(-28,-30-9*ab),u(*T_[1]),u(-42,-22-4*ab),u(*T_[2]),u(-42,-6),u(*T_[3]),u(-32,4),u(*T_[4]),u(-14,10)],'crm',q,6)
    for t in T_[1:]: c.l([u(-10,-18),u((t[0]-10)/2-3,(t[1]-18)/2-4),u(*t)],1.8,r,2 if q<0 else 3)
    c.limb(u(0,0),u(-10,-20),3.4*k,2.8*k,r,q+.4); c.f([u(-12,-18),u(-7,-20),u(-11,-31)],'bone',.4,2,False)
def fosforao(c,x,y,a,f,s):
    u=giro(x,y,a); c.f([u(-40,-3),u(46,-3),u(46,3),u(-40,3)],'fx',.5,4,False); c.l([u(-38,-1.4),u(44,-1.4)],1.1,'fx',5); [c.l([u(d,-2),u(d+4,1)],1,'fx',1) for d in(-28,-12,12,30)]; c.f([u(32,-3),u(46,-3),u(46,3),u(36,2)],'coal',1,2)
    t=u(51,0); f>.1 and fogo(c,t[0],t[1]+7,34*f,12*f+2,s); c.e(*t,8,6.4,'crm',.8,5,math.radians(a)); c.flat(c.ell(t[0]-2,t[1]-2,2.4,1.8),'fire',3)
def diabrete(i):
    P=[dict(x=74,y=0,l=2,m=(26,14),a=-66,n=(-18,17),p=(14,-13),f=.8,j=5,w=.2,s=-4,g=0),dict(x=74,y=-1,l=2,m=(26,15),a=-64,n=(-18,18),p=(14,-13),f=1.0,j=7,w=.5,s=4,g=0),
       dict(x=66,y=4,l=-8,m=(-8,-20),a=-140,n=(24,6),p=(18,-17),f=1.1,j=12,w=.9,s=7,g=0),dict(x=84,y=-2,l=16,m=(31,4),a=8,n=(-22,-8),p=(24,-26),f=1.35,j=20,w=1,s=-12,g=0),
       dict(x=82,y=5,l=13,m=(29,12),a=22,n=(-20,6),p=(22,-23),f=1.1,j=11,w=.5,s=-8,g=0),dict(x=64,y=0,l=-12,m=(22,8),a=-86,n=(-22,-6),p=(9,-17),f=.45,j=17,w=.8,s=8,g=0),
       dict(x=70,y=15,l=9,m=(24,20),a=-60,n=(-12,24),p=(17,-18),f=.3,j=12,w=-.4,s=2,g=0),dict(x=70,y=0,l=0,m=(22,18),a=-74,n=(-18,14),p=(11,-9),f=0,j=14,w=-.6,s=0,g=0)]
    P=pose(P,i); fim=queda(i); c=T(236,164,32); x,y,l,s=P['x'],P['y'],P['l'],P['s']; q=(x,86+y); o=(x+l*.8,60+y); hx,hy=o[0]+9+l*.3,o[1]-24
    if fim==2: c.af=tomba(x,G,-86,50,-14)
    M=(o[0]+P['m'][0],o[1]+P['m'][1]); N=(o[0]+P['n'][0],o[1]+P['n'][1])
    asa_couro(c,o[0]+3,o[1]-5,P['w'],-1.2,.92)
    t=curva4([(q[0]-6,q[1]+4),(q[0]-24,q[1]+12),(q[0]-38,q[1]+2),(q[0]-34,q[1]-16+s)]); tubo(c,t,4,1.8,'dia',-.2,3); e=t[-1]; c.f([(e[0]-8,e[1]+3),(e[0]+1,e[1]-15),(e[0]+9,e[1]+2),(e[0]+1,e[1]-2)],'dia',.6,3)
    asa_couro(c,o[0]-8,o[1]-4,P['w'],.1,1.0)
    sh=(o[0]-11,o[1]-4); e=((sh[0]+N[0])/2-6,(sh[1]+N[1])/2+4); c.limb(sh,e,5.6,4.6,'dia',-1); c.limb(e,N,4.8,3.6,'dia',-.9); dedos(c,N,70,'dia',-.6,.95)
    def perna(d,k):
        a_=(q[0]+(5 if k<0 else -5),q[1]+3); jo=(q[0]+d*.8+9,q[1]+14); ca=(q[0]+d-4,G-12); c.limb(a_,jo,8.4,6,'dia',k); c.limb(jo,ca,5.6,4,'dia',k); c.limb(ca,(q[0]+d+1,G-4),4,4,'dia',k); c.f([(q[0]+d-6,G),(q[0]+d-5,G-7),(q[0]+d+5,G-7),(q[0]+d+12,G)],'coal',k*.4+1.2,3); c.l([(q[0]+d+4,G-5),(q[0]+d+5,G)],1.2,'coal',0)
    perna(P['p'][0],-1.1); perna(P['p'][1],.1)
    m=c.f([(o[0]-15,o[1]-9),(o[0]-3,o[1]-13),(o[0]+11,o[1]-11),(o[0]+15,o[1]-2),(o[0]+11,o[1]+10),(q[0]+8,q[1]-6),(q[0]+9,q[1]+3),(q[0]-9,q[1]+3),(q[0]-8,q[1]-7),(o[0]-14,o[1]+7)],'dia',.2,11)
    c.l([(o[0]+3,o[1]-9),(o[0]+3,o[1]+10),(q[0]+2,q[1]-3)],1.3,'dia',1,m); c.l([(o[0]-9,o[1]+3),(o[0]-1,o[1]+5),(o[0]+3,o[1]+2),(o[0]+11,o[1]+4)],1.5,'dia',1,m); [c.l([(q[0]-5,q[1]-14+k*5),(q[0]+7,q[1]-15+k*5)],1.1,'dia',1,m) for k in range(2)]
    # macacao de frentista em trapos
    c.f([(q[0]-11,q[1]-5),(q[0]+10,q[1]-6),(q[0]+14-s*.2,q[1]+16),(q[0]+7,q[1]+11),(q[0]+3-s*.3,q[1]+20),(q[0]-3,q[1]+11),(q[0]-9-s*.2,q[1]+18),(q[0]-14,q[1]+9)],'uni',.3,6); c.l([(q[0]-8,q[1]-4),(o[0]-9,o[1]-8)],3.4,'uni',3); c.l([(q[0]-11,q[1]-4),(q[0]+10,q[1]-5)],3,'lea',2); c.e(q[0]+1,q[1]-4,2.6,2.4,'lat2',.8,2); c.f([(q[0]-9,q[1]-12),(q[0]-2,q[1]-12),(q[0]-2,q[1]-7),(q[0]-9,q[1]-7)],'pap',.5,2,False)
    # cabeca: juba de fogo, chifres de carneiro bravo
    if fim<2: fogo(c,hx-6,hy+2,46+s*.4,16,-9+s*.6); fogo(c,hx-13,hy+9,26,10,-12+s*.5)
    c.limb((o[0]+2,o[1]-8),(hx-2,hy+5),6,6,'dia',-.4); u=giro(hx,hy,l*.35); v=giro(*u(-3,7),l*.35+P['j'])
    c.f([u(5,-10),u(12,-9),u(20,-22),u(16,-37),u(28,-24),u(25,-10),u(13,-1)],'bone',-.4,4)
    c.flat(c.poly([u(0,5),u(16,4),v(16,3),v(2,5)],False),'coal',0); c.f([v(-6,-3),v(2,4),v(9,4),v(16,0),v(17,6),v(9,13),v(2,10),v(-6,5)],'dia',-.1,5); [c.f([v(d-1.7,4),v(d+1.7,4),v(d,-2.4)],'bone',1,1,False) for d in(5,9.5,14)]
    c.f([u(-9,-2),u(-25,-13),u(-20,2),u(-9,6)],'dia',.1,4)
    f=c.f([u(-13,-5),u(-7,-14),u(4,-16),u(13,-10),u(16,-2),u(20,4),u(15,7),u(2,8),u(-8,9),u(-13,4)],'dia',.6,10); [c.f([u(d-1.6,6.6),u(d+1.6,6.4),u(d,12.4)],'bone',1.1,1,False) for d in(4,8,12,15.6)]
    c.f([u(-8,-11),u(1,-15),u(-2,-26),u(-14,-36),u(-28,-32),u(-31,-20),u(-24,-26),u(-14,-25)],'bone',.5,6); [c.l([u(a,b),u(a+3,b+6)],1.2,'bone',1) for a,b in((-9,-24),(-15,-31),(-22,-32))]
    olho_mau(c,*u(2,-4),3.8,i,'faro',.6); olho_mau(c,*u(12,-3.6),3,i,'faro',-2.4); c.px(*u(18,2.6),'coal',0)
    if i==2 : s2=(o[0]-4,o[1]-8)
    else: s2=(o[0]+10,o[1]-5)
    fosforao(c,*M,P['a'],P['f'],s); e=((s2[0]+M[0])/2-2,(s2[1]+M[1])/2+7); c.limb(s2,e,6.4,5,'dia',.3); c.limb(e,M,5.2,4,'dia',.5); c.e(*e,3,3,'dia',.8,2); dedos(c,M,P['a']+90,'dia',.8,1.05,False)
    return c.out()

# ---------- boi de carga: estivador de tres metros ----------
def boi(i):
    P=[dict(x=80,y=0,l=8,h=(0,0),b=(-12,-32,-14),n=(28,26),p=(19,-19),j=4,r=0),dict(x=80,y=2,l=8,h=(0,1.6),b=(-12,-30,-13),n=(28,29),p=(19,-19),j=6,r=3),
       dict(x=72,y=5,l=-4,h=(-3,3),b=(-16,-50,-30),n=(14,-34),p=(22,-22),j=12,r=-6),dict(x=76,y=6,l=18,h=(-3,-3),b=(66,26,62),n=(38,20),p=(28,-30),j=20,r=10),
       dict(x=76,y=6,l=15,h=(-2,0),b=(58,38,78),n=(36,30),p=(25,-27),j=10,r=6),dict(x=70,y=0,l=-9,h=(-6,-4),b=(-20,-28,-40),n=(20,10),p=(14,-21),j=17,r=-8),
       dict(x=78,y=16,l=13,h=(4,10),b=(-6,-24,4),n=(26,30),p=(21,-20),j=12,r=2),dict(x=78,y=0,l=0,h=(0,4),b=(-26,-22,-24),n=(24,24),p=(13,-12),j=14,r=0)]
    P=pose(P,i); fim=queda(i); c=T(256,176,28,1.02); x,y,l,r=P['x'],P['y'],P['l'],P['r']; q=(x,82+y); o=(x+l*.8,50+y); hx,hy=o[0]+25+P['h'][0]+l*.2,o[1]-14+P['h'][1]; b=(o[0]+P['b'][0],o[1]+P['b'][1]); ba=P['b'][2]; N=(o[0]+P['n'][0],o[1]+P['n'][1])
    if fim==2: c.af=tomba(x,G,-84,52,-20)
    frente=i in(3,4)
    def barrilao():
        u=giro(*b,ba); m=c.f([u(-29,-18),u(-15,-21),u(15,-21),u(29,-18),u(29,18),u(15,21),u(-15,21),u(-29,18)],'liv' if 'liv' in R else 'crm',.2,15)
        for d in(-27,-10,10,27): c.l([u(d,-20),u(d,20)],3,'liv' if 'liv' in R else 'crm',1,m); c.l([u(d-2,-20),u(d-2,20)],1.2,'liv' if 'liv' in R else 'crm',4,m)
        c.flat(c.poly([u(-8,-11),u(8,-11),u(8,11),u(-8,11)],False)&m,'ama',3); c.flat(c.poly([u(0,-7),u(5,2),u(0,7),u(-5,2)])&m,'coal',0); c.flat(c.poly([u(-26,8),u(-13,4),u(-14,16),u(-24,18)])&m,'enf',2); c.l([u(17,-13),u(24,-9),u(20,-3)],1.6,'coal',0,m)
        if fim<2: z=u(26,16); pingo(c,z[0],z[1],9+r*.4,2.6)
    c.l(curva4([(q[0]-14,q[1]),(q[0]-34,q[1]+6),(q[0]-38,q[1]+20),(q[0]-45+r*.4,q[1]+26)]),3,'cou',2); c.f([(q[0]-48+r*.4,q[1]+22),(q[0]-41+r*.4,q[1]+24),(q[0]-43+r*.5,q[1]+36),(q[0]-51+r*.5,q[1]+32)],'coal',1,4)
    # braco de tras
    s=(o[0]+15,o[1]-6); z=N if not frente else giro(*b,ba)(-10,-20); e=((s[0]+z[0])/2+8,(s[1]+z[1])/2+6); c.limb(s,e,11,9,'cou',-1.2); c.limb(e,z,9.4,7.4,'cou',-1.1); c.e(*z,8,7,'lea',-.2,5)
    def perna(d,k):
        a_=(q[0]+(8 if k<0 else -8),q[1]+3); jo=(q[0]+d+7,q[1]+18); ca=(q[0]+d-4,G-13); c.limb(a_,jo,14,10,'jean',k); c.f([(jo[0]-9,jo[1]-3),(jo[0]+9,jo[1]-4),(jo[0]+5,jo[1]+10),(jo[0]+1,jo[1]+5),(jo[0]-3,jo[1]+12),(jo[0]-8,jo[1]+6)],'jean',k,4); c.limb((jo[0]-1,jo[1]+5),ca,8,6.4,'cou',k); c.limb(ca,(q[0]+d,G-6),6.6,6,'cou',k)
        c.f([(q[0]+d-9,G),(q[0]+d-7,G-10),(q[0]+d+7,G-10),(q[0]+d+14,G)],'coal',k*.4+1.2,5); c.l([(q[0]+d+5,G-8),(q[0]+d+6,G)],1.6,'coal',0)
    perna(P['p'][0],-1.1); perna(P['p'][1],.1)
    m=c.f([(q[0]-15,q[1]+5),(q[0]-17,q[1]-10),(o[0]-29,o[1]+2),(o[0]-26,o[1]-14),(o[0]-8,o[1]-23),(o[0]+14,o[1]-19),(o[0]+26,o[1]-6),(o[0]+22,o[1]+11),(q[0]+15,q[1]-9),(q[0]+15,q[1]+5)],'cou',.2,20)
    c.l([(o[0]+10,o[1]-10),(o[0]+9,o[1]+14),(q[0]+4,q[1])],1.6,'cou',1,m); c.l([(o[0]-2,o[1]+10),(o[0]+9,o[1]+13),(o[0]+21,o[1]+7)],2,'cou',1,m); [c.l([(q[0]-4,q[1]-14+k*6),(q[0]+12,q[1]-15+k*6)],1.4,'cou',1,m) for k in range(2)]
    # colete refletivo rasgado e corrente
    v=c.f([(o[0]-28,o[1]-6),(o[0]-14,o[1]-21),(o[0]-2,o[1]-20),(o[0]+1,o[1]-2),(q[0]-3,q[1]-9),(q[0]-5,q[1]+1),(q[0]-10,q[1]-4),(q[0]-15,q[1]+3),(q[0]-17,q[1]-9),(o[0]-28,o[1]+4)],'moc',.4,12); c.l([(o[0]-29,o[1]+8),(o[0]-1,o[1]+12)],5,'ama',5,v); c.l([(o[0]-17,o[1]-18),(o[0]-13,o[1]+10)],4,'ama',4,v)
    c.f([(o[0]+17,o[1]-16),(o[0]+27,o[1]-6),(o[0]+23,o[1]+10),(o[0]+19,o[1]+6),(o[0]+17,o[1]+13)],'moc',0,5)
    corrente(c,curva4([(o[0]-18,o[1]-14),(o[0]-3,o[1]+13),(q[0]+13,q[1]-6)]))
    c.f([(q[0]-17,q[1]-3),(q[0]+16,q[1]-4),(q[0]+17,q[1]+9),(q[0]+2,q[1]+13),(q[0]-18,q[1]+10)],'jean',.2,8); c.l([(q[0]-17,q[1]-2),(q[0]+16,q[1]-3)],5,'lea',2); c.f([(q[0]-3,q[1]-7),(q[0]+7,q[1]-7),(q[0]+7,q[1]+2),(q[0]-3,q[1]+2)],'lat2',.4,3,False)
    if not frente: barrilao()
    # cabeca baixa, chifres enormes, capacete rachado
    c.f([(o[0]+2,o[1]-20),(hx-6,hy-14),(hx+3,hy+11),(o[0]+20,o[1]+4)],'cou',-.1,11); u=giro(hx,hy,l*.4+4); w=giro(*u(3,9),l*.4+4+P['j'])
    c.f([u(4,-13),u(13,-15),u(31,-19),u(41,-36),u(36,-52),u(50,-37),u(43,-14),u(24,-5),u(10,-6)],'bone',-.6,6)
    c.flat(c.poly([u(2,8),u(27,11),w(24,3),w(4,4)],False),'coal',0); c.f([w(-6,-3),w(4,4),w(16,4),w(25,1),w(26,8),w(14,13),w(2,10)],'cou',-.3,5); [c.f([w(d-2,4),w(d+2,4),w(d,-1.6)],'bone',.8,1,False) for d in(8,13,18,22)]
    c.f([u(-13,-3),u(-31,-9+r*.3),u(-29,2),u(-12,6)],'cou',-.1,4)
    f=c.f([u(-14,-8),u(-4,-16),u(9,-13),u(18,-3),u(29,0),u(32,9),u(26,14),u(10,11),u(-4,12),u(-13,6)],'cou',.6,12); c.f([u(17,0),u(28,0),u(33,8),u(27,14),u(16,12)],'ver',1.4,6); c.flat(c.ell(*u(28,6),2.4,1.8),'coal',0); c.flat(c.ell(*u(21,5.4),1.8,1.4),'coal',0)
    for t in range(14): z=u(27+math.cos(t*.45)*6,14+math.sin(t*.45)*7); c.e(*z,1.7,1.7,'lat2',.7,1)
    if fim<2 and i in(2,3,0,1): [c.e(*u(38+k*6,5+k*2),(3.6-k)*(1 if i>1 else .8),(3-k*.8),'st',1.1,2) for k in range(3 if i>1 else 1)]
    olho_mau(c,*u(6,-3),4,i,'brs',1.4); c.l([u(-3,-10),u(12,-5)],3,'cou',1)
    m=c.f([u(-17,-10),u(-14,-22),u(-2,-28),u(9,-24),u(14,-12),u(0,-15)],'ama',.2,9); c.f([u(-18,-9),u(0,-15),u(20,-11),u(19,-7),u(0,-10),u(-16,-5)],'ama',-.6,3); c.l([u(-3,-28),u(0,-15)],3,'ama',4,m); c.l([u(6,-24),u(3,-19),u(7,-16)],1.4,'coal',0,m)
    c.f([u(-9,-13),u(1,-17),u(4,-29),u(-3,-46),u(-20,-57),u(-7,-55),u(9,-42),u(15,-26),u(9,-13)],'bone',.5,7); [c.l([u(a,d),u(a+7,d-2)],1.4,'bone',1) for a,d in((2,-23),(1,-32),(-4,-41))]
    # braco da frente
    if frente: barrilao(); z=giro(*b,ba)(-4,20) 
    else: z=giro(*b,ba)(13,16) if i!=5 else (o[0]+10,o[1]+16)
    s=(o[0]-16,o[1]-6); e=((s[0]+z[0])/2+(-13 if not frente else -2),(s[1]+z[1])/2+(12 if not frente else 9)); c.limb(s,e,13,11,'cou',.3); c.limb(e,z,11,8.4,'cou',.5); c.l([(e[0]-5,e[1]-3),(e[0]+2,e[1]-6)],1.5,'cou',5)
    g=giro(*z,math.degrees(math.atan2(z[1]-e[1],z[0]-e[0]))); c.f([g(-12,-9),g(-4,-9),g(-4,9),g(-12,9)],'lea',.6,4,False); c.e(*z,9,8,'lea',1,6); [c.l([g(2,d),g(8,d)],2,'lea',4) for d in(-4,0,4)]
    return c.out()

# ---------- verme da refinaria (chefe) ----------
def verme(i):
    P=[dict(p=[(84,176),(56,132),(56,84),(88,48),(128,52)],b=14,s=0,g=0),dict(p=[(84,176),(55,133),(55,87),(88,52),(129,58)],b=18,s=4,g=0),dict(p=[(84,176),(60,136),(48,94),(60,60),(94,50)],b=7,s=-7,g=0),
       dict(p=[(88,176),(72,130),(84,86),(118,68),(160,86)],b=32,s=11,g=1),dict(p=[(88,176),(70,132),(84,96),(118,82),(154,98)],b=20,s=7,g=.6),dict(p=[(84,176),(56,138),(44,98),(52,64),(82,56)],b=24,s=-10,g=0),
       dict(p=[(84,176),(62,140),(76,108),(110,102),(144,118)],b=16,s=3,g=0),dict(p=[(70,176),(60,154),(94,142),(134,142),(174,147)],b=20,s=0,g=0)]
    P=pose(P,i); fim=queda(i); c=S(280,188); c.g=(22,28.5,.92); s=P['s']; B=169
    m=c.f([(6,B+1),(26,B-9),(70,B-7),(130,B-11),(200,B-7),(244,B-9),(262,B+1)],'pix',.1,4)
    # voltas do corpo ao longe
    corpo_anel(c,[(186,184),(192,150),(214,138),(234,150+s*.4),(240,184)],19,13,'car',4,-.9); corpo_anel(c,[(18,184),(12,158),(18,142),(8,126+s)],13,4,'car',3,-.8); c.f([(3,130+s),(14,130+s),(6,106+s*1.6)],'bone',.1,3,False)
    p=corpo_anel(c,P['p'],38,30,'car',4); n=len(p); ang=lambda k:math.degrees(math.atan2(p[k+1][1]-p[k][1],p[k+1][0]-p[k][0])); larg=lambda k:38-8*k/n
    for k in range(2,n-5,4):
        q=giro(*p[k],ang(k)); w=larg(k); c.f([q(-8,-w+3),q(8,-w+3),q(-9,-w-17)],'bone',0,5,False); c.l([q(0,w*.3),q(2,w*.9)],3,'car',4); c.l([q(4,-w*.8),q(6,-w*.2)],1.6,'car',1)
    # braçadeiras de cano rebitadas, remendo e cano que solta vapor
    for k in(5,14,22):
        if k<n-6:
            q=giro(*p[k],ang(k)); w=larg(k)+1; A_,M_,B_=q(0,-w),q(9,0),q(0,w); c.l(curva4([A_,M_,B_]),10,'st',1); c.l(curva4([A_,M_,B_]),6,'st',3); c.l(curva4([q(-2,-w),q(7,0),q(-2,w)]),1.8,'st',5); [c.e(*q(9-abs(d)**2*8.4,d*w),2.7,2.7,'enf',1,2) for d in(-.8,-.4,0,.4,.8)]
    k=10; q=giro(*p[k],ang(k)); v=q(0,-4); [c.l([v,pol(*v,45+t*90+s*7,16)],3.6,'liv',2) for t in range(4)]; [c.e(*pol(*v,t*15+s*7,16.5),3,3,'liv',.7,2) for t in range(24)]; c.e(*v,5,5,'lat2',.4,4)
    if fim<2: [pingo(c,p[k][0]+d,p[k][1]+22,h+s*.6,4) for k,d,h in((8,18,16),(17,14,22))]
    for k in(18,):
        q=giro(*p[k],ang(k)); m=c.f([q(-10,2),q(-2,0),q(-1,15),q(-10,16)],'enf',.6,4,False); [c.e(*q(a,b),1.4,1.4,'st',1,1) for a,b in((-8,4),(-4,3),(-3,13),(-8,14))]
    (hx,hy),(qx,qy)=p[-1],p[-8]; a=math.degrees(math.atan2(hy-qy,hx-qx))*.8; u=giro(hx,hy,a)
    # chamine da refinaria na cabeca
    for d,h in((-22,30),(-9,24)):
        t=u(d,-28-h); c.limb(u(d+2,-24),t,6.5,5.4,'st',.1); w=giro(*t,a); c.f([w(-8,-3),w(8,-3),w(8,3),w(-8,3)],'st',.6,3,False); c.l([u(d-5,-36),u(d+8,-36)],3,'enf',3)
        if fim<2 and i!=5: fogo(c,t[0],t[1]-1,(30 if i in(2,3,4) else 19)+s*.5,8,-7-s*.5)
    c.f([u(-26,-30),u(0,-35),u(20,-27),u(28,0),u(20,27),u(0,35),u(-26,30)],'car',.5,22); [c.l([u(d,-31),u(d+7,-12),u(d+7,12),u(d,30)],2,'car',1,c.a) for d in(-16,-5)]
    goela(c,*u(21,2),a,P['b'],i,1.18,petalas=7,r='car')
    z=u(21,3); c.flat(c.ell(*z,3+P['b']*.12,4+P['b']*.2),'fire',2); c.flat(c.ell(*z,1.8+P['b']*.07,2.4+P['b']*.12),'fire',4)
    for d,e,k in((-8,-21,5),(3,-26,3.8),(-15,-10,3.6),(-20,-22,3)): olho_mau(c,*u(d,e),k,i,'ama',.4)
    if P['g']>.4:
        for k in range(8): z=u(44+k*9*P['g'],4+k*k*.8); c.e(*z,11-k*.9,9-k*.7,'pix',.8,5); c.flat(c.ell(z[0]-3,z[1]-3,2,1.2),'pix',5)
    m=c.f([(8,B+3),(28,B-8),(48,B-5),(78,B-10),(116,B-6),(146,B-9),(186,B-6),(222,B-9),(246,B-5),(260,B+3)],'pix',.4,4); [c.l([(d,B-3),(d+20,B-2)],2,'pix',5 if k%2 else 4,m) for k,d in enumerate((30,84,150,212))]
    return corta_chao(c.out(),184)

NOVOS={'besouro_de_betume':besouro,'escaravelho_blindado':blindado,'minhoca_de_graxa':minhoca,'diabrete_da_brasa':diabrete,'boi_de_carga':boi,'verme_da_refinaria':verme}
QUENTE={'pix':hexs('260810 5e1a18 a8381c e2662a ffa24a ffe6a0')}; QUENTE2={'aca':hexs('3a1018 7a2420 b8462a e4743a ffab5c ffe2a4')}
NOVOS['besouro_quente']=com(QUENTE,besouro); NOVOS['escaravelho_quente']=com(QUENTE2,blindado)
TEMPOS={'besouro_de_betume':tempos(1.3,(0,0,2,.5)),'escaravelho_blindado':tempos(1.3,(0,0,2,.5)),'minhoca_de_graxa':tempos(1.6,(0,0,2,.5)),'diabrete_da_brasa':tempos(1.4,(0,0,2,.12)),'boi_de_carga':tempos(1.5,(0,0,2,.4)),'verme_da_refinaria':tempos(1.6,(0,0,2,.5))}
TEMPOS['besouro_quente']=TEMPOS['besouro_de_betume']; TEMPOS['escaravelho_quente']=TEMPOS['escaravelho_blindado']
def um(t):
    n,k=t; q=TEMPOS[n][k]; r=NOVOS[n](q); return corta_chao(r,r.height-4) if queda(q) else r
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); tarefas=[(n,k) for n in NOVOS for k in range(12)]
    with ProcessPoolExecutor(6) as e: prontos=dict(zip(tarefas,e.map(um,tarefas)))
    for n in NOVOS:
        w,h=prontos[n,0].size; b=Image.new('RGBA',(w*12,h)); [b.paste(prontos[n,k],(k*w,0)) for k in range(12)]; b.save(f'{saida}/{n}.png')
