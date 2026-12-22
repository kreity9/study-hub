"""Study Hub scenery, rendered in Blender. Run:
/Applications/Blender.app/Contents/MacOS/Blender -b -P scenery.py -- KIND day|night OUT.png [--px 2] [--samples 48]
KIND = py llm permit azure map phone. Picture units match the site's own drawing units (band = 1200 x 330)."""
import bpy, sys, math, time
import numpy as np
from mathutils import Vector as V, Matrix as M
T0=time.time(); A=sys.argv[sys.argv.index('--')+1:]
arg=lambda k,d:type(d)(A[A.index(k)+1]) if k in A else d
KIND,TIME,OUT=A[:3]; NIGHT=TIME=='night'; PX=arg('--px',2.0); SPP=arg('--samples',48)
W,H,F,VH,HC={'py':(1200,330,1000,238,4.2),'llm':(1200,330,1000,238,4.2),'permit':(1200,330,1000,226,5.5),'azure':(1200,330,1000,212,7.),'map':(2400,560,1500,452,6.),'phone':(700,640,1500,532,6.)}[KIND]
CU=W/2; R=np.random.default_rng({'py':5,'llm':8,'permit':3,'azure':12,'map':21,'phone':21}[KIND])
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return tuple(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c)
HAZE=lin('#2C4C60' if NIGHT else '#CFE2EC')
# ---------- noise ----------
P=np.random.default_rng(99).permutation(256); P=np.r_[P,P]; G=np.stack([np.cos(np.arange(256)*2.399),np.sin(np.arange(256)*2.399)],1)
def noise(x,y):
    xi,yi=np.floor(x).astype(int),np.floor(y).astype(int); fx,fy=x-xi,y-yi; xi&=255; yi&=255; s=lambda t:t*t*t*(t*(t*6-15)+10)
    def g(i,j,a,b): k=G[P[P[(xi+i)&255]+((yi+j)&255)]]; return k[...,0]*a+k[...,1]*b
    u,v=s(fx),s(fy); return ((g(0,0,fx,fy)*(1-u)+g(1,0,fx-1,fy)*u)*(1-v)+(g(0,1,fx,fy-1)*(1-u)+g(1,1,fx-1,fy-1)*u)*v)*1.5
def fbm(x,y,o=5): return sum(noise(x*2**i+i*17.3,y*2**i-i*9.1)*.5**i for i in range(o))
def ridged(x,y,o=8,gain=.52):
    a,w,s,t=1.,1.,0.,0.
    for i in range(o):
        n=(1-np.abs(noise(x*2.03**i+i*31.7,y*2.03**i+i*13.1))*1.35).clip(0)**2*w; s=s+n*a; t+=a; w=(n*1.7).clip(0,1); a*=gain
    return s/t
# ---------- land: a grid that follows the camera, so detail is even across the picture ----------
nu,nv=int(W*1.55),1050; us=np.linspace(-40,W+40,nu); dn,dfar={'map':(62,2600),'phone':(62,2600)}.get(KIND,(34,2200)); ds=dn*(dfar/dn)**(np.linspace(0,1,nv)**1.0)
if KIND in('map','phone'): nv=1250; ds=np.exp(np.interp(np.arange(nv),[0,330,1010,nv-1],np.log([62,430,1150,2600])))   # more detail on the big mountain, so the trail edges are clean
UU,DD=np.meshgrid(us,ds); X=(UU-CU)/F*DD; Y=DD.copy()
Z=fbm(X/60+3,Y/60)*1.3*np.clip(DD/140,.25,3)+fbm(X/14,Y/14,3)*.12
def peak(u,vtop,d,wpx,seed,rough=1.,steep=1.05,depth=.8):
    global Z
    cx=(u-CU)/F*d; hh=(VH-vtop)/F*d+HC; r=wpx/F*d/2
    a=np.arctan2(Y-d,X-cx); wob=1+.22*noise(np.cos(a)*2.2+seed,np.sin(a)*2.2+seed*.7)
    q=np.hypot(X-cx,(Y-d)/depth)/r/wob; e=(1-q).clip(0)
    wx=X/r*1.5+seed+fbm(X/r*2+seed,Y/r*2,3)*.32; wy=Y/r*1.5-seed+fbm(X/r*2-seed,Y/r*2+9,3)*.32
    n=ridged(wx,wy,7,.47); n2=ridged(wx*2.7+5,wy*2.7-3,6,.5); body=.62*e**1.12+.38*e**2.6
    m=body*(1+.0*rough)+rough*(.34*(n-.45)+.10*(n2-.45))*np.sqrt(e)*(1-e**3)*np.minimum(1,e*5)
    top=np.maximum(m,0); k=np.max((top*(q<1))[np.abs(vv0(top*hh)-vtop)>-1]) if 0 else np.max(top); m=top/k*hh
    Z=np.where(q<1,np.maximum(Z,Z*.35+m),Z)
def rangeline(d,vtop,seed,wl=.35,amp=.6):
    global Z
    hh=(VH-vtop)/F*d; prof=np.exp(-((Y-d)/(d*.16))**2); n=ridged(X/(wl*d)+seed,Y/(wl*d)+seed,7); Z=np.maximum(Z,prof*hh*(1-amp+amp*n*1.5))
PATHS=[]
def smooth(pts):
    out=[]
    for i in range(len(pts)-1):
        a=np.array(pts[max(i-1,0)]);b=np.array(pts[i]);c=np.array(pts[i+1]);e=np.array(pts[min(i+2,len(pts)-1)]); p1=b+(c-a)/6;p2=c-(e-b)/6
        for t in np.linspace(0,1,40,endpoint=False): out.append((1-t)**3*b+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*c)
    return np.array(out+[pts[-1]],float)
road=None
if KIND=='py':
    rangeline(2000,150,4); rangeline(1300,182,9,.3); peak(885,20,640,900,7.3); peak(1170,84,800,620,2.1); peak(640,146,900,460,5.7); peak(800,186,300,720,3.3,.35); PATHS+=[(smooth([(845,196),(815,206),(838,216),(800,228),(820,240)]),13.),(smooth([(770,192),(742,206),(760,220),(716,236)]),11.),(np.array([(690+150*t,240-52*t) for t in np.linspace(0,1,40)]),6.)]
if KIND=='llm':
    rangeline(2000,140,14); rangeline(1300,176,3,.3); peak(1130,44,700,560,4.4); peak(720,112,900,520,8.8)
if KIND=='permit':
    rangeline(2000,138,24); rangeline(1300,170,6,.3); peak(1040,30,760,680,3.9); peak(700,92,900,470,6.1)
if KIND=='azure':
    rangeline(2000,124,34); rangeline(1300,160,2,.3); peak(1080,26,900,640,9.3); peak(740,84,1000,480,1.7)
if KIND=='map':
    rangeline(2300,300,4,.3); peak(1090,56,760,1240,7.3,.62,.92); peak(1640,150,1100,820,2.1); peak(2120,210,1200,760,4.1); peak(520,190,1150,860,5.7); peak(60,250,1250,600,8.7)
if KIND=='phone':
    rangeline(2300,380,4,.3); peak(350,56,760,1000,7.3,.62,.92); peak(700,240,1200,560,2.1); peak(20,280,1200,560,5.7)
if KIND=='permit':
    zz=Z.copy(); rx=lambda y:.283*y+np.where(y>150,-(y-150)**2*.00042,0)+np.sin(y/70)*4-2.
    rz=lambda y:np.clip((y-120)/900,0,1)**1.4*62+.0
    k=np.abs(X-rx(Y)); w=1/(1+np.exp((k-9)/1.6)); w=np.where(Y<620,w,0); Z=zz*(1-w)+rz(Y)*w; bank=np.exp(-((k-7.6)/1.3)**2)*(.85+.35*noise(X/2.5,Y/2.5)); Z+=np.where(Y<620,bank,0); road=(rx,rz)
gz=lambda u,d:float(Z[min(np.searchsorted(ds,d),nv-1),int(np.clip(np.searchsorted(us,u),0,nu-1))])
vv=VH-F*(Z-HC)/DD
def place(u,v):   # first bit of land seen at this spot of the picture
    j=int(np.clip(np.searchsorted(us,u),0,nu-1)); i=int(np.argmax(vv[:,j]<=v)); return V((X[i,j],Y[i,j],Z[i,j]))
# ---------- front page: one ski trail and one lift per course ----------
# KEEP IN STEP with LANE and laneX() in src/ui.js: the site puts flags, skiers and lift cabins on top of these.
LANE={'map':dict(cx=1090,s=1.,v0=150,v1=486,lift=430),'phone':dict(cx=350,s=.56,v0=186,v1=566,lift=500)}.get(KIND)
TRAIL_A=(-.64,-.20,.24,.68); LIFT_A=(-.87,-.42,.02,.46); trail=[]
def lane_x(i,v):
    t=(v-LANE['v0'])/(LANE['v1']-LANE['v0']); return LANE['cx']+(TRAIL_A[i]+.07*np.sin(t*8.2+i*1.9))*(v-56)*LANE['s']
def lane_w(v): return (3.6+8.4*((v-LANE['v0'])/(LANE['v1']-LANE['v0'])).clip(0,1))*(1 if KIND=='map' else .8)
def blur(a,n,ax):
    c=np.cumsum(np.concatenate([np.repeat(np.take(a,[0],ax),n+1,ax),a,np.repeat(np.take(a,[-1],ax),n,ax)],ax),ax,dtype=float); m=a.shape[ax]
    return (np.take(c,range(2*n+1,2*n+1+m),ax)-np.take(c,range(0,m),ax))/(2*n+1)
if LANE:
    KT=np.full(vv.shape,9.); TT=(vv-LANE['v0'])/(LANE['v1']-LANE['v0'])
    for i in range(4):
        x=lane_x(i,vv); sl_=(lane_x(i,vv+1)-lane_x(i,vv-1))/2; q=np.abs(UU-x)/np.sqrt(1+sl_**2)/lane_w(vv); q=q+np.clip(-TT*40,0,9)+np.clip((TT-1)*12,0,9); KT=np.minimum(KT,q)
    on=1-((KT-.8)/.35).clip(0,1); on=on*on*(3-2*on); Zs=blur(blur(blur(Z,15,1),22,0),15,1); far=((DD-190)/160).clip(0,1); on=on*far
    Z=Z*(1-on)+(Zs-1.0*np.clip(DD/700,.12,1))*on+np.exp(-((KT-1.2)/.16)**2)*.9*np.clip(DD/700,.12,1)*far
if KIND=='azure':   # shape the golf hole
    def ell(u,d,ru,rd,rot=0): x0=(u-CU)/F*d; a,b=(X-x0)*math.cos(rot)+(Y-d)*math.sin(rot),-(X-x0)*math.sin(rot)+(Y-d)*math.cos(rot); return np.hypot(a/ru,b/rd)
    WOB=1+.12*noise(X/6,Y/6)
    g=ell(905,96,17,15)*WOB; sm=1/(1+np.exp((g-1.25)*9)); Z=Z*(1-sm)+sm*(1.3+.25*noise(X/18,Y/18))
    b1=ell(700,84,7.5,4.2,.3)*WOB; b2=ell(1085,90,5.5,4,-.4)*WOB; b3=ell(985,122,6,3,.1)*WOB
    for b in(b1,b2,b3): Z-=(1-b).clip(0)**.6*1.1; Z+=np.exp(-((b-1.12)/.14)**2)*.35
    pond=ell(560,118,17,9,.15)*WOB; Z=np.where(pond<1.25,Z*(pond/1.25).clip(.3,1)-(1.25-pond)*1.1,Z)
    vv=VH-F*(Z-HC)/DD
# ---------- colour of the land ----------
p=np.stack([X,Y,Z],-1); n=np.cross(np.gradient(p,axis=1),np.gradient(p,axis=0)); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9; slope=np.abs(n[...,2])
def ss(a,b,x): t=((x-a)/(b-a)).clip(0,1); return t*t*(3-2*t)
rn=fbm(X/9,Z/5+Y/9,4); rk={'phone':(.30,.47),'map':(.44,.60)}.get(KIND,(.50,.66)); rock=1-ss(*rk,slope+rn*.16); rock*=ss(110,200,DD)
C=lambda h:np.array(lin(h)); snow=C('#F2F6F9'); r1,r2=C('#5D6C76'),C('#39464F'); strat=(.5+.5*np.sin(Z*.55+rn*5))[...,None]
rock=rock*(ss(1.1,2.1,KT) if LANE else 1); col=snow*(1-.05*(fbm(X/20,Y/20,3).clip(-1,1)[...,None]+1)); col=col*(1-rock[...,None])+(r1*(1-strat)+r2*strat)*rock[...,None]
if KIND=='azure':
    line=130+fbm(X/120,Y/120,3)*60; gr=(1-ss(line*.35,line*.8,Z))*(1-ss(620,900,DD)); rough=C('#4E7A3C')*(1+.5*fbm(X/7,Y/7,4))[...,None].clip(.5,1.6)*.9
    fair=1-ss(.9,1.05,np.abs(X-(.16*Y+np.sin(Y/45)*9+2))/(17+Y*.03)*WOB); fair*=1-ss(240,300,DD); st=(np.sin((X*.9+Y*.35)*.55)>0)[...,None]; gc=rough*(1-fair[...,None])+(C('#6FA04A')*np.where(st,1.,.84))*fair[...,None]
    fr=(1-ss(1.18,1.26,g))[...,None]; gc=gc*(1-fr)+C('#5C9443')*fr; gg=(1-ss(.98,1.02,g))[...,None]; st2=(np.sin(X*1.3)>0)[...,None]; gc=gc*(1-gg)+C('#8CC765')*np.where(st2,1.,.91)*gg
    for b in(b1,b2,b3): k=(1-ss(.96,1.02,b))[...,None]; gc=gc*(1-k)+C('#EBDDB6')*k
    k=(ss(.95,1.05,pond)*(1-ss(1.12,1.25,pond)))[...,None]; gc=gc*(1-k)+C('#B7A67C')*k
    col=col*(1-gr[...,None])+gc*gr[...,None]
if KIND=='permit':
    k=np.abs(X-road[0](Y)); w=((1-ss(5.6,6.4,k+.5*noise(X/2,Y/3)))*(Y<620))[...,None]; col=col*(1-w)+C('#B9C4CB')*w
if LANE:   # groomed snow: clean white, fine stripes from the snow machine, a soft blue edge
    k=on[...,None]; stripe=(.5+.5*np.sin(KT*13))[...,None]; edge=(np.exp(-((KT-1.28)/.24)**2)*far)[...,None]; col=col*(1-.09*far*(DD<1000))[...,None]
    col=col*(1-edge*.6)+C('#7F9FB3')*edge*.6; col=col*(1-k)+(C('#FFFFFF')*(1-.13*stripe)+C('#BFD6E4')*.10*stripe)*k
# ---------- materials ----------
MATS={}
def mat(name,color=(.8,.8,.8),rough=.8,emit=0,metal=0,attr=None,mixn=None):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); b=N.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=(*color,1); b.inputs['Emission Strength'].default_value=emit
    if attr: a=N.new('ShaderNodeVertexColor'); a.layer_name=attr; L.new(a.outputs[0],b.inputs['Base Color'])
    if mixn:   # speckle between two colours
        c2,sc=mixn; tc=N.new('ShaderNodeTexCoord'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=sc; nz.inputs['Detail'].default_value=4; L.new(tc.outputs['Object'],nz.inputs['Vector']); rp=N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.38; rp.color_ramp.elements[1].position=.62; rp.color_ramp.elements[0].color=(*color,1); rp.color_ramp.elements[1].color=(*c2,1); L.new(nz.outputs['Fac'] if 'Fac' in nz.outputs else nz.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],b.inputs['Base Color'])
    cd=N.new('ShaderNodeCameraData'); mr=N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=90; mr.inputs['From Max'].default_value={'map':2700,'phone':2700}.get(KIND,1900); mr.inputs['To Max'].default_value=.86; mr.interpolation_type='SMOOTHSTEP' if 0 else 'LINEAR'
    pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=.85; e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*HAZE,1); mx=N.new('ShaderNodeMixShader')
    L.new(cd.outputs['View Distance'],mr.inputs[0]); L.new(mr.outputs[0],pw.inputs[0]); L.new(pw.outputs[0],mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); MATS[name]=m; return m
def mesh(name,verts,faces,mats,midx=None,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts],[],faces)
    for m in (mats if isinstance(mats,list) else [mats]): me.materials.append(m)
    if midx is not None: me.polygons.foreach_set('material_index',midx)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.update(); return me
def obj(me,loc=(0,0,0),rot=0,sc=1,parent=None):
    o=bpy.data.objects.new(me.name,me); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(0,0,rot); o.scale=(sc,)*3 if not hasattr(sc,'__len__') else sc
    if parent: o.parent=parent
    return o
land=bpy.data.meshes.new('land'); land.vertices.add(nu*nv); land.vertices.foreach_set('co',p.reshape(-1)); i=np.arange(nu*(nv-1)).reshape(nv-1,nu)[:,:-1].ravel(); q=np.stack([i,i+1,i+nu+1,i+nu],1).ravel()
land.loops.add(len(q)); land.loops.foreach_set('vertex_index',q); land.polygons.add(len(i)); land.polygons.foreach_set('loop_start',np.arange(0,len(q),4)); land.update(calc_edges=True); land.polygons.foreach_set('use_smooth',np.ones(len(i),bool))
if LANE:   # trails also give off a little light of their own, so they stay readable on the shady side
    k=(on*.72)[...,None]; tint=C('#4F7186') if NIGHT else C('#F1F7FB'); gl=tint*(1-.10*stripe)*k; col=col*(1-k*.8)
    ce=land.color_attributes.new('e','FLOAT_COLOR','POINT'); ce.data.foreach_set('color',np.concatenate([gl.clip(0,1),np.ones((nv,nu,1))],-1).ravel().astype('f'))
ca=land.color_attributes.new('c','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.concatenate([col.clip(0,1),np.ones((nv,nu,1))],-1).ravel().astype('f')); lm_=mat('land',rough=.92,attr='c'); land.materials.append(lm_)
if LANE: t_=lm_.node_tree; b_=next(n for n in t_.nodes if n.type=='BSDF_PRINCIPLED'); a_=t_.nodes.new('ShaderNodeVertexColor'); a_.layer_name='e'; t_.links.new(a_.outputs[0],b_.inputs['Emission Color']); b_.inputs['Emission Strength'].default_value=1.
obj(land)
# ---------- pines ----------
GREENS=['#234F3B','#1C4436','#2E5A3E'] if KIND!='azure' else ['#2B5F3A','#22523A','#3B7040']
def pine(seed,tiers,per,snowy,detail):
    r=np.random.default_rng(seed); v,f,mi=[],[],[]
    def add(vs,fs,m): b=len(v); v.extend(vs); f.extend([tuple(b+k for k in q) for q in fs]); mi.extend([m]*len(fs))
    k=7; add([(math.cos(a)*rr,math.sin(a)*rr,z) for z,rr in((-.03,.022),(.5,.014),(.97,.002)) for a in np.arange(k)*2*math.pi/k],[(a,(a+1)%k,(a+1)%k+k,a+k) for a in range(k)]+[(a+k,(a+1)%k+k,(a+1)%k+2*k,a+2*k) for a in range(k)],0)
    lean=r.normal(0,.012,2)
    for t in range(tiers):
        h=t/(tiers-1); z=.11+.85*h**.92; L=(.235*(1-h)**.82+.018)*r.uniform(.88,1.1); n=max(5,int(per*(1-h*.45)))
        for b in range(n):
            a=(b+r.uniform(-.3,.3))*2*math.pi/n+t*1.1; l=L*r.uniform(.72,1.14); droop=l*r.uniform(.34,.62)*(1-.35*h); ca_,sa=math.cos(a),math.sin(a); steps=detail; w=l*r.uniform(.30,.42); vs,fs=[],[]
            for i in range(steps+1):
                q=i/steps; o=l*q; zz=z-droop*q**1.25+l*.10*q**4; ww=w*math.sin(math.pi*min(1,.18+q*.82))**.8*(1 if i%2 else .55) if i<steps else 0
                for s in(-1,0,1): x_,y_=o+(.10*l if s and i%2 else 0),s*ww; vs.append((x_*ca_-y_*sa+lean[0]*z,x_*sa+y_*ca_+lean[1]*z,zz-(abs(s)*ww*.38)))
            for i in range(steps):
                c=i*3; fs+=[(c,c+3,c+4,c+1),(c+1,c+4,c+5,c+2)]
            add(vs,fs,1+(t+b)%2)
            if snowy and r.random()<.80:
                q0,q1=r.uniform(.05,.3),r.uniform(.72,1.0); vs2,fs2=[],[]
                for i in range(4):
                    q=q0+(q1-q0)*i/3; o=l*q; zz=z-droop*q**1.25+l*.10*q**4+.0045; ww=w*.62*math.sin(math.pi*min(1,.15+i/3*.8))
                    for s in(-1,0,1): vs2.append((o*ca_-s*ww*sa+lean[0]*z,o*sa+s*ww*ca_+lean[1]*z,zz+(.008+.02*l if s==0 else -ww*.3)))
                for i in range(3): c=i*3; fs2+=[(c,c+3,c+4,c+1),(c+1,c+4,c+5,c+2)]
                add(vs2,fs2,3)
    return mesh('pine',v,f,[mat('bark',lin('#4A3A30')),mat('g0',lin(GREENS[0])),mat('g1',lin(GREENS[seed%2+1])),mat('treesnow',lin('#F4F8FB'))],mi,False)
SN=KIND!='azure'; HI=[pine(k,17,13,SN,6) for k in range(5)]; MID=[pine(20+k,11,8,SN,3) for k in range(5)]; LO=[pine(40+k,7,6,SN,2) for k in range(4)]
ntree=0
def tree(x,y,z,h,lod=None):
    global ntree
    px=h/y*F*PX; L=HI if px>170 else MID if px>45 else LO; o=obj(L[R.integers(len(L))],(x,y,z-.1),R.uniform(0,6.28),(h*R.uniform(.85,1.2),)*2+(h,)); ntree+=1
def front(u0,u1,d0,d1,n,h0,h1):   # trees we place by hand near the camera
    for k in range(n):
        d=R.uniform(d0,d1); u=u0+(u1-u0)*(k+R.random())/n; tree((u-CU)/F*d,d,gz(u,d),R.uniform(h0,h1))
if LANE:
    vs=np.linspace(LANE['v0'],LANE['v1'],70)
    for i in range(4): PATHS.append((np.stack([lane_x(i,vs),vs],1),15. if KIND=='map' else 11.))
    for a in LIFT_A: y=np.linspace(140,LANE['lift'],50); PATHS.append((np.stack([LANE['cx']+a*(y-56)*LANE['s'],y],1),6.))
def forest(n,dmin,dmax,line,h0,h1,dens=.0,avoid=None):
    i=R.integers(0,nv,n*6); j=R.integers(0,nu,n*6); d,z,sl,u,v=DD[i,j],Z[i,j],slope[i,j],UU[i,j],vv[i,j]; ok=(d>dmin)&(d<dmax)&(sl>.66)
    lm=line*(1+.35*fbm(X[i,j]/70,Y[i,j]/70,3)); ok&=(z<lm)&(R.random(len(i))>(z/lm).clip(0,1)**3)&(fbm(X[i,j]/48+7,Y[i,j]/48,3)>dens-.25*(z/line))
    vis=np.minimum.accumulate(vv,axis=0)[i,j]>=v-7; ok&=vis
    for path,w in PATHS:
        for up in((0,3.,6.) if LANE else (0,)): ok&=np.min(np.hypot(u[:,None]-path[None,::(1 if LANE else 4),0],(v-up*F/d)[:,None]-path[None,::(1 if LANE else 4),1]),1)>w*(1-up*.06)*(.75+.5*R.random(len(i)))
    if avoid is not None: ok&=~avoid(X[i,j],Y[i,j],u,v)
    for a in np.where(ok)[0][:n]: tree(X[i[a],j[a]],Y[i[a],j[a]],z[a],R.uniform(h0,h1)*(1-.35*z[a]/line))
# ---------- things ----------
def box(x,y,z,sx,sy,sz,m,parent=None,bev=.0,seg=2,rot=0):
    me=mesh('box',[(a*sx/2,b*sy/2,c*sz/2) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m); o=obj(me,(x,y,z),rot,1,parent)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; me.polygons.foreach_set('use_smooth',[seg>2]*6)
    return o
def rod(a,b,r,m,parent=None,seg=10,r2=None):
    a,b=V(a),V(b); q=(b-a).to_track_quat('Z','Y').to_matrix(); L=(b-a).length; c=[(math.cos(t),math.sin(t)) for t in np.arange(seg)*2*math.pi/seg]; r2=r if r2 is None else r2
    me=mesh('rod',[a+q@V((x*r,y*r,0)) for x,y in c]+[a+q@V((x*r2,y*r2,L)) for x,y in c],[(i,(i+1)%seg,(i+1)%seg+seg,i+seg) for i in range(seg)]+[tuple(range(seg))[::-1],tuple(range(seg,2*seg))],m); me.polygons.foreach_set('use_smooth',[True]*seg+[False]*2); return obj(me,parent=parent)
def ball(x,y,z,r,m,parent=None,sc=(1,1,1)):
    v,f=[],[]; a,b=24,14
    for i in range(b+1):
        for j in range(a): t,q=math.pi*i/b,2*math.pi*j/a; v.append((math.sin(t)*math.cos(q)*r*sc[0],math.sin(t)*math.sin(q)*r*sc[1],math.cos(t)*r*sc[2]))
    for i in range(b):
        for j in range(a): f.append((i*a+j,(i+1)*a+j,(i+1)*a+(j+1)%a,i*a+(j+1)%a))
    return obj(mesh('ball',v,f,m,smooth=True),(x,y,z),parent=parent)
def empty(loc,rot=0,sc=1): o=bpy.data.objects.new('e',None); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(0,0,rot); o.scale=(sc,)*3; return o
steel=mat('steel',lin('#4F626D'),.45,metal=.4); dark=mat('dark',lin('#24323A'),.6); wood=mat('wood',lin('#8A5A38'),.8,mixn=(lin('#6B4329'),9.)); wood2=mat('wood2',lin('#5C3B27'),.8); snowm=mat('snow',lin('#F4F8FB'),.9); glow=mat('glow',lin('#FFC765'),.5,emit=5. if NIGHT else .9); red=mat('red',lin('#C8412B'),.6); stone=mat('stone',lin('#8D979C'),.9,mixn=(lin('#616C72'),3.))
def lamp(loc,e,r=.4,c='#FFB95C'):
    if NIGHT: l=bpy.data.lights.new('l','POINT'); l.energy=e; l.color=lin(c); l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); o.location=loc; S.collection.objects.link(o)
def cabin(loc,rot,s,storeys=1):
    E=empty(loc,rot,s); w,d,h=8.,6.,2.6*storeys+.4; rh=2.9
    for i in range(int(h/.3)): 
        z=.3+i*.3
        for y in(-d/2,d/2): rod((-w/2-.25,y,z),(w/2+.25,y,z),.165,wood,E,8)
        for x in(-w/2,w/2): rod((x,-d/2-.25,z-.12),(x,d/2+.25,z-.12),.165,wood,E,8)
    box(0,0,.05,w+.5,d+.5,.5,stone,E); box(0,0,h/2,w-.1,d-.1,h,wood2,E)
    for x in(-w/2,w/2): obj(mesh('gable',[(x,-d/2,h),(x,d/2,h),(x,0,h+rh-.3)],[(0,1,2)],wood2),parent=E)
    for s_ in(-1,1):
        v=[(-w/2-.8,s_*(d/2+.9),h-.75),(w/2+.8,s_*(d/2+.9),h-.75),(w/2+.8,0,h+rh),(-w/2-.8,0,h+rh)]
        for off,th,m in((0,.16,wood2),(.17,.42,snowm)):
            q=[(a*(.985 if off else 1),b,c+off) for a,b,c in v]; me=mesh('roof',q+[(a,b,c+th) for a,b,c in q],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m); o=obj(me,parent=E)
            if off: bb=o.modifiers.new('b','BEVEL'); bb.width=.17; bb.segments=4; me.polygons.foreach_set('use_smooth',[True]*6)
    for st in range(storeys):
        for x in((-2.5,2.5) if st==0 else (-2.6,0,2.6)):
            z=1.75+st*2.6; box(x,-d/2-.15,z,1.5,.16,1.2,snowm if 0 else wood2,E); box(x,-d/2-.24,z,1.26,.06,.98,glow,E); box(x,-d/2-.28,z,.08,.06,.98,wood2,E); box(x,-d/2-.28,z,1.26,.06,.08,wood2,E); box(x,-d/2-.32,z-.62,1.6,.3,.1,snowm,E,.04)
    box(0,-d/2-.18,1.25,1.1,.14,2.0,red,E); ball(.38,-d/2-.28,1.2,.06,dark,E); box(0,-d/2-1.2,.18,3.2,2.0,.16,wood,E)
    for x in(-1.5,1.5): rod((x,-d/2-2.1,.2),(x,-d/2-2.1,1.1),.06,wood2,E); rod((x,-d/2-2.1,1.05),(x,-d/2-.2,1.05),.05,wood2,E)
    box(w/2-1.6,.9,h+rh-.2,1.0,1.0,2.6,stone,E); box(w/2-1.6,.9,h+rh+1.18,1.2,1.2,.22,snowm,E,.08)
    for i in range(4):
        for j in range(5-i): rod((-w/2-1.5+j*.34+i*.17,-d/2+.2,.3+i*.3),(-w/2-1.5+j*.34+i*.17,-d/2+1.5,.3+i*.3),.155,wood,E,8)
    m=M.Translation(loc)@M.Rotation(rot,4,'Z')@M.Scale(s,4); lamp(m@V((-2.4,-d/2-2.,1.9)),160*s*s,.3); lamp(m@V((2.4,-d/2-2.,1.9)),160*s*s,.3); return E
def skier(loc,face,s,c,lean=.25):
    E=empty(loc,face,s); mm=mat('jk'+c,lin(c),.7); rod((0,0,.75),(lean,0,1.35),.17,mm,E,10,.2); ball(lean*1.35,0,1.6,.15,mat('skin',lin('#C68F6A')),E); ball(lean*1.35,0,1.67,.155,dark,E,(1,1,.8))
    for y in(-.14,.14): rod((0,y,.8),(.18,y,.42),.09,dark,E); rod((.18,y,.42),(-.02,y,.06),.075,dark,E); box(.1,y,.03,1.8,.1,.035,red,E); rod((lean*.8,y*1.6,1.25),(lean+.35,y*2.6,.95),.06,mm,E); rod((lean+.35,y*2.6,1.),(-.35,y*3,.1),.018,steel,E,6)
def tower(loc,ang,h,s=1.,arm=1.):
    E=empty(loc,ang,s); rod((0,0,-1),(0,0,h),.26,steel,E,12,.18); box(0,0,h,.3,3.6*arm,.26,steel,E); box(0,0,.2,1.1,1.1,.7,stone,E,.05); box(0,0,h+.16,.3,3.4*arm,.1,snowm,E,.04)
    for y in((-1.6,1.6) if arm==1 else (0,)):
        box(0,y,h+.24,1.9,.12,.18,dark,E)
        for x in(-.75,-.25,.25,.75): ball(x,y,h+.36,.13,steel,E,(1,.5,1))
    for i in range(int(h/.6)): rod((.27,-.16,.8+i*.6),(.27,.16,.8+i*.6),.02,dark,E,5)
def lift(pts,h,nch,s=1.,one=False):   # pts: tower feet, bottom to top
    tops=[]
    for i,q in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]); a=math.atan2(d.y,d.x); tower(q,a,h,s,.45 if one else 1.); tops.append((q+V((0,0,(h+.45)*s)),a))
    jk=['#C8412B','#F2B927','#2A6FA8','#E7EEF2','#2C7440']; c=0
    for side in((0,) if one else (-1.6,1.6)):
        P_=[t+V((-math.sin(a)*side*s,math.cos(a)*side*s,0)) for t,a in tops]; out=P_
        for i in range(len(P_)-1):
            L=(P_[i+1]-P_[i]).length; f=lambda t:P_[i].lerp(P_[i+1],t)-V((0,0,4*t*(1-t)*L*.022)); pr=f(0); ang=math.atan2((P_[i+1]-P_[i]).y,(P_[i+1]-P_[i]).x)
            for t in np.linspace(.125,1,8): cu=f(float(t)); ro=rod(pr,cu,.045*s*max(1,cu.y/160)*(.75 if one else 1),dark,seg=6); ro.visible_shadow=not one; pr=cu
            for t in (np.arange(nch)+.5)/nch:
                q=f(float(t)); E=empty(q,ang,s*1.15); rod((0,0,0),(0,0,-1.5),.04,dark,E,6); rod((0,-.85,-1.5),(0,.85,-1.5),.045,dark,E,6)
                for y in(-.85,.85): rod((0,y,-1.5),(-.18,y,-2.5),.04,dark,E,6); rod((-.18,y,-2.5),(.42,y,-2.5),.04,dark,E,6)
                box(.1,0,-2.52,.55,1.7,.09,red,E,.03); box(-.22,0,-2.15,.08,1.7,.6,red,E,.03)
                if side<0:
                    for y in(-.42,.42):
                        if R.random()<.75: m=mat('jk'+jk[c%5],lin(jk[c%5]),.7); c+=1; rod((-.02,y,-2.45),(.02,y,-1.85),.17,m,E,8,.2); ball(.04,y,-1.62,.15,dark,E); rod((0,y,-2.42),(.5,y,-2.42),.1,dark,E,8); rod((.5,y,-2.42),(.52,y,-2.95),.08,dark,E,8); box(.6,y,-3.02,1.4,.1,.04,steel,E)
    return out
def smoke(loc,s):
    m=mat('smoke',lin('#C9D6DD' if not NIGHT else '#7C95A5'),1); 
    return
def at(u,d,dz=0): return V(((u-CU)/F*d,d,gz(u,d)+dz))
if KIND=='py':
    lift([at(662,92)]+[place(u,v) for u,v in((694,233),(724,223),(758,211),(792,200),(826,191))],9,2); cabin(at(615,92,-.2),.35,.62)
    skier(at(905,72),2.6,1.25,'#F2B927'); skier(at(948,95),.4,1.25,'#C8412B'); skier(at(560,120),2.9,1.3,'#2A6FA8')
    front(-20,175,58,120,17,8,13); front(1010,1215,56,120,18,7.5,13); front(-30,110,46,56,4,8,10); front(1120,1230,44,54,4,8,11); front(180,560,230,420,46,8,12); front(960,1200,130,260,30,8,12); front(690,960,300,420,34,8,12); forest(4200,170,900,60,7.5,11,-.16)
if KIND=='llm':
    q=at(905,66); E=empty(q,-.10,1.0); sb=mat('rb',lin('#6D8594'),.42,metal=.25); sd=mat('rd',lin('#4C6270'),.5,metal=.3); face=mat('face',lin('#1C2A33'),.25)
    eye=mat('eye',lin('#FFC452'),.4,emit=4. if NIGHT else 1.1)
    box(0,0,2.1,4.7,3.0,3.4,sb,E,.45,5); box(0,-1.53,2.2,2.9,.12,1.9,sd,E,.1,3); box(0,0,.35,3.6,2.6,.9,dark,E,.2,3); rod((0,0,3.7),(0,0,4.3),.75,dark,E,20)
    for i in range(4): rod((0,0,3.78+i*.13),(0,0,3.83+i*.13),.86,sd,E,20)
    for i,cn in enumerate(('#E4573D','#F2B927','#59B36B')): m=mat('led%d'%i,lin(cn),.3,emit=3 if NIGHT else .6); ball(-.95+i*.55,-1.62,2.75,.16,m,E,(1,.5,1))
    for i in range(5): box(.2,-1.61,1.55+i*.17,1.9,.05,.07,dark,E)
    box(-1.05,-1.63,1.75,.5,.08,.5,mat('plate',lin('#DDE6EB'),.6),E,.04)
    box(0,0,6.3,7.4,4.2,4.2,sb,E,.7,6); box(0,-2.02,6.3,6.2,.3,3.0,sd,E,.35,5); box(0,-2.14,6.3,5.7,.22,2.55,face,E,.35,5)
    for x in(-1.45,1.45): 
        rod((x,-2.24,6.65),(x,-2.32,6.65),.80,sd,E,32); ball(x,-2.3,6.65,.68,eye,E,(1,.32,1)); ball(x+.2,-2.53,6.88,.15,mat('hi',(1,1,1),.2,emit=1.5),E,(1,.4,1))
    for i in range(7): box(-1.2+i*.4,-2.3,5.45,.3,.08,.3 if i%2 else .42,eye,E,.04)
    for s_ in(-1,1):
        rod((s_*3.7,0,6.3),(s_*4.25,0,6.3),1.05,sd,E,28); rod((s_*4.25,0,6.3),(s_*4.5,0,6.3),.75,dark,E,28); rod((s_*4.5,0,6.3),(s_*4.62,0,6.3),.35,red,E,20)
        sh=(s_*2.5,-.1,3.1); el_=(s_*3.7,-.5,2.1); ha=(s_*3.5,-1.5,1.2) if s_<0 else (s_*4.6,-1.,3.5)
        ball(*sh,.6,sd,E); 
        for a,b in((sh,el_),(el_,ha)): rod(a,b,.3,sb,E,16); [rod(V(a).lerp(V(b),t),V(a).lerp(V(b),t+.05),.36,dark,E,16) for t in(.25,.45,.65)]
        ball(*el_,.4,sd,E); ball(*ha,.46,dark,E); [rod(ha,(ha[0]+dx,ha[1]-.35,ha[2]+(.75 if s_>0 else -.6)),.13,sd,E,10) for dx in(-.32,0,.32)]
        for z in(4.75,7.85): ball(s_*3.0,-2.16,z,.1,dark,E); ball(s_*2.6,-2.16,z,.0001,dark,E)
        for z in(1.0,3.35): ball(s_*2.0,-1.5,z,.09,dark,E)
    rod((0,0,8.3),(0,0,8.7),.55,dark,E,20,.35); rod((0,0,8.6),(0,0,9.9),.1,steel,E); ball(0,0,10.1,.32,mat('tip',lin('#E4573D'),.4,emit=6 if NIGHT else 1),E)
    b=box(0,.1,8.42,6.6,3.5,.5,snowm,E,.24,5); ball(-1.9,.1,8.5,1.1,snowm,E,(1.4,1.2,.35)); ball(1.7,.3,8.5,1.2,snowm,E,(1.3,1.1,.42)); ball(0,-.2,.05,3.4,snowm,E,(1.25,.95,.17))
    m=M.Translation(q); lamp(m@V((0,-6,6.5)),420,1.,'#FFC765'); lamp(m@V((0,-1,11.5)),60,.3,'#FF7050')
    cabin(at(1108,104,-.2),-.3,1.15); cabin(at(690,170,-.2),.3,1.1)
    front(-20,180,58,120,17,8,13); front(1165,1230,60,84,6,9,13); front(1000,1210,125,230,26,8,13); front(-30,120,46,56,4,8,10); front(600,850,150,300,26,8,12); front(190,560,240,420,44,8,12); forest(2400,240,950,46,7.5,11,-.05)
if KIND=='permit':
    rx,rz=road; ys=np.r_[np.arange(30,200,1.),np.arange(200,640,3.)]; asph=mat('asph',lin('#4C565D'),.9,mixn=(lin('#404A51'),.6)); yl=mat('yl',lin('#F2B927'),.7,emit=.25 if NIGHT else 0); wh=mat('wh',lin('#EEF3F5'),.7,emit=.12 if NIGHT else 0)
    def strip(x0,x1,dz,m,y0=30,y1=640):
        y=ys[(ys>=y0)&(ys<=y1)]; v=[(rx(a)+b,a,rz(a)+dz) for a in y for b in(x0,x1)]; obj(mesh('strip',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(y)-1)],m))
    strip(-5,5,.12,asph); strip(-4.6,-4.42,.15,wh); strip(4.42,4.6,.15,wh)
    for y in np.arange(34,420,9.): 
        yy=np.linspace(y,y+4.6,6); obj(mesh('dash',[(rx(a)+b,a,rz(a)+.16) for a in yy for b in(-.16,.16)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(5)],yl))
    for y in np.arange(56,330,7.): p_=V((rx(y)-6.6,y,rz(y))); rod(p_,p_+V((0,0,1.55)),.1,wood2,seg=8); box(p_.x,p_.y,p_.z+1.6,.3,.3,.14,snowm,bev=.05)
    yy=np.arange(56,330,3.5)
    for dz in(.85,1.15,1.35): 
        for a,b in zip(yy[:-1],yy[1:]): rod((rx(a)-6.45,a,rz(a)+dz),(rx(b)-6.45,b,rz(b)+dz),.09 if dz!=1.15 else .05,steel,seg=6)
    for y in(62,84,112,150,200): p_=V((rx(y)+7.2,y,rz(y))); rod(p_,p_+V((0,0,3.2)),.07,red,seg=8); rod(p_+V((0,0,2.2)),p_+V((0,0,2.7)),.075,wh,seg=8)
    q=V(((1040-CU)/F*52,52,gz(1040,52))); E=empty(q,.05); rod((0,0,-.5),(0,0,8.6),.13,steel,E,12); c=6.5; k=2.55
    dia=lambda r,y,m,t=.08:obj(mesh('d',[(0,y,c-r),(r,y,c),(0,y,c+r),(-r,y,c),(0,y+t,c-r),(r,y+t,c),(0,y+t,c+r),(-r,y+t,c)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m),parent=E)
    dia(k,-.2,yl,.12); dia(k*.94,-.23,dark,.03); dia(k*.885,-.26,yl,.03)
    ar=[(-.62,-1.15),(-.18,-1.15),(-.18,-.1),(-.02,.12),(.3,.12),(.3,-.28),(1.15,.38),(.3,1.02),(.3,.6),(-.12,.6),(-.62,.08)]; obj(mesh('arrow',[(a-.05,-.31,c+b+.05) for a,b in ar],[tuple(range(len(ar)))],dark),parent=E)
    for z in(-1.95,1.95): ball(0,-.33,c+z,.09,steel,E)
    for s_ in(-1,1): o=box(s_*k*.5,-.12,c+k*.5+.13,k*1.36,.32,.2,snowm,E,.09,3); o.rotation_euler=(0,s_*math.pi/4,0)
    rod((0,-.05,8.4),(0,-.05,8.75),.2,snowm,E); ball(0,0,0,1.3,snowm,E,(1.3,1,.35)); lamp(q+V((-3,-7,5)),260,1.,'#FFE3B0')
    y=92; E=empty((rx(y)+2.4,y,rz(y)+.14),-math.atan((rx(y+3)-rx(y))/3)); cr=mat('car',lin('#B23A2A'),.35,metal=.2); gl=mat('gls',lin('#22333D'),.15)
    box(0,0,.85,2.0,4.5,.75,cr,E,.2,4); box(0,-.15,1.5,1.72,2.5,.75,gl,E,.24,4); box(0,-.1,1.88,1.6,2.0,.12,cr,E,.05); box(0,-.1,1.98,1.5,1.9,.16,snowm,E,.07); box(0,-2.27,.62,1.9,.12,.24,dark,E)
    for s_ in(-1,1):
        box(s_*.76,-2.27,1.0,.36,.08,.22,mat('tail',lin('#FF3B25'),.4,emit=6 if NIGHT else 1.2),E,.03)
        for w_ in(-1.4,1.4): rod((s_*.82,w_,.38),(s_*1.04,w_,.38),.38,dark,E,18); rod((s_*1.03,w_,.38),(s_*1.06,w_,.38),.2,steel,E,12)
    box(0,-2.3,.95,.6,.04,.18,wh,E); lamp((rx(y+10)+2.4,y+10,rz(y+10)+1.2),300,.5,'#FFE9C4')
    av=lambda x,y,u,v:np.abs(x-rx(y))<11; front(-20,180,60,125,17,8,13); front(-30,110,50,60,4,8,10); front(1130,1230,60,130,12,8,13); front(180,600,220,420,50,8,12); front(560,740,130,220,14,8,12); front(1010,1200,140,260,24,8,12); forest(2800,220,950,54,7.5,11,-.05,av)
if KIND=='azure':
    q=at(905,98); E=empty(q); wh=mat('wh',lin('#F4F6F4'),.5); rod((0,0,-.2),(0,0,9.2),.09,wh,E,12); rod((0,0,.01),(0,0,.03),.45,dark,E,24)
    v,f=[],[]; nn=16
    for i in range(nn+1):
        for j in range(7): a=i/nn; v.append((.08+a*4.3,math.sin(a*7+.4)*.34*a,9.05-.28*a*a-(1.25+ (1.25*(1-a)))*(j/6)+(-.0)+ .1*math.sin(a*6)))
    for i in range(nn):
        for j in range(6): k=i*7+j; f.append((k,k+7,k+8,k+1))
    obj(mesh('flag',v,f,red,smooth=True),parent=E); ball(0,0,9.3,.17,mat('gold',lin('#F2B927'),.3),E)
    q=at(842,84); ball(q.x,q.y,q.z+.42,.42,wh); q=at(1010,86); E=empty(q,-.5); 
    bag=mat('bag',lin('#2A5F92'),.7); rod((0,0,.15),(.35,0,2.3),.42,bag,E,16,.5); rod((.05,0,.55),(.1,0,.85),.47,dark,E,16); rod((.27,0,1.8),(.31,0,2.05),.52,dark,E,16)
    for i in range(6): a=i*1.05; b=V((.35+math.cos(a)*.26,math.sin(a)*.26,2.2)); e_=b+V((.18+math.cos(a)*.1,math.sin(a)*.1,1.0+.12*(i%3))); rod(b,e_,.035,steel,E,6); box(e_.x+.1,e_.y,e_.z,.34,.12,.16,dark if i%2 else steel,E,.03)
    rod((.2,.3,1.6),(-.9,.7,0),.04,steel,E,6); rod((.2,-.3,1.6),(-.9,-.7,0),.04,steel,E,6)
    w=mat('water',lin('#3E7F9E' if not NIGHT else '#20485E'),.06); ob=[]; x0=(560-CU)/F*118; obj(mesh('pond',[(x0+math.cos(a)*24,118+math.sin(a)*15,-.35) for a in np.linspace(0,6.283,40,endpoint=False)],[tuple(range(40))],w))
    av=lambda x,y,u,v:(np.abs(x-(.16*y+np.sin(y/45)*9+2))<22+y*.03)&(y<300); front(-20,180,60,130,18,8,14); front(-30,110,48,58,4,8,10); front(1090,1230,100,190,22,9,14); front(620,1010,210,330,40,8,13); front(180,560,190,400,56,8,13)
    forest(3600,300,1050,95,8,12,-.12,av)
    gs=[]; me=mesh('tuft',[(a*.05+r_*.12,b,0) if t==0 else (a*.05+r_*.35,b+r_*.1,.5) for a in(-2,0,2,4) for r_ in(-1,0,1) for b in(0,.06) for t in((0,1) if b==0 else (0,))],[(i*3,i*3+1,i*3+2) for i in range(12)],mat('tuft',lin('#5E8A44'),.9))
    for _ in range(1500):
        d=R.uniform(40,100); u=R.uniform(0,W); i,j=np.searchsorted(ds,d),np.searchsorted(us,u)
        if g[i,j]>1.35 and min(b1[i,j],b2[i,j],b3[i,j],pond[i,j])>1.15 and fair[i,j]<.3: obj(me,(X[i,j],d,Z[i,j]),R.uniform(0,6),R.uniform(.7,1.7))
if KIND in('map','phone'):
    cx,k=LANE['cx'],1 if KIND=='map' else .78; scr=lambda q:(round(CU+q.x*F/q.y,1),round(VH-F*(q.z-HC)/q.y,1))
    for a in LIFT_A:   # bottom to top; prints where the cable is in the picture, for LIFTS in src/ui.js
        feet=[place(LANE['cx']+a*(y-56)*LANE['s'],y) for y in np.linspace(LANE['lift'],LANE['v0']+14,6 if KIND=='map' else 5)]; tops=lift(feet,8,0,1.25 if KIND=='map' else 1.,True); print('LIFT',[scr(q) for q in tops],flush=True)
        q=feet[-1]; cabin(q+V((0,3,-.6)),0,.62)
    lo=place(cx-14*k,H-40); cabin(lo+V((0,0,-.3)),.0,.95 if KIND=='map' else .85,2)
    for u,v_,c,fc in((cx+75*k,H-40,'#F2B927',2.6),(cx+118*k,H-48,'#C8412B',.3),(cx-92*k,H-36,'#2A6FA8',2.9),(cx-140*k,H-46,'#C8412B',.5)): skier(place(u,v_),fc,1.3,c)
    if KIND=='map': front(-30,560,100,230,60,9,15); front(560,720,95,150,9,9,13); front(1450,2430,100,230,90,9,15); front(-30,2430,64,78,16,8,11) if 0 else None
    else: front(-10,50,85,170,7,9,14); front(640,712,85,170,8,9,14)
    forest(9000 if KIND=='map' else 6000,230,1500,86,8.5,12.5,-.16)
print('trees',ntree,'setup',round(time.time()-T0,1),flush=True)
# ---------- light, camera, render ----------
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(*(lin('#33566E') if NIGHT else lin('#A9CBE4')),1); bg.inputs[1].default_value=.42 if NIGHT else .62
sl=bpy.data.lights.new('sun','SUN'); sl.energy=.75 if NIGHT else 3.1; sl.color=lin('#A9CBEA') if NIGHT else lin('#FFF1DC'); sl.angle=.012; so=bpy.data.objects.new('sun',sl); S.collection.objects.link(so); so.rotation_euler=(V((.86,.42,-.55))).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; co.location=(0,0,HC); co.rotation_euler=(math.pi/2,0,0); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=36*F/W; c.shift_y=(VH-H/2)/W; c.clip_end=6000; c.clip_start=.5
S.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',d.type=='METAL') for d in pr.devices]; S.cycles.device='GPU'
S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.render.film_transparent=True; S.render.resolution_x=int(W*PX); S.render.resolution_y=int(H*PX); S.view_settings.view_transform='Standard'; S.view_settings.look='None'
S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=OUT; bpy.ops.render.render(write_still=True); print('DONE',KIND,TIME,round(time.time()-T0,1),flush=True)
