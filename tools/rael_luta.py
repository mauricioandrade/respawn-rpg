"""Folha de batalha longa do Rael. As serras forjadas saem de armas_seis.py, que troca a serra e chama folha().
Uso: python3 tools/rael_luta.py [pasta de assets]"""
import sys
import rael as M, luta_longa as B
from rael import *
LUZ=['st']; OLHO=['']; o_serra,o_cabeca=M.serra,M.cabeca; M.S=B.G
def serra(c,h,a,giro=0.):
    if a is not None: o_serra(c,h,a,giro)      # angulo None: a serra nao esta na mao
M.serra=serra
def cabeca(c,v,o):
    o_cabeca(c,v,o)
    if not OLHO[0] or v!='s': return
    X,Y=round(o[0]),round(o[1]); d=OLHO[0]
    for x in(31,38,39,40,41):
        for y in range(38,42): c.px(x+X,y+Y,sk,4)
    c.stamp(31+X,39+Y,{'fecha':['.','k'],'dor':['k','.','k'],'feliz':['k'],'pisca':['k','k']}[d],{'k':('baR',0)})
    c.stamp(38+X,38+Y,{'fecha':['....','....','kkkk'],'dor':['...k','.kk.','.kk.','...k'],'feliz':['....','.kk.','k..k'],'pisca':['....','....','kkkk']}[d],{'k':('baR',0)})
M.cabeca=cabeca
def nv(n): return LUZ[0],min(n+(LUZ[0]=='st'),len(R[LUZ[0]])-1)
def corte(cx,cy,r,a0,a1,w=8):
    """risco curvo do disco, largo no fim"""
    def f(c):
        for g,l in((1,1),(.7,3),(.36,5)):
            fo=[];de=[]
            for i in range(21):
                u=i/20; a=a0+(a1-a0)*u; d=w*g*u**.6*(1 if u<.94 else .6)/2
                fo.append((cx+math.cos(a)*(r+d),cy+math.sin(a)*(r+d))); de.append((cx+math.cos(a)*(r-d),cy+math.sin(a)*(r-d)))
            c.flat(c.poly(fo+de[::-1],False),*nv(l))
    return f
def fagulhas(x,y,a,n=7,d=16,ab=.9,sem=1):
    """jato de fagulhas saindo de (x,y) na direcao a"""
    def f(c):
        g=np.random.default_rng(sem)
        for i in range(n):
            u=a+g.uniform(-ab,ab); r=g.uniform(.3,1)*d; t=g.uniform(1.5,4)
            c.l([(x+math.cos(u)*r,y+math.sin(u)*r),(x+math.cos(u)*(r+t),y+math.sin(u)*(r+t))],1,'fire',int(g.integers(3,6)))
    return f
def fumaca(*ps): return lambda c:[c.e(x,y,r,r*.85,'lin',b-2.4,3) for x,y,r,b in ps]
CORACAO={1:['.a.a.','abaaa','aaaac','.aac.','..c..'],2:['.aa..aa.','abbaaaaa','abaaaaac','aaaaaaac','.aaaaac.','..aaac..','...ac...'],
 3:['.aa.....aa.','abba...aaaa','abaaa.aaaac','aaaa..aaaac','.aaaa..aac.','..aa..aac..','...aa..c...','....a......']}   # 3 = partido
def amor(x,y,k): return lambda c:c.stamp(x,y,CORACAO[k],{'a':('crm',3),'b':('crm',4),'c':('crm',2)})
junto=B.junto; Z=.121
def q(olho='',**p): return olho,p
GUARDA=dict(hb=(42,66),st=.7,lean=-1,hf=(24,65))
QUADROS=[
 q(**GUARDA,wa=-.75,giro=0), q(**GUARDA,wa=-.72,giro=Z), q(**GUARDA,wa=-.7,bob=1,giro=2*Z), q(**GUARDA,wa=-.72,bob=1,giro=3*Z), q('fecha',**GUARDA,wa=-.72,giro=Z),
 # da a partida, ergue, leva para tras
 q(hf=(25,64),hb=(47,57),wa=-.4,lean=1,bob=1,st=.6,giro=.05,fx=junto(fumaca((12,42,2.6,.6),(8,37,1.8,1)))), q(hf=(26,49),hb=(50,58),wa=-.1,lean=3,bob=1,st=.5,giro=.2,fx=fagulhas(24,24,-1.6,5,13,1.2,2)), q(hf=(44,47),hb=(54,58),wa=.62,lean=6,bob=1,st=.5,giro=.35),
 # desce a serra, e ela raspa no chao
 q(hf=(17,62),hb=(27,67),wa=-1.7,lean=-8,ext=1,st=1.1,giro=.5,fx=junto(corte(22,58,31,4.9,3.3,10),fagulhas(-4,66,2.4,9,14,1,3))), q(hf=(18,69),hb=(30,68),wa=-2.05,lean=-8,ext=1,st=1.1,giro=.72,fx=fagulhas(2,86,-.75,13,24,.55,4)),
 q(hf=(20,68),hb=(37,67),wa=-1.8,lean=-5,st=.9,giro=.9,fx=fagulhas(3,82,-.9,4,12,.6,5)), q(hf=(22,66),hb=(40,66),wa=-1.2,lean=-3,st=.8,giro=1.02),
 q('dor',hf=(25,60),hb=(56,60),wa=-.9,lean=7,st=-.5,giro=.2),
 # acelera: cada vez mais fagulha e fumaca
 q('fecha',hf=(23,56),hb=(36,61),wa=-.25,lean=1,st=.6,giro=0,fx=fagulhas(19,42,-2.2,4,12,1.3,6)), q('fecha',hf=(23,55),hb=(36,60),wa=-.25,lean=1,st=.6,giro=.17,fx=junto(fumaca((6,30,2.2,.8)),fagulhas(19,41,-2.2,8,15,1.5,7))),
 q('fecha',hf=(23,55),hb=(36,60),wa=-.25,lean=1,st=.6,giro=.34,fx=junto(fumaca((5,25,3,.8),(12,20,2,1.2)),fagulhas(19,41,-2.2,13,18,1.7,8))), q('fecha',hf=(23,56),hb=(36,61),wa=-.25,lean=1,st=.6,giro=.51,fx=junto(fumaca((3,20,2.4,1),(13,15,1.6,1.4)),fagulhas(19,42,-2.2,10,17,1.6,9))),
 q(hf=(16,58),hb=(55,58),wa=-1.5,lean=-7,ext=1,st=1.1,giro=.68,fx=junto(lambda c:c.flat(c.ell(-6,58,3.4),*nv(5)),fagulhas(-6,58,math.pi,16,13,1,10))), q(hf=(17,59),hb=(54,59),wa=-1.5,lean=-6,ext=1,st=1,giro=.85,fx=fagulhas(-5,59,math.pi,8,15,1.2,11)),
]
def quadro(p,giro=None,extra=None):
    OLHO[0],k=p; k=dict(k); f=k.pop('fx',None); B.GIRO[0]=giro
    def fx(c):
        if f: f(c)
        if extra: B.GIRO[0]=None; extra(c)
    im=M.corpo('s',dict(k,fx=fx,**M.G)); B.GIRO[0]=None; OLHO[0]=''
    return im
def derrota():
    """a serra morre soltando fumaca, e o coracao dele parte"""
    chao=lambda g,*fs:lambda c:(o_serra(c,(-5.5,64),math.pi+.08,g),[f(c) for f in fs])
    a=quadro(q('dor',hf=(21,64),hb=(46,68),wa=-2.5,lean=-1,bob=5,st=.6,giro=.1,fx=fagulhas(9,80,-2.4,4,9,.6,12)))
    b=quadro(q('fecha',hf=(24,68),hb=(38,68),wa=None,lean=-6,bob=11,st=.7),None,chao(.2,fumaca((-10,57,2,.6))))
    m=quadro(q('fecha',hf=(28,60),hb=(56,60),wa=None,st=.3),B.gira(64,91,48,-16,-11),chao(.2,fumaca((-12,51,2.6,.6),(-8,45,1.8,1))))
    d=quadro(q('fecha',hf=(31,70),hb=(48,68),wa=None,st=.2),B.gira(64,91,90,-36,-15),chao(.2,fumaca((-13,43,2.2,.8),(-9,37,1.5,1.2)),amor(44,44,3)))
    return [a,b,m,d]
def vitoria():
    """serra para o alto e um coracao para a plateia"""
    return [quadro(q(hf=(24,61),hb=(40,62),wa=-.4,bob=2,st=.5,giro=.1)),
     quadro(q('pisca',hf=(20,46),hb=(48,62),wa=-.25,bob=-1,ext=1,st=.5,giro=.24,fx=junto(fagulhas(16,30,-1.8,6,15,1.3,13),amor(56,24,1)))),
     quadro(q('pisca',hf=(20,45),hb=(48,62),wa=-.25,bob=-1,ext=1,st=.5,giro=.36,fx=junto(fagulhas(16,29,-1.8,6,15,1.3,14),amor(56,16,2),amor(67,30,1))))]
def folha(luz='st',ponta=None):
    LUZ[0]=luz; return B.enfileira([quadro(p) for p in QUADROS]+derrota()+vitoria())
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    folha().save(f'{saida}/herois/rael_batalha.png')
