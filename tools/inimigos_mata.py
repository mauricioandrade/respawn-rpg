"""Lodo Devorador, Corvo Carniceiro e Javali Flagelo, da regiao 1.
12 quadros cada (ver tools/quadros.py), virados para a direita, pe a 4 px da borda de baixo.
Uso: python3 tools/inimigos_mata.py [pasta de saida]"""
import os,sys
from inimigos import *
from mitologicos import giro,curva4,xis
R.update({
 'lod':hexs('060f0e 0e1f1b 183128 284a34 42693e 74944c'),
 'mgs':hexs('0c140e 1a2816 2c3f1e 455a28 667a36 92a04c'),
 'crn':hexs('06060c 10101a 1c1d2c 2e3146 4a5070 7c86a8'),
 'oso':hexs('241814 4c382c 7e6448 b09468 d8c494 f6ecc8'),
 'jv': hexs('0e0908 21130f 3a2219 583626 7d5238 aa7a54'),
 'pdr':hexs('14161c 262a32 3e444c 5e666a 868e8c b4bab0'),
 'veneno':hexs('2c5a10 5c9c18 9cdc30 d8ff6c f8ffd0 ffffff'),
 'sang':hexs('2a0610 500c18 841a20 b8302a e4583c ff9a6c'),
})
C=lambda a:math.cos(math.radians(a)); Z=lambda a:math.sin(math.radians(a))
def dente(c,a,b,w,q=.5,r='oso'):
    """dente de a (raiz) ate b (ponta)"""
    d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/d*w,(b[0]-a[0])/d*w
    c.f([(a[0]+nx,a[1]+ny),b,(a[0]-nx,a[1]-ny)],r,q,2,False)
def brasa(c,x,y,w,h,r,a=0):
    """olho aceso: fundo preto, risco de luz inclinado"""
    u=giro(x,y,a); c.flat(c.poly([u(-w*1.5,-h*1.3),u(w*1.6,-h*.5),u(w*1.2,h*1.4),u(-w*1.1,h*1.4)]),'coal',0)
    c.flat(c.poly([u(-w,-h*.7),u(w*1.1,0),u(-w*.2,h)],False),r,2); c.flat(c.ell(*u(0,.1),w*.45,h*.5),r,4)

# ---------- lodo devorador ----------
WL,HL=192,112
def lodo(i):
    P=[dict(x=70,w=45,h=66,n=8,j=9,b=(0,0),r=0),dict(x=70,w=47,h=62,n=8,j=11,b=(1,2),r=2),
       dict(x=60,w=43,h=76,n=-8,j=5,b=(-14,-22),r=-4),dict(x=80,w=50,h=62,n=26,j=24,b=(17,-4),r=6),
       dict(x=76,w=48,h=58,n=18,j=13,b=(10,6),r=4),dict(x=62,w=44,h=60,n=-12,j=17,b=(-8,-12),r=-6),
       dict(x=68,w=53,h=40,n=4,j=12,b=(2,14),r=0),dict(x=70,w=60,h=22,n=6,j=4,b=(6,26),r=0)]
    P=pose(P,i); fim=queda(i); c=S(WL,HL); c.g=(10,0,1); g=107; x,w,h,n,j,r=(P[k] for k in 'xwhnjr'); t=g-h
    u=lambda a,q:(x+a*w+n*q*q,g-q*h)
    c.f([(x-w-17,g),(x-w-9,g-5),(x-w+4,g-7),(x+w,g-7),(x+w+11,g-5),(x+w+18,g)],'lod',-1.2,3)
    # braco de tras
    def braco(o,m,q,k):
        cot=((o[0]+m[0])/2+2,(o[1]+m[1])/2+7); c.limb(o,cot,9*k,6*k,'lod',q); c.limb(cot,m,6*k,5*k,'lod',q); c.e(*m,6.4*k,5.4*k,'lod',q+.2,4)
        for d in(-52,-18,16,48): 
            a=(m[0]+5*k*C(d),m[1]+5*k*Z(d)); dente(c,a,(m[0]+16*k*C(d+14),min(g,m[1]+16*k*Z(d+14))),2.1*k,.3+q*.4)
        if m[1]<g-14: c.l([(cot[0],cot[1]+4),(cot[0],cot[1]+10+r*.4)],2,'lod',2)
    if fim<2: 
        o=u(.5,.5); braco(o,(o[0]+30+P['b'][0]*.8,min(g-6,o[1]+9+P['b'][1])),-1.1,.85)
    # ossos e galhos secos cravados nas costas
    for a,q,d,l in((-.66,.66,-150,19),(-.42,.86,-124,25),(-.1,.95,-103,18)):
        p=u(a,q); l=l*(1 if fim<2 else .6); e=(p[0]+l*C(d+r),p[1]+l*Z(d+r)); c.l([p,e],3.4,'oso',1); c.l([p,e],1.5,'oso',3); dente(c,e,(e[0]+7*C(d-24),e[1]+7*Z(d-24)),1.9,0); dente(c,((p[0]+e[0])/2,(p[1]+e[1])/2),((p[0]+e[0])/2+9*C(d+48),(p[1]+e[1])/2+9*Z(d+48)),1.6,-.6)
    # corpo em onda, curvado sobre a presa
    m=c.f([u(-1.08,0),u(-1.02,.22),u(-.8,.56),u(-.5,.84),u(-.05,1.0),u(.42,.95),u(.74,.74),u(.8,.5),u(.92,.24),u(1.1,0),u(.4,-.01),u(-.4,-.01)],'lod',.35,17)
    c.sh([u(-1,.05),u(-.8,.42),u(-.35,.5),u(.1,.3),u(.7,.2),u(.8,.0),u(0,-.02)],-1,m)
    # quem ela ja engoliu: caveira e costelas apagadas no lodo
    kx,ky=u(-.58,.34); 
    if fim<2:
        c.flat(c.ell(kx,ky,7,6.4)&m,'oso',1); c.flat(c.ell(kx+2,ky+6.5,4.4,3.4)&m,'oso',1); c.flat(c.ell(kx-1.4,ky-2.4,4.4,2.6)&m,'oso',2)
        for d in(-2.4,4): c.flat(c.ell(kx+d,ky+1,2.2,2.5)&m,'lod',0)
        for d in(-1,2,5): c.l([(kx+d,ky+6),(kx+d,ky+9)],1,'lod',1,m)
        for k in range(3): p=u(-.18+k*.04,.2-k*.075); c.l([(p[0]-6,p[1]+1),(p[0],p[1]-2),(p[0]+7,p[1]+1)],1.8,'oso',1,m)
    # crosta de musgo morto escorrendo
    pts=[u(-.86,.5)]
    for k in range(9): a=-.72+k*.165; pts.append((u(a,.8)[0],t+h*(.2+abs(a)*.16+(.2 if k%2 else .02)+(k*5%3)*.03)))
    pts+=[u(.76,.75),u(.45,1.0),u(-.05,1.05),u(-.52,.89),u(-.8,.62)]; mu=c.f(pts,'mgs',.3,9)
    for k in(1,3,5,7): p=pts[k+1]; c.l([(p[0],p[1]-2),(p[0],p[1]+5+r*.4+k%3)],2.2,'mgs',2)
    rng=np.random.default_rng(4)
    for k in range(20): p=u(rng.uniform(-.66,.6),rng.uniform(.74,.98)); c.l([(p[0]-3,p[1]+1),(p[0],p[1]-1),(p[0]+2,p[1]+1)],1.2,'mgs',4 if k%3==0 else 1,mu)
    # bocarra
    bx,by=u(.4,.42); J=min(j,h*.36,(g-12-by)*.95); W=23
    if fim==2:
        c.l([(bx-20,by+2),(bx-6,by+5),(bx+14,by+3)],2.2,'coal',0)
        for d in(-14,-6,2,9): dente(c,(bx+d,by+3),(bx+d+1,by+8),1.8,0)
    else:
        c.flat(c.poly([(bx-W,by-3),(bx-10,by-J*.62-2),(bx+8,by-J*.7-2),(bx+W,by-5),(bx+W-2,by+J*.5),(bx+8,by+J+2),(bx-10,by+J*.9+1),(bx-W+3,by+J*.35)]),'coal',0)
        c.flat(c.poly([(bx-14,by+J*.35),(bx,by+J*.1),(bx+15,by+J*.3),(bx+8,by+J),(bx-8,by+J*.85)]),'sang',1); c.l([(bx-9,by+J*.55),(bx+3,by+J*.4),(bx+13,by+J*.55)],1.5,'sang',2)
        for k,d in enumerate((-18,-11,-4,3,10,17)): 
            q0=-J*.66-2+abs(d+1)*.17+(abs(d)>14)*2; dente(c,(bx+d,by+q0-1),(bx+d+1.5,by+q0+(10 if k%2 else 6.5)),2.8,.7)
        for k,d in enumerate((-14,-7,0,7,13)): 
            q0=J*.94+2-abs(d)*.2; dente(c,(bx+d,by+q0),(bx+d+1,by+q0-(8 if k%2 else 5.5)),2.5,.2)
        for d in(-11,6): c.l([(bx+d,by-J*.4),(bx+d+1,by+J*.5+2)],1.2,'lod',4)      # baba
    # olhos fundos, tres, tortos
    for a,q,s,ang in((.12,.72,1.05,18),(.56,.7,.9,-14),(.36,.86,.6,4)):
        p=u(a,q)
        if i==5 or fim==2: c.l([(p[0]-4*s,p[1]-1),(p[0]+4*s,p[1]+1)],2,'coal',0)
        else: brasa(c,*p,4.4*s,3.1*s,'veneno',ang)
    c.l([u(-.9,.34),u(-.8,.5)],1.8,'lod',5,m)
    if fim<2: o=u(-.12,.38); braco(o,(o[0]+36+P['b'][0]*1.25,min(g-6,o[1]+20+P['b'][1]*1.1)),.35,1.05)
    return corta_chao(c.out(),g)

# ---------- corvo carniceiro ----------
WC,HC=192,152
def pena(c,b,a,l,w,q,r='crn'):
    u=giro(*b,a); c.f([u(0,-w*.7),u(l*.55,-w),u(l*.86,-w*.7),u(l,0),u(l*.8,w*.35),u(l*.84,w*.8),u(l*.5,w),u(0,w*.7)],r,q,3,False); c.l([u(2,0),u(l*.8,0)],1,r,1)
def asa(c,o,a,ab,l,q):
    """a = angulo do braco da asa, ab = abertura entre as penas"""
    m=(o[0]+l*.42*C(a),o[1]+l*.42*Z(a)); p=(m[0]+l*.3*C(a+24),m[1]+l*.3*Z(a+24))
    for k in range(9):
        t=k/8; s=min(1,t*2); b=(p[0]+(m[0]-p[0])*s,p[1]+(m[1]-p[1])*s) if t<.5 else (m[0]+(o[0]-m[0])*(t*2-1),m[1]+(o[1]-m[1])*(t*2-1))
        pena(c,b,a+12-k*ab,l*(.98-t*.42)*(1 if k%3 else .86),3.6,q-.5+(k%2)*.5)
    for k in range(6): t=k/5; b=(p[0]+(o[0]-p[0])*t,p[1]+(o[1]-p[1])*t-1); pena(c,b,a-6-k*ab*1.1,l*.34,3.2,q+.4+(k%2)*.3)
    c.limb(o,m,6.4,4.6,'crn',q+.3); c.limb(m,p,4.4,2.6,'crn',q+.5); dente(c,m,(m[0]+9*C(a+70),m[1]+9*Z(a+70)),2,.2)
def corvo(i):
    P=[dict(x=80,y=82,l=8,h=(5,5),j=4,a=-128,ab=15,z=44,p=(0,0)),dict(x=80,y=83.5,l=9,h=(5,7),j=6,a=-125,ab=16,z=44,p=(0,0)),
       dict(x=70,y=74,l=-3,h=(-3,-1),j=3,a=-108,ab=18,z=47,p=(3,0)),dict(x=94,y=68,l=16,h=(8,10),j=15,a=-158,ab=13,z=56,p=(20,-24)),
       dict(x=88,y=80,l=12,h=(6,10),j=6,a=-142,ab=14,z=48,p=(4,0)),dict(x=70,y=78,l=-8,h=(-5,-6),j=15,a=-94,ab=20,z=46,p=(-2,0)),
       dict(x=72,y=92,l=4,h=(2,9),j=11,a=-150,ab=13,z=46,p=(4,0)),dict(x=78,y=115,l=12,h=(11,25),j=6,a=-172,ab=5,z=50,p=(20,0))]
    P=pose(P,i); fim=queda(i); c=S(WC,HC); c.g=(8,16,1); g=131; x,y,l,j=P['x'],P['y'],P['l'],P['j']; o=(x+l*.5,y-14); hx,hy=x+27+P['h'][0]+l*.5,y-22+P['h'][1]
    asa(c,(o[0]+9,o[1]+3),P['a']+(26 if fim<2 else 8),P['ab'],P['z']*.86,-1.1)
    for k in range(5): pena(c,(x-13,y+13),152-k*9-l*.5 if fim<2 else 176-k*3,36+k%2*5,4.2,-.7+k*.2)       # cauda
    def perna(ax,ay,px,py,q):
        if fim==2: py=min(py,g)
        jo=((ax+px)/2-9,(ay+py)/2-3); ar=P['p'][1]<-8
        c.f([(ax-10,ay-5),(ax+8,ay-4),(ax+5,ay+6),(jo[0]+5,jo[1]+2),(jo[0]-1,jo[1]+4),(jo[0]-5,jo[1]-3)],'crn',q,5)
        for k in range(4): pena(c,(ax-7+k*3.4,ay+4),112-k*7,(13,16,15,11)[k],2.6,q-.3+k%2*.5)
        c.limb(jo,(px,py-6),2.9,2.3,'oso',q-1.1)
        for k in range(4): t=.2+k*.2; a=(jo[0]+(px-jo[0])*t,jo[1]+(py-6-jo[1])*t); c.l([(a[0]-2.4,a[1]),(a[0]+2.4,a[1]+.6)],1,'oso',0)
        for d in(-10,7,14):
            if ar: n=(px+d*.45+6,py-3+(d+10)*.35); e=(px+d*.5+13,py+3+(d+10)*.5)
            else: n=(px+d*.55,py-8); e=(px+d,py-2.6)
            c.limb((px,py-6),n,2.4,2.2,'oso',q-.8); c.limb(n,e,2.2,1.6,'oso',q-.8); z=1 if d>0 else -1
            dente(c,e,(e[0]+(3 if ar else 5*z),e[1]+(8 if ar else 2.4)),2,1.2,'coal')
    fx,fy=P['p']; perna(x+10,y+16,x+19+fx,g+fy*.8,-1)
    # tronco magro e curvado
    m=c.f([(x-19,y+9),(x-17,y-7),(x-7,y-19),(x+9+l*.4,y-23),(x+20+l*.4,y-14),(x+21,y+2),(x+13,y+17),(x-2,y+22),(x-14,y+19)],'crn',.3,13)
    if fim<2:      # carne aberta e costelas no peito
        fe=c.flat(c.poly([(x+7,y-7),(x+18,y-8),(x+19,y+3),(x+12,y+14),(x+5,y+9)])&m,'sang',1)
        for k in range(4): c.l([(x+4+k*.3,y-5+k*4.6),(x+12,y-7+k*4.6),(x+19-k*1.4,y-4+k*4.4)],2,'oso',4 if k<2 else 3,m)
    perna(x-3,y+17,x-1+fx*1.2,g+fy,.2)
    if P['p'][1]<-8: pass
    # pescoco e gola de penas espetadas
    c.limb((x+10+l*.3,y-13),(hx-4,hy+3),10,6.5,'crn',-.2)
    for k in range(6): pena(c,(x+3+k*4+l*.4,y-19+k*2.6),172-k*17-(6 if i in(2,3) else 0),17+k%2*4,3.4,.1+k%2*.5)
    for k in range(4): pena(c,(x+10+k*4+l*.4,y-19+k*4),128-k*17,14,3,.7)
    # cabeca: caveira de ave, bico de gancho sujo de sangue
    A=(4 if i in(0,1) else 22 if i==3 else -22 if i==5 else 8) if fim==0 else (24 if fim==1 else 6); u=giro(hx,hy,A); v=giro(*u(4,5),A+j*1.5)
    for k in range(4): pena(c,u(-6,-4+k*2.4),A+198-k*15,15-k,2.6,.1+k%2*.5)      # crista
    c.f([v(-3,-1),v(12,-1),v(24,1),v(13,4.5),v(-1,5)],'oso',-1.2,3); 
    if j>5: c.f([u(6,4),v(8,-1),v(17,0),u(15,4)],'sang',.4,2)
    k=c.f([u(-10,1),u(-7,-8),u(2,-11),u(10,-8),u(19,-6),u(29,-1),u(33,7),u(32,12),u(28,6),u(18,4.5),u(8,5),u(1,9),u(-7,8)],'oso',.35,7)
    c.sh([u(10,1),u(28,3),u(32,12),u(20,6),u(6,7)],-1,k); c.f([u(25,-3),u(30,0),u(33,7),u(32,12),u(28,6),u(24,4)],'sang',-1.3,3)
    c.l([u(12,-3),u(17,-2)],1.6,'oso',0); c.l([u(-3,-9),u(0,-5),u(-2,-1)],1,'oso',1,k)
    if fim==2 or i==5: c.flat(c.ell(*u(3,-2),4.4,4),'coal',0); c.l([u(0,-3),u(6,-1)],1.4,'sang',2)
    else: brasa(c,*u(3.4,-2),4.6,3.6,'sang',A+12); c.px(*u(4,-2),'fire',4)
    asa(c,(o[0]-4,o[1]+3),P['a'],P['ab'],P['z'],.3)
    if i==3: [c.l([(x+34+k*7,g-32+k*9),(x+45+k*7,g-26+k*9)],1.3,'lin',3) for k in range(2)]
    return corta_chao(c.out(),g+16)

# ---------- javali flagelo ----------
WJ,HJ=208,144
def javali(i):
    P=[dict(x=86,y=82,h=(0,0),j=5,f=(0,0),t=(0,0),e=0),dict(x=86,y=83.5,h=(0,2),j=6,f=(0,0),t=(0,0),e=1),
       dict(x=74,y=86,h=(-3,15),j=3,f=(9,-13),t=(-3,0),e=4),dict(x=101,y=80,h=(8,9),j=13,f=(20,-14),t=(-20,-7),e=5),
       dict(x=99,y=82,h=(8,-15),j=11,f=(8,0),t=(-9,0),e=2),dict(x=75,y=83,h=(-6,-12),j=14,f=(-4,0),t=(-3,0),e=5),
       dict(x=80,y=97,h=(2,13),j=9,f=(17,0),t=(-8,0),e=-1),dict(x=84,y=112,h=(6,12),j=5,f=(30,0),t=(-22,0),e=-4)]
    P=pose(P,i); fim=queda(i); c=S(WJ,HJ); g=139; x,y,e,j=P['x'],P['y'],P['e'],P['j']; hx,hy=x+46+P['h'][0],y+4+P['h'][1]; fx,fy=P['f']; tx,ty=P['t']
    def pata(ax,ay,px,py,q,k,tras):
        py=min(py,g); s=-7 if tras else 4; jo=((ax+px)/2-s*.7,(ay+py)/2); ca=(px+(-6 if tras else -1)*k*.7,py-13*k)
        if fim==2: jo=((ax+px)/2,min(g-7,(ay+py)/2)); ca=(px-7,g-6)
        c.limb((ax,ay),jo,13*k,8*k,'jv',q); c.limb(jo,ca,7.6*k,4.9*k,'jv',q); c.limb(ca,(px,py-6),4.8*k,5*k,'jv',q-.4)
        for d in(0,1): c.f([(px-6+d*6,py),(px-5+d*6,py-7),(px+1+d*6,py-7),(px+3.4+d*6,py)],'coal',.6+q*.4,3,False)
        for d in(-4,0,4): dente(c,(ca[0]+d-1,ca[1]+1),(ca[0]+d-5,ca[1]+8),2,q-.6,'jv')
    c.l(curva4([(x-46,y-6),(x-58,y-8-e),(x-60,y+4),(x-54,y+12-e)]),2.6,'jv',2); dente(c,(x-54,y+10-e),(x-57,y+20-e),3,-.6,'jv')
    pata(x-26,y+18,x-19+tx,g+ty,-1.5,.9,True); pata(x+26,y+20,x+38+fx,g+fy,-1.4,1,False)
    # corpo: ancas baixas, cachaco enorme
    m=c.f([(x-49,y+2),(x-45,y-14),(x-29,y-23),(x-8,y-31),(x+12,y-43),(x+32,y-39),(x+46,y-22),(x+48,y+4),(x+36,y+25),(x+14,y+30),(x-10,y+22),(x-29,y+22),(x-46,y+15)],'jv',.25,22)
    c.sh([(x-46,y+8),(x-10,y+12),(x+30,y+12),(x+34,y+28),(x-12,y+26),(x-44,y+18)],-1,m)
    rng=np.random.default_rng(7)
    for k in range(34): a,b=x+rng.uniform(-42,34),y+rng.uniform(-22,18); c.l([(a,b),(a-4,b+4)],1.1,'jv',1 if k%2 else 4,m)
    for k in range(3): c.l([(x-12+k*6,y-2+k),(x-17+k*6,y+8+k),(x-14+k*6,y+16)],1.5,'jv',1,m)      # costelas
    for k in range(3): p=(x-36+k*6,y-9-k*1.6); c.l([p,(p[0]+7,p[1]+14)],2.4,'sang',1,m); c.l([(p[0]+1,p[1]+2),(p[0]+6,p[1]+12)],1.1,'sang',3,m)
    pata(x-34,y+13,x-38+tx,g+ty,.1,1.08,True)
    # cerdas em pe, da anca ate a nuca
    for k in range(11):
        t=k/10; a=x-40+t*76; b=y-17-math.sin(t*2.15)*24+(t>.8)*(t-.8)*22; z=(11+t*15 if t<.75 else 22-(t-.75)*18)+e*1.4; d=-138+t*34-e*1.5
        dente(c,(a,b+6),(a+z*C(d),b+4+z*Z(d)),5.4,-.9+(k%2)*.8,'crn')
    # placas de pedra e musgo: pedaco das ruinas que cresceu nele
    for q,(a,b,s,ro) in enumerate(((-24,-18,11,-14),(-3,-26,14,-20),(20,-33,15,-4))):
        u=giro(x+a,y+b,ro,s/12); pl=c.f([u(-13,5),u(-11,-6),u(-1,-11),u(10,-8),u(14,4),u(4,9)],'pdr',.3,5,False); c.l([u(-3,-9),u(0,-2),u(-4,4)],1.2,'pdr',0,pl); c.l([u(0,-2),u(7,1)],1.1,'pdr',0,pl)
        c.f([u(-13,-1),u(-10,-9),u(0,-13),u(7,-10),u(3,-6),u(0,-8),u(-4,-3),u(-7,-6),u(-9,1)],'mgs',.6,3)
    # lancas quebradas de quem tentou
    for a,b,d,l in((3,-14,-118,34),(-16,-9,-136,25)):
        p=(x+a,y+b); q=(p[0]+l*C(d),p[1]+l*Z(d)); c.l([p,q],3,'lea',1); c.l([p,q],1.3,'lea',3); dente(c,q,(q[0]+5*C(d+20),q[1]+5*Z(d+20)),1.6,.4,'lea'); c.flat(c.ell(p[0],p[1],3.4,2.6)&m,'sang',1)
    pata(x+16,y+17,x+14+fx*1.05,g+fy,.35,1.18,False)
    # juba do pescoco
    for k in range(7): t=k/6; a,b=x+27+t*7+P['h'][0]*.3,y-31+t*50+P['h'][1]*.3; dente(c,(a+8,b),(a-15-e,b+9+t*3),6,-.7+(k%2)*.8,'jv')
    # cabeca baixa em cunha
    A=(2 if i<2 else 16 if i==2 else 8 if i==3 else -20 if i==5 else -16 if i==4 else 10) if not fim else (14 if fim==1 else 8); u=giro(hx,hy,A,1.12); v=giro(*u(0,9),A+j*1.3,1.12)
    c.f([u(-9,-14),u(-23,-24-e*.6),u(-1,-18)],'jv',-1.2,3,False)
    c.flat(c.poly([u(4,6),u(29,5),v(28,3),v(2,3)],False),'sang',0)
    c.f([v(-10,-3),v(4,2),v(18,2),v(29,1),v(30,6),v(18,10),v(0,11),v(-11,6)],'jv',-.5,6)
    for d in(12,17,22): dente(c,v(d,3),v(d+.6,-2.4),1.8,0)
    m2=c.f([u(-19,-8),u(-8,-19),u(5,-17),u(15,-9),u(27,-5),u(33,-3),u(34,5),u(29,9),u(14,8),u(4,12),u(-10,14),u(-20,8)],'jv',.6,11)
    c.sh([u(-16,6),u(2,7),u(28,6),u(14,10),u(-8,16)],-1,m2); 
    for d in(13,17.5,22): c.l([u(d,-8+d*.06),u(d+2,-3)],1.3,'jv',1,m2)
    for d in(10,15,20,25): dente(c,u(d,7),u(d+.4,11.5),1.8,.3)
    c.f([u(29,-6),u(35,-6),u(38,0),u(36,8),u(30,9)],'jv',-1.3,4); c.flat(c.ell(*u(35,-1),1.7,1.6),'coal',0); c.flat(c.ell(*u(34.4,4),1.5,1.4),'coal',0)
    # presas: duas de baixo, enormes, uma lascada
    def presa(s,l,q,qb):
        """uma lua so: arco de fora e arco de dentro que se fecham na ponta"""
        fo=[s(13,9),s(24,13),s(35,8),s(39,-4),s(35+l*.2,-15-l)]; de=[s(35+l*.2,-15-l),s(33,-4),s(29,3),s(22,5),s(15,3)]
        if qb: fo=fo[:4]+[s(36,-7)]; de=[s(34,-3)]+de[2:]
        c.f(curva4(fo)+curva4(de),'oso',q,4,False)
    presa(lambda a,b:u(a+6,b-3),0,-1.3,True); presa(u,9,.6,False); c.l([u(17,7),u(24,9),u(30,6)],1.8,'sang',2); c.l([u(30,6),u(34,1)],1.1,'sang',3)
    dente(c,u(20,3),u(24,-7),2.6,.5)
    c.f([u(-7,-15),u(-16,-29-e*.6),u(-9,-24),u(3,-15)],'jv',.3,3,False); c.l([u(-11,-23),u(-4,-16)],1.8,'sang',1)
    if fim==2 or i==5: c.l([u(0,-8),u(8,-4)],2,'coal',0)
    else: brasa(c,*u(4.6,-6),4.6,3.2,'fire',A+14)
    c.f([u(-5,-14),u(4,-13),u(12,-6),u(9,-6.4),u(1,-9.6)],'jv',1,2,False)
    c.l([u(-3,-17),u(1,-10)],1.6,'sang',3); c.l([u(5,-2),u(7,4)],1.6,'sang',3)
    if i in(2,3,4) and not fim:
        for a,b,s in((41,1,4),(47,-2,3),(46,6,3)): c.flat(c.ell(*u(a,b),s,s*.7),'lin',3)
    return corta_chao(c.out(),g)
SERIOS={'lodo_devorador':(lodo,tempos(1.0),WL,HL),'corvo_carniceiro':(corvo,tempos(1.4),WC,HC),'javali_flagelo':(javali,tempos(1.6),WJ,HJ)}
# musgo seco, depois do vapor
SERIOS['javali_flagelo_seco']=(com({'mgs':hexs('2a1c12 4a3320 73552f 9c7b42 c4a25c e6cd8c')},javali),*SERIOS['javali_flagelo'][1:])
def quadro(a): n,k=a; f,t,_,_=SERIOS[n]; return f(t[k])
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    sai=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos'); os.makedirs(sai,exist_ok=True)
    ts=[(n,k) for n in SERIOS for k in range(12)]
    with ProcessPoolExecutor(max(1,min(8,(os.cpu_count() or 2)-2))) as ex: qs=dict(zip(ts,ex.map(quadro,ts)))
    for n,(_,_,w,h) in SERIOS.items():
        fo=Image.new('RGBA',(w*12,h)); [fo.paste(qs[n,k],(k*w,0)) for k in range(12)]; fo.save(f'{sai}/{n}.png')
