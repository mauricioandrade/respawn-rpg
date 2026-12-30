"""Efeitos do Rei Demonio: o carimbo de ferro, o selo em brasa que ele deixa e a vertigem de quem fica tonto.
Uso: python3 tools/efeitos_rei.py [pasta de saida]"""
from efeitos import *
R['fer']=hexs('08080f 14141f 242432 3a3a4c 5a5a70 8c8ca4'); R['bra']=hexs('3a0810 7a1016 c42a1c f2701e ffc04a fff4c0'); R['cra']=hexs('3a2c30 7a6660 b8a48c e6d8b8 fffbe8'); R['som']=hexs('0c0818 1e1234 3a2260 6440a0 a07ee0')
def carimbo_do_rei(i):
    """carimbo de ferro: caveira coroada no cabo e a base em brasa, que pulsa"""
    w,h=104,112; c=S(w,h); k=(0,.5,1,.5)[i]
    # chifres e coroa
    for s in(-1,1): c.f([(52+s*11,20),(52+s*22,15),(52+s*26,2),(52+s*30,16),(52+s*24,25),(52+s*12,28)],'fer',.8,4)
    c.f([(39,14),(37,1),(44,8),(52,-1),(60,8),(67,1),(65,14)],'ouro',.1,3)
    # caveira
    c.e(52,24,14,13,'cra',.5,9); c.f([(44,33),(60,33),(58,43),(46,43)],'cra',.1,4,False)
    # cabo e colarinho
    c.f([(45,43),(59,43),(62,60),(42,60)],'fer',.4,7); c.f([(38,57),(66,57),(69,64),(35,64)],'ouro',0,4,False)
    # base
    c.f([(20,64),(84,64),(94,90),(10,90)],'fer',.6,10); c.f([(7,88),(97,88),(97,98),(7,98)],'fer',1.1,4,False)
    o=np.asarray(c.out()).copy(); x,y=grade(w,h); X,Y=x+w/2,y+h/2
    for s in(-1,1):
        m=((X-52-s*5.5)/4)**2+((Y-25)/4.2)**2<1; pinta(o,m,'fer',0); pinta(o,((X-52-s*5.2)**2+(Y-25.4)**2)<(1.6+k*.7)**2,'bra',4)
    pinta(o,(np.abs(X-52)<1.8-(33-Y)*.25)&(Y>29)&(Y<33),'fer',0)
    for t in range(-6,7,3): pinta(o,(np.abs(X-52-t)<.6)&(Y>35)&(Y<43),'fer',1)
    # rachaduras acesas na base
    for P in([(30,66),(34,74),(29,80),(33,88)],[(70,66),(66,72),(73,80),(70,88)],[(52,66),(49,74),(55,81),(52,88)]): m=linha(w,h,P,2.2); pinta(o,m,'bra',2+int(k*2)); pinta(o,linha(w,h,P,.9),'bra',4)
    for q in(13,91): pinta(o,(X-q)**2+(Y-93)**2<4.4,'ouro',3)
    # brasa embaixo, com pingos
    m=(Y>97)&(Y<103)&(np.abs(X-52)<43); pinta(o,m,'bra',3); pinta(o,m&(Y>99)&(np.abs(X-52)<39),'bra',4+(k>.6)); pinta(o,m&(np.abs(X-52)>40),'bra',2)
    for j,q in enumerate((18,33,47,62,80)): d=((i+j*2)%4)*2.2; pinta(o,(np.abs(X-q)<1.4)&(Y>101)&(Y<104+d),'bra',3)
    return borda(o,R['fer'][0])
def selo_do_rei(i):
    """a marca que fica: coroa sobre o relogio parado, queimada; esfria e vira cinza"""
    w=h=100; o=vazio(w,h); x,y=grade(w,h); r=np.hypot(x,y); a=np.arctan2(y,x)
    m=(np.abs(r-44)<2.2)|(np.abs(r-37)<1)|((r>38)&(r<43)&(np.abs(((a*24/math.pi/2)%1)-.5)<.17))
    # coroa
    m|=(np.abs(x)<18)&(y>-15)&(y<-10); m|=(np.abs(x)<18)&(y<=-15)&(y>-15-(14-np.abs(((x+18)%12)-6)*2.2))&(y>-30)
    # relogio em 5:59
    q=np.hypot(x,y-9); m|=np.abs(q-15)<1.5
    for t in range(12): m|=((x-math.sin(t*math.pi/6)*11.5)**2+(y-9+math.cos(t*math.pi/6)*11.5)**2)<1.5
    m|=linha(w,h,[(50,59),(50,68)],2.6)|linha(w,h,[(50,59),(49,49)],1.8)
    if i==0: m=nd.binary_dilation(m,iterations=2)
    f=ruido(w,h,1.3,71); m&=f>(-.6 if i<5 else (-.18,.05,.3)[i-5])
    n=((5,5),(4,5),(3,4),(3,4),(2,3),(2,3),(1,2),(1,2))[i]
    pinta(o,nd.binary_dilation(m,iterations=2 if i<4 else 1),'bra',(3,2,1,0,0,0,0,0)[i]); pinta(o,m,'bra',n[0]); pinta(o,m&(f>.12),'bra',n[1])
    if 0<i<7:
        g=np.random.default_rng(5)
        for _ in range(16): t=g.uniform(0,6.28); d=g.uniform(20,40); s=g.uniform(.5,1.6); pinta(o,(np.abs(x-math.cos(t)*d)<1)&(np.abs(y-math.sin(t)*d*.9+i*3*s)<1),'bra',max(1,5-i//2))
    return o
def vertigem(i):
    """tres caveirinhas de fumaca rodando devagar em volta da cabeca"""
    w,h=96,44; o=vazio(w,h); x,y=grade(w,h)
    P=[]
    for k in range(3):
        a=(i/8/3+k/3)*2*math.pi
        for t in range(9,0,-1): b=a-t*.15; P.append((min(math.sin(b),math.sin(a))-.01,b,max(.6,4.4-t*.42),t))
        P.append((math.sin(a),a,0,0))
    for s,b,r,t in sorted(P,key=lambda q:(q[0],-q[3])):
        cx,cy=math.cos(b)*37,math.sin(b)*11+3; f=s<-.15
        if t: m=(x-cx)**2+(y-cy-math.sin(t*1.3+i*.8)*1.1)**2<r*r; pinta(o,m,'som',(1 if t>5 else 2) if f else (2 if t>5 else 3)); continue
        k=2 if f else 3; c=((x-cx)/5.2)**2+((y-cy+1.4)/4.7)**2<1; j=(np.abs(x-cx)<3)&(y>cy+1)&(y<cy+6); m=c|j; pinta(o,nd.binary_dilation(m),'som',0); pinta(o,m,'cra',k); pinta(o,c&(y<cy-2.6),'cra',k+1)
        for e in(-2.2,2.2): v=(np.abs(x-cx-e)<1.2)&(np.abs(y-cy+.6)<1.4); pinta(o,v,'som',0); 
        for e in(-2.2,2.2): pinta(o,(np.abs(x-cx-e)<.6)&(np.abs(y-cy+.4)<.6),'bra',3)
        for e in(-1.5,1): pinta(o,(np.abs(x-cx-e)<.5)&(y>cy+3)&(y<cy+6),'som',1)
    return o
REI={'carimbo_do_rei':(carimbo_do_rei,4),'selo_do_rei':(selo_do_rei,8),'vertigem':(vertigem,8)}
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','efeitos')
    os.makedirs(saida,exist_ok=True)
    for nome,(f,n) in REI.items(): folha([f(i) for i in range(n)]).save(f'{saida}/{nome}.png')
