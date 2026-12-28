"""Inimigos da regiao 2 (Academia Abandonada) em 128x96 (pe em y=91), virados para a direita.
Folha de batalha 768x96: 2 quadros de guarda, 3 de ataque, 1 de dano.
Uso: python3 tools/inimigos_regiao2.py [pasta de saida]"""
import os, sys, math
from inimigos import *
R.update({
 'os': hexs('3a2a38 75605c b39c80 e0cfa4 f7edcc fffdf0'),
 'fx': hexs('3e3038 78644f ac9468 d8c28e f0e2b4 fff8dc'),
 'gh': hexs('1d2428 39454a 5c6e68 879a86 b2c0a2 dbe2c4'),
 'ama':hexs('5a2c12 a05a18 dc9220 f8c53a ffe884 fffbd6'),
 'esc':hexs('0d1430 18254c 27407a 3f62a8 6a90d0 a6c4ee'),
 'ros':hexs('5a2038 a0455c d8788a f4aab0 ffd8d4'),
 'ave':hexs('4a4a66 848aa6 bcc2d4 e4e8f0 fbfcff'),
 'mol':hexs('4a1410 8a2418 c4401f e8702f ffb05a'),
})
def pol(x,y,ang,d): a=math.radians(ang); return (x+math.cos(a)*d,y+math.sin(a)*d)
def barra(c,x,y,ang,de,ate,e1,e2,r,b=0):
    """retangulo inclinado ao longo de um eixo que passa por (x,y)"""
    n=ang+90; a,q=pol(x,y,ang,de),pol(x,y,ang,ate)
    return c.f([pol(*a,n,e1),pol(*q,n,e2),pol(*q,n,-e2),pol(*a,n,-e1)],r,b,3,False)
def osso(c,a,b,w=1.9,q=0,r='os'):
    c.limb(a,b,w,w*.85,r,q); c.e(*a,w+.9,w+.7,r,q+.2,3); c.e(*b,w+.9,w+.7,r,q+.2,3)
def perna(c,q1,pe,larg,r,q=0,joelho=3,bota='lea'):
    j=((q1[0]+pe[0])/2+joelho,(q1[1]+pe[1])/2)
    if r=='os': osso(c,q1,j,larg,q); osso(c,j,(pe[0],pe[1]-4),larg,q)
    else: c.limb(q1,j,larg,larg*.85,r,q); c.limb(j,(pe[0],pe[1]-3),larg*.85,larg*.7,r,q)
    if bota: c.f([(pe[0]-3.5,pe[1]),(pe[0]-3.5,pe[1]-5),(pe[0]+2,pe[1]-5.5),(pe[0]+7,pe[1]-2.5),(pe[0]+7,pe[1])],bota,q+.4,3)
def cranio(c,x,y,k,boca,dor=False,brilho=None):
    """caveira em 3/4 para a direita"""
    j=boca
    c.f([(x-4*k,y+7*k),(x+9*k,y+7*k),(x+9.5*k,y+11*k+j),(x+5*k,y+14*k+j),(x-2*k,y+12.5*k+j)],'os',-.4,3)
    if j>1: c.flat(c.poly([(x-1*k,y+8*k),(x+9*k,y+8*k),(x+8*k,y+9*k+j),(x,y+9*k+j)],False),'coal',0)
    m=c.f([(x-13*k,y-1*k),(x-10*k,y-10*k),(x,y-14*k),(x+9*k,y-11*k),(x+12.5*k,y-3*k),(x+11*k,y+4*k),(x+10*k,y+8.5*k),(x-1*k,y+9*k),(x-5*k,y+6.5*k),(x-11*k,y+6*k)],'os',.35,9)
    c.shift(c.poly([(x-12*k,y+1*k),(x-5*k,y+3*k),(x-3*k,y+8*k),(x-11*k,y+7*k)])&m,-1,m)
    for a,b in((x+.5*k,3.7),(x+8.2*k,3.0)):
        if dor: c.l([(a-2.6,y-2.6),(a+2.6,y+2.6)],1.5,'coal',0); c.l([(a+2.6,y-2.6),(a-2.6,y+2.6)],1.5,'coal',0)
        else:
            c.flat(c.ell(a,y,b*k,4.1*k),'coal',0)
            if brilho: c.flat(c.ell(a+.8*k,y+.4,1.5*k,1.7*k),brilho,3); c.px(a+1*k,y,brilho,4)
    c.flat(c.poly([(x+4.6*k,y+4.6*k),(x+6.8*k,y+4.6*k),(x+5.8*k,y+2.4*k)],False),'coal',0)
    for t in range(4): c.px(x+(1+t*2.4)*k,y+7.6*k,'os',1); c.px(x+(1+t*2.4)*k,y+8.4*k+(j if j<2 else 0),'os',1)
    return m

def curva4(p):
    o=[]
    for k in range(len(p)-1):
        a,b,d,e=p[max(0,k-1)],p[k],p[k+1],p[min(len(p)-1,k+2)]
        for t in np.linspace(0,1,8): o.append(tuple(.5*(2*b[j]+(d[j]-a[j])*t+(2*a[j]-5*b[j]+4*d[j]-e[j])*t*t+(3*b[j]-a[j]-3*d[j]+e[j])*t**3) for j in(0,1)))
    return o
