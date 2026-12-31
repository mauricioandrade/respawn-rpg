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
def flecha(o,x,y,g=-45,dx=0,dy=0,k=1.0,c='crv'):
    a,b=gira(x,y,g,dx,dy); a,b=a/k,b/k; pinta(o,quad(a,b,8,.9),c,3); pinta(o,(a>5)&(a<11.6)&(np.abs(b)<(11.6-a)*.55),'aco',4); [pinta(o,(np.abs(np.abs(b)-(a+t)*.9)<.8)&(np.abs(b)<3.2)&(a<-4),'vme',3) for t in(10.4,8)]
def moeda(o,x,y,cx,cy,r=3.6):
    m=el(x,y,cx,cy,r,r); pinta(o,m,'ouro',2); pinta(o,el(x,y,cx-.4,cy-.4,r-1,r-1),'ouro',3); pinta(o,quad(x-cx,y-cy,.6,r*.45),'ouro',1)
def mais(o,x,y,cx,cy,c='pap',s=3,k=4):
    pinta(o,quad(x-cx,y-cy,s,.9)|quad(x-cx,y-cy,.9,s),c,k)
def lata(o,x,y,cx,cy,c='vme',k=1.0):
    X,Y=(x-cx)/k,(y-cy)/k; m=quad(X,Y,3.6,5.4); pinta(o,m,c,2); pinta(o,m&(X<-1),c,3); pinta(o,m&(np.abs(Y)<1.3),'pap',3); pinta(o,quad(X,Y+5.4,3,.9)|quad(X,Y-5.4,3,.9),'aco',3)
def lamina(o,x,y,cx,cy,r):
    u=np.arctan2(y-cy,x-cx); d=np.hypot(x-cx,y-cy); m=d<r+((u*6/math.pi)%1)*1.8; pinta(o,m,'aco',2); pinta(o,(d<r-.6),'aco',3); pinta(o,(d<r-.6)&(x-cx+y-cy<-r*.5),'aco',4); pinta(o,d<r*.34,'vme',2)
def corte(o,p,w=2.2):
    pinta(o,L(p,w+1.4),'vme',1); pinta(o,L(p,w),'vme',3); pinta(o,L(p,.9),'pap',4)
def coracaozao(o,x,y,r='vme',k=1.0,dx=0,dy=0):
    X,Y=(x-dx)/k,(y-dy)/k; m=el(X,Y,-3.9,-3,4.8,4.8)|el(X,Y,3.9,-3,4.8,4.8)|((np.abs(X)<8.8-(Y+1)*.92)&(Y>-1.4)&(Y<9)); pinta(o,m,r,2); pinta(o,m&(X<3.4)&(Y<3),r,3); pinta(o,el(X,Y,-4.4,-4.4,1.6,1.4),r,4)
def martelo(o,x,y,dx=0,dy=0):
    a,b=gira(x,y,-45,dx,dy); pinta(o,quad(a+4,b,7,1.2),'crv',3); m=quad(a-5,b,3.2,6); pinta(o,m,'crv',2); pinta(o,m&(a<4),'crv',4); [pinta(o,quad(a-5,b-t,3.7,.9),'ouro',3) for t in(-4.4,4.4)]
def papel(o,x,y,g=0,dx=0,dy=0,k=1.0,linhas=(-5,-2,1)):
    a,b=gira(x,y,g,dx,dy); a,b=a/k,b/k; m=quad(a,b,7,9.4); pinta(o,m,'pap',3); pinta(o,m&((a>5.7)|(b>8.1)),'pap',1); [pinta(o,quad(a,b-t,4.6,.6),'pap',0) for t in linhas]
def frasco(o,x,y,c,cx=0,cy=0,k=1.0):
    X,Y=(x-cx)/k,(y-cy)/k; v=el(X,Y,0,3,7.4,7.2)|quad(X,Y+6,2.4,4.4); pinta(o,v,'aco',4); pinta(o,(el(X,Y,0,3,6,5.8)&(Y>.4)),c,2); pinta(o,(el(X,Y,0,3,6,5.8)&(Y>.4)&(X<1)),c,3); pinta(o,quad(X,Y-.6,5,.6),c,4); pinta(o,quad(X,Y+10,3,1.4),'crv',3)
def carta(o,x,y,c,g=0,dx=0,dy=0,k=1.0):
    a,b=gira(x,y,g,dx,dy); a,b=a/k,b/k; pinta(o,quad(a,b,6,8.6),'coal',1); pinta(o,quad(a,b,5.4,8),'pap',4); pinta(o,quad(a,b,4,6.6),c,2); pinta(o,quad(a,b,4,6.6)&(a+b<0),c,3); pinta(o,(np.abs(a)+np.abs(b)*.7<2.4),'pap',4)
def seta(o,x,y,cx,cy,c='verde',k=1.0):
    X,Y=(x-cx)/k,(y-cy)/k; m=quad(X,Y-2,1.4,3.4)|((np.abs(X)<Y+5)&(Y>-5)&(Y<-.6)); pinta(o,m,c,3)
def cracha(o,x,y,cx,cy,c='vme'):
    X,Y=x-cx,y-cy; m=(np.abs(X)<6)&(np.abs(Y)<6)&(X+Y>-7.6); a,b=gira(X,Y,0); pinta(o,m,'ouro',2); pinta(o,m&(X+Y<3),'ouro',3); pinta(o,el(X,Y,-2.6,-2.6,1.4,1.4),'coal',0); pinta(o,(np.abs(X-Y)<.9)&(X+Y>0)&(X+Y<8),c,2)
def flechada():
    o,x,y=I(); flecha(o,x,y); return o
def trem():
    o,x,y=I(); [flecha(o,x,y,g,dx,dy,.8) for g,dx,dy in((-80,-7,0),(-45,0,-1),(-10,2,8))]; return o
def agora_vai():
    o,x,y=I(); d=np.hypot(x,y); [pinta(o,d<r,c,k) for r,c,k in((10.6,'pap',4),(8.4,'vme',3),(6,'pap',4),(3.6,'vme',2))]; pinta(o,L([(12,12),(20,4)],3.4),'pap',4); pinta(o,L([(12,12),(20,4)],1.8),'crv',2); [pinta(o,L(q,1.6),'ouro',3) for q in([(18,6),(18,2)],[(18,6),(22,6)],[(20,4),(20,1)],[(20,4),(23,4)])]; return o
def compensacao():
    o,x,y=I(); pinta(o,L([(2,17),(6,11),(9,16),(12,10)],1.6),'aco',1); flecha(o,x,y,-35,2,-1,1); [pinta(o,L(q,1.3),'ouro',4) for q in([(15,3),(16,1)],[(21,9),(23,10)])]; return o
def emprestado():
    o,x,y=I(); m=el(x,y,0,3,8.6,7.4)|quad(x,y+6,3.4,2.6); pinta(o,m,'crv',2); pinta(o,m&(x<2)&(y<5),'crv',3); pinta(o,quad(x,y+4.4,4.2,1),'ouro',3); moeda(o,x,y,0,4,4); return o
def pix():
    o,x,y=I(); m=np.abs(x)+np.abs(y)<11; pinta(o,m,'ciano',2); pinta(o,m&(y<0),'ciano',3); pinta(o,(np.abs(np.abs(x)-np.abs(y))<1.1)&m,'pap',4); return o
def rolar():
    o,x,y=I(); d=np.hypot(x,y); m=(d<10.4)&(d>7.4)&~((x>2)&(np.abs(y)<4)); pinta(o,m,'verde',2); pinta(o,m&(y<0),'verde',3); pinta(o,(np.abs(x-8.6)<(4-y)*.8)&(y>-1)&(y<4),'verde',3); moeda(o,x,y,0,0,5); return o
def agiota():
    o,x,y=I(); m=quad(x-2,y,7,5.6)|quad(x+7,y+1,3,3.4); pinta(o,m,'pel',2); pinta(o,m&(y<1),'pel',3); [pinta(o,quad(x-t,y+1.8,.5,3.6),'pel',1) for t in(-1.4,2,5.4)]; pinta(o,quad(x-2,y+4.2,7,1.3),'ouro',3); [pinta(o,L(q,1.4),'ouro',4) for q in([(3,3),(5,6)],[(12,1),(12,4)],[(21,3),(19,6)])]; return o
def abate():
    o,x,y=I(); flecha(o,x,y,-45,-2,-2,.9); moeda(o,x,y,6,6,4.6); pinta(o,L([(14,22),(22,14)],1.6),'vme',2); return o
def fiado():
    o,x,y=I(); papel(o,x,y,-6,-1,0); moeda(o,x,y,6,6,4.4); return o
def fiador():
    o,x,y=I(); escudo(o,x,y,'verde'); moeda(o,x,y,0,1,5); return o
def praca():
    o,x,y=I(); pinta(o,quad(x,y-6,1.3,6),'crv',2); m=quad(x,y+3.6,10.4,5.4); pinta(o,m,'verde',2); pinta(o,m&(y<-3),'verde',3); pinta(o,L([(7,8),(10,11),(17,5)],2),'pap',4); return o
def etiqueta():
    o,x,y=I(); a,b=gira(x,y,0); cracha(o,x/1.5,y/1.5,0,0); return o
def leve3():
    o,x,y=I(); [corte(o,q,2) for q in([(2,16),(12,2)],[(6,20),(18,4)],[(12,22),(22,9)])]; return o
def congelado():
    o,x,y=I(); cracha(o,(x+2)/1.25,(y+2)/1.25,0,0,'azu'); c=np.zeros_like(x,bool)
    for g in(0,60,120): a,b=gira(x,y,g,6,6); c|=quad(a,b,5.6,.8)
    pinta(o,el(x,y,6,6,5.4,5.4),'azu',1); pinta(o,c,'azu',4); return o
def leve_dois():
    o,x,y=I(); cracha(o,x/1.1,y/1.1,-3.4,-3.4,'azu'); cracha(o,x/1.1,y/1.1,3.4,3.4); return o
def pilha():
    o,x,y=I(); [lata(o,x,y,cx,cy,c,.92) for cx,cy,c in((-4,5,'vme'),(4,5,'azu'),(0,-5.4,'verde'))]; return o
def mais_latas():
    o,x,y=I(); lata(o,x,y,-3,1,'vme',1.6); mais(o,x,y,8,-6,'verde',3.4,3); return o
def reposicao():
    o,x,y=I(); m=quad(x,y-4,9,6); pinta(o,m,'crv',2); pinta(o,m&(y<0),'crv',4); pinta(o,quad(x,y-4,2,6),'crv',3); [lata(o,x,y,k,-5,c,.8) for k,c in((-5,'vme'),(1,'azu'),(6.6,'verde'))]; pinta(o,quad(x,y-5,9,5),'crv',2); pinta(o,quad(x,y-1,9,1),'crv',4); return o
def sobra():
    o,x,y=I(); [lata(o,x,y,cx,3,c,1.1) for cx,c in((-5,'vme'),(4.4,'vme'))]; pinta(o,L([(5,5),(12,2),(18,5)],1.8),'verde',3); pinta(o,(np.abs(x-6.6)<(-4-y+4)*.8)&(y>-5)&(y<-1),'verde',3); return o
def fundo():
    o,x,y=I(); m=quad(x,y,10,10.4); pinta(o,m,'coal',3); [pinta(o,quad(x,y-t,8.6,2.6),'coal',0) for t in(-6,.4,6.8)]; [pinta(o,el(x,y,t,.4,1.3,1.6),'ouro',4) for t in(-3,3)]; lata(o,x,y,-6,-6,'vme',.44); lata(o,x,y,5,7,'azu',.44); return o
def vencido():
    o,x,y=I(); lata(o,x,y,0,0,'verde',1.7); pinta(o,L([(4,4),(20,20)],2.6)|L([(20,4),(4,20)],2.6),'vme',2); return o
def maos_cheias():
    o,x,y=I(); [lata(o,x,y,cx,cy,c,.78) for cx,cy,c in((-6,-4,'vme'),(0,-6,'azu'),(6,-4,'verde'))]; m=(el(x,y,0,3,10.6,8)&(y>2)); pinta(o,m,'pel',2); pinta(o,m&(y<5),'pel',3); return o
def do_nada():
    o,x,y=I(); a,b=gira(x,y,-45,2,-2); [pinta(o,el(x,y,*q),'aco',k) for q,k in(((-6,6,5,4),2),((-1,8,4.4,3),3),((-8,2,3.4,3),3))]; m=(np.abs(b)<2)&(a>-4)&(a<10)&(np.abs(b)<11-a); pinta(o,m,'aco',4); pinta(o,m&(b>0),'aco',3); pinta(o,quad(a+5,b,3,2),'vme',2); return o
def serrado():
    o,x,y=I(); lamina(o,x,y,1,-1,7.6); corte(o,[(2,21),(20,20)],1.4); return o
def corda():
    o,x,y=I(); pinta(o,L([(12,12),(16,8),(19,5)],1.6),'pap',2); m=quad(x+4,y-4,6.4,5.4); pinta(o,m,'vme',2); pinta(o,m&(y<2),'vme',3); [pinta(o,quad(x+4,y-t,4.4,.6),'coal',1) for t in(2,4.4,6.8)]; a,b=gira(x,y,45,8,-8); pinta(o,quad(a,b,3.8,1.4),'coal',3); return o
def churrasco():
    o,x,y=I(); chama(o,x,y,0,5,.9); a,b=gira(x,y,-25,0,-3); pinta(o,quad(a,b,11,.7),'aco',3); [pinta(o,quad(a-t,b,1.9,2.8),c,k) for t,c,k in((-6,'crv',2),(-1.6,'vme',2),(2.8,'verde',2),(7,'crv',2))]; return o
def motor():
    o,x,y=I(); lamina(o,x,y,0,1,6); [chama(o,x,y,*q) for q in((-8,6,.42),(8,6,.42),(0,-6,.42))]; return o
def corte_final():
    o,x,y=I(); corte(o,[(3,21),(12,11),(21,2)],3.6); corte(o,[(5,7),(17,19)],1.4); return o
def bunda():
    o,x,y=I(); m=quad(x+1,y+4,3.6,6.4)|quad(x-2,y-5,7,3.2)|el(x,y,6.4,5,3.6,3.2); pinta(o,m,'crv',2); pinta(o,m&(x<-1),'crv',3); pinta(o,quad(x-1.6,y-9,8,1.2),'coal',1); pinta(o,quad(x+1,y+9.6,4.2,1.2),'ouro',3); [pinta(o,L(q,1.4),'ouro',4) for q in([(19,8),(22,5)],[(21,12),(23,12)])]; return o
def ferida():
    o,x,y=I(); corte(o,[(4,3),(11,12),(17,17)],3); gota(o,x,y,5,-3,2,'vme'); gota(o,x,y,-4,6,2.6,'vme'); return o
def profundo():
    o,x,y=I(); [corte(o,[(k,3+j),(k-3,20-j)],1.5) for k,j in((6,2),(10,0),(14,0),(18,2))]; pinta(o,L([(2,15),(21,8)],1.4),'vme',2); return o
def cantada():
    o,x,y=I(); balao(o,x,y); coracaozao(o,x,y,'vme',.55,0,-2); return o
def sofrencia():
    o,x,y=I(); coracaozao(o,x,y); pinta(o,L([(12,4),(10,9),(14,12),(11,20)],1.6),'coal',0); gota(o,x,y,8,7,2); return o
def textao():
    o,x,y=I(); m=quad(x,y,7.4,11); pinta(o,m,'coal',2); pinta(o,quad(x,y,6,8.6),'pap',4); [pinta(o,quad(x+(t%2)*.8,y-t*2.1+1,4.8-(t%2)*.8,.6),'azu',2) for t in range(-3,5)]; return o
def superacao():
    o,x,y=I(); coracaozao(o,x,y,'vme',.95,0,2); pinta(o,((np.abs(x)<(y+6)*.9)&(y<-1)&(y>-6))|quad(x,y-1.4,1.4,3.4),'ouro',4); [pinta(o,L(q,1.4),'ouro',3) for q in([(3,2),(5,4)],[(12,0),(12,3)],[(21,2),(19,4)])]; return o
def processo():
    o,x,y=I(); papel(o,x,y,-20,-3,-1,.8); papel(o,x,y,15,3,1,.9); return o
def sentenca():
    o,x,y=I(); martelo(o,x,y,0,-2); pinta(o,quad(x+2,y-9,8,1.8),'crv',2); return o
def pena_maxima():
    o,x,y=I(); m=quad(x,y,10,10.4); pinta(o,m,'aco',2); pinta(o,quad(x,y,8,8.4),'coal',0); [pinta(o,quad(x-t,y,.9,8.4),'aco',4) for t in(-5.4,0,5.4)]; pinta(o,quad(x,y,8,.9),'aco',3); return o
def reincidente():
    o,x,y=I(); [pinta(o,quad(x-t,y,1,8),'pap',4) for t in(-7,-3.4,.2,3.8)]; pinta(o,L([(2,18),(19,5)],2.2),'vme',3); d=np.hypot(x-6.4,y-6.4); pinta(o,(d<4.8)&(d>2.8)&~((x>7)&(y<6)),'ouro',3); return o
def intimacao():
    o,x,y=I(); m=quad(x,y,10.4,7.4); pinta(o,m,'pap',3); pinta(o,m&(y>5.6),'pap',1); pinta(o,(np.abs(np.abs(x)*.68-(y+7.4)*-1-7)<.8)&m,'pap',0); pinta(o,L([(2,5),(12,13),(21,5)],1.2),'pap',0); pinta(o,el(x,y,0,3,3.4,3.4),'vme',2); pinta(o,el(x,y,-.6,2.4,1.6,1.6),'vme',3); return o
def agravante():
    o,x,y=I(); escudo(o,x,y,'aco'); pinta(o,L([(13,2),(9,9),(14,13),(10,22)],2.2),'coal',0); seta(o,-x,-y,-6,-6,'vme'); return o
def juros():
    o,x,y=I(); [pinta(o,quad(x-t,y-9+h,2,h),'ouro',k) for t,h,k in((-7,2.4,2),(-1.6,4.4,3),(3.8,7,3))]; pinta(o,L([(3,12),(9,8),(13,8),(20,2)],1.6),'vme',3); return o
def consciencia():
    o,x,y=I(); m=(np.abs(x)<5.6+(y+4)*.36)&(y>-4)&(y<10); pinta(o,m,'coal',2); pinta(o,m&(x<-3),'coal',4); d=np.hypot(x,y+6.4); pinta(o,(d<4)&(d>2),'coal',3); pinta(o,quad(x+1.4,y-3.4,.7,3)|(el(x,y,2.4,3.4,2.4,3.2)&~el(x,y,2.4,3.4,1,1.8)),'pap',4); return o
def toga():
    o,x,y=I(); gota(o,x,y,-2,4,6.4,'rxo'); mais(o,x,y,7,-6,'pap',3.4); return o
def habeas():
    o,x,y=I(); d=np.hypot(np.abs(x)-5.4,y-3); m=(d<5)&(d>3); pinta(o,m,'aco',3); pinta(o,L([(9,7),(8,3)],1.6)|L([(15,7),(16,3)],1.6),'aco',2); mais(o,x,y,0,-6,'verde',3.6,3); return o
def liminar():
    o,x,y=I(); papel(o,x,y,0,-1,0); coracao(o,x,y,5,4); return o
def recesso():
    o,x,y=I(); m=quad(x+2,y-2,6.4,6); pinta(o,m,'pap',3); pinta(o,m&(x>2),'pap',1); d=np.hypot(x-6,y-1); pinta(o,(d<4)&(d>2.2)&(x>4.4),'pap',2); pinta(o,quad(x+1,y-9.6,9,1),'crv',2); [pinta(o,L(q,1.5),'aco',4) for q in([(7,7),(6,4),(8,1)],[(12,7),(11,4),(13,1)])]; return o
def arremessar():
    o,x,y=I(); a,b=gira(x,y,30); frasco(o,a,b,'vme',2,1,.85); [pinta(o,L(q,1.3),'pap',2) for q in([(1,8),(5,9)],[(1,13),(5,13)],[(2,18),(6,17)])]; return o
def preta():
    o,x,y=I(); frasco(o,x,y,'coal'); pinta(o,el(x,y,-2,4,1.4,1.4),'rxo',4); return o
def lote():
    o,x,y=I(); [frasco(o,x,y,c,cx,cy,.62) for c,cx,cy in(('vme',-6,-3),('vme',6,-3),('vme',0,4))]; return o
def mistura():
    o,x,y=I(); frasco(o,x,y,'vme',0,2,.95); pinta(o,el(x,y,0,5,5.4,5)&(x>0)&(y>3),'azu',3); [pinta(o,el(x,y,*q),c,3) for q,c in(((-6,-7,1.8,1.8),'vme'),((6,-8,2.2,2.2),'azu'),((8,-3,1.4,1.4),'verde'))]; return o
def beber_vermelha():
    o,x,y=I(); frasco(o,x,y,'vme',-2,0,.95); pinta(o,el(x,y,6,5,5.6,5.8),'coal',0); seta(o,x,y,6,5,'ouro'); return o
def beber_verde():
    o,x,y=I(); frasco(o,x,y,'verde',-2,0,.95); coracao(o,x,y,6,4,'vme'); return o
def verso():
    o,x,y=I(); papel(o,x,y,0,-3,-1,.85); m=quad(x-4,y-2,6,8); pinta(o,m,'azu',2); pinta(o,m&(x<2),'azu',3); pinta(o,L([(12,16),(19,16)],1.4)|L([(12,12),(19,12)],1.4),'pap',4); return o
def figado():
    o,x,y=I(); m=el(x,y,-2,-1,8.6,6.4)|el(x,y,4,-3,6,4)|el(x,y,-6,3,4,4.6); pinta(o,m,'aco',2); pinta(o,m&(y<1),'aco',3); pinta(o,el(x,y,-4,-4,3.4,1.3),'aco',4); [pinta(o,el(x,y,*q,1,1),'coal',1) for q in((7,-4),(-6,5),(0,3))]; return o
def jato_de_tinta():
    o,x,y=I(); m=quad(x+5,y-1,5,5.4); pinta(o,m,'coal',3); pinta(o,m&(y<-1),'coal',4); pinta(o,quad(x-1,y+1,2,2),'coal',2); [pinta(o,L(q,2.2),c,3) for q,c in(([(15,11),(21,5)],'ciano'),([(15,12),(22,12)],'vme'),([(15,13),(21,19)],'ouro'))]; return o
def cartucho():
    o,x,y=I(); m=quad(x,y,7.4,9.4); pinta(o,m,'coal',2); pinta(o,m&(x<-5),'coal',4); [pinta(o,quad(x-t,y-1,1.5,6),c,3) for t,c in((-4,'ciano'),(0,'vme'),(4,'ouro'))]; pinta(o,quad(x,y+8,4,1),'ouro',2); return o
def pirata():
    o,x,y=I(); m=quad(x,y,7.6,9.4); pinta(o,m,'coal',2); c=el(x,y,0,-2,5,4.6)|quad(x,y-3,2.8,2.4); pinta(o,c,'pap',4); [pinta(o,el(x,y,t,-1.6,1.4,1.5),'coal',0) for t in(-2.2,2.2)]; pinta(o,L([(6,18),(18,21)],1.4)|L([(18,18),(6,21)],1.4),'pap',3); return o
def tanque_grande():
    o,x,y=I()
    for t,c in((-7.4,'ciano'),(0,'vme'),(7.4,'ouro')): pinta(o,quad(x-t,y,3.2,10.2),'aco',2); pinta(o,quad(x-t,y,2.2,9.2),'coal',0); [pinta(o,quad(x-t,y-k,2.2,2.4),c,3) for k in(-6,0,6)]
    return o
def vermelha():
    o,x,y=I(); carta(o,x,y,'vme',8,0,0,1.12); return o
def chuva():
    o,x,y=I(); [carta(o,x,y,c,g,dx,dy,.62) for c,g,dx,dy in(('azu',-25,-6,-4),('ouro',15,5,-5),('vme',-5,0,5))]; return o
def halter():
    o,x,y=I(); pinta(o,quad(x,y,10.8,1.2),'aco',3)
    for s_ in(-1,1): m=quad(x-s_*6,y,2,7.4); pinta(o,m,'coal',2); pinta(o,m&(y<-3),'coal',4); pinta(o,quad(x-s_*9.4,y,1.2,4.6),'vme',2)
    return o
def recorde():
    o,x,y=I(); pinta(o,L([(6,1),(11,11)],3),'azu',2); pinta(o,L([(18,1),(13,11)],3),'vme',2); m=el(x,y,0,4,7,7); pinta(o,m,'ouro',2); pinta(o,el(x,y,-.5,3.5,5.4,5.4),'ouro',3); pinta(o,quad(x-.4,y-4,1,3.4)|L([(10,15),(12,13)],1.4),'ouro',0); return o
def mais_uma():
    o,x,y=I(); carta(o,x,y,'ouro',0,-2,1,.95); mais(o,x,y,7.4,-6.4,'verde',3.6,3); return o
def marcada():
    o,x,y=I(); carta(o,x,y,'azu',-8,-1,0,1.05); pinta(o,el(x,y,5,5,5,5),'vme',2); pinta(o,L([(14,17),(16,19),(20,14)],1.6),'pap',4); return o
def superset():
    o,x,y=I(); carta(o,x,y,'vme',-14,-4,0,.9); carta(o,x,y,'azu',14,4,0,.9); return o
def circuito():
    o,x,y=I(); d=np.hypot(x,y); m=(d<11)&(d>9); pinta(o,m,'verde',2); pinta(o,m&(y<0),'verde',3); [carta(o,x,y,c,0,dx,dy,.46) for c,dx,dy in(('vme',0,-5),('ouro',-4.6,3.4),('azu',4.6,3.4))]; return o
def embaralhar():
    o,x,y=I(); carta(o,x,y,'rxo',0,0,0,.7); [pinta(o,L(q,1.8),'ciano',3) for q in([(3,14),(3,6),(8,2),(13,2)],[(21,10),(21,18),(16,22),(11,22)])]; pinta(o,L([(11,0),(14,2),(11,5)],1.6)|L([(13,19),(10,22),(13,23)],1.6),'ciano',4); return o
def amarela():
    o,x,y=I(); carta(o,x,y,'ouro',-8,0,0,1.12); return o
def azul():
    o,x,y=I(); carta(o,x,y,'azu',8,0,0,1.12); return o
def volta_a_calma():
    o,x,y=I(); [carta(o,x,y,'azu',g,dx,-2,.76) for g,dx in((-22,-5.4),(22,5.4),(0,0))]; coracao(o,x,y,0,5,'verde'); return o
HEROIS=dict(binga=(jato,poca,barreira,enchente,faisca,curto,tanque,reacao,reabastecer,magia,folego,pausa),
    dodo=(reprovado,silencio,conselho,nota_zero,guarda,livro,recreio,plantao,espadada,surpresa,dever,oral),
    daniel=(espirito,invocar,duo,guilda,sopro,carry,calma,cabeca_fria,lag,suporte,speedrun,servidor),
    gustavo=(flechada,trem,agora_vai,compensacao,emprestado,pix,rolar,agiota,abate,fiado,fiador,praca),
    serginho=(etiqueta,leve3,congelado,leve_dois,pilha,mais_latas,reposicao,sobra,fundo,vencido,maos_cheias,do_nada),
    rael=(serrado,corda,churrasco,motor,corte_final,bunda,ferida,profundo,cantada,sofrencia,textao,superacao),
    mauricio=(processo,sentenca,pena_maxima,reincidente,intimacao,agravante,juros,consciencia,toga,habeas,liminar,recesso),
    anderson=(arremessar,preta,lote,mistura,beber_vermelha,beber_verde,verso,figado,jato_de_tinta,cartucho,pirata,tanque_grande),
    pedro=(vermelha,chuva,halter,recorde,mais_uma,marcada,superset,circuito,embaralhar,amarela,azul,volta_a_calma))
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(f'{saida}/arvore',exist_ok=True)
    for h,fs in HEROIS.items():
        for f in fs: folha([borda(f(),R['coal'][0])]).save(f'{saida}/arvore/{h}_{f.__name__}.png')
