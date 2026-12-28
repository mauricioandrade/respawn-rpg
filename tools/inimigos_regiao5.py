"""Paletas e pecas do castelo (cracha, chifre, olho em xis) que os outros geradores reaproveitam.
Os inimigos da regiao 5 saem de tools/inimigos_castelo.py."""
import os, sys, math
from inimigos_regiao4 import *
R.update({
 'dem':hexs('3c0a18 74142a b02636 dc4a44 f57e5e ffbe92'),
 'cafe':hexs('160a0c 2c1414 4a241c 74402c a87048 dcae7c'),
 'ardo':hexs('1c2230 323c50 4e5c74 74849a a2b0be d4dcdc'),
 'pret':hexs('0a0a14 161826 262a3e 3e4460 626a8c 98a2c0'),
 'mag': hexs('2a0a4a 5a1c8c 9238cc cc6cf4 eeb0ff fff0ff'),
 'cara':hexs('101c24 1e3a40 30605a 4c8c74 80bc92 c4ecb8'),
 'brs': hexs('6a1408 c43410 f8781c ffc040 fff0a0 ffffff'),
})
def xis(c,x,y,k=2.3,r='coal',n=0): c.l([(x-k,y-k),(x+k,y+k)],1.4,r,n); c.l([(x+k,y-k),(x-k,y+k)],1.4,r,n)
def cracha(c,x,y,k=1.0,s=0,topo=None):
    if topo: c.l([topo[0],(x,y)],1.1,'cob',3); c.l([topo[1],(x,y)],1.1,'cob',3)
    c.f([(x-4*k+s,y),(x+4*k+s,y),(x+4*k+s,y+9*k),(x-4*k+s,y+9*k)],'lin',1,2,False); c.flat(c.ell(x-1*k+s,y+3.6*k,1.6*k,1.6*k),'dem',2); c.l([(x-2*k+s,y+7*k),(x+2.6*k+s,y+7*k)],1,'coal',2)
def chifre(c,x,y,d,k=1.0,r='bone',q=.6):
    c.f([(x-3*k,y+1),(x+3*k,y),(x+d*7*k,y-5*k),(x+d*8*k,y-13*k),(x+d*3*k,y-8*k)],r,q,3)
