"""Pecas comuns das folhas de batalha longas (26 quadros), usadas por <nome>_luta.py.
Ordem: 0-3 guarda, 4 piscando, 5-7 preparo, 8-9 golpe, 10-11 volta, 12 dano, 13-16 canalizando, 17-18 soltando a magia,
19-22 derrota, 23-25 vitoria."""
from herois import *
GIRO=[None]   # a funcao que gira o desenho, enquanto o heroi cai
class G(S):
    """tela que sabe girar: as formas giram, a luz nao"""
    def _t(s,p):
        q=S._t(s,p); return GIRO[0](q) if GIRO[0] else q
    def px(s,x,y,r,l):
        if not GIRO[0]: return S.px(s,x,y,r,l)
        (X,Y),=GIRO[0]([(x+s.g[0]+.5,y+s.g[1]+.5)]); Cv.px(s,math.floor(X),math.floor(Y),r,l)
def gira(px,py,g,dx=0,dy=0):
    """gira em volta de (px,py), em graus, e depois desloca"""
    a=math.radians(g); c,s=math.cos(a),math.sin(a)
    return lambda p:[(px+dx+(x-px)*c-(y-py)*s,py+dy+(x-px)*s+(y-py)*c) for x,y in p]
def junto(*fs): return lambda c:[f(c) for f in fs]
def enfileira(Q):
    b=Image.new('RGBA',(128*len(Q),96)); [b.paste(f,(128*i,0)) for i,f in enumerate(Q)]
    return b
