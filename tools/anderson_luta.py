"""Folha de batalha longa do Anderson Cagnin. Com arma forjada ele atira com a pistola de tinta: armas_seis.py troca o frasco da mao
e chama folha(). Uso: python3 tools/anderson_luta.py [pasta de assets]"""
import sys
import anderson as M, luta_longa as B
from anderson import *
OLHO=['']; o_cabeca=M.cabeca; M.S=B.G; junto=B.junto
def cabeca(c,v,o,vira=0):
    o_cabeca(c,v,o,vira)
    d=OLHO[0]
    if not d or v!='s': return
    X,Y=round(o[0]),round(o[1]); k={'k':('hrM',0),'s':(sk,4),'b':(sk,0),'w':('lin',4)}
    c.stamp(31+X,39+Y,{'fecha':['ss','kk'],'dor':['ks','sk'],'feliz':['sk','ks']}[d],k)
    c.stamp(36+X,39+Y,{'fecha':['sss','kkk'],'dor':['skk','kks'],'feliz':['sks','ksk']}[d],k)
    if d=='dor': c.stamp(32+X,45+Y,['bbb','bwb'],k)
    if d=='feliz': c.stamp(32+X,45+Y,['wwwb','.bb.'],k)
M.cabeca=cabeca
def espirro(x,y,r,cor,n=9,sem=1,cheio=1.):
    """mancha de tinta que estoura: miolo, pontas e respingos"""
    def f(c):
        g=np.random.default_rng(sem); Q=[]
        for i in range(n*2):
            a=i*math.pi/n; d=r*(g.uniform(.95,1.5) if i%2==0 else g.uniform(.5,.68)); Q.append((x+math.cos(a)*d,y+math.sin(a)*d))
        if cheio: c.flat(c.poly(Q),cor,2); c.flat(c.ell(x,y,r*.62,r*.58),cor,3); c.flat(c.ell(x-r*.22,y-r*.24,r*.2,r*.16),cor,4)
        for i in range(n):
            a=g.uniform(0,2*math.pi); d=r*g.uniform(1.5,2.1); k=g.uniform(.8,1.7); c.flat(c.ell(x+math.cos(a)*d,y+math.sin(a)*d*.9,k,k),TINTAS[i%3],3)
    return f
def bolha(*ps): return M.bolhas(ps)
def sobe(u):
    """as tres cores subindo em volta dele; u vai de 0 a 1 e repete"""
    def f(c):
        for x,y,r,d in((20,82,'cia',0),(25,78,'mag',.5),(54,80,'amr',.25),(58,84,'cia',.75),(61,76,'mag',.1),(16,80,'amr',.7)):
            w=(u+d)%1; z=y-w*44; h=3.6*(1-w*.6); c.l([(x,z+h),(x,z-h)],1.6,r,3); c.px(x,z-h-1.6,r,4)
    return f
def poca(*ps):
    def f(c):
        for x,w,r in ps: c.flat(c.ell(x,91.4,w,1.9),r,2); c.flat(c.ell(x-w*.15,91,w*.7,1),r,3); c.l([(x-w*.5,90.6),(x-w*.15,90.6)],.8,r,4)
    return f
def cacos(c):
    for a,b in(((-6,88),(-3,85)),((1,89),(3,86)),((5,90),(7,88))): c.l([a,b],1.4,'bon',4)
    c.l([(9,89),(12,89)],2,'mad',3)
def q(olho='',**p): return olho,p
GUARDA=dict(hf=(25,61),hb=(43,62),st=.7,lean=-1); BEBE=dict(hb=(47,63),st=.4,f=0)
QUADROS=[
 # a formula borbulha na mao
 q(**GUARDA,sw=.7,fx=bolha((23,45,1.2,'mag'))), q(**GUARDA,sw=1,fx=bolha((22,42,1.5,'mag'),(25,46,.9,'mag'))), q(**GUARDA,bob=1,sw=1.2,fx=bolha((23,38,1.1,'mag'),(24,44,1.3,'mag'))), q(**GUARDA,bob=1,sw=.9,fx=bolha((25,41,1,'mag'))), q('fecha',**GUARDA,sw=1,fx=bolha((22,42,1.5,'mag'),(25,46,.9,'mag'))),
 # pinga o amarelo, sacode e arma o arremesso
 q(hf=(25,64),hb=(33,57),lean=1,bob=1,st=.6,alto=(28,49,'amr',.62,-2.2),fx=bolha((23,52,1,'amr'))), q(hf=(29,50),hb=(42,60),lean=3,bob=1,st=.5,wa=.3,sw=-.4,cor='mag',fx=bolha((24,34,1.8,'mag'),(31,31,1.3,'amr'),(28,27,1,'mag'))), q(hf=(56,43),hb=(33,61),lean=6,st=.3,wa=.8,sw=-1,bob=1,fx=bolha((61,31,1.5,'amr'),(56,28,1.1,'mag'))),
 # arremessa, e a mancha estoura
 q(hf=(17,54),hb=(49,62),lean=-8,ext=1,st=1.1,sw=2.8,f=0,alto=(1,50,'mag',1.02,-1),fx=bolha((10,45,1.6,'mag'),(15,40,1.2,'amr'),(20,36,.9,'mag'))), q(hf=(17,60),hb=(48,63),lean=-8,ext=1,st=1.1,sw=2.2,f=0,fx=espirro(-8,58,7.5,'mag',8,3)),
 q(hf=(21,64),hb=(45,64),lean=-5,st=.9,sw=1.2,f=0,fx=junto(espirro(-8,60,8.5,'mag',8,5),espirro(-2,52,2.6,'amr',6,6),espirro(-14,67,2.6,'cia',6,7))), q(hf=(32,68),hb=(44,63),lean=-2,st=.8,sw=.5,f=0,fx=espirro(-8,66,8,'mag',10,9,0)),
 q('dor',hf=(34,62),hb=(53,58),lean=7,st=-.5,sw=-1.6,wa=.7,fx=bolha((38,46,1.6,'mag'),(42,51,1.1,'mag'),(31,44,1,'mag'))),
 # bebe a formula, e as tres cores sobem por ele
 q('fecha',hf=(28,55),lean=1,sw=.4,**BEBE,alto=(28,49,'cia',1,.8),fx=sobe(0)), q('fecha',hf=(28,53),lean=2,sw=.9,**BEBE,alto=(28,47,'cia',1,1),fx=sobe(.25)), q('fecha',hf=(28,52),lean=3,sw=1.3,**BEBE,alto=(28,46,'cia',1,1.15),fx=sobe(.5)), q('fecha',hf=(28,53),lean=2,sw=.9,**BEBE,alto=(28,47,'cia',1,1),fx=sobe(.75)),
 q(hf=(17,55),hb=(51,54),lean=-7,ext=1,st=1.1,sw=2.4,cor='amr',wa=-.9,fx=junto(espirro(1,43,4.2,'amr',7,11),bolha((-8,38,1.6,'amr'),(-11,45,1.2,'cia')))), q(hf=(18,57),hb=(51,55),lean=-6,ext=1,st=1,sw=1.6,cor='amr',wa=-.9,fx=junto(bolha((-4,40,2.2,'amr'),(-12,36,1.6,'mag'),(-15,44,1.8,'cia'),(4,36,1.2,'amr'),(-19,39,1.1,'amr')))),
]
def jato(x,y,d):
    """gotas das tres tintas saindo do cano"""
    return bolha(*[(x-3-i*d,y+(i%2)*1.6-.8,2.8-i*.35,TINTAS[i%3]) for i in range(5)])
def arma(wa=-.2): return lambda c:M.frasco(c,6,82,'mag',1.05,wa)   # a pistola no chao
PISTOLA={i:q('fecha' if i==4 else '',**GUARDA,bob=i in(2,3),sw=(.7,1,1.2,.9,1)[i]) for i in range(5)}   # quadros que mudam com a pistola na mao
PISTOLA.update({
 5:q(hf=(27,63),hb=(33,64),lean=1,bob=1,st=.6,wa=-.05), 6:q(hf=(31,59),hb=(37,63),lean=3,bob=1,st=.5,sw=-.4,fx=bolha((8,57,1.6,'mag'),(5,54,1,'cia'))), 7:q(hf=(34,58),hb=(40,62),lean=5,bob=1,st=.4,sw=-1,fx=junto(bolha((10,56,3,'mag')),bolha((6,52,1.4,'amr'),(5,60,1.4,'cia')))),
 8:q(hf=(18,56),hb=(49,62),lean=-7,ext=1,st=1.1,sw=2.8,fx=jato(-4,53,4)), 9:q(hf=(22,54),hb=(48,62),lean=-4,ext=1,st=1.1,sw=2.2,wa=.1,fx=espirro(-12,53,5.5,'mag',8,3)),
 10:q(hf=(22,58),hb=(46,63),lean=-4,st=.9,sw=1.2,fx=espirro(-13,56,6,'mag',9,5,0)), 11:q(hf=(24,61),hb=(44,63),lean=-2,st=.8,sw=.5), 12:q('dor',hf=(32,62),hb=(53,58),lean=7,st=-.5,sw=-1.6,wa=.3),
 17:q(hf=(18,55),hb=(51,54),lean=-7,ext=1,st=1.1,sw=2.4,fx=junto(espirro(-7,52,4.4,'amr',7,11),bolha((-16,50,1.8,'cia')))), 18:q(hf=(21,54),hb=(51,55),lean=-5,ext=1,st=1,sw=1.6,wa=.05,fx=jato(-5,49,4))})
def quadro(p,giro=None,extra=None):
    OLHO[0],k=p; k=dict(k); f=k.pop('fx',None); B.GIRO[0]=giro
    def fx(c):
        if f: f(c)
        if extra: B.GIRO[0]=None; extra(c)
    im=M.corpo('s',dict(k,fx=fx,**M.G)); B.GIRO[0]=None; OLHO[0]=''
    return im
def derrota(pistola):
    """o frasco quebra, os cartuchos vazam e ele cai na propria tinta"""
    a=quadro(q('dor',hf=(23,64),hb=(46,66),lean=-1,bob=5,st=.6,f=0),None,(lambda c:M.frasco(c,12,78,'mag',1.05,-.7)) if pistola else lambda c:M.frasco(c,8,77,'mag',1,-1.1)); resto=arma() if pistola else cacos
    b=quadro(q('fecha',hf=(26,68),hb=(40,68),lean=-6,bob=11,st=.7,f=0),None,junto(poca((3,8,'mag')),resto,espirro(3,84,3,'mag',5,13,0)))
    m=quadro(q('fecha',hf=(28,60),hb=(56,60),st=.3,f=0),B.gira(64,91,48,-16,-11),junto(poca((3,11,'mag'),(62,7,'cia')),resto,bolha((66,80,1.4,'cia'),(70,73,1.2,'amr'),(61,84,1.1,'mag'))))
    d=quadro(q('fecha',hf=(31,70),hb=(48,68),st=.2,f=0),B.gira(64,91,90,-36,-15),junto(poca((2,13,'mag'),(66,14,'amr'),(36,24,'cia')),resto))
    return [a,b,m,d]
def vitoria(pistola):
    """a mistura deu certo: frasco para o alto e tinta de tres cores"""
    V=dict(hf=(20,46),hb=(50,62),wa=-.15,bob=-1,ext=1,st=.5,cor='cia')
    if pistola:
        V.update(wa=.7); return [quadro(q(hf=(26,61),hb=(44,62),bob=2,st=.5)),
         quadro(q('feliz',**V,sw=1,fx=bolha((2,24,2,'cia'),(-4,18,1.6,'mag'),(6,16,1.6,'amr'),(-10,25,1.2,'amr')))),
         quadro(q('feliz',**V,sw=1.6,fx=bolha((-1,20,1.7,'cia'),(-9,13,1.9,'mag'),(5,9,1.8,'amr'),(-14,21,1.3,'amr'),(1,27,1.2,'mag'))))]
    return [quadro(q(hf=(26,61),hb=(44,62),bob=2,st=.5,cor='cia',fx=bolha((24,44,1.3,'cia')))),
     quadro(q('feliz',**V,sw=1,fx=bolha((18,27,2,'cia'),(11,22,1.6,'mag'),(25,20,1.6,'amr'),(8,31,1.1,'amr'),(16,14,1.2,'cia')))),
     quadro(q('feliz',**V,sw=1.6,fx=bolha((19,24,1.6,'cia'),(7,17,1.9,'mag'),(29,13,1.8,'amr'),(3,28,1.3,'amr'),(15,8,1.4,'cia'),(21,31,1.1,'mag'))))]
def folha(luz=None,ponta=None):
    """ponta: so vem com arma forjada"""
    return B.enfileira([quadro(PISTOLA.get(i,p) if ponta else p) for i,p in enumerate(QUADROS)]+derrota(ponta)+vitoria(ponta))
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    folha().save(f'{saida}/herois/anderson_batalha.png')
