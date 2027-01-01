"""Folha de batalha longa do Binga, em 26 quadros, com o cajado comum e com os tres forjados.
0-3 guarda, 4 piscando, 5-7 preparo, 8-9 golpe, 10-11 volta, 12 dano, 13-16 canalizando, 17-18 soltando a magia,
19-22 derrota, 23-25 vitoria. Uso: python3 tools/binga_luta.py [pasta de assets]"""
import sys
import armas
from armas import *
COR={'':'fire','furia':'brs','guarda':'frio','oficio':'mar'}   # fogo, rastro e brasas de cada cajado
FOGO=[0]; OLHO=['']; CHAPEU=[True]; GIRO=[None]; CAJADO=[True]; ATRAS=[None]
o_staff,o_eyes,o_hat,o_head=armas.staff,H.eyes,H.hat,H.head

class G(S):
    """tela que sabe girar: as formas giram, a luz nao"""
    def _t(s,p):
        q=S._t(s,p); return GIRO[0](q) if GIRO[0] else q
    def px(s,x,y,r,l):
        if not GIRO[0]: return S.px(s,x,y,r,l)
        (X,Y),=GIRO[0]([(x+s.g[0]+.5,y+s.g[1]+.5)]); Cv.px(s,math.floor(X),math.floor(Y),r,l)
H.S=G
def staff(c,h,a,fire=1):
    if not CAJADO[0] or ATRAS[0]=='feito': return
    o_staff(c,h,a,0); t=rot(h,a); x,y=t(0,-27); k=FOGO[0]
    if k is None: return
    if armas.AGORA[0]:       # o forjado ja tem a luz dele: so faisca em volta
        cor=COR[armas.AGORA[0]]
        for i,(u,w) in enumerate(((-7,-3),(6,-8),(-3,-11),(8,0))):
            if i==k%4 or (k>=4 and i==(k+2)%4): c.px(x+u,y+w,cor,4); c.px(x+u,y+w-1,cor,3)
        return
    dx,al,lg=[(0,7,0),(1.6,8.4,.2),(.4,6.4,.5),(-1.4,8,.1)][k%4]
    if k>=4: al+=3; lg+=.9
    c.fill(c.poly([(x-2.5-lg,y+1),(x-1.8-lg,y-3),(x+.4+dx,y-al),(x+2.6+lg,y-2.4),(x+2+lg,y+1.6)]),'fire',3,bias=-1,dith=0,edge=False)
    c.flat(c.ell(x+.1,y-1.4,1.1+lg*.6,1.8),'fire',4)
    if k in(1,3): c.px(x+dx*2,y-al-3,'fire',3)
H.staff=staff
def eyes(c,who,v,y,blink=False):
    if not OLHO[0] or who!='binga' or v!='s': return o_eyes(c,who,v,y,blink)
    k={'k':('hr',0),'s':('skB',2)}
    f={'fecha':(['..','..','kk','..'],['...','...','kkk','...']),'dor':(['k.','.k','k.','..'],['..k','kk.','..k','...']),
       'feliz':(['..','k.','.k','..'],['...','.k.','k.k','...'])}[OLHO[0]]
    c.stamp(31,y,f[0],k); c.stamp(37,y,f[1],k)
H.eyes=eyes
def hat(c,v,o,sw=0):
    if CHAPEU[0]: o_hat(c,v,o,sw)
    c.T=(o[0],-2.4,1)      # o cajado nao desce duas vezes quando o corpo desce
H.hat=hat
def head(c,who,v,o=(0,0)):
    if ATRAS[0]:           # cajado puxado para tras: passa por tras da cabeca
        h,a=ATRAS[0]; c.T=(o[0],-2.4,1); staff(c,h,a); ATRAS[0]='feito'
    o_head(c,who,v,o)
H.head=head
def chapeu_solto(c,x,y):
    """caido no chao, de pe e um pouco torto"""
    o_hat(c,'s',(x-40,y-33),1.5)
def arco(hx,hy,r0,r1,a0,a1,cauda=.5):
    """rastro do fogo, entre dois angulos do cajado (0 = para cima, negativo = para a frente)"""
    def f(c):
        for k0,k1,l in((r0,r1,1),(r0+2.4,r1-1.2,2),(r0+5,r1-2.6,3),(r0+7,r1-4,4)):
            n=18; fora=[];dentro=[]
            for i in range(n+1):
                u=i/n; a=a0+(a1-a0)*u; g=(u**cauda); m=(k0+k1)/2; d=(k1-k0)/2*g
                fora.append((hx+math.sin(a)*(m+d),hy-math.cos(a)*(m+d))); dentro.append((hx+math.sin(a)*(m-d),hy-math.cos(a)*(m-d)))
            c.flat(c.poly(fora+dentro[::-1],False),COR[armas.AGORA[0]],l)
    return f
def junto(*fs): return lambda c:[f(c) for f in fs]
def brasas(*ps): return lambda c:[c.px(x,y,COR[armas.AGORA[0]],l) for x,y,l in ps]
def burst(x,y,k):
    f=H.burst(x,y,k)
    def g(c):
        f(c); novo=(c.ramp=='fire')&c.ell(x,y,9*k,8.4*k); c.ramp[novo]=COR[armas.AGORA[0]]
    return g

def q(fogo=0,olho='',chapeu=True,**p): return (fogo,olho,chapeu,p)
GUARDA=dict(hf=(26,64),wa=-.1); BAIXO=dict(hf=(26,63),wa=-.1,bob=1)
QUADROS=[
 # 0-3 guarda, 4 piscando
 q(0,**GUARDA,sw=0,hs=0), q(1,**GUARDA,sw=.35,hs=-.6), q(2,**BAIXO,sw=.1,hs=-1.2), q(3,**BAIXO,sw=-.3,hs=.4),
 q(1,'fecha',**GUARDA,sw=.35,hs=-.6),
 # 5-7 preparo
 q(1,hf=(25,56),wa=.05,lean=1,stf=1,hb=(49,62),sw=-.3,bob=1,st=-.2), q(4,hf=(25,47),wa=.1,lean=3,stf=1,hb=(50,57),sw=-.8,hs=-1.6,st=-.4), q(5,hf=(35,50),wa=1.2,lean=5,stf=1,atras=1,hb=(51,55),sw=-1.2,hs=-2.4,st=-.5),
 # 8 golpe, 9 fim do golpe
 q(None,hf=(19,57),wa=-1.25,lean=-6,stf=1,ext=1,st=1,sw=1.8,hs=2.4,hb=(54,56),fx=junto(arco(19,57,19,36,.15,-1.3),burst(-10,46,1.15))),
 q(4,hf=(21,64),wa=-1.72,lean=-6,stf=1,ext=1,st=1,sw=2.2,hs=3,hb=(53,60),fx=brasas((-14,50,3),(-9,44,2),(-17,58,2),(-3,40,1))),
 # 10-11 volta
 q(1,hf=(23,64),wa=-1.0,lean=-4,stf=1,st=.7,sw=1,hs=1.2,hb=(50,62)), q(2,hf=(25,63),wa=-.45,lean=-1,stf=1,st=.3,sw=-.4,hs=-.8),
 # 12 dano
 q(0,'dor',hf=(23,59),wa=-.62,lean=7,st=-.6,stf=1,sw=-1.6,hs=3.4,hb=(56,55)),
 # 13-16 canalizando
 q(4,'fecha',hf=(25,49),wa=.02,lean=1,stf=1,hb=(53,52),fx=brasas((14,40,2),(37,12,3),(12,24,3))),
 q(5,'fecha',hf=(25,48),wa=.02,lean=1,stf=1,hb=(54,50),sw=.8,hs=-1.2,fx=junto(burst(25,20,.75),brasas((16,34,3),(35,9,2),(13,18,2)))),
 q(6,'fecha',hf=(25,47),wa=.02,lean=1,stf=1,hb=(54,48),sw=1.2,hs=-2,fx=junto(burst(25,19,1.05),brasas((17,28,3),(33,6,3),(14,12,2)))),
 q(7,'fecha',hf=(25,48),wa=.02,lean=1,stf=1,hb=(54,50),sw=.4,hs=-.8,fx=junto(burst(25,20,.9),brasas((18,22,2),(36,15,3),(14,30,2)))),
 # 17 solta a magia, 18 logo depois
 q(None,hf=(19,55),wa=-1.0,lean=-5,stf=1,ext=1,st=1,sw=2,hs=2.6,hb=(54,52),fx=burst(-2,39,1.3)),
 q(4,hf=(20,56),wa=-1.0,lean=-4,stf=1,ext=1,st=.9,sw=1.2,hs=1,hb=(53,54),fx=brasas((-14,30,3),(-18,38,2),(-9,24,2))),
]
def quadro(p,giro=None,extra=None,cajado=True):
    FOGO[0],OLHO[0],CHAPEU[0],k=p; GIRO[0]=giro; CAJADO[0]=cajado
    k=dict(k); f=k.pop('fx',None); ATRAS[0]=(k['hf'],k['wa']) if k.pop('atras',0) else None
    def fx(c):
        if f: f(c)
        if extra: GIRO[0]=None; extra(c)
    im=H.hero('binga','s',dict(k,fx=fx,size=(128,96),g=(24,0,1)))
    FOGO[0],OLHO[0],CHAPEU[0],GIRO[0],CAJADO[0]=0,'',True,None,True; ATRAS[0]=None
    return im
def gira(px,py,g,dx=0,dy=0):
    a=math.radians(g); c,s=math.cos(a),math.sin(a)
    return lambda p:[(px+dx+(x-px)*c-(y-py)*s,py+dy+(x-px)*s+(y-py)*c) for x,y in p]
def derrota():
    a=quadro(q(2,'dor',hf=(24,62),wa=-.03,lean=-1,bob=7,stf=1,hb=(45,67),sw=.6,hs=2.5,st=.3))      # joelhos cedem
    b=quadro(q(2,'fecha',hf=(25,56),wa=0,lean=-5,bob=13,stf=1,hb=(38,64),sw=-1,hs=4,st=.4))        # de joelhos, no cajado
    def no_chao(c):
        chapeu_solto(c,76,86); c.T=(0,0,1); o_staff(c,(14,86),-math.pi/2,0)
    def voando(c):
        o_hat(c,'s',(38,1),-2); c.T=(0,0,1); o_staff(c,(1,70),-.8,0)
    m=quadro(q(None,'fecha',False,hf=(31,60),wa=0,hb=(50,60),sw=.8),gira(64,91,48,-22,-9),voando,False)   # tomba de costas
    d=quadro(q(None,'fecha',False,hf=(34,67),wa=0,hb=(47,66),sw=.3),gira(64,91,90,-57,-13),no_chao,False)
    return [a,b,m,d]
def vitoria():
    br=lambda *p:brasas(*p)
    return [quadro(q(1,'feliz',hf=(25,58),wa=.08,bob=1,stf=1,hb=(49,61),sw=-.4,hs=-1)),
     quadro(q(4,'feliz',hf=(22,44),wa=-.16,bob=-1,stf=1,ext=1,hb=(50,62),sw=.8,hs=1.5,fx=br((10,8,3),(27,4,2),(5,16,2)))),
     quadro(q(5,'feliz',hf=(22,43),wa=-.16,stf=1,ext=1,hb=(50,62),sw=.3,hs=.4,fx=br((8,3,2),(28,9,3),(4,11,3)))),]
def quadros():
    return [quadro(p) for p in QUADROS]+derrota()+vitoria()
def folha(caminho=''):
    armas.AGORA[0]=caminho; Q=quadros(); armas.AGORA[0]=''
    b=Image.new('RGBA',(128*len(Q),96)); [b.paste(f,(128*i,0)) for i,f in enumerate(Q)]
    return b
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for k in armas.CAMINHOS: folha(k).save(f"{saida}/herois/binga{'_'+k if k else ''}_batalha.png")
