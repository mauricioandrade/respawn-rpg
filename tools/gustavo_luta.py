"""Folha de batalha longa do Gustavo. Os arcos forjados saem de armas_seis.py, que troca o arco e chama folha().
Uso: python3 tools/gustavo_luta.py [pasta de assets]"""
import sys
import gustavo as M, luta_longa as B
from gustavo import *
LUZ=['au','st']   # cor do brilho e do rastro, e da ponta da flecha
ARCO=[True]; o_arco=M.arco; M.S=B.G
def arco(c,h,a,puxa=0,flecha=True,cor='cr'):
    if ARCO[0]: o_arco(c,h,a,puxa,flecha,cor)
M.arco=arco
ALJAVA=[True]; LUTANDO=[False]; o_aljava,o_cabeca=M.aljava,M.cabeca
def aljava(c,x,y,a=.35):
    if ALJAVA[0]: o_aljava(c,x,y,a)
M.aljava=aljava
def cabeca(c,v,o):
    """na luta, os pixels soltos (oculos, boca, nariz) acompanham a cabeca; no mapa fica como era"""
    if not LUTANDO[0]: return o_cabeca(c,v,o)
    px=c.px; c.px=lambda x,y,r,l:px(x+round(o[0]),y+round(o[1]),r,l); o_cabeca(c,v,o); c.px=px
M.cabeca=cabeca
def mao_no_oculos(c): c.limb((52,51),(45,43),3.3,2.8,'cr',.4); c.l([(46,46.4),(48.6,43.6)],1.2,'au',3); hand(c,(43.4,41.4),sk)
def flecha(c,x,y,a):
    """flecha solta, com a ponta em x,y; a=0 aponta para a esquerda"""
    t=rot((x,y),a); c.l([t(3,0),t(18,0)],1.2,'pal',2); c.f([t(-1,0),t(4,-2.2),t(4,2.2)],LUZ[1],1.4,2,False)
    for s in(-1,1): c.l([t(15.4,s*1.6),t(18.4,s*2)],1,'crm',3)
def brilho(x,y,g=1):
    def f(c):
        for i in range(-2*g,2*g+1):
            l=5 if abs(i)<=g else 4; c.px(x+i,y,LUZ[0],l); c.px(x,y+i,LUZ[0],l)
    return f
def faiscas(*ps): return lambda c:[c.px(x,y,LUZ[0],l) for x,y,l in ps]
def risco(*ps): return lambda c:[c.l([(x0,y),(x1,y)],w,'lin',l) for x0,x1,y,w,l in ps]
junto=B.junto
GUARDA=dict(hf=(26,63),hb=(46,63),st=.5)
def q(**p): return p
QUADROS=[
 q(**GUARDA,sw=.5), q(**GUARDA,sw=1), q(**GUARDA,bob=1,sw=.7), q(**GUARDA,bob=1,sw=.1), q(**GUARDA,sw=1,fx=brilho(41,37)),
 # preparo: busca a flecha na aljava, encaixa, puxa
 q(hf=(24,60),hb=(54,43),mira=1,fl=0,lean=1,bob=1,st=.5,sw=.2,cot=(56,54)), q(hf=(21,55),hb=(30,54),mira=1,puxa=2,ext=1,lean=0,st=.7,sw=0,cot=(44,58)), q(hf=(20,53),hb=(41,51),mira=1,puxa=13,ext=1,lean=4,st=.9,sw=-.6,cot=(54,52)),
 # solta, e a corda ainda treme
 q(hf=(18,54),hb=(51,48),mira=1,puxa=-2,fl=0,ext=1,lean=-3,st=.9,sw=2.2,cot=(56,54),fx=junto(risco((-2,14,54,1.6,3),(2,12,51,.8,2),(4,15,57,.8,2)),lambda c:flecha(c,-20,54,0))),
 q(hf=(18,55),hb=(53,49),mira=1,puxa=1.6,fl=0,ext=1,lean=-3,st=.9,sw=2.6,cot=(57,55),fx=risco((-20,-8,54,1,3),(-14,-4,51,.8,2))),
 q(hf=(21,58),hb=(49,56),mira=1,fl=0,st=.7,lean=-2,sw=1.2,cot=(54,58)), q(hf=(24,61),hb=(47,61),mira=1,fl=0,st=.55,lean=-1,sw=.2,cot=(51,61)),
 q(hf=(24,60),hb=(55,55),wa=-.35,lean=7,st=-.5,sw=-1.8),
 # mira com calma: o brilho cresce na ponta da flecha
 q(hf=(20,51),hb=(40,49),mira=1,puxa=11,ext=1,lean=3,st=1,sw=.8,cot=(53,50),fx=brilho(1,51)), q(hf=(20,51),hb=(41,49),mira=1,puxa=12,ext=1,lean=3,st=1,sw=1.4,cot=(53,50),fx=junto(brilho(1,51,2),faiscas((-4,44,4),(8,58,3)))),
 q(hf=(20,50),hb=(42,48),mira=1,puxa=13,ext=1,lean=3,st=1,sw=1.9,cot=(54,49),fx=junto(lambda c:c.flat(c.ell(1,50,2.6),LUZ[0],5),brilho(1,50,3),faiscas((-6,42,4),(9,42,3),(8,59,4)))), q(hf=(20,51),hb=(42,49),mira=1,puxa=13,ext=1,lean=3,st=1,sw=1.2,cot=(54,50),fx=junto(brilho(1,51,2),brilho(42,37),faiscas((-7,48,3),(7,43,4)))),
 q(hf=(18,54),hb=(52,47),mira=1,puxa=-2,fl=0,ext=1,lean=-5,st=1,sw=2.8,cot=(56,54),fx=junto(lambda c:[c.l([(-6,54+d),(15,54+d)],w,LUZ[0],l) for d,w,l in((0,3.4,3),(0,1.6,5),(-5,1,3),(5,1,3))],lambda c:flecha(c,-21,54,0))),
 q(hf=(18,55),hb=(52,49),mira=1,puxa=1.6,fl=0,ext=1,lean=-4,st=.95,sw=1.7,cot=(56,55),fx=junto(lambda c:c.l([(-23,54),(-4,54)],1.2,LUZ[0],4),faiscas((-10,49,4),(0,58,3),(6,51,3)))),
]
def quadro(p,giro=None,extra=None,tem_arco=True,tem_aljava=True):
    ALJAVA[0]=tem_aljava
    k=dict(p); f=k.pop('fx',None); ARCO[0]=tem_arco; B.GIRO[0]=giro
    def fx(c):
        if f: f(c)
        if extra: B.GIRO[0]=None; extra(c)
    im=M.corpo('s',dict(k,fx=fx,**M.G)); ARCO[0]=True; B.GIRO[0]=None
    return im
def derrota():
    """a ultima flecha sai sem querer para o alto e cai do lado dele"""
    a=quadro(q(hf=(24,62),hb=(49,62),wa=0,lean=-1,bob=6,st=.5,sw=1))
    b=quadro(q(hf=(23,58),hb=(44,62),wa=0,lean=-5,bob=12,st=.7,sw=.4))
    m=quadro(q(hf=(30,58),hb=(51,58),st=.3,sw=-1),B.gira(64,91,48,-22,-9),B.junto(lambda c:o_arco(c,(-4,62),-.6,0,False),lambda c:flecha(c,20,8,1.3)),False)
    def chao(c):
        o_arco(c,(18,85.6),-math.pi/2,0,False); flecha(c,76,91,-math.pi/2+.25)
    d=quadro(q(hf=(33,67),hb=(47,66),st=.2,sw=-3),B.gira(64,91,90,-52,-14),chao,False,False)
    return [a,b,m,d]
def vitoria():
    """arco para cima e a mao ajeitando os oculos"""
    return [quadro(q(hf=(25,58),hb=(46,56),bob=1,mira=1,fl=0,st=.5,sw=-.3,cot=(53,58))),
     quadro(q(hf=(20,42),hb=(50,54),wa=-.12,bob=-1,mira=1,fl=0,ext=1,st=.5,sw=1.6,cot=(55,51),fx=junto(mao_no_oculos,brilho(33,36)))),
     quadro(q(hf=(20,43),hb=(50,54),wa=-.12,bob=-1,mira=1,fl=0,ext=1,st=.5,sw=.8,cot=(55,51),fx=junto(mao_no_oculos,brilho(33,36,2))))]
def folha(luz='au',ponta='st'):
    LUZ[:]=luz,ponta; LUTANDO[0]=True; Q=[quadro(p) for p in QUADROS]+derrota()+vitoria(); LUTANDO[0]=False
    return B.enfileira(Q)
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    folha().save(f'{saida}/herois/gustavo_batalha.png')
