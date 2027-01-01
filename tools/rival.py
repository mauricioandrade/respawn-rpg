"""O Rival, chefe da regiao 4: a sombra do heroi escolhido, feita da folha de batalha dele e virada para a direita.
Os retratos dele, para a conversa no meio da luta, saem do retrato do heroi do mesmo jeito.
Uso: python3 tools/rival.py [pasta de assets]"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
AQUI=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.join(AQUI,'..')
HEROIS='binga dodo daniel gustavo serginho rael mauricio anderson pedro'.split()
SOMBRA=np.array([[8,7,20],[24,18,48],[46,34,86],[76,58,128],[116,98,176],[172,164,224]],float)
LONGA=(0,1,2,3,6,7,8,10,11,12,21,22)   # da folha longa do heroi para a longa dos inimigos
BRASA=np.array([150,255,236],float)
def sombra(im):
    """troca a cor pela rampa da sombra e deixa um fio de luz na beirada de cima"""
    a=np.asarray(im.convert('RGBA')).astype(float); m=a[...,3]>127
    v=(a[...,0]*.3+a[...,1]*.55+a[...,2]*.15)/255; n=np.clip(np.round(v**.85*5.4),0,5).astype(int)
    o=np.zeros(a.shape,np.uint8); cor=SOMBRA[n]*.8+a[...,:3]*.2*np.array([.7,.6,1.1])
    o[m,:3]=np.clip(cor,0,255)[m]; o[m,3]=255
    dentro=nd.binary_erosion(m); cima=dentro&~np.roll(dentro,1,0); o[cima,:3]=(o[cima,:3]*.45+BRASA*.55).astype(np.uint8)
    beira=m&~dentro; o[beira,:3]=(34,112,128)   # contorno que brilha, para nao confundir com o heroi
    return Image.fromarray(o)
def folha(heroi):
    f=Image.open(f'{RAIZ}/assets/herois/{heroi}_batalha.png').convert('RGBA')
    usados=LONGA if f.width==128*26 else range(6); b=Image.new('RGBA',(128*len(usados),96))
    for j,i in enumerate(usados): b.paste(sombra(f.crop((i*128,0,i*128+128,96)).transpose(Image.FLIP_LEFT_RIGHT)),(j*128,0))
    return b
if __name__=='__main__':
    saida=sys.argv[1] if len(sys.argv)>1 else os.path.join(RAIZ,'assets')
    for h in HEROIS:
        folha(h).save(f'{saida}/inimigos/rival_{h}.png')
        sombra(Image.open(f'{RAIZ}/assets/retratos/{h}.png').transpose(Image.FLIP_LEFT_RIGHT)).save(f'{saida}/retratos/rival_{h}.png')
