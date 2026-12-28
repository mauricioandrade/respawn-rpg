"""Efeitos das fusoes das regioes 3 e 4: maco, espeto, textao, folha impressa, cartucho pirata e carimbos.
Uso: python3 tools/efeitos_fusoes.py [pasta de saida]"""
from efeitos import *
R['crn']=hexs('4a1410 8a2a1c b8492c dc7c4a f6b88a')
def el(x,y,cx,cy,a,b): return ((x-cx)/a)**2+((y-cy)/b)**2<1
def maco(i):
    """maco de cigarro que chacoalha e cospe as bitucas acesas"""
    w,h=56,64; o=vazio(w,h); x,y=grade(w,h); k=(0,-2,2,-3,3,0)[i]; a=x-k*.6; b=y-6+abs(k)*.8; n=(0,1,2,3,4,4)[i]
    for q in range(4):
        t=np.abs(a-(q*5-7.5))<1.9; e=(5 if q<n else 0)+(q%2)*2
        pinta(o,t&(b>-20-e)&(b<-10),'osso',4); pinta(o,t&(b>-20-e)&(b<-17-e),'ouro',3)
        if q<n: pinta(o,el(a,b,q*5-7.5,-21-e,2.4,2.4),'ouro',4); pinta(o,el(a,b,q*5-7.5,-22-e,1.2,1.2),'osso',4)
    c=(np.abs(a)<13)&(b>-14)&(b<19); pinta(o,c,'osso',3); pinta(o,c&(a<-9),'osso',4); pinta(o,c&(a>9),'osso',2); pinta(o,c&(b>-6)&(b<9),'tinta',3); pinta(o,c&(b>-6)&(b<9)&(a>9),'tinta',1)
    pinta(o,el(a,b,0,1.5,5.4,5.4),'osso',4); pinta(o,el(a,b,0,3,2.6,3.4)|(np.abs(a)+np.abs(b+1)<2.4),'ouro',2); pinta(o,c&(b<-12),'ouro',2)
    return borda(o,R['coal'][0])
def espeto(i):
    """espeto de churrasco girando, com gordura brilhando"""
    w,h=96,36; o=vazio(w,h); x,y=grade(w,h); g=i*math.pi/3
    pinta(o,(np.abs(y)<1.3)&(np.abs(x)<44),'aco',3); pinta(o,(np.abs(y+.6)<.7)&(np.abs(x)<44),'aco',4); pinta(o,(np.abs(y)<3)&(x<-34),'crn',1)
    for q,(cx,r) in enumerate(((-20,8),(-5,9),(10,8.5),(24,7))):
        m=el(x,y,cx,0,r*.86,r*(1.12+.12*math.sin(g+q))); pinta(o,m,'crn',2); pinta(o,m&(y>r*.35),'crn',1); pinta(o,m&el(x,y,cx-1,-r*.45,r*.55,r*.32),'crn',4)
        v=(np.sin(x*.9+q*2+y*.5+g)>.72)&m; pinta(o,v,'crn',0)
    pinta(o,(np.abs(x-37)+np.abs(y)*.45<5),'aco',3)
    return borda(o,R['coal'][0])
def textao(i):
    """balao de conversa que cresce sem parar, linha atras de linha"""
    w,h=96,104; o=vazio(w,h); x,y=grade(w,h); n=(1,2,4,6,8,8,8,8)[i]; T=40-9*n; c=(np.abs(x)<42)&(y>T)&(y<44)
    c&=~((np.abs(x)>39)&((y<T+3)|(y>41))); r=(x<-28)&(x>-40)&(y>=43)&(y<50-(x+40)*.55); pinta(o,c|r,'verde',3); pinta(o,c&(y<T+2),'verde',4); pinta(o,c&(y>41.5),'verde',2)
    for q in range(n):
        l=(68,74,60,72,66,74,52,34)[q]; a=T+5+q*9; pinta(o,(y>a)&(y<a+3)&(x>-36)&(x<-36+l)&((x*.31+q*1.7)%4>.55),'noi',2)
    if i>4: [pinta(o,linha(w,h,[(76+d,91),(78+d,93),(82+d,88)],1.6),'ciano',2) for d in((0,) if i==5 else (0,-4))]
    return borda(o,R['coal'][0])
def folha_impressa(i):
    """folha saindo da impressora, girando no ar, com uma chama impressa"""
    w=h=32; o=vazio(w,h); x,y=grade(w,h); k=(1,.72,.35,.72)[i]; s=(0,.18,.3,-.18)[i]; a=x/k; b=y-x*s; m=(np.abs(a)<10)&(np.abs(b)<13)
    pinta(o,m,'osso',4); pinta(o,m&(b>10.6),'osso',2); pinta(o,m&(np.abs(b+9.4)<.8)&(np.abs(a)<7),'noi',4)
    f=(np.abs(a)<5.4*np.clip((b+6)/8,0,1))&(b<8)&(b>-6)|el(a,b,0,4,5.4,4.4)&(b<9); pinta(o,f&m,'magenta',2); pinta(o,el(a,b,0,5,3,3)&m,'amarelo',2)
    return borda(o,R['coal'][0])
def cartucho_pirata(i):
    """cartucho recarregado, com caveira no rotulo e tinta pingando"""
    w,h=56,64; o=vazio(w,h); x,y=grade(w,h); k=(0,-1,-2,-1,0,1)[i]; b=y-k
    c=(np.abs(x)<17)&(b>-20)&(b<15); pinta(o,c,'preta',2); pinta(o,c&(x<-13),'preta',4); pinta(o,c&(b<-17),'preta',3); pinta(o,(np.abs(x+3)<10)&(b>-24)&(b<=-20),'preta',3); pinta(o,(np.abs(x)<7)&(b>=15)&(b<19),'aco',3)
    r=(np.abs(x)<12)&(b>-13)&(b<10); pinta(o,r,'verde',1); pinta(o,r&(b<-11),'verde',2)
    for a in(-1,1): z=linha(w,h,[(28-a*9,32+k+7),(28+a*9,32+k-2)],2.2); pinta(o,z&r,'osso',3)
    pinta(o,el(x,b,0,-4,6.6,6)|(np.abs(x)<3.6)&(b>0)&(b<4.6),'osso',4); [pinta(o,el(x,b,a*2.7,-3.4,1.8,2.1),'noi',0) for a in(-1,1)]; pinta(o,(np.abs(x)<.8)&(np.abs(b)<1)|(np.abs(np.abs(x)-1.6)<.5)&(b>2)&(b<4.6),'noi',0)
    d=20+((i*2)%12); pinta(o,el(x,b,0,d,2.2,3),'verde',3); pinta(o,el(x,b,-.6,d+.4,.8,1.1),'verde',4)
    return borda(o,R['coal'][0])
FUSOES={'maco':(maco,6),'espeto':(espeto,6),'textao':(textao,8),'folha_impressa':(folha_impressa,4),'cartucho_pirata':(cartucho_pirata,6)}
for n,t in(('para_casa','PARA CASA'),('nota_10','NOTA 10'),('raid','RAID!'),('speedrun','SPEEDRUN'),('rolou','ROLOU!'),('fugiu','FUGIU!'),('black_friday','BLACK FRIDAY'),('liminar','LIMINAR'),('cobrado','COBRADO')): FUSOES[n]=((lambda t:lambda i:reprovado(i,t))(t),7)
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','efeitos')
    os.makedirs(saida,exist_ok=True)
    for nome,(f,n) in FUSOES.items(): folha([f(i) for i in range(n)]).save(f'{saida}/{nome}.png')
