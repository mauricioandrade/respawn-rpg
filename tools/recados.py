"""Recados dos outros herois, espalhados pelo mapa, e a pocao embrulhada do Cogu.
Uso: python3 tools/recados.py [pasta de assets]"""
from lembrancas import *
def rabisco(o,x,y,x0,y0,l,c,t,m=None):
    """uma linha de letra de mao"""
    q=(np.abs(y-y0-np.sin(x*1.9+y0)*.9)<.8)&(x>x0)&(x<x0+l)&(np.sin(x*.62+y0*2)>-.75); pinta(o,q if m is None else q&m,c,t)
def recado_pedras():
    o,x,y=novo(76,34); cx=-31
    for q,r in enumerate((3,4.4,6,7.6,9.6)):
        cx+=r; m=el(x,y,cx,16-r*.8,r,r*.86)&(y<16); pinta(o,m,'aco',1); pinta(o,m&el(x,y,cx-r*.25,16-r*1.1,r*.7,r*.55),'aco',2); pinta(o,m&el(x,y,cx-r*.35,16-r*1.3,r*.35,r*.22),'aco',3); cx+=r+.6
    a,b=gira(x,y,-6,-7,1); p=quad(a,b,7,7.4); pinta(o,p,'pap',3); pinta(o,p&((np.abs(a)<.6)|(np.abs(b)<.6)),'pap',1); [rabisco(o,x,y,-12,t,9,'coal',1,p) for t in(-3,3)]; return o
def recado_giz():
    o,x,y=novo(40,40)
    for q,l in enumerate((26,30,22,28,14)): rabisco(o,x,y,-15,-13+q*6,l,'pap',4)
    pinta(o,(np.abs(y-15)<.7)&(np.abs(x-6)<9),'pap',3); return o
def recado_cano():
    o,x,y=novo(40,56); m=(np.abs(x)<9)&(y>-20); pinta(o,m,'aco',1); pinta(o,m&(x<4),'aco',2); pinta(o,m&(x<-3)&(x>-6),'aco',3); f=(np.abs(x)<13)&(np.abs(y+20)<4); pinta(o,f,'aco',2); pinta(o,f&(y<-21),'aco',3); pinta(o,(np.abs(x)<13)&(y>23),'aco',1)
    p=quad(x,y,12,10); pinta(o,p,'lrj',2); pinta(o,quad(x,y,10.6,8.6),'pap',4); pinta(o,quad(x,y+6,10.6,2.6),'vme',2); [rabisco(o,x,y,-9,t,l,'coal',1) for t,l in((0,17),(5,12))]; return o
def recado_senha():
    o,x,y=novo(26,34); a,b=gira(x,y,5); p=quad(a,b,9,13)&~((b>11.6)&(np.sin(a*2)>0)); pinta(o,p,'pap',4); pinta(o,p&(a>7.4),'pap',2); [rabisco(o,x,y,-7,-8+q*5,l,'azu',1,p) for q,l in enumerate((12,13,10,8))]; pinta(o,el(x,y,0,-12,2,2),'vme',2); return o
def pocao_embrulhada():
    o,x,y=novo(28,34); m=el(x,y,0,5,10,9.6)|(np.abs(x)<4)&(y>-11)&(y<0); pinta(o,m,'crv',3); pinta(o,m&(x>3),'crv',2); pinta(o,m&(x<-4),'crv',4); pinta(o,(np.abs(x)<5.4)&(np.abs(y+12)<2),'crv',4); pinta(o,m&(np.abs(np.sin(x*.7+y*.4))<.12),'crv',2)
    pinta(o,m&((np.abs(x-.4)<.8)|(np.abs(y-5)<.8)),'vme',2); [pinta(o,el(x,y,s*3.4,-4.6,3.2,2)&~el(x,y,s*3.4,-4.6,1.6,.8),'vme',3) for s in(-1,1)]; pinta(o,el(x,y,0,-4.4,1.4,1.4),'vme',1); return o
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    for f in (recado_pedras,recado_cano,recado_senha,pocao_embrulhada): folha([borda(f(),R['coal'][0])]).save(f'{saida}/texturas/{f.__name__}.png')
    folha([recado_giz()]).save(f'{saida}/texturas/recado_giz.png')
