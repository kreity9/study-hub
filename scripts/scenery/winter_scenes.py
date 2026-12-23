"""Winter places for the Python course. w1..w8 = lesson pictures, w11..w18 = story pictures. x: left to right (-16 to 16 in view), y: away from you, z: height."""
CABIN=dict(a='#A8764A',b='#9A693F')
SCENES={1:dict(out=1),2:dict(out=1),3:dict(out=1,cam=((0,-50,21),(0,9,2.6))),4:dict(out=1,cam=((0,-52,12),(0,8,8.6))),5:CABIN,6:dict(out=1),7:dict(a='#8D7F6C',b='#827460'),8:dict(out=1,cam=((0,-40,9),(0,4,4.4))),
 11:dict(out=1),12:dict(a='#7E9AA8',b='#738F9D'),13:dict(out=1,eve=1,cam=((0,-50,15),(0,9,5.2))),14:dict(out=1,night=1),15:dict(out=1,fog=1),16:dict(out=1),17:dict(a='#B07D50',b='#A27145'),18:dict(out=1,night=1,cam=((0,-50,14),(0,9,5.4)))}
snw=T('snw','#F4F8FC',.85); ice=T('ice','#C9DDEA',.3); blu=T('blu','#2B6CA3',.55); orng=T('orng','#E0762A',.5); teal=T('teal','#2F8C86',.6); plum=T('plum','#75508C',.6); wool=T('wool','#E9DFC9',.95); COL=[redm,blu,amber,teal,plum,orng]
warm=gl('warm','#FFC868',3.2); paperw=T('paperw','#FBF8EF',.85); logm=T('logm','#8A5C39',.8,mixn=(lin('#70482B'),7.))
SP=[]
def spine(x,y,z,h,k=0):   # a pine with snow on it
    if not SP: SP.extend(pine(j,17,13,True,5) for j in range(4))
    obj(SP[k%4],(x,y,z-.1),k*1.7,(h*1.02,h*1.02,h))
def fluff(x,y): return .16*float(fbm(np.array(x/6.+3),np.array(y/6.),3))+.05*float(noise(np.array(x*1.1),np.array(y*1.1)))
def snowland(f,marks=None,tint=None,**k):   # marks(x,y) -> (weight 0..1, colour); f = height
    def col(x,y):
        n=float(fbm(np.array(x/11.),np.array(y/11.),3)); c=mixc('#F6FAFD','#D3E2EE',.32+.5*n)
        if marks:
            w,h=marks(x,y); q=lin(h); c=tuple(a*(1-w)+b*w for a,b in zip(c,q))
        return c
    ground(lambda x,y:f(x,y)+fluff(x,y),col,**k)
def mountains(night=False,eve=False,y=118,seed=0,top=27):   # far peaks with rock and snow
    n=(230,46); xs=np.linspace(-95,95,n[0]); v,cs=[],[]
    for j in range(n[1]):
        t=j/(n[1]-1)
        for x in xs:
            r=top*(.55+.45*math.sin(x/19+seed)+.28*math.sin(x/8.3+2*seed+1)); q=abs(float(fbm(np.array(x/9.+seed),np.array(j/7.),4))); z=max(0,r*.62+5)*t**1.15*(1-.34*q)+(1-t)*2
            v.append((x+2.*float(noise(np.array(x/5.),np.array(j/4.))),y+18*t,z)); k=min(1,max(0,(q-.33)*4.5))*(.35+.65*t); cs.append((*((mixc('#5B7590','#33485F',k)) if night else mixc('#F3D9D6','#8E8AA6',k) if eve else mixc('#F0F6FB','#8FA6B8',k)),1))
    a=n[0]; me=mesh('mnt',v,[(j*a+i,j*a+i+1,(j+1)*a+i+1,(j+1)*a+i) for j in range(n[1]-1) for i in range(a-1)],T('mntm','#FFFFFF',.95,attr='c'),smooth=True); C=me.color_attributes.new('c','FLOAT_COLOR','POINT'); C.data.foreach_set('color',np.array(cs,'f').ravel()); obj(me)
def winter(o):
    N_,E_,F_=o.get('night'),o.get('eve'),o.get('fog'); w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; bg=N['Background']; bg.inputs[1].default_value=.34 if N_ else .55 if E_ else .95 if F_ else .74
    tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); rp=N.new('ShaderNodeValToRGB'); L.new(tc.outputs['Generated'],sp.inputs[0]); L.new(sp.outputs[2],rp.inputs[0]); e=rp.color_ramp.elements
    a,b=('#37587E','#10203A') if N_ else ('#FFC9A0','#5F7FB5') if E_ else ('#D3DDE3','#C3D0D8') if F_ else ('#DCEBF4','#6FA9D6'); e[0].position=0; e[0].color=(*lin(a),1); e[1].position=.26; e[1].color=(*lin(b),1); L.new(rp.outputs[0],bg.inputs[0])
    lp=N.new('ShaderNodeLightPath'); mr=N.new('ShaderNodeMapRange'); L.new(lp.outputs['Is Camera Ray'],mr.inputs['Value']); k=bg.inputs[1].default_value; mr.inputs['To Min'].default_value=k; mr.inputs['To Max'].default_value=k*(1.3 if N_ or E_ else 1. if F_ else 1.55); L.new(mr.outputs[0],bg.inputs[1])   # the sky you see is brighter than the light it gives
    sl=bpy.data.lights.new('sun','SUN'); sl.energy=.35 if N_ else 1.1 if E_ else .7 if F_ else 2.7; sl.color=lin('#A9C4F2' if N_ else '#FFB98A' if E_ else '#FFF1DC'); sl.angle=.5 if F_ else .03; so=bpy.data.objects.new('sun',sl); S.collection.objects.link(so); so.rotation_euler=(V((.66,.55,-.62))).to_track_quat('-Z','Y').to_euler()
    if not F_: mountains(N_,E_,seed=SCENE*.7,top=44 if SCENE==4 else 27)
    if N_ or E_:
        for k in range(90 if N_ else 0): ball(RND.uniform(-72,72),139,RND.uniform(20,42),RND.uniform(.06,.17),gl('star','#FFFFFF',2.5))
        if N_: ball(34,138,33,1.7,gl('moon','#F6EFCB',1.6))
    else:
        if not F_: clouds(31)
def treeline(f,ys=(34,60),n=40,h=(7,11),avoid=lambda x,y:False,xr=(-46,46)):
    for k in range(n):
        x=xr[0]+(xr[1]-xr[0])*(k+RND.random())/n; y=RND.uniform(*ys)
        if not avoid(x,y): spine(x,y,f(x,y),RND.uniform(*h),k)
def snowcap(x,y,z,sx,sy,h=.34,parent=None): return box(x,y,z+h/2,sx,sy,h,snw,parent,bev=min(h*.48,.3),seg=4)
def drift(x,y,z,r,s=.32): ball(x,y,z,r,snw,None,(1,.8,s))
def lantern(x,y,z,s=1.,e=60,hang=False):
    rod((x,y,z),(x,y,z+.16*s),.4*s,dark,None,20); rod((x,y,z+.16*s),(x,y,z+1.02*s),.3*s,warm,None,20); [rod((x+.36*s*math.cos(a),y+.36*s*math.sin(a),z+.14*s),(x+.36*s*math.cos(a),y+.36*s*math.sin(a),z+1.05*s),.035*s,dark,None,6) for a in np.arange(6)*math.pi/3+.3]
    rod((x,y,z+1.02*s),(x,y,z+1.3*s),.46*s,dark,None,20,r2=.16*s); ring(x,z+1.48*s,.2*s,.035*s,dark,None,y); light((x,y-.9*s,z+.7*s),e,.3,'#FFC987')
def gable(x,y,z,w,d,h,m,over=.6):   # a roof with its ridge from left to right, with snow
    for s in(-1,1):
        P=[(-w/2-over,s*(d/2+over),0),(w/2+over,s*(d/2+over),0),(w/2+over,0,h),(-w/2-over,0,h)]
        for lo,hi,mm in((0,.2,m),(.2,.55,snw)):
            q=[(a*(.985 if lo else 1),b,c+lo) for a,b,c in P]; me=mesh('roof',q+[(a,b,c+hi-lo) for a,b,c in q],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mm); o=obj(me,(x,y,z))
            if lo: b_=o.modifiers.new('b','BEVEL'); b_.width=.14; b_.segments=3; me.polygons.foreach_set('use_smooth',[True]*6)
def logs(x,y,z,w,h,r=.3,m=None): [rod((x-w/2,y,z+r+k*r*1.86),(x+w/2,y,z+r+k*r*1.86),r,m or logm,None,12) for k in range(int(h/(r*1.86)))]
def donut(x,y,z,R_,r,m,rx=0,ry=0):   # a snow tube
    a,b=36,14; v=[((R_+r*math.cos(q))*math.cos(t),(R_+r*math.cos(q))*math.sin(t),r*math.sin(q)) for t in np.arange(a)*2*math.pi/a for q in np.arange(b)*2*math.pi/b]
    o=obj(mesh('donut',v,[(i*b+j,((i+1)%a)*b+j,((i+1)%a)*b+(j+1)%b,i*b+(j+1)%b) for i in range(a) for j in range(b)],m,smooth=True),(x,y,z)); o.rotation_euler=(rx,ry,0); return o
def tube(x,y,z,m,s=1.,rx=0,ry=0): donut(x,y,z+.42*s,1.05*s,.44*s,m,rx,ry); o=ball(0,0,0,.72*s,rubber,None,(1,1,.18)); o.location=(x,y,z+.3*s); o.rotation_euler=(rx,ry,0)
def skis(x,y,z,m,h=4.2,lean=0.,poles=True):   # a pair standing in the snow
    for s in(-1,1):
        E=tilt(x+s*.26,y,z-.3,lean,s*.05,0); box(0,0,h/2,.36,.09,h,m,E,bev=.04); T_=tilt(x+s*.26,y,z-.3,lean,s*.05,0); o=box(0,-.1,h+.14,.34,.09,.42,m,T_,bev=.04); o.rotation_euler=(.55,0,0); box(0,-.12,h*.42,.3,.2,.5,dark,E,bev=.05); box(0,-.06,h*.74,.36,.02,.18,paperw,E)
    if poles:
        for s in(-1,1): rod((x+s*.85,y+.1,z-.3),(x+s*.75,y+.15,z+h*.78),.045,chrome); rod((x+s*.752,y+.15,z+h*.72),(x+s*.745,y+.15,z+h*.9),.08,rubber); rod((x+s*.845,y+.1,z+.1),(x+s*.845,y+.1,z+.14),.22,dark,None,14)
def boot(x,y,z,m,s=1.,flip=1): box(x,y,z+.1*s,.66*s,1.3*s,.2*s,rubber,bev=.05*s); box(x,y-.22*s,z+.42*s,.6*s,.86*s,.5*s,m,bev=.2*s,seg=4); rod((x,y+.3*s,z+.3*s),(x,y+.34*s,z+1.35*s),.33*s,m,None,20,r2=.36*s); rod((x,y+.34*s,z+1.3*s),(x,y+.34*s,z+1.55*s),.42*s,wool,None,20); [box(x,y-.04*s+.02*k,z+(.62+.24*k)*s,.4*s,.12*s,.07*s,cream,bev=.02) for k in range(3)]
def skiboot(x,y,z,m,s=1.): box(x,y,z+.12*s,.8*s,1.7*s,.24*s,rubber,bev=.06*s); box(x,y-.3*s,z+.5*s,.76*s,1.05*s,.6*s,m,bev=.2*s,seg=4); o=box(x,y+.32*s,z+1.15*s,.78*s,.86*s,1.7*s,m,bev=.2*s,seg=4); o.rotation_euler=(.16,0,0); [box(x,y-(.2-.06*k)*s,z+(.72+.42*k)*s,.84*s,.5*s,.13*s,(chrome,rubber)[k%2],bev=.03) for k in range(3)]
def glove(x,y,z,m,s=1.):   # hangs with the fingers down; z = top
    box(x,y,z-.24*s,.56*s,.3*s,.46*s,wool,bev=.12*s,seg=3); box(x,y,z-.85*s,.66*s,.28*s,.85*s,m,bev=.13*s,seg=3); [rod((x-.24*s+k*.16*s,y,z-1.2*s),(x-.26*s+k*.175*s,y,z-1.62*s+.06*abs(k-1.4)*s),.085*s,m,None,12) for k in range(4)]; rod((x+.26*s,y,z-.8*s),(x+.52*s,y,z-1.15*s),.1*s,m,None,12)
def mitten(x,y,z,m,s=1.): box(x,y,z+.3*s,.6*s,.3*s,.5*s,m,bev=.13*s,seg=3)
def beanie(x,y,z,m,s=1.,m2=None): ball(x,y,z+.28*s,.62*s,m,None,(1,1,1.05)); rod((x,y,z),(x,y,z+.34*s),.67*s,m2 or cream,None,26); ball(x,y,z+1.02*s,.22*s,m2 or cream)
def goggles(x,y,z,m,s=1.): box(x,y,z+.36*s,1.35*s,.34*s,.66*s,rubber,bev=.2*s,seg=4); box(x,y-.16*s,z+.36*s,1.16*s,.16*s,.48*s,m,bev=.16*s,seg=4); box(x,y+.22*s,z+.36*s,1.2*s,.5*s,.24*s,dark,bev=.06)
def scarf(x,y,z,a,b,s=1.): [box(x,y,z+(.1+k*.19)*s,1.3*s,.9*s,.18*s,a if k%2 else b,bev=.08*s,seg=3) for k in range(4)]
def sled(x,y,z,rot=0,s=1.,m=None,stand=False):   # a wooden sled with runners
    E=empty((x,y,z),rot,s)
    if stand: E.rotation_euler=(-1.32,0,rot); E.location=(x,y,z+.1)
    for a in(-1,1): rod((a*.75,-1.7,.12),(a*.75,1.7,.12),.09,steel,E,8); rod((a*.75,-1.7,.12),(a*.75,-2.15,.42),.09,steel,E,8); rod((a*.75,-2.15,.42),(a*.72,-2.1,.72),.09,steel,E,8); [rod((a*.72,b,.12),(a*.68,b,.7),.07,wood2,E,8) for b in(-1.1,0,1.1)]
    [box(-.72+k*.48,-.15,.76,.42,3.7,.11,m or wood,E,bev=.04) for k in range(4)]; [box(0,b,.67,1.9,.24,.1,wood2,E,bev=.03) for b in(-1.1,1.1)]; rod((-.75,-2.1,.72),(.75,-2.1,.72),.07,redm,E,8)
def snowman(x,y,z,s=1.,rot=0,m=None): ball(x,y,z+.95*s,1.12*s,snw); ball(x,y,z+2.35*s,.8*s,snw); ball(x,y,z+3.45*s,.56*s,snw); rod((x,y-.5*s,z+3.42*s),(x+.08*s,y-1.05*s,z+3.38*s),.1*s,orng,None,12,r2=.015*s); [ball(x+a*.2*s,y-.5*s,z+3.6*s,.065*s,rubber) for a in(-1,1)]; [ball(x,y-.78*s,z+(2.05+.3*k)*s,.075*s,rubber) for k in range(3)]; rod((x,y,z+2.86*s),(x,y,z+3.06*s),.62*s,m or redm,None,22); box(x+.34*s,y-.62*s,z+2.45*s,.28*s,.12*s,.95*s,m or redm,bev=.04); [rod((x+a*.6*s,y,z+2.5*s),(x+a*1.7*s,y-.1,z+3.1*s),.05*s,wood2) for a in(-1,1)]; rod((x,y,z+3.86*s),(x,y,z+3.93*s),.62*s,rubber,None,24); rod((x,y,z+3.9*s),(x,y,z+4.55*s),.4*s,rubber,None,24)
def strings(a,b,d=1.2,n=12,e=22,cols=None):   # a line of small lights
    a,b=V(a),V(b); sag(a,b,d,rubber,.035,n*2)
    for k in range(n): t=(k+.5)/n; p=a.lerp(b,t)-V((0,0,d*math.sin(math.pi*t)+.2)); ball(*p,.15,warm if not cols else gl('sl%d'%(k%4),('#FFC868','#FF7D66','#7CC8FF','#8FE39A')[k%4],3.)); (light(tuple(p-V((0,.4,.2))),e,.2,'#FFC987') if k%3==1 else 0)
def wwindow(x,z,w,h,y=6.9,night=False):   # a window with snow outside
    box(x,y+.1,z,w+.5,.3,h+.5,white,bev=.06); box(x,y-.07,z,w,.04,h,gl('wsky','#A9D2EC',.8))
    for m,b,k,o in((gl('wm1','#C9DDEA',.75),.50,.13,1.),(gl('wm2','#EDF4F9',.85),.26,.05,2.6)):
        n=24; top=[(-w/2+w*i/n,-h/2+h*(b+k*math.sin(o+i*.5)*math.cos(i*.27))) for i in range(n+1)]; plate([(-w/2,-h/2),(w/2,-h/2)]+top[::-1],x,y-.12-(.02 if b<.3 else 0),z,.02,m,None,0)
    for a,s in((-.33,1.),(-.12,.7),(.17,.85),(.36,1.1)):
        [plate([(-.42*s*(1-.2*j),0),(.42*s*(1-.2*j),0),(0,.8*s)],x+a*w,y-.17-.004*j,z-h*.26+j*.42*s,.01,gl('wp','#3D6F5C',.5),None,0) for j in range(3)]
    box(x,y-.24,z,.14,.1,h,white,bev=.03); box(x,y-.24,z,w,.1,.14,white,bev=.03); box(x,y-.4,z-h/2-.2,w+.9,.8,.2,white,bev=.05); snowcap(x,y-.26,z-h/2,w-.1,.12,.22)
def shelfbox(x,z,w,h,cols,rows,y=5.9,d=1.8,m=None):   # open cubbies; gives the middle of each floor
    m=m or wood; box(x,y+d/2,z+h/2,w,.12,h,wood2); [box(x-w/2+w*k/cols,y,z+h/2,.2,d,h+.2,m,bev=.04) for k in range(cols+1)]; [box(x,y,z+h*k/rows,w+.2,d,.2,m,bev=.04) for k in range(rows+1)]
    return [[(x-w/2+w*(c+.5)/cols,y-.1,z+h*r/rows+.1) for c in range(cols)] for r in range(rows)]
def stove(x,y): box(x,y,1.9,2.8,2.2,2.4,rubber,bev=.12); [rod((x+a,y+b,0),(x+a,y+b,.8),.12,rubber) for a in(-1.1,1.1) for b in(-.8,.8)]; box(x,y-1.12,1.9,1.9,.1,1.5,dark,bev=.05); box(x,y-1.19,1.9,1.5,.06,1.1,gl('fire','#FF8A3C',3.),bev=.04); [box(x-.5+k*.5,y-1.24,1.9,.06,.05,1.1,dark) for k in range(3)]; rod((x,y+.3,3.1),(x,y+.3,16),.36,rubber,None,20); light((x,y-2.2,1.8),200,.5,'#FF9A50'); rod((x+.5,y-.4,3.1),(x+.5,y-.4,3.75),.42,teal,None,20); rod((x+.5,y-.4,3.75),(x+.5,y-.4,3.9),.44,teal,None,20,r2=.1)
def firewood(x,y,z=0,n=4,r=.3):
    for i in range(n):
        for j in range(n-i): rod((x+j*2*r+i*r,y-.9,z+r+i*r*1.72),(x+j*2*r+i*r,y+.9,z+r+i*r*1.72),r*.97,logm,None,12); rod((x+j*2*r+i*r,y-.93,z+r+i*r*1.72),(x+j*2*r+i*r,y-.9,z+r+i*r*1.72),r*.8,T('cut','#D9B383',.8),None,12)
def paperstack(x,y,z,n=5): [box(x+.03*(k%2),y,z+.03+k*.05,1.4,1.9,.045,(paperw,cream)[k%2]) for k in range(n)]
flat=lambda x,y: 0 if y<14 else 5.5*math.tanh(((y-14)/50)**1.4*1.1)*(1+.3*math.sin(x/15+1))
# ---------- lesson pictures ----------
def w1():   # a message board: what print() does
    f=flat; snowland(f); treeline(f,(26,56),40,avoid=lambda x,y:3<x<17 and y<40)
    for k,(x,y,h) in enumerate(((-14.5,8,9.5),(-11.2,13,8),(15.6,9,9.8),(-18.5,3,10))): spine(x,y,0,h,k)
    cabin(V((10.4,26,f(10.4,26))),-.25,.95)
    [rod((s*5.6,1,-.3),(s*5.6,1,9.),.34,wood2,None,16) for s in(-1,1)]; box(0,1.05,5.5,10.9,.3,6.2,wood,bev=.05); box(0,.86,5.5,10.1,.12,5.5,T('cork','#C59B66',.95,mixn=(lin('#B48952'),14.)))
    [box(0,.78,5.5+s*2.85,10.9,.3,.36,wood2,bev=.05) for s in(-1,1)]; [box(s*5.2,.78,5.5,.36,.3,5.9,wood2,bev=.05) for s in(-1,1)]
    for k,(a,b,w,h,c,r) in enumerate(((-3.4,6.7,2.1,2.3,paperw,.04),(-.6,6.9,2.6,1.8,cream,-.03),(2.9,6.6,2.2,2.4,T('py','#FFE39A',.8),.05),(-3.5,4.2,2.5,1.7,T('pb','#CFE4F2',.8),-.04),(-.5,4.5,2.1,2.3,paperw,.03),(2.8,4.,2.5,1.8,cream,-.05))): o=box(a,.76,b,w,.03,h,c,bev=.01); o.rotation_euler=(0,r,0); ball(a,.7,b+h/2-.2,.12,COL[k%6])
    gable(0,1,8.6,11.4,2.2,1.5,wood2); [drift(s*5.6,.6,0,1.5) for s in(-1,1)]; drift(1,-.2,-.05,2.6,.14)
    rod((5.8,1,6.4),(7.2,1,6.4),.09,dark); rod((7.1,1,6.4),(7.1,1,6.1),.03,dark); lantern(7.1,1,4.55,1.05,120)
    snowman(-9.6,2.4,0,1.15,0,blu); firewood(9.3,1.8,0,4,.34); snowcap(10.4,1.8,2.1,1.6,1.7,.3)
def w2():   # a cocoa stand
    f=flat; snowland(f,lambda x,y:(.35*math.exp(-((y+4+.6*math.sin(x))/2.2)**2),'#B9CDDC')); treeline(f,(24,54),40)
    [spine(x,y,0,h,k) for k,(x,y,h) in enumerate(((-15,7,10),(-18,12,9),(15,8,9.5),(12.3,13,8)))]
    box(0,1.4,1.9,12.4,2.6,3.6,wood,bev=.08); [box(-5.8+k*1.29,.04,1.9,1.16,.1,3.4,(logm,wood)[k%2],bev=.04) for k in range(10)]; box(0,1.1,3.8,13.2,3.6,.3,wood2,bev=.07); snowcap(0,3.1,3.95,13,.5,.25)
    [rod((s*6.1,y,0),(s*6.1,y,9.),.2,wood2,None,14) for s in(-1,1) for y in(-.4,3.)]; box(0,3.15,6.4,12.2,.15,4.9,T('bk','#7B4C2E',.85)); shelf_=box(0,2.75,6.5,11.6,.8,.16,wood,bev=.03)
    for k in range(12):   # striped awning
        x=-6.6+k*1.2+.0; o=box(x,.9,9.45,1.2,5.4,.12,(redm,cream)[k%2]); o.rotation_euler=(.27,0,0); box(x,-1.72,8.45,1.2,.1,.75,(redm,cream)[k%2],bev=.05)
    o=snowcap(0,1.3,9.6,14.,4.4,.42); o.rotation_euler=(.27,0,0)
    for k,(x,n) in enumerate(((-5.2,6),(-4.3,5),(-3.4,7))): [rod((x,.9,3.96+j*.16),(x,.9,4.5+j*.16),.27,(white,cream)[j%2],None,22,r2=.36) for j in range(n)]
    ball(-1.6,.1,4.05,.52,brass,None,(1,1,.72)); rod((-1.6,.1,3.95),(-1.6,.1,4.03),.62,wood2,None,24); ball(-1.6,.1,4.48,.1,brass)
    rod((.4,.6,3.95),(.4,.6,5.5),.55,T('jarg','#D5E6EA',.12),None,28); [ball(.4+.28*math.cos(k*2.1),.02+.1*math.sin(k),4.1+.13*k,.15,brass,None,(1,.35,1)) for k in range(8)]; rod((.4,.6,5.5),(.4,.6,5.68),.6,chrome,None,28)
    o=box(2.6,-.05,4.25,1.7,2.1,.12,paperw,bev=.02); o.rotation_euler=(.42,0,0); box(2.6,.55,4.12,1.9,1.,.3,wood2,bev=.05); rod((3.75,-.4,4.05),(4.3,.6,4.05),.07,amber); 
    rod((5.1,1.2,3.95),(5.1,1.2,5.55),.85,teal,None,28); rod((5.1,1.2,5.55),(5.1,1.2,5.75),.9,teal,None,28,r2=.4); ball(5.1,1.2,5.9,.15,wood2); [rod((5.1+s*.85,1.2,5.1),(5.1+s*1.15,1.2,5.1),.09,dark) for s in(-1,1)]
    [mug(-4.6+k*1.1,2.55,6.6,COL[k]) for k in range(5)]; [jar(1.6+k*1.35,2.6,6.6,1.2,.42,(cream,T('coc','#5B3521',.9),snw)[k],redm) for k in range(3)]
    lantern(-6.1,-1.1,5.4,.9,90); rod((-6.1,-.4,7.),(-6.1,-1.15,7.),.06,dark); lantern(6.1,-1.1,5.4,.9,90); rod((6.1,-.4,7.),(6.1,-1.15,7.),.06,dark)
    [rod((x,-3.4,0),(x,-3.4,1.5),.75,logm,None,20) for x in(-10.2,9.6)]; [snowcap(x,-3.4,1.45,1.35,1.35,.28) for x in(-10.2,9.6)]; mug(9.6,-3.5,1.7,redm); skis(-9.4,3.5,0,blu,5.); skis(-11.8,4.,0,redm,4.8); [drift(s*6.6,-.3,0,1.3) for s in(-1,1)]
    skier((10.8,20,f(10.8,20)),2.6,1.7,'#2B6CA3'); skier((-6.4,25,f(-6.4,25)),.4,1.6,'#E0762A')
def _fork(x,y):
    if y<8: return math.exp(-((x+.6*math.sin(y/7))/3.1)**4)
    t=(y-8)/34; return max(math.exp(-((x+18*t**1.05+1.5*math.sin(t*4))/max(1.2,2.9-1.3*t))**4),math.exp(-((x-21*t**.9)/max(1.4,3.1-1.*t))**4))
def w3():   # a trail that splits in two
    f=lambda x,y: 0 if y<4 else ((y-4)/46)**1.2*(8+3*math.tanh(x/14)); g=lambda x,y:f(x,y)-.5*_fork(x,y)
    snowland(g,lambda x,y:(_fork(x,y)*(.86+.14*math.sin(x*7)),'#7FA9CB'),n=(300,340))
    clear=lambda x,y:_fork(x,y)>.02
    for k in range(120):
        x=RND.uniform(-34,1); y=RND.uniform(5,60)
        if not clear(x,y) and x<-1.5-.05*y and abs(x)>1.8 and not(x>-10 and y<15): spine(x,y,f(x,y),RND.uniform(5.5,8.5),k)
    for k in range(26):
        x=RND.uniform(17,46) if k%3 else RND.uniform(4,40); y=RND.uniform(30,66)
        if not clear(x,y): spine(x,y,f(x,y),RND.uniform(5,8),k)
    [spine(x,y,0,h,k) for k,(x,y,h) in enumerate(((-14,-3,8),(-10.5,-9,6.5),(15.5,-2,7.5),(17,4,8)))]
    rod((0,9.4,-.4),(0,9.4,7.6),.34,wood2,None,16); snowcap(0,9.4,7.5,.95,.95,.4); ar=lambda s:[(-2.3*s,-.62),(1.6*s,-.62),(2.6*s,0),(1.6*s,.62),(-2.3*s,.62)][::s]
    plate(ar(-1),-1.9,9.,6.3,.24,wood,bev=.05); plate([(a*.86,b*.68) for a,b in ar(-1)],-1.9,8.86,6.3,.06,orng,bev=.02); plate(ar(1),1.9,9.,4.6,.24,wood,bev=.05); plate([(a*.86,b*.68) for a,b in ar(1)],1.9,8.86,4.6,.06,blu,bev=.02); drift(0,8.8,.1,1.7)
    snowcap(-1.9,9.,6.9,3.6,.4,.22); snowcap(1.9,9.,5.2,3.6,.4,.22)
    [(rod((x,y,g(x,y)),(x,y,g(x,y)+2.1),.07,m),ball(x,y,g(x,y)+2.1,.17,m)) for m,P_ in((orng,[(-3.6,2),(-5.6,11.5),(-11.4,17.5),(-14.8,24),(-6.4,24.5),(-11.6,31)]),(blu,[(3.7,2),(6.6,11),(12.6,17.5),(17.6,24),(8.6,22.5),(13.6,31)])) for x,y in P_]
    skier((1.,-4.5,-.4),1.9,1.8,'#C8412B'); skier((14.6,27,g(14.6,27)),1.,1.7,'#2A6FA8'); skier((18.4,33,g(18.4,33)),1.,1.7,'#F2B927')
def w4():   # a chairlift: one chair after another
    f=lambda x,y: max(0,(x+7)*.30)*min(1,max(0,(y+22)/24))+(0 if y<16 else ((y-16)/50)**1.3*6); snowland(f,lambda x,y:(.5*math.exp(-((y-1-.9*math.sin(x/5))/2.6)**4),'#C6D9E7'))
    treeline(f,(26,60),46); [spine(x,y,f(x,y),h,k) for k,(x,y,h) in enumerate(((-15.5,16,8),(-10,19,9),(-3.5,18,8.5),(3.5,19,8),(9.6,18,8.6),(15,20,8),(-17.5,-7,6.),(16.5,-8,5.6)))]
    P=[V((x,9,f(x,9)-.2)) for x in(-13.5,-1.,11.,23.)]; lift(P,8.2,3,1.)
    box(-13.6,12.,2.2,6.2,3.6,4.6,logm,bev=.08); gable(-13.6,12.,4.4,6.2,3.6,1.7,wood2); box(-12.2,10.1,2.5,1.7,.1,1.5,warm,bev=.03); box(-15,10.1,1.8,1.5,.12,3.2,redm,bev=.05)
    for x,y,a,c in((-6.,5.4,.3,'#C8412B'),(4.6,2.4,.35,'#2F8C86'),(-1.4,3.4,-.2,'#F2B927'),(10.6,-1.,.35,'#2A6FA8')): skier((x,y,f(x,y)),a,1.7,c)
def w5():   # boots and gloves, each in its own place
    wwindow(-12.4,9.6,4.8,5.4); C=shelfbox(1.6,.7,14.4,3.1,7,1,4.9,2.2); box(1.6,5.,.35,14.6,2.2,.7,wood2,bev=.05)
    for k,(x,y,z) in enumerate(C[0]): boot(x-.42,y-.2,z,COL[k%6] if k<6 else green,1.05); boot(x+.42,y-.2,z,COL[k%6] if k<6 else green,1.05)
    box(1.6,6.6,7.7,14.8,.3,1.1,wood,bev=.07); 
    for k in range(7): x=C[0][k][0]; rod((x,6.4,7.8),(x,5.9,7.95),.09,brass); ball(x,5.86,7.97,.15,brass); m=(blu,amber,redm,plum,teal,orng,navy)[k]; glove(x-.34,5.8,7.75,m,1.05); glove(x+.36,5.72,7.75,m,1.05)
    box(1.6,6.2,10.6,14.8,1.5,.24,wood,bev=.05); [box(1.6+a,6.5,10.2,.2,.9,.7,wood2,bev=.03) for a in(-6.8,0,6.8)]; [beanie(-4.2+k*2.35,6.1,10.72,COL[(k+3)%6],.95) for k in range(4)]; scarf(6.2,6.1,10.72,redm,cream); scarf(8.,6.1,10.72,blu,cream)
    stove(13.4,4.); firewood(-14.6,3.8,0,4,.42); rug(1.6,-.6,13,5.,redm,cream); box(-9.4,3.6,1.5,3.4,1.5,.24,wood,bev=.05); [box(-9.4+a,3.6,.7,.24,1.2,1.4,wood2) for a in(-1.4,1.4)]; mug(-9.,3.4,1.62,teal); lantern(-10.2,3.5,1.62,.8,40)
def w6():   # a machine that makes snowballs
    f=flat; snowland(f); treeline(f,(24,54),40); [spine(x,y,0,h,k) for k,(x,y,h) in enumerate(((-15.4,6,9.5),(-12.6,12,8.5),(15.8,9,9),(12.6,15,8)))]
    box(-1.6,2.6,3.,8.2,5.,6.,wood2); logs(-1.6,.1,.1,8.4,5.9,.3); [rod((s*4.1-1.6,.1,0),(s*4.1-1.6,.1,6.1),.36,wood2,None,14) for s in(-1,1)]; box(-1.6,2.6,.12,9,5.8,.3,stone,bev=.05)
    box(-1.6,2.4,6.2,9.6,6.4,.35,wood2,bev=.06); snowcap(-1.6,2.4,6.35,9.5,6.3,.5)
    rod((-2.9,1.8,6.7),(-2.9,1.8,7.6),.7,steel,None,28); rod((-2.9,1.8,7.6),(-2.9,1.8,10.2),.72,T('hop','#C8553C',.45,metal=.2),None,36,r2=2.5); rod((-2.9,1.8,10.1),(-2.9,1.8,10.4),2.6,dark,None,36); ball(-2.9,1.8,10.2,2.35,snw,None,(1,1,.5))
    rod((.9,1.8,6.7),(.9,1.8,9.),.34,steel,None,20); rod((.9,1.8,9.),(.9,1.8,9.2),.5,dark,None,20); [ball(.9+.5*k,1.8,9.9+.75*k,.45+.17*k,T('puff','#FFFFFF',1.),None,(1.2,1,.85)) for k in range(3)]
    ring(-4.,3.3,1.1,.16,redm,None,-.55); [rod((-4.,-.55,3.3),(-4.+1.*math.cos(a),-.55,3.3+1.*math.sin(a)),.07,redm) for a in np.arange(3)*2.094+.4]; rod((-4.,-.7,3.3),(-4.,.1,3.3),.2,dark,None,16); rod((-3.3,-.6,4.2),(-3.3,-1.5,4.2),.15,wood,None,14)
    disc(-.9,-.32,3.9,.75,cream,.1); ring(-.9,3.9,.78,.09,brass,None,-.36); rod((-.9,-.42,3.9),(-.5,-.42,4.35),.05,redm); [ball(.9+k*.55,-.35,4.1,.17,(gl('g1','#58E08A',2.),gl('g2','#FFC14D',2.),redm)[k]) for k in range(3)]
    box(2.7,.0,2.9,1.9,.5,2.,dark,bev=.08); 
    for a in(-1,1): o=box(6.,-.5+a*.75,2.35,7.4,.14,.55,wood,bev=.04); o.rotation_euler=(0,.27,0)
    o=box(6.,-.5,2.05,7.4,1.6,.16,wood2,bev=.04); o.rotation_euler=(0,.27,0); [rod((x,-.5,0),(x,-.5,2.9-.27*(x-3)),.13,wood2) for x in(5.2,8.8)]
    [ball(3.6+k*1.75,-.5,3.35-.485*k,.56,snw) for k in range(4)]; [ball(x,y,.5+z,.56,snw) for x,y,z in((10.8,-.6,0),(12.,.1,0),(12.1,-1.3,0),(11.5,-.6,.95),(13.2,-.6,0))]
    rod((-9.3,-.4,.05),(-9.3,-.4,1.7),.75,steel,None,28,r2=1.); ball(-9.3,-.4,1.7,.95,snw,None,(1,1,.5)); rod((-7.4,.1,.1),(-6.7,.6,5.),.1,wood); box(-7.5,.0,.7,1.3,.15,1.5,steel,bev=.1); drift(-1.,-.6,-.05,2.8,.12)
def w7():   # a wall of drawers with labels
    cw,ch=2.9,2.05; x0,z0=-10.2,.9; box(-1.5,6.2,z0+ch*2.5,cw*7+.6,1.9,ch*5+.6,wood2,bev=.08)
    for r in range(5):
        for c in range(7):
            x,z=x0+c*cw,z0+(r+.5)*ch; op=(r,c)==(2,4); y=5.1-(2.1 if op else 0); box(x,y,z,cw-.2,.22,ch-.2,logm if (r+c)%2 else wood,bev=.06)
            box(x,y-.14,z+.32,1.3,.06,.62,brass,bev=.03); box(x,y-.18,z+.32,1.08,.04,.42,paperw); ball(x,y-.28,z-.42,.17,brass)
            if op:
                [box(x+s*(cw/2-.22),y+1.05,z-.05,.14,2.1,ch-.45,wood2) for s in(-1,1)]; box(x,y+1.05,z-.75,cw-.4,2.1,.12,wood2); [(rod((x-.95+k*.63,y+.35,z+.72+.1*(k%2)),(x-.95+k*.63,y+1.5,z+.72+.1*(k%2)),.36,(redm,wool,blu,amber)[k],None,20),ring(x-.95+k*.63,z+.72+.1*(k%2),.2,.05,cream,None,y+.33)) for k in range(4)]
    box(-1.5,5.9,z0+ch*5+.5,cw*7+1.,2.4,.3,wood,bev=.06); Z=z0+ch*5+.65; [beanie(-9.6+k*1.9,5.7,Z,COL[k],.9) for k in range(3)]; lantern(-1.6,5.6,Z,1.,70); carton(4.6,5.7,Z,2.6,1.6,1.5); scarf(7.9,5.7,Z,teal,cream,1.1)
    [rod((s*.75+11.6-.0,4.6-.0,0),(s*.62+11.6,6.3,12.8),.13,wood,None,12) for s in(-1,1)]; [rod((10.92+.01*k,4.65+.13*k,1.+k*1.),(12.28-.01*k,4.65+.13*k,1.+k*1.),.09,wood2) for k in range(12)]
    rug(-1.5,-.6,14,5.,teal,cream); box(-14.4,3.6,1.7,2.6,2.2,.24,wood,bev=.05); [box(-14.4+a,3.6,.8,.24,1.8,1.6,wood2) for a in(-1.,1.)]; boot(-14.9,3.4,1.82,redm,1.); boot(-13.9,3.4,1.82,redm,1.); [ball(3.8+k*.95,-.4+.4*(k%2),.5,.5,(redm,wool,blu)[k]) for k in range(3)]
def w8():   # a chest that keeps things until tomorrow
    f=flat; snowland(f); treeline(f,(24,54),40); [spine(x,y,0,h,k) for k,(x,y,h) in enumerate(((-6.4,6.2,15.5),(13.6,10,10),(-15.5,12,11),(9.6,17,9)))]
    X,Yc=1.8,.6; box(X,Yc,1.5,7.6,3.8,2.9,wood,bev=.08); [box(X,Yc-1.95,.45+k*.72,7.5,.1,.66,(logm,wood)[k%2],bev=.04) for k in range(4)]; box(X,Yc,2.98,7.2,3.4,.1,rubber)
    [box(X+a,Yc-1.98,1.5,.5,.16,3.,brass,bev=.04) for a in(-3.,3.)]; box(X,Yc-2.02,2.3,1.1,.18,1.2,brass,bev=.08); ball(X,Yc-2.14,2.35,.16,dark); [box(X,Yc+s*1.85,3.,7.8,.24,.24,wood2,bev=.05) for s in(-1,1)]; [box(X+s*3.75,Yc,3.,.24,3.8,.24,wood2,bev=.05) for s in(-1,1)]
    n=14   # the round lid, open
    E=tilt(X,Yc+1.95,3.1,-1.72,0,0)
    v=[(a*3.8,-1.9+1.9*math.cos(t),.35+1.25*math.sin(t)) for a in(-1,1) for t in np.linspace(0,math.pi,n)]; me=mesh('lid',v,[(k,k+1,k+1+n,k+n) for k in range(n-1)]+[tuple(range(n)),tuple(range(2*n-1,n-1,-1))],wood); obj(me,parent=E); box(0,-1.9,.2,7.6,3.8,.4,wood2,E,bev=.05); box(0,-1.9,-.02,6.9,3.1,.06,T('lin','#9C3B2C',.9),E)
    [box(a,-1.9,.18,.5,3.9,.5,brass,E,bev=.04) for a in(-3.,3.)]
    for k,(a,b,l,r) in enumerate(((-2.4,-.9,2.3,.25),(-1.3,.1,2.8,-.15),(-.2,-.8,2.2,.1),(.8,.2,3.,-.3),(1.8,-.7,2.4,.2),(2.6,.3,2.6,-.1),(.2,.7,3.2,.2))):
        A_=V((X+a,Yc+b,2.3)); B_=A_+V((math.sin(r)*l,.35,l)); rod(A_,B_,.38,(paperw,cream)[k%2],None,22); d=(B_-A_).normalized(); rod(B_-d*.04,B_+d*.015,.27,T('pin','#D8C9A6',.9),None,22); m_=A_.lerp(B_,.62); rod(m_-d*.12,m_+d*.12,.41,(redm,blu,teal)[k%3],None,22)
    lantern(-4.4,-1.4,.05,1.9,260); drift(X-3.6,Yc-1.8,0,1.5); drift(X+3.9,Yc-1.4,0,1.6); drift(-6.4,5.6,0,2.6,.3)
    firewood(9.2,1.4,0,4,.38); snowcap(10.3,1.4,2.35,1.7,1.7,.3); skis(-10.6,2.4,0,redm,5.4)
# ---------- story pictures ----------
def w11():   # the beginner hill and its big sign, switched off
    f=lambda x,y: (0 if y<3 else ((y-3)/45)**1.15*10*(1+.18*math.sin(x/12+2))); snowland(f,lambda x,y:(.5*(1 if -12<x<4 and y>3 else 0)*(.5+.5*math.sin(x*4))*min(1,(y-3)/4),'#C5D8E6'),n=(320,300)); treeline(f,(48,72),46,avoid=lambda x,y:-14<x<7); [spine(x,y,f(x,y),h,k) for k,(x,y,h) in enumerate(((-18,14,9),(-15.6,22,8.5),(16,17,9),(18.5,8,9.5),(12.4,26,8)))]
    [rod((8.4+s*3.4,1.4,-.3),(8.4+s*3.4,1.4,9.4),.3,steel,None,16) for s in(-1,1)]; box(8.4,1.2,7.,8.6,.7,5.,rubber,bev=.12); box(8.4,.8,7.,7.9,.1,4.3,T('scr','#151B20',.25),bev=.04); snowcap(8.4,1.2,9.45,8.5,.9,.42); [drift(8.4+s*3.4,1.,0,1.3) for s in(-1,1)]
    [ball(5.2+k*.5,.75,4.9,.07,(redm,steel)[k>0]) for k in range(3)]
    for k in range(9): y=5+k*3.1; [(rod((x,y,f(x,y)),(x,y,f(x,y)+1.9),.05,steel),plate([(0,0),(1.,-.3),(0,-.62)],x+.03,y,f(x,y)+1.9,.05,COL[(k+j)%6],bev=0)) for j,x in enumerate((-12.2,4.2-.02*k))]
    [skis(-10.4+k*1.7,-1.6,0,COL[k%6],2.4,0,False) for k in range(7)]
    X=[(-5.,y,f(-5,y)) for y in(4,14,26)]; [(rod((x-8.6,y,z),(x-8.6,y,z+3.2),.16,wood2)) for x,y,z in X]; sag((-13.6,4,X[0][2]+3),(-13.6,14,X[1][2]+3),.3,rubber,.05); sag((-13.6,14,X[1][2]+3),(-13.6,26,X[2][2]+3),.3,rubber,.05)
    for x,y,a,c in((-7.5,9,2.2,'#C8412B'),(-2.2,13,1.,'#F2B927'),(-5.4,19,2.,'#2A6FA8'),(1.,8,2.6,'#2F8C86')): skier((x,y,f(x,y)),a,1.45,c)
def w12():   # a ski rental shop
    wwindow(.6,9.6,6.2,5.2)
    for X,n in((-11.2,6),): 
        box(X,6.4,3.2,8.6,.5,.4,wood,bev=.05); box(X,6.4,8.4,8.6,.5,.4,wood,bev=.05)
        for k in range(n): x=X-3.5+k*1.4; skis(x,5.8,.35,COL[k],10.2-.5*(k%3),.0,False)
        box(X,5.6,.2,8.8,1.6,.4,wood2,bev=.05)
    box(11.2,6.,.3,8.8,2.2,.6,wood2,bev=.05); C=shelfbox(11.2,.6,8.4,10.4,5,4,5.9,2.); [[skiboot(x,y-.1,z,COL[(r*2+c)%6],.82) for c,(x,y,z) in enumerate(row)] for r,row in enumerate(C)]; box(11.2,6.,11.3,8.8,2.2,.3,wood2,bev=.05); [beanie(8.6+k*1.7,5.7,11.45,COL[k],.8) for k in range(4)]
    box(.6,-.8,1.95,12.2,.2,3.5,wood2); desk(.6,12.6,3.9,.6,3.2); [box(-5.2+k*1.29,-1.05,1.9,1.16,.1,3.5,(logm,wood)[k%2],bev=.04) for k in range(10)]; laptop2(1.6,.6,3.9,lambda P:row_ui(P,[(0,1.6,2.4,.22,uik),(0,1.15,2.4,.22,uik),(0,.7,2.4,.22,uik)]),0,False,1.15)
    bell(-1.6,.0,3.92); skiboot(-4.,.5,3.9,redm,.95); goggles(5.2,.2,3.9,orng,1.1)
    box(-9.6,1.2,1.5,5.,1.7,.26,wood,bev=.06); [box(-9.6+a,1.2,.7,.3,1.4,1.4,wood2) for a in(-2.1,2.1)]; boot(-10.8,1.,1.65,teal,1.); boot(-9.8,1.,1.65,teal,1.); rug(.6,-3.6,13,3.4,navy,cream)
def w13():   # snow tubing in the evening
    f=lambda x,y: 0 if y<4 else ((y-4)/40)**1.1*13; ln=lambda x:abs(((x+12)%5.)-2.5)
    snowland(lambda x,y:f(x,y)+(.8*max(0,ln(x)-1.7) if -12.<x<8 and y>5 else 0),lambda x,y:(.4*(-12<x<8 and y>5)*(ln(x)<1.6),'#B9CEE4'),n=(340,300)); treeline(f,(30,62),46,avoid=lambda x,y:-14.5<x<10.5)
    [spine(x,y,f(x,y),h,k) for k,(x,y,h) in enumerate(((-16.5,10,9),(-18,20,8),(18.5,13,9)))]
    for k,(x,y,s,rx) in enumerate(((-9.4,-1.6,1.15,0),(-6.4,-2.4,1.15,0),(-7.9,.6,1.15,0),(-3.2,-1.2,1.15,0),(.2,-2.6,1.15,0))): tube(x,y,.1,COL[k%6],s,rx)
    tube(-9.4,-1.6,1.12,COL[4],1.15); [tube(x,y,f(x,y)+.1,c,.95,-.0+.3) for x,y,c in((-9.5,15,redm),(-4.5,24,amber),(.6,18,blu))]
    for i,(x,y) in enumerate(((-9.5,15),(-4.5,24),(.6,18))): z=f(x,y)+.65; ball(x,y-.1,z+.35,.5,COL[(i+3)%6],None,(1,1,1.2)); ball(x,y-.1,z+1.15,.3,T('skin','#C68F6A',.7)); beanie(x,y-.1,z+1.22,COL[(i+1)%6],.42)
    P=[(9.4,y,f(9.4,y)) for y in(3,15,28,42)]; [(rod((x,y,z-.3),(x,y,z+4.4),.17,steel),box(x,y,z+4.4,1.6,.3,.26,steel)) for x,y,z in P]; [sag((a[0]+s*.7,a[1],a[2]+4.4),(b[0]+s*.7,b[1],b[2]+4.4),.35,rubber,.05) for a,b in zip(P,P[1:]) for s in(-1,1)]; [rod((8.7,y,f(9.4,y)+4.2),(8.7,y,f(9.4,y)+1.4),.05,rubber) for y in(7,11,19,23.5,32)]
    box(13.6,1.6,2.4,4.6,3.4,4.8,logm,bev=.08); box(13.4,-.16,3.,2.8,.1,1.9,warm,bev=.03); box(13.4,-.24,3.,.1,.08,1.9,wood2); box(13.4,-.5,1.95,3.4,.9,.18,wood,bev=.04); gable(13.6,1.6,4.7,4.6,3.4,1.7,wood2); light((13.4,-1.6,3.2),260,.5,'#FFC987'); strings((11.,-.6,5.),(16.4,-.6,5.),.4,8,24)
    strings((-13.5,3.4,6.4),(-2.4,3.4,6.4),1.1,12,26); strings((-2.4,3.4,6.4),(8.4,3.4,6.4),1.1,12,26); [rod((x,3.4,-.2),(x,3.4,6.6),.15,wood2) for x in(-13.5,-2.4,8.4)]
def lamp_(x,y,z,h=9.,s=1,e=420): rod((x,y,z-.2),(x,y,z+h),.15*s,dark,None,12); rod((x,y,z+h),(x-1.3*s,y-.2,z+h+.3),.1*s,dark); box(x-1.5*s,y-.2,z+h+.26,1.1*s,.5*s,.22*s,dark,bev=.05); box(x-1.5*s,y-.22,z+h+.12,.9*s,.4*s,.08,gl('lm','#FFE0A8',6.)); snowcap(x-1.5*s,y-.2,z+h+.36,1.*s,.45*s,.14); light((x-1.5*s,y-.4,z+h-.5),e,.4,'#FFD79A')
def w14():   # the plow garage at night
    rd=lambda x,y: math.exp(-((y+5.5-.02*x*x/8)/3.6)**6); f=lambda x,y:flat(x,y)+.55*math.exp(-((abs(y+5.5)-4.7)/.8)**2)*(1 if y<0 else .0); snowland(f,lambda x,y:(rd(x,y)*(.55+.1*math.sin(y*6)),'#A9BFD2')); treeline(f,(26,54),40)
    box(-3.8,8.4,4.2,19.,6.,8.4,T('gar','#8E6E57',.85),bev=.06); [box(-13.+k*.95,5.35,4.2,.06,.06,8.2,wood2) for k in range(20)]; box(-3.8,8.2,8.6,20.,6.8,.5,wood2,bev=.06); snowcap(-3.8,8.2,8.8,20.,6.9,.7)
    X=-8.4; box(X,5.3,3.2,7.2,.1,6.2,T('ins','#D9B98A',.9)); box(X,5.2,6.5,7.8,.4,.4,wood2,bev=.05); [box(X+s*3.75,5.2,3.2,.4,.4,6.6,wood2,bev=.05) for s in(-1,1)]; box(X,5.2,3.1,7.1,.12,6.1,gl('inside','#F3B566',1.1)); [box(X-2.+k*1.3,5.05,1.,.9,.5,1.8,(blu,redm,steel,green)[k],bev=.06) for k in range(4)]; box(X,5.,4.2,6.,.5,.16,wood2); [box(X-2.4+k*1.,4.95,4.7,.6,.4,.8,COL[k%6],bev=.05) for k in range(6)]; light((X,2.6,4.6),900,1.,'#FFC987')
    X=.6; box(X,5.25,3.2,7.2,.2,6.2,T('door','#B8432A',.6),bev=.04); [box(X,5.1,.9+k*1.25,6.9,.08,.07,T('dl','#8E3220',.6)) for k in range(5)]; [box(X-2.1+k*1.4,5.1,4.95,1.,.08,.7,warm,bev=.03) for k in range(4)]; box(X,5.2,6.5,7.8,.4,.4,wood2,bev=.05); [box(X+s*3.75,5.2,3.2,.4,.4,6.6,wood2,bev=.05) for s in(-1,1)]
    # the plow truck, front to the right
    E=empty((1.4,-2.2,.1),0,1.18); [ (rod((x,-1.35,.85),(x,-.85,.85),.85,rubber,E,28),rod((x,-1.4,.85),(x,-1.33,.85),.42,amber,E,20),rod((x,.85,.85),(x,1.35,.85),.85,rubber,E,28)) for x in(-3.4,-1.5,2.6)]
    box(-.4,0,1.35,8.2,1.7,.4,dark,E,bev=.05); box(-2.5,0,2.75,4.4,2.5,2.1,T('bed','#C9641F',.5),E,bev=.08); [box(-4.4+k*.95,-1.28,2.75,.14,.08,2.,orng,E,bev=.02) for k in range(5)]; ball(-2.5,0,3.7,1.35,T('salt','#D8D2C4',.95),E,(1.45,.8,.55)); box(1.1,0,3.05,2.3,2.4,2.9,orng,E,bev=.22,seg=3); box(1.15,-1.23,3.65,1.5,.06,1.1,T('gls','#BCD9EA',.1),E,bev=.1); box(2.28,0,3.65,.1,2.,1.1,T('gls','#BCD9EA',.1),E,bev=.03); box(3.1,0,2.2,1.9,2.2,1.4,orng,E,bev=.18,seg=3); box(4.08,0,2.1,.1,1.5,.8,dark,E); [ball(4.1,s*.85,2.3,.24,gl('hl','#FFF2CC',7.),E,(.4,1,1)) for s in(-1,1)]; box(1.1,-1.25,2.35,.4,.08,.1,dark,E); box(1.1,0,4.6,1.5,.5,.16,dark,E); [ball(1.1+a*.5,0,4.78,.24,gl('bec','#FFA62B',6.),E) for a in(-1,1)]
    v=[]; m_=9
    for j,y in enumerate((-2.5,2.5)): v+=[(5.6+.75*math.cos(t)-(.5 if j else 0),y,1.35+1.25*math.sin(t)) for t in np.linspace(-1.9,1.9,m_)] 
    o=obj(mesh('blade',v,[(k,k+1,k+1+m_,k+m_) for k in range(m_-1)],T('bl','#F2B927',.4,metal=.2),smooth=True),parent=E); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.14; [rod((4.,s*.6,1.2),(5.9,s*.8,1.2),.12,dark,E) for s in(-1,1)]; ball(7.2,0,.2,1.7,snw,E,(.6,1.5,.5)); light((9.6,-3.4,2.4),420,.3,'#FFF0C8')
    lamp_(9.8,2.2,0,9.); lamp_(-14.6,-.6,0,9.); lamp_(17.4,9,0,9.,1,300); [drift(x,y,0,r_,.4) for x,y,r_ in((11.4,3.6,2.4),(14.2,4.2,2.9),(17.2,3.6,2.4))]; light((3.,-9.5,8.),1500,1.6,'#FFE2B8'); light((-3.5,-9.,6.),700,1.4,'#FFE2B8'); [spine(x,y,0,h,k) for k,(x,y,h) in enumerate(((11.8,14,9),(15.4,11.5,8),(-17.8,13,10)))]
def w15():   # the rescue hut in the fog
    f=lambda x,y: 0 if y<9 else ((y-9)/50)**1.2*13*(1+.3*math.sin(x/11)); snowland(f,lambda x,y:(.45*math.exp(-((abs(x-9.+.14*(y+4)**2*.05)-.62)/.3)**2)*(y<4),'#A9BECC')); [spine(x,y,f(x,y),h,k) for k,(x,y,h) in enumerate(((-15.6,9,9),(-12,17,9.5),(-17,20,10),(4,22,9),(9.5,17,8.5),(15.5,14,9.5),(18,24,10),(-3,30,10),(13,32,11),(-8,36,11)))]
    box(-4.,4.4,3.1,8.4,5.,6.2,T('hut','#B23A2A',.7),bev=.06); [box(-4.,1.86,.55+k*.62,8.4,.06,.07,T('hl2','#8A2A1D',.7)) for k in range(10)]; [box(-4.+s*4.2,1.85,3.1,.3,.2,6.2,white,bev=.04) for s in(-1,1)]; gable(-4.,4.4,6.,8.4,5.,2.4,wood2,.8); box(-4.,4.4,.15,9.2,5.8,.4,stone,bev=.06)
    box(-5.8,1.78,2.6,2.,.16,4.4,white,bev=.05); box(-5.8,1.7,2.6,1.7,.12,4.1,wood,bev=.05); ball(-5.2,1.6,2.5,.12,brass); box(-2.2,1.78,3.6,2.9,.16,2.1,white,bev=.05); box(-2.2,1.7,3.6,2.5,.1,1.7,warm); [box(-2.2,1.64,3.6,*q,white) for q in((.1,.08,1.7),(2.5,.08,.1))]; snowcap(-2.2,1.55,2.5,3.1,.45,.25); lantern(-4.1,1.3,4.6,.85,170); light((-3.4,-.6,3.6),200,.6,'#FFC987')
    rod((-.9,5,8.),(-.9,5,14.),.09,steel); [rod((-1.7+.1*k,5,11.5+k*.8),(-.1-.1*k,5,11.5+k*.8),.05,steel) for k in range(3)]; rod((-7,5,7.4),(-7,5,9.8),.4,stone,None,18); snowcap(-7,5,9.7,1.,1.,.3)
    # snowmobile, front to the right
    E=empty((7.6,-1.4,.15),-.12,1.12); box(-1.6,0,.65,4.2,1.1,.9,rubber,E,bev=.35,seg=4); [box(-3.4+k*.42,-.57,.65,.1,.06,.8,steel,E) for k in range(9)]; box(-1.9,0,1.45,3.2,1.2,.6,dark,E,bev=.2,seg=3); box(-3.3,0,1.85,.6,1.1,.6,dark,E,bev=.15,seg=3); box(1.2,0,1.35,2.8,1.5,1.2,redm,E,bev=.4,seg=4); box(.3,0,1.9,1.4,1.3,.7,redm,E,bev=.25,seg=3); o=box(.35,0,2.75,.08,1.2,1.1,T('gls','#BCD9EA',.1),E,bev=.03); o.rotation_euler=(0,-.45,0); rod((-.3,-.85,2.45),(-.3,.85,2.45),.07,rubber,E); rod((.3,0,2.),(-.3,0,2.45),.08,rubber,E); ball(2.5,0,1.65,.26,gl('hl','#FFF2CC',7.),E,(.5,1.6,1)); [ (box(1.9,s*1.05,.1,2.6,.32,.09,amber,E,bev=.03),rod((3.15,s*1.05,.1),(3.6,s*1.05,.5),.1,amber,E),rod((1.8,s*1.05,.15),(1.5,s*.5,1.),.08,steel,E)) for s in(-1,1)]; box(.9,-.78,1.35,1.2,.03,.22,cream,E)
    sled(1.6,-1.2,.05,1.25,.95,orng); skis(-9.6,2.2,0,blu,5.2); skis(-11.8,2.6,0,amber,5.,.05); [drift(x,1.4,0,r) for x,r in((-8.4,1.4),(.4,1.6))]; [rod((x,y,0),(x,y,3.),.09,orng) for x,y in((13.2,1.5),(12.2,8))]
def w16():   # a sleigh and its ticket booth
    f=flat; snowland(f,lambda x,y:(.55*sum(math.exp(-((y+a+.004*x*x)/.32)**2) for a in(4.,1.6))*(x<4),'#A6BED1')); treeline(f,(16,48),60,h=(8,12)); [spine(x,y,0,h,k) for k,(x,y,h) in enumerate(((-15.6,8,11),(-11,12,10.5),(-5.6,13,11.5),(0,12.5,10),(5.4,13.5,11),(16.6,7,10.5)))]
    E=empty((-3.6,-1.2,.1),0,1.3)
    for s in(-1,1):
        P_=[(-4.2,s*1.15,.12),(3.2,s*1.15,.12),(4.2,s*1.15,.42),(4.75,s*1.15,1.1),(4.55,s*1.15,1.75),(4.1,s*1.15,1.8)]; [rod(a,b,.09,brass,E,10) for a,b in zip(P_,P_[1:])]; [ball(*p,.09,brass,E) for p in P_]; [rod((x,s*1.15,.12),(x,s*1.,1.1),.08,dark,E,8) for x in(-2.8,-.6,1.8)]
        side=[(-3.4,1.05),(2.6,1.05),(3.35,1.5),(3.55,2.3),(3.2,2.35),(2.5,2.),(1.,1.95),(.5,2.7),(-.5,2.75),(-1.,2.1),(-2.2,2.2),(-2.9,3.6),(-3.6,3.9),(-3.85,3.),(-3.7,1.7)]; plate(side,0,s*1.05,0,.16,redm,E,.05); [rod((a[0],s*1.05-(.09 if s<0 else -.09),a[1]),(b[0],s*1.05-(.09 if s<0 else -.09),b[1]),.055,brass,E,8) for a,b in zip(side[2:],side[3:-1])]
    box(-.3,0,1.05,6.2,2.,.2,wood2,E,bev=.04); o=box(-2.6,0,2.55,.3,2.,2.4,T('sred','#8E2F24',.8),E,bev=.12); o.rotation_euler=(0,-.2,0); box(-1.7,0,1.85,1.9,1.95,.6,T('sred','#8E2F24',.8),E,bev=.2,seg=3); box(.55,0,1.85,1.1,1.95,.6,T('sred','#8E2F24',.8),E,bev=.2,seg=3); box(-1.6,-.2,2.22,1.7,1.5,.2,teal,E,bev=.08,seg=3); [box(-1.6+k*.5-.5,-.97,2.0,.1,.05,.5,cream,E) for k in range(3)]
    L_=lambda x,y,z:tuple(V((-3.6,-1.2,.1))+1.3*V((x,y,z))); lantern(*L_(3.5,-1.1,2.32),.95,110); lantern(*L_(-3.3,-1.35,3.95),.95,110) ; rod(L_(4.6,-.6,.9),L_(6.6,-.6,.55),.09,wood2); rod(L_(4.6,.6,.9),L_(6.6,.6,.55),.09,wood2)
    X=9.8; box(X,3.6,3.,5.,3.8,6.,logm,bev=.06); logs(X,1.65,.1,5.,2.7,.27); [rod((X+s*2.5,1.6,0),(X+s*2.5,1.6,6.),.26,wood2,None,14) for s in(-1,1)]; box(X,1.55,4.3,3.6,.14,2.4,wood2); box(X,1.48,4.3,3.2,.1,2.,warm); box(X,1.4,4.3,.1,.08,2.,wood2); box(X,1.,3.02,4.,1.3,.2,wood,bev=.05); gable(X,3.6,5.9,5.,3.8,2.1,wood2,.7); bell(X-1.2,.9,3.14); light((X,-.6,4.4),200,.5,'#FFC987')
    [drift(X+s*2.6,1.2,0,1.3) for s in(-1,1)]; [rod((x,2.,0),(x,2.,2.),.14,wood2) for x in(3.4,5.8)]; sag((3.4,2.,1.9),(5.8,2.,1.9),.4,redm,.07); strings((X-3.,.9,6.),(X+3.,.9,6.),.35,9,16); firewood(13.6,1.6,0,3,.36)
def w17():   # lost and found
    wwindow(-13.2,9.4,3.8,5.); C=shelfbox(1.,4.6,20.,7.8,7,3,5.9,2.)
    it=[lambda x,y,z:beanie(x,y,z,redm,1.05),lambda x,y,z:goggles(x,y,z,orng,1.2),lambda x,y,z:(mitten(x-.5,y,z,blu,1.3),mitten(x+.5,y,z,blu,1.3)),lambda x,y,z:scarf(x,y,z,teal,cream,1.2),lambda x,y,z:beanie(x,y,z,blu,1.05,amber),lambda x,y,z:goggles(x,y,z,T('gv','#7E5BB0',.25),1.2),lambda x,y,z:(mitten(x-.5,y,z,redm,1.3),mitten(x+.5,y,z,redm,1.3)),
     lambda x,y,z:goggles(x,y,z,blu,1.2),lambda x,y,z:(beanie(x-.62,y,z,teal,.85),beanie(x+.62,y+.2,z,plum,.85)),lambda x,y,z:mug(x,y,z,redm),lambda x,y,z:skiboot(x,y+.1,z,orng,.98),lambda x,y,z:(mitten(x-.5,y,z,amber,1.3),mitten(x+.5,y,z,plum,1.3)),lambda x,y,z:beanie(x,y,z,green,1.05),lambda x,y,z:scarf(x,y,z,redm,wool,1.2),
     lambda x,y,z:scarf(x,y,z,navy,amber,1.2),lambda x,y,z:beanie(x,y,z,amber,1.05,redm),lambda x,y,z:goggles(x,y,z,teal,1.2),lambda x,y,z:(mitten(x-.5,y,z,green,1.3),mitten(x+.5,y,z,green,1.3)),lambda x,y,z:beanie(x,y,z,plum,1.05),lambda x,y,z:carton(x,y,z,1.8,1.3,1.3),lambda x,y,z:goggles(x,y,z,redm,1.2)]
    for r,row in enumerate(C):
        for c,q in enumerate(row): it[r*7+c](*q)
    box(1.,1.,1.75,19.,2.8,3.5,wood2,bev=.08); logs(1.,-.45,.05,19.,3.4,.29); box(1.,.8,3.7,19.8,3.6,.34,wood,bev=.08); [rod((1.+s*9.5,-.5,0),(1.+s*9.5,-.5,3.6),.34,wood2,None,14) for s in(-1,1)]
    bell(-2.4,-.1,3.9); crate(4.8,.6,3.86,3.2,1.8,1.2); [mitten(3.9+k*.6,.5+.2*(k%2),4.5,COL[k],1.25) for k in range(4)]; laptop2(-5.4,.7,3.87,lambda P:row_ui(P,[(0,1.6,2.4,.22,uik),(0,1.15,2.4,.22,uik),(0,.7,2.4,.22,uik)]),0,False,1.1); mug(.4,.1,3.87,teal); beanie(8.6,.4,3.87,redm,1.1)
    box(-13.2,4.6,.9,4.4,1.8,.26,wood,bev=.06); [box(-13.2+a,4.6,.4,.3,1.5,.8,wood2) for a in(-1.8,1.8)]; boot(-14.3,4.4,1.03,blu,1.15); boot(-13.2,4.4,1.03,blu,1.15); boot(-12.,4.4,1.03,amber,1.15); skis(13.6,4.6,.2,redm,7.6,0,True); rug(1.,-4.,17,3.2,redm,cream)
def w18():   # sled race night
    light((-2.6,-7.,8.),1500,2.,'#FFE2B8'); light((-2.6,6.,9.),900,1.5,'#FFD79A')
    f=lambda x,y: 0 if y<4 else ((y-4)/40)**1.1*13; tr=lambda x,y:max(math.exp(-((x-c)/1.9)**6) for c in(-7.5,-2.5,2.5))*(y>-1)
    snowland(lambda x,y:f(x,y)-.35*tr(x,y),lambda x,y:(.45*tr(x,y),'#9FB9D6'),n=(320,300)); treeline(f,(28,62),46,avoid=lambda x,y:-12<x<7.5); [spine(x,y,f(x,y),h,k) for k,(x,y,h) in enumerate(((-17.4,8,9.5),(-15,16,8.5),(13.6,14,9),(17.6,9,9.5)))]
    for X in(-10.6,5.4): [(rod((X,y,f(X,y)-.3),(X,y,f(X,y)+4.2),.13,wood2)) for y in(2,13,25,38)]; [strings((X,a,f(X,a)+4.1),(X,b,f(X,b)+4.1),.7,9,30,1) for a,b in((2,13),(13,25),(25,38))]
    [rod((x,-.2,-.2),(x,-.2,7.),.3,redm,None,16) for x in(-10.6,5.4)]; box(-2.6,-.2,6.9,16.8,.4,1.5,redm,bev=.08); box(-2.6,-.42,6.9,16.,.1,1.05,cream,bev=.04); [box(-10.2+k*.8,-.5,6.12,.4,.06,.28,rubber) for k in range(20)]; snowcap(-2.6,-.2,7.6,16.8,.7,.35); strings((-10.4,-.6,6.),(5.2,-.6,6.),.7,14,30)
    [ball(x,-.2,7.3,.36,warm) for x in(-10.6,5.4)]
    for k,(x,y,r) in enumerate(((-7.6,-3.4,.12),(-3.6,-4.2,-.1),(.6,-3.2,.15))): sled(x,y,.12,r,1.05,(None,T('sb','#A9713F',.8),None)[k])
    sled(8.,.8,.1,.25,1.,None,True); sled(-13.,.2,.1,-.2,1.,None,True)
    box(10.8,-2.2,2.3,4.,2.,.2,wood,bev=.05); [rod((10.8+a,-2.2+b,0),(10.8+a,-2.2+b,2.25),.12,wood2) for a in(-1.7,1.7) for b in(-.75,.75)]; lantern(12.1,-2.,2.4,.85,140); trophy(9.6,-2.,2.4,.75); mug(10.9,-2.6,2.4,redm); [drift(x,-.4,0,1.3) for x in(-10.6,5.4)]
    for i,(x,y) in enumerate(((-6.2,7),(2.5,24))): z=f(x,y); sled(x,y,z,0,.9); ball(x,y,z+1.3,.55,COL[i],None,(1,1.2,1.1)); beanie(x,y-.1,z+2.1,COL[(i+2)%6],.5); ball(x,y-.12,z+2.05,.32,T('skin','#C68F6A',.7))
