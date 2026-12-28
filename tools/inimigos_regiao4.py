"""Paletas e pecas da torre (olhos, fogo azul, correntes, senha, lapide) que os outros geradores reaproveitam.
Os inimigos da regiao 4 saem de tools/inimigos_torre.py."""
import os, sys, math
from inimigos_regiao3 import *
R.update({
 'cera':hexs('5a4a5e 9a8494 cdb9b4 ebdcc8 fbf3de ffffff'),
 'alma':hexs('1a2c58 2f5590 4f8cc4 86c4e2 c2ecf2 f4ffff'),
 'lat2':hexs('3a2016 6e4420 a8742c d8a848 f4d884 fff6cc'),
 'azul':hexs('1c2a9a 2f62e0 48a8ff 8ce0ff d8faff ffffff'),
 'lapd':hexs('23262f 40454f 626a74 8a939a b6bebf dfe5e0'),
 'toga':hexs('1e1030 3a1c54 5e2e7e 8848a4 b472c6 dcaae4'),
 'pelo':hexs('2a1a1e 503038 7c4c48 a87258 cc9c78 ecc8a4'),
 'cinz':hexs('24222e 454456 6c6c80 969aa6 c0c6c8 e8ece4'),
 'capuz':hexs('0c0a14 1a1626 2c263e 443c5a 625a7c'),
 'pap':hexs('5c5a72 9c9aac d0ccc8 efe8d6 fffbea ffffff'),
 'mus':hexs('16301f 28503a 3f7a4c 6aa65c'),
})
NUM={'4':('101','101','111','001','001'),'8':('111','101','111','101','111'),'2':('111','001','111','100','111'),'7':('111','001','010','010','010')}
def olhos(c,x,y,dor,r='azul',n=4,d=7,k=1.0):
    for a in(x,x+d):
        if dor: c.l([(a-2.2,y-2.2),(a+2.2,y+2.2)],1.3,'coal',0); c.l([(a+2.2,y-2.2),(a-2.2,y+2.2)],1.3,'coal',0)
        else: c.flat(c.ell(a,y,2.5*k,3.2*k),'coal',0); c.flat(c.ell(a+.6,y+.2,1.2*k,1.6*k),r,n)
def fogo(c,x,y,k,s=0,r='azul'):
    for a,l in((1,1),(.68,3),(.36,5)):
        c.flat(c.poly([(x-5*k*a,y),(x-6*k*a+s*.2,y-6*k*a),(x-2.5*k*a+s*.5,y-10*k*a),(x-1*k*a+s,y-18*k*a),(x+2.5*k*a+s*.5,y-10*k*a),(x+4*k*a+s*.7,y-13*k*a),(x+5.6*k*a+s*.2,y-5*k*a),(x+4*k*a,y)]),r,l)
def elos(c,p,w=2.2,r='st'):
    """corrente: argolas alternadas ao longo de um caminho"""
    p=curva4(p) if len(p)==4 else p; d=0; u=p[0]; k=0
    for q in p[1:]:
        d+=math.dist(u,q); u=q
        if d>=w*1.7:
            d=0; k+=1; c.e(*q,w if k%2 else w*.6,w*.75,r,.8,2)
            if k%2: c.px(q[0],q[1],'coal',0)
def senha(c,x,y,a=0):
    barra(c,x,y,a,-11,11,7,7,'pap',.9); n=a+90
    for k in(-9,-5.4,-1.8,1.8,5.4,9): c.e(*pol(*pol(x,y,a,k),n,-7),.9,.9,'pap',-1.8,1)
    c.l([pol(*pol(x,y,a,-8),n,-4),pol(*pol(x,y,a,8),n,-4)],1.1,'crm',2)
    for k,d in enumerate('4827'):
        for j,row in enumerate(NUM[d]):
            for u,v in enumerate(row):
                if v=='1': c.px(*pol(*pol(x,y,a,-7.3+k*4+u),n,-1.3+j),'coal',0)
def lapide(c,x,y,a,k=1.0):
    n=math.radians(a); u=lambda d,e:(x+(d*math.cos(n)-e*math.sin(n))*k,y+(d*math.sin(n)+e*math.cos(n))*k)
    t=[u(12*math.cos(math.radians(g)),-9+12*math.sin(math.radians(g))) for g in range(180,361,20)]
    c.f([(a_+2.6,b_-.4) for a_,b_ in [u(-12,22)]+t+[u(12,22)]],'lapd',-1.2,3,False)
    m=c.f([u(-12,22)]+t+[u(12,22)],'lapd',.4,5,False)
    q=c.poly([u(-9,19)]+[u(9*math.cos(math.radians(g)),-9+9*math.sin(math.radians(g))) for g in range(180,361,20)]+[u(9,19)],False)&m; c.shift(q,-1,m)
    # R.I.P.
    L={'R':('110','101','110','101','101'),'I':('1','1','1','1','1'),'P':('110','101','110','100','100')}; dx=-7
    for ch in 'RIP':
        for j,row in enumerate(L[ch]):
            for v,z in enumerate(row):
                if z=='1':
                    for e in(0,.9): c.px(*u(dx+v*1.3,-10+j*1.5+e*.6),'lapd',0)
        dx+=len(L[ch][0])*1.3+1.6
    for j in(2,6,10): c.l([u(-6,j),u(6 if j!=10 else 2,j)],1,'lapd',0,m)
    c.l([u(12,-3),u(6,3),u(9,8),u(5,14)],1.1,'lapd',0,m)
    for d,e,r_ in((-11,20,4),(-7,22,3.4),(9,21,3.6),(-12,14,2.4)): c.e(*u(d,e),r_,2.4,'mus',.8,2)
