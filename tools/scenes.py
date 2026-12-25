"""Tiles 32x32 + telas de exemplo em 480x270."""
import os
from pixelkit import *
from PIL import ImageFont
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets'); T=32
F=ImageFont.truetype(f'{A}/fonts/PressStart2P.ttf',8)
def noise(seed,sc,n=T):
    """ruido periodico (emenda sem costura)"""
    g=np.random.default_rng(seed).random((n,n)); g=nd.gaussian_filter(g,sc,mode='wrap'); return (g-g.min())/(g.max()-g.min())
def tex(r,v):
    n=len(R[r]); yy,xx=np.mgrid[:v.shape[0],:v.shape[1]]
    l=np.clip(np.round(v+BAY[yy%4,xx%4]*.55),0,n-1).astype(int); return np.array(R[r],np.uint8)[l]
def img(a): return Image.fromarray(a).convert('RGBA')
def grass(k):
    a=tex('green',1.35+noise(k,3)*1.1); rng=np.random.default_rng(k+50); G=np.array(R['green'])
    for _ in range(26):
        x,y=rng.integers(0,T),rng.integers(0,T); a[y%T,x]=G[4 if rng.random()<.4 else 3]; a[(y+1)%T,x]=G[3]; a[(y+2)%T,x]=G[1]
    if k==3:
        for x,y in((7,9),(22,20),(14,26)):
            for dx,dy in((0,-1),(0,1),(1,0),(-1,0)): a[y+dy,x+dx]=R['rose'][4]
            a[y,x]=R['gold'][3]
    return img(a)
def dirt(k):
    a=tex('boot',2.1+noise(k+9,2.5)*1.5); rng=np.random.default_rng(k+80)
    for _ in range(7):
        x,y=rng.integers(1,T-3),rng.integers(1,T-3); a[y,x:x+2]=R['boot'][4]; a[y+1,x:x+2]=R['boot'][1]
    return img(a)
def water(k=1): 
    v=1.2+noise(21,2.2)*1.4; a=tex('blue',v); m=np.abs(noise(21,3)-.5)<.03; a[m]=R['blue'][4]; return img(a)
def bricks(r,base,bw,bh,seed,cr=True):
    v=np.zeros((T,T)); rng=np.random.default_rng(seed); n=noise(seed,1.5)
    for y in range(T):
        for x in range(T):
            row=y//bh; X=(x+(row%2)*bw//2)%T; by=y%bh; bx=X%bw
            t=base+((row*7+X//bw*3+seed)%4)*.16+n[y,x]*.9-.45
            if by==0 or bx==0: t=0
            elif by==1 or bx==1: t+=1
            elif by==bh-1 or bx==bw-1: t-=.9
            v[y,x]=t
    a=tex(r,v)
    if cr:
        x,y=rng.integers(8,24),rng.integers(4,10)
        for _ in range(9): a[y%T,x%T]=R[r][0]; y+=1; x+=rng.integers(-1,2)
    return img(a)
def tree():
    c=Cv(64,80); c.fill(c.poly([(27,46),(37,46),(38,68),(45,77),(33,75),(20,78),(26,68)]),'wood',6,noise=.4)
    m=np.zeros((80,64),bool)
    for x,y,q in((32,42,19),(17,40,13),(47,40,13),(23,26,15),(41,25,15),(32,15,13)):
        k=c.ell(x,y,q,q*.85); c.fill(k,'green',12,dith=1.1,noise=.45,seed=x)
    return c.render()
def pillar():
    c=Cv(32,96); c.fill(c.poly([(7,12),(25,12),(25,86),(7,86)],False),'stone',9,dith=.8,noise=.25,bias=.3)
    for x in(12,16,20): c.shift(c.stroke([(x,14),(x,84)],1),-1)
    for y,h in((4,8),(84,10)): c.fill(c.poly([(3,y),(29,y),(29,y+h),(3,y+h)],False),'stone',3,bias=.7)
    return c.render()
def text(d,x,y,s,col=(246,248,255),an='la',sh=(12,10,22)):
    w=F.getlength(s); x=int(x-(w/2 if an=='c' else w if an=='r' else 0)); d.fontmode='1'
    if sh: d.text((x+1,y+1),s,font=F,fill=sh)
    d.text((x,y),s,font=F,fill=col)
def panel(im,x,y,w,h,col=R['gold']):
    d=ImageDraw.Draw(im); d.rectangle((x,y,x+w-1,y+h-1),fill=(12,10,22,255)); d.rectangle((x+1,y+1,x+w-2,y+h-2),fill=col[3]); d.rectangle((x+2,y+2,x+w-3,y+h-3),fill=col[1]); d.rectangle((x+3,y+3,x+w-4,y+h-4),fill=(12,10,22,255))
    g=np.zeros((h-8,w-8)); g[:]=np.linspace(1.6,.3,h-8)[:,None]; im.paste(img(tex('stone',g)),(x+4,y+4))
    for a,b in((x,y),(x+w-4,y),(x,y+h-4),(x+w-4,y+h-4)): d.rectangle((a,b,a+3,b+3),fill=col[4]); d.rectangle((a+1,b+1,a+3,b+3),fill=col[2])
def load(p): return Image.open(f'{A}/{p}').convert('RGBA')
def shadow(im,cx,cy,rx,ry):
    a=np.asarray(im).copy(); yy,xx=np.mgrid[:im.height,:im.width]; m=((xx-cx)/rx)**2+((yy-cy)/ry)**2<1; a[m,:3]=(a[m,:3]*.55).astype(np.uint8); return Image.fromarray(a)
CL={'binga':('BINGA','MAGO',R['purple'],(3,9,2)),'dodo':('DODO','GUERREIRO',R['blue'],(9,2,8)),'daniel':('DANIEL','INVOCADOR',R['teal'],(5,7,4))}

def select(sel='binga'):
    im=Image.new('RGBA',(480,270)); w=[bricks('stone',1.5,16,8,i) for i in range(3)]; fl=[bricks('stone',2.7,32,16,i+5) for i in range(3)]
    for y in range(9):
        for x in range(15): im.paste((w if y<3 else fl)[(x*5+y*3)%3],(x*32,y*32))
    a=np.asarray(im).astype(float).copy(); yy,xx=np.mgrid[:270,:480]
    f=np.full((270,480),.62)
    for i,k in enumerate(CL):
        cx=100+i*140; hw=30+(yy)*.16; on=(np.abs(xx-cx)<hw)&(yy<140); f[on]=1.0 if k!=sel else 1.35
        f[(np.abs(np.abs(xx-cx)-hw)<3)&(yy<140)&((xx+yy)%2==0)]=.8
    q=np.round((f+0)*8)/8; a[...,:3]=np.clip(a[...,:3]*q[...,None],0,255); im=Image.fromarray(a.astype(np.uint8))
    p=pillar()
    for x in(14,154,294,434): im.alpha_composite(p,(x,34))
    d=ImageDraw.Draw(im)
    for i,k in enumerate(CL):
        cx=100+i*140; n,cl,rp,_=CL[k]; c=Cv(110,34)
        c.fill(c.poly([(5,14),(105,14),(105,24),(80,31),(30,31),(5,24)]),'stone',6,noise=.3); c.fill(c.ell(55,13,50,9),'stone',5,bias=.9,noise=.2)
        im.alpha_composite(c.render(),(cx-55,112)); d=ImageDraw.Draw(im)
        d.ellipse((cx-44,118,cx+44,132),outline=rp[4 if k==sel else 2])
        im=shadow(im,cx,125,30,5); im.alpha_composite(load(f'herois/{k}.png').crop((0,0,80,96)),(cx-40,32))
        d=ImageDraw.Draw(im); text(d,cx,146,n,R['gold'][4] if k==sel else (184,190,216),'c')
        if k==sel: text(d,cx-32,146,'>',R['gold'][3],'c'); text(d,cx+32,146,'<',R['gold'][3],'c')
    im.alpha_composite(Image.new('RGBA',(480,20),(12,10,22,255)),(0,0)); d=ImageDraw.Draw(im); d.line((0,20,480,20),fill=R['gold'][2]); text(d,240,7,'ESCOLHA SEU PERSONAGEM',R['gold'][4],'c')
    n,cl,rp,st=CL[sel]; panel(im,6,160,468,104); im.alpha_composite(load(f'retratos/{sel}.png').crop((0,0,96,96)),(12,164)); d=ImageDraw.Draw(im)
    text(d,118,172,n,R['gold'][4]); text(d,118+8*(len(n)+1),172,cl,rp[5])
    for i,(l,v) in enumerate(zip(('VIDA','MAGIA','DEFESA'),st)):
        y=190+i*13; text(d,118,y,l)
        for j in range(10): d.rectangle((172+j*9,y,178+j*9,y+6),fill=rp[4] if j<v else R['stone'][1])
    for i,t in enumerate(('Frentista na Terra,','incendiário no outro mundo.')): text(d,118,232+i*12,t,(184,190,216))
    text(d,374,172,'DIFICULDADE',R['gold'][3],'c'); text(d,374,186,'Média',an='c'); text(d,374,212,'[Enter] Escolher',an='c')
    return im.convert('RGB')

if __name__=='__main__':
    os.makedirs(f'{A}/tiles',exist_ok=True); os.makedirs(f'{A}/../docs/mockups',exist_ok=True)
    ts=[grass(0),grass(1),grass(2),grass(3),dirt(0),dirt(1),dirt(2),water()]+[bricks('stone',3,16,16,i) for i in range(3)]+[bricks('stone',1.5,16,8,i) for i in range(3)]+[bricks('stone',2.7,32,16,i+5) for i in range(2)]
    t=Image.new('RGBA',(256,64)); [t.paste(x,(i%8*32,i//8*32)) for i,x in enumerate(ts)]; t.save(f'{A}/tiles/base.png'); tree().save(f'{A}/tiles/arvore.png'); pillar().save(f'{A}/tiles/pilar.png')
    for n,i in(('selecao',select()),): i.resize((1920,1080),0).save(f'{A}/../docs/mockups/{n}.png')
