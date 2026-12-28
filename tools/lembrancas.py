"""Lembrancas da Terra: nove icones de 64x64, a caixa de achados e perdidos e a flanela que aparece na luta.
Uso: python3 tools/lembrancas.py [pasta de assets]"""
from efeitos import *
R.update(lrj=hexs('6a2208 a8400e e06a1c ff9a3c ffd08a'),azu=hexs('141c4a 22357e 3558b8 5c8ae6 a8ccff'),pel=hexs('5a2c1c 95543a cf8a5e f0b88a ffe0bc'),cbl=hexs('1c0f10 38201c 5a3426 805038 a8744c'),
    rxo=hexs('2a1448 4a2478 7440ac a068d8 d0a4ff'),crv=hexs('3a1a10 6a3218 a05a2c cc8446 eeb878'),pap=hexs('8a7a68 bcae98 e2d8c4 f6f0e0 ffffff'),vme=hexs('4a0810 8c1420 cc2a30 f05a4c ffa890'))
def el(x,y,cx,cy,a,b): return ((x-cx)/a)**2+((y-cy)/b)**2<1
def gira(x,y,g,cx=0,cy=0):
    g=math.radians(g); return (x-cx)*math.cos(g)+(y-cy)*math.sin(g),-(x-cx)*math.sin(g)+(y-cy)*math.cos(g)
def quad(x,y,a,b): return (np.abs(x)<a)&(np.abs(y)<b)
def novo(w=64,h=64): return (vazio(w,h),*grade(w,h))
def caixa(o,x,y,a,b,r,m=2):
    """retangulo com luz em cima e na esquerda, sombra embaixo e na direita"""
    q=quad(x,y,a,b); pinta(o,q,r,m); pinta(o,q&((y>b-2.4)|(x>a-2.4)),r,m-1); pinta(o,q&((y<2-b)|(x<2-a)),r,m+1); return q
def flanela(o,x,y,f=0):
    t=np.sin(x*.22+f)*2.4; b=y-t; c=quad(x,b,24,17)&~((np.abs(x)>21)&(np.abs(b)>14)); pinta(o,c,'lrj',2)
    d=np.sin(x*.3+b*.16+f*1.4); pinta(o,c&(d>.45),'lrj',3); pinta(o,c&(d>.88),'lrj',4); pinta(o,c&(d<-.7),'lrj',1)
    pinta(o,c&(np.abs(np.abs(b)-13)<.8)&((x.astype(int)%4)<2),'lrj',4); pinta(o,c&(np.abs(np.abs(x)-20)<.8)&((y.astype(int)%4)<2),'lrj',4)
    return c
def flanela_do_posto():
    o,x,y=novo(); a,b=gira(x,y,-14); c=flanela(o,a,b,.6); pinta(o,c&el(a,b,9,5,6,4),'coal',1); pinta(o,c&el(a,b,2,9,2.4,1.8),'coal',1); pinta(o,c&el(a,b,-10,-4,5.4,5.4),'pap',3); pinta(o,c&el(a,b,-10,-2.6,2.8,3.2),'vme',2); pinta(o,c&(np.abs(a+10)<(b+9)*.55)&(b<-3)&(b>-9),'vme',2)
    return o
def caneta_vermelha():
    o,x,y=novo(); a,b=gira(x,y,-45)
    c=quad(a,b,17,5); pinta(o,c,'vme',2); pinta(o,c&(b<-1.6),'vme',3); pinta(o,c&(np.abs(b+3)<.8),'vme',4); pinta(o,c&(b>2.6),'vme',1)
    p=(a<=-17)&(a>-28)&(np.abs(b)<(a+28.5)*.42); pinta(o,p,'pap',2); pinta(o,p&(b<0),'pap',3); pinta(o,p&(a<-24.6),'vme',1)
    t=(a>=17)&(a<27)&(np.abs(b)<5.6); pinta(o,t,'vme',1); pinta(o,t&(b<-1),'vme',2); pinta(o,quad(a-15,b+7.4,11,1.4),'aco',4); pinta(o,quad(a-16,b,1.2,5.6),'aco',3)
    r=linha(64,64,[(6,59),(16,53),(22,59),(34,54),(50,58)],2.4); pinta(o,r,'vme',2); return o
def headset():
    o,x,y=novo(); d=np.sqrt((x/23)**2+((y+1)/25)**2); a=(d<1)&(d>.78)&(y<4); pinta(o,a,'noi',3); pinta(o,a&(d>.92),'noi',4); pinta(o,a&(d<.84),'noi',1)
    for s in(-1,1):
        pinta(o,el(x,y,s*21,9,8.4,13),'noi',2); pinta(o,el(x,y,s*22.4,7,4.6,9),'noi',4); pinta(o,el(x,y,s*15.4,9,4.6,11.4),'coal',1); pinta(o,el(x,y,s*23,9,2.6,5),'ciano',3)
    pinta(o,el(x,y,13,14,3,3),'pap',2); m=linha(64,64,[(12,50),(17,58),(29,59)],2.6); pinta(o,m,'noi',3); pinta(o,el(x,y,0,27,5,3.4),'coal',2); pinta(o,el(x,y,-1,26,2,1.2),'ciano',3); return o
def boleto_vencido():
    o,x,y=novo(); a,b=gira(x,y,8); caixa(o,a,b,20,26,'pap',3); pinta(o,quad(a,b+21,17,2.4),'azu',2); pinta(o,quad(a+10,b+21,5,1),'azu',4)
    for q,l in enumerate((30,24,32,18)): pinta(o,(np.abs(b+14-q*5)<.9)&(a>-16)&(a<-16+l),'pap',0)
    k=quad(a,b-19,16,5)&(np.sin(a*2.3)+np.sin(a*1.1+1)>-.2); pinta(o,k,'coal',0)
    u,v=gira(x,y,-18,1,4); f=quad(u,v,24,7); pinta(o,f&~quad(u,v,21.6,4.6),'vme',2); w=quad(u,v,18,2.6)&((u.astype(int)%6)!=0)&~((np.abs(v)<.7)&((u.astype(int)%6)>3)); pinta(o,w,'vme',2); return o
def cracha_do_mercado():
    o,x,y=novo()
    for s in(-1,1): f=linha(64,64,[(32+s*17,1),(32+s*3,20)],3.4); pinta(o,f,'verde',2); pinta(o,f&(np.sin(y*1.2)>.4),'verde',3)
    pinta(o,quad(x,y+12,4,2.6),'aco',3); caixa(o,x,y-9,18,19,'pap',3); pinta(o,quad(x,y+5,17,4.4),'verde',2); pinta(o,quad(x,y+5,10,1),'pap',4)
    c=quad(x+7,y-9,8,8); pinta(o,c,'azu',3); pinta(o,c&el(x,y,-7,8.6,4.2,5),'pel',3); pinta(o,c&el(x,y,-7,18,7,5),'verde',1); pinta(o,c&el(x,y,-7,5,4.8,3),'cbl',1); pinta(o,quad(x+7,y-11.4,1.6,.5),'crn' if 'crn' in R else 'vme',1); [pinta(o,quad(x+7+s*2,y-8.6,.6,.8),'coal',0) for s in(-1,1)]
    [pinta(o,(np.abs(y-3-q*5)<.9)&(x>3)&(x<3+l),'pap',0) for q,l in enumerate((11,8,11))]; pinta(o,quad(x,y-22,14,2.6)&(np.sin(x*2.1)>-.1),'coal',0); return o
def foto_da_ex():
    o,x,y=novo(); a,b=gira(x,y,-9); caixa(o,a,b,21,26,'pap',3); f=quad(a,b+5,17,17); pinta(o,f,'rxo',3); pinta(o,f&(b>4),'rxo',2); pinta(o,f&el(a,b,10,-15,4,4),'amarelo',3)
    pinta(o,f&el(a,b,0,-3,10,12),'cbl',2); pinta(o,f&(np.abs(a)<10)&(b>-3)&(b<8),'cbl',1); pinta(o,f&el(a,b,0,12,13,7),'vme',2); pinta(o,quad(a,b-4,2.4,4)&f,'pel',2); pinta(o,f&el(a,b,0,-3,6.6,8),'pel',3); pinta(o,f&(el(a,b,-3,-10,6,4)|el(a,b,5,-9.6,3.4,3.4)),'cbl',2)
    [pinta(o,quad(a+s*2.8,b+2.6,.8,1.2),'coal',0) for s in(-1,1)]; pinta(o,(np.abs(b-1.6-(-(a/3)**2*.8))<.7)&(np.abs(a)<3),'vme',1)
    h=(el(a,b,-2.6,20,3,2.8)|el(a,b,2.6,20,3,2.8)|((np.abs(a)+np.abs(b-21)*1.0<5.2)&(b>20))); pinta(o,h,'vme',2)
    r=linha(64,64,[(41,4),(36,15),(42,23),(33,34),(39,44),(32,60)],1.3)&quad(a,b,21,26); pinta(o,r,'pap',0); return o
def carimbo():
    o,x,y=novo(); y2=y+5
    pinta(o,el(x,y2,0,-17,9,8.6),'crv',2); pinta(o,el(x,y2,-2.6,-19.6,4,3.4),'crv',4); n=(y2>-12)&(y2<6)&(np.abs(x)<4+((y2+3)/6)**2*.7); pinta(o,n,'crv',2); pinta(o,n&(x<-1),'crv',3); pinta(o,n&(x>2.6),'crv',1)
    pinta(o,quad(x,y2+9,6,1.4),'ouro',3); caixa(o,x,y2-10,20,5,'crv',2); caixa(o,x,y2-17,18,2.4,'vme',1)
    c=(y>18)&(y<30)&(np.abs(x)<25); pinta(o,c&~((np.abs(x)<23)&(y>20)&(y<28)),'vme',2); pinta(o,(np.abs(y-24)<1.7)&(np.abs(x)<19)&((x.astype(int)%5)!=0),'vme',2); return o
def cartucho_reserva():
    o,x,y=novo(); caixa(o,x,y-3,17,21,'preta',2); pinta(o,quad(x+4,y+21,9,4),'preta',3); pinta(o,quad(x+4,y+23.6,9,1.2),'preta',4)
    r=quad(x,y-3,13,15); pinta(o,r,'pap',3)
    for q,c in enumerate(('ciano','magenta','amarelo')): pinta(o,r&(np.abs(x+8.6-q*8.6)<4.3)&(y>-12)&(y<2),c,2 if c!='amarelo' else 3); pinta(o,r&el(x,y,-8.6+q*8.6,-4,2,2.8),'pap',4)
    pinta(o,quad(x,y-8,10,1),'pap',0); pinta(o,quad(x+3,y-12,7,1),'pap',0); pinta(o,quad(x,y-26,9,2.4),'ouro',2); pinta(o,(np.sin(x*1.8)>0)&quad(x,y-26,8,1.6),'ouro',4)
    z=linha(64,64,[(14,22),(50,14)],4.6); pinta(o,z,'verde',2); pinta(o,linha(64,64,[(14,21),(50,13)],1.2),'verde',4); return o
def garrafa_de_whey():
    o,x,y=novo(); l=15-np.clip(y-10,0,20)*.12; c=(np.abs(x)<l)&(y>-14)&(y<29); pinta(o,c,'azu',3); pinta(o,c&(x<-l+3.4),'azu',4); pinta(o,c&(x>l-4),'azu',1); pinta(o,c&(y>-4)&(x>-l+3.4)&(x<l-4),'crv',4); pinta(o,c&(np.abs(y+4)<1)&(np.abs(x)<l-3),'pap',4)
    caixa(o,x,y+17,17,5,'noi',2); pinta(o,quad(x-3,y+25,8,3.6),'noi',3); pinta(o,quad(x-3,y+27,8,1.2),'noi',4); [pinta(o,quad(x-a,y+17,.8,3.6),'noi',0) for a in range(-14,15,4)]
    pinta(o,quad(x,y-9,10,1.5),'coal',1); [pinta(o,quad(x-s*8,y-9,2.2,6),'coal',1) for s in(-1,1)]; [pinta(o,quad(x-s*11.4,y-9,1.4,4),'coal',2) for s in(-1,1)]; [pinta(o,quad(x-9,y-q,2.6,.6),'pap',4) for q in(18,22,26)]; return o
def achados():
    """caixa de papelao aberta, com coisas perdidas saindo por cima"""
    o,x,y=novo(72,60)
    g=linha(72,60,[(50,30),(60,4)],2.6); pinta(o,g,'crv',2); [pinta(o,linha(72,60,[(60,4),(64,3),(65,8)],2.2),'crv',3)]
    pinta(o,el(x,y,-16,-8,11,8)&(y<-4),'azu',2); pinta(o,el(x,y,-18,-11,6,3.4)&(y<-4),'azu',3); pinta(o,quad(x+5,y+4.6,9,1.4),'azu',1)
    pinta(o,el(x,y,4,-10,7,7),'vme',2); pinta(o,(np.abs(y+10)<1.2)&el(x,y,4,-10,7,7),'pap',4); pinta(o,el(x,y,2,-13,2,1.4),'vme',4)
    b=(np.abs(x)<30)&(y>-4)&(y<29); pinta(o,b,'crv',3); pinta(o,b&(x>25),'crv',2); pinta(o,b&(y>26),'crv',2); pinta(o,b&(y<-2),'crv',4); [pinta(o,(np.abs(y+2-(-(np.abs(x)-30)*.2))<2)&(x*s>28)&(x*s<35),'crv',4) for s in(-1,1)]
    caixa(o,x,y-13,24,8,'pap',3); [pinta(o,(np.abs(y-t)<1.6)&(np.abs(x)<l)&((x.astype(int)%5)!=0)&~((np.abs(y-t)<.6)&((x.astype(int)%5)==2)),'coal',1) for t,l in((9.6,17),(16.4,20))]
    return o
def acena(i):
    """a flanela balancando, para o heroi que ainda tem a magia de graca"""
    o,x,y=novo(28,24); c=np.zeros(x.shape,bool); t=np.sin(x*.4+i*math.pi/2)*1.8; b=y-t; c=quad(x,b,11,7); pinta(o,c,'lrj',2); d=np.sin(x*.55+i*math.pi/2); pinta(o,c&(d>.4),'lrj',3); pinta(o,c&(d<-.6),'lrj',1); pinta(o,c&(np.abs(np.abs(b)-5)<.6)&((x.astype(int)%3)==0),'lrj',4); return borda(o,R['coal'][0])
TODAS=[flanela_do_posto,caneta_vermelha,headset,boleto_vencido,cracha_do_mercado,foto_da_ex,carimbo,cartucho_reserva,garrafa_de_whey]
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(f'{saida}/lembrancas',exist_ok=True)
    for f in TODAS: folha([borda(f(),R['coal'][0])]).save(f'{saida}/lembrancas/{f.__name__}.png')
    folha([borda(achados(),R['coal'][0])]).save(f'{saida}/lembrancas/achados.png')
    folha([acena(i) for i in range(4)]).save(f'{saida}/efeitos/flanela.png')
