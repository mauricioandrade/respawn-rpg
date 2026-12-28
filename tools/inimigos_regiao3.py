"""Paletas e pecas do deserto (oleo, poca, pneu, corpo de aneis, barril) que os outros geradores reaproveitam.
Os inimigos da regiao 3 saem de tools/inimigos_deserto.py."""
import os, sys, math
from inimigos_regiao2 import *
R.update({
 'bet':hexs('08080f 14141f 25253a 3d3f5e 6d7096 c4c8ea'),
 'gra':hexs('2a120e 5a2a1c 8f4a2c c0703e e2a066 f8d6a4'),
 'boi':hexs('24120e 4a2618 74402a 9f6242 c88e64 ecc198'),
 'bra':hexs('3a0a10 7a1418 b8281c e4522a ff8a44 ffc68a'),
 'fer':hexs('2a1410 5c2c1c 94502c c47c44 e4ac70 f8dcae'),
 'lat':hexs('14283a 1f4a64 2f7690 56a4b4 94d0d2 d4f4ee'),
 'cor':hexs('3a1a22 6e3038 a85450 d8887a f2bca4 ffe8d4'),
 'faro':hexs('6a4a18 c08c2c f8d050 fff09a fffbe0 ffffff'),
})
R['fan2']=hexs('3a4a6a 6a84a8 9cb8cc c4dce0 e4f4f0')
def pingo(c,x,y,h,w=2.0,r='bet'):
    """fio de oleo que escorre e termina em gota"""
    c.l([(x,y),(x,y+h)],w,r,1); c.e(x,y+h,w*.9,w*1.2,r,.6,2); c.px(x-.5,y+h-1,r,5)
def poca(c,x,w,y=90,r='bet'):
    m=c.f([(x-w,y),(x-w*.6,y-3),(x+w*.1,y-3.8),(x+w*.7,y-2.6),(x+w,y),(x+w*.6,y+1.8),(x-w*.6,y+1.8)],r,.1,3); c.l([(x-w*.5,y-1.6),(x-w*.1,y-2)],1,r,5,m); return m
def pneu(c,x,y,k,a=0):
    m=c.e(x,y,k,k,'coal',.6,5); c.flat(c.ell(x,y,k*.56,k*.56),'coal',0); c.e(x,y,k*.5,k*.5,'st',.2,4); c.e(x,y,k*.18,k*.18,'st',-1.4,2)
    for t in range(12):
        p=pol(x,y,a+t*30,k*.86); c.l([p,pol(x,y,a+t*30+7,k*1.02)],1.4,'coal',0,m)
    for t in range(5): c.px(*pol(x,y,a+t*72,k*.34),'st',0)
def pata(c,a,j,p,r='bet',q=0,w=2.2):
    c.limb(a,j,w,w*.8,r,q); c.limb(j,p,w*.8,w*.45,r,q); c.px(p[0]+1,p[1],r,4)
def corpo_anel(c,pts,w0,w1,r,passo=1,q=0):
    """tubo de aneis: cada gomo cobre o anterior"""
    p=curva4(pts); n=len(p)
    for k in range(0,n,passo):
        t=k/(n-1); w=w0+(w1-w0)*t; c.e(*p[k],w,w*.96,r,q+(.35 if (k//passo)%2 else -.25),max(3,w*.7))
    return p
def barril(c,x,y,a,k=1.0):
    n=a+90; e=lambda d,l:pol(*pol(x,y,a,d*k),n,l*k)
    m=c.f([e(-15,-9),e(-8,-11),e(8,-11),e(15,-9),e(15,9),e(8,11),e(-8,11),e(-15,9)],'crm',.2,9)
    for d in(-9,0,9): c.l([e(d,-11),e(d,11)],1.8,'crm',1,m)
    c.f([e(-5,-6),e(5,-6),e(5,6),e(-5,6)],'ama',.6,3,False); g=e(0,0); c.f([(g[0],g[1]-4*k),(g[0]+2.8*k,g[1]+1*k),(g[0],g[1]+3.4*k),(g[0]-2.8*k,g[1]+1*k)],'coal',0,2); return e
def chama(c,x,y,k,s=0):
    for a,r,l in((1,'fire',1),(.68,'fire',2.4),(.36,'fire',4)):
        c.f([(x-5*k*a,y),(x-6*k*a+s*.2,y-6*k*a),(x-2.5*k*a+s*.5,y-10*k*a),(x-1*k*a+s,y-17*k*a),(x+2.5*k*a+s*.5,y-10*k*a),(x+4*k*a+s*.7,y-13*k*a),(x+5.6*k*a+s*.2,y-5*k*a),(x+4*k*a,y)],r,l-2,2)
