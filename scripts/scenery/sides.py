"""The hill beside every lesson: a picture that repeats down the page without a seam. Run:
/Applications/Blender.app/Contents/MacOS/Blender -b -P sides.py -- llm|permit left|right day|night OUT.png [--px 1.5] [--samples 48]
It borrows the trees, cabin and robot from scenery.py, so the sides match the header picture.
How the repeat works: the camera has no perspective, and everything is copied one page-tile up and one down."""
import bpy, sys, math, ast, os
import numpy as np
from mathutils import Vector as V, Matrix as M
A=sys.argv[sys.argv.index('--')+1:]; arg=lambda k,d:type(d)(A[A.index(k)+1]) if k in A else d
KIND,SIDE,TIME,OUT=A[:4]; NIGHT=TIME=='night'; PX=arg('--px',1.5); SPP=arg('--samples',48)
W,H,U,EL=800,1500,13.,math.radians(38)          # tile in page pixels, pixels per unit, camera angle above the ground
XW,YP=W/U,H/U/math.sin(EL)                       # tile size on the ground
R=np.random.default_rng({'left':41,'right':77}[SIDE]+(9 if KIND=='permit' else 0)); HALF=3.3 if KIND=='permit' else 0; F=1000; ntree=0; road=None
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
# ---------- borrow the parts ----------
src=ast.parse(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scenery.py')).read())
want={'lin','mat','mesh','obj','pine','box','rod','ball','empty','lamp','cabin','noise','fbm'}
def names(n): return {t.id for a in ast.walk(n) if isinstance(a,ast.Assign) for t in a.targets if isinstance(t,ast.Name)}
for n in src.body:
    if (isinstance(n,ast.FunctionDef) and n.name in want) or (isinstance(n,ast.Assign) and names(n)&{'P','G','MATS','GREENS','HAZE','steel','dark','wood','wood2','snowm','glow','red','stone'}):
        exec(compile(ast.Module([n],[]),'scenery','exec'))
bot=[n for n in src.body if isinstance(n,ast.If) and "'llm'" in ast.dump(n.test) and 'rb' in ast.dump(n)][0].body
bot=[n for n in bot if not names(n)&{'q'} and not (isinstance(n,ast.Assign) and names(n)&{'m'} and 'Translation' in ast.dump(n)) and not (isinstance(n,ast.Expr) and ast.dump(n).startswith("Expr(value=Call(func=Name(id='"+"") and n.value.func.id in('lamp','cabin','front','forest'))]
bot=[n for n in bot if not (isinstance(n,ast.Assign) and names(n)=={'E'})]
CODE=compile(ast.Module(bot,[]),'robot','exec')
# ---------- the ground: every bump repeats after one tile ----------
def per(x,y,k,s): a=2*math.pi*y/YP; return noise(x/k+s,np.cos(a)*YP/k/6.3+s*.7)+noise(x/k-s,np.sin(a)*YP/k/6.3+9)
sgn=-1 if SIDE=='left' else 1                    # which way is "outside": x*sgn grows away from the lesson
track=lambda y,o=0:sgn*(-XW*.20+np.sin(2*math.pi*y/YP+o)*6.5+np.sin(4*math.pi*y/YP+1+o)*2.2)
def ground(x,y):
    z=per(x,y,26,3.)*1.5+per(x,y,9,8.)*.35+per(x,y,3,5.)*.06
    if HALF: a=np.abs(x-track(y)); return z*np.clip((a-HALF)/7,0,1)+.55*np.exp(-((a-HALF-1.1)/.6)**2)+.12*np.clip((a-HALF)/1.,0,1)
    k=np.abs(np.abs(x-track(y))-1.05); return z*np.clip(np.abs(x-track(y))/6,.25,1)-.42*np.exp(-(k/.38)**2)+.16*np.exp(-((k-.75)/.3)**2)
nx,ny=560,1500; xs=np.linspace(-XW*.62,XW*.62,nx); ys=np.linspace(-YP*1.05,YP*1.05,ny); X,Y=np.meshgrid(xs,ys); Z=ground(X,Y)
gz=lambda x,y:float(ground(np.array([x]),np.array([y]))[0])
me=bpy.data.meshes.new('land'); me.vertices.add(nx*ny); me.vertices.foreach_set('co',np.stack([X,Y,Z],-1).reshape(-1)); i=np.arange(nx*(ny-1)).reshape(ny-1,nx)[:,:-1].ravel(); q=np.stack([i,i+1,i+nx+1,i+nx],1).ravel()
me.loops.add(len(q)); me.loops.foreach_set('vertex_index',q); me.polygons.add(len(i)); me.polygons.foreach_set('loop_start',np.arange(0,len(q),4)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(i),bool)); me.materials.append(mat('land',lin('#E4EDF3'),.95)); obj(me)
# ---------- things: each one is placed three times (this tile, the one above, the one below) ----------
def thrice(fn):
    st=R.bit_generator.state
    for k in(-1,0,1): R.bit_generator.state=st; fn(k*YP)
SN=True; TREES=[pine(k,15,12,True,5) for k in range(5)]; taken=[]
def free(x,y,r): return all(math.hypot(x-a,min(abs(y-b),YP-abs(y-b)))>r+c for a,b,c in taken)
def tree(x,y,h):
    def f(dy): obj(TREES[R.integers(5)],(x,y+dy,gz(x,y)-.1),R.uniform(0,6.28),(h*R.uniform(.9,1.2),)*2+(h,))
    thrice(f)
def put(ox,y,r): x=sgn*ox*XW; taken.append((x,y,r)); return x,y
def robot(ox,y,rot,s):
    x,y=put(ox,y,4.6*s)
    def f(dy):
        g=dict(globals()); g['E']=empty((x,y+dy,gz(x,y)),rot,s); g['q']=None; exec(CODE,g); lamp((x+math.sin(rot)*4*s,y+dy-math.cos(rot)*4*s,gz(x,y)+6*s),260*s*s,.6,'#FFC765')
    thrice(f)
if KIND=='llm':
    cx,cy=put(.20,YP*.30,8.5); thrice(lambda dy:cabin(V((cx,cy+dy,gz(cx,cy)-.2)),.25*sgn,1.12))
    robot(-.31,-YP*.36,.25*sgn,.62); robot(-.05,YP*.03,-.35*sgn,.55); robot(-.30,YP*.40,.1*sgn,.6); robot(.30,-YP*.18,-.3*sgn,.5)
    # poles with a line of warm bulbs
    ps=[(sgn*XW*.055*(1+.4*math.sin(k*2.1)),-YP/2+YP*(k+.5)/5) for k in range(5)]
    bulb=mat('bulb',lin('#FFC765'),.4,emit=9 if NIGHT else 1.6)
    for x,y in ps: taken.append((x,y,1.6))
    def poles(dy):
        for k in range(5):
            (x,y),(x2,y2)=ps[k],ps[(k+1)%5]; y2+=YP if k==4 else 0; a=V((x,y+dy,gz(x,y)+7.6)); b=V((x2,y2+dy,gz(x2,y2)+7.6))
            rod((x,y+dy,gz(x,y)-.3),a,.17,wood2,seg=10,r2=.13); box(x,y+dy,a.z+.08,.5,.5,.18,snowm,bev=.07); box(x,y+dy,a.z-.5,1.5,.16,.16,wood2); pr=a
            for t in np.linspace(.04,1,26):
                c=a.lerp(b,float(t))-V((0,0,4*t*(1-t)*2.3)); rod(pr,c,.035,dark,seg=5); pr=c
            for t in np.linspace(.08,.92,9): c=a.lerp(b,float(t))-V((0,0,4*t*(1-t)*2.3+.2)); ball(c.x,c.y,c.z,.2,bulb)
            if NIGHT: lamp((x,y+dy-1,a.z-1.2),70,.5,'#FFC765')
    poles(-YP); poles(0); poles(YP)
    # crates and spare gears
    def gear(x,y,z,r,rot,tilt):
        n=12; v=[]; pr=[]
        for t in range(n*4): a=t*2*math.pi/(n*4); pr.append((math.cos(a)*(r if t%4 in(0,1) else r*.8),math.sin(a)*(r if t%4 in(0,1) else r*.8)))
        k=len(pr); inn=[(math.cos(t*2*math.pi/k)*r*.35,math.sin(t*2*math.pi/k)*r*.35) for t in range(k)]
        for h in(-.18*r,.18*r): v+=[(a,b,h) for a,b in pr]+[(a,b,h) for a,b in inn]
        f=[]
        for t in range(k):
            u=(t+1)%k; f+=[(t,u,u+2*k,t+2*k),(t+k,t+3*k,u+3*k,u+k),(t+2*k,u+2*k,u+3*k,t+3*k),(t,t+k,u+k,u)]
        o=obj(mesh('gear',v,f,steel),(x,y,z)); o.rotation_euler=(tilt,0,rot)
    for ox,oy in((-.16,-.27),(.10,.47),(-.38,.17)):
        x,y=put(ox,oy*YP,2.6)
        def f(dy):
            z=gz(x,y); a=R.uniform(-.4,.4); box(x,y+dy,z+.8,2.,2.,1.7,wood,None,.06,2,a); box(x,y+dy,z+1.72,2.05,2.05,.22,snowm,None,.1,3,a)
            for e in(-.72,.72): box(x,y+dy,z+.8+e,2.1,2.1,.16,wood2,None,.02,2,a)
            box(x+2.0,y+dy+.5,z+.55,1.4,1.4,1.2,wood,None,.05,2,a+.5); box(x+2.0,y+dy+.5,z+1.2,1.45,1.45,.18,snowm,None,.08,3,a+.5); gear(x-1.9,y+dy-.5,z+.95,1.15,.5,1.25)
        thrice(f)
if KIND=='permit':     # a two-lane winter road with cars, warning signs, lamps and a cabin
    asph=mat('asph',lin('#59636C'),.9); yel=mat('yel',lin('#F2B52C'),.6); wht=mat('wht',lin('#EDF2F5'),.6); blk=mat('blk',lin('#20262B'),.6); metal=mat('metal',lin('#9AA7B0'),.4,metal=.7)
    ys2=np.linspace(-YP*1.05,YP*1.05,1200); tx=lambda y:float(track(y))
    def nrm(y): t=(tx(y+.05)-tx(y-.05))/.1; n=math.hypot(t,1); return (1/n,-t/n)      # points to the right of the road
    def strip(o0,o1,m,dz,on=lambda y:True):
        v=[]; f=[]
        for y in ys2:
            a,b=nrm(y); v+=[(tx(y)+a*o0,y+b*o0,dz),(tx(y)+a*o1,y+b*o1,dz)]
        for k in range(len(ys2)-1):
            if on(ys2[k]): f.append((2*k,2*k+1,2*k+3,2*k+2))
        obj(mesh('strip',v,f,m))
    strip(-HALF,HALF,asph,.05); strip(-HALF+.3,-HALF+.48,wht,.09); strip(HALF-.48,HALF-.3,wht,.09); strip(-.1,.1,yel,.09,lambda y:(y%YP)/(YP/28)%1<.55)
    def car(y,lane,c):       # lane +1: driving up the page, -1: driving down
        a,b=nrm(y); x=tx(y)+a*lane*1.6; yy=y+b*lane*1.6; rot=math.atan2(-(tx(y+.05)-tx(y-.05))/.1,1)+(0 if lane>0 else math.pi); taken.append((x,yy,3.))
        cm=mat('car'+c,lin(c),.35); gl=mat('cgl',lin('#22323E'),.15); hl=mat('chl',lin('#FFF3CF'),.3,emit=7 if NIGHT else 1.2); tl=mat('ctl',lin('#E5402F'),.4,emit=3 if NIGHT else .5)
        def f(dy):
            E=empty((x,yy+dy,.05),rot,1.12); box(0,0,.72,2.,4.5,.72,cm,E,.2,4); box(0,-.25,1.3,1.72,2.5,.75,gl,E,.22,4); box(0,-.3,1.7,1.6,1.9,.14,cm,E,.06,3); box(0,-.35,1.82,1.45,1.6,.12,snowm,E,.05,3)
            for sx in(-1,1):
                for wy in(-1.4,1.4): rod((sx*.72,wy,.38),(sx*1.04,wy,.38),.4,blk,E,seg=18); rod((sx*1.03,wy,.38),(sx*1.06,wy,.38),.2,metal,E,seg=12)
                box(sx*.7,2.24,.8,.42,.12,.24,hl,E,.04); box(sx*.7,-2.24,.85,.42,.12,.22,tl,E,.04); box(sx*1.1,.75,1.2,.22,.16,.18,cm,E,.04)
            box(0,2.27,.48,1.7,.12,.2,blk,E,.03); box(0,-2.27,.5,1.8,.12,.2,blk,E,.03)
            if NIGHT: lamp((x-math.sin(rot)*5,yy+dy+math.cos(rot)*5,1.6),120,.5,'#FFE2A0')
        thrice(f)
    car(-YP*.33,1,'#C8452F'); car(YP*.02,-1,'#2F7FB5'); car(YP*.36,1,'#E0A52A')
    def sign(y,o,kind):      # stands beside the road and faces the reader
        a,b=nrm(y); x=tx(y)+a*o; yy=y+b*o; taken.append((x,yy,2.4)); z=gz(x,yy)
        def f(dy):
            Y0=yy+dy; rod((x,Y0,z-.4),(x,Y0,z+5.),.11,metal,seg=10); c=(x,Y0-.16,z+5.1)
            def plate(n,r,m,dd,a0=0.,sc=1.): v=[(c[0]+r*math.cos(a0+2*math.pi*k/n),c[1]-dd,c[2]+sc*r*math.sin(a0+2*math.pi*k/n)) for k in range(n)]+[(c[0]+r*math.cos(a0+2*math.pi*k/n),c[1]-dd+.08,c[2]+sc*r*math.sin(a0+2*math.pi*k/n)) for k in range(n)]; obj(mesh('pl',v,[tuple(range(n))]+[(k,(k+1)%n,(k+1)%n+n,k+n) for k in range(n)],m))
            if kind=='curve':
                plate(4,1.75,blk,0,0); plate(4,1.6,yel,.05,0); pts=[(.35,-.8),(.35,-.1),(-.05,.25),(-.35,.5)]; [rod((c[0]+p[0],c[1]-.12,c[2]+p[1]),(c[0]+q[0],c[1]-.12,c[2]+q[1]),.13,blk) for p,q in zip(pts,pts[1:])]; [rod((c[0]-.42,c[1]-.12,c[2]+.6),(c[0]-.42+d[0],c[1]-.12,c[2]+.6+d[1]),.12,blk) for d in((.45,.02),(.02,-.45))]
            if kind=='stop': plate(8,1.5,wht,0,math.pi/8); plate(8,1.36,red,.05,math.pi/8); tc=bpy.data.curves.new('t','FONT'); tc.body='STOP'; tc.size=.98; tc.align_x='CENTER'; tc.align_y='CENTER'; tc.offset=.022; to=bpy.data.objects.new('t',tc); S.collection.objects.link(to); to.location=(c[0],c[1]-.1,c[2]); to.rotation_euler=(math.pi/2,0,0); tc.materials.append(wht)
            if kind=='yield': plate(3,1.75,red,0,-math.pi/2); plate(3,1.05,wht,.05,-math.pi/2)
            if kind=='cross':
                plate(4,1.75,blk,0,0); plate(4,1.6,yel,.05,0); ball(c[0],c[1]-.12,c[2]+.62,.17,blk); [rod((c[0]+p[0],c[1]-.12,c[2]+p[1]),(c[0]+q[0],c[1]-.12,c[2]+q[1]),.1,blk) for p,q in(((0,.4),(0,-.1)),((0,-.1),(-.32,-.7)),((0,-.1),(.32,-.7)),((-.38,.02),(0,.3)),((0,.3),(.38,.05)))]
            box(x,Y0-.05,z+(6.85 if kind in('curve','cross') else 6.5),.7,.35,.16,snowm,None,.06,3)
        thrice(f)
    def street(y,o):
        a,b=nrm(y); x=tx(y)+a*o; yy=y+b*o; taken.append((x,yy,1.4)); z=gz(x,yy); d=-1 if o>0 else 1; bulb=mat('bulb',lin('#FFD98E'),.4,emit=12 if NIGHT else 1.2)
        def f(dy):
            rod((x,yy+dy,z-.3),(x,yy+dy,z+8.6),.16,dark,seg=10,r2=.11); rod((x,yy+dy,z+8.5),(x+d*2.4,yy+dy,z+8.9),.1,dark); box(x+d*2.6,yy+dy,z+8.85,1.5,.6,.24,dark,None,.08,3); box(x+d*2.6,yy+dy,z+8.7,1.2,.42,.1,bulb); box(x+d*2.6,yy+dy,z+9.02,1.4,.55,.14,snowm,None,.06,3)
            if NIGHT: lamp((x+d*2.6,yy+dy-.2,z+7.9),420,.6,'#FFC765')
        thrice(f)
    sg=('curve','stop') if SIDE=='left' else ('cross','yield')
    sign(-YP*.16,5.6,sg[0]); sign(YP*.22,-5.6*1.,sg[1]); street(-YP*.42,-5.4); street(YP*.10,5.4); street(YP*.46,-5.4)
    cx,cy=put(.27,YP*.05 if SIDE=='left' else -YP*.30,8.5); thrice(lambda dy:cabin(V((cx,cy+dy,gz(cx,cy)-.2)),-.25*sgn,1.12))
n=0
for _ in range(5200):                                  # trees: thick on the outside, thin near the lesson
    o=R.uniform(-.5,.5); x,y=sgn*o*XW,R.uniform(-YP/2,YP/2); big=R.random()<.62; h=R.uniform(8.5,13) if big else R.uniform(3.2,6)
    if R.random()>(.05+.95*max(0,min(1,(o+.08)/.34))**1.3): continue
    if abs(x-track(y))<h*.30+1.6+(HALF*1.25 if HALF else 0) or not free(x,y,h*.17+.25) : continue
    if any(sgn*(a-x)<6 and 0<(b-y)%YP<h*.95+c and abs(a-x)<c+h*.2 for a,b,c in taken[:5]): continue   # do not stand in front of the cabin or a robot
    taken.append((x,y,h*.17)); tree(x,y,h); n+=1
    if n>150: break
for _ in range(46):                                    # small snowy rocks
    x,y=R.uniform(-.5,.5)*XW,R.uniform(-YP/2,YP/2); s=R.uniform(.25,.8)
    if abs(x-track(y))<2.4+HALF or not free(x,y,s): continue
    thrice(lambda dy:(ball(x,y+dy,gz(x,y),s,stone,None,(1.3,1,.7)),ball(x,y+dy,gz(x,y)+s*.28,s*.93,snowm,None,(1.25,1,.55))))
print('trees',n,flush=True)
for m in bpy.data.materials:                           # no distance haze here: it would show the seam
    for nd in(m.node_tree.nodes if m.node_tree else []):
        if nd.type=='MAP_RANGE': nd.inputs['To Max'].default_value=0
# ---------- light, camera, render ----------
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(*(lin('#33566E') if NIGHT else lin('#A9CBE4')),1); bg.inputs[1].default_value=.40 if NIGHT else .74
sl=bpy.data.lights.new('sun','SUN'); sl.energy=.62 if NIGHT else 2.5; sl.color=lin('#A9CBEA') if NIGHT else lin('#FFF1DC'); sl.angle=.02; so=bpy.data.objects.new('sun',sl); S.collection.objects.link(so); so.rotation_euler=(V((.80,.42,-.62))).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; c.type='ORTHO'; c.ortho_scale=max(W,H)/U; c.clip_end=2000; d=300; co.location=(0,-d*math.cos(EL),d*math.sin(EL)); co.rotation_euler=(math.pi/2-EL,0,0)
S.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(x,'use',x.type=='METAL') for x in pr.devices]; S.cycles.device='GPU'
S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.render.resolution_x=int(W*PX); S.render.resolution_y=int(H*PX); S.view_settings.view_transform='Standard'
S.render.image_settings.file_format='PNG'; S.render.filepath=OUT; bpy.ops.render.render(write_still=True); print('DONE',KIND,SIDE,TIME,flush=True)
