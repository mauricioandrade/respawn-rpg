"""Icones de 40x40 do que o Cogu vende. Uso: python3 tools/loja.py [pasta de assets]"""
from lembrancas import *
def I(): return novo(40,40)
def frasco(r):
    o,x,y=I(); m=el(x,y,0,6,11,11)|(quad(x,y+8,3.6,7)); pinta(o,m,'pap',2); d=el(x,y,0,6,9,9)&(y>1); pinta(o,d,r,2); pinta(o,d&(x<-2)&(y<8),r,3); pinta(o,el(x,y,-4,4,1.6,2.4),'pap',4); pinta(o,quad(x,y+14.6,4.6,2.4),'crv',2); return o
def pocao(): return frasco('vme')
def caneca(r,s):
    o,x,y=I(); a=el(x,y,11,4,6,7)&~el(x,y,11,4,3,4); pinta(o,a,r,2); m=quad(x+2,y-4,11,11)|el(x,y,-2,14,11,3); pinta(o,m,r,3); pinta(o,m&(x>4),r,2); pinta(o,m&(x<-9),r,4); pinta(o,el(x,y,-2,-7,11,3),r,4); pinta(o,el(x,y,-2,-7,9,2),s,2)
    for k in(-6,0,5): pinta(o,(np.abs(x-k-np.sin(y*.7)*1.4)<.8)&(y<-10)&(y>-18),'pap',3)
    return o
def cha_de_boldo():
    o=caneca('pap','verde'); _,x,y=I(); f=el(*gira(x,y,-35,-2,4),0,0,6,3); pinta(o,f,'verde',2); pinta(o,f&(gira(x,y,-35,-2,4)[1]<-.6),'verde',3); return o
def cafe_requentado(): return caneca('vme','cbl')
def rojao():
    o,x,y=I(); a,b=gira(x,y,-50); v=quad(a+8,b,12,1); pinta(o,v,'crv',3); m=quad(a-5,b,9,4.6); pinta(o,m,'vme',2); pinta(o,m&(b<-1.4),'vme',3); pinta(o,m&(np.abs(a-5)<1.6),'lrj',3); p=(a>=14)&(a<20)&(np.abs(b)<(20-a)*.9); pinta(o,p,'azu',2); f=linha(40,40,[(10,24),(6,21),(4,24)],1.6); pinta(o,f,'pap',2); pinta(o,el(x,y,-16,5,3,3),'lrj',4); return o
def marmitex():
    o,x,y=I(); m=el(x,y,0,4,17,11); pinta(o,m,'aco',2); pinta(o,m&(x<-6),'aco',3); pinta(o,el(x,y,0,1,15,8),'pap',3); pinta(o,el(x,y,-6,1,7,5),'cbl',2); pinta(o,el(x,y,7,-1,6,4),'verde',2); pinta(o,el(x,y,6,4,5,3),'lrj',3); [pinta(o,el(x,y,-8+k*3,k%2*2,1.4,1),'cbl',4) for k in range(3)]; return o
def pastel_de_pimenta():
    o,x,y=I(); a,b=gira(x,y,-12); m=el(a,b,0,6,16,17)&(b<8); pinta(o,m,'crv',3); pinta(o,m&(b<-4),'crv',4); pinta(o,m&(b>5),'crv',2); pinta(o,m&(np.abs(b-6)<.7)&(a.astype(int)%3==0),'crv',1); p=linha(40,40,[(16,24),(22,22),(28,25),(31,30)],4); pinta(o,p,'vme',2); pinta(o,p&(y<4),'vme',3); pinta(o,linha(40,40,[(16,24),(13,21)],2),'verde',2); return o
def caldo_de_mocoto():
    o,x,y=I(); m=el(x,y,0,2,17,15)&(y>1); pinta(o,m,'crv',1); pinta(o,m&(x<-5),'crv',2); pinta(o,quad(x,y-17,7,2),'crv',1); pinta(o,el(x,y,0,1,17,5),'crv',3); pinta(o,el(x,y,0,1,14.6,3.6),'lrj',2); pinta(o,el(x,y,-4,1,4,1.6),'pap',3); pinta(o,el(x,y,6,2,2.6,1.2),'verde',3)
    for k in(-7,0,7): pinta(o,(np.abs(x-k-np.sin(y*.7)*1.4)<.8)&(y<-6)&(y>-16),'pap',3)
    return o
def rapadura():
    o,x,y=I(); a,b=gira(x,y,-10); caixa(o,a,b,15,9,'cbl',3); [pinta(o,quad(a-k,b,.6,8),'cbl',1) for k in(-5,5)]; p=quad(a,b-6,16,5); pinta(o,p,'pap',3); pinta(o,p&(b<2.4),'pap',4); pinta(o,p&(np.abs(b-6)<.8),'vme',2); return o
def moeda_da_sorte():
    o,x,y=I(); pinta(o,el(x,y,1.4,1.4,15,15),'lrj',0); m=el(x,y,0,0,15,15); pinta(o,m,'lrj',3); pinta(o,m&~el(x,y,0,0,12.4,12.4),'lrj',2); pinta(o,m&(x+y<-13),'lrj',4)
    for g in(45,135,225,315): u=math.radians(g); pinta(o,el(x,y,4*math.cos(u),4*math.sin(u)-1,3.6,3.6),'verde',2)
    pinta(o,linha(40,40,[(20,20),(23,29)],1.6),'verde',1); return o
def bolso_costurado():
    o,x,y=I(); m=quad(x,y,14,14)&~((y>8)&(np.abs(x)>14-(y-8)*.9+4)); m=quad(x,y+2,14,11)|(el(x,y,0,8,14,8)&(y>7)); pinta(o,m,'azu',2); pinta(o,m&(x<-8),'azu',3); pinta(o,quad(x,y+10,15,3.6),'azu',3); s=((x+y).astype(int)%4<2); pinta(o,m&(np.abs(np.abs(x)-11.6)<.7)&s,'lrj',4); pinta(o,quad(x,y+7.6,13,.7)&s,'lrj',4); pinta(o,quad(x-3,y-4,5,5),'vme',2); pinta(o,quad(x-3,y-4,5,5)&~quad(x-3,y-4,4,4)&s,'pap',4); return o
def bota_de_borracha():
    o,x,y=I(); m=quad(x+4,y+5,7,12)|quad(x-1,y-10,13,5)|el(x,y,9,9,6,6)&(y<15); pinta(o,m,'lrj',3); pinta(o,m&(x<-7),'lrj',4); pinta(o,m&(x>1)&(y<4),'lrj',2); pinta(o,quad(x+4,y+15,8,2.4),'lrj',2); pinta(o,quad(x-1.4,y-15,15,1.8),'coal',2); return o
def vela_reserva():
    o,x,y=I(); pinta(o,el(x,y,0,15,13,3.6),'aco',2); pinta(o,el(x,y,0,14,11,2.4),'aco',3); m=quad(x,y-4,5.4,10); pinta(o,m,'pap',3); pinta(o,m&(x>2),'pap',2); pinta(o,m&(x<-3),'pap',4); pinta(o,quad(x-4,y+1,1.4,5),'pap',4); pinta(o,quad(x,y+7,.8,2),'coal',1); f=el(x,y,0,-11,3.8,6.4); pinta(o,f,'lrj',2); pinta(o,el(x,y,0,-10,2.4,4.4),'lrj',4); return o
def receita_do_avo():
    o,x,y=I(); a,b=gira(x,y,7); caixa(o,a,b,13,16,'pap',2); pinta(o,quad(a,b+11,8,1),'vme',2); [pinta(o,quad(a+(12-l)/2-1,b+6-k*4,l/2+2,.7),'cbl',2) for k,l in enumerate((14,11,15,9,12))]; pinta(o,el(a,b,7,10,5,4),'cbl',3); pinta(o,el(a,b,7,10,3.6,2.8),'pap',2); return o
def costura():
    o,x,y=I(); c=quad(x+6,y-3,8,11); pinta(o,c,'vme',2); pinta(o,c&(x<-9),'vme',3); pinta(o,c&(np.sin(y*2)>.3),'vme',1); [pinta(o,quad(x+6,y-k,10,2),'crv',3) for k in(-9,15)]; pinta(o,linha(40,40,[(34,5),(24,35)],2.4),'aco',4); pinta(o,linha(40,40,[(22,22),(29,24),(33,16),(34,6)],1.4),'vme',3); return o
TUDO=(pocao,cha_de_boldo,cafe_requentado,rojao,marmitex,pastel_de_pimenta,caldo_de_mocoto,rapadura,moeda_da_sorte,bolso_costurado,bota_de_borracha,vela_reserva,receita_do_avo,costura)
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(f'{saida}/loja',exist_ok=True)
    for f in TUDO: folha([borda(f(),R['coal'][0])]).save(f'{saida}/loja/{f.__name__}.png')
