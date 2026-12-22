"""The hill beside every lesson: a picture that repeats down the page without a seam. Run:
/Applications/Blender.app/Contents/MacOS/Blender -b -P sides.py -- llm left|right day|night OUT.png [--px 1.5] [--samples 48]
It borrows the trees, cabin and robot from scenery.py, so the sides match the header picture.
How the repeat works: the camera has no perspective, and everything is copied one page-tile up and one down."""
import bpy, sys, math, ast, os
import numpy as np
from mathutils import Vector as V, Matrix as M
A=sys.argv[sys.argv.index('--')+1:]; arg=lambda k,d:type(d)(A[A.index(k)+1]) if k in A else d
KIND,SIDE,TIME,OUT=A[:4]; NIGHT=TIME=='night'; PX=arg('--px',1.5); SPP=arg('--samples',48)
W,H,U,EL=800,1500,13.,math.radians(38)          # tile in page pixels, pixels per unit, camera angle above the ground
XW,YP=W/U,H/U/math.sin(EL)                       # tile size on the ground
R=np.random.default_rng({'left':41,'right':77}[SIDE]); F=1000; ntree=0; road=None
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
n=0
for _ in range(5200):                                  # trees: thick on the outside, thin near the lesson
    o=R.uniform(-.5,.5); x,y=sgn*o*XW,R.uniform(-YP/2,YP/2); big=R.random()<.62; h=R.uniform(8.5,13) if big else R.uniform(3.2,6)
    if R.random()>(.05+.95*max(0,min(1,(o+.08)/.34))**1.3): continue
    if abs(x-track(y))<h*.30+1.6 or not free(x,y,h*.17+.25) : continue
    if any(sgn*(a-x)<6 and 0<(b-y)%YP<h*.95+c and abs(a-x)<c+h*.2 for a,b,c in taken[:5]): continue   # do not stand in front of the cabin or a robot
    taken.append((x,y,h*.17)); tree(x,y,h); n+=1
    if n>150: break
for _ in range(46):                                    # small snowy rocks
    x,y=R.uniform(-.5,.5)*XW,R.uniform(-YP/2,YP/2); s=R.uniform(.25,.8)
    if abs(x-track(y))<2.4 or not free(x,y,s): continue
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
