"""Efeitos da ultima habilidade de cada heroi (regiao 5): capelo, diploma, relogio das 18h, match, coquetel e carimbos.
Uso: python3 tools/efeitos_castelo.py [pasta de saida]"""
from efeitos import *
R['ros']=hexs('6a0f34 b81e58 f0447e ff8cb0 ffe4ee')
R['vid']=hexs('2c4a6e 6a94bc a8cce6 e2f4ff')
def el(x,y,cx,cy,a,b): return ((x-cx)/a)**2+((y-cy)/b)**2<1
def capelo(i):
    """chapeu de formatura flutuando em cima da cabeca, com a borla balancando"""
    w,h=44,34; o=vazio(w,h); x,y=grade(w,h); k=(0,-1,-1,0)[i]; b=(-2,0,2,0)[i]
    pinta(o,(np.abs(x)<8)&(y>-1+k)&(y<7+k),'noi',2); pinta(o,(np.abs(x)<8)&(y>5+k)&(y<7+k),'noi',4)
    t=np.abs(x)/18+np.abs(y+3-k)/6.5<1; pinta(o,t,'noi',3); pinta(o,t&(y<-4+k),'noi',4); pinta(o,(np.abs(x)<1.6)&(np.abs(y+3-k)<1.1),'ouro',4)
    pinta(o,linha(w,h,[(22,14+k),(35,16+k),(35+b*.4,23+k)],1.6),'ouro',3); pinta(o,el(x,y,13+b*.6,8+k,1.9,3.4),'ouro',2); pinta(o,el(x,y,12.6+b*.6,7+k,.8,1.8),'ouro',4)
    return borda(o,R['coal'][0])
def diploma(i):
    """o diploma desenrola, brilha e some em riscos"""
    w,h=96,72; o=vazio(w,h); x,y=grade(w,h); l=(5,14,26,34,34,34,34,34)[i]; m=(np.abs(x)<l)&(np.abs(y)<19)
    if i>5: m&=ruido(w,h,1.4,61)>(-.3 if i==6 else .15)
    pinta(o,m,'osso',4); pinta(o,m&(np.abs(y)>16.5),'osso',3); pinta(o,m&(np.abs(np.abs(y)-14)<.7)&(np.abs(x)<l-4),'ouro',2)
    if l>20:
        for q,c in((-9,20),(-4,24),(1,24),(6,15)): pinta(o,m&(np.abs(y-q)<(1.3 if q==-9 else .7))&(np.abs(x)<min(c,l-7)),'noi',2 if q==-9 else 4)
        s=el(x,y,l-10,10,5,5); pinta(o,s,'ros',1); pinta(o,s&el(x,y,l-10.6,9.4,2.6,2.6),'ros',3)
        for a in(-2.4,2.4): pinta(o,(np.abs(x-(l-10+a)-(y-14)*a*.12)<1.5)&(y>14)&(y<23),'ros',2)
    for a in(-1,1): r=(np.abs(x-a*l)<3.2)&(np.abs(y)<21); pinta(o,r if i<6 else r&(ruido(w,h,1.4,62)>.1),'osso',2); pinta(o,(np.abs(x-a*l+1)<.8)&(np.abs(y)<20)&(i<6),'osso',4)
    if 2<i<6:
        for k in range(6): a=k*1.05+i*.4; pinta(o,(np.abs(x-math.cos(a)*42)+np.abs(y-math.sin(a)*27))<3.4-(i-3)*.7,'ouro',4)
    return borda(o,R['coal'][0])
def relogio_18h(i):
    """o relogio digital da parede vira de 17:59 para 18:00 e pisca"""
    m=letras('17:59' if i<3 else '18:00',2); w,h=m.shape[1]+26,48; o=vazio(w,h); x,y=grade(w,h); k=(0,0,0,-3,-1,0,0,0)[i]
    c=(np.abs(x)<w/2-3)&(np.abs(y-k)<15); pinta(o,c,'noi',3); pinta(o,c&(y<-12+k),'noi',4); v=(np.abs(x)<w/2-7)&(np.abs(y-k)<11); pinta(o,v,'coal',0)
    q=np.zeros((h,w),bool); a=(h-m.shape[0])//2+k; q[a:a+m.shape[0],13:13+m.shape[1]]=m
    if i!=5: pinta(o,nd.binary_dilation(q)&v,'ros',0); pinta(o,q,'verde' if i>2 else 'ros',4 if i in(3,4) else 3)
    if i in(3,4):
        for a in(-1,1): pinta(o,linha(w,h,[(w/2+a*(w/2-9),6),(w/2+a*(w/2-4),1)],2),'ouro',4)
    return borda(o,R['coal'][0])
def match(i):
    """dois coracoes se juntam num so, com o MATCH! dentro"""
    w,h=112,84; o=vazio(w,h); x,y=grade(w,h); d=(30,16,5,0,0,0,0,0)[i]; q=(11,13,16,31,27,28,27,20)[i]
    for a in((-1,1) if d else (0,)):
        m=coracao_m(w,h,a*d,-2,q)
        if i==7: m&=ruido(w,h,1.5,71)>.05
        pinta(o,m,'ros',2 if a>=0 else 3); pinta(o,m&(y>q*.25),'ros',1); pinta(o,m&el(x,y,a*d-q*.45,-q*.42,q*.26,q*.2),'ros',4)
    if 2<i<7:
        t=letras('MATCH!',1); a=h//2-6; b=(w-t.shape[1])//2; p=np.zeros((h,w),bool); p[a:a+t.shape[0],b:b+t.shape[1]]=t; pinta(o,nd.binary_dilation(p),'ros',0); pinta(o,p,'osso',4)
    if i in(3,4,5):
        for k in range(8): a=k*.785+.3; e=34+(i-3)*6; pinta(o,(np.abs(x-math.cos(a)*e*1.25)+np.abs(y-math.sin(a)*e*.95))<3.6-(i-3)*.8,'ros',4)
    return borda(o,R['coal'][0])
def coquetel(i):
    """copo alto com as tres tintas em camadas, canudo e guarda-chuvinha"""
    w,h=48,64; o=vazio(w,h); x,y=grade(w,h); f=(0,.25,.5,.75,1,1,.5,.08)[i]; b=9+(20-y)*.09
    v=(np.abs(x)<b)&(y>-20)&(y<21); pinta(o,v,'vid',0); n=20-38*f; z=v&(np.abs(x)<b-1.6)&(y>n)&(y<19.5)
    for r,a,c in(('amarelo',7,20),('magenta',-6,7),('ciano',-20,-6)): t=z&(y+np.sin(x*.7+i)*1.2>=a)&(y+np.sin(x*.7+i)*1.2<c+1.4); pinta(o,t,r,2); pinta(o,t&(x<-3),r,3)
    pinta(o,z&(y<n+1.6),'osso',4); pinta(o,v&(np.abs(x+b-2.6)<.8)&(y<14),'vid',3); pinta(o,v&(np.abs(x)>b-1.3),'vid',2); pinta(o,v&(y>19),'vid',1)
    pinta(o,linha(w,h,[(27,34),(33,6),(39,3)],2),'crm',3); u=(y<-18)&(y>-29)&(np.abs(x+7)<(y+30)*1.1)&(x<4); pinta(o,u,'ros',2); pinta(o,u&(((x+20)//4)%2==0),'ros',4); pinta(o,linha(w,h,[(17,12),(21,22)],1),'osso',2)
    if i in(4,5):
        for k in range(5): a=k*1.26+i; pinta(o,(np.abs(x-math.cos(a)*19)+np.abs(y+2-math.sin(a)*22))<2.6,'osso',4)
    return borda(o,R['coal'][0])
CASTELO={'capelo':(capelo,4),'diploma':(diploma,8),'relogio_18h':(relogio_18h,8),'match':(match,8),'coquetel':(coquetel,8),'noob':(lambda i:reprovado(i,'NOOB'),7),'pena_10':(lambda i:reprovado(i,'PENA 10'),7)}
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','efeitos')
    os.makedirs(saida,exist_ok=True)
    for nome,(f,n) in CASTELO.items(): folha([f(i) for i in range(n)]).save(f'{saida}/{nome}.png')
