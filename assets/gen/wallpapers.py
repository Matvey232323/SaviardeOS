# Генератор обоев SAVIARDE (собственные, процедурные)
import numpy as np, sys, os
from scipy.ndimage import gaussian_filter
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFilter

OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
INK=(236,232,225); AMB=(217,163,92)
SIZES=[(1920,1080),(1366,768)]
MARK=os.path.join(os.path.dirname(__file__),'..','mark.svg')

def grain(img,amt=5,seed=1):
    a=np.asarray(img).astype(np.float32)
    rng=np.random.default_rng(seed); n=rng.normal(0,amt,a.shape[:2])[...,None]
    return Image.fromarray(np.clip(a+n,0,255).astype(np.uint8))

def vignette(img,strength=.35):
    w,h=img.size; y,x=np.mgrid[0:h,0:w]
    d=np.sqrt(((x-w/2)/(w/2))**2+((y-h/2)/(h/2))**2)/1.414
    a=np.asarray(img).astype(np.float32)*(1-strength*d**2)[...,None]
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))

def field(w,h,seed,scale):
    rng=np.random.default_rng(seed)
    f=gaussian_filter(rng.normal(size=(h//4,w//4)),scale)
    f=(f-f.min())/(f.max()-f.min())
    return np.array(Image.fromarray((f*65535).astype(np.uint16)).resize((w,h),Image.BICUBIC)).astype(np.float32)/65535

# 1. Рельеф: топографические линии, одна янтарная
def topo(w,h):
    f=field(1920,1080,7,22)
    fig=plt.figure(figsize=(w/100,h/100),dpi=100); ax=fig.add_axes([0,0,1,1]); ax.axis('off')
    fig.patch.set_facecolor('#121212')
    ff=np.array(Image.fromarray((f*65535).astype(np.uint16)).resize((w,h),Image.BICUBIC)).astype(np.float32)/65535
    lv=np.linspace(0.04,0.96,30)
    ax.contour(ff,levels=lv,colors=['#262524'],linewidths=0.9*w/1920)
    ax.contour(ff,levels=[lv[19]],colors=['#D9A35C'],linewidths=1.3*w/1920,alpha=.85)
    ax.set_xlim(0,w); ax.set_ylim(h,0)
    fig.canvas.draw(); img=Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[...,:3]); plt.close(fig)
    return grain(vignette(img,.45),3)

# 2. Горизонт: тёмный, тёплое свечение у линии горизонта
def horizon(w,h):
    y,x=np.mgrid[0:h,0:w].astype(np.float32)
    hy=h*0.70
    base=np.array([18,18,18],np.float32)
    glow=np.exp(-((y-hy)/(h*0.16))**2)*np.exp(-((x-w*0.5)/(w*0.55))**2)
    sky=np.clip((hy-y)/hy,0,1)
    img=base+glow[...,None]*np.array([60,38,16],np.float32)*0.9
    img=img*(1-0.25*sky[...,None])
    below=y>hy; img[below]=img[below]*0.55
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8))
    d=ImageDraw.Draw(im)
    d.line([(0,hy),(w,hy)],fill=(150,110,62),width=max(1,round(w/1920)))
    for i in range(1,7):  # отражения
        yy=hy+i*i*h*0.012; ww=w*0.42/i
        d.line([(w/2-ww,yy),(w/2+ww,yy)],fill=(70+40//i,52+30//i,32),width=1)
    return grain(vignette(im.filter(ImageFilter.GaussianBlur(0.6)),.4),3)

# 3. Трафарет: огромная S из логотипа, почти невидимая
def stencil(w,h):
    import subprocess
    im=Image.new('RGB',(w,h),(17,17,17))
    sz=int(h*0.92)
    subprocess.run(['rsvg-convert','-w',str(sz),'-h',str(sz),MARK,'-o','/tmp/_mark.png'],check=True)
    m=Image.open('/tmp/_mark.png').convert('RGBA')
    a=np.asarray(m)[...,3].astype(np.float32)/255
    layer=Image.new('RGB',(sz,sz),(27,26,25))
    mask=Image.fromarray((a*255).astype(np.uint8))
    im.paste(layer,(int(w-sz*1.08),int((h-sz)/2)),mask)
    # тонкая янтарная черта
    d=ImageDraw.Draw(im); s=w/1920
    d.rectangle([int(96*s),int(h-120*s),int(96*s+56*s),int(h-120*s+3*s)],fill=AMB)
    return grain(vignette(im,.35),3)

# 4. Волны: слои мягких тёмных холмов
def dunes(w,h):
    im=Image.new('RGB',(w,h),(16,16,16)); d=ImageDraw.Draw(im)
    rng=np.random.default_rng(3); xs=np.linspace(0,w,400)
    cols=[(22,22,21),(26,25,24),(30,29,27),(35,33,30),(40,37,33)]
    for i,c in enumerate(cols):
        y0=h*(0.38+i*0.12); a=h*0.05*(1+i*0.25)
        ph=rng.uniform(0,6.28,3)
        ys=y0+a*np.sin(xs/w*2.1*np.pi+ph[0])+a*0.5*np.sin(xs/w*4.3*np.pi+ph[1])
        poly=list(zip(xs,ys))+[(w,h),(0,h)]
        d.polygon(poly,fill=c)
        if i==2: d.line(list(zip(xs,ys)),fill=AMB,width=max(1,round(1.4*w/1920)))
    return grain(vignette(im.filter(ImageFilter.GaussianBlur(1.2)),.4),3)

ITEMS={'saviarde-relief':topo,'saviarde-horizon':horizon,'saviarde-stencil':stencil,'saviarde-dunes':dunes}
for name,fn in ITEMS.items():
    for w,h in SIZES:
        fn(w,h).save(f'{OUT}/{name}-{w}x{h}.png',optimize=True)
    print(name)
