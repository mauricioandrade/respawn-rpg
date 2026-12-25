import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from scenes import *
import shutil
O=os.path.join(A,'..','docs','prototipo-hd2d','tex','')
for w in CL:
    for k in('','_batalha'): shutil.copy(f'{A}/herois/{w}{k}.png',O+w+k+'.png')
    shutil.copy(f'{A}/retratos/{w}.png',O+w+'_p.png')
W,H=896,448; TX,TY=28,14
def lay(fn): 
    im=Image.new('RGBA',(W,H))
    for y in range(TY):
        for x in range(TX): im.paste(fn((x*7+y*5+x*y)%3),(x*32,y*32))
    return np.asarray(im)
g=[grass(i) for i in range(3)]; d=[dirt(i) for i in range(3)]; s=[bricks('stone',3,16,16,i) for i in range(3)]
b=lay(lambda k:g[k]).copy(); D=lay(lambda k:d[k]); S=lay(lambda k:s[k])
yy,xx=np.mgrid[:H,:W]; X=xx/16-28; Z=yy/16-12
rng=np.random.default_rng(3); n=nd.gaussian_filter(rng.random((H,W)),5); n=(n-n.mean())/n.std()
big=nd.gaussian_filter(rng.random((H,W)),26); big=(big-big.mean())/big.std()
# manchas de luz na grama
b[...,:3]=np.clip(b[...,:3]*(1+np.round(big*2)/2*.09)[...,None],0,255)
path=np.abs(Z-(1.2+1.3*np.sin(X*.22)))<2.0+n*.22
path|=(np.abs(X-7.5-np.sin(Z*.5))<1.3+n*.2)&(Z<2)
shore=Z<-7.2+n*.35
plaza=(X>-14.5)&(X<-5)&(Z>-6)&(Z<-1)&~((n>1.1)&(big>.2))
for m,L_ in((path,D),(shore,D),(plaza,S)):
    b[m]=L_[m]; e=m&~nd.binary_erosion(m,iterations=2,border_value=1); b[e,:3]=(b[e,:3]*.68).astype(np.uint8)
Image.fromarray(b).convert('RGB').save(O+'ground.png')
bricks('stone',3.3,16,8,2).convert('RGB').save(O+'brick.png'); bricks('stone',3.4,32,32,4,False).convert('RGB').save(O+'slab.png')
v=np.zeros((T,T)); 
for x in range(T): v[:,x]=2+np.sin(x*1.2)*.8
img(tex('wood',v+noise(8,1.2)*1.6-.8)).convert('RGB').save(O+'wood.png')
# tufo de folhas
c=Cv(32,32); rng=np.random.default_rng(5); m=np.zeros((32,32),bool)
for i in range(30):
    a=rng.uniform(0,6.28); q=rng.uniform(0,11.5); x,y=16+q*np.cos(a),16+q*np.sin(a); k=c.ell(x,y,3.1,2,rng.uniform(-1,1)); l=int(np.clip(2.6-(y-16)*.13-(x-16)*.05+rng.uniform(-.8,.8),0,4)); c.flat(k,'green',l)
c.render(False).save(O+'leaf.png')
c=Cv(48,16)
for t in range(3):
    for i in range(9):
        x=t*16+rng.uniform(4,12); h=rng.uniform(5,13); c.flat(c.stroke([(x,16),(x+rng.uniform(-3,3),16-h)],1.2),'green',int(rng.integers(1,5)))
    if t==2:
        for x,y in((36,6),(43,4)): c.px(x,y,'rose',4);c.px(x+1,y,'rose',4);c.px(x,y-1,'rose',4);c.px(x+1,y-1,'gold',3)
c.render(False).save(O+'tuft.png')
# bomba de combustivel antiga: frente 24x40
c=Cv(32,48); c.fill(c.poly([(1,1),(31,1),(31,47),(1,47)],False),'red',5,bias=.2,noise=.35)
c.fill(c.poly([(5,6),(27,6),(27,20),(5,20)],False),'white',3,noise=.3); 
for y in(10,15): c.flat(c.poly([(7,y-2),(25,y-2),(25,y+2),(7,y+2)],False),'black',0); [c.px(x,y,'gold',4) or c.px(x,y-1,'gold',3) for x in range(9,24,3)]
for x,y,q in((4,44,6),(12,47,5),(28,40,5),(25,2,5),(17,1,4)): c.flat(c.ell(x,y,q,q*.8),'green',2); c.flat(c.ell(x-1,y-1,q*.5),'green',3)
c.render(False).convert('RGB').save(O+'pump.png')
