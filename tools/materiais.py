"""Icones de 24x24 da forja: um por material e o emblema dos tres caminhos. Uso: python3 tools/materiais.py [pasta de assets]"""
from lembrancas import *
R.update(oss=hexs('4a4038 8a7a64 c4b494 ece0c4 fffcf0'),bet=hexs('08080e 14141e 26263a 50507a a8a8e0'),alm=hexs('0b3a44 0f6b70 1fa79a 4fe0c0 d8fff4'))
L=lambda p,w: linha(24,24,p,w)
def I(): return novo(24,24)
def couro_bruto():
    o,x,y=I(); m=(quad(x,y,7,8)|el(x,y,-7,-7,3,3)|el(x,y,7,-7,3,3)|el(x,y,-7,7,3,3)|el(x,y,7,7,3,3))&~el(x,y,0,-10,3,3); pinta(o,m,'crv',2); pinta(o,m&(x+y<-6),'crv',3); pinta(o,m&(x+y>7),'crv',1); pinta(o,L([(12,6),(12,18)],1.2),'crv',1); [pinta(o,quad(x-a,y-b,1,.6),'crv',4) for a,b in((-4,-3),(4,1),(-3,5))]; return o
def osso_negro():
    o,x,y=I(); a,b=gira(x,y,-45); m=quad(a,b,7,2.2); [m.__ior__(el(a,b,s*7.6,t*2.4,2.8,2.8)) for s in(-1,1) for t in(-1,1)]; pinta(o,m,'bet',3); pinta(o,m&(b<-.6),'bet',4); pinta(o,m&(b>1.4),'bet',2); return o
def betume_vivo():
    o,x,y=I(); m=el(x,y,0,4,9.4,6.4)|el(x,y,-2,-3,4.4,6)|el(x,y,5,-1,2.6,5); pinta(o,m,'bet',2); pinta(o,m&~el(x,y,1.4,5,8.4,6)&(x<1),'bet',3); pinta(o,el(x,y,-3.4,-5,1.4,2),'bet',4); [pinta(o,el(x,y,s*3,4,1.7,1.5),'lrj',3) for s in(-1,1)]; [pinta(o,quad(x-s*3,y-4,.6,1),'coal',0) for s in(-1,1)]; return o
def alma(r):
    o,x,y=I(); m=el(x,y,0,3,6.6,7)|((np.abs(x-np.sin(y*.5)*1.8)<(y+11)*.55)&(y>-11)&(y<2)); pinta(o,m,r,2); pinta(o,el(x,y,0,4,4.6,5),r,3); pinta(o,el(x,y,0,5,2.4,3),r,4); [pinta(o,quad(x-s*2.4,y-2.4,1,1.5),r,0) for s in(-1,1)]; return o
def alma_do_javali(): return alma('lrj')
def alma_da_diretora(): return alma('rxo')
def alma_do_verme(): return alma('alm')
def chifre_do_errante():
    o,x,y=I(); m=el(x,y,2,2,10,10)&~el(x,y,6,-3,9,9.4)&(x<9); pinta(o,m,'oss',2); pinta(o,m&el(x,y,0,0,9,9),'oss',3); pinta(o,m&(np.sin((x-y)*1.1)>.75),'oss',1); pinta(o,quad(x-6,y-9,2,3),'crv',2); return o
def cabeca_da_hidra():
    o,x,y=I(); m=el(x,y,2,-3,7,6)|quad(x+4,y-1,6,3)|quad(x-5,y-6,3,5); pinta(o,m,'verde',2); pinta(o,m&(y<-4),'verde',3); pinta(o,quad(x+5,y-2.4,5,.7),'coal',1); [pinta(o,quad(x+a,y-3.8,.6,1),'pap',4) for a in(9,6,3)]; pinta(o,el(x,y,0,-3,1.8,1.8),'lrj',4); pinta(o,quad(x,y+3,.6,1.4),'coal',0); [pinta(o,el(x,y,4+k*2.4,-8+k*3,1.6,2.4),'vme',2) for k in range(2)]; return o
def escama_da_ultima_reserva():
    o,x,y=I(); m=(np.abs(x)<8.4*np.sqrt(np.clip(1-((y+2)/12)**2,0,1)))&(y>-9); pinta(o,m,'azu',2); pinta(o,m&(x<0),'azu',3); pinta(o,m&(np.abs(x)<.9),'azu',4); [pinta(o,m&(np.abs(y-np.abs(x)*-.5-k)<.6),'azu',1) for k in(-3,2,7)]; return o
def coracao_da_sentinela():
    o,x,y=I(); m=el(x,y,-4,-3,5.4,5.4)|el(x,y,4,-3,5.4,5.4)|((np.abs(x)<9-(y+1)*.8)&(y>-2)&(y<10)); pinta(o,m,'aco',2); pinta(o,m&(x+y<-4),'aco',3); pinta(o,m&(x+y>5),'aco',1); pinta(o,L([(12,5),(10,10),(14,13),(12,18)],1.6),'lrj',4); [pinta(o,quad(x-s*6,y+4,1,1),'aco',4) for s in(-1,1)]; return o
def lente_do_olho():
    o,x,y=I(); pinta(o,el(x,y,0,0,10,10),'ouro',2); pinta(o,el(x,y,0,0,8,8),'pap',3); pinta(o,el(x,y,0,0,5,5),'vme',2); pinta(o,el(x,y,0,0,2,3.6),'coal',0); pinta(o,el(x,y,-3.4,-3.6,1.8,1.6),'pap',4); return o
def pagina_do_grimorio():
    o,x,y=I(); a,b=gira(x,y,8); m=quad(a,b,7,9.6)&~((a>3)&(b<-6)&(a-b>11)); pinta(o,m,'pap',2); pinta(o,m&(a<-5),'pap',3); [pinta(o,quad(a+(1 if k%2 else 0),b-k*3+1,4.6-k%2,.6),'crv',1) for k in(2,3)]; pinta(o,el(a,b,0,-2,3.6,3.6)&~el(a,b,0,-2,2.4,2.4),'rxo',2); pinta(o,el(a,b,0,-2,1.2,1.2),'rxo',3); return o
def pistao_do_lagarto():
    o,x,y=I(); a,b=gira(x,y,-45); m=quad(a-5,b,4.4,5); pinta(o,m,'aco',2); pinta(o,m&(b<-2),'aco',3); [pinta(o,quad(a-k,b,.5,5),'aco',0) for k in(3,6)]; pinta(o,quad(a+4,b,5,1.8),'aco',3); pinta(o,quad(a+4,b+.9,5,.6),'aco',4); pinta(o,el(a,b,-9,0,3,3),'lrj',2); pinta(o,el(a,b,-9,0,1.2,1.2),'coal',0); return o
def lodo_da_aberracao():
    o,x,y=I(); pinta(o,quad(x,y+8.6,3.4,2),'crv',2); m=el(x,y,0,3,8,7.4)|quad(x,y+5,2.8,3); pinta(o,m,'pap',2); d=el(x,y,0,3.6,6.6,6)&(y>0); pinta(o,d,'verde',2); pinta(o,d&(y<1.6),'verde',3); [pinta(o,el(x,y,*p,1.3,1.3),'verde',4) for p in((-2,5),(3,3),(1,7.4))]; pinta(o,quad(x+5,y-1,.7,2),'pap',4); return o
def selo_do_mercador():
    o,x,y=I(); u=np.arctan2(y,x); m=np.hypot(x,y)<8.6+np.sin(u*9)*1.1; pinta(o,m,'vme',2); pinta(o,m&(x+y<-6),'vme',3); pinta(o,el(x,y,0,0,6,6),'vme',1); pinta(o,quad(x,y,1,4.4)|(quad(x,y+2.6,3,.8))|(quad(x,y-2.6,3,.8))|quad(x+2.4,y+1.4,.7,1.4)|quad(x-2.4,y-1.4,.7,1.4),'ouro',3); return o
def memoria_engarrafada():
    o,x,y=I(); pinta(o,quad(x,y+9,2,2),'crv',3); m=quad(x,y-3,6,7)|quad(x,y+6,2.6,3); pinta(o,m,'azu',2); pinta(o,quad(x,y-3,4.8,5.8),'azu',1); pinta(o,el(x,y,0,3,3.6,3.6),'rxo',3); pinta(o,el(x,y,0,3,1.8,1.8),'rxo',4); pinta(o,quad(x+4,y-2,.6,4),'azu',4); return o
def brasa_da_fornalha():
    o,x,y=I(); m=(np.abs(x)+np.abs(y)*.9<11)&(np.abs(x)<8.4)&(y>-8); pinta(o,m,'coal',2); pinta(o,m&(x+y<-6),'coal',3); [pinta(o,L(p,1.8)&m,'lrj',3) for p in([(5,9),(11,12),(10,20)],[(11,12),(18,7)],[(11,12),(18,17)])]; pinta(o,el(x,y,-1,0,2.4,2.4),'lrj',4); return o
def lingua_do_devorador():
    o,x,y=I(); m=L([(5,4),(9,10),(16,11),(17,17),(12,20)],5.6); pinta(o,m,'vme',2); pinta(o,L([(5,3),(9,9),(16,10),(17,15)],1.6),'vme',3); [pinta(o,el(x,y,*p,1.1,1.1),'vme',4) for p in((-3,-1),(2,-1),(5,3))]; pinta(o,L([(12,20),(7,22)],2)|L([(12,20),(8,17)],2),'vme',2); return o
def coroa_do_regente():
    o,x,y=I(); m=quad(x,y-6,9,3)|((np.abs(x)<9)&(y<5)&(y>-8+np.abs((x+13.5)%9-4.5)*2.2)); pinta(o,m,'ouro',2); pinta(o,m&(x<-3),'ouro',3); pinta(o,quad(x,y-7.6,9,1),'ouro',1); [pinta(o,el(x,y,k,6,1.6,1.6),'vme' if k else 'azu',3) for k in(-5,0,5)]; [pinta(o,el(x,y,k,-7,1.5,1.5),'ouro',4) for k in(-9+1,0,8)]; return o
TODOS=(couro_bruto,osso_negro,betume_vivo,alma_do_javali,alma_da_diretora,alma_do_verme,chifre_do_errante,cabeca_da_hidra,escama_da_ultima_reserva,coracao_da_sentinela,lente_do_olho,pagina_do_grimorio,pistao_do_lagarto,lodo_da_aberracao,selo_do_mercador,memoria_engarrafada,brasa_da_fornalha,lingua_do_devorador,coroa_do_regente)
def furia():
    o,x,y=I(); m=el(x,y,0,3,7,7)|((np.abs(x-np.sin(y*.6)*2)<(y+11)*.6)&(y>-11)&(y<2)); pinta(o,m,'vme',2); pinta(o,el(x,y,0,4,5,5.4)|((np.abs(x)<(y+5)*.5)&(y>-5)&(y<3)),'vme',3); pinta(o,el(x,y,0,5.4,2.8,3.4),'lrj',4); return o
def guarda():
    o,x,y=I(); m=(np.abs(x)<8.6*np.sqrt(np.clip(1-(np.clip(y,0,20)/11)**2,0,1)))&(y>-9); pinta(o,m,'azu',2); pinta(o,m&(x<0),'azu',3); pinta(o,m&((np.abs(x)<1)|(np.abs(y+2)<1)),'azu',4); return o
def oficio():
    o,x,y=I(); a,b=gira(x,y,45); pinta(o,quad(a-2,b,8,1.6),'crv',3); m=quad(a+6,b,3.4,6.6); pinta(o,m,'ouro',2); pinta(o,m&(a<-6),'ouro',3); pinta(o,m&(np.abs(b)>5),'ouro',4); return o
CAMINHOS=(furia,guarda,oficio)
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(f'{saida}/forja',exist_ok=True)
    for f in TODOS+CAMINHOS: folha([borda(f(),R['coal'][0])]).save(f'{saida}/forja/{f.__name__}.png')
