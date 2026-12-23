"""The hill beside every lesson: a picture that repeats down the page without a seam. Run:
/Applications/Blender.app/Contents/MacOS/Blender -b -P sides.py -- llm|permit|azure|py left|right day|night OUT.png [--px 1.5] [--samples 48]
It borrows the trees, cabin and robot from scenery.py, so the sides match the header picture.
How the repeat works: the camera has no perspective, and everything is copied one page-tile up and one down."""
import bpy, sys, math, ast, os
import numpy as np
from mathutils import Vector as V, Matrix as M
A=sys.argv[sys.argv.index('--')+1:]; arg=lambda k,d:type(d)(A[A.index(k)+1]) if k in A else d
KIND,SIDE,TIME,OUT=A[:4]; NIGHT=TIME=='night'; PX=arg('--px',1.5); SPP=arg('--samples',48)
W,H,U,EL=800,1500,13.,math.radians(38)          # tile in page pixels, pixels per unit, camera angle above the ground
XW,YP=W/U,H/U/math.sin(EL)                       # tile size on the ground
R=np.random.default_rng({'left':41,'right':77}[SIDE]+{'permit':9,'azure':23,'py':31}.get(KIND,0)); HALF=3.3 if KIND=='permit' else 0; F=1000; ntree=0; road=None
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
if KIND=='azure':        # one green with its flag and two or three bunkers on each tile
    GREEN=[(sgn*XW*.20,YP*(.20 if SIDE=='left' else -.12),9.)]; gx,gy,_=GREEN[0]
    BUNK=[(gx-sgn*11.5,gy+5,4.6,3.2,.4),(gx+sgn*9,gy-10,5.,3.2,-.3),(sgn*XW*.02,gy+YP*.47,5.4,3.6,.2)]
    def bun(x,y,bx,by,rx,ry,a): u,w=x-bx,y-by; p,q=u*math.cos(a)+w*math.sin(a),-u*math.sin(a)+w*math.cos(a); return np.hypot(p/rx,q/ry)*(1+.13*np.sin(np.arctan2(q,p)*3+bx))
def ground(x,y):
    z=per(x,y,26,3.)*1.5+per(x,y,9,8.)*.35+per(x,y,3,5.)*.06
    if HALF: a=np.abs(x-track(y)); return z*np.clip((a-HALF)/7,0,1)+.55*np.exp(-((a-HALF-1.1)/.6)**2)+.12*np.clip((a-HALF)/1.,0,1)
    if KIND=='azure':
        for e in(-1,0,1):
            for gx,gy,w in GREEN: d=np.hypot((x-gx)/w,(y-gy-e*YP)/w); z=z*(1-np.exp(-d**4))+.9*np.exp(-d**4)
            for bx,by,rx,ry,a in BUNK: d=bun(x,y-e*YP,bx,by,rx,ry,a); z=z-np.clip(1-d,0,1)**.6*.9+np.exp(-((d-1.12)/.14)**2)*.28
        return z
    k=np.abs(np.abs(x-track(y))-1.05); return z*np.clip(np.abs(x-track(y))/6,.25,1)-.42*np.exp(-(k/.38)**2)+.16*np.exp(-((k-.75)/.3)**2)
nx,ny=560,1500; xs=np.linspace(-XW*.62,XW*.62,nx); ys=np.linspace(-YP*1.05,YP*1.05,ny); X,Y=np.meshgrid(xs,ys); Z=ground(X,Y)
gz=lambda x,y:float(ground(np.array([x]),np.array([y]))[0])
me=bpy.data.meshes.new('land'); me.vertices.add(nx*ny); me.vertices.foreach_set('co',np.stack([X,Y,Z],-1).reshape(-1)); i=np.arange(nx*(ny-1)).reshape(ny-1,nx)[:,:-1].ravel(); q=np.stack([i,i+1,i+nx+1,i+nx],1).ravel()
me.loops.add(len(q)); me.loops.foreach_set('vertex_index',q); me.polygons.add(len(i)); me.polygons.foreach_set('loop_start',np.arange(0,len(q),4)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(i),bool)); me.materials.append(mat('land',lin('#E4EDF3'),.95,attr='Col' if KIND=='azure' else None)); obj(me)
if KIND=='azure':        # grass: rough, striped fairway, green, sand
    C=lambda h:np.array(lin(h)); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
    spot=(per(X,Y,2.2,4.)*.5+per(X,Y,7,2.))[...,None]; col=C('#4E7A3C')*(1+.16*spot)
    f=(1-ss(6.4,7.2,np.abs(X-track(Y))+per(X,Y,6,1.)*.5))[...,None]; st=(np.sin(2*math.pi*(Y/YP*14)+X*.35)>0)[...,None]; col=col*(1-f)+C('#6FA04A')*np.where(st,1.,.86)*f
    for e in(-1,0,1):
        for a,b,w in GREEN:
            d=np.hypot(X-a,Y-b-e*YP)*(1+.05*np.sin(np.arctan2(Y-b-e*YP,X-a)*3)); k=(1-ss(w*1.12,w*1.16,d))[...,None]; col=col*(1-k)+C('#5C9443')*k; k=(1-ss(w*.90,w*.93,d))[...,None]; col=col*(1-k)+C('#8CC765')*np.where((np.sin(X*2.1)>0)[...,None],1.,.92)*k
        for b in BUNK: k=(1-ss(.96,1.03,bun(X,Y-e*YP,*b)))[...,None]; col=col*(1-k)+C('#EBDDB6')*(1+.05*np.sin(Y*5))[...,None]*k
    at=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.concatenate([col.clip(0,1),np.ones((ny,nx,1))],-1).reshape(-1))
# ---------- things: each one is placed three times (this tile, the one above, the one below) ----------
def thrice(fn):
    st=R.bit_generator.state
    for k in(-1,0,1): R.bit_generator.state=st; fn(k*YP)
SN=KIND!='azure'; GREENS[:]=['#2B5F3A','#22523A','#3B7040'] if not SN else GREENS; TREES=[pine(k,15,12,SN,5) for k in range(5)]; taken=[]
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
if KIND=='azure':        # flag, balls, a golf bag, a cart, tee markers and a small clubhouse hut
    snowm=mat('roof',lin('#7E3F33'),.85); cabin.__globals__['snowm']=snowm      # no snow on the golf course: a tiled roof
    wh=mat('wh',lin('#F4F6F4'),.5); gold=mat('gold',lin('#F2B927'),.35); bagm=mat('bag',lin('#2A5F92'),.7); navy=mat('navy',lin('#23415F'),.7); tyre=mat('tyre',lin('#22282C'),.8); seat=mat('seat',lin('#D9C7A2'),.8); mark=mat('mark',lin('#2F6FB0'),.5); warm=mat('bulb',lin('#FFD98E'),.4,emit=10 if NIGHT else 1.1)
    gx,gy,gw=GREEN[0]; taken+=[(gx,gy,gw*.95)]+[(b[0],b[1],b[2]) for b in BUNK]
    def flag(dy):
        E=empty((gx,gy+dy,gz(gx,gy))); rod((0,0,-.2),(0,0,8.2),.11,wh,E,12); rod((0,0,.01),(0,0,.04),.5,dark,E,24); ball(0,0,8.35,.22,gold,E); v,f=[],[]
        for i in range(15):
            for j in range(6): a=i/14; v.append((.08+a*3.9,-math.sin(a*7+.4)*.34*a,8.1-.28*a*a-(1.2+1.2*(1-a))*(j/5)+.1*math.sin(a*6)))
        for i in range(14):
            for j in range(5): k=i*6+j; f.append((k,k+6,k+7,k+1))
        obj(mesh('flag',v,f,red,smooth=True),parent=E); ball(-2.6,-2.8,.38,.36,wh,E); ball(3.2,1.4,.38,.36,wh,E)
        if NIGHT: lamp((gx+1.,gy+dy-3.,gz(gx,gy)+7),420,.8,'#FFC765')
    thrice(flag)
    def golfbag(ox,y,rot,m):
        x,y=put(ox,y,2.2)
        def f(dy):
            E=empty((x,y+dy,gz(x,y)),rot,1.9); rod((0,0,.1),(.35,0,2.4),.46,m,E,18,.54); rod((.05,0,.55),(.1,0,.85),.51,dark,E,18); rod((.28,0,1.9),(.32,0,2.15),.57,dark,E,18); box(.0,-.46,1.1,.5,.3,.9,m,E,.08,3); rod((.2,.3,1.6),(-1.,.8,0),.05,steel,E,6); rod((.2,-.3,1.6),(-1.,-.8,0),.05,steel,E,6)
            for i in range(6): a=i*1.05; b=V((.35+math.cos(a)*.27,math.sin(a)*.27,2.3)); e_=b+V((.18+math.cos(a)*.14,math.sin(a)*.14,1.05+.12*(i%3))); rod(b,e_,.04,steel,E,6); box(e_.x+.12,e_.y,e_.z,.4,.14,.2,dark if i%2 else steel,E,.03)
        thrice(f)
    def cart(ox,y,rot):
        x,y=put(ox,y,4.)
        def f(dy):
            E=empty((x,y+dy,gz(x,y)+.05),rot,1.65); box(0,0,.75,2.,3.7,.5,wh,E,.16,4); box(0,1.45,1.15,1.9,.9,.6,wh,E,.2,4); box(0,1.93,1.05,.9,.06,.28,mark,E,.02); box(0,-.35,1.25,1.8,.95,.3,seat,E,.1,3); box(0,-.85,1.75,1.8,.2,.8,seat,E,.09,3); box(0,-1.5,1.15,1.8,.8,.35,navy,E,.06,3)
            for sx in(-1,1):
                [rod((sx*.72,wy,.42),(sx*1.06,wy,.42),.42,tyre,E,seg=20) for wy in(-1.25,1.3)]; [rod((sx*1.05,wy,.42),(sx*1.08,wy,.42),.2,steel,E,seg=14) for wy in(-1.25,1.3)]; rod((sx*.86,1.1,1.3),(sx*.8,.75,3.),.05,steel,E,8); rod((sx*.86,-1.05,1.3),(sx*.8,-1.05,3.),.05,steel,E,8); box(sx*.6,1.93,1.25,.3,.08,.2,warm,E,.03)
            box(0,-.15,3.06,2.05,2.6,.14,wh,E,.06,3); rod((.4,.55,1.5),(.4,.35,1.95),.05,dark,E,8); rod((.4,.33,1.93),(.4,.30,2.),.3,dark,E,18)
            rod((-.45,-1.5,1.2),(-.45,-1.65,2.6),.28,bagm,E,14); [rod((-.45+d,-1.6,2.5),(-.45+d*1.6,-1.7,3.),.035,steel,E,6) for d in(-.14,0,.14)]
            if NIGHT: lamp((x-math.sin(rot)*5,y+dy+math.cos(rot)*5,2.),150,.5,'#FFE2A0')
        thrice(f)
    def tee(ox,y):
        x,y=put(ox,y,2.6)
        def f(dy):
            z=gz(x,y); [ball(x+d,y+dy,z+.32,.38,mark) for d in(-1.5,1.5)]; rod((x,y+dy,z),(x,y+dy,z+.4),.05,wood,seg=8); ball(x,y+dy,z+.62,.3,wh); box(x+2.6,y+dy+.8,z+1.5,1.7,.14,1.1,wood2,None,.05,2); rod((x+2.6,y+dy+.85,z-.2),(x+2.6,y+dy+.85,z+1.2),.11,wood2); box(x+2.6,y+dy+.7,z+1.55,1.3,.05,.7,wh,None,.03,2); rod((x+2.35,y+dy+.66,z+1.3),(x+2.35,y+dy+.66,z+1.8),.035,dark); box(x+2.52,y+dy+.66,z+1.7,.32,.03,.2,red)
        thrice(f)
    s0=.0 if SIDE=='left' else .33
    cart(-.27,YP*(.40-s0*1.2),.5*sgn); golfbag(.02,YP*(-.02+s0*1.15),.3,bagm); golfbag(-.36,YP*(-.40+s0*.7),-.6,red); tee(-.22,YP*(-.18+s0*1.6 if s0 else -.20))
    cx,cy=put(.30,YP*(-.24 if SIDE=='left' else .30),8.5); thrice(lambda dy:cabin(V((cx,cy+dy,gz(cx,cy)-.2)),.25*sgn,1.05))
if KIND=='py':           # a ski slope: chairlift, cabin, snowmen, sleds, skis and lanterns
    c_=lambda n,h,r=.6:mat(n,lin(h),r); RD,BL,YL,TL,OR=c_('s_r','#C8412B'),c_('s_b','#2A6FA8'),c_('s_y','#F2B927'),c_('s_t','#2F8C86'),c_('s_o','#E0762A'); coal=c_('coal','#23282C',.8); warmg=mat('warmg',lin('#FFC765'),.4,emit=8 if NIGHT else 1.5)
    cx,cy=put(.27,YP*(.30 if SIDE=='left' else -.12),8.5); thrice(lambda dy:cabin(V((cx,cy+dy,gz(cx,cy)-.2)),.25*sgn,1.12))
    lx=sgn*XW*.045; ps=[(lx+sgn*math.sin(k*1.9)*.0,-YP/2+YP*(k+.5)/4) for k in range(4)]; taken+=[(x,y,2.2) for x,y in ps]
    def liftline(dy):        # towers, two cables and the chairs
        for k in range(4):
            x,y=ps[k]; x2,y2=ps[(k+1)%4]; y2+=YP if k==3 else 0; h=11.5; z,z2=gz(x,y)+h,gz(x2,y2 if k<3 else y2-YP)+h
            rod((x,y+dy,gz(x,y)-.4),(x,y+dy,z+.3),.34,steel,seg=14,r2=.24); box(x,y+dy,gz(x,y)+.2,1.5,1.5,.6,stone,None,.1,2); box(x,y+dy,z,5.,.34,.36,steel,None,.05,2); box(x,y+dy,z+.24,5.,.4,.16,snowm,None,.06,2)
            for s in(-1,1):
                for w_ in(-.5,.5): rod((x+s*2.2-.12,y+dy+w_,z+.1),(x+s*2.2+.12,y+dy+w_,z+.1),.3,dark,seg=14)
                pr=None
                for t in np.linspace(0,1,17):
                    c=V((x+s*2.2,y+dy+(y2-y)*t,z+(z2-z)*t+.42-4*t*(1-t)*1.3)); 
                    if pr is not None: rod(pr,c,.06,dark,seg=6)
                    pr=c
                for j,t in enumerate((.2,.5,.8)):
                    c=V((x+s*2.2,y+dy+(y2-y)*t,z+(z2-z)*t+.42-4*t*(1-t)*1.3)); m=(RD,BL,YL)[(j+k)%3]; b=c-V((0,0,3.6)); rod(c,b+V((0,0,1.2)),.07,steel,seg=8); rod(b+V((-1.1,0,1.2)),b+V((1.1,0,1.2)),.07,steel,seg=8)
                    for q in(-1.1,1.1): rod(b+V((q,0,1.2)),b+V((q,-.1,-.2)),.06,steel,seg=8)
                    box(b.x,b.y+.25,b.z+.55,2.1,.2,1.,m,None,.08,3); box(b.x,b.y-.35,b.z-.1,2.1,1.1,.22,m,None,.08,3); rod(b+V((-1.1,-.9,.35)),b+V((1.1,-.9,.35)),.06,steel,seg=8)
    thrice(liftline)
    def snowman(ox,y,s,m):
        x,y=put(ox,y,2.4*s)
        def f(dy):
            E=empty((x,y+dy,gz(x,y)-.15),R.uniform(-.3,.3),s); ball(0,0,1.35,1.6,snowm,E); ball(0,0,3.45,1.15,snowm,E); ball(0,0,5.,.82,snowm,E); rod((0,0,4.1),(0,0,4.45),.92,m,E,24); box(.55,-.95,3.6,.42,.16,1.3,m,E,.06,2)
            [ball(a,-.74,5.2,.1,coal,E) for a in(-.28,.28)]; rod((0,-.7,4.98),(0,-1.6,4.9),.15,OR,E,12,.02); [ball(0,-1.13,q,.1,coal,E) for q in(3.1,3.55)]; [ball(math.sin(a)*.42,-.76,4.78-math.cos(a)*.16,.055,coal,E) for a in(-.9,-.45,0,.45,.9)]
            rod((0,0,5.55),(0,0,5.72),.82,m,E,24); ball(0,0,5.75,.66,m,E); ball(0,0,6.5,.24,snowm,E)
            for q in(-1,1): e_=V((q*2.5,-.2,4.3)); rod((q*1.,0,3.6),e_,.08,wood2,E,8); rod(e_-V((q*.5,0,.2)),e_+V((q*.1,0,.45)),.05,wood2,E,6)
        thrice(f)
    def sled(ox,y,rot,m,s=1.35):
        x,y=put(ox,y,2.6)
        def f(dy):
            E=empty((x,y+dy,gz(x,y)+.05),rot,s)
            for a in(-.75,0,.75): box(a,0,.75,.62,3.6,.14,wood,E,.04,2)
            for q in(-1.2,1.2): box(0,q,.62,2.2,.3,.14,wood2,E,.03,2)
            for q in(-.95,.95): rod((q,-1.9,.1),(q,1.5,.1),.09,m,E,10); rod((q,1.5,.1),(q,2.3,.45),.09,m,E,10); rod((q,2.3,.45),(q,2.2,.95),.09,m,E,10); [rod((q,w_,.1),(q*.9,w_,.65),.07,m,E,8) for w_ in(-1.2,1.2)]
            rod((-.95,2.2,.95),(.95,2.2,.95),.09,m,E,10)
        thrice(f)
    def skirack(ox,y):
        x,y=put(ox,y,3.2)
        def f(dy):
            E=empty((x,y+dy,gz(x,y)),R.uniform(-.2,.2),1.15); [rod((a,0,-.3),(a,0,3.),.16,wood2,E,10) for a in(-2.5,2.5)]; box(0,0,2.9,5.6,.3,.3,wood,E,.05,2); box(0,0,3.12,5.6,.36,.16,snowm,E,.06,2); box(0,.1,1.,5.4,.2,.24,wood,E,.04,2)
            for k in range(5): m=(RD,YL,TL,BL,OR)[k]; a=-1.9+k*.95; [(box(a+d,-.35,2.6,.24,.1,5.2,m,E,.03,2),box(a+d,-.42,2.5,.26,.12,.5,coal,E,.03,2),box(a+d,-.41,4.1,.25,.11,.2,snowm,E,.02,1)) for d in(-.16,.16)]
        thrice(f)
    def lampost(ox,y):
        x,y=put(ox,y,1.6)
        def f(dy):
            z=gz(x,y); Y_=y+dy; rod((x,Y_,z-.3),(x,Y_,z+5.4),.18,wood2,seg=10); rod((x,Y_,z+5.2),(x+1.5,Y_,z+5.2),.12,wood2,seg=8); rod((x+1.3,Y_,z+5.2),(x+1.3,Y_,z+4.7),.04,dark,seg=6); box(x+1.3,Y_,z+4.05,.74,.74,1.05,warmg,None,.06,2)
            [rod((x+1.3+a*.4,Y_+b*.4,z+3.5),(x+1.3+a*.4,Y_+b*.4,z+4.6),.06,dark,seg=6) for a in(-1,1) for b in(-1,1)]; [box(x+1.3,Y_,q,1.,1.,.14,dark,None,.04,2) for q in(z+3.45,z+4.65)]; box(x,Y_,z+5.5,.6,.6,.24,snowm,None,.1,3); box(x+1.3,Y_,z+4.82,.95,.95,.2,snowm,None,.08,3)
            if NIGHT: lamp((x+1.3,Y_-1.6,z+3.6),300,.5,'#FFC765')
        thrice(f)
    def flags(y0,m1,m2):     # small gate poles beside the ski track
        for k in range(4):
            y=y0+k*YP*.06; x=float(track(y))+(3.2 if k%2 else -3.2); taken.append((x,y,.8)); m=(m1,m2)[k%2]
            thrice(lambda dy:(rod((x,y+dy,gz(x,y)-.2),(x,y+dy,gz(x,y)+3.),.09,m,seg=8),box(x+.55,y+dy,gz(x,y)+2.55,1.05,.08,.75,m,None,.03,1)))
    if SIDE=='left': snowman(-.42,-YP*.08,1.25,RD); sled(-.36,YP*.17,.6,RD); skirack(-.27,YP*.43); sled(-.22,YP*.05,-.5,BL); lampost(-.40,YP*.32); lampost(-.38,-YP*.30); flags(-YP*.46,OR,BL)
    else: skirack(.27,YP*.22); snowman(-.30,YP*.34,1.15,BL); sled(-.36,-YP*.02,-.6,YL); snowman(.33,YP*.44,1.,TL); lampost(-.40,YP*.12); lampost(-.38,-YP*.40); sled(.24,-YP*.38,.5,TL); flags(-YP*.32,RD,TL)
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
    if KIND=='azure': thrice(lambda dy:ball(x,y+dy,gz(x,y),s*.8,stone,None,(1.3,1,.7))); continue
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
