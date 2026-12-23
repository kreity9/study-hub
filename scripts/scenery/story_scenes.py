"""The place where each AI story happens, one function per module (scene 30 + module; scene33, Rosa's shop, is in workshop_scenes.py).
Same room, robot, lamps and camera as the workshop pictures. x goes left to right (-17 to 17 is in view), y goes away from you, z is height."""
import random
RND=random.Random(4)
def tint(name,c,r=.6,**k): return mat(name,lin(c),r,**k)
def paint(a,b,floor=None):   # wall and floor colours of this place
    for m,c in((wall,a),(wall2,b)): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*lin(c)[:3],1)
def tilt(x,y,z,rx=0,ry=0,rz=0): E=empty((x,y,z)); E.rotation_euler=(rx,ry,rz); return E
def counter(sign,body,panel,top=None,x=3.45,w=8.6,size=.7,paper=cream):   # the front desk with a name on it
    box(x,2.4,1.75,w,2.8,3.5,body,bev=.1); box(x,2.3,3.62,w+.6,3.4,.28,top or wood,bev=.06)
    n=round(w/1.45); [box(x-w/2+(k+.5)*w/n,.96,1.75,w/n-.16,.06,3.,panel,bev=.03) for k in range(n)]
    sw=.62*size*len(sign)+1.; box(x,.9,2.1,sw,.1,1.15,paper,bev=.05); label(sign,x,.82,2.08,size)
def laptop(x,y=1.5,z=3.76,rows=None):   # open, with a chat on the screen
    L=empty((x,y,z+.02),0.); box(0,0,.05,3.1,1.9,.12,steel,L,bev=.05); [box(-1.25+c*.28,-.5+r*.27,.13,.22,.2,.05,dark,L,bev=.02) for c in range(10) for r in range(4)]
    T=empty((x,y+.92,z+.09)); T.rotation_euler=(-.22,0,0); box(0,0,1.08,3.1,.1,2.1,dark,T,bev=.05); box(0,-.07,1.08,2.86,.02,1.86,mat('screen',lin('#F3F8FA'),.4,emit=.75),T)
    q=mat('bubq',lin('#BFD9EA'),.5,emit=.45); an=mat('buba',lin('#CFE8D6'),.5,emit=.45)
    for zz,xx,w,m in((1.76,.45,1.7,q),(1.28,-.35,1.9,an),(.78,.45,1.7,q),(.32,-.45,1.7,an)): box(xx,-.1,zz,w,.03,.36,m,T,bev=.05); [box(xx-(w*.06)*j,-.125,zz+.07-j*.15,w*(.78-.12*j),.01,.05,ink,T) for j in(0,1)]
def bell(x,y=1.4,z=3.76): ball(x,y,z+.1,.42,brass,None,(1,1,.7)); rod((x,y,z+.34),(x,y,z+.54),.07,brass); rod((x,y,z),(x,y,z+.08),.5,dark,seg=24)
def cup(x,y,z,m): rod((x,y,z),(x,y,z+.84),.32,m,seg=22); [rod((x+d*.12,y,z+.6),(x+d*.32,y,z+1.6),.05,FIVE[(0,2,1)[d+1]]) for d in(-1,0,1)]
def plate(pts,x,y,z,d,m,parent=None,bev=.05):   # a flat shape cut from a board, facing the camera; pts are (x, z)
    n=len(pts); vs=[(a,-d/2,b) for a,b in pts]+[(a,d/2,b) for a,b in pts]
    fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)]
    o=obj(mesh('plate',vs,fs,m),(x,y,z))
    if parent: o.parent=parent
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'
    return o
def disc(x,y,z,r,m,d=.06,parent=None,seg=36): return plate([(r*math.cos(2*math.pi*k/seg),r*math.sin(2*math.pi*k/seg)) for k in range(seg)],x,y,z,d,m,parent,.0)
def shelf(x,z,w,y=6.1,d=1.6): box(x,y,z,w,d,.22,wood,bev=.04); [box(x+a,y+.3,z-.45,.18,.9,.7,wood2,bev=.03) for a in(-w/2+.6,w/2-.6)]
def jar(x,y,z,h,r,fill,lid): rod((x,y,z),(x,y,z+h*.78),r,fill,seg=22); rod((x,y,z+h*.78),(x,y,z+h),r*.86,lid,seg=22)
def crate(x,y,z,w=2.8,d=1.7,h=1.5):   # an open wooden box made of slats
    for k in range(3): [box(x,y+s*d/2,z+.28+k*h/3,w,.12,h/3-.1,wood,bev=.03) for s in(-1,1)]; [box(x+s*w/2,y,z+.28+k*h/3,.12,d,h/3-.1,wood,bev=.03) for s in(-1,1)]
    [box(x+a*w/2,y+b*d/2,z+h/2,.22,.22,h+.05,wood2,bev=.03) for a in(-1,1) for b in(-1,1)]; box(x,y,z+.1,w,d,.12,wood2)
def carton(x,y,z,w,d,h,rot=0):   # a brown shipping box with tape and a label
    E=empty((x,y,z),rot); box(0,0,h/2,w,d,h,tint('carton','#B98B58',.85),E,bev=.05); box(0,-.01,h/2,.34,d+.03,h+.03,tint('tape','#E3CFA4',.5),E); box(w*.28,-d/2-.02,h*.5,w*.28,.02,h*.3,cream,E)
def toolbox(x,y,m=None):
    m=m or FIVE[0]; box(x,y,.62,2.5,1.2,1.05,m,bev=.1); box(x,y,1.22,2.6,1.3,.2,tint('lid','#8E3220',.5),bev=.06); [rod((x+s*.7,y,1.3),(x+s*.7,y,1.65),.06,steel) for s in(-1,1)]; rod((x-.7,y,1.65),(x+.7,y,1.65),.08,dark); [box(x+s*.7,y-.63,1.05,.3,.08,.34,steel,bev=.02) for s in(-1,1)]
def pot_plant(x,y,z=0,s=1.):
    rod((x,y,z),(x,y,z+1.3*s),.55*s,tint('clay','#B5623A',.8),r2=.75*s,seg=24); g=tint('leaf','#3F8A4C',.7); g2=tint('leaf2','#2F6E3C',.7)
    for k in range(11): a=k*2.4; t=.5+.5*((k*7)%5)/4; B=(x+math.cos(a)*1.15*s*t,y+math.sin(a)*.8*s*t,z+(1.9+1.5*(1-t*.5)+(k%3)*.3)*s); rod((x,y,z+1.2*s),B,.05*s,g2); ball(*B,.42*s,(g,g2)[k%2],None,(1,.5,1.25))

def scene31():   # Nadia's pizza place: a cold brick oven, a paper with a seal, the counter with a card reader and boxes
    paint('#B9A184','#AD9477'); robot(-4.5,1.6,.12,.82)
    br=[tint('br%d'%k,c,.9) for k,c in enumerate(('#A4543A','#B4634A','#94472F','#BC7256'))]; grout=tint('grout','#CDBFAE',.95); black=tint('soot','#17120F',1.)
    X=-13.; box(X,5.2,4.6,6.9,3.2,9.2,grout,bev=.05)
    for r in range(15):   # brick courses, with room for the arched mouth and the wood store
        for k in range(-3,5):
            x=X-.5+k*1.12+(.56 if r%2 else 0)-.3; z=.34+r*.61
            lo,hi=max(x-.52,X-3.42),min(x+.52,X+3.42)
            if hi-lo<.2: continue
            x=(lo+hi)/2
            if (abs(x-X)<2.1 and 3.9<z<6.4) or (abs(x-X)<1.7 and 6.4<=z<7.2) or (abs(x-X)<2.1 and z<2.4): continue
            box(x,3.55,z,hi-lo,.2,.53,br[RND.randrange(4)],bev=.05)
    plate([(-1.9,0)]+[(1.9*math.cos(math.pi-k*math.pi/20),1.7+1.7*math.sin(math.pi-k*math.pi/20)) for k in range(21)]+[(1.9,0)],X,3.42,3.95,.12,black,None,0)
    for k in range(13): a=math.pi*k/12; E=tilt(X+2.15*math.cos(a),3.4,5.65+1.95*math.sin(a),0,math.pi/2-a,0); box(0,0,0,.5,.45,.66,br[k%4],E,bev=.05)
    box(X,3.1,3.75,5.2,1.3,.3,tint('ledge','#8C8078',.8),bev=.06)
    [rod((X-.9+k*.75,3.25,4.1),(X-.5+k*.6,3.3,4.25),.17,tint('ash','#6B625C',1.),seg=10) for k in range(3)]   # cold, gray wood
    box(X,3.45,1.25,4.1,.1,2.3,black)
    for r in range(3):
        for k in range(5-r%2): x=X-1.55+k*.76+(.38 if r%2 else 0); rod((x,3.7,.42+r*.66),(x,2.95,.42+r*.66),.34,tint('bark','#6A4A30',.9),seg=14); rod((x,2.96,.42+r*.66),(x,2.92,.42+r*.66),.28,tint('cut','#D9B27C',.8),seg=14)
    rod((X,5.4,9.),(X,5.4,16),1.25,tint('pipe','#59636B',.4,metal=.6),seg=30); box(X,5.3,9.35,7.3,3.5,.35,tint('ledge','#8C8078',.8),bev=.08)
    # a paper with a seal, on a nail
    box(-7.,6.85,10.5,2.6,.1,3.3,wood2,bev=.04); box(-7.,6.76,10.5,2.2,.05,2.9,cream); [box(-7.,6.72,11.45-k*.36,1.5-(k%2)*.35,.02,.09,ink) for k in range(4)]; disc(-7.,6.7,9.72,.4,FIVE[0]); disc(-7.,6.66,9.72,.26,gold)
    counter("NADIA'S PIZZA",FIVE[0],tint('redp','#9C3522',.7),size=.68); laptop(2.3); 
    E=tilt(5.05,1.2,3.8,-.0,0,-.12); box(0,0,.14,.95,1.5,.26,dark,E,bev=.07); box(0,.35,.29,.72,.55,.03,tint('lcd','#BFE3D0',.4,emit=.4),E); [box(-.24+c*.24,-.15-r*.2,.29,.17,.13,.05,cream,E,bev=.02) for c in range(3) for r in range(3)]
    for k in range(5): E=empty((6.95,2.1,3.77+k*.36),(-.04,.05,-.02,.04,-.05)[k]); box(0,0,.17,2.3,2.2,.33,tint('pbox','#D8B98A',.85),E,bev=.04); box(0,-1.11,.17,.9,.02,.12,FIVE[0],E)
    E=empty((6.95,2.1,5.58),.05); disc(0,0,0,.0001,cream)
    # right: menu board, shelf with tomato cans, a flour sack, peels
    box(12.3,6.5,10.9,7.6,.3,3.6,wood2,bev=.08); box(12.3,6.32,10.9,7.1,.05,3.1,tint('chalk','#26332E',.95)); wh=tint('ch','#EFEFE6',.9); label('PIZZA',12.3,6.24,11.95,.72,wh); [(box(10.9,6.27,11.05-k*.5,2.6-.5*(k%2),.02,.08,wh),box(14.9,6.27,11.05-k*.5,.7,.02,.08,wh)) for k in range(4)]
    shelf(12.3,6.4,7.4)
    for k in range(4): x=9.6+k*1.35; rod((x,6.,6.52),(x,6.,8.),.56,FIVE[0],seg=26); [rod((x,6.,z),(x,6.,z+.08),.6,steel,seg=26) for z in(6.5,7.95)]; box(x,5.43,7.25,.7,.04,.62,cream,bev=.02); ball(x,5.4,7.22,.2,FIVE[0],None,(1,.3,1))
    jar(15.2,6.,6.52,1.4,.46,FIVE[3],wood)
    sk=tint('sack','#E9DDC3',.95); box(11.4,3.4,1.35,2.5,1.7,2.7,sk,bev=.5,seg=4); box(11.4,3.3,2.85,1.7,.7,.5,sk,bev=.16); box(11.4,2.5,1.4,1.6,.06,.85,FIVE[1],bev=.03); label('FLOUR',11.4,2.44,1.4,.4,cream)
    for x,h in((14.3,0),(15.7,.3)): rod((x,5.9,.1),(x,6.3,3.6),.1,wood); plate([(-.62,0),(-.72,.7),(-.6,1.45),(0,1.75),(.6,1.45),(.72,.7),(.62,0)],x,6.3,3.4,.1,wood,None,.03)

def scene32():   # Teo's garage: shelves of small coloured bins, a packing table with a long bill, a board of parts
    paint('#A9B4B5','#9CA8AA'); robot(-4.5,1.6,.12,.82)
    X=-12.7
    for z in(.7,3.,5.3,7.6,9.9): box(X,5.2,z,8.,2.6,.18,steel,bev=.03)
    [box(X+a,5.2+b,5.4,.22,.22,10.8,steel,bev=.02) for a in(-4,4) for b in(-1.2,1.2)]
    for r,z in enumerate((.8,3.1,5.4,7.7)):
        for k in range(5):
            m=FIVE[(k*2+r*3)%5]; x=X-3.1+k*1.55; box(x,4.7,z+.62,1.36,1.9,1.15,m,bev=.06); box(x,3.72,z+1.02,1.1,.08,.4,tint('mouth','#1D2529',.9)); box(x,3.71,z+.42,.8,.06,.32,cream,bev=.02)
            [rod((x-.35+j*.34,3.9,z+1.1),(x-.25+j*.34,3.85,z+1.42+.1*(j%2)),.09,brass if (k+r)%2 else steel,seg=8) for j in range(3)]
    carton(X-2.2,5.1,9.98,2.6,2.,1.7); carton(X+1.6,5.1,9.98,3.2,2.,1.3,.04)
    # packing table
    bench(3.45,9.2,3.76,2.3,3.4); laptop(1.6)
    box(4.35,1.1,3.8,1.2,2.2,.03,cream); box(4.35,.52,2.3,1.2,.03,3.,cream); E=tilt(4.35,.35,.76,.9,0,0); box(0,0,-.35,1.2,.03,.75,cream,E)   # the long bill hangs over the edge
    [box(4.25-(k%2)*.1,.495,3.45-k*.27,.7-(k%3)*.12,.01,.07,FIVE[0] if k==9 else ink) for k in range(10)]
    carton(6.7,2.5,3.78,2.2,2.,1.7,-.06); carton(6.85,2.5,5.5,1.5,1.4,1.,.12)
    rod((-.5,2.4,3.78),(-.5,2.4,4.2),.55,tint('tape','#E3CFA4',.5),seg=28); rod((-.5,2.4,4.2),(-.5,2.4,4.22),.3,dark,seg=20)
    carton(1.6,2.3,.02,2.6,2.,1.9,.05); carton(5.4,2.3,.02,2.1,2.,1.5,-.08)
    # board with parts on hooks
    box(12.6,6.5,9.2,8.6,.25,7.4,tint('peg','#D8C7A2',.85),bev=.06); [ball(8.9+c*.74,6.36,6.1+r*.74,.05,dark) for c in range(11) for r in range(9)]
    P=lambda x,z: rod((x,6.4,z),(x,5.85,z),.06,dark)
    def gear(x,z,r,m,n=12): plate([((r if (k%4)<2 else r*.82)*math.cos(k*math.pi/(2*n)),(r if (k%4)<2 else r*.82)*math.sin(k*math.pi/(2*n))) for k in range(4*n)],x,6.05,z,.22,m,None,.02); disc(x,5.9,z,r*.3,dark,.05)
    P(10.,11.9); gear(10.,11.,1.05,steel); P(12.6,11.9); gear(12.6,11.3,.8,brass,10); P(15.,12.); ring(15.,11.,.85,.12,FIVE[0],None,6.); [rod((15.,6.,11.),(15.+.85*math.cos(a),6.,11.+.85*math.sin(a)),.07,FIVE[0]) for a in(.5,2.6,4.7)]
    for k in range(4): x=9.4+k*.8; P(x,8.9); h=1.1+k*.28; plate([(.3*math.cos(j*math.pi/3),.3*math.sin(j*math.pi/3)) for j in range(6)],x,6.,8.7,.3,steel,None,.02); rod((x,6.,8.6),(x,6.,8.6-h),.13,steel,seg=12)
    P(13.6,8.9); [ring(13.6,8.55-j*.42,.24,.07,brass if j%2 else steel,None,6.) for j in range(5)]
    P(15.5,8.9); [ (lambda E: box(0,0,.62,.55,.12,1.3,brass,E,bev=.12))(tilt(15.5,6.,7.9,0,a,0)) for a in(0,2.09,4.19)]; disc(15.5,5.88,7.9,.25,steel,.2)   # a small propeller
    toolbox(10.7,2.2); rod((14.4,3.4,0),(14.4,3.4,2.5),1.05,FIVE[1],seg=32); [rod((14.4,3.4,z),(14.4,3.4,z+.12),1.12,tint('rim','#164A78',.5),seg=32) for z in(.05,1.2,2.45)]

def fiddle(x,y,z,s,m,rot=0,tiltx=0,electric=False,violin=False):   # a guitar or violin seen from the front; z is the bottom of the body
    E=tilt(x,y,z,tiltx,rot,0); E.scale=(s,s,s); pts=[]
    for k in range(60):
        a=2*math.pi*k/60-math.pi/2; h=math.sin(a); r=1.+(.06 if h<0 else -.16*h); w=(1.32 if h<0 else 1.02)
        zz=1.55+1.55*h; ww=w*abs(math.cos(a))**.62; waist=1-.3*math.exp(-((zz-1.95)/.42)**2); pts.append(((1 if math.cos(a)>=0 else -1)*ww*waist,zz))
    edge=tint('edge','#4A2B18',.6); plate(pts,0,0,0,.6,edge,E,.05); plate([(a*.93,(b-1.55)*.95+1.55) for a,b in pts],0,-.3,0,.06,m,E,0)
    nl=2.6 if violin else 3.4; box(0,-.34,3.+nl/2-.7,.34 if violin else .42,.2,nl+1.2,tint('ebony','#2A1A12',.5),E,bev=.03)
    if not violin: disc(0,-.35,1.95,.42,tint('hole','#1B110B',1.),.03,E); ring_=[box(0,-.45,3.+k*.36,.42,.03,.05,brass,E) for k in range(9)]
    else: [box(s2*.45,-.35,1.5,.08,.03,.75,tint('hole','#1B110B',1.),E) for s2 in(-1,1)]; box(0,-.4,.62,.4,.1,1.,tint('ebony','#2A1A12',.5),E,bev=.03)
    box(0,-.4,.95 if not violin else 1.35,.9 if not violin else .6,.12,.16,tint('ebony','#2A1A12',.5),E,bev=.02)
    hz=3.+nl; box(0,-.3,hz+.25,.66 if not violin else .4,.2,1.1,edge,E,bev=.06); [ball(q*(.48 if not violin else .34),-.3,hz+.05+j*.35,.11,brass if not violin else dark,E) for q in(-1,1) for j in range(3 if not violin else 2)]
    [box(-.13+j*.087,-.47,(.95+hz)/2,.018,.012,hz-.95,steel,E) for j in range(4)]
    return E
def scene34():   # Lena's repair shop: guitars and a violin on the wall, a workbench with a guitar, a laptop and notes
    paint('#8E7F96','#837489'); robot(-4.5,1.6,.12,.82)
    amber,cherry,honey=tint('amber','#C8792F',.35),tint('cherry','#8E2F22',.35),tint('honey','#DDA94F',.35)
    box(-12.6,6.7,12.35,9.,.3,.5,wood2,bev=.05)
    for x,m,v,s in((-15.4,amber,False,.86),(-12.5,cherry,False,.86),(-9.7,honey,True,.72)): t=5.4 if not v else 7.1; fiddle(x,6.,12.25-(8.1 if not v else 6.6)*s,s,m,0,0,False,v); [rod((x+q*.2,6.5,12.2),(x+q*.2,5.7,12.1),.06,steel) for q in(-1,1)]
    # an amplifier and a stool under them
    box(-13.7,4.6,1.7,4.,1.9,3.2,tint('amp','#2B2F36',.8),bev=.12); box(-13.7,3.62,1.35,3.5,.06,2.1,tint('mesh','#6A5B47',.95),bev=.03); [disc(-14.55+k*1.7,3.57,1.35,.72,tint('cone','#4B4034',.9),.03) for k in(0,1)]; box(-13.7,3.62,2.85,3.5,.08,.5,brass,bev=.03); [ball(-15.+k*.5,3.5,2.85,.13,dark) for k in range(6)]; [box(-13.7+a,4.6,3.4,.12,.3,.3,dark) for a in(-.7,.7)]; box(-13.7,4.6,3.58,1.6,.35,.12,dark,bev=.04)
    # workbench
    bench(3.45,9.2,3.76,2.3,3.4); laptop(1.1); sheet(3.45,.95,3.79,None,.08,0,0,1.1,1.4,4)
    box(6.,2.9,3.95,2.,1.3,.34,FIVE[1],bev=.1); fiddle(6.,2.7,4.06,.8,amber,.05,-.1)
    cup(-.55,2.6,3.76,FIVE[3]); rod((4.55,1.,3.86),(5.4,1.15,3.86),.07,FIVE[2]); rod((5.4,1.15,3.86),(5.9,1.24,3.86),.03,steel)
    for k,x in enumerate((1.6,3.6)): box(x,2.3,.66,1.7,1.9,1.2,(FIVE[1],FIVE[2])[k],bev=.07); box(x,1.32,.75,.8,.05,.4,cream,bev=.02)
    # jars of pegs and strings on two shelves
    for r,z in enumerate((6.6,9.6)):
        shelf(12.6,z,8.2)
        for k in range(5):
            x=9.4+k*1.6
            if (k+r)%3==2: ring(x,z+.92,.72,.09,(brass,steel,FIVE[0])[(k+r)%2],None,6.); ring(x,z+.92,.55,.05,steel,None,6.); box(x,6.1,z+.16,.5,.4,.12,dark)
            else: jar(x,6.,z+.11,1.75,.58,(tint('pegs','#E9DDC3',.7),tint('pegs2','#7C4A2A',.7),FIVE[4])[(k*2+r)%3],dark); box(x,5.42,z+.75,.72,.03,.5,cream,bev=.02)
    label('PARTS',14.6,6.5,12.3,.7,cream)
    # a stool and a case
    rod((10.4,2.9,3.),(10.4,2.9,3.3),1.05,FIVE[0],seg=30); [rod((10.4,2.9,3.),(10.4+a*.85,2.9+b*.7,0),.1,wood2) for a in(-1,1) for b in(-1,1)]; ring(10.4,1.25,.001,.001,steel)
    E=tilt(14.6,4.6,.05,-.12,.06,0); E.scale=(1.12,)*3; plate([(-1.35,.1),(-1.45,1.),(-.95,2.),(-1.1,2.8),(-.42,3.5),(-.38,5.6),(.38,5.6),(.42,3.5),(1.1,2.8),(.95,2.),(1.45,1.),(1.35,.1)],0,0,0,.8,tint('case','#3A2C28',.7),E,.12); [box(q*1.2,-.45,.9,.25,.1,.35,brass,E,bev=.02) for q in(-1,1)]; box(0,-.5,1.7,.7,.15,.16,brass,E,bev=.04)
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'story_scenes2.py')).read(),'scenes2','exec'))
