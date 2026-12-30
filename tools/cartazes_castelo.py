"""Quadros das paredes do castelo: os cartazes da firma, as metas e o Rei do seculo.
As frases ficam curtas porque os herois comentam cada uma em data/examine/.
Uso: python3 tools/cartazes_castelo.py [pasta de saida, padrao assets/]"""
from castelo import *
R.update(per=hexs('2a1a1c 5a4034 8c6c50 b89a70 d8c094 ecdcb4'),san=hexs('24060c 4e0a14 86141e b8262a dc4a3c'),nox=hexs('08070f 12101e 201c32 342e4c 544c70 8078a0'),cra=hexs('3a2c30 7a6660 b8a48c e6d8b8 fffbe8'))
def papel_velho(w,h,seed,r='per',base=3.6):
    """pergaminho manchado, com as bordas comidas e quatro pregos"""
    g=np.random.default_rng(seed); n=ruido(g,6,h,w); f=ruido(g,1,h,w); y,x=np.mgrid[:h,:w]; b=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y)); v=base+n*.35+f*.18-np.clip(5-b,0,5)*.42
    q=np.zeros((h,w,4),np.uint8); C=np.array(R[r]); q[...,:3]=C[np.clip(np.round(v),0,len(C)-1).astype(int)]; q[...,3]=np.where(b>1+n*.9,255,0); m=q[...,3]>0; q[m&~nd.binary_erosion(m,border_value=0)]=(*R[r][0],255)
    for X,Y in((5,5),(w-6,5)): q[Y-1:Y+2,X-1:X+2]=(*R['nox'][1],255); q[Y-1,X-1]=(*R['nox'][5],255)
    return q
def por(q,c):
    a=np.asarray(c.out()); m=a[...,3]>0; q[m]=a[m]; return q
def escreve(q,s,y,r,k,x=None):
    m=letras_altas(s); x=(q.shape[1]-len(s)*8)//2 if x is None else x; cola3(q[...,:3],m,x,y,esc(r,k)); return q
def pingo(q,pts,r='san'):
    for x,y,l in pts: q[y:y+l,x:x+2]=(*R[r][2],255); q[y+l-1:y+l+1,x-1:x+3]=(*R[r][2],255); q[y+l-1,x]=(*R[r][4],255)
    return q
def familia():
    """a familia sem rosto, presa na mesma corrente, e a sombra coroada atras"""
    q=papel_velho(64,72,1); c=S(64,72)
    c.f([(10,68),(8,49),(16,38),(24,34),(40,34),(48,38),(56,49),(54,68)],'nox',-.6,9,False); c.f([(24,34),(23,27),(28,31),(32,25),(36,31),(41,27),(40,34)],'nox',.1,3,False)
    for s in(-1,1): c.f([(32+s*8,36),(32+s*17,33),(32+s*20,25),(32+s*23,35),(32+s*12,42)],'nox',-.4,3,False); c.e(32+s*4,38.5,1.7,1.1,'lava',3,1)
    for x,y,k in((16,51,.9),(48,51,.9),(32,54,.72)): c.f([(x-8*k,68),(x-7*k,y+8*k),(x+7*k,y+8*k),(x+8*k,68)],'san',.3,4); c.e(x,y,7*k,7.6*k,'cra',.4,4); [c.e(x+b*k,y,1.7*k,2.2*k,'nox',-1,1) for b in(-2.8,2.8)]; c.l([(x-2.5*k,y+4*k),(x+2.5*k,y+4*k)],1.1,'nox',0)
    for x in range(8,57,4): c.e(x,61+math.sin((x-8)*.13)*3,2.2,1.4,'aco',.9 if x%8 else 2,1)
    q=por(q,c); escreve(q,'Somos',4,'san',1); return escreve(q,'família',13,'san',1)
def pior():
    """o retrato do pior do mes, com o rosto arrancado a garra"""
    q=papel_velho(64,72,2,base=3.2); c=S(64,72); c.f([(12,27),(52,27),(52,67),(12,67)],'nox',.4,3,False); c.f([(16,66),(19,55),(28,51),(36,51),(45,55),(48,66)],'carp',-.2,5); c.e(32,43,10.5,11.5,'cra',.5,7); [c.px(32+b+j,40+v,'nox',0) for b in(-5,4) for j in(0,1) for v in(0,1,2)]; c.f([(28,53),(36,53),(34,66),(30,66)],'san',.6,2,False)
    q=por(q,c)
    for k in range(3):
        P=[(24+k*6,31+k%2*2),(23+k*6,42),(18+k*6,53+k%2*3)]; im=Image.new('L',(64,72)); d=ImageDraw.Draw(im); d.line(P,fill=255,width=4); a=np.asarray(im)>0; q[a]=(*R['san'][0],255); im=Image.new('L',(64,72)); ImageDraw.Draw(im).line(P,fill=255,width=2); q[np.asarray(im)>0]=(*R['san'][3 if k%2 else 2],255)
    pingo(q,((18,53,8),(24,56,5),(30,53,11))); escreve(q,'O pior',4,'san',1); return escreve(q,'do mês',13,'san',1)
def metas():
    """as metas: cada barra e uma pilha de caveiras, e a seta e uma lanca que fura a moldura"""
    a=np.zeros((80,104,4),np.uint8); a[16:]=papel_velho(104,64,3); c=S(104,80)
    for k,n in enumerate((1,1,2,3,4,5)):
        x=17+k*13
        for j in range(n): y=70-j*8; c.e(x,y,5,4.4,'cra',-.4+j*.12,4); [c.e(x+b,y,1.3,1.5,'nox',-1,1) for b in(-2,2)]; c.l([(x-1.6,y+3.4),(x+1.6,y+3.4)],1,'nox',1)
    P=[(9,64),(24,58),(38,52),(50,46),(64,34),(76,26),(90,8)]; c.l(P,4.6,'nox',0); c.l(P,2.6,'san',3); c.f([(82,10),(97,-1),(97,17),(91,12)],'san',.8,3); a=por(a,c); pingo(a,((37,54,6),(63,36,9),(76,28,5))); escreve(a,'METAS',22,'san',1,11); return a
def seculo():
    """nove vezes o mesmo Rei: o primeiro ainda parece gente, o ultimo e so brasa"""
    im=fundo(112,72,'nox',2); d=moldura(im,'lat2',2); d.rectangle([3,3,108,68],outline=esc('nox',0)); q=np.dstack([np.asarray(im.convert('RGB')),np.full((72,112),255,np.uint8)]).copy(); escreve(q,'Do século',4,'lat2',4); c=S(112,72)
    for k in range(9):
        t=k/8; x=16+(k%5)*20+(k//5)*10; y=29+(k//5)*27; c.f([(x-8,y-12),(x+8,y-12),(x+8,y+11),(x-8,y+11)],'san' if k>3 else 'mad',-.6+t*.4,2,False); c.f([(x-7,y+11),(x-5,y+6),(x+5,y+6),(x+7,y+11)],'nox',.8,3,False)
        if k>1: [c.f([(x+s*3,y-4),(x+s*(4+t*3),y-5-t),(x+s*(4+t*3),y-7-t*4),(x+s*(5+t*3),y-3)],'nox',1.6,2,False) for s in(-1,1)]
        c.e(x,y,4.6,5.6,('cra','cra','cra','bras','bras','bras','san','san','nox')[k],(.6,.2,-.4,1,.6,.2,.4,0,.2)[k],3); c.f([(x-4,y-4),(x-5,y-9),(x-2,y-6),(x,y-10),(x+2,y-6),(x+5,y-9),(x+4,y-4)],'lat2',.6-t*.6,2,False)
        for s in(-1,1): c.px(x+s*2,y,'nox' if k<4 else 'lava',0 if k<4 else 4)
        if k<4: c.l([(x-1.5,y+3),(x+1.5,y+3)],1,'nox',1)
    return por(q,c)
if __name__=='__main__':
    A=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
    os.makedirs(A+'/texturas',exist_ok=True)
    for n,q in(('cartaz_firma',np.hstack([familia(),pior()])),('quadro_metas',metas()),('quadro_seculo',seculo())): Image.fromarray(q).save(f'{A}/texturas/{n}.png')
