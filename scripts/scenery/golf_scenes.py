"""Golf places for the Azure course. g1..g8 = lesson pictures, g11..g18 = story pictures. x: left to right (-16 to 16 in view), y: away from you, z: height."""
import random
RND=random.Random(9)
T=lambda n,c,r=.6,**k: mat(n,lin(c),r,**k)
white=T('white','#F4F6F4',.4); navy=T('navy','#24476B',.6); green=T('green','#2F7A4A',.65); lime=T('lime','#7DB95B',.7); redm=T('redm','#B8432A',.55); sand=T('sand','#E6D3A0',.95,mixn=(lin('#D8C189'),9.)); rubber=T('rubber','#22282C',.8); chrome=T('chrome','#C9D2D8',.22,metal=.9); leather=T('leather','#7A4B2B',.6); card=T('cardb','#B98B58',.85); amber=T('amber','#F2B927',.45)
gl=lambda n,c,e: T(n,c,.4,emit=e)
led=lambda c: gl('led'+c,{'g':'#58E08A','a':'#FFC14D','r':'#FF6A50','b':'#6CC4FF'}[c],3.)
SCENES={1:dict(a='#5E7F6B',b='#547461'),2:dict(out=1,cam=((0,-58,34),(0,8,1.5)),far=1),3:dict(out=1,cam=((0,-40,9),(0,4,3.9))),4:dict(out=1),5:dict(a='#8A8F78',b='#7E846D'),6:dict(out=1),7:dict(a='#6E7F93',b='#647588'),8:dict(out=1,cam=((0,-56,30),(0,8,2.2)),far=1),
 11:dict(a='#B99E86',b='#AC917A'),12:dict(a='#6F8F86',b='#64837A'),13:dict(out=1,tent=1),14:dict(a='#4E6078',b='#46576E',night=True),15:dict(a='#7C8790',b='#717C85',brick=1),16:dict(a='#86A08B',b='#7A947F'),17:dict(a='#C2A06A',b='#B6945F'),18:dict(a='#7F97A6',b='#738B9A')}
# ---------- places ----------
def lights(night):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(*lin('#7F9BC0' if night else '#D5E2EA'),1); bg.inputs[1].default_value=.22 if night else .55
    al=bpy.data.lights.new('k','AREA'); al.energy=900 if night else 2600; al.size=14; al.color=lin('#BFD2F0' if night else '#FFF3E2'); ao=bpy.data.objects.new('k',al); S.collection.objects.link(ao); ao.location=(-10,-22,20); ao.rotation_euler=(V((9,24,-15))).to_track_quat('-Z','Y').to_euler()
def light(loc,e,r=.5,c='#FFD9A0'): l=bpy.data.lights.new('l','POINT'); l.energy=e; l.color=lin(c); l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); o.location=loc; S.collection.objects.link(o)
def room(o):
    fl=T('floorb','#A9A69C',.85,mixn=(lin('#98958B'),3.)) if o.get('brick') else plank
    for i in range(26): box(-19.5+i*1.56,0,-.15,1.5,26,.3,fl,bev=.04)
    A,B=T('wa',o['a'],.9),T('wb',o['b'],.9)
    if o.get('brick'):
        box(0,7.4,9,42,.3,18,T('grout','#5F6870',.95)); M_=[A,B,T('wc','#87919A',.9)]
        for r in range(22):
            for k in range(20): box(-20+k*2.1+(r%2)*1.05,7.2,.4+r*.72,2.,.3,.62,M_[(k*7+r*5)%3],bev=.05)
    else:
        for i in range(22): box(-19.5+i*1.86,7.2,9,1.8,.3,18,A if i%2 else B,bev=.06)
        box(0,6.95,4.2,42,.2,.22,wood,bev=.04)
    box(0,6.95,.5,42,.3,1.,wood2,bev=.05); box(0,7.7,9,42,.1,18,rubber); box(0,0,-.5,42,27,.3,rubber); lights(o.get('night'))
    for lx in(-9,1.5,11): rod((lx,2,20),(lx,2,14.4),.05,rubber); rod((lx,2,14.5),(lx,2,13.4),.35,rubber,r2=1.2,seg=28); ball(lx,2,13.3,.5,gl('bulb','#FFD591',3.)); light((lx,1.2,12.2),500 if o.get('night') else 900,.9)
def ground(f,col,xr=(-70,70),yr=(-34,150),n=(240,300)):   # land with a colour for every point
    xs=np.linspace(*xr,n[0]); ys=yr[0]+(yr[1]-yr[0])*np.linspace(0,1,n[1])**1.6; v=[(x,y,f(x,y)) for y in ys for x in xs]; a=n[0]
    me=mesh('land',v,[(j*a+i,j*a+i+1,(j+1)*a+i+1,(j+1)*a+i) for j in range(n[1]-1) for i in range(a-1)],T('landm','#6FA050',.95,attr='c'),smooth=True)
    C=me.color_attributes.new('c','FLOAT_COLOR','POINT'); C.data.foreach_set('color',np.array([(*col(x,y),1) for x,y,z in v],'f').ravel()); obj(me)
def mixc(a,b,t): t=min(1,max(0,t)); return tuple(p*(1-t)+q*t for p,q in zip(lin(a),lin(b)))
def grass(x,y,stripe=2.6):   # mown stripes with soft spots
    n=float(fbm(np.array(x/9.),np.array(y/9.),3)); s=.5+.5*math.tanh(6*math.sin((x+y*.12)*math.pi/stripe)); return mixc('#5F9A47','#79B25A',.25+.5*s+.5*n)
hill=lambda x,y: 0 if y<12 else ((y-12)/60)**1.5*4.2*(1+.45*math.sin(x/17+1)+.3*math.sin(x/7+y/13))
PINES=[]
def tufts(n,f,xr=(-19,19),yr=(-16,14),avoid=lambda x,y:False,s=1.):
    me=mesh('tuft',[(a*.07+(q-.5)*.16+(t and (a-1.5)*.1),0,0 if not t else .34+.12*(a%2)) for a in range(4) for q,t in((0,0),(1,0),(.5,1))],[(i*3,i*3+1,i*3+2) for i in range(4)],T('tuftm','#4F8A3C',.9))
    for _ in range(n):
        x,y=RND.uniform(*xr),RND.uniform(*yr)
        if not avoid(x,y): obj(me,(x,y,f(x,y)),RND.uniform(-.7,.7),RND.uniform(.6,1.5)*s)
def oak(x,y,z,h,seed=0):   # a round tree with a trunk, branches and clumps of leaves
    r=random.Random(seed); rod((x,y,z-.2),(x+.05*h,y,z+h*.5),.05*h,leather,r2=.028*h,seg=12)
    ms=[T('oak%d'%k,c,.9,mixn=(lin(d),3.)) for k,(c,d) in enumerate((('#3F7F3E','#336B35'),('#4D9047','#3F7F3E'),('#356F3A','#2B5F33')))]
    for k in range(5): a=k*1.3+seed; rod((x+.03*h,y,z+h*.36),(x+math.cos(a)*.2*h,y+math.sin(a)*.2*h,z+h*.62),.018*h,leather,seg=6)
    for k in range(26):
        a=k*2.4+seed; q=(k+.5)/26; rr=.3*h*math.sin(math.pi*(.12+.8*q))**.8; ball(x+math.cos(a)*rr,y+math.sin(a)*rr*.8,z+h*(.45+.5*q),h*r.uniform(.1,.15),ms[k%3],None,(1.1,1,.85))
def pinet(x,y,z,h,k=0):
    if not PINES: GREENS[:]=['#2B5F3A','#22523A','#3B7040']; PINES.extend(pine(j,15,12,False,4) for j in range(3))
    obj(PINES[k%3],(x,y,z-.1),k*1.7,(h*1.05,h*1.05,h))
def bush(x,y,z,s,k=0): [ball(x+s*(j-1.5)*.55,y+(j%2)*.3*s,z+s*(.42+.12*(j%2)),s*(.52+.08*(j%3)),T('bu%d'%((j+k)%2),('#3C7A3F','#4A8C48')[(j+k)%2],.9,mixn=(lin('#336B35'),5.)),None,(1,.9,.9)) for j in range(4)]
def clouds(z=30,y=140):
    m=gl('cloud','#FFFFFF',.35)
    for cx,s in((-42,1.),(-8,.7),(26,1.2),(52,.8)): [ball(cx+(k-2)*3.2*s,y,z+(.9*math.sin(k*1.9)+(1.4 if k in(1,2,3) else 0))*s,(2.6+.8*(k%2))*s,m,None,(1.35,.5,.72)) for k in range(5)]
def outside(o):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; bg=N['Background']; bg.inputs[1].default_value=.78
    tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); rp=N.new('ShaderNodeValToRGB'); L.new(tc.outputs['Generated'],sp.inputs[0]); L.new(sp.outputs[2],rp.inputs[0]); e=rp.color_ramp.elements; e[0].position=.0; e[0].color=(*lin('#DCEBF2'),1); e[1].position=.3; e[1].color=(*lin('#7FB4DA'),1); L.new(rp.outputs[0],bg.inputs[0])
    sl=bpy.data.lights.new('sun','SUN'); sl.energy=3.; sl.color=lin('#FFF0D6'); sl.angle=.03; so=bpy.data.objects.new('sun',sl); S.collection.objects.link(so); so.rotation_euler=(V((.62,.62,-.72))).to_track_quat('-Z','Y').to_euler()
    if not o.get('far'):
        clouds(27)
        for k in range(46): x=-66+k*2.95+RND.uniform(-1,1); y=RND.uniform(52,76); pinet(x,y,hill(x,y),RND.uniform(6,10),k)
        for k,(x,y,h) in enumerate(((-24,26,9),(-17.5,33,8),(21,28,9.5),(27,34,8),(9,38,7),(-6,42,7))): oak(x,y,hill(x,y),h,k)
# ---------- golf things ----------
def putter(a,b,p=None,grip=rubber): club(a,b,'putter',p,grip)
def club(a,b,kind='iron',p=None,grip=rubber,s=1.):   # a = head end, b = grip end
    if s!=1: E=empty(a,0,s); club((0,0,0),(V(b)-V(a))/s,kind,E,grip); return
    a,b=V(a),V(b); d=(b-a).normalized(); L=(b-a).length; rod(a,b,.045,chrome,p,8); rod(b-d*L*.26,b+d*.05,.085,grip,p,10,.1)
    if kind=='driver': ball(a.x+.24,a.y,a.z,.42,rubber,p,(1.15,.8,.62)); ball(a.x+.24,a.y,a.z+.1,.3,redm,p,(1.1,.7,.6))
    elif kind=='putter': box(a.x+.18,a.y,a.z,.8,.24,.24,chrome,p,bev=.05); box(a.x+.18,a.y,a.z+.13,.05,.2,.02,redm,p)
    else: o=box(a.x+.22,a.y,a.z+.08,.6,.12,.46,chrome,p,bev=.05); o.rotation_euler=(0,-.25,0); [box(a.x+.24,a.y-.065,a.z-.04+k*.09,.36,.01,.02,dark,p) for k in range(3)]
def bag(x,y,z=0,c=navy,s=1.,lean=.13,n=6,stand=True,rot=0,trim=white):
    E=empty((x,y,z),rot,s); E.rotation_euler=(lean*.3,lean,rot)
    rod((0,0,.1),(0,0,4.1),.74,c,E,28,.82); rod((0,0,0),(0,0,.3),.8,rubber,E,28); rod((0,0,3.95),(0,0,4.3),.9,rubber,E,28); rod((0,0,2.55),(0,0,2.7),.81,trim,E,28); rod((0,0,.7),(0,0,.82),.78,trim,E,28)
    box(.05,-.78,1.45,1.05,.5,1.7,c,E,bev=.14,seg=3); box(.05,-1.05,1.75,.8,.04,.05,chrome,E); box(.05,-.86,3.2,.75,.34,.8,c,E,bev=.1,seg=3); box(.05,-1.05,1.15,.55,.05,.4,trim,E,bev=.03)
    for k in range(6): t=k/5; u=(k+1)/5; f=lambda t:(.85+.42*math.sin(math.pi*t),-.1,1.2+2.5*t); rod(f(t),f(min(u,1.0)),.08,rubber,E) if k<5 else 0
    if stand: rod((-.3,.6,3.),(-1.,1.7,.1),.05,chrome,E); rod((.3,.6,3.),(.9,1.7,.1),.05,chrome,E)
    for k in range(n):
        a=k*2*math.pi/n+.4; b=V((math.cos(a)*.48,math.sin(a)*.42,3.9)); h=V((math.cos(a)*.62,math.sin(a)*.5,5.55+.32*(k%3))); rod(b,h,.045,chrome,E,8)
        if k%3==0: ball(h.x,h.y,h.z+.18,.36,(redm,amber,green)[(k//3)%3],E,(1.1,.85,1.1))
        else: o=box(h.x+.16,h.y,h.z+.1,.52,.12,.36,chrome,E,bev=.04); o.rotation_euler=(0,.2,0)
    return E
def gball(x,y,z,r=.22): ball(x,y,z+r,r,white)
def pin_flag(x,y,z=0,h=7,c=None,s=1.,num=None):
    rod((x,y,z-.2),(x,y,z+h),.07*s,white,None,12); rod((x,y,z+.02),(x,y,z+.05),.36*s,rubber,None,24); n=12; w=2.5*s; t=1.5*s
    v=[(i/n*w,.14*s*math.sin(i/n*6.5),(z+h)-.05-j/4*t*(1-.0*i/n)-.12*s*(i/n)**2) for i in range(n+1) for j in range(5)]; obj(mesh('flagc',v,[(i*5+j,i*5+j+5,i*5+j+6,i*5+j+1) for i in range(n) for j in range(4)],c or redm,smooth=True),(x,y,0)); ball(x,y,z+h+.1*s,.13*s,gold)
    if num: label(num,x+w*.48,y-.2*s,z+h-t*.55,.95*s,white)
def cart(x,y,z=0,rot=0,c=white,s=1.):   # a golf cart, front to the right
    E=empty((x,y,z),rot,s); [ring(a,.72,.52,.22,rubber,E,b) for a in(-1.9,1.9) for b in(-1.2,1.2)]; [rod((a,b-.12,.72),(a,b+.12,.72),.42,chrome,E,20) for a in(-1.9,1.9) for b in(-1.2,1.2)]
    box(0,0,.95,5.6,2.3,.42,rubber,E,bev=.1); box(2.15,0,1.65,1.4,2.3,1.15,c,E,bev=.28,seg=4); box(-1.6,0,1.6,2.2,2.3,1.,c,E,bev=.24,seg=4); box(-1.05,0,2.25,1.4,2.1,.36,T('seat','#C9A97A',.7),E,bev=.14,seg=3); B=box(-1.75,0,3.0,.32,2.1,1.35,T('seat','#C9A97A',.7),E,bev=.13,seg=3); B.rotation_euler=(0,-.13,0)
    for a,b in((1.6,-1.),(1.6,1.),(-2.2,-1.),(-2.2,1.)): rod((a,b,2.),(a*.82,b,4.95),.06,chrome,E,8)
    box(-.25,0,5.05,4.5,2.6,.22,c,E,bev=.1,seg=3); rod((1.4,-.4,2.1),(.75,-.4,2.95),.05,rubber,E); ring(0,0,.4,.05,rubber,E,0).matrix_basis=M.Translation((.72,-.4,3.))@M.Rotation(1.05,4,'Y')@M.Rotation(0,4,'X')
    [ball(2.86,b*.75,1.75,.2,gl('head','#FFF3C4',.8),E,(.5,1,1)) for b in(-1,1)]; box(0,-1.17,1.25,1.6,.05,.12,redm,E); return E
def window(x,z,w,h,night=False,y=6.9):   # with a view of the course
    box(x,y+.1,z,w+.5,.3,h+.5,white,bev=.06); box(x,y-.07,z,w,.04,h,gl('skyn','#16243F',.5) if night else gl('skyd','#A6D0EA',.8)); g=gl('hilln','#1F3B33',.35) if night else gl('hilld','#6FA653',.55); g2=gl('hilln2','#27493D',.4) if night else gl('hilld2','#86BD66',.6)
    for m,b,k,o in((g,.42,.10,1.),(g2,.24,.07,2.6)):
        n=20; top=[(-w/2+w*i/n,-h/2+h*(b+k*math.sin(o+i*.33))) for i in range(n+1)]; plate([(-w/2,-h/2),(w/2,-h/2)]+top[::-1],x,y-.12-(.02 if b<.3 else 0),z,.02,m,None,0)
    fx=x+w*.2; rod((fx,y-.17,z-h*.24),(fx,y-.17,z+h*.16),.035,white); plate([(0,0),(.55,-.18),(0,-.36)],fx+.02,y-.18,z+h*.16,.02,gl('fl','#C8492F',.5),None,0)
    if night: ball(x-w*.28,y-.12,z+h*.27,.26,gl('moon','#F6EFCB',2.),None,(1,.1,1)); [ball(x+a*w,y-.12,z+b*h,.035,gl('star','#FFFFFF',2.5)) for a,b in((-.1,.36),(.08,.24),(.3,.38),(.4,.2),(-.42,.12))]
    box(x,y-.22,z,.14,.1,h,white,bev=.03); box(x,y-.22,z,w,.1,.14,white,bev=.03); box(x,y-.4,z-h/2-.2,w+.9,.8,.2,white,bev=.05)
def desk(x,w,top=3.7,y=1.8,d=3.,m=None,draw=1):
    m=m or wood; box(x,y,top-.15,w,d,.3,m,bev=.07); [box(x+s*(w/2-.3),y,(top-.3)/2,.35,d-.4,top-.3,wood2,bev=.04) for s in(-1,1)]; box(x,y+d/2-.4,top*.55,w-.6,.15,top*.5,wood2)
    if draw: X=x+w/2-1.6; box(X,y,top/2+.1,2.1,d-.5,top-.7,wood2,bev=.05); [(box(X,y-d/2+.2,.95+k*1.,1.85,.1,.86,m,bev=.04),rod((X-.3,y-d/2+.05,.95+k),(X+.3,y-d/2+.05,.95+k),.05,brass)) for k in range(3)]
def server(x,y,z,s=1.,n=5,cols='gggag',old=False):   # a box of machines with small lights
    E=empty((x,y,z),0,s); H=n*.62+.5; box(0,0,H/2,3.,2.,H,T('oldpc','#CFC6AE',.7) if old else rubber,E,bev=.08); r=T('oldp','#BDB398',.7) if old else T('unit','#3A464E',.5,metal=.3)
    for k in range(n):
        zz=.5+k*.62; box(0,-1.02,zz,2.7,.08,.52,r,E,bev=.03); [box(-1.1+j*.17,-1.07,zz,.07,.02,.34,dark,E) for j in range(9)]; [ball(.75+j*.2,-1.08,zz+.08,.05,led(cols[(k+j)%len(cols)]),E) for j in range(3)]; box(.95,-1.07,zz-.12,.5,.02,.06,chrome,E)
    return H*s
def wire(pts,m,r=.05): [rod(a,b,r,m,None,8) for a,b in zip(pts,pts[1:])]
def sag(a,b,d,m,r=.05,n=12): a,b=V(a),V(b); wire([a.lerp(b,i/n)-V((0,0,d*math.sin(math.pi*i/n))) for i in range(n+1)],m,r)
def screen(x,y,z,w,h,m,stand=True):   # a monitor; draw on it at y-.12
    box(x,y,z+h/2+.75,w,.16,h,rubber,bev=.06); box(x,y-.09,z+h/2+.75,w-.25,.02,h-.25,m)
    if stand: box(x,y+.05,z+.45,.3,.15,.8,rubber); box(x,y,z+.05,1.3,.8,.1,rubber,bev=.04)
def laptop2(x,y,z,draw=None,rot=0,off=False,s=1.):   # open laptop; draw(parent) puts things on the screen (x -1.4..1.4, z .2..1.95)
    L=empty((x,y,z+.02),rot,s); box(0,0,.06,3.1,1.95,.12,steel,L,bev=.05); [box(-1.25+c*.28,-.25+r*.27,.13,.23,.2,.04,dark,L,bev=.02) for c in range(10) for r in range(4)]; box(0,-.7,.125,.9,.45,.02,T('pad','#8C9AA3',.5),L)
    P=empty((0,.95,.1)); P.parent=L; P.rotation_euler=(-.22,0,0); box(0,0,1.08,3.1,.1,2.1,dark,P,bev=.05); box(0,-.07,1.08,2.86,.02,1.86,T('soff','#1B262D',.3) if off else gl('scr','#F3F8FA',.75),P)
    if draw: draw(P)
    return L
def row_ui(P,rows):   # lines and buttons on a laptop screen: (x, z, w, h, material)
    for a,b,w,h,m in rows: box(a,-.1,b,w,.03,h,m,P,bev=.03)
uib,uig,uir,uiy,uik=[gl('ui'+c,h,.5) for c,h in zip('bgryk',('#2F78B7','#4FA56A','#C8553C','#F0BD3E','#A9B8C2'))]
def binder(x,y,z,c,h=1.9,w=.42): box(x,y,z+h/2,w,1.2,h,c,bev=.04); box(x,y-.62,z+h*.62,w*.6,.02,h*.35,cream); rod((x,y-.63,z+h*.2),(x,y-.6,z+h*.2),.08,chrome,None,12)
def binders(x,y,z,n,sp=.47): [binder(x+k*sp,y,z,FIVE[(k*3+int(x))%5],1.7+.25*((k*5)%3)) for k in range(n)]
def mug(x,y,z,m): rod((x,y,z),(x,y,z+.72),.34,m,None,24); rod((x,y,z+.66),(x,y,z+.73),.29,T('coffee','#4A2E1E',.4),None,24); [rod((x+.32+.24*math.sin(math.pi*t/5),y,z+.12+.09*t),(x+.32+.24*math.sin(math.pi*(t+1)/5),y,z+.12+.09*(t+1)),.05,m,None,8) for t in range(5)]
def trophy(x,y,z,s=1.,m=None):
    m=m or gold; box(x,y,z+.25*s,1.*s,1.*s,.5*s,wood2,bev=.05); box(x,y-.51*s,z+.25*s,.6*s,.02,.24*s,brass); rod((x,y,z+.5*s),(x,y,z+.62*s),.36*s,m,None,24); rod((x,y,z+.6*s),(x,y,z+1.2*s),.09*s,m,None,16); P=((1.15,.12),(1.3,.4),(1.6,.58),(2.,.66),(2.35,.7))
    for (a,r),(b,q) in zip(P,P[1:]): rod((x,y,z+a*s),(x,y,z+b*s),r*s,m,None,32,q*s)
    for d in(-1,1): wire([(x+d*(.6+.42*math.sin(math.pi*t/8))*s,y,z+(1.45+.75*t/8)*s) for t in range(9)],m,.05*s)
def fence(x0,x1,y,h=2.2,f=lambda x,y:0): n=max(1,round((x1-x0)/1.)); [(box(x0+(k+.5)*(x1-x0)/n,y,f(x0,y)+h/2,.34,.16,h,white,bev=.05)) for k in range(n)]; [box((x0+x1)/2,y+.14,f(x0,y)+h*q,x1-x0,.12,.2,white,bev=.03) for q in(.3,.75)]
def clubhouse(x,y,z,s=1.,wallc='#F1E7D2',roof='#8E3F2E',rot=0):
    E=empty((x,y,z),rot,s); W_=T('cw'+wallc,wallc,.85); Rf=T('rf'+roof,roof,.8); box(0,0,1.6,8,5,3.2,W_,E,bev=.05); box(0,0,.15,8.6,5.6,.3,stone,E,bev=.05)
    def gable(cx,cy,w,d,zb,h): obj(mesh('roof',[(cx-w/2,cy-d/2,zb),(cx+w/2,cy-d/2,zb),(cx+w/2,cy+d/2,zb),(cx-w/2,cy+d/2,zb),(cx-w/2+.6,cy,zb+h),(cx+w/2-.6,cy,zb+h)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(0,3,2,1)],Rf),parent=E)
    gable(0,0,9.2,6.4,3.2,2.3); [box(0,-3.2+.55*k,3.2+.4*k,9.-.25*k,.08,.08,T('rl'+roof,'#00000A',.9) if 0 else Rf,E) for k in range(5)]
    box(0,-2.75,1.3,1.3,.2,2.4,wood2,E,bev=.04); ball(.42,-2.9,1.3,.08,brass,E); [(box(a,-2.55,1.9,1.4,.12,1.3,white,E,bev=.03),box(a,-2.62,1.9,1.15,.04,1.05,gl('cwin','#BFE0EE',.35),E),box(a,-2.66,1.9,.06,.04,1.05,white,E),box(a,-2.66,1.9,1.15,.04,.06,white,E)) for a in(-2.8,2.8)]
    box(0,-3.3,2.95,2.6,1.6,.16,Rf,E,bev=.04); [rod((a,-3.95,.2),(a,-3.95,2.9),.09,white,E) for a in(-1.1,1.1)]; box(2.2,.8,5.,.8,.8,1.6,T('chim','#A4634A',.9),E,bev=.04); return E
def bucket(x,y,z,n=16,c=None,s=1.):
    rod((x,y,z),(x,y,z+1.2*s),.6*s,c or amber,None,28,.78*s); rod((x,y,z+1.13*s),(x,y,z+1.24*s),.82*s,c or amber,None,28)
    for k in range(n): a=k*2.4; r=.58*s*math.sqrt((k+.3)/n); ball(x+math.cos(a)*r,y+math.sin(a)*r,z+(1.25+.18*(1-r/.6/s))*s,.18*s,white)
def shoes(x,y,z=0): [(box(x+d*.5,y,z+.2,.42,1.1,.3,white,bev=.12,seg=3),box(x+d*.5,y+.3,z+.42,.4,.5,.3,navy,bev=.1,seg=3)) for d in(-1,1)]
def rug(x,y,w,d,a,b): box(x,y,.02,w,d,.06,a,bev=.03); box(x,y,.04,w-.6,d-.5,.06,b,bev=.03); box(x,y,.05,w-1.2,d-1.,.06,a,bev=.03)
# ---------- lesson pictures ----------
def g1():   # a pro shop where you can rent clubs
    window(-11.8,9.2,5.4,4.6)
    box(-1.6,6.75,8.4,10.6,.2,.3,wood,bev=.04); box(-1.6,6.75,4.9,10.6,.2,.3,wood,bev=.04)
    for k in range(9): x=-6.2+k*1.15; club((x,6.35,5.1),(x,6.35,9.6),('driver','iron','iron','putter')[k%4],None,(rubber,navy,redm)[k%3]); box(x,6.5,8.1,.14,.4,.12,brass)
    box(-1.6,6.7,10.9,6.4,.2,1.3,wood2,bev=.06); box(-1.6,6.58,10.9,6.,.06,.95,cream,bev=.03); label('RENT A SET',-1.6,6.5,10.86,.85)
    for z in(5.2,7.6,10.):
        shelf(10.2,z,9.4,6.2)
        for k in range(6):
            x=6.4+k*1.5
            if z==5.2: box(x,6.,z+.55,1.1,1.1,.9,FIVE[k%5],bev=.06); box(x,5.43,z+.6,.7,.03,.4,cream)
            elif z==7.6: c=(white,navy,redm,amber,green,white)[k]; ball(x,6.1,z+.3,.55,c,None,(1,1,.85)); box(x,5.45,z+.22,.8,.75,.08,c,bev=.03)
            else: [box(x,6.,z+.2+j*.2,1.1,1.,.18,(FIVE[k%5],cream,FIVE[(k+2)%5])[j],bev=.05) for j in range(3)]
    counter('PRO SHOP',T('body','#3E5F52',.7),T('pan','#4B7363',.7),x=5.2,w=9.4); bucket(1.9,1.8,3.76,12,None,.8); box(4.8,1.9,4.05,1.7,1.4,.55,rubber,bev=.08); q=box(4.8,2.3,4.85,1.5,.12,1.1,rubber,bev=.05); q.rotation_euler=(-.25,0,0); q=box(4.8,2.22,4.85,1.3,.02,.9,uib); q.rotation_euler=(-.25,0,0); [box(4.3+a*.28,1.35+b*.25,4.35,.2,.18,.06,cream,bev=.02) for a in range(4) for b in range(3)]
    bell(7.,1.5); [gball(8.2+k*.5,1.6+.2*(k%2),3.76,.22) for k in range(3)]
    bag(-13.3,1.6,0,navy,1.,.1); bag(-10.3,2.4,0,green,1.,-.06,5,True,0,amber); bag(-7.2,1.7,0,redm,.95,.1); rug(-3.,-1.6,7.2,4.2,T('rug1','#2F6B57',.95),T('rug2','#E6DCC2',.95)); bucket(-3.6,.6,0,18,redm); shoes(-1.3,-1.2)
def g11():   # a bakery's back room, with the old server between the flour bags
    oven=T('oven','#C9CED1',.35,metal=.7)
    window(-1.,10.,4.6,3.8,True)
    for z in(3.4,6.9): box(-10.,5.6,z,9.6,2.4,.26,wood,bev=.05); [box(-10.+a*4.6,5.6,z/2 if z<4 else z-1.75,.3,2.2,z if z<4 else 3.5,wood2,bev=.03) for a in(-1,1)]
    fl=T('flour','#E9DFC8',.95)
    def sack(x,y,z,s=1.,r=0): ball(x,y,z+.95*s,1.*s,fl,None,(.95,.72,1.)); ball(x,y,z+1.95*s,.36*s,fl,None,(1.3,.8,.6)); rod((x,y,z+1.72*s),(x,y,z+1.84*s),.4*s,T('rope','#A8814C',.8),None,16); box(x,y-.7*s,z+.95*s,.9*s,.06,.6*s,T('stamp','#B5794A',.8),bev=.02)
    server(-10.1,5.2,3.55,.95,4,'aggar',True); sack(-13.2,5.2,3.5); sack(-7.,5.1,3.5); sack(-12.9,3.6,0,1.05); sack(-10.4,3.9,0,1.1); sack(-7.9,3.6,0,1.)
    sag((-9.,5.4,4.),(-5.2,6.6,1.6),1.1,rubber,.06); box(-5.1,6.85,1.7,.7,.1,.7,white,bev=.04)
    for k in range(5): jar(-13.4+k*1.7,5.5,7.05,1.5,.55,(T('j1','#C58A4A'),T('j2','#5B3A28'),fl,redm,amber)[k],rubber)
    # the oven
    box(11.6,5.,4.6,6.4,3.6,9.2,oven,bev=.12); [box(11.6,3.15,z,5.4,.12,2.3,T('ovd','#5C686F',.35,metal=.5),bev=.06) for z in(2.2,5.)]; [box(11.6,3.05,z+.1,4.2,.05,1.2,gl('hot','#FFA84B',1.3)) for z in(2.2,5.)]; [rod((9.6,2.8,z+1.),(13.6,2.8,z+1.),.09,chrome) for z in(2.2,5.)]; [rod((9.6+k*1.,3.2,7.5),(9.6+k*1.,2.95,7.5),.24,rubber,None,20) for k in range(5)]; label('FRESH BREAD',11.6,3.1,8.5,.6,rubber)
    # table with laptop and bread
    desk(1.4,12.,3.7,1.6,3.4,None,0); laptop2(-.6,1.4,3.7,lambda P:row_ui(P,[(0,1.75,2.6,.24,uib),(-.75,1.15,1.1,.7,uik),(.65,1.15,1.2,.7,uik),(-.75,.45,1.1,.4,uiy),(.65,.45,1.2,.4,uig)])); mug(-3.4,1.4,3.7,redm)
    crust=T('crust','#C98A45',.75,mixn=(lin('#B5732F'),3.)); box(4.4,1.6,3.82,4.,2.4,.16,T('tray','#6B777E',.4,metal=.6),bev=.05)
    for k in range(4): x=3.1+k*.95; ball(x,1.6,4.2,.62,crust,None,(.7,1.35,.72)); [box(x,1.2+j*.4,4.62-.1*abs(j-1),.55,.08,.06,fl,None,.02,2,.5) for j in range(3)]
    for k in range(3): rod((6.6+.1*k,1.2+k*.3,3.95+.1*k),(8.,2.2+.1*k,3.95),.24,crust,None,14)
    rug(-1.,-2.,8.,3.,T('r1','#8D3B2C',.95),T('r2','#E6D3B0',.95)); crate(7.8,-.2,0,2.8,1.8,1.4); [ball(6.9+.6*k,-.2+.25*(k%2),1.4,.45,crust,None,(1,1.2,.8)) for k in range(4)]
def _green(cx,cy,rx,ry): return lambda x,y:((x-cx)/rx)**2+((y-cy)/ry)**2
def _course(greens,ponds,bunk,paths,base=None):   # colour and height for an overview; greens etc. are ellipses (cx, cy, rx, ry)
    E_=lambda L,x,y: min([((x-a)/c)**2+((y-b)/d)**2 for a,b,c,d in L] or [9])
    def f(x,y):
        z=.5*float(fbm(np.array(x/11.+3),np.array(y/11.),2)); z+=max(0,(y-34)/30)**1.5*7*(1+.4*math.sin(x/12)); p=E_(ponds,x,y); g=E_(greens,x,y); b=E_(bunk,x,y)
        if p<1.4: z=-.7+(z+.7)*max(0,(p-1)/.4)
        if g<1.6: z=z*max(0,(g-1)/.6)+.35*(1-max(0,(g-1)/.6))
        if b<1: z-=.35*(1-b)
        return z
    def d_(x,y): return min([min(math.hypot(x-(a+(c-a)*t),y-(b+(d-b)*t)) for t in [max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/((c-a)**2+(d-b)**2)))]) for P in paths for (a,b),(c,d) in zip(P,P[1:])] or [9])
    def col(x,y):
        p=E_(ponds,x,y); g=E_(greens,x,y); b=E_(bunk,x,y)
        if b<1: return mixc('#E9D7A6','#DCC78F',float(fbm(np.array(x*2.),np.array(y*2.),2))+.4)
        if p<1.25: return mixc('#CDBB88','#8FB06A',(p-1)*4)
        if g<1: return mixc('#9BD07A','#A9DA86',.5+.5*math.tanh(5*math.sin(x*2.2)))
        if d_(x,y)<.55: return mixc('#DCCFB0','#CDBD98',float(fbm(np.array(x*1.),np.array(y*1.),2))+.5)
        c=grass(x,y,3.4) if g<7 else mixc('#4F8A41','#639E4C',.5+float(fbm(np.array(x/4.),np.array(y/4.),3))); return c
    return f,col
def water(L):
    m=T('water','#3E8FB3',.05); [obj(mesh('pond',[(a+math.cos(t)*c*1.18,b+math.sin(t)*d*1.18,-.3) for t in np.linspace(0,6.283,48,endpoint=False)],[tuple(range(48))],m)) for a,b,c,d in L]
def bridge(x,y,z,w=3.4,m=None): [box(x+(k-3)*w/6.4,y,z+.35*math.cos((k-3)/3.*1.4),w/7,1.3,.12,m or wood,bev=.02) for k in range(7)]; [[rod((x+a*w/2,y+s*.62,z-.1),(x+a*w/2,y+s*.62,z+.95),.06,wood2) for a in(-1,0,1)] and rod((x-w/2,y+s*.62,z+.9),(x+w/2,y+s*.62,z+.9),.05,wood2) for s in(-1,1)]
def g2():   # one resort with three courses, each with its own clubhouse
    G_=[(-15,6,3.4,2.6),(1,11,3.6,2.6),(16.5,5,3.2,2.6),(-20,-6,2.4,1.8),(3.5,-4.5,3,2),(21,-5,2.4,1.8)]; P_=[(-7.4,2,2.3,3.4),(9.8,-1,2.,3.2)]; B_=[(-11.2,8.6,1.3,.9),(-18.5,3.,1.3,.8),(5.2,9.,1.3,.9),(-1.8,-3.4,1.2,.8),(13.,8.,1.2,.8),(19.,1.6,1.3,.8)]
    f,c=_course(G_,P_,B_,[[(-13,-3),(-7.4,-3.6),(-1.,.8),(3.,3.),(9.,3.6),(14.,-2.)],[(-1,.8),(-1,-16)]]); ground(f,c); water(P_)
    for (a,b,_,_),n,k in zip(G_[:3],'123',(redm,navy,amber)): pin_flag(a,b,f(a,b),5.4,k,1.25,n)
    for (a,b,_,_),k in zip(G_[3:],(redm,navy,amber)): pin_flag(a,b,f(a,b),2.8,k,.7)
    clubhouse(-14.5,-1.2,f(-14.5,-1.2)-.1,.72,'#F1E7D2','#A8402E'); clubhouse(1.4,4.4,f(1.4,4.4)-.1,.72,'#EDF0EC','#2C5F8C'); clubhouse(14.6,-.2,f(14.6,-.2)-.1,.72,'#F6EBCB','#C98F1F')
    cart(-5.2,-6.4,f(-5,-6.4),.3,white,.42); cart(7.,-6.6,f(7,-6.6),2.8,amber,.42)
    bad=lambda x,y:any(((x-a)/(c+1.2))**2+((y-b)/(d+1.2))**2<1 for a,b,c,d in G_+P_+B_) or abs(y+1)<2.4 and x<16 or (abs(x)<5 and -3<y<14) or abs(x+1)<1.6 and y<2 or any(abs(x-a)<4.4 and -5<y-b<3 for a,b in((-14.5,-1.),(1.4,4.6),(14.6,0)))
    n=0
    for t in range(900):
        x,y=RND.uniform(-34,34),RND.uniform(-15,44)
        if bad(x,y) or (y<20 and RND.random()<.62): continue
        (pinet(x,y,f(x,y),RND.uniform(2.6,4.4),t) if RND.random()<.6 else oak(x,y,f(x,y),RND.uniform(2.6,3.8),t)); n+=1
        if n>125: break
    tufts(700,f,(-26,26),(-16,16),bad,1.1)
def g3():   # an open bag, with one club for every job
    f=lambda x,y:hill(x,y)*.8+.06*math.sin(x*.9)*math.sin(y*.7); c=lambda x,y: mixc('#9BD07A','#A9DA86',.5+.5*math.tanh(5*math.sin(x*1.4))) if ((x-9)/9)**2+((y-19)/6)**2<1 else (mixc('#E9D7A6','#DCC78F',.5) if ((x+3)/4.5)**2+((y-17)/2.2)**2<1 else grass(x,y))
    ground(f,c); pin_flag(9.,18.,f(9,18),7.5); gball(6.6,17.,f(6.6,17),.24)
    bag(-9.6,1.2,0,navy,1.35,.1,7)
    for k,(kd,x) in enumerate((('driver',-3.6),('iron',-.6),('iron',2.2),('putter',5.))): club((x*1.12-1.2,-5.2,.42),(x*1.12+1.6,1.4,.5),kd,None,(redm,rubber,navy,green)[k],2.)
    [(rod((8.6+k*.75,-3.4+.3*(k%2),0),(8.6+k*.75,-3.4+.3*(k%2),.55),.05,(redm,amber,white)[k%3],None,8,.13),gball(8.6+k*.75,-3.4+.3*(k%2),.5,.24) if k%2==0 else 0) for k in range(4)]
    bucket(11.6,.4,0,20,redm,1.15); shoes(-13.,1.2); cart(14.4,8.4,f(14.4,8.4),-.35,white,.95)
    tufts(1500,f,(-19,19),(-9,12),lambda x,y:-6.4<x<9. and -7<y<2.4)
    fl=[T('d%d'%k,q,.7) for k,q in enumerate(('#FFFFFF','#F6D34C','#E58BA6'))]; [ball(*(lambda x,y:(x,y,f(x,y)+.3))(RND.uniform(-17,17),RND.uniform(-6,11)),.09,fl[k%3]) for k in range(70)]
def g4():   # a wall around the course, a gate with a guard hut, and two cart paths behind it
    w1=T('wst','#C9BBA2',.9,mixn=(lin('#B4A488'),1.2)); w2=T('wcap','#8D7C64',.85)
    f=lambda x,y:hill(x,y); L=lambda x,y,p:min(math.hypot(x-(a+(q-a)*t),y-(b+(r-b)*t)) for (a,b),(q,r) in zip(p,p[1:]) for t in [max(0,min(1,((x-a)*(q-a)+(y-b)*(r-b))/((q-a)**2+(r-b)**2)))])
    P1=[(1.,-40),(1.,6),(-8,15),(-13,34)]; P2=[(1.,6),(8.,13),(14,20),(15,40)]
    c=lambda x,y: mixc('#D9CCB0','#C6B797',.5+float(fbm(np.array(x*1.),np.array(y*1.),2))) if min(L(x,y,P1),L(x,y,P2))<2.1 else (mixc('#9BD07A','#A9DA86',.5+.5*math.tanh(5*math.sin(x*1.3))) if ((x+9)/6.)**2+((y-38)/6)**2<1 or ((x-12.5)/6)**2+((y-34)/5)**2<1 else grass(x,y))
    ground(f,c)
    for x0,x1 in((-22,-3.4),(5.4,22)):
        n=round((x1-x0)/1.7)
        for r in range(4): [box(x0+(k+.5+(r%2)*.5-.25)*(x1-x0)/n,2.4,.4+r*.72,1.62,.9,.68,(w1,T('wst2','#BBAC90',.9,mixn=(lin('#A8987B'),1.2)),w1)[(k*5+r*3)%3],bev=.07) for k in range(n)]
        box((x0+x1)/2,2.4,3.25,x1-x0+.2,1.2,.3,w2,bev=.05)
    for x in(-3.4,5.4): box(x,2.3,2.2,1.5,1.5,4.4,w1,bev=.08); box(x,2.3,4.5,1.9,1.9,.3,w2,bev=.05); ball(x,2.3,5.1,.5,gl('lampb','#FFF0C0',1.))
    # guard hut
    hx,hy=-7.6,-1.2; box(hx,hy,1.,4.2,3.4,2.,T('hut','#F1E7D2',.8),bev=.05); [box(hx+a*1.95,hy+b*1.55,3.2,.28,.28,2.6,white,bev=.03) for a in(-1,1) for b in(-1,1)]; box(hx,hy+1.5,3.2,3.8,.06,2.5,gl('hin','#6E8794',.12)); box(hx,hy,2.08,4.5,3.7,.18,wood,bev=.04); box(hx,hy,4.6,5.2,4.4,.28,T('hr','#A8402E',.8),bev=.06); obj(mesh('hroof',[(hx-2.6,hy-2.2,4.7),(hx+2.6,hy-2.2,4.7),(hx+2.6,hy+2.2,4.7),(hx-2.6,hy+2.2,4.7),(hx,hy,6.5)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],T('hr','#A8402E',.8))); ball(hx,hy,6.6,.16,gold)
    box(hx+.9,hy-.6,2.6,1.1,.3,.8,rubber,bev=.04); box(hx+.9,hy-.77,2.62,.95,.02,.62,uib); mug(hx-.9,hy-1.,2.15,redm); box(hx-.1,hy-1.1,2.22,.9,.7,.08,cream); box(hx,hy-1.72,1.1,2.6,.06,.9,navy,bev=.03); label('CHECK IN',hx,hy-1.78,1.06,.5,white)
    # barrier
    box(-4.6,-1.3,1.05,.8,.8,2.1,amber,bev=.08); box(-4.6,-1.72,1.5,.4,.04,.5,rubber); [box(-4.2+.45+k*.9,-1.3,1.9,.9,.2,.3,(redm,white)[k%2],bev=.02) for k in range(11)]; box(5.9,-1.3,.85,.3,.3,1.7,rubber,bev=.03); box(-1.2,-1.44,1.9,1.2,.04,1.,redm,bev=.02); label('STOP',-1.2,-1.5,1.88,.45,white)
    # sign at the fork, flags, carts
    z=f(1.4,13); rod((1.4,13,z),(1.4,13,z+4.6),.13,wood2); box(.2,12.8,z+4.1,2.6,.16,.7,wood,None,.04).rotation_euler=(0,.05,0); box(2.6,12.8,z+3.2,2.6,.16,.7,wood,None,.04).rotation_euler=(0,-.05,0); label('1 - 9',.2,12.68,z+4.08,.55,cream); label('10 - 18',2.6,12.68,z+3.18,.55,cream)
    pin_flag(-9,37,f(-9,37),6,redm,1.3); pin_flag(12.6,33,f(12.6,33),6,navy,1.3); cart(3.2,-3.9,0,1.35,white,.7); cart(9.6,14.2,f(9.6,14.2),.8,amber,.8)
    for k,x in enumerate((-15.5,-12.4,8.2,11.6,14.8)): bush(x,.6,0,1.1,k)
    tufts(1100,f,(-19,19),(-9,14),lambda x,y:min(L(x,y,P1),L(x,y,P2))<2.5 or(-10.5<x<-3 and -4<y<1.5))
def g5():   # the club's store: a crate of balls, a shared shelf, old trophies high up
    window(0,10.4,4.,3.2)
    for z in(3.,6.2,9.4): box(-9.4,5.5,z,11.,2.6,.26,wood,bev=.05)
    [box(-9.4+a*5.3,5.5,5.6,.3,2.4,11.2,wood2,bev=.03) for a in(-1,1)]
    old=T('oldg','#B79B5C',.45,metal=.7); [trophy(-13.4+k*2.,5.4,9.52,.9+.12*(k%2),old if k%2 else T('olds','#A9B0B3',.4,metal=.7)) for k in range(5)]
    tw=[T('t%d'%k,c,.95) for k,c in enumerate(('#F2EBDA','#7FB3C8','#E3A06A'))]; [[box(-13.+k*2.1,5.3,6.45+j*.34,1.7,1.7,.32,tw[(k+j)%3],bev=.1,seg=3) for j in range(4+k%2)] for k in range(4)]
    [(box(-13.+k*2.5,5.2,3.85,2.,1.8,1.4,(navy,green,redm,amber)[k],bev=.08),box(-13.+k*2.5,4.27,3.9,1.1,.03,.6,cream)) for k in range(4)]; box(-9.4,4.15,3.,3.2,.06,.62,cream,bev=.03); label('SHARED',-9.4,4.1,2.98,.48)
    # the ball crate
    X=1.6; [box(X,1.6+s*1.8,.5+k*.95,7.,.18,.8,wood,bev=.04) for s in(-1,1) for k in range(3)]; [box(X+s*3.5,1.6,.5+k*.95,.18,3.6,.8,wood,bev=.04) for s in(-1,1) for k in range(3)]; [box(X+a*3.45,1.6+b*1.78,1.5,.34,.34,3.05,wood2,bev=.03) for a in(-1,1) for b in(-1,1)]; box(X,1.6,2.2,6.8,3.4,.1,wood2); box(X,-.32,1.55,3.2,.06,1.,cream,bev=.03); label('BALLS',X,-.38,1.52,.72)
    pal=[white,white,white,amber,T('bo','#EE8A5B',.45)]
    for k in range(210): a=k*2.4; r=math.sqrt((k%105+.5)/105); ball(X+math.cos(a)*r*3.1,1.6+math.sin(a)*r*1.5,2.55+(1.5 if k>=105 else .5)*(1-r)*.9+.1*(k%3),.3,pal[(k*7)%5])
    # disks in a rack, ladder, bags
    box(11.,5.6,2.6,7.4,2.6,.26,wood,bev=.05); box(11.,5.6,6.,7.4,2.6,.26,wood,bev=.05); [box(11.+a*3.6,5.6,4.4,.3,2.4,8.8,wood2,bev=.03) for a in(-1,1)]; [server(9.+k*2.1,5.4,2.75,.62,3,'ggbg') for k in range(3)]; binders(8.1,5.4,6.13,12); carton(9.4,5.4,0,2.8,2.,1.8); carton(12.6,5.3,0,2.6,2.,2.1)
    bag(8.2,.6,0,green,.95,.1); bucket(12.,.4,0,16,redm); [club((13.6+k*.5,6.,9.),(13.4+k*.5,6.3,13.),('putter','iron')[k%2]) for k in range(0)]
    [rod((-5.2+s*.8,1.6,0),(-5.2+s*.6,4.2,9.),.1,amber) for s in(-1,1)]; [rod((-5.95+.02*k,1.6+k*.29,1.+k),(-4.45-.02*k,1.6+k*.29,1.+k),.08,amber) for k in range(8)]; box(-13.4,.8,.9,2.4,1.9,1.8,card,bev=.05); box(-13.4,.8,1.81,.3,1.92,.03,T('tape','#E3CFA4',.5))
def g6():   # a club entrance: a card reader, a camera, a key cabinet and a barrier
    w1=T('wst','#D9CDB6',.9,mixn=(lin('#CBBDA2'),1.2)); w2=T('wtrim','#5B6B62',.7); f=lambda x,y:hill(x,y) if y>9 else 0
    c=lambda x,y: mixc('#CFC4AC','#C1B498',.5+float(fbm(np.array(x*1.2),np.array(y*1.2),2))) if y<60 and abs(x-6.5-max(0,y-14)*.12)<4.2*max(.2,1-max(0,y)/55) or y>-2 and y<4 and x<4 else grass(x,y); ground(f,c)
    # wall of the building with a door
    box(-7.4,5.,5.4,19.,.8,10.8,w1); [box(-16.4+k*1.9,4.55,1.1,1.8,.14,2.1,w2,bev=.05) for k in range(10)]; box(-7.4,4.4,10.9,19.6,1.4,.5,w2,bev=.06); box(-7.4,3.9,9.6,8.4,2.2,.24,T('awn','#2F7A4A',.8),None,.05).rotation_euler=(-.3,0,0)
    box(-5.4,4.5,3.9,4.4,.3,7.6,white,bev=.05); box(-5.4,4.32,3.8,3.8,.16,7.,navy,bev=.06); box(-5.4,4.22,5.4,2.4,.06,2.6,gl('dw','#CFE6EE',.5),bev=.03); rod((-4.,4.,3.2),(-4.,4.,4.4),.08,brass); box(-5.4,2.6,.1,5.,2.6,.2,stone,bev=.05); box(-5.4,2.4,.23,3.4,1.5,.06,T('mat','#6E5B43',.95))
    # card reader with a light, and a hand-held card on a cord
    box(-1.7,4.4,4.,1.4,.36,2.2,rubber,bev=.12,seg=3); box(-1.7,4.2,4.45,.95,.03,.7,uib); [ball(-2.+k*.3,4.2,3.75,.07,led('gag'[k])) for k in range(3)]; box(-1.7,4.18,3.3,1.,.05,.1,chrome); q=box(-1.7,3.95,2.95,.95,.04,.62,cream,None,.02); box(-1.95,3.92,2.98,.3,.02,.36,FIVE[1]); box(-1.5,3.92,3.05,.4,.02,.06,ink)
    # camera
    box(1.,4.4,9.,.5,.3,.7,white,bev=.05); rod((1.,4.3,9.),(1.,3.4,8.8),.1,white); E=empty((1.,3.1,8.75)); E.rotation_euler=(.35,0,.5); box(0,0,0,.8,1.7,.75,white,E,bev=.12,seg=3); rod((0,-.8,0),(0,-1.05,0),.3,rubber,E,22); ball(.28,-.86,.26,.06,led('r'),E)
    # key cabinet
    box(-11.6,4.4,5.2,5.6,.5,4.8,wood,bev=.08); box(-11.6,4.12,5.2,5.,.06,4.2,T('felt','#2C4A3E',.95)); cs=(redm,amber,FIVE[1],white,green)
    for r in range(3):
        for k in range(5): x=-13.6+k; z=6.75-r*1.35; rod((x,4.1,z),(x,3.88,z),.05,brass); ring(x,z-.16,.13,.025,brass,None,3.9); (box(x,3.88,z-.48,.34,.06,.42,cs[(k+r)%5],bev=.03),rod((x+.0,3.88,z-.7),(x,3.88,z-1.05),.03,brass)) if (k,r)!=(3,1) else 0
    label('KEYS',-11.6,4.05,7.3,.42,cream) if 0 else 0; box(-11.6,4.3,8.,2.2,.1,.6,cream,bev=.03); label('KEYS',-11.6,4.23,7.98,.44)
    # barrier over the cart path
    box(3.2,-.6,1.1,1.,1.,2.2,amber,bev=.08); box(3.2,-1.12,1.55,.5,.04,.55,rubber); ball(3.2,-.6,2.4,.2,led('a')); [box(3.7+.45+k*.9,-.6,1.95,.9,.22,.32,(redm,white)[k%2],bev=.02) for k in range(9)]; box(11.9,-.6,.9,.34,.34,1.8,rubber,bev=.03); fence(12.4,20,-.4)
    pin_flag(10.4,24,f(10.4,24),7,redm,1.3); cart(7.2,9.,f(7,9),2.4,white,.95); bush(-15.4,1.6,0,1.25,0); pot_plant(-8.6,2.,0,1.15); pot_plant(-2.3,2.4,0,1.) if 0 else pot_plant(1.4,2.6,0,1.05); tufts(900,f,(-19,19),(-10,16),lambda x,y:abs(x-6.5)<4.4 or x<4 and y>-2.2)
def g7():   # an office wall: a rule book on a chain, a locked small gate, labelled keys, a clock
    window(-12.2,9.4,4.6,4.4)
    ring(-6.2,10.6,1.35,.16,rubber,None,6.7); rod((-6.2,6.85,10.6),(-6.2,6.7,10.6),1.32,cream,None,48); [box(-6.2+1.08*math.sin(k*math.pi/6),6.66,10.6+1.08*math.cos(k*math.pi/6),.09,.03,.2 if k%3 else .32,ink,None,0) for k in range(12)]; rod((-6.2,6.6,10.6),(-5.65,6.6,11.05),.05,ink); rod((-6.2,6.58,10.6),(-6.5,6.58,11.5),.035,redm); ball(-6.2,6.56,10.6,.09,brass)
    # key board
    box(1.6,6.6,9.,9.4,.3,5.,wood2,bev=.08); box(1.6,6.42,9.,8.8,.1,4.4,T('felt','#2C4A3E',.95)); cs=(redm,amber,FIVE[1])
    for r in range(3):
        for k in range(7): x=-2.1+k*1.23; z=10.75-r*1.42; rod((x,6.35,z),(x,6.1,z),.05,brass); ring(x,z-.18,.15,.03,brass,None,6.12); box(x,6.1,z-.58,.62,.06,.5,cs[(k//3 if r else k%3)%3],bev=.04); box(x,6.06,z-.58,.42,.02,.2,cream); rod((x+.24,6.12,z-.2),(x+.34,6.12,z-1.),.035,brass)
    # book of rules on a stand with a chain
    X=-9.4; box(X,3.,1.9,1.1,1.1,3.8,wood2,bev=.06); box(X,3.,.15,3.,2.4,.3,wood2,bev=.05); E=empty((X,2.4,4.2)); E.rotation_euler=(.55,0,0); box(0,0,0,5.,3.2,.2,wood,E,bev=.05); box(0,-1.5,.2,5.,.16,.3,wood,E,bev=.03); [box(s*1.13,.05,.22,2.2,2.7,.22,cream,E,bev=.05) for s in(-1,1)]; box(0,.05,.14,4.7,2.85,.08,redm,E,bev=.03); [[box(s*1.13-(.2 if k%3==2 else 0),.95-k*.36,.345,1.7-(.4 if k%3==2 else 0),.09,.02,ink if k else redm,E) for k in range(6)] for s in(-1,1)]
    box(-5.4,6.85,2.7,.7,.14,.7,brass,bev=.05); P=[(X+2.4,2.,3.8),(X+3.1,2.4,2.2),(X+3.5,4.2,1.7),(X+4.,6.7,2.6)]; [[ball(*(V(a).lerp(V(b),j/9)),.11,chrome,None,(1,.6,1.2)) for j in range(10)] for a,b in zip(P,P[1:])]
    # small gate with a lock
    gx=10.6; [box(gx+s*3.1,2.4,2.5,.5,.5,5.,white,bev=.05) for s in(-1,1)]; [ball(gx+s*3.1,2.4,5.2,.36,gold) for s in(-1,1)]; [box(gx-2.4+k*.8,2.4,2.3,.4,.14,3.6+.3*math.sin(math.pi*k/6),white,bev=.05) for k in range(7)]; [box(gx,2.52,z,5.7,.12,.3,white,bev=.03) for z in(1.2,3.4)]
    lx=gx+2.4; box(lx-.1,2.1,2.35,1.3,.45,1.1,gold,bev=.12,seg=3); wire([(lx-.1+.4*math.cos(math.pi*t/10),2.1,2.85+.75*math.sin(math.pi*t/10)) for t in range(11)],chrome,.1); ball(lx-.1,1.86,2.45,.13,rubber,None,(1,.3,1)); box(lx-.1,1.86,2.25,.09,.04,.32,rubber)
    # desk with bills and a small till
    desk(1.4,9.6,3.7,1.6,3.,None,1); sheet(-1.4,1.2,3.75,cream,.1); sheet(.2,1.3,3.76,cream,-.12); box(3.6,1.7,3.95,1.5,1.9,.36,rubber,bev=.08); box(3.6,2.35,4.2,1.2,.4,.2,uig); [box(3.15+a*.3,1.1+b*.3,4.16,.22,.22,.07,(cream,amber)[a==3],bev=.02) for a in range(4) for b in range(4)]; mug(5.3,1.7,3.7,navy); binders(-3.1,2.4,3.7,3) if 0 else 0; pot_plant(6.4,5.4,0,1.); rug(-2.,-1.8,8.,3.,T('q1','#33507A',.95),T('q2','#E2D9C4',.95)); shelf(12.6,7.2,6.4,6.2) or binders(10.2,6.1,7.32,8); trophy(14.7,6.,7.32,.85)
def g8():   # two courses with the same kind of holes, and signs in two colours
    G_=[(-12,9,4.2,2.8),(12,9,4.2,2.8),(-17,-4,3,2),(17,-4,3,2)]; P_=[(-8.4,.4,2.4,2.6),(8.4,.4,2.4,2.6)]; B_=[(-16.6,7,1.4,1.),(16.6,7,1.4,1.),(-8.,10.6,1.3,.9),(8.,10.6,1.3,.9)]
    f,c=_course(G_,P_,B_,[[(0,-30),(0,-3)],[(0,-3),(-4.4,3.6),(-11.,5.4)],[(0,-3),(4.4,3.6),(11.,5.4)]]); ground(f,c); water(P_)
    org,blu=T('or','#E07B2A',.55),T('bl','#2468A8',.55)
    for s,k,rf in((-1,org,'#C9661C'),(1,blu,'#235C94')):
        pin_flag(s*12,9,f(s*12,9),5.8,k,1.35); pin_flag(s*17,-4,f(s*17,-4),3.2,k,.8); clubhouse(s*6.2,15.,f(s*6.2,15.)-.1,.78,'#F1E7D2',rf); cart(s*13.,2.4,f(s*13,2.4),.3 if s<0 else 2.84,k,.5)
        for (x,y,n) in((s*14.2,-1.6,'1'),(s*5.6,6.4,'2'),(s*18.4,4.6,'3')): z=f(x,y); [rod((x+a*.8,y,z-.2),(x+a*.8,y,z+1.6),.09,wood2) for a in(-1,1)]; box(x,y-.05,z+1.7,2.3,.16,1.3,k,bev=.05); label(n,x,y-.18,z+1.66,1.,white)
    # signpost with a map in the middle
    z=f(0,-4); rod((0,-3.6,z-.2),(0,-3.6,z+7.2),.2,wood2); ball(0,-3.6,z+7.3,.28,gold)
    for s,k,h in((-1,org,6.2),(1,blu,5.)): plate([(0,-.6),(s*3.1,-.6),(s*3.9,0),(s*3.1,.6),(0,.6)][::s],s*.1,-3.85,z+h,.18,k); label('18 HOLES',s*1.75,-4.,z+h-.04,.56,white)
    box(0,-4.1,z+2.4,4.4,.2,2.9,wood,bev=.06); box(0,-4.22,z+2.4,4.,.04,2.5,cream); [(plate([(.8*math.cos(t)*(1+.2*math.sin(3*t)),.85*math.sin(t)) for t in np.linspace(0,6.283,24,endpoint=False)],s*.98,-4.26,z+2.45,.02,T('mg','#8FBF6E',.8),None,0),disc(s*.75,-4.29,z+2.1,.22,T('mw','#5FA7C8',.6),.02),rod((s*1.25,-4.3,z+2.5),(s*1.25,-4.3,z+3.2),.03,ink),plate([(0,0),(.45,-.15),(0,-.32)],s*1.25,-4.31,z+3.2,.02,k,None,0)) for s,k in((-1,org),(1,blu))]
    fence(-1.2,1.2,19,1.4,f) if 0 else 0; [bush(0+.4*math.sin(k),6+k*2.6,f(0,6+k*2.6),1.1,k) for k in range(5)]; [bush(s*2.6,-3.8,f(s*2.6,-3.8),.7,k) for k,s in enumerate((-1,1))]
    bad=lambda x,y:any(((x-a)/(c_+1.3))**2+((y-b)/(d+1.3))**2<1 for a,b,c_,d in G_+P_+B_) or abs(x)<6 and y<9 or any(abs(x-s*6.2)<5 and 10<y<19 for s in(-1,1)) or -6<y<7 and abs(x)<15
    n=0
    for t in range(900):
        x,y=RND.uniform(1.5,34),RND.uniform(-12,40)
        if bad(x,y) or y<18 and RND.random()<.55: continue
        for s in(-1,1): (pinet if t%5<3 else oak)(s*x,y,f(s*x,y),2.7+(t%7)*.25,t)
        n+=1
        if n>58: break
    tufts(700,f,(-26,26),(-14,16),lambda x,y:any(((x-a)/c_)**2+((y-b)/d)**2<1.2 for a,b,c_,d in G_+P_+B_) or abs(x)<1)
# ---------- story pictures ----------
def g12():   # the club's front desk: a tablet with an empty booking page, bags lined up
    window(-11.4,9.,6.2,5.); box(2.4,6.75,10.,7.,.25,1.5,wood2,bev=.06); box(2.4,6.6,10.,6.6,.06,1.15,cream,bev=.03); label('WELCOME',2.4,6.55,9.94,1.)
    counter('FRONT DESK',T('body','#2C5364',.7),T('pan','#38647A',.7),x=2.4,w=11.)
    E=empty((1.6,1.5,3.82)); E.rotation_euler=(-.32,0,0); box(0,0,1.45,4.4,.18,3.,rubber,E,bev=.12,seg=3); box(0,-.1,1.45,4.05,.02,2.65,gl('scr','#F3F8FA',.75),E); box(0,-.12,2.55,4.05,.02,.45,uib,E); [box(-1.4+c*.93,-.12,2.1-r*.52,.8,.02,.4,gl('cell','#BFD0DA',.45),E,bev=.02) for c in range(4) for r in range(4)]; box(1.6,2.9,4.,1.4,.8,.5,rubber,bev=.06)
    bell(5.4,1.5); binder(-1.9,2.2,3.76,FIVE[1]); binder(-1.45,2.2,3.76,FIVE[0],1.7); pot_plant(14.,4.6,0,1.35)
    for k in range(4): x=6.8+(k%2)*.0; 
    [(ball(6.8,1.7,3.95,.0001,ink))]; [sheet(6.9,1.4,3.77+.02*k,cream,.05*k) for k in range(3)]
    for k,(c,t) in enumerate(((navy,white),(redm,white),(green,amber),(T('pur','#5E4A86',.6),white))): bag(-13.9+k*2.75,1.5+.25*(k%2),0,c,1.02,.05,5+k%2,False,0,t)
    for r in range(2):
        for k in range(4): x=9.6+k*1.35; z=9.6-r*2.2; box(x,6.7,z,1.15,.3,1.9,wood,bev=.04); box(x,6.53,z,.95,.02,1.7,T('felt','#2C4A3E',.95)); rod((x,6.5,z+.45),(x,6.35,z+.45),.05,brass); (ring(x,z+.25,.14,.03,brass,None,6.38),box(x,6.38,z-.25,.36,.06,.6,(redm,amber,FIVE[1],green)[k],bev=.03)) if (r,k)!=(1,2) else 0
    trophy(12.,5.9,0.,.001) if 0 else 0; rug(-2.,-1.9,9.,3.,T('r1','#7A2F2A',.95),T('r2','#E6D8B8',.95)); shoes(9.6,1.2)
def g13():   # a tournament tent with an empty scoreboard, a laptop and trophies
    f=lambda x,y:hill(x,y)*.8; ground(f,lambda x,y:grass(x,y)); cv=T('canvas','#F4F0E4',.9); cs=T('stripe','#2F7A4A',.85)
    for x in(-14.6,14.6): [rod((x,y,0),(x,y,9.6),.16,wood2) for y in(-1.,9.)]
    n=22; W=31.4
    for k in range(n):   # striped roof and the scalloped edge
        a,b=-W/2+k*W/n,-W/2+(k+1)*W/n; m=cs if k%2 else cv; obj(mesh('tent%d'%k,[(a,-1.6,9.4),(b,-1.6,9.4),(b,4.,13.4),(a,4.,13.4),(b,9.6,9.4),(a,9.6,9.4)],[(0,1,2,3),(3,2,4,5)],m)); box((a+b)/2,-1.66,8.95,b-a-.02,.08,.95,m); rod(((a+b)/2,-1.68,8.5),((a+b)/2,-1.6,8.5),(b-a)/2-.01,m,None,20)
    for k in range(n): a=-W/2+(k+.5)*W/n; box(a,9.4,4.7,W/n-.03,.1,9.4,cv if k%2 else T('canvas2','#E9E3D2',.9),bev=.02) if abs(a)>7.6 else 0
    [light((x,1.5,8.6),e,.8,'#FFE9C4') for x,e in((-9,520),(0,420),(9.5,520))]; light((0,-3.,6.5),300,1.5,'#FFF3E0')
    # scoreboard: switched on, no scores
    [rod((x,6.4,0),(x,6.4,3.4),.2,rubber) for x in(-4.2,4.2)]; box(0,6.4,5.4,11.4,.5,5.2,rubber,bev=.12); box(0,6.1,5.4,10.8,.04,4.6,gl('sb','#1B4262',.9)); box(0,6.06,7.25,10.8,.04,.85,uib); label('LEADERBOARD',0,6.,7.16,.55,gl('lbw','#FFFFFF',1.))
    for r in range(4): z=6.3-r*.86; box(-4.6,6.06,z,.62,.03,.62,gl('sc1','#E0962B',.8),bev=.03); label(str(r+1),-4.6,6.02,z-.02,.42,white); box(-1.6,6.06,z,4.6,.03,.62,gl('sc2','#5B93BC',.9),bev=.03); [box(2.+k*1.1,6.06,z,.9,.03,.62,gl('sc2','#5B93BC',.9),bev=.03) for k in range(3)]
    # tables
    cl=T('cloth','#F0ECDF',.9); box(-9.6,2.2,1.75,8.,2.8,3.5,cl,bev=.08); [box(-13.2+k*.8,.76,1.7,.42,.06,3.3,T('cloth2','#E2DCCB',.9),bev=.02) for k in range(10)]; laptop2(-10.9,1.9,3.5,lambda P:row_ui(P,[(0,1.75,2.6,.24,uib)]+[(0,1.38-.3*k,2.4,.16,uik) for k in range(4)])); mug(-8.1,1.6,3.5,navy); box(-6.9,2.,3.95,.9,.9,.9,rubber,bev=.08); [sag((-9.3,2.7,3.6),(-5.4,6.4,3.6),1.6,rubber,.05)]
    box(9.8,2.2,1.55,8.,2.8,3.1,navy,bev=.08); box(9.8,2.2,3.15,8.3,3.,.14,wood,bev=.04); trophy(9.8,2.2,3.22,1.5); trophy(7.2,2.1,3.22,1.1,T('olds','#C3CACD',.3,metal=.8)); trophy(12.4,2.1,3.22,1.05,T('bronze','#B5743A',.35,metal=.8)); [gball(8.5+k*.45,1.2,3.22,.18) for k in range(2)]
    [sag((-14.6+k*7.3,-1.1,9.2),(-7.3+k*7.3,-1.1,9.2),1.,rubber,.03) for k in range(4)]; [ball(-14.6+k*1.46,-1.1,9.1-1.*math.sin(math.pi*((k%5)/5)),.14,gl('fairy','#FFE2A0',2.)) for k in range(21)]
    for x,h in((-3.4,0),(0,.3),(3.4,0)): [(box(x+a*.8,-.4+b*.7,.7,.12,.12,1.4,wood2)) for a in(-1,1) for b in(-1,1)]; box(x,-.4,1.45,1.9,1.7,.16,wood,bev=.04); box(x,.4,2.4,1.9,.14,1.5,wood,bev=.05)
    bag(14.4,-1.6,0,redm,.85,.05,5) if 0 else 0; bag(-4.6,2.6,0,green,.9,.06,5); bush(-17.4,1.,0,1.2); bush(17.4,1.,0,1.2,1); tufts(700,f,(-19,19),(-9,14),lambda x,y:abs(x)<14 and y>-.4)
def g14():   # the office at night: network cabinet, laptop, and a barrier outside
    window(4.6,8.6,9.4,6.4,True); y=6.62; [box(2.4+k*.55,y,6.9,.55,.04,.26,(redm,white)[k%2]) for k in range(9)]; box(1.95,y,6.55,.45,.05,1.5,amber,bev=.03); ball(1.95,y,7.4,.12,led('r')); box(7.5,y,6.45,.2,.05,1.2,rubber)
    box(-10.6,4.6,5.1,5.,3.4,10.2,rubber,bev=.12); box(-10.6,2.95,5.1,4.4,.1,9.6,T('ins','#1A2126',.6)); 
    for k in range(9):
        z=1.1+k*.98; box(-10.6,2.85,z,4.1,.1,.78,T('unit','#3A464E',.5,metal=.3),bev=.04)
        if k%3==1: [box(-12.3+j*.42,2.78,z,.28,.04,.3,dark,bev=.02) for j in range(9)]; [sag((-12.3+j*.42,2.74,z),(-12.1+((j*3)%8)*.45,2.74,z+(.98 if j%2 else -.98)),.35,(FIVE[1],amber,redm,green)[j%4],.05,8) for j in range(0,9,1)]
        else: [box(-12.2+j*.18,2.78,z,.08,.03,.5,dark) for j in range(12)]; [ball(-9.6+j*.26,2.76,z+.12,.07,led('ggagb'[(j+k)%5])) for j in range(5)]
    light((-10.6,1.4,5.),160,.8,'#8FE0B0'); desk(4.6,11.,3.7,1.6,3.2); laptop2(2.6,1.5,3.7,lambda P:row_ui(P,[(0,1.75,2.6,.24,uib),(-.85,1.05,.8,.5,uig),(.85,1.05,.8,.5,uiy),(0,1.05,.7,.06,uik),(0,.4,2.4,.2,uik)])); mug(5.2,1.4,3.7,redm); rod((8.4,2.,3.7),(8.4,2.,3.82),.6,rubber,None,24); wire([(8.4,2.,3.8),(8.9,2.,5.4),(7.8,1.7,6.5)],brass,.07); rod((7.8,1.7,6.55),(7.4,1.5,6.),.18,redm,r2=.6,seg=24); ball(7.45,1.5,6.,.24,gl('bulb','#FFD591',3.)); light((7.2,1.1,5.4),240,.4); binders(9.4,2.,3.7,2); sheet(6.7,1.2,3.74,cream,.2)
    box(14.,4.6,2.,1.,1.,.0001,wood) if 0 else 0; bag(13.2,3.2,0,navy,1.05,.06,6); trophy(-4.6,5.9,6.6,.95); shelf(-4.6,6.6,4.,6.2); binders(-6.1,6.1,6.72,2); box(-4.9,6.7,11.,2.6,.2,1.9,wood,bev=.05); box(-4.9,6.58,11.,2.2,.04,1.5,T('ph','#6FA653',.7)); plate([(0,0),(.6,-.2),(0,-.4)],-4.9,6.52,11.5,.02,redm,None,0); rod((-4.9,6.52,10.5),(-4.9,6.52,11.5),.03,white); rug(-2.4,-1.8,9.,3.,T('n1','#7A3A2F',.95),T('n2','#D9CDB4',.95)); pot_plant(-5.4,4.4,0,1.)
def g15():   # a photo studio's cellar: old hard disks, boxes, a camera, a puddle
    for z in(.9,3.9,6.9,9.6): box(-7.4,5.6,z,15.,2.6,.26,wood,bev=.05)
    [box(-7.4+a*7.3,5.6,5.2,.3,2.4,10.2,wood2,bev=.03) for a in(-1,0,1)]
    dk=T('hd','#59656D',.4,metal=.6); 
    for k in range(9): x=-14.+k*1.6; x+=.4 if x>-7.6 else 0; (box(x,5.,4.95,1.2,1.5,1.7,dk if k%3 else T('hd2','#2F383E',.5),bev=.08),box(x,4.23,5.25,.85,.03,.6,cream),ball(x-.35,4.22,4.4,.06,led('ag'[k%2])),box(x+.2,4.22,4.4,.4,.02,.06,chrome)) if k!=4 else 0
    for k,(x,w,h) in enumerate(((-13.,2.4,1.8),(-10.2,2.2,1.5),(-5.4,2.6,1.9),(-2.4,2.2,1.6))): box(x,5.3,7.03+h/2,w,1.8,h,card,bev=.05); box(x,4.38,7.03+h/2,1.2,.03,.6,cream); box(x,5.3,7.04+h,.3,1.82,.03,T('tape','#E3CFA4',.5))
    for k in range(4): x=-13.2+k*1.; rod((x,5.2,9.74),(x,5.2,10.9),.4,(redm,amber,navy,green)[k],None,24); rod((x,5.2,10.9),(x,5.2,11.05),.42,rubber,None,24)
    binders(-6.4,5.2,9.74,11); [carton(-13.+k*3.,5.3,1.,2.4,1.9,1.7) for k in range(2)]; [carton(-5.4+k*2.9,5.3,1.,2.4,1.9,1.5) for k in range(2)]
    # table with a camera and prints
    desk(8.4,10.4,3.7,2.,3.2,None,1); b=rubber; box(6.6,1.7,4.45,2.3,1.1,1.5,b,bev=.16,seg=3); box(6.6,1.7,5.35,.9,.8,.45,b,bev=.1); rod((6.6,1.2,4.45),(6.6,.35,4.45),.58,T('lens','#3A434A',.4),None,32); rod((6.6,.36,4.45),(6.6,.3,4.45),.46,T('lg','#2C5F8C',.08),None,32); ring(6.6,4.45,.58,.05,chrome,None,.33); box(5.7,1.7,5.25,.4,.4,.14,redm,bev=.04); box(7.4,1.12,4.9,.4,.03,.25,cream)
    for k,c in enumerate(('#7FB3C8','#E3A06A','#6FA653')): q=empty((9.2+k*1.1,1.2+.15*k,3.74),(-.2,.1,.35)[k]); box(0,0,.02,1.2,1.5,.03,white,q); box(0,.12,.04,1.,1.,.02,T('pr%d'%k,c,.5),q)
    box(12.6,2.2,4.1,1.3,1.4,.8,dk,bev=.08); [rod((9.8+a,5.8,0),(10.6,5.8,6.8),.07,rubber) for a in(-.8,1.6)]; box(10.6,5.6,8.3,3.2,.7,2.6,b,bev=.1); box(10.6,5.2,8.3,2.8,.05,2.2,gl('soft','#FFF6E0',1.1),bev=.05); light((10.4,4.,8.2),260,1.)
    # pipe, drops and the puddle
    pc=T('pipe','#8D6B4A',.4,metal=.6); rod((-19,6.6,12.6),(3.4,6.6,12.6),.28,pc,None,20); ball(3.4,6.6,12.6,.34,pc); rod((3.4,6.6,12.6),(3.4,6.6,0),.28,pc,None,20); [rod((3.4,6.6,z),(3.4,6.6,z+.3),.36,T('pipe2','#6E5238',.5,metal=.5),None,20) for z in(3.,8.,11.4)]
    wm=T('puddle','#5E93AE',.03); obj(mesh('pud',[(1.2+math.cos(t)*(3.+.4*math.sin(3*t)),.6+math.sin(t)*(1.5+.25*math.sin(2*t+1)),.05) for t in np.linspace(0,6.283,60,endpoint=False)],[tuple(range(60))],wm)); [ball(3.3-.05*k,5.9,2.4-k*.8,.09,wm,None,(1,1,1.5)) for k in range(3)]; obj(mesh('pud2',[(3.2+math.cos(t)*1.1,4.+math.sin(t)*2.2,.045) for t in np.linspace(0,6.283,40,endpoint=False)],[tuple(range(40))],wm))
def g16():   # first day at the IT desk: a welcome card, a new laptop, a visitor badge, a plant
    window(-10.,9.2,6.4,5.); box(4.6,6.7,9.8,8.,.25,4.2,wood,bev=.06); box(4.6,6.55,9.8,7.5,.05,3.7,T('cork','#C59B66',.95,mixn=(lin('#B48952'),14.)))
    for k,(a,b,c) in enumerate(((2.2,10.6,cream),(4.2,10.4,FIVE[2]),(6.4,10.7,cream),(2.8,8.9,FIVE[1]),(5.2,8.8,cream),(7.1,9.,green))): box(a,6.5,b,1.5,.03,1.2,c,bev=.02); ball(a,6.45,b+.5,.08,redm); [box(a-.1*(j==2),6.47,b+.2-j*.25,1.1-.3*(j==2),.02,.06,ink if c is cream else cream) for j in range(3)]
    desk(1.6,19.,3.7,1.6,3.6); laptop2(1.,1.5,3.7,lambda P:(row_ui(P,[(0,1.05,2.86,1.86,gl('scb','#2C5F8C',.6)),(0,.55,1.5,.22,white),(0,.55,1.4,.14,cream)]),disc(0,-.12,1.25,.42,white,.02) if 0 else 0),0,False,1.2); q=ball(0,0,0,.0001,ink)
    # welcome card, stands folded
    for s in(-1,1): o=box(-4.6,1.2+s*.42,4.72,3.2,.06,2.1,cream if s<0 else white,bev=.02); o.rotation_euler=(-s*.38,0,0)
    o=empty((-4.6,.7,4.72)); o.rotation_euler=(.38,0,0); label('WELCOME',-4.6,.66,4.75,.52,redm,0,False,-.38) if 0 else label('WELCOME',-4.6,.55,4.72,.54,redm)
    # visitor badge with a cord
    E=empty((5.2,.7,4.5)); E.rotation_euler=(-.2,0,0); box(0,0,0,2.3,.1,1.6,white,E,bev=.06); box(0,-.06,.52,2.3,.03,.5,redm,E); box(-.65,-.07,-.25,.7,.03,.75,uik,E); ball(-.65,-.09,-.12,.17,FIVE[1],E,(1,.2,1)); box(-.65,-.09,-.45,.5,.03,.22,FIVE[1],E,bev=.05); [box(.45,-.07,-.1-.28*k,.95,.03,.1,ink,E) for k in range(2)]; label('VISITOR',5.2,.5,4.98,.36,white); box(5.2,1.,3.8,1.6,.7,.2,wood2,bev=.04); wire([(5.1,1.5,3.78),(5.6,2.1,3.78),(6.8,2.3,3.78),(7.3,1.7,3.78),(6.6,1.2,3.78),(6.2,1.5,3.78)],FIVE[1],.06)
    mug(-1.9,1.7,3.7,navy); pot_plant(9.2,2.,3.7,.62); binders(7.6,2.6,3.7,2) if 0 else 0; carton(-12.8,2.2,0,3.2,2.4,2.2); box(-12.8,1.,1.2,1.6,.03,.8,cream); 
    # swivel chair
    rod((13.4,2.2,.5),(13.4,2.2,2.),.12,chrome); [rod((13.4,2.2,.45),(13.4+1.1*math.cos(a),2.2+1.1*math.sin(a),.25),.09,rubber) for a in np.linspace(0,6.28,6)[:5]]; box(13.4,2.2,2.2,2.2,2.,.4,navy,bev=.16,seg=3); box(13.4,3.2,4.,2.1,.35,2.4,navy,bev=.16,seg=3); bag(-15.2,4.6,0,redm,1.,.05,5) if 0 else 0; rug(1.,-1.9,10.,3.,T('m1','#2F6B57',.95),T('m2','#E6DCC2',.95)); trophy(12.8,6.,7.32,.8); shelf(13.2,7.2,4.4,6.2)
def g17():   # a travel agency desk with a very long bill
    box(-10.4,6.7,9.4,8.6,.25,5.6,wood2,bev=.06); box(-10.4,6.55,9.4,8.1,.05,5.1,T('sea','#A9D0E2',.8))
    for k,(a,b,p) in enumerate(((-12.8,10.3,[(-1.1,.7),(.7,.8),(.9,.1),(.1,-.5),(-.4,-.9),(-.9,0)]),(-11.7,8.2,[(-.4,.7),(.5,.5),(.3,-.3),(-.1,-1.),(-.4,-.2)]),(-9.7,10.4,[(-.7,.6),(.5,.7),(.7,.1),(-.5,-.1)]),(-9.5,8.7,[(-.7,.8),(.6,.7),(.7,.1),(.1,-1.),(-.3,-.2),(-.8,.2)]),(-7.7,10.1,[(-1.1,.7),(.9,.9),(1.2,.2),(.3,-.7),(-.5,-.2)]),(-7.2,7.8,[(-.6,.3),(.5,.4),(.6,-.3),(-.5,-.3)]))): plate(p[::-1],a,6.5,b,.03,(T('la','#8FBF6E',.8),T('lb','#E3B867',.8),T('lc','#D98E62',.8))[k%3],None,0)
    [ball(a,6.4,b,.13,redm) for a,b in((-12.6,10.5),(-9.6,10.6),(-7.5,10.),(-9.4,8.7))]; wire([(-12.6+3.*t/8,6.42,10.5+.1*t/8+.7*math.sin(math.pi*t/8)) for t in range(9)],redm,.03)
    for k,(x,c,d) in enumerate(((6.2,'#2F78B7','#F0BD3E'),(9.6,'#C8553C','#F4F0E4'),(13.,'#2F7A4A','#E9D7A6'))): box(x,6.75,9.8,2.9,.2,4.,wood,bev=.05); box(x,6.62,9.8,2.5,.04,3.6,T('ps%d'%k,c,.8)); disc(x+.4,6.57,10.6,.55,T('pd%d'%k,d,.7),.03); plate([(-1.2,-1.75),(1.2,-1.75),(1.2,-.7),(.4,-.1),(-.3,-.8),(-1.2,-.4)],x,6.55,9.8,.03,T('pe%d'%k,d,.7),None,0) if k!=1 else pin_flag(x-.2,6.5,8.2,1.9,white,.5)
    desk(.4,17.,3.7,1.8,3.6)
    # the bill: flat on the desk, over the edge and along the floor
    pw=T('paper','#FBF8EF',.85); P=[(3.4-.0,3.77),(1.2,3.78),(.2,3.79),(-.1,3.72),(-.22,3.4),(-.3,2.),(-.4,.7),(-.7,.2),(-1.4,.09),(-3.,.08),(-4.2,.12),(-4.9,.42),(-4.7,.85)]; W=1.35; v=[(x,y,z) for y,z in P for x in(-1.9-W,-1.9+W)]; o=obj(mesh('bill',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],pw,smooth=False)); sm=o.modifiers.new('s','SOLIDIFY'); sm.thickness=.03
    for z in np.arange(3.3,.7,-.3): k=round(z*10); y=-.24-(3.4-z)*.075; box(-2.4,y-.03,z,1.2,.02,.08,ink); box(-1.05,y-.03,z,.5,.02,.08,redm if k%2 else ink)
    [box(-2.4,-1.5-.42*k,.125,1.2,.1,.02,ink) for k in range(6)]; [box(-1.05,-1.5-.42*k,.125,.5,.1,.02,ink) for k in range(6)]; [box(-2.4,2.9-.38*k,3.81,1.2,.08,.02,ink) for k in range(6)]; [box(-1.05,2.9-.38*k,3.81,.5,.08,.02,redm) for k in range(6)]
    # globe
    gx=-6.2; rod((gx,1.9,3.7),(gx,1.9,3.85),.75,wood2,None,28); rod((gx,1.9,3.85),(gx,1.9,4.3),.1,brass); ball(gx,1.9,5.5,1.15,T('sea2','#4C94BC',.35)); [ball(gx+a,1.9+b,5.5+c,r,T('la2','#7DB95B',.6),None,(1,.5,.8)) for a,b,c,r in((-.4,-.82,.35,.5),(.45,-.86,-.2,.42),(-.1,-.9,-.62,.3),(.62,-.7,.5,.32))]; wire([(gx+1.32*math.cos(t),1.9,5.5+1.32*math.sin(t)) for t in np.linspace(-1.75,1.75,18)],brass,.06)
    # model plane on a stand
    E=empty((5.6,1.8,5.9),.25); E.rotation_euler=(.0,-.12,.25); rod((-1.5,0,0),(1.3,0,0),.34,white,E,24); ball(1.3,0,0,.34,white,E,(1.5,1,1)); rod((-1.5,0,0),(-2.3,0,.12),.34,white,E,24,.1); box(.1,0,-.08,.8,4.2,.09,uib,E,bev=.03); box(-2.05,0,.2,.45,1.5,.07,uib,E,bev=.02); box(-2.1,0,.6,.5,.08,.8,redm,E,bev=.03); [ball(-1.+k*.4,-.32,.1,.07,uib,E) for k in range(6)]; [rod((.0,s*1.,-.25),(.7,s*1.,-.25),.17,chrome,E,16) for s in(-1,1)]; rod((5.6,1.8,3.75),(5.6,1.8,5.6),.06,brass); rod((5.6,1.8,3.7),(5.6,1.8,3.82),.55,wood2,None,24)
    box(1.9,1.2,3.86,1.9,2.4,.32,rubber,bev=.08); box(1.9,2.,4.05,1.5,.5,.08,gl('lcd','#CFE0C2',.4)); [box(1.25+a*.43,1.45-b*.4,4.06,.32,.28,.1,(cream,amber)[a==3],bev=.03) for a in range(4) for b in range(4)]; mug(-4.2,1.,3.7,redm) if 0 else mug(3.9,1.2,3.7,navy); pot_plant(14.2,4.2,0,1.3)
    for k in range(2): s=(1.,.75)[k]; x=(-13.6,-11.4)[k]; box(x,2.4,1.6*s+.2,2.2*s,1.4,3.2*s,(T('su','#C8763C',.6),T('su2','#2C6E77',.6))[k],bev=.16,seg=3); [box(x+a*.6*s,1.68,1.6*s+.2,.14,.04,3.2*s,leather) for a in(-1,1)]; box(x,2.4,3.35*s+.25,.8,.2,.12,leather,bev=.03); [box(x+a*.45,2.4,3.2*s+.25,.1,.2,.25,leather) for a in(-1,1)]
def g18():   # golf cart workshop with a cart on a lift, tools, and one orange and one blue mug
    org,blu=T('or','#E07B2A',.55),T('bl','#2468A8',.55); st=T('lift','#3F5563',.5,metal=.4)
    [box(-7.4+a*4.4,4.4,4.4,.8,1.,8.8,amber,bev=.08) for a in(-1,1)]; [box(-7.4+a*4.4,4.2,.12,1.8,2.6,.24,st,bev=.04) for a in(-1,1)]; box(-7.4,4.4,8.9,9.6,.7,.5,amber,bev=.06); [box(-7.4+a*4.4,3.7,3.3,1.,.5,1.2,st,bev=.05) for a in(-1,1)]; [box(-7.4,b,3.25,8.4,.42,.3,st,bev=.04) for b in(2.6,.4)]; [rod((-7.4+a*4.4,3.6,3.25),(-7.4+a*4.1,.4,3.25),.16,st) for a in(-1,1)]
    cart(-7.4,1.5,3.4,0,white,1.02)
    box(6.4,6.7,9.4,15.,.2,5.2,wood,bev=.05); [box(-.6+k*.7+0,6.58,9.4,.03,.02,5.,wood2) for k in range(20)] if 0 else 0
    for k in range(5): spanner(.4+k*1.05,6.4,11.,.8+.12*k) if 0 else 0
    for k in range(6): x=.2+k*1.; h=1.5+.24*k; rod((x,6.45,11.4),(x,6.45,11.4-h),.1,chrome); ring(x,11.5,.22,.08,chrome,None,6.45); ring(x,11.4-h-.16,.2,.08,chrome,None,6.45)
    for k,c in enumerate((redm,amber,blu,green)): x=7.2+k*.95; rod((x,6.45,11.4),(x,6.45,10.3),.17,c); rod((x,6.45,10.3),(x,6.45,9.),.06,chrome)
    rod((12.1,6.45,11.5),(12.1,6.45,8.8),.12,wood2); box(12.1,6.45,11.4,1.3,.4,.5,rubber,bev=.06); ring(2.,8.1,.75,.2,rubber,None,6.4); ring(4.4,8.1,.75,.2,rubber,None,6.4); sag((6.4,6.4,8.4),(8.,6.4,8.4),.9,org,.09); [ball(x,6.4,8.4,.12,brass) for x in(6.4,8.)]
    for k in range(3): x=9.6+k*1.; rod((x,6.45,8.6),(x,6.45,7.6),.05,chrome); box(x,6.45,8.6,.5,.2,.2,redm,bev=.04)
    desk(7.6,13.6,3.7,2.,3.4,None,1); laptop2(6.,1.8,3.7,lambda P:row_ui(P,[(0,1.75,2.6,.24,uik),(0,1.25,2.3,.3,uik),(-.6,.65,1.1,.5,uiy),(.7,.65,1.1,.5,uig)])); mug(3.6,1.3,3.7,org); mug(8.8,1.3,3.7,blu); toolbox(12.2,-.8)
    ring(1.4,.75,.55,.26,rubber,None,.4); rod((1.4,.3,.75),(1.4,.5,.75),.36,chrome,None,20); [rod((.6,2.8,.35+k*.62),(.6,3.4,.35+k*.62),.7,rubber,None,28) for k in range(0)]; box(15.,4.8,1.2,1.7,1.7,2.4,redm,bev=.08); [box(15.,3.92,.5+k*.7,1.4,.05,.5,T('rd2','#983522',.55),bev=.03) for k in range(3)]; bucket(-14.6,.6,0,14,blu,.95); obj(mesh('oil',[(-6.+math.cos(t)*1.4,-.6+math.sin(t)*.7,.03) for t in np.linspace(0,6.283,30,endpoint=False)],[tuple(range(30))],T('oil','#3A3430',.25)))
