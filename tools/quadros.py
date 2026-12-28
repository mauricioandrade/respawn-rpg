"""Doze quadros por inimigo, a partir das poses-chave de cada gerador.
Poses-chave: 0 guarda, 1 respirando, 2 preparo, 3 golpe, 4 volta, 5 dano, 6 caindo, 7 no chao.
Folha: 0-3 guarda, 4-8 ataque, 9 dano, 10-11 derrota."""
import math
class Q(int):
    """Vale a pose-chave nas escolhas (se i==3) e mistura duas poses nos numeros."""
    def __new__(cls,chave,a,b,t,atraso=None):
        o=int.__new__(cls,min(chave,5)); o.a,o.b,o.t=a,b,t; o.lag=t if atraso is None else atraso; return o
    @property
    def queda(s): return s.a-5 if s.a==s.b and s.a in(6,7) else 0      # 1 caindo, 2 no chao
def _mix(a,b,t,lag):
    if isinstance(a,dict): return {k:_mix(a[k],b[k],lag if k in('r','w') else t,lag) for k in a}
    if isinstance(a,(tuple,list)): return type(a)(_mix(p,q,t,lag) for p,q in zip(a,b))
    if isinstance(a,(int,float)): return a+(b-a)*t
    return a
def pose(tab,i,atrasado=False):
    if not isinstance(i,Q): return tab[i]
    n=len(tab)-1; a,b=tab[min(i.a,n)],tab[min(i.b,n)]; r=_mix(a,b,i.lag if atrasado else i.t,i.lag)
    if isinstance(r,tuple): r=tuple(tab[int(i)][k] if isinstance(v,str) else v for k,v in enumerate(r))
    return r
def queda(i): return i.queda if isinstance(i,Q) else 0
def tempos(folego=1.6,preparo=(2,0,2,.5),volta=(0,4,0,.5)):
    f=folego
    return [Q(0,0,1,0,f*.5),Q(0,0,1,f*.5,0),Q(0,0,1,f,f*.5),Q(0,0,1,f*.5,f),Q(*preparo),Q(2,2,2,0),Q(3,3,3,0),Q(4,4,4,0),Q(*volta),Q(5,5,5,0),Q(5,6,6,0),Q(5,7,7,0)]
def tomba(px,py,graus,dx=0,dy=0):
    """gira o desenho em volta de um ponto, sem girar a luz"""
    a=math.radians(graus); c,s=math.cos(a),math.sin(a)
    return lambda p:[(px+dx+(x-px)*c-(y-py)*s,py+dy+(x-px)*s+(y-py)*c) for x,y in p]
def corta_chao(im,pe):
    im.paste((0,0,0,0),(0,pe+1,im.width,im.height)); return im
