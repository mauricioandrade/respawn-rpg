"""Icones de 24x24 da arvore de habilidades, um por no. Uso: python3 tools/arvore.py [pasta de assets]"""
from lembrancas import *
R.update(esp=hexs('1c2a5a 3a58a8 6f9ae0 b4d8ff ffffff'))
L=lambda p,w: linha(24,24,p,w)
def I(): return novo(24,24)
def gota(o,x,y,cx,cy,r,c='azu'):
    m=el(x,y,cx,cy,r,r)|((np.abs(x-cx)<(y-cy+r*2.1)*.5)&(y<cy)&(y>cy-r*2.1)); pinta(o,m,c,3); pinta(o,m&(x>cx+r*.3),c,2); pinta(o,el(x,y,cx-r*.35,cy,r*.3,r*.4),c,4)
def raio(o,p=((14,2),(7,12),(12,12),(9,21)),w=2.6):
    pinta(o,L(p,w+1.6),'lrj',2); pinta(o,L(p,w),'ouro',3); pinta(o,L(p,1),'ouro',4)
def agua(o,x,y,cy=6):
    pinta(o,el(x,y,0,cy,10,4),'azu',2); pinta(o,el(x,y,-1,cy-.8,8,2.6),'azu',3); pinta(o,quad(x+3,y-cy+1.6,3,.6),'azu',4)
def cigarro(o,x,y,dx=0,dy=0):
    a,b=gira(x,y,-25,dx,dy); m=quad(a,b,9,2.2); pinta(o,m,'pap',3); pinta(o,m&(b>.6),'pap',1); pinta(o,m&(a>3.4),'lrj',2); pinta(o,m&(a<-6.4),'lrj',4); pinta(o,m&(a<-8),'vme',2)
def bomba(o,x,y,dx=0):
    m=quad(x+2-dx,y-1,5,9); pinta(o,m,'vme',2); pinta(o,m&(x-dx<-4),'vme',3); pinta(o,m&(x-dx>1),'vme',1); pinta(o,quad(x+2-dx,y+4,3,2.4),'pap',3); pinta(o,quad(x+2-dx,y-9.6,6.4,1.2),'aco',2)
    pinta(o,L([(15+dx,9),(19+dx,10),(19+dx,18),(16+dx,18)],1.6),'coal',3); pinta(o,quad(x-6-dx,y+4,2,1.4),'aco',3)
def chama(o,x,y,cx,cy,s):
    m=el(x,y,cx,cy,5*s,5*s)|((np.abs(x-cx-np.sin((y-cy)*.6)*s)<(y-cy+10*s)*.5)&(y<cy)&(y>cy-10*s)); pinta(o,m,'lrj',2); pinta(o,el(x,y,cx,cy+s,3.6*s,3.8*s)|((np.abs(x-cx)<(y-cy+6*s)*.45)&(y<cy)&(y>cy-6*s)),'lrj',3); pinta(o,el(x,y,cx,cy+1.8*s,1.9*s,2.2*s),'lrj',4)
def escudo(o,x,y,c,k=1.0,dx=0,dy=0):
    X,Y=(x-dx)/k,(y-dy)/k; m=(np.abs(X)<9*np.sqrt(np.clip(1-(np.clip(Y,0,20)/11)**2,0,1)))&(Y>-9)&(Y<11); pinta(o,m,c,2); pinta(o,m&(X<0),c,3); pinta(o,m&((np.abs(X)>7)|(Y<-7.4)),c,4)
def coracao(o,x,y,c,cy,r='verde'):
    m=el(x,y,c-2,cy,2.7,2.7)|el(x,y,c+2,cy,2.7,2.7)|((np.abs(x-c)<4.6-(y-cy-.6)*.95)&(y>cy+.6)&(y<cy+6)); pinta(o,m,r,2); pinta(o,m&(x<c),r,3)
def jato():
    o,x,y=I(); a,b=gira(x,y,-35); m=(np.abs(b)<1.4+(a+10)*.24)&(a>-10)&(a<7); pinta(o,m,'azu',2); pinta(o,m&(b<.6),'azu',3); pinta(o,m&(np.abs(b+.6)<.8),'azu',4); [pinta(o,el(x,y,*p,1.5,1.5),'azu',3) for p in((9,-1),(8,-8),(1,-9))]; pinta(o,quad(a+10,b,1.6,3),'aco',3); return o
def poca():
    o,x,y=I(); agua(o,x,y); gota(o,x,y,-3,-3,2.8); gota(o,x,y,5,-1,2); return o
def barreira():
    o,x,y=I(); escudo(o,x,y,'azu'); chama(o,x,y,0,2,.95); return o
def enchente():
    o,x,y=I(); m=(el(x,y,-1,2,10.5,9.5)&~el(x,y,5,-1,7,5.6))|quad(x,y-8,11,2.4); pinta(o,m,'azu',2); pinta(o,m&~el(x,y,1.4,3.4,9.5,9),'azu',3); pinta(o,el(x,y,4,-6.6,4.6,1.6)|el(x,y,8,-4.4,1.6,2),'azu',4); pinta(o,quad(x-3,y-7,5,.7),'azu',4); raio(o,((17,6),(13,12),(16,12),(14,18)),1.4); return o
def faisca():
    o,x,y=I(); raio(o); [pinta(o,L(p,1),'ouro',4) for p in([(3,6),(6,8)],[(18,14),(21,16)],[(18,7),(21,5)])]; return o
def curto():
    o,x,y=I(); agua(o,x,y,7); raio(o,((14,1),(8,9),(13,9),(10,17)),2.2); [pinta(o,L(p,1),'ouro',4) for p in([(6,18),(3,15)],[(15,18),(19,15)])]; return o
def tanque():
    o,x,y=I(); chama(o,x,y,1,-3,.95); m=quad(x,y-4,7,6.4); pinta(o,m,'vme',2); pinta(o,m&(x<-3),'vme',3); pinta(o,m&(x>4),'vme',1); [pinta(o,quad(x,y-k,7.8,.8),'aco',3) for k in(-1.6,4,9.6)]; return o
def reacao():
    o,x,y=I(); u=np.arctan2(y,x); d=np.hypot(x,y); m=d<7+np.sin(u*8)*2; pinta(o,m,'lrj',2); pinta(o,d<5.4+np.sin(u*8)*1.4,'lrj',3); pinta(o,d<3.2,'lrj',4)
    [chama(o,x,y,*p,.4) for p in((-9,-6),(9,-6),(-9,8),(9,8))]; return o
def reabastecer():
    o,x,y=I(); bomba(o,x,y); return o
def magia():
    o,x,y=I(); gota(o,x,y,-2,4,6.4); pinta(o,quad(x-7,y+6,3.4,1)|quad(x-7,y+6,1,3.4),'pap',4); return o
def folego():
    o,x,y=I(); bomba(o,x,y,-3); coracao(o,x,y,6,4); return o
def pausa():
    o,x,y=I(); cigarro(o,x,y,1,5); [pinta(o,L(p,1.7),'pap',k) for p,k in(([(5,12),(3,9),(6,6),(4,2)],2),([(9,10),(11,7),(9,4)],1))]; return o
def folha_de_prova(o,x,y,g=-8,dx=0):
    a,b=gira(x,y,g,dx,0); m=quad(a,b,7.4,9.6); pinta(o,m,'pap',3); pinta(o,m&((a>6)|(b>8.2)),'pap',1); [pinta(o,quad(a+1.4,b-k,4.4,.6),'pap',0) for k in(4,6.6)]; return a,b
def balao(o,x,y,r='pap'):
    m=el(x,y,0,-2,10.4,7.6)|((np.abs(x+4)<(10.5-y)*.5)&(y>2)&(y<10)); pinta(o,m,r,3); pinta(o,m&((y>3.4)|(x>8.6)),r,1)
def reprovado():
    o,x,y=I(); folha_de_prova(o,x,y); pinta(o,L([(8,5),(16,14)],2.4)|L([(16,5),(8,14)],2.4),'vme',2); return o
def silencio():
    o,x,y=I(); balao(o,x,y); [pinta(o,el(x,y,k,-2,1.4,1.4),'coal',2) for k in(-5,0,5)]; pinta(o,L([(3,19),(21,3)],3.4),'vme',1); pinta(o,L([(3,19),(21,3)],2),'vme',3); return o
def conselho():
    o,x,y=I()
    for cx,cy,r in((-6.4,-3,'rxo'),(6.4,-3,'verde'),(0,-4.6,'vme')): pinta(o,el(x,y,cx,cy+7,4.8,5),r,2); pinta(o,el(x,y,cx,cy,3,3.3),'pel',3); pinta(o,el(x,y,cx,cy-1.8,3.1,1.8),'cbl',2)
    pinta(o,quad(x,y-6,11,2.2),'crv',2); pinta(o,quad(x,y-4.4,11,.8),'crv',4); pinta(o,quad(x+7,y-9.4,1.4,1.8)|quad(x-7,y-9.4,1.4,1.8),'crv',1); return o
def nota_zero():
    o,x,y=I(); folha_de_prova(o,x,y); m=el(x,y,0,-2.6,5,6)&~el(x,y,0,-2.6,2.5,3.5); pinta(o,m,'vme',2); pinta(o,m&(x+y<-4),'vme',3); return o
def guarda():
    o,x,y=I(); escudo(o,x,y,'aco'); m=quad(x,y,1.2,7)|quad(x,y+2,5.4,1.2); pinta(o,m,'ouro',3); return o
def livro():
    o,x,y=I(); s=np.abs(x); t=y-s*.18+1.6; pinta(o,(s<11)&(np.abs(t)<7.8),'crv',2); m=(s<9.8)&(np.abs(t+.8)<6.8); pinta(o,m,'pap',3); pinta(o,m&(s<1.6),'pap',1); [pinta(o,m&(np.abs(t-k)<.6)&(s>3)&(s<8.4),'pap',0) for k in(-4,-1,2)]; pinta(o,quad(x-5,y+1,1.2,8),'vme',2); return o
def recreio():
    o,x,y=I(); m=(el(x,y,0,-2,6.6,7)|((np.abs(x)<6.6+(y>3)*(y-3)*.8)&(y>-2)&(y<6))); pinta(o,m,'ouro',2); pinta(o,m&(x<-1),'ouro',3); pinta(o,m&(np.abs(x+3.4)<.8)&(y<3),'ouro',4); pinta(o,el(x,y,0,8,2.2,1.8),'ouro',1); pinta(o,el(x,y,0,-9.4,1.8,1.6),'ouro',1); [pinta(o,L(p,1.3),'pap',3) for p in([(3,5),(1,9)],[(20,5),(22,9)])]; return o
def plantao():
    o,x,y=I(); escudo(o,x,y,'verde'); pinta(o,el(x,y,0,0,6.2,6.2),'crv',1); pinta(o,el(x,y,0,0,5,5),'pap',4); pinta(o,L([(12,8),(12,12),(15,13)],1.4),'coal',1); return o
def espadada():
    o,x,y=I(); a,b=gira(x,y,-45); m=(np.abs(b)<2.2)&(a>-4)&(a<11.5)&(np.abs(b)<(12.6-a)); pinta(o,m,'aco',3); pinta(o,m&(b<-.3),'aco',4); pinta(o,quad(a+5,b,1.2,5),'ouro',3); pinta(o,quad(a+8.4,b,2.6,1.3),'crv',2); pinta(o,el(a,b,-11.4,0,1.5,1.5),'ouro',2); return o
def surpresa():
    o,x,y=I(); folha_de_prova(o,x,y,8); pinta(o,quad(x,y+4.4,1.5,4),'lrj',2); pinta(o,quad(x,y-2,1.5,1.4),'lrj',2); [pinta(o,L(p,1.3),'ouro',3) for p in([(1,4),(3,6)],[(22,3),(20,6)],[(1,17),(3,16)],[(22,19),(20,17)])]; return o
def dever():
    o,x,y=I(); m=quad(x+2,y,7.6,9.8); pinta(o,m,'azu',2); pinta(o,m&(x<-7),'azu',1); pinta(o,quad(x+1,y+4,4.4,2.6),'pap',3); pinta(o,quad(x+1,y+4,3,.6),'pap',0); a,b=gira(x,y,-60,6,2); c=quad(a,b,8,1.9); pinta(o,c,'ouro',2); pinta(o,c&(b<0),'ouro',3); pinta(o,(a<-7)&(a>-11)&(np.abs(b)<(a+11)*.5),'pel',3); pinta(o,c&(a>6),'vme',3); return o
def oral():
    o,x,y=I(); balao(o,x,y); m=(el(x,y,0,-4,3.8,3.8)&~el(x,y,0,-4,1.7,1.7)&~((x<0)&(y>-4)))|quad(x-.4,y+.2,1,1.4); pinta(o,m,'vme',2); pinta(o,quad(x-.4,y-3.2,1.1,1),'vme',2); return o
def fantasma(o,x,y,cx=0,cy=0,k=1.0,r='esp'):
    X,Y=(x-cx)/k,(y-cy)/k; m=el(X,Y,0,-2,6.6,7)|((np.abs(X)<6.6)&(Y>-2)&(Y<7.4+np.sin(X*1.5)*1.6)); pinta(o,m,r,2); pinta(o,m&(X<2.6),r,3); pinta(o,m&el(X,Y,-3,-5,2,1.8),r,4); [pinta(o,el(X,Y,s*2.5-.4,-1.4,1.2,1.8),'coal',0) for s in(-1,1)]
def espirito():
    o,x,y=I(); fantasma(o,x,y,0,0,1.35); return o
def invocar():
    o,x,y=I(); m=el(x,y,0,7.4,11,3.8); pinta(o,m,'rxo',2); pinta(o,m&~el(x,y,0,7.4,8.6,2.4),'rxo',4); fantasma(o,x,y,0,-2,1.05); return o
def duo():
    o,x,y=I(); fantasma(o,x,y,4.6,-2.4,.95,'rxo'); fantasma(o,x,y,-4,2,1); return o
def guilda():
    o,x,y=I(); fantasma(o,x,y,-5.6,3,.82,'rxo'); fantasma(o,x,y,5.8,3,.82,'verde'); fantasma(o,x,y,0,-1.6,1); m=quad(x,y+10,4,1.1)|((np.abs(x)<4)&(y>-11.6)&(y<-9)&(np.abs((x+6)%4-2)<1)); pinta(o,m,'ouro',3); return o
def sopro():
    o,x,y=I(); [pinta(o,L(p,2),'ciano',k) for p,k in(([(2,8),(13,8),(16,5),(13,3)],3),([(4,13),(19,13),(21,10),(18,8)],4),([(2,18),(12,18),(14,21),(11,22)],3))]; return o
def carry():
    o,x,y=I(); m=quad(x,y-6,8.6,3)|((np.abs(x)<9.4)&(y<4)&(y>-8+np.abs((x+13.5)%9-4.5)*2.2)); pinta(o,m,'ouro',2); pinta(o,m&(x<-3),'ouro',3); [pinta(o,el(x,y,k,6,1.6,1.6),'vme',3) for k in(-5,0,5)]; [pinta(o,el(x,y,k,-7,1.5,1.5),'ouro',4) for k in(-9+1,0,8)]; return o
def calma():
    o,x,y=I(); m=el(x,y,0,0,10.4,10.4); pinta(o,m,'coal',2); pinta(o,m&~el(x,y,0,0,8.4,8.4),'aco',3); pinta(o,el(x,y,0,0,7.4,7.4)&~el(x,y,0,0,4.6,4.6)&(y<2),'verde',3); pinta(o,el(x,y,0,0,7.4,7.4)&~el(x,y,0,0,4.6,4.6)&(y<2)&(x>2),'vme',2); pinta(o,L([(12,13),(7,9)],1.6),'pap',4); pinta(o,el(x,y,0,1,1.8,1.8),'pap',3); return o
def cabeca_fria():
    o,x,y=I(); d=np.hypot(x,y); m=np.zeros_like(x,bool)
    for g in(0,60,120):
        a,b=gira(x,y,g); m|=quad(a,b,10.6,1); m|=(np.abs(np.abs(b)-(np.abs(a)-6))<.9)&(np.abs(b)<3.6)&(np.abs(a)>6)
    pinta(o,m,'azu',4); pinta(o,m&(d>7.5),'azu',3); pinta(o,d<2.4,'pap',4); return o
def lag():
    o,x,y=I(); [pinta(o,el(x,y,math.cos(g*math.pi/4)*8,math.sin(g*math.pi/4)*8,2.3,2.3),'ciano' if g>3 else 'coal',4 if g>5 else 3) for g in range(8)]; return o
def suporte():
    o,x,y=I(); fantasma(o,x,y,-2,0,1.2,'verde'); m=quad(x-7,y-5,4,1.4)|quad(x-7,y-5,1.4,4); pinta(o,m,'pap',4); return o
def speedrun():
    o,x,y=I(); pinta(o,quad(x,y+10,2.2,1.6)|quad(x,y+8,1,2),'aco',2); m=el(x,y,0,2,9,9); pinta(o,m,'aco',3); pinta(o,el(x,y,0,2,7,7),'pap',4); pinta(o,el(x,y,0,2,7,7)&(x>0)&(y<2),'lrj',3); pinta(o,L([(12,14),(12,8)],1.4),'coal',0); pinta(o,L([(12,14),(16,14)],1.4),'vme',2); return o
def servidor():
    o,x,y=I()
    for k in(-7,0,7): m=quad(x,y-k,9.6,2.9); pinta(o,m,'coal',2); pinta(o,m&(y-k<-1.6),'coal',4); pinta(o,el(x,y,-6,k+.3,1.2,1.2),'verde' if k<0 else 'vme',3); pinta(o,quad(x-3,y-k-.4,4,.6),'coal',0)
    raio(o,((16,3),(10,12),(15,12),(11,21)),1.8); return o
HEROIS=dict(binga=(jato,poca,barreira,enchente,faisca,curto,tanque,reacao,reabastecer,magia,folego,pausa),
    dodo=(reprovado,silencio,conselho,nota_zero,guarda,livro,recreio,plantao,espadada,surpresa,dever,oral),
    daniel=(espirito,invocar,duo,guilda,sopro,carry,calma,cabeca_fria,lag,suporte,speedrun,servidor))
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(f'{saida}/arvore',exist_ok=True)
    for h,fs in HEROIS.items():
        for f in fs: folha([borda(f(),R['coal'][0])]).save(f'{saida}/arvore/{h}_{f.__name__}.png')
