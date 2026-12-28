"""Inimigos da regiao 1 em 128x96 (pe em y=91), virados para a direita.
Folha de batalha 1536x96: 4 quadros de guarda, 5 de ataque, 1 de dano, 2 de derrota (ver quadros.py).
Uso: python3 tools/inimigos.py [pasta de saida]"""
import os, sys
from herois import *
from quadros import *
class S(S):
    af=None
    def _t(s,p):
        p=Cv._t(s,p); p=s.af(p) if s.af else p; gx,gy,k=s.g; return [(x*k+gx,y*k+gy) for x,y in p]
    def px(s,x,y,r,l):
        if s.af: (x,y),=s.af([(x,y)])
        super().px(x,y,r,l)
R.update({
 'slm':hexs('0f2e2b 17513f 2a8250 55b565 9be07f e2ffc0'),
 'mus':hexs('14281a 22452a 38692f 5c913a 8dbb4e c6e07a'),
 'wf': hexs('161a2b 2b3248 48536b 6d7a92 9ba8ba d2dbe4'),
 'cw': hexs('0c0b18 191930 2a2e50 435080 6d82b0 a9bcdc'),
 'bo': hexs('1e1014 3c2220 613729 8a543a b27c55 d8a97e'),
 'alf':hexs('0c0812 1c1424 34243c 523a50 7c5a68 b08c90'),
 'alj':hexs('1a0e18 3a1e2c 683444 9c5a5c d09a8c f4dcc8'),   # juba do alfa, com ponta clara
 'wfb':hexs('343c54 5c6884 8c9ab0 b8c4d0 dde6ec f8fcff'),   # peito e focinho claros
 'bone':hexs('4c3a3a 8a7462 c4ae8c ece0bd fffbe6'),
})
W,H=128,96

def cogumelo(c,x,y,k=1.0,r='crm'):
    c.f([(x-1.2*k,y),(x+1.2*k,y),(x+1*k,y-4*k),(x-1*k,y-4*k)],'bone',0,2,False)
    c.f([(x-4*k,y-3.5*k),(x-3*k,y-6.5*k),(x,y-8*k),(x+3*k,y-6.5*k),(x+4*k,y-3.5*k),(x,y-2.8*k)],r,.4,3)
    c.px(x-1,y-6*k,'bone',4)

# ---------- gosma de musgo: transparente, com o que ela ja engoliu ----------
def gosma(i):
    w=[(30,40,0,'n'),(32,37,0,'n'),(35,31,-5,'z'),(26,50,17,'z'),(36,30,14,'z'),(27,42,-6,'x'),(38,25,1,'x'),(43,14,3,'x')]; w,h,dx,mood=pose(w,i)
    lift=8 if i==3 else 0; c=S(W,H); x=58+dx; b=91-lift; t=b-h; s=pose([0,1.6,-2,4,3,-4,-3,0],i,True)
    u=lambda a,q:(x+a*w,b-q*h)
    # poca em volta do pe
    if not lift: c.f([(x-w-9,91),(x-w-5,87.5),(x-w+4,86),(x+w-4,86),(x+w+6,87.5),(x+w+10,91)],'slm',-.6,3)
    m=c.f([u(-1,.02),u(-1.05,.2),u(-.9,.52),u(-.62,.86),u(-.1,1),u(.45,.93),u(.82,.66),u(1.0,.3),u(1.03,.04),u(.5,0),u(-.5,0)],'slm',.2,13)
    c.sh([u(-.72,.1),u(-.7,.45),u(-.3,.66),u(.4,.62),u(.78,.4),u(.74,.1),u(0,.05)],-1,m)      # nucleo escuro
    # dentro dela: caveira, espada e garrafa, meio apagadas pela gosma
    kx,ky=u(-.4,.3); c.flat(c.ell(kx,ky,6.4,5.6),'slm',4); c.flat(c.ell(kx+1,ky+5,3.8,2.6),'slm',4); c.l([(kx-4,ky+3.4),(kx-2,ky+5)],1,'slm',2)
    for d in(-2,3): c.flat(c.ell(kx+d,ky+.4,1.7,1.9),'slm',0)
    c.px(kx+.6,ky+3.4,'slm',1)
    for d in(-1,1,3): c.px(kx+d,ky+6.6,'slm',1)
    c.flat(c.ell(kx,ky,6.4,5.6)&c.poly([u(-.6,.6),u(-.1,.3),u(-.1,.12),u(-.7,.45)]),'slm',4)
    a,q=u(.12,.13),u(.42,.08); c.l([a,q],1.8,'slm',4,m)
    for z in(a,q):
        for d in(-1.2,1.2): c.flat(c.ell(z[0],z[1]+d,1.4,1.3)&m,'slm',4)
    for d in(-2,3): c.flat(c.ell(kx+d,ky+.4,1.7,1.9),'slm',0)
    for a,q,r0 in((.72,.2,2),(.8,.36,1.2),(-.78,.18,1.5)):       # bolhas
        p=u(a,q); c.flat(c.ell(*p,r0+.6,r0+.6)&m,'slm',4); c.flat(c.ell(p[0]+.4,p[1]+.4,r0-.3,r0-.3)&m,'slm',2)
    c.l([u(-.93,.3),u(-.8,.55)],2,'slm',5,m); c.px(*u(-.94,.2),'slm',5)
    # manto de musgo com pingos
    pts=[u(-.93,.5)]
    for k in range(8): pts.append((x-w*.8+k*w*.23,t+h*(.28+(.17 if k%2 else 0)+(k*5%3)*.035)))
    pts+=[u(.86,.6),u(.6,.93),u(0,1.07),u(-.5,.97),u(-.8,.76)]
    mu=c.f(pts,'mus',.35,8)
    rng=np.random.default_rng(6)
    for k in range(16): p=u(rng.uniform(-.7,.7),rng.uniform(.74,1)); c.l([(p[0]-2,p[1]),(p[0],p[1]-1.6),(p[0]+2,p[1])],1.1,'mus',5 if k%3==0 else (3 if k%2 else 1),mu)
    c.l([pts[2],(pts[2][0],pts[2][1]+4+s*.4)],2.2,'mus',2); c.l([pts[6],(pts[6][0],pts[6][1]+3)],2,'mus',2)
    # jardim em cima
    for d in(-5,0,5): c.l([u(.5,.92),(x+w*.5+d+s*.6,t-6+abs(d)*.6)],1.5,'mus',4 if d<=0 else 3)
    cogumelo(c,x-w*.45,t+h*.1,1.2); cogumelo(c,x-w*.12,t+1,1.75); cogumelo(c,x+w*.14,t+2,.95,'au')
    fx,fy=x+w*.34+s*.5,t-7; c.l([(x+w*.34,t+2),(fx,fy)],1.4,'mus',2)
    for k in range(5): c.flat(c.ell(fx+math.cos(k*1.257-1.57)*2.8,fy+math.sin(k*1.257-1.57)*2.8,1.8,1.8),'lin',4 if k<3 else 3)
    c.flat(c.ell(fx,fy,1.4,1.4),'au',4)
    # rosto
    ex,ey=u(.42,.47); by=ey+h*.19
    if mood=='x':
        for e in(ex-8,ex+6): c.l([(e-3,ey-3),(e+3,ey+3)],1.5,'coal',0); c.l([(e+3,ey-3),(e-3,ey+3)],1.5,'coal',0)
        c.l([(ex-5,by+2),(ex-2.5,by),(ex,by+2),(ex+2.5,by)],1.4,'coal',0)
    else:
        for e in(ex-8,ex+6):
            c.flat(c.ell(e,ey,3.8,4.6),'coal',0); c.flat(c.ell(e+.4,ey+2.4,2.2,1.5),'slm',2); c.flat(c.ell(e-1.2,ey-1.9,1.5,1.6),'lin',4); c.px(e+1.6,ey+1,'lin',4)
            if mood=='z': z=1 if e<ex else -1; c.flat(c.poly([(e-5,ey-6.5),(e+5,ey-6.5),(e+5*z,ey-1),(e-5*z,ey-4)],False)&m,'slm',2); c.l([(e-4.6*z,ey-4),(e+4.6*z,ey-1)],1.3,'slm',0)
        if mood=='n': c.l([(ex-4,by),(ex-1,by+1.6),(ex+2,by)],1.4,'coal',0); c.px(ex+1,by+2,'bone',4)
        else:
            k=min(5.4,h*.15); c.flat(c.ell(ex-1,by+2,7.5,k)&m,'crm',0); c.flat(c.ell(ex-1,by+2+k*.5,4,k*.4)&m,'crm',3)
            for d in(-6,-2,2): c.f([(ex+d-.4,by+2.4-k*.9),(ex+d+2.4,by+2.4-k*.9),(ex+d+1,by+5-k*.9)],'bone',2,2,False)
    if lift:       # gotas que caem no pulo
        for a,q in((-.7,4),(0,7),(.6,5)): c.e(x+a*w,b+q-2,1.8,2.6,'slm',.8,2)
    return c.out()

def tufos(c,pts,r,b,tam,dx,dy,w=5):
    """fila de mechas pontudas ao longo de um caminho"""
    for k,(a,q) in enumerate(pts):
        t=tam*(1 if k%2 else .75); c.f([(a-w,q-1),(a+w,q+1),(a+dx*t,q+dy*t)],r,b,3,False)

def perna_tras(c,ax,ay,px,py,r,q,k=1.0):
    joe=(ax+6*k+(px-ax)*.3,ay+(py-ay)*.38); jar=(px-6*k,py-(py-ay)*.3)
    c.limb((ax,ay),joe,8.5*k,5*k,r,q); c.limb(joe,jar,4.4*k,2.9*k,r,q); c.limb(jar,(px,py-3),2.7*k,2.5*k,r,q); garra(c,px,py,r,q,k)
def perna_frente(c,ax,ay,px,py,r,q,k=1.0):
    cot=((ax+px)/2-2*k,(ay+py)/2-1); pul=(px-1.5*k,py-8*k)
    c.limb((ax,ay),cot,6*k,3.8*k,r,q); c.limb(cot,pul,3.4*k,2.7*k,r,q); c.limb(pul,(px,py-3),2.6*k,2.7*k,r,q); garra(c,px,py,r,q,k)
def garra(c,px,py,r,q,k):
    c.f([(px-3.5*k,py),(px-3*k,py-4*k),(px+2*k,py-5*k),(px+6*k,py-2.5*k),(px+6.5*k,py)],r,q+.5,3)
    for d in(1.5,4): c.l([(px+d*k,py-2),(px+d*k,py)],1,r,0)
    if q>=0:
        for d in(2.6,5.6): c.px(px+d*k+1,py-1.6,'bone',4)

# ---------- lobo cinzento ----------
def lobo(i):
    P=[dict(b=(54,63),h=(0,0),j=0,f=(0,0),t=(0,0),r=0),dict(b=(54,64),h=(0,1),j=0,f=(0,0),t=(0,0),r=3),
       dict(b=(50,67),h=(-3,6),j=2,f=(6,0),t=(-1,0),r=-7),dict(b=(64,56),h=(3,1),j=6,f=(15,-14),t=(-16,-5),r=6),
       dict(b=(66,64),h=(4,5),j=2,f=(6,0),t=(-6,0),r=-4),dict(b=(48,65),h=(-6,-5),j=4,f=(-3,0),t=(-3,0),r=9),
       dict(b=(51,72),h=(-3,8),j=4,f=(8,0),t=(-6,0),r=2),dict(b=(50,78),h=(5,17),j=2,f=(17,0),t=(-13,0),r=-1)]; P=pose(P,i); cai=9*(queda(i)==2)
    c=S(W,H); x,y=P['b']; hx,hy=x+29+P['h'][0],y-15+P['h'][1]; g=91; fx,fy=P['f']; tx,ty=P['t']; r=P['r']
    # rabo peludo
    c.f([(x-21,y-7),(x-29,y-7+r*.5),(x-38,y-1+r),(x-46,y+3+r*1.5),(x-41,y+7+r*1.3),(x-43,y+12+r*1.3),(x-34,y+10+r),(x-33,y+14+r),(x-26,y+6+r*.4),(x-19,y+1)],'wf',-.1,6)
    c.f([(x-40,y+1+r*1.2),(x-46,y+3+r*1.5),(x-41,y+7+r*1.3),(x-43,y+12+r*1.3),(x-35,y+8+r)],'wfb',-.4,3)
    perna_tras(c,x-12,y+3,x-9+tx,g+ty,'wf',-1.4,.9); perna_frente(c,x+17,y+6,x+22+fx,g+fy,'wf',-1.4,.95)
    # tronco: peito fundo, barriga recolhida
    m=c.f([(x-25,y-5),(x-15,y-12),(x,y-11),(x+13,y-15),(x+25,y-9),(x+26,y+5),(x+17,y+13),(x+6,y+11),(x-6,y+5),(x-15,y+6),(x-24,y+5)],'wf',.1,10)
    c.sh([(x-24,y-8),(x-14,y-13),(x+14,y-16),(x+18,y-9),(x-2,y-6),(x-18,y-4)],-1,m)
    c.f([(x+4,y+8),(x+12,y+8),(x+18,y+9),(x+15,y+15),(x+11,y+12),(x+8,y+15),(x+5,y+11),(x-2,y+10),(x-6,y+5)],'wfb',-1,3)
    tufos(c,[(x-16,y-10),(x-8,y-10),(x,y-10)],'wf',-.8,6,-1.2,-.55,4)
    for a,b in((-8,-3),(-2,0),(3,-4),(-13,1)): c.l([(x+a,y+b),(x+a-4,y+b+2)],1.1,'wf',2,m)
    perna_tras(c,x-18,y+1,x-21+tx,g+ty,'wf',.1,1); 
    # juba em camadas
    tufos(c,[(x+8,y-9),(x+10,y-3),(x+13,y+4)],'wf',-.2,10,-1,.35,5)
    c.f([(x+8,y-12+cai*.3),(x+16,y-19+cai),(hx-3,hy-8),(hx+4,hy+6),(x+27,y+4),(x+23,y+11),(x+14,y+7),(x+9,y-1)],'wf',.5,9)
    tufos(c,[(x+15,y-13),(x+17,y-6),(x+20,y+1)],'wf',1.0,8,-1,.5,4)
    perna_frente(c,x+14,y+5,x+11+fx*1.1,g+fy*.8,'wf',.15,1)
    c.f([(hx-3,hy+4),(hx+5,hy+7),(x+28,y+5),(x+27,y+13),(x+23,y+9),(x+20,y+14),(x+18,y+6),(x+21,y-1)],'wfb',-.3,5)
    cabeca_lobo(c,hx,hy,P['j'],i,'wf','wfb',1.0)
    return c.out()

def cabeca_lobo(c,hx,hy,j,i,r,cl,k,alfa=False):
    u=lambda a,b:(hx+a*k,hy+b*k)
    baixa=i in(2,3,5)      # orelhas para tras
    o1=[u(-6,-5),u(-15,-13),u(0,-9)] if baixa else [u(-6,-6),u(-6,-18),u(1,-9)]
    c.f(o1,r,-1.4,3,False)
    # mandibula e boca
    if j:
        c.flat(c.poly([u(4,2),u(18,1),u(16,4+j),u(5,6+j*.6)],False),'crm',0)
        c.f([u(0,4),u(6,5+j*.5),u(15,3+j),u(17,5+j),u(10,8+j),u(1,9+j*.3)],cl,-.7,3)
        c.f([u(6,4+j*.5),u(14,2+j),u(10,2+j*.6)],'crm',1.4,2)
    # cranio e focinho
    m=c.f([u(-10,-2),u(-6,-9),u(2,-10),u(7,-6),u(11,-3.5),u(19,-2.5),u(21,0),u(19,3),u(10,4),u(4,8),u(-5,8)],r,.45,7)
    c.f([u(-9,2),u(-2,3),u(5,1),u(12,.5),u(20,.5),u(19,3),u(10,4),u(5,8),u(0,12),u(-3,8),u(-8,11)],cl,-.1,4)
    c.sh([u(-3,-9),u(3,-10),u(8,-5),u(18,-3),u(17,-1),u(7,-2.5)],-1,m)
    for a in(9,12): c.l([u(a,-3.5),u(a+1.5,-1.6)],1,r,1,m)          # focinho franzido
    c.f([u(17.5,-3.5),u(22,-3),u(22,.3),u(18.5,.5)],'coal',.4,2)
    if j:
        for a,t in((9,2.4),(12,2),(17,4.5)): c.f([u(a-1.2,2.6),u(a+1.2,2.6),u(a,2.6+t)],'bone',2,2,False)
        if j>1:
            c.f([u(14,3+j),u(16.4,3+j),u(15.6,-.4+j)],'bone',2,2,False)
    else:
        c.l([u(6,4.4),u(12,3),u(19,3)],1.1,r,0); c.f([u(15,2.6),u(17.4,2.6),u(16.4,5.6)],'bone',2,2,False)
    # orelha da frente
    o2=[u(-2,-7),u(-12,-17),u(4,-9)] if baixa else [u(-2,-8),u(1,-21),u(6,-7)]
    c.f(o2,r,.5,3,False); a=o2[1]; b=u(1.8,-9.5) ; c.l([((a[0]*2+b[0])/3,(a[1]*2+b[1])/3),b],1.7*k,'crm',1)
    if alfa and not baixa: c.erase(c.poly([u(4,-16),u(7,-15),u(3.6,-12.5)],False))      # orelha rasgada
    # olho
    if i==5: c.l([u(3,-5),u(7,-2.6)],1.5,'coal',0); c.l([u(3,-2),u(7,-3)],1.1,'coal',0)
    else:
        c.flat(c.poly([u(2,-5.6),u(9,-2.6),u(4.5,-1)],False),'coal',0)
        c.flat(c.poly([u(3.4,-4.4),u(7.6,-2.6),u(5,-1.8)],False),'au',5 if alfa else 4); c.px(*u(5.6,-3),'crm' if alfa else 'coal',2 if alfa else 0)
    c.l([u(0,-7.4),u(8,-4)],1.3,r,0)
    if alfa:       # cicatriz que atravessa o olho
        c.l([u(1,-10),u(3,-7)],1.4,'alj',5); c.l([u(5.4,-.6),u(6.6,3)],1.4,'alj',5)

# ---------- lobo alfa: corcunda, cabeca baixa, juba espetada ----------
def alfa(i):
    P=[dict(b=(52,54),h=(0,0),j=2,f=(0,0),t=(0,0),r=0),dict(b=(52,55),h=(0,1.5),j=2,f=(0,0),t=(0,0),r=3),
       dict(b=(51,59),h=(-3,4),j=3,f=(5,0),t=(0,0),r=-8),dict(b=(59,50),h=(4,-4),j=9,f=(15,-16),t=(-13,-4),r=6),
       dict(b=(61,56),h=(3,7),j=3,f=(6,0),t=(-7,0),r=-4),dict(b=(51,55),h=(-6,-7),j=6,f=(-3,0),t=(-1,0),r=9),
       dict(b=(49,64),h=(-4,3),j=5,f=(8,0),t=(-5,0),r=2),dict(b=(50,73),h=(3,10),j=3,f=(15,0),t=(-9,0),r=-7)]; P=pose(P,i)
    c=S(W,H); x,y=P['b']; hx,hy=x+34+P['h'][0],y-5+P['h'][1]; g=91; fx,fy=P['f']; tx,ty=P['t']; r=P['r']; e=pose([0,1,3,5,2,4,1,-3],i)
    c.f([(x-22,y-2),(x-32,y+1+r*.4),(x-39,y+9+r),(x-46,y+13+r*1.4),(x-41,y+16+r*1.3),(x-44,y+22+r*1.3),(x-36,y+19+r),(x-35,y+25+r),(x-29,y+15+r*.7),(x-25,y+17+r*.3),(x-19,y+7)],'alf',.1,6)
    c.f([(x-40,y+11+r*1.1),(x-46,y+13+r*1.4),(x-41,y+16+r*1.3),(x-44,y+22+r*1.3),(x-36,y+18+r)],'alj',.2,3)
    perna_tras(c,x-10,y+8,x-7+tx,g+ty,'alf',-1.2,1.1); perna_frente(c,x+20,y+13,x+27+fx,g+fy,'alf',-1.2,1.25)
    m=c.f([(x-26,y),(x-17,y-8),(x-4,y-12),(x+10,y-20),(x+24,y-16),(x+31,y-3),(x+28,y+12),(x+18,y+19),(x+5,y+15),(x-7,y+9),(x-16,y+11),(x-25,y+10)],'alf',.3,14)
    c.sh([(x-24,y-2),(x-14,y-9),(x+10,y-21),(x+16,y-12),(x-4,y-5),(x-19,y+3)],-1,m)
    for k in range(3): c.l([(x-9+k*5,y-2+k),(x-12+k*5,y+4+k),(x-10+k*5,y+8+k)],1.2,'alf',1,m)     # costelas
    for k in(0,1,2): c.l([(x-22+k*4,y+1-k),(x-18+k*4,y+8-k)],1.3,'alj',3,m)                         # marcas de garra antigas
    perna_tras(c,x-17,y+7,x-21+tx,g+ty,'alf',.3,1.2)
    # crista eriçada, das costas ate a nuca
    for k in range(7):
        a=x-16+k*6; q=y-7-k*1.9+(k>4)*(k-4)*2.4; t=9+k*1.5+e
        c.f([(a-6,q+5),(a+8,q+5),(a+2-t*.35,q-t*.3),(a-4-t*.75,q-t*.62)],'alj',-1+k%2*.8,4,False)
    # juba grande
    tufos(c,[(x+7,y-8),(x+8,y),(x+11,y+8),(x+16,y+14)],'alj',-1.1,13+e*.4,-1,.42,6)
    c.f([(x+7,y-14),(x+18,y-21),(x+30,y-17),(hx+1,hy-9),(hx+3,hy+9),(x+31,y+14),(x+22,y+20),(x+13,y+13),(x+8,y+2)],'alj',-1.2,11)
    tufos(c,[(x+16,y-13),(x+16,y-5),(x+19,y+3),(x+23,y+10)],'alj',-.1,11+e*.4,-1,.45,5)
    tufos(c,[(x+25,y-13),(x+25,y-5),(x+28,y+3)],'alj',.7,9,-1,.4,4)
    perna_frente(c,x+15,y+14,x+13+fx*1.1,g+fy*.8,'alf',.4,1.35)
    tufos(c,[(x+20,y+13),(x+27,y+13),(x+32,y+10)],'alj',.2,9,-.2,1,4)
    cabeca_lobo(c,hx,hy,P['j'],i,'alf','alj',1.12,True)
    return c.out()

# ---------- corvo ladrao: capuz, saco de moedas, penas soltas ----------
def saco(c,x,y,k=1.0):
    c.f([(x-7*k,y-4*k),(x-3*k,y-9*k),(x+3*k,y-9*k),(x+8*k,y-3*k),(x+9*k,y+6*k),(x+3*k,y+10*k),(x-6*k,y+9*k),(x-9*k,y+3*k)],'lea',.8,6)
    c.f([(x-4*k,y-8*k),(x-6*k,y-13*k),(x,y-11*k),(x+5*k,y-13*k),(x+4*k,y-8*k)],'lea',.3,3); c.l([(x-4*k,y-8.4*k),(x+4*k,y-8.4*k)],1.6,'crm',2)
    c.f([(x-1*k,y),(x+5*k,y),(x+5*k,y+5*k),(x-1*k,y+5*k)],'mus',.6,2,False); c.l([(x-1*k,y),(x+5*k,y)],1,'lin',2)
    for a,b in((-2,-12.5),(2,-13)): c.e(x+a*k,y+b*k,2.3,2.1,'au',1.2,2)
def moeda(c,x,y): c.e(x,y,3.6,3.6,'au',1,3); c.l([(x,y-1.4),(x,y+1.4)],1.2,'au',1); c.px(x-1,y-2,'au',5)
def corvo(i):
    x,y,a,ar,l=pose([(54,62,0,0,0),(54,63,0,0,0),(47,52,1,1,-3),(68,58,1,1,9),(60,48,2,1,0),(46,56,1,1,-7),(46,58,1,1,-7),(54,62,0,0,0)],i); a,ar=(0,0) if i==0 else ((2 if i==4 else 1),1); qd=queda(i)
    if qd==2: a=ar=0
    c=S(W,H); c.af={0:None,1:tomba(x,y,-38,6,1),2:tomba(x,y,-97,4,14)}[qd]; hx,hy=x+15+l*.6,y-19+max(0,l*.8); w=pose([0,1,0,0,0,0,0,0],i,True)
    if a:
        s=-1 if a==1 else 1; pt=[(x+3,y-9)]
        for k in range(5): pt+=[(x+13+k*4,y+s*(31-k*5)-6),(x+11+k*3,y+s*(20-k*4)-5)]
        c.f(pt+[(x+12,y+2)],'cw',-1.1,5,False)
    # cauda em leque
    for k in range(4): c.f([(x-10,y+4),(x-27-k%2*3,y+10+k*4-l*.7),(x-30-k%2*3,y+14+k*4-l*.7),(x-23,y+15+k*4-l*.7),(x-7,y+12)],'cw',-.9+k*.35,3)
    # pernas com escama e garras
    for k,q in((7,-.8),(-2,.3)):
        if ar:
            p=(x+k-3+l*.6,y+22); c.f([(x+k-5,y+8),(x+k+5,y+8),(x+k,y+17)],'cw',q,3); c.l([(x+k,y+15),p],2.2,'au',2)
            for d in(-4,0,4): c.l([p,(p[0]+d+1,p[1]+5),(p[0]+d-1,p[1]+7)],1.5,'au',2+(q>0))
        else:
            c.f([(x+k-6,y+6),(x+k+6,y+6),(x+k+1,y+19),(x+k-3,y+18)],'cw',q+.2,4); c.l([(x+k,y+17),(x+k+1,89)],2.4,'au',2 if q>0 else 1)
            for z in(80,84): 
                if z>y+18: c.px(x+k,z,'au',0)
            for d in(-4,4,8): c.l([(x+k+1,88),(x+k+1+d,90.6)],1.8,'au',3 if q>0 else 1); c.px(x+k+1+d,90,'coal',1)
    if ar and not qd: saco(c,x+4+l*.6,min(y+32,81),.8)
    # saco nas costas
    if not a and not qd: saco(c,x-17,y-9+w,1.0)
    m=c.f([(x-15,y+2),(x-9,y-10),(x+3,y-16),(x+14,y-12),(x+17,y),(x+12,y+11),(x,y+15),(x-11,y+11)],'cw',.15,11)
    # penas do peito
    for r0 in range(3):
        for k in range(3): p=(x+6+k*4-r0*1.5,y-5+r0*5+k%2); c.l([(p[0]-2,p[1]),(p[0],p[1]+2.4),(p[0]+2,p[1])],1.1,'cw',4 if k else 3,m)
    # cabeca
    c.f([(hx-11,hy+12),(hx-9,hy-1),(hx-3,hy-8),(hx+5,hy-7),(hx+9,hy),(hx+6,hy+9),(hx+2,hy+15)],'cw',.5,7)
    # bico grande e torto
    ab=3 if i in(3,5) else 0
    c.f([(hx+5,hy+4),(hx+14,hy+5+ab),(hx+18,hy+7+ab),(hx+12,hy+9+ab),(hx+4,hy+8)],'au',-1.5,3)
    if ab: c.f([(hx+7,hy+4),(hx+14,hy+4),(hx+14,hy+5+ab),(hx+8,hy+6)],'crm',.4,2)
    c.f([(hx+4,hy-4),(hx+12,hy-4),(hx+20,hy),(hx+23,hy+7),(hx+19,hy+5),(hx+12,hy+5),(hx+5,hy+5)],'au',-.2,5); c.px(hx+11,hy-1,'au',0); c.px(hx+12,hy-1,'au',0)
    # capuz vermelho com ponta e lenco no pescoco
    c.f([(hx+8,hy-5),(hx+4,hy-11),(hx-5,hy-13),(hx-16,hy-17-w*2-l*.3),(hx-13,hy-7),(hx-13,hy+4),(hx-11,hy+13),(hx-2,hy+12),(hx-5,hy+4),(hx-3,hy-3)],'crm',.2,6)
    c.l([(hx+7,hy-5),(hx-2,hy-3),(hx-4,hy+4),(hx-2,hy+11)],1.3,'crm',4)
    c.f([(hx-14,hy+9),(hx-2,hy+10),(hx+8,hy+11),(hx+4,hy+17),(hx-6,hy+17),(hx-14,hy+14)],'crm',-.1,4); c.f([(hx-11,hy+12),(hx-22-abs(l),hy+13-w*2),(hx-17,hy+16),(hx-23-abs(l),hy+20-w),(hx-10,hy+17)],'crm',-.6,3)
    # olho
    if i==5: c.l([(hx,hy-3),(hx+5,hy+1)],1.4,'lin',4); c.l([(hx+5,hy-3),(hx,hy+1)],1.4,'lin',4)
    else: c.flat(c.ell(hx+2.6,hy-.6,3.3,3),'au',5); c.flat(c.ell(hx+3.8,hy-.4,1.4,1.6),'coal',0); c.l([(hx-1.5,hy-3.6),(hx+6.5,hy-2)],1.8,'cw',0)
    # colar de coisas roubadas: chave e anel
    c.l([(hx-6,hy+17),(hx+1,hy+22),(hx+7,hy+15)],1.1,'st',4); c.e(hx+1,hy+23,2.2,2.2,'au',1,2); c.l([(hx+1,hy+25),(hx+1,hy+30)],1.4,'au',3); c.px(hx+2,hy+29,'au',3)
    if qd==2:
        c.af,g=None,c.af; saco(c,100,81,1.0); [moeda(c,*p) for p in((86,87.5),(113,87.5),(120,87.5))]; c.af=g
    elif i==5: moeda(c,hx+28,hy-6); moeda(c,hx+24,hy+17)
    elif i!=3: moeda(c,hx+22,hy+8)
    # asa da frente
    if not a:
        for k in range(4): c.f([(x-9+k,y-5+k*2),(x+2,y+1+k*2.4),(x-14+k*3,y+14+k*1.2),(x-26+k*5,y+15+k*2)],'cw',-.3+k*.3,3)
        v=c.f([(x-13,y-6),(x-3,y-12),(x+6,y-7),(x+5,y+3),(x-4,y+9),(x-14,y+8)],'cw',.8,6)
        for a0 in range(2):
            for k in range(3): c.l([(x-11+k*5+a0*2,y-1+a0*4),(x-9+k*5+a0*2,y+1.6+a0*4),(x-7+k*5+a0*2,y-1+a0*4)],1.1,'cw',2,v)
    else:
        s=-1 if a==1 else 1
        for k in range(6):      # remiges separadas
            p=(x-4-k*4.4,y+s*(34-k*4.6)-6); b=(x-1-k*2.2,y+s*6-3); d=(p[0]-b[0],p[1]-b[1])
            c.f([(b[0]+3.4,b[1]),(b[0]+d[0]*.6+4,b[1]+d[1]*.6),p,(b[0]+d[0]*.6-3,b[1]+d[1]*.6),(b[0]-3,b[1])],'cw',.2+k%2*.6,3)
        v=c.f([(x+6,y-8),(x+2,y+s*14-6),(x-8,y+s*15-5),(x-17,y+s*9-3),(x-12,y+3),(x-2,y+3)],'cw',1,6); c.l([(x+4,y-6),(x+1,y+s*12-6)],1.4,'cw',5,v)
        for k in range(3): c.l([(x-4-k*4,y+s*11-5),(x-4-k*3,y+s*6-3)],1.1,'cw',2,v)
    return c.out()

# ---------- javali de musgo ----------
def javali(i):
    P=[dict(x=56,y=58,h=(0,0),f=(0,0),t=(0,0)),dict(x=56,y=59,h=(0,1),f=(0,0),t=(0,0)),
       dict(x=48,y=61,h=(-3,9),f=(5,-6),t=(-2,0)),dict(x=62,y=57,h=(5,7),f=(13,-9),t=(-13,-5)),
       dict(x=62,y=58,h=(6,-8),f=(6,0),t=(-6,0)),dict(x=50,y=59,h=(-3,-7),f=(-3,0),t=(-3,0)),
       dict(x=50,y=60,h=(-3,-5),f=(9,-9),t=(3,0)),dict(x=60,y=58,h=(-2,-2),f=(7,-7),t=(-3,-9))]; P=pose(P,i); qd=queda(i)
    c=S(W,H); c.af={0:None,1:tomba(26,91,-24,13,0),2:lambda p:[(a,120-b) for a,b in p]}[qd]; x,y=P['x'],P['y']; hx,hy=x+28+P['h'][0],y+3+P['h'][1]; g=91; fx,fy=P['f']; tx,ty=P['t']
    def pata(ax,ay,px,py,q,wd=7):
        c.limb((ax,ay),((ax+px)/2,(ay+py)/2),wd,5,'bo',q); c.limb(((ax+px)/2,(ay+py)/2),(px,py-4),4.8,3.6,'bo',q)
        c.f([(px-4.5,py),(px-4,py-5),(px+4,py-5),(px+5.5,py)],'coal',.3+q*.4,3,False)
    c.l([(x-36,y-6),(x-42,y-10),(x-43,y-4),(x-40,y-3)],1.8,'bo',2)      # rabinho
    pata(x-19,y+12,x-15+tx,g+ty,-1.4); pata(x+15,y+13,x+22+fx,g+fy,-1.4)
    m=c.f([(x-37,y),(x-33,y-15),(x-18,y-23),(x+2,y-29),(x+20,y-26),(x+32,y-14),(x+32,y+8),(x+18,y+18),(x-6,y+18),(x-28,y+16)],'bo',.1,16)
    c.shift(c.poly([(x-28,y+9),(x+22,y+11),(x+16,y+20),(x-24,y+18)])&m,-1,m)
    for k in range(9): a=x-26+k*6; c.fold([(a,y+4+(k*5)%7),(a-3,y+9+(k*5)%7)],1 if k%2 else -1,m,1.2)
    pata(x-26,y+10,x-28+tx,g+ty,0,8.5); pata(x+10,y+12,x+9+fx,g+fy,0,8)
    # manto de musgo com franja
    pts=[(x-37,y-4)]
    for k in range(12): pts.append((x-35+k*5.6,y+(3 if k%2 else -7)-k*.35+(k*7%4)))
    pts+=[(x+32,y-12),(x+22,y-28),(x+3,y-32),(x-18,y-26),(x-34,y-17)]
    mu=c.fill(c.poly(pts),'mus',10,bias=.1,dith=1.0,noise=.4,seed=9)
    rng=np.random.default_rng(3)
    for _ in range(20): a,b=x+rng.uniform(-28,24),y-rng.uniform(4,24); c.shift(c.ell(a,b,2.6,1.5,rng.uniform(-1,1)),1 if rng.random()<.6 else -1,mu)
    for a,b in((-24,-21),(-12,-27),(8,-31),(17,-28)):       # samambaias
        for d in(-4,0,4): c.l([(x+a,y+b+3),(x+a+d,y+b-5+abs(d)*.5)],1.2,'mus',4 if d<=0 else 3)
    cogumelo(c,x-17,y-22,1.35); cogumelo(c,x-7,y-27,1.0,'au'); cogumelo(c,x+1,y-29,1.5)
    # cabeca
    c.f([(hx-6,hy-14),(hx-14,hy-24),(hx+1,hy-17)],'bo',-1,3)
    k=c.f([(hx-15,hy-9),(hx-6,hy-18),(hx+5,hy-15),(hx+14,hy-6),(hx+23,hy-1),(hx+24,hy+7),(hx+14,hy+11),(hx+2,hy+14),(hx-11,hy+11)],'bo',.5,10)
    c.shift(c.poly([(hx-8,hy+6),(hx+16,hy+7),(hx+4,hy+15),(hx-10,hy+12)])&k,-1,k)
    c.fill(c.poly([(hx-17,hy-10),(hx-6,hy-20),(hx+5,hy-16),(hx+7,hy-11),(hx+1,hy-12),(hx-2,hy-7),(hx-7,hy-9),(hx-10,hy-2),(hx-15,hy-3)]),'mus',5,bias=.4,dith=.9,noise=.3,seed=2)
    c.f([(hx-1,hy-13),(hx-3,hy-25),(hx+7,hy-13)],'bo',.3,3); c.l([(hx-.5,hy-20),(hx+2,hy-14)],1.6,'crm',1)
    c.f([(hx+20,hy-3),(hx+25,hy-3),(hx+27,hy+3),(hx+25,hy+8),(hx+20,hy+8)],'crm',.6,4); c.px(hx+24,hy,'coal',0); c.px(hx+24,hy+1,'coal',0); c.px(hx+24,hy+4,'coal',0)
    c.l([(hx+4,hy+9),(hx+12,hy+8),(hx+19,hy+9)],1.2,'bo',0)
    c.f([(hx+9,hy+10),(hx+15,hy+9),(hx+22,hy+3),(hx+24,hy-6),(hx+19,hy-1),(hx+14,hy+3)],'bone',.5,3)       # presa
    if i==5: c.l([(hx+3,hy-6),(hx+9,hy-3)],1.5,'coal',0)
    else:
        c.flat(c.ell(hx+6,hy-4,3.4,2.4),'coal',0); c.flat(c.ell(hx+6.5,hy-4,2,1.4),'au',5 if i in(2,3) else 4); c.px(hx+7,hy-4,'crm',2); c.l([(hx+1,hy-9),(hx+10,hy-5)],1.8,'bo',0)
    if i in(2,3): c.l([(hx+28,hy+4),(hx+32,hy+3)],1.3,'lin',4); c.l([(hx+28,hy+7),(hx+31,hy+9)],1.3,'lin',3)
    return c.out()

INIMIGOS={'gosma_de_musgo':gosma,'lobo_cinzento':lobo,'lobo_alfa':alfa,'corvo_ladrao':corvo,'javali_de_musgo':javali}
# ---------- variacoes por troca de cor ----------
def com(cores,f):
    def g(i):
        antes={k:R[k] for k in cores}; R.update(cores)
        try: return f(i)
        finally: R.update(antes)
    return g
INIMIGOS['javali_seco']=com({'mus':hexs('2a1c12 4a3320 73552f 9c7b42 c4a25c e6cd8c')},javali)   # musgo seco, depois do vapor

TEMPOS={'gosma_de_musgo':tempos(1.0),'lobo_cinzento':tempos(1.8),'lobo_alfa':tempos(1.8),'corvo_ladrao':tempos(1.6,(0,0,2,-.35),(4,4,2,.35)),'javali_de_musgo':tempos(1.8)}
TEMPOS['javali_seco']=TEMPOS['javali_de_musgo']

def folha(f,tempos_,w,h):
    """todos os quadros lado a lado; na derrota, nada passa do chao"""
    b=Image.new('RGBA',(w*len(tempos_),h))
    for k,im in enumerate(map(f,tempos_)): b.paste(corta_chao(im,h-4) if queda(tempos_[k]) else im,(k*w,0))
    return b
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True)
    for nome,f in INIMIGOS.items(): folha(f,TEMPOS[nome],W,H).save(f'{saida}/{nome}.png')
