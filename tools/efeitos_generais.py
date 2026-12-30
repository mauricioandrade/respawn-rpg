"""Efeitos dos golpes dos generais demonio (regiao 5): gelo, estacas, mao de tora, carteira de trabalho e planeta.
Uso: python3 tools/efeitos_generais.py [pasta de saida]"""
from efeitos import *
R['gel']=hexs('1c4a8c 3a8cec 8ccaff d2efff ffffff')
R['tora']=hexs('2a140c 50281a 7e4628 aa6a3a d09858 f0cc90')
R['cart']=hexs('0c1a4a 1c3a94 3a66d8 7aa4ff')
def el(x,y,cx,cy,a,b): return ((x-cx)/a)**2+((y-cy)/b)**2<1
def gelo(i):
    """lascas de gelo correm pelo chao e estouram para cima"""
    w,h=96,64; o=vazio(w,h); x,y=grade(w,h); g=np.random.default_rng(31); f=(.25,.6,.95,1,.96,.7,.4)[i]
    for k in range(9):
        a=-36+k*9; alt=(14+g.random()*22)*f*(1-abs(a)/90); inc=a*.012; m=(y>30-alt)&(y<30)&(np.abs(x-a-(30-y)*inc)<(y-30+alt)*.2+.4)&(np.abs(x-a-(30-y)*inc)<5)
        if i>4: m&=(ruido(w,h,1.6,33)>(-.6+(i-4)*.35))
        pinta(o,m,'gel',2); pinta(o,m&(x-a-(30-y)*inc<-1),'gel',3); pinta(o,m&(x-a-(30-y)*inc>2),'gel',1)
    for k in range(12):
        an=g.random()*3.1; d=(8+g.random()*20)*(.5+i*.2); pinta(o,(np.abs(x-math.cos(an)*d*1.2)+np.abs(y-14+math.sin(an)*d))<(2.4 if i<5 else 1.4),'gel',4)
    return borda(o,R['gel'][0])
def estacas(i):
    """a floresta de farpas: estacas de madeira brotam do chao"""
    w,h=112,72; o=vazio(w,h); x,y=grade(w,h); g=np.random.default_rng(41); f=(.2,.55,.95,1.05,1,1,.7,.35)[i]
    for k in range(8):
        a=-42+k*12+g.random()*3; alt=(30+g.random()*26)*f*(1-abs(a)/110); inc=(g.random()-.5)*.5; u=x-a-(34-y)*inc; l=np.minimum(4.6,(y-34+alt)*.32); m=(y>34-alt)&(y<34)&(np.abs(u)<l)
        pinta(o,m,'tora',2); pinta(o,m&(u<-1.4),'tora',4); pinta(o,m&(u>2),'tora',1); pinta(o,m&(np.abs(u-.4)<.6)&(((y+k*5)//4)%3==0),'tora',0); pinta(o,m&(y<34-alt+5),'tora',5)
    for k in range(10): an=g.random()*3.1; d=(10+g.random()*26)*(.4+i*.14); pinta(o,el(x,y,math.cos(an)*d*1.3,20-math.sin(an)*d,2.6,1.1),'tora',3 if k%2 else 1)
    return borda(o,R['coal'][0])
def mao(i):
    """a mao de tora da estatua: chega aberta, estapeia e some em riscos"""
    w,h=64,64; o=vazio(w,h); x,y=grade(w,h); dx=(-14,-6,2,4)[i]; X=x-dx
    if i<3:
        for q in(-14,-4,8): pinta(o,(np.abs(y-q)<1)&(X<-10)&(X>-10-(i+1)*7),'osso',3)
    for k,(a,l) in enumerate(((-13,15),(-5,19),(3,18),(11,14))):
        m=(np.abs(y-a*1.05)<3.6)&(X>0)&(X<l); pinta(o,m,'tora',3); pinta(o,m&(y-a*1.05<-1.4),'tora',4); pinta(o,m&(np.abs(X-l*.55)<.7),'tora',1); pinta(o,(np.abs(y-a*1.05)<3)&(np.abs(X-l)<1.4),'tora',5)
    p=(np.abs(X+6)<10)&(np.abs(y)<17); pinta(o,p,'tora',2); pinta(o,p&(y<-9),'tora',3); pinta(o,p&(np.abs(np.hypot(X+5,y+1)-6)<.8),'tora',1); pinta(o,p&(np.abs(np.hypot(X+5,y+1)-2.6)<.8),'tora',1)
    d=linha(w,h,[(24+dx,18),(32+dx,9)],6); pinta(o,d,'tora',3)
    return borda(o,R['coal'][0])
def carteira(i):
    """a carteira de trabalho voando"""
    w,h=36,36; o=vazio(w,h); x,y=grade(w,h); a=math.radians(i*45-20); u=x*math.cos(a)+y*math.sin(a); v=-x*math.sin(a)+y*math.cos(a)
    m=(np.abs(u)<9)&(np.abs(v)<12); pinta(o,m,'cart',2); pinta(o,m&(u<-6.6),'cart',1); pinta(o,m&(u>7.4),'osso',4); pinta(o,m&(np.abs(u-.6)<4.2)&(np.abs(v+3)<3.6),'ouro',2); pinta(o,m&(np.abs(u-.6)<1.8)&(np.abs(v+3)<1.7),'ouro',4); pinta(o,m&(np.abs(u-.6)<4.6)&(np.abs(v-5.4)<.8),'ouro',3)
    return borda(o,R['coal'][0])
def planeta(i):
    """o planeta do Juizo Final, com anel e rastro"""
    w,h=88,88; o=vazio(w,h); x,y=grade(w,h); d=np.hypot(x-6,y-4); r=ruido(w,h,4,51+i)
    t=(np.abs((y-4)-(x-6)*.8)<20+r*8)&(x<6)&(x>-38+np.abs(r)*22)&(y<10); pinta(o,t,'fogo',2); pinta(o,t&(np.abs((y-4)-(x-6)*.8)<11+r*5),'fogo',4)
    b=d<25; tom=np.clip(((24-d)/9+(-(x-6)-(y-4))*.03+np.sin((y+x*.25)*.42+i*.8)*.55),0,4).astype(int)
    for k in range(5): pinta(o,b&(tom==k),'pena',k)
    q=np.hypot((x-6)*1.0,(y-4)*3.4+(x-6)*.9); an=(np.abs(q-34)<3.2)&((y-4)*3.4+(x-6)*.9>-9999)&~(b&((y-4)*3.4+(x-6)*.9<0)); pinta(o,an,'ouro',3); pinta(o,an&(np.abs(q-34)<1),'ouro',4)
    return borda(o,R['noi'][0])
GENERAIS={'gelo':(gelo,7),'estacas':(estacas,8),'mao_de_tora':(mao,4),'carteira':(carteira,8),'planeta':(planeta,4)}
def quadro_g(p): return GENERAIS[p[0]][0](p[1])
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','efeitos')
    os.makedirs(saida,exist_ok=True)
    for nome,(f,n) in GENERAIS.items(): folha([f(i) for i in range(n)]).save(f'{saida}/{nome}.png')
