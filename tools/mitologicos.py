"""Criaturas mitologicas da regiao 1, maiores que os outros inimigos: 224x160 por quadro, pe em y=155, viradas para a direita.
Folha de batalha 2688x160: 4 quadros de guarda, 5 de ataque, 1 de dano, 2 de derrota (ver quadros.py). O dragao tem tambem uma folha dormindo, de 2 quadros de 176x88.
Uso: python3 tools/mitologicos.py [pasta de saida]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
from inimigos_regiao5 import *
from quadros import *
R.update({
 'drv':hexs('1e0714 4a0f22 862030 bc3a34 e66a44 ffae74'),
 'mem':hexs('2a0a1e 551632 8c2c3a c25a40 ea9654 ffcc84'),
 'ouro':hexs('4a2416 86501e c4862e ecbc54 ffe28e fff6cc'),
 'pelo':hexs('150b10 2e171a 4e2a26 744238 9c6248 c48c64'),
 'cour':hexs('3a1a18 6a3428 9c5638 c87e50 e6a872 f8d09c'),
 'hid':hexs('08202c 0e3e4c 18666c 2c968c 60c8a8 b8f0cc'),
 'hib':hexs('4a5a4a 7c8a64 b4bc84 dcdcac f6f4d4 ffffff'),
 'pedr':hexs('1c1e30 343a50 565e74 80889a acb2bc d8dcdc'),
})
W2,H2,G=224,160,139       # G em coordenadas do desenho; na folha o pe fica em 155
def Quadro():
    c=S(W2,H2); c.g=(16,16,1); return c

def tubo(c,p,w0,w1,r,b=.1,bul=None,ponta=False):
    """tubo que afina ao longo de uma curva; devolve a mascara e os pontos com a normal"""
    q=curva4(p); n=len(q); esq,dir_,pts=[],[],[]
    for k,(x,y) in enumerate(q):
        a,d=q[max(0,k-1)],q[min(n-1,k+1)]; L_=math.hypot(d[0]-a[0],d[1]-a[1]) or 1; nx,ny=-(d[1]-a[1])/L_,(d[0]-a[0])/L_
        w=w0+(w1-w0)*k/(n-1); esq.append((x+nx*w,y+ny*w)); dir_.append((x-nx*w,y-ny*w)); pts.append((x,y,nx,ny,w))
    m=c.poly(esq+dir_[::-1],False)|c.ell(*q[0],w0)
    if not ponta: m|=c.ell(*q[-1],w1)
    return c.fill(m,r,bul or max(w0,w1)*1.1,bias=b,dith=0),pts
def placas(c,m,pts,lado,r,passo=3,larg=.62,ini=0,fim=None):
    """barriga em placas, so de um lado do tubo"""
    fim=fim or len(pts)
    a=[(x+nx*w*lado*1.05,y+ny*w*lado*1.05) for x,y,nx,ny,w in pts[ini:fim]]; b=[(x+nx*w*lado*(1-larg*1.1),y+ny*w*lado*(1-larg*1.1)) for x,y,nx,ny,w in pts[ini:fim]]
    z=c.fill(c.poly(a+b[::-1],False)&m,r,5,bias=.1,dith=0)
    for k in range(0,len(a),passo): c.l([a[k],b[k]],1.2,r,1,z)
def espinhos(c,pts,lado,r,b,tam,passo=4,ini=2,fim=None):
    for k in range(ini,(fim or len(pts))-1,passo):
        x,y,nx,ny,w=pts[k]; X,Y,*_=pts[min(k+2,len(pts)-1)]; tx,ty=X-x,Y-y; t=tam*(.7+.3*(k//passo%2))
        c.f([(x+nx*w*lado*.8,y+ny*w*lado*.8),(X+nx*w*lado*.8,Y+ny*w*lado*.8),(x+nx*(w+t)*lado-tx*.9,y+ny*(w+t)*lado-ty*.9)],r,b,3,False)
def escamas(c,m,x0,y0,x1,y1,r,passo=7,k=-1):
    z=np.zeros_like(m)
    for j,y in enumerate(np.arange(y0,y1,passo*.7)):
        for x in np.arange(x0+(j%2)*passo/2,x1,passo): z|=c.stroke([(x-2.2,y-1),(x,y+1),(x+2.2,y-1)],1.1)
    c.shift(z,k,m)
def giro(x,y,a,k=1.0):
    a=math.radians(a); C_,S_=math.cos(a)*k,math.sin(a)*k; return lambda p,q:(x+p*C_-q*S_,y+p*S_+q*C_)
def pata(c,x,y,r,q,k=1.0):
    """pe com tres garras apoiado em y"""
    c.f([(x-9*k,y),(x-8*k,y-8*k),(x,y-10*k),(x+9*k,y-6*k),(x+13*k,y)],r,q+.3,5)
    for d in(-1,5,11): c.f([(x+d*k-2.4,y-4),(x+d*k+2.4,y-4),(x+d*k+4.4*k,y+.4),(x+d*k,y+.4)],'bone',q+.8,2,False)
    for d in(2,8): c.l([(x+d*k,y-6*k),(x+d*k+1,y-3)],1.1,r,1 if q>=0 else 0)

def asa(c,raiz,cot,pul,dedos,r,osso_,b=0):
    """asa de morcego: membrana recortada entre os dedos"""
    p=[raiz,cot,pul]; ant=pul
    for k,d in enumerate(dedos):
        if k:
            m=((ant[0]+d[0])/2,(ant[1]+d[1])/2); v=(m[0]+(pul[0]-m[0])*.3,m[1]+(pul[1]-m[1])*.3)
            for t in(.25,.5,.75): p.append(((1-t)**2*ant[0]+2*t*(1-t)*v[0]+t*t*d[0],(1-t)**2*ant[1]+2*t*(1-t)*v[1]+t*t*d[1]))
        p.append(d); ant=d
    m=c.fill(c.poly(p,False),r,9,bias=b,dith=0)
    for k,d in enumerate(dedos):      # dobras de sombra ao lado de cada dedo
        c.shift(c.poly([pul,d,((d[0]*3+pul[0])/4+4,(d[1]*3+pul[1])/4+4)],False),-1,m)
        c.limb(pul,((pul[0]+d[0])/2,(pul[1]+d[1])/2),2.2,1.6,osso_,b+.3); c.limb(((pul[0]+d[0])/2,(pul[1]+d[1])/2),d,1.6,.7,osso_,b+.2)
    c.limb(raiz,cot,5.4,3.8,osso_,b+.4); c.limb(cot,pul,3.8,2.8,osso_,b+.5)
    c.f([(pul[0]-2.5,pul[1]+1),(pul[0]+2.5,pul[1]+1),(pul[0]+3,pul[1]-9)],'bone',b+.6,2,False)

def cabeca(c,x,y,a,j,r,cl,k=1.0,b=0,tipo='chifre',olho='brs',humor='bravo',brasa=0):
    """cabeca de dragao vista de lado; a = inclinacao, j = boca aberta em graus"""
    u=giro(x,y,a,k); v=giro(*u(2,6),a+j,k)
    chi='ouro' if tipo=='chifre' else r
    if tipo=='chifre':       # chifre de tras
        c.f([u(-6,-8),u(0,-10),u(-10,-19),u(-25,-24),u(-14,-14)],'bone',-1.3+b,4)
    else: 
        c.f([u(-3,-8),u(-7,-23),u(-12,-17),u(-19,-22),u(-18,-13),u(-27,-13),u(-17,-3)],'crm',-.5+b,5)
    # mandibula
    if j>4:
        c.flat(c.poly([u(4,3),u(33,2),v(29,2),v(4,3)],False),'crm',0)
        if brasa: c.e(*u(8,6),6,5,'brs',brasa*.8,3)
        c.f([v(4,1),v(14,-2.5),v(25,-1.5),v(16,1.4)],'crm',1.5,2)
    c.f([v(-8,-3),v(4,1),v(18,.6),v(29,-.4),v(31,2.6),v(26,6),v(10,8.4),v(-6,6)],cl,-.6+b,5)
    if j>4:
        for d,t in((26,6.5),(20,4),(14,4.6),(9,3.4)): c.f([v(d-1.8,1),v(d+1.8,1),v(d+.6,1-t)],'bone',1.4+b,2,False)
    for d in(0,7): c.f([v(d-3,6),v(d+2,7),v(d-5,14-d*.4)],chi if tipo=='chifre' else 'crm',-.2+b,2,False)
    # cranio e focinho
    m=c.f([u(-14,-3),u(-10,-11),u(0,-14),u(8,-11),u(13,-7),u(22,-7.4),u(30,-9),u(36,-5),u(36,1),u(30,4),u(14,4.4),u(2,7),u(-10,7)],r,.35+b,9)
    c.shift(c.poly([u(-8,3),u(4,1),u(20,.6),u(35,0),u(30,5),u(14,5),u(2,8),u(-10,8)]),-1,m)
    c.l([u(12,-6),u(22,-5),u(29,-6.4)],1.3,r,5 if b>-.5 else 3,m); escamas(c,m,x-10*k,y-4*k,x+12*k,y+8*k,r,6)
    for d in(16,20,24): c.l([u(d,-6.6),u(d-1,-3.4)],1.1,r,1,m)
    c.flat(c.ell(*u(32,-5),2.1*k,1.4*k,math.radians(a-20)),r,0); c.l([u(29,-7.6),u(33,-8)],1.3,r,5 if b>-.5 else 3,m)
    for d,t in((31,7),(25,3.6),(19,5),(13,3.4)): c.f([u(d-2,2.6),u(d+2,2.6),u(d+.4,2.6+t)],'bone',1.4+b,2,False)
    # olho
    if humor=='dor': c.l([u(1,-8),u(8,-3)],1.8,'coal',0); c.l([u(1,-2.6),u(8,-4.6)],1.4,'coal',0)
    elif humor=='sono':
        c.flat(c.ell(*u(5,-4),4*k,3*k),r,1); c.l([u(1,-3.4),u(5,-2),u(9,-3.4)],1.5,'coal',0)
    else:
        c.flat(c.poly([u(-1,-8),u(11,-4),u(6,-.6),u(1,-2)],False),'coal',0); c.flat(c.poly([u(1.4,-6),u(9,-3.7),u(5.6,-1.6),u(2.4,-2.6)],False),olho,3); c.l([u(5,-4.8),u(5,-2)],1.5,'coal',0); c.px(*u(3.4,-4.2),olho,5)
    c.f([u(-5,-11),u(4,-13),u(14,-6),u(11,-4),u(2,-7)],r,1+b,3)
    if tipo=='chifre':
        c.f([u(-9,-6),u(-2,-12),u(-8,-23),u(-26,-33),u(-38,-30),u(-26,-26),u(-17,-17)],'bone',.4+b,5)
        for t in(.25,.45,.65): c.l([u(-6-t*18,-10-t*22),u(-13-t*13,-7-t*21)],1.2,'bone',1)
        c.f([u(-12,0),u(-26,-6),u(-15,5)],'ouro',.3+b,3,False); c.f([u(-10,6),u(-22,8),u(-7,10)],'ouro',0+b,3,False)
        c.f([u(27,-8),u(32,-8),u(27,-16)],'bone',.3+b,2,False)
    else:
        z=c.f([u(-10,-1),u(-13,-19),u(-19,-11),u(-28,-14),u(-25,-5),u(-34,1),u(-23,4),u(-25,12),u(-11,7)],'crm',.5+b,5)
        for t in((-13,-17),(-26,-12),(-31,1),(-23,10)): c.l([u(-9,1),u(*t)],1.2,'crm',1,z)
    return u,v

# ---------- dragao da reserva ----------
def dragao(i):
    P=[dict(x=74,y=0,h=(132,42),a=8,j=10,w=0,r=0,br=.4,f=0),dict(x=74,y=2,h=(132,45),a=9,j=10,w=5,r=4,br=.7,f=0),
       dict(x=68,y=1,h=(106,26),a=-22,j=26,w=-4,r=-9,br=1.6,f=4),dict(x=82,y=3,h=(136,58),a=12,j=40,w=26,r=9,br=2.6,f=8),
       dict(x=80,y=3,h=(142,56),a=16,j=20,w=16,r=5,br=.8,f=6),dict(x=66,y=1,h=(106,36),a=-30,j=30,w=-2,r=12,br=.2,f=-2),
       dict(x=66,y=9,h=(112,66),a=-8,j=26,w=16,r=8,br=.2,f=4),dict(x=70,y=19,h=(142,122),a=5,j=8,w=36,r=-1,br=-.4,f=16)]; P=pose(P,i)
    c=Quadro(); x,y=P['x'],90+P['y']; hx,hy=P['h']; w,r=P['w'],P['r']; om=(x+16,y-24)
    asa(c,(om[0]+7,om[1]),(om[0]+15,om[1]-22+w),(om[0]+3,om[1]-52+w*1.5),[(om[0]+50,om[1]-54+w*2.2),(om[0]+48,om[1]-28+w*1.6),(om[0]+36,om[1]-8+w)],'mem','drv',-1.6)
    # cauda
    m,t=tubo(c,[(x-20,y+18),(x-42,y+33),(x-56,y+34+r*.3),(x-64,y+18+r),(x-55,y+6+r*1.4)],15,2.4,'drv',-.1); espinhos(c,t,1,'ouro',.1,7,4,2)
    c.f([(t[-1][0]-6,t[-1][1]+3),(t[-1][0]-7,t[-1][1]-5),(t[-1][0]+3,t[-1][1]-14),(t[-1][0]+6,t[-1][1]-2),(t[-1][0]+3,t[-1][1]+4)],'ouro',.4,4)
    # pernas do outro lado
    c.limb((x-2,y+18),(x+5,y+31),13,8,'drv',-1.5); c.limb((x+5,y+31),(x+1,G-8),7,6,'drv',-1.5); pata(c,x+3,G,'drv',-1.4,.9)
    c.limb((x+27,y+2),(x+37+P['f'],y+20),9,6.4,'drv',-1.5); c.limb((x+37+P['f'],y+20),(x+36+P['f'],G-7),6,5,'drv',-1.5); pata(c,x+39+P['f'],G,'drv',-1.4,.85)
    # corpo
    m=c.f([(x-32,y+10),(x-24,y-10),(x-6,y-22),(x+14,y-31),(x+31,y-23),(x+35,y-4),(x+24,y+18),(x+4,y+28),(x-18,y+30),(x-30,y+24)],'drv',.15,22)
    bar=c.fill(c.poly([(x+30,y-24),(x+38,y-6),(x+27,y+20),(x+4,y+31),(x-12,y+30),(x+6,y+18),(x+17,y+2),(x+20,y-14)])&m,'ouro',9,bias=-.1,dith=0)
    for k in range(7): c.l([(x+17-k*2.6+(k<2)*3,y-14+k*6),(x+38-k*4.4,y-10+k*7)],1.3,'ouro',1,bar)
    escamas(c,m&~bar,x-28,y-16,x+18,y+22,'drv',8)
    # pescoco
    m,t=tubo(c,[(x+19,y-15),(x+32,y-30),((x+34+hx)/2-7,(y-34+hy)/2+3),(hx-10,hy+7),(hx-4,hy)],17,10,'drv',.25); placas(c,m,t,1,'ouro',3,.6); espinhos(c,t,-1,'ouro',.2,8,4,3)
    if P['br']>1: c.shift(c.ell(t[-8][0]+3,t[-8][1]+3,9,8),1,m)
    # espinhos do dorso
    for a_,b_ in((-24,-9),(-14,-17),(-3,-22),(8,-28)): c.f([(x+a_-4,y+b_+4),(x+a_+6,y+b_+1),(x+a_-5,y+b_-9)],'ouro',.2,3,False)
    # mangueira de bomba enrolada no pescoco, com o bico pendurado
    q=t[11]; A,B=(q[0]-q[2]*q[4],q[1]-q[3]*q[4]),(q[0]+q[2]*q[4],q[1]+q[3]*q[4])
    for d in(0,5): c.l([(A[0]-d*.3,A[1]+d),((A[0]+B[0])/2+2,(A[1]+B[1])/2+5+d),(B[0],B[1]+d)],3.2,'coal',1); c.l([(A[0]-d*.3,A[1]+d-.8),((A[0]+B[0])/2+2,(A[1]+B[1])/2+4+d),(B[0],B[1]+d-.8)],1,'coal',4)
    s=r*.5; pt=curva4([(B[0]-1,B[1]+4),(B[0]+4,B[1]+13),(B[0]+2-s*.4,B[1]+23)]); c.l(pt,3,'coal',1); bx,by=pt[-1]
    c.f([(bx-4,by-1),(bx+5,by-1),(bx+6,by+8),(bx-3,by+8)],'crm',.8,3,False); c.l([(bx+3,by+7),(bx+10,by+13)],2.4,'st',4); c.l([(bx-4,by+2),(bx-6,by+9),(bx-1,by+10)],1.4,'coal',2)
    u,v=cabeca(c,hx,hy,P['a'],P['j'],'drv','ouro',1.12,0,'chifre','brs','dor' if i==5 else 'bravo',P['br'])
    # pernas da frente do desenho
    c.limb((x-16,y+15),(x-7,y+30),17,10,'drv',.35); c.limb((x-7,y+30),(x-17,G-9),8.5,7,'drv',.1); pata(c,x-16,G,'drv',.2,1.1)
    c.limb((x+17,y+1),(x+20+P['f'],y+21),11.5,7.6,'drv',.45); c.limb((x+20+P['f'],y+21),(x+19+P['f'],G-8),7,6,'drv',.25); pata(c,x+21+P['f'],G,'drv',.3,1)
    asa(c,om,(om[0]-13,om[1]-26+w),(om[0]-6,om[1]-60+w*1.6),[(om[0]-72,om[1]-50+w*2.4),(om[0]-76,om[1]-22+w*1.8),(om[0]-60,om[1]+w*1.2),(om[0]-36,om[1]+8+w*.6)],'mem','drv',.15)
    # fogo
    if i==3:
        f=giro(*u(20,8),P['a']+P['j']*.5,1)
        for a_,l_,n in((1,42,1),(.7,36,3),(.38,28,5)): c.flat(c.poly([f(-4,-2*a_),f(l_*.3,-7*a_),f(l_*.62,-15*a_),f(l_*.84,-9*a_),f(l_*1.02,-13*a_),f(l_*.94,0),f(l_*1.06,9*a_),f(l_*.8,8*a_),f(l_*.6,15*a_),f(l_*.3,7*a_),f(-4,3*a_)]),'brs',n)
    elif i in(0,1,2):       # fumaca do nariz
        fl=getattr(i,'lag',0)
        f=u(36,-8); c.l(curva4([f,(f[0]+4,f[1]-4),(f[0]+2+i+fl*2,f[1]-9),(f[0]+6-fl,f[1]-13-i-fl*3)]),1.8,'st',3)
    return c.out()

# ---------- minotauro do labirinto ----------
def machado(c,x,y,a,k=1.0):
    u=giro(x,y,a,k); c.l([u(-26,0),u(56,0)],5,'pelo',1); c.l([u(-26,-1),u(56,-1)],2,'pelo',4)
    for d in range(-8,14,5): c.l([u(d,-2.6),u(d+3,2.6)],1.8,'crm',2)
    c.f([u(-30,-3),u(-24,-3.4),u(-24,3.4),u(-30,3)],'lat2',.8,3,False)
    for s in(-1,1):       # duas laminas de pedra
        m=c.f([u(38,s*2),u(35,s*12),u(27,s*21),u(37,s*27),u(48,s*28.5),u(59,s*25),u(66,s*18),u(57,s*11),u(54,s*2)],'st',.5 if s<0 else -.5,7,True)
        c.l([u(30,s*21.5),u(38,s*26),u(48,s*27.4),u(58,s*24.4),u(64.5,s*18.5)],2,'st',6 if s<0 else 5,m); c.l([u(46,s*9),u(42,s*17),u(46,s*20)],1.2,'st',1,m); c.f([u(56,s*28),u(53,s*21),u(60,s*25)],'st',-1.6,1,False)
    c.f([u(37,-5),u(55,-5),u(55,5),u(37,5)],'lat2',.6,4,False); c.e(*u(46,0),3.4*k,3.4*k,'crm',1,3); c.f([u(56,-3),u(56,3),u(67,0)],'st',.9,3,False)
def corrente(c,p):
    for k,(a,b) in enumerate(p): c.e(a,b,2.8 if k%2 else 2,2 if k%2 else 2.8,'st',.6,2); c.px(a,b,'coal',1)
def minotauro(i):
    P=[dict(x=80,y=0,l=0,m=(54,31),a=-47,n=(-30,24),p=(17,-19),j=0),dict(x=80,y=2,l=0,m=(54,33),a=-46,n=(-30,26),p=(17,-19),j=0),
       dict(x=74,y=6,l=-6,m=(-4,-28),a=-157,n=(10,-26),p=(20,-22),j=1),dict(x=90,y=9,l=15,m=(38,20),a=32,n=(18,30),p=(28,-27),j=2),
       dict(x=88,y=11,l=13,m=(34,22),a=30,n=(12,34),p=(27,-26),j=1),dict(x=70,y=3,l=-11,m=(46,32),a=-36,n=(-34,8),p=(12,-20),j=2),
       dict(x=72,y=6,l=-12,m=(44,28),a=-40,n=(-32,6),p=(18,-14),j=2),dict(x=78,y=0,l=0,m=(40,34),a=-40,n=(-26,28),p=(13,-13),j=1),
       dict(x=77,y=4,l=-4,m=(57,17),a=-40,n=(-32,18),p=(18,-20),j=1)]; P=pose(P,i); qd=queda(i)
    c=Quadro(); x,y,l=P['x'],P['y'],P['l']; q=(x,88+y); o=(x+l*.5,56+y); hx,hy=x+25+l*.8,34+y+(2 if l>9 else 0); s=pose((0,2,-3,8,5,-7,-5,0),i,True)
    if qd: c.af=tomba(x-20,G,-24,4,0) if qd==1 else tomba(x,G,-88,66,-26)
    mao=(o[0]+P['m'][0],o[1]+P['m'][1]); b=(o[0]+P['n'][0],o[1]+P['n'][1]); duas=i in(2,3,4); u=giro(*mao,P['a'])
    if duas: b=u(-19,0)
    # cauda
    r=curva4([(q[0]-14,q[1]+4),(q[0]-34,q[1]+10),(q[0]-40-s,q[1]+26),(q[0]-47-s,q[1]+22)]); c.l(r,3.4,'pelo',3); t=r[-1]; c.f([(t[0]+3,t[1]-3),(t[0]-5,t[1]-6),(t[0]-14,t[1]+2),(t[0]-9,t[1]+3),(t[0]-12,t[1]+9),(t[0],t[1]+5)],'pelo',-.4,4)
    if i==2: machado(c,*mao,P['a'])
    def braco(om,mao_,q0,frente):
        cot=((om[0]+mao_[0])/2+(3 if not frente else -5),(om[1]+mao_[1])/2+(9 if not duas else 7))
        c.limb(om,cot,12.5,9.5,'cour',q0); c.limb(cot,mao_,9.6,7,'cour',q0); d=giro(cot[0]*.35+mao_[0]*.65,cot[1]*.35+mao_[1]*.65,math.degrees(math.atan2(mao_[1]-cot[1],mao_[0]-cot[0])))
        c.f([d(-5,-9),d(5,-8),d(5,8),d(-5,9)],'st',q0+.3,4,False); c.l([d(-3,-8),d(-3,8)],1,'st',1)
        return cot,d
    def mao_f(p,q0):
        c.e(*p,8,7.4,'cour',q0+.3,6)
        for k in(-3,0,3): c.l([(p[0]+k-1,p[1]-4),(p[0]+k+1,p[1]+4)],1.1,'cour',1)
    # braco de tras
    if i!=2: cot,d=braco((o[0]-20,o[1]-6),b,-1.1,False)
    if not duas:
        mao_f(b,-.8); e=d(0,8); corrente(c,[(e[0]-1+math.sin(k*.6+s*.2)*1.6,e[1]+2+k*3.6) for k in range(6)])
    # pernas de bode: coxa peluda, casco
    for d_,k in((P['p'][0],-1),(P['p'][1],.15)):
        a=(q[0]+(9 if k<0 else -9),q[1]+6); jo=(q[0]+d_*1.05+7,q[1]+(G-q[1])*.42); ja=(q[0]+d_-5,q[1]+(G-q[1])*.7)
        c.limb(a,jo,16,10.5,'pelo',k+.3); c.limb(jo,ja,9.5,6.4,'pelo',k+.2); c.limb(ja,(q[0]+d_+1,G-9),6,6.4,'pelo',k+.1)
        for z in range(4): c.f([(a[0]-13+z*7,a[1]+8+z%2*3),(a[0]-6+z*7,a[1]+8+z%2*3),(a[0]-11+z*7+d_*.12,a[1]+19+z%2*3)],'pelo',k-.2+z%2*.7,3,False)
        for z in range(4): c.f([(q[0]+d_-8+z*5,G-13),(q[0]+d_-3+z*5,G-13),(q[0]+d_-7+z*5.4,G-4)],'pelo',k+.4+z%2*.6,3,False)
        c.f([(q[0]+d_-10,G),(q[0]+d_-7,G-8),(q[0]+d_+7,G-8),(q[0]+d_+13,G)],'coal',k+1.1,4,False); c.l([(q[0]+d_+4,G-7),(q[0]+d_+6,G)],1.3,'coal',0)
    # tronco nu e enorme
    m=c.f([(o[0]-29,o[1]-10),(o[0]-14,o[1]-24),(o[0]+10,o[1]-24),(o[0]+29,o[1]-12),(o[0]+27,o[1]+6),(q[0]+18,q[1]-6),(q[0]+17,q[1]+7),(q[0]-17,q[1]+7),(q[0]-19,q[1]-6),(o[0]-29,o[1]+8)],'cour',.25,20)
    for a_,b_ in((-11,1),(12,1)): c.shift(c.ell(o[0]+a_+2,o[1]-4,12,9)&~c.ell(o[0]+a_+1,o[1]-7,12,9.4),-1,m)
    c.l([(o[0]+1,o[1]-12),(o[0]+2,o[1]+4),(q[0]+1,q[1]-6)],1.4,'cour',1,m)
    for k in range(3):
        for d_ in(-1,1): c.l([(q[0]+1+d_*2,q[1]-21+k*7+y*.1),(q[0]+1+d_*11,q[1]-22.5+k*7)],1.3,'cour',2,m)
    for k in range(3): c.l([(o[0]-21+k*4,o[1]+4-k),(o[0]-14+k*4,o[1]+15-k)],1.6,'cour',5,m)      # cicatriz de garra
    # tapa-sexo, cinto e mapa enrolado
    c.f([(q[0]-9,q[1]+3),(q[0]+9,q[1]+3),(q[0]+8-s*.4,q[1]+20),(q[0]+3-s*.5,q[1]+25),(q[0]-1-s*.5,q[1]+20),(q[0]-6-s*.4,q[1]+26),(q[0]-9-s*.3,q[1]+18)],'crm',.2,6); c.l([(q[0]-7,q[1]+13),(q[0]+7,q[1]+13)],1.6,'lat2',4)
    c.l([(q[0]-19,q[1]+2),(q[0]+18,q[1]+2)],8,'lea',1); c.l([(q[0]-19,q[1]-1),(q[0]+18,q[1]-1)],1.4,'lea',3)
    c.e(q[0],q[1]+2,7,7,'lat2',.7,4); c.f([(q[0]-4,q[1]-2),(q[0]+4,q[1]-2),(q[0]+2.6,q[1]+4),(q[0],q[1]+7),(q[0]-2.6,q[1]+4)],'coal',.5,2,False)
    g=giro(q[0]-14,q[1]+2,-62); c.f([g(-9,-4),g(12,-4),g(12,4),g(-9,4)],'pap',.5,4,False); c.l([g(1,-4),g(1,4)],1.8,'crm',2); c.e(*g(12,0),2,4,'pap',-1,2,math.radians(-62))
    # pescoco e juba
    c.f([(o[0]-22,o[1]-14),(hx-20,hy-9),(hx-2,hy-15),(hx+8,hy+8),(o[0]+20,o[1]-10),(o[0]+10,o[1]+3),(o[0]+4,o[1]-5),(o[0]-2,o[1]+5),(o[0]-7,o[1]-6),(o[0]-14,o[1]+1)],'pelo',.1,10)
    for k in range(6): c.f([(hx-19+k*4,hy-7+k*3.4),(hx-11+k*4,hy-5+k*3.6),(hx-27+k*5.4,hy+10+k*3)],'pelo',-.5+k%2*1,3,False)
    # ombreira de pedra com musgo
    ch='bone'
    c.f([(hx+6,hy-13),(hx+15,hy-12),(hx+28,hy-15),(hx+34,hy-28),(hx+31,hy-38),(hx+22,hy-27),(hx+10,hy-22)],ch,-.5,5)
    c.f([(hx-14,hy-6),(hx-30,hy-7-s*.3),(hx-36,hy+1),(hx-24,hy+5),(hx-13,hy+3)],'pelo',.1,4); c.l([(hx-30,hy-2),(hx-17,hy-1)],2,'ros',2)
    m=c.f([(hx-18,hy-8),(hx-8,hy-19),(hx+8,hy-18),(hx+17,hy-7),(hx+24,hy+5),(hx+25,hy+16),(hx+14,hy+22),(hx,hy+19),(hx-14,hy+12)],'pelo',.5,14)
    c.f([(hx+8,hy+6),(hx+18,hy+3),(hx+27,hy+7),(hx+28,hy+16),(hx+20,hy+23),(hx+8,hy+22),(hx+3,hy+15)],'cour',0,8)
    for a_ in(15,24): c.flat(c.ell(hx+a_,hy+11,2.2,1.8),'coal',0)
    j=P['j']; c.l([(hx+7,hy+19),(hx+16,hy+18.4),(hx+25,hy+18)],1.5,'cour',0)
    if j: c.flat(c.poly([(hx+7,hy+18),(hx+25,hy+17),(hx+22,hy+21+j*3),(hx+10,hy+22+j*3)]),'crm',0); [c.f([(hx+a_-1.6,hy+18),(hx+a_+1.6,hy+18),(hx+a_,hy+22)],'bone',1.6,1,False) for a_ in(10,15,20)]; c.l([(hx+10,hy+22+j*3),(hx+21,hy+21+j*3)],3,'cour',2)
    c.l(pol4(hx+19.5,hy+16,4.4),1.9,'lat2',4)
    # chifre da frente, com aneis
    m=c.f([(hx-12,hy-11),(hx-2,hy-19),(hx-10,hy-24),(hx-17,hy-34),(hx-15,hy-48),(hx-26,hy-39),(hx-30,hy-25),(hx-24,hy-14)],ch,.7,6)
    for k in range(3): c.l([(hx-9-k*4,hy-22-k*4),(hx-19-k*3.6,hy-15-k*6)],1.4,ch,1,m)
    c.l([(hx-14,hy-27),(hx-27,hy-23)],3,'lat2',3)
    c.f([(hx-10,hy-13),(hx-6,hy-22),(hx+2,hy-17),(hx+6,hy-23),(hx+10,hy-13),(hx+16,hy-9),(hx+4,hy-7),(hx-2,hy-10)],'pelo',-.2,4)
    if i==5: xis(c,hx+4,hy-2,3); xis(c,hx+16,hy-1,2.6)
    else:
        for a_,k in((4,1),(16,.8)):
            c.flat(c.poly([(hx+a_-6*k,hy-6),(hx+a_+5*k,hy-2.6),(hx+a_+3*k,hy+2.4),(hx+a_-4*k,hy+1)],False),'coal',0); c.flat(c.poly([(hx+a_-3.6*k,hy-3.4),(hx+a_+3.6*k,hy-1.4),(hx+a_+1.6*k,hy+1),(hx+a_-2.6*k,hy)],False),'brs',3); c.px(hx+a_,hy-1,'brs',5)
        c.l([(hx-5,hy-9),(hx+9,hy-3.6)],2.6,'pelo',1); c.l([(hx+12,hy-4),(hx+20,hy-6)],2.4,'pelo',1)
    if i in(2,3): c.l(curva4([(hx+29,hy+12),(hx+36,hy+9),(hx+40,hy+13),(hx+45,hy+10)]),2.2,'lin',3)
    # braco da frente
    if qd==2: g,c.af=c.af,None; machado(c,173,G-54,84); c.af=g
    elif i!=2: machado(c,*mao,P['a'])
    om=(o[0]+(15 if not duas else 10),o[1]-4)
    if duas and i!=2: mao_f(b,-.4)
    if i==2: om=(o[0]-16,o[1]-8); cot,d=braco(om,mao,.35,True); mao_f(mao,.4)
    else: cot,d=braco(om,mao,.35,True); mao_f(mao,.4)
    if not duas: e=d(0,8); corrente(c,[(e[0]+math.sin(k*.7+s*.2)*1.6,e[1]+3+k*3.6) for k in range(4)])
    e=c.f([(om[0]-14,om[1]+5),(om[0]-12,om[1]-9),(om[0]-1,om[1]-15),(om[0]+11,om[1]-9),(om[0]+14,om[1]+4),(om[0],om[1]+1)],'pedr',.6,8); c.l([(om[0]-3,om[1]-13),(om[0]-5,om[1]-6),(om[0]-1,om[1]-1)],1.2,'pedr',0,e)
    c.f([(om[0]-13,om[1]-5),(om[0]-9,om[1]-12),(om[0]+1,om[1]-16),(om[0]+8,om[1]-11),(om[0]+4,om[1]-7),(om[0],om[1]-10),(om[0]-4,om[1]-5),(om[0]-8,om[1]-8)],'mus',.7,4)
    return c.out()
def pol4(x,y,r): return [(x+math.cos(math.radians(a))*r,y+math.sin(math.radians(a))*r) for a in range(-20,201,20)]

# ---------- hidra do lago: tres cabecas que nao se entendem ----------
def hidra(i):
    # (x,y,inclinacao,boca) de cada cabeca: alta, do meio, baixa
    P=[((78,13,-2,0),(138,40,8,14),(128,84,6,12)),((78,16,0,0),(138,37,6,14),(128,87,8,8)),
       ((60,14,-10,18),(104,24,-20,24),(104,72,-10,22)),((112,18,18,36),(152,58,16,40),(146,94,4,40)),
       ((104,20,14,14),(148,60,18,16),(142,96,8,16)),((54,16,-22,16),(98,28,-36,26),(102,70,-26,28)),
       ((64,48,-14,18),(112,66,-18,24),(118,100,-12,22)),((124,98,16,10),(158,121,8,14),(116,130,4,16))]; P=pose(P,i); qd=queda(i)
    c=Quadro(); s=pose((0,2,-3,6,4,-6,-4,15),i,True); x,y=66+(-3,8)[i==3]*(i in(2,3,5))+(5 if i==4 else 0),104+pose((0,1,0,0,0,0,6,15),i)
    dor=i==5; ru='hid'
    # agua do lago em volta
    c.f([(x-58,G+1),(x-50,G-5),(x-20,G-9),(x+30,G-9),(x+58,G-5),(x+68,G+1)],'cob',.6,4)
    # cauda que sai da agua
    m,t=tubo(c,[(x-20,G-6),(x-40,G-8),(x-52,G-22+s*.4),(x-46,G-40+s),(x-54,G-50+s*1.4)],9,2,ru,-.3); espinhos(c,t,1,'crm',.2,6,4,3); T=t[-1]; c.f([(T[0]+2,T[1]+4),(T[0]-7,T[1]+1),(T[0]-9,T[1]-9),(T[0]-2,T[1]-5),(T[0]+4,T[1]-12),(T[0]+5,T[1]-1)],'crm',.6,3)
    def pesc(n,base,w0,w1,b,k,humor):
        hx,hy,a,j=P[n]; meio=((base[0]*.55+hx*.45)-(17,6,-4)[n]*.9,(base[1]*.5+hy*.5)+(2,6,10)[n]); ant=(hx-13,hy+9) 
        m,t=tubo(c,[base,((base[0]+meio[0])/2+(4,8,8)[n],(base[1]+meio[1])/2+2),meio,ant,(hx-3,hy+1)],w0,w1,ru,b); placas(c,m,t,1,'hib',3,.6); espinhos(c,t,-1,'crm',b+.3,7,4,4); escamas(c,m,min(base[0],hx)-20,min(base[1],hy),max(base[0],hx)+20,max(base[1],hy),ru,8)
        return lambda: cabeca(c,hx,hy,a,j,ru,'hib',k,b,'crista','ouro','dor' if dor else humor)
    f=pesc(0,(x-6,y-6),15,8.6,-.9,.95,'sono' if i<2 else 'bravo'); f()
    # corpo
    m=c.f([(x-36,G-6),(x-36,y+8),(x-25,y-12),(x-4,y-21),(x+19,y-17),(x+33,y),(x+36,y+17),(x+34,G-6),(x,G-3)],ru,.15,22)
    bar=c.fill(c.poly([(x+16,y-14),(x+36,y),(x+40,G-4),(x+6,G-2),(x+15,y+12)])&m,'hib',9,bias=0,dith=0); [c.l([(x+7,y+k),(x+40,y+k+2)],1.3,'hib',1,bar) for k in(-2,6,14,22)]
    escamas(c,m&~bar,x-32,y-14,x+14,G-10,ru,9)
    f=pesc(1,(x+10,y-7),17,9.6,.2,1.08,'bravo'); f(); f=pesc(2,(x+20,y+7),15,9.2,.4,1,'bravo'); f()
    # patas e agua por cima
    c.limb((x-15,y+16),(x-6,G-9),14,9,ru,.4); pata(c,x-3,G-1,ru,.3,1.1)
    for a_,w_ in((-46,16),(-24,12),(18,15),(44,14)): c.l([(x+a_-w_,G-1),(x+a_-w_*.3,G-3),(x+a_+w_*.4,G-3),(x+a_+w_,G-1)],2,'cob',5); c.l([(x+a_-w_*.6,G),(x+a_+w_*.7,G)],1.6,'cob',3)
    for a_,b_ in((-38,9),(27,8),(50,6)): c.e(x+a_+s*.4,G-b_-abs(s)*.8,1.7,2.2,'cob',1.6,2)
    return c.out()

# ---------- dragao dormindo ao lado da bomba ----------
def dormindo(i):
    c=S(176,88); g=83; y=i; x=74
    # asa dobrada atras, corpo enrolado
    c.f([(x-34,g-38+y),(x-20,g-58+y),(x+6,g-66+y),(x+30,g-52+y),(x+34,g-30),(x-10,g-26)],'mem',-1.2,8)
    m=c.f([(x-50,g-4),(x-52,g-22),(x-38,g-42+y),(x-10,g-52+y),(x+22,g-46+y),(x+42,g-28+y),(x+46,g-8),(x+30,g),(x-30,g)],'drv',.15,24)
    escamas(c,m,x-46,g-46,x+40,g-6,'drv',8)
    for a_,b_ in((-34,-42),(-22,-49),(-9,-53),(5,-53),(18,-49)): c.f([(x+a_-4,g+b_+5+y),(x+a_+6,g+b_+4+y),(x+a_-4,g+b_-6+y)],'ouro',.2,3,False)
    w=c.fill(c.poly([(x+10,g-46+y),(x+2,g-62+y*1.6),(x-20,g-56+y),(x-44,g-34+y),(x-58,g-12),(x-40,g-17),(x-30,g-9),(x-17,g-17),(x-5,g-10),(x+4,g-22)],False),'mem',9,bias=.2,dith=0)
    for d in((-56,-13),(-30,-11),(-5,-12)): c.limb((x+2,g-60+y*1.6),(x+d[0],g+d[1]),2.4,.8,'drv',.5)
    c.limb((x+12,g-42+y),(x+2,g-60+y*1.6),5,3.4,'drv',.6); c.f([(x,g-60+y*1.6),(x+5,g-60+y*1.6),(x+4,g-69+y*1.6)],'bone',.6,2,False)
    # pata dobrada, cabeca no chao, cauda por cima do focinho
    c.limb((x+26,g-18),(x+40,g-6),10,6,'drv',.3); pata(c,x+44,g,'drv',.2,.9)
    cabeca(c,x+58,g-15+y*.6,3,3,'drv','ouro',1.0,.05,'chifre','brs','sono',0)
    m,t=tubo(c,[(x-46,g-8),(x-30,g-5),(x-6,g-5),(x+16,g-6),(x+30,g-12)],8,2.4,'drv',.35); T=t[-1]; c.f([(T[0]-4,T[1]+4),(T[0]-2,T[1]-6),(T[0]+10,T[1]-9),(T[0]+9,T[1]+3)],'ouro',.5,4)
    # mangueira da bomba na boca, e a fumaca do ronco
    c.l(curva4([(x-58,g-2),(x-20,g+1),(x+40,g+1),(x+74,g),(x+86,g-6)]),2.6,'coal',1); c.f([(x+80,g-10),(x+88,g-10),(x+89,g-3),(x+81,g-3)],'crm',.8,2,False)
    f=(x+93-1,g-22); c.l(curva4([f,(f[0]-3,f[1]-7),(f[0]-1-i,f[1]-13),(f[0]-6,f[1]-19-i*4)]),1.8,'st',3)
    return c.out()

NOVOS={'dragao_da_reserva':dragao,'minotauro_perdido':minotauro,'hidra_do_lago':hidra}
TEMPOS={'dragao_da_reserva':tempos(1.4),'minotauro_perdido':tempos(1.5,(0,8,8,0)),'hidra_do_lago':tempos(1.4)}
TEMPOS['dragao_dormindo']=[0,1]
FOLHAS={**{n:(f,W2,H2) for n,f in NOVOS.items()},'dragao_dormindo':(dormindo,176,88)}
def quadro(a): n,k=a; f,w,h=FOLHAS[n]; t=TEMPOS[n][k]; im=f(t); return corta_chao(im,h-4) if queda(t) else im
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','inimigos')
    os.makedirs(saida,exist_ok=True); tarefas=[(n,k) for n in FOLHAS for k in range(len(TEMPOS[n]))]
    with ProcessPoolExecutor(6) as e: prontos=dict(zip(tarefas,e.map(quadro,tarefas)))
    for n,(f,w,h) in FOLHAS.items():
        b=Image.new('RGBA',(w*len(TEMPOS[n]),h)); [b.paste(prontos[n,k],(k*w,0)) for k in range(len(TEMPOS[n]))]; b.save(f'{saida}/{n}.png')
