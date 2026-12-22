"""Paint the sky behind a rendered scene and save webp. python3 sky.py IN.png day|night OUT.webp [quality]"""
import sys,numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import zoom,gaussian_filter
inp,t,out=sys.argv[1:4]; q=int(sys.argv[4]) if len(sys.argv)>4 else 82
fg=Image.open(inp).convert('RGBA'); W,H=fg.size; N=t=='night'; r=np.random.default_rng({'py':4,'llm':11,'permit':23,'azure':31,'map':7,'phone':16}.get(inp.split('/')[-1].split('-')[0],4))
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
a,b=(hx('#12212B'),hx('#2F5267')) if N else (hx('#8FBFDC'),hx('#E3F0F5'))
y=np.linspace(0,1,H)[:,None,None]; img=np.repeat(a+(b-a)*np.clip(y/.72,0,1)**.9,W,1); u=H/330 if W/H>3 else H/600
def noise(cx,cy,sq=1):  # smooth layered noise, wider than tall
    n=np.zeros((H,W)); amp=1
    for o in range(7):
        gx,gy=max(3,int(W/(cx*u)*2**o)),max(3,int(H/(cy*u)*2**o))
        if gx>W or gy>H: break
        g=r.random((gy+3,gx+3)); z=zoom(g,((H+4)/(gy),(W+4)/(gx)),order=3)[:H,:W]; n+=z*amp; amp*=.57
    return (n-n.mean())/n.std()
c=noise(190,74); band=np.exp(-((np.linspace(0,1,H)-.30)/.24)**2)[:,None]; d=np.clip((c*.85+band*1.5-1.35)*.9,0,1); d=d*d*(3-2*d)
P=int(9*u)+2; dp=np.roll(np.pad(gaussian_filter(d,7*u),P,mode='edge'),(int(-7*u),int(5*u)),(0,1))[P:-P,P:-P]; sh=np.clip(d-dp*.62,0,1); lit=np.clip(gaussian_filter(sh,1.2*u)*1.9,0,1)
hi,lo=(hx('#5F8197'),hx('#2B485A')) if N else (hx('#FFFFFF'),hx('#C3D6E2'))
col=lo+(hi-lo)*lit[...,None]; img=img*(1-(d*(.55 if N else .92))[...,None])+col*(d*(.55 if N else .92))[...,None]
if N:
    s=np.zeros((H,W)); n=int(W*H/5200); s[r.integers(0,int(H*.62),n),r.integers(0,W,n)]=r.random(n)**2.2; st=np.maximum(gaussian_filter(s,.45*max(1,u/2))*4,gaussian_filter(np.where(s>.72,s,0),1.5)*16); img+=(np.clip(st*(1-d),0,1)*225)[...,None]*np.array([1,.98,.92])
    mx,my,mr=W*(.965 if 'azure' in inp else .90 if W/H<=3.7 and W/H>3 else .60 if W/H>3 else .80),H*.15,13*u; yy,xx=np.mgrid[0:H,0:W]; dd=np.hypot(xx-mx,yy-my); img+=(np.exp(-dd/(mr*3.2))*70)[...,None]; m=np.clip(mr-dd+.5,0,1); sp=gaussian_filter(r.random((H,W)),mr*.18); sp=(sp-sp.mean())/sp.std(); img=img*(1-m[...,None])+(hx('#F4EED9')-np.clip(sp,0,2)[...,None]*14)*m[...,None]
f=np.asarray(fg,float); al=f[...,3:]/255; o=img*(1-al)+f[...,:3]*al
# blend the ground into the page colour at the very bottom
pg=hx('#18272F') if N else hx('#F3F7F9'); k=np.clip((np.linspace(0,1,H)-.86)/.14,0,1)[:,None,None]**1.4; o=o*(1-k)+pg*k
o+=r.normal(0,1.1,(H,W,1)); Image.fromarray(np.clip(o,0,255).astype('uint8')).save(out,quality=q,method=6)
