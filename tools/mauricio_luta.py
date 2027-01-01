"""Folha de batalha longa do Mauricio Joker. Os malhetes forjados saem de armas_seis.py, que troca o malhete e chama folha().
Uso: python3 tools/mauricio_luta.py [pasta de assets]"""
import sys
import mauricio as M, luta_longa as B
from mauricio import *
LUZ=['lat']; BRILHO=[False]; o_martelo,o_cabeca=M.martelo,M.cabeca; M.S=B.G
def martelo(c,h,a):
    if a is not None: o_martelo(c,h,a)      # angulo None: o malhete nao esta na mao
M.martelo=martelo
def cabeca(c,v,o):
    """ele nunca tira os oculos: em vez de piscar, a lente brilha; na dor, a boca abre"""
    o_cabeca(c,v,o)
    if not BRILHO[0] or v!='s': return
    X,Y=round(o[0]),round(o[1])
    if BRILHO[0]=='dor': c.stamp(32+X,45+Y,['kkk','kdk'],{'k':(sk,0),'d':('pap',4)}); return
    c.stamp(30+X,38+Y,['..w.','.w..'],{'w':('st',6)}); c.stamp(36+X,38+Y,['..ww','.ww.','ww..'],{'w':('st',6)})
    if BRILHO[0]=='feliz': c.stamp(32+X,45+Y,['...k','kkk.'],{'k':(sk,0)})
M.cabeca=cabeca
def nv(n): return LUZ[0],min(n,len(R[LUZ[0]])-1)
def corte(cx,cy,r,a0,a1,w=8):
    """risco curvo do malhete, largo no fim"""
    def f(c):
        for g,l in((1,2),(.7,3),(.36,5)):
            fo=[];de=[]
            for i in range(21):
                u=i/20; a=a0+(a1-a0)*u; d=w*g*u**.6*(1 if u<.94 else .6)/2
                fo.append((cx+math.cos(a)*(r+d),cy+math.sin(a)*(r+d))); de.append((cx+math.cos(a)*(r-d),cy+math.sin(a)*(r-d)))
            c.flat(c.poly(fo+de[::-1],False),*nv(l))
    return f
def batida(x,y,k):
    """a martelada no chao: riscos abrindo"""
    def f(c):
        for a in(-2.9,-2.35,-1.57,-.8,-.25): c.l([(x+math.cos(a)*11*k,y+math.sin(a)*9*k),(x+math.cos(a)*16*k,y+math.sin(a)*13*k)],1.6,*nv(4))
    return f
def selo(x,y,k,g=0.):
    """carimbo da maldicao crescendo em volta dos autos"""
    def f(c):
        r=7+2.2*k
        for i in range(6+2*k):
            a=g+i*2*math.pi/(6+2*k); c.l([(x+r*math.cos(a),y+r*math.sin(a)),(x+(r+2.6)*math.cos(a),y+(r+2.6)*math.sin(a))],1,'bor',4 if i%2 else 5)
    return f
def folhas(*ps):
    """papeis soltos dos autos"""
    def f(c):
        for x,y,a in ps:
            t=rot((x,y),a); c.flat(c.poly([t(-3.6,-4.8),t(3.6,-4.8),t(3.6,4.8),t(-3.6,4.8)],False),'pap',4)
            for l in(-2.4,0,2.4): c.l([t(-2,l),t(2,l)],.8,'pap',1)
    return f
junto=B.junto
def q(olho='',**p): return olho,p
GUARDA=dict(hf=(22,64),hb=(43,62),st=.7,lean=-1); MAG=dict(wa=2.9,hb=(50,62),lean=1,st=.5)
QUADROS=[
 q(**GUARDA,wa=-.4,sw=.7), q(**GUARDA,wa=-.38,sw=1.1), q(**GUARDA,wa=-.36,bob=1,sw=1.3), q(**GUARDA,wa=-.38,bob=1,sw=.9), q('brilho',**GUARDA,wa=-.38,sw=1.1),
 # ergue o malhete e leva para tras
 q(hf=(24,62),hb=(46,58),wa=-.15,lean=1,bob=1,st=.6,sw=.2), q(hf=(30,50),hb=(50,57),wa=.1,lean=3,bob=1,st=.5,sw=-.4), q(hf=(43,46),hb=(53,56),wa=.75,lean=6,bob=1,st=.4,sw=-1),
 # a sentenca: martelada no chao
 q(hf=(20,60),hb=(28,66),wa=-1.5,lean=-8,ext=1,st=1.1,sw=2.8,fx=corte(24,58,30,4.9,3.2,10)), q(hf=(20,68),hb=(30,68),wa=-1.95,lean=-8,ext=1,st=1.1,sw=2.2,fx=batida(6,88,1)),
 q(hf=(21,68),hb=(37,65),wa=-1.8,lean=-5,st=.9,sw=1.2,fx=batida(6,88,1.3)), q(hf=(22,66),hb=(41,63),wa=-1.1,lean=-3,st=.8,sw=.5),
 q('dor',hf=(27,62),hb=(54,59),wa=-.7,lean=7,st=-.5,sw=-1.6),
 # le a condenacao: o carimbo cresce em volta dos autos
 q(hf=(28,49),sw=.5,**MAG,livro=(26,41,-.15),fx=selo(26,41,0)), q(hf=(28,48),sw=1,**MAG,livro=(26,40,-.1),fx=selo(26,40,1,.3)), q('brilho',hf=(28,47),sw=1.5,**MAG,livro=(26,39,-.15),fx=junto(selo(26,39,2,.6),folhas((10,30,.5)))), q('brilho',hf=(28,48),sw=1,**MAG,livro=(26,40,-.2),fx=junto(selo(26,40,1,.9),folhas((8,25,.9),(41,17,-.4)))),
 # arremessa
 q(hf=(18,56),hb=(51,56),wa=2.6,lean=-7,ext=1,st=1.1,sw=2.4,livro=(4,52,-.7),fx=folhas((14,44,.4))), q(hf=(19,58),hb=(51,57),wa=2.4,lean=-6,ext=1,st=1,sw=1.6,livro=(-12,50,-1.5),fx=folhas((3,43,.9),(-4,60,-.5))),
]
def quadro(p,giro=None,extra=None):
    BRILHO[0],k=p; k=dict(k); f=k.pop('fx',None); B.GIRO[0]=giro
    def fx(c):
        if f: f(c)
        if extra: B.GIRO[0]=None; extra(c)
    im=M.corpo('s',dict(k,fx=fx,**M.G)); B.GIRO[0]=None; BRILHO[0]=''
    return im
def derrota():
    """o malhete cai e os autos desabam em cima dele"""
    chao=lambda *fs:lambda c:(o_martelo(c,(-11,67),math.pi+.06),[f(c) for f in fs])   # em pe, apoiado na cabeca
    a=quadro(q('dor',hf=(21,66),hb=(46,66),wa=-2.0,lean=-1,bob=5,st=.6,sw=.4))
    b=quadro(q('dor',hf=(26,68),hb=(40,68),wa=None,lean=-6,bob=11,st=.7),None,chao(folhas((52,8,.4),(30,4,-.5))))
    m=quadro(q(hf=(28,60),hb=(56,60),wa=None,st=.3,sw=1),B.gira(64,91,48,-16,-11),chao(folhas((46,26,.9),(62,12,-.3),(30,16,.2))))
    d=quadro(q(hf=(31,70),hb=(48,68),wa=None,st=.2),B.gira(64,91,90,-36,-15),chao(folhas((50,74,1.3),(30,70,1.9),(64,62,.3))))
    return [a,b,m,d]
def vitoria():
    """malhete para o alto, oculos brilhando: caso encerrado, e os autos voam"""
    V=dict(hf=(20,47),hb=(50,62),wa=-.2,bob=-1,ext=1,st=.5)
    return [quadro(q(hf=(25,62),hb=(44,62),wa=-.3,bob=2,st=.5)),
     quadro(q('feliz',**V,sw=1,fx=folhas((58,24,.4),(66,46,-.6),(-8,58,.3)))),
     quadro(q('feliz',**V,sw=1.6,fx=folhas((60,30,-.3),(64,53,.5),(-10,64,-.4))))]
def folha(luz='lat',ponta=None):
    LUZ[0]=luz; return B.enfileira([quadro(p) for p in QUADROS]+derrota()+vitoria())
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    folha().save(f'{saida}/herois/mauricio_batalha.png')
