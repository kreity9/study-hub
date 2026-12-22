"""What stands in the workshop, one function per AI module. Run by workshop.py, which gives it box, rod, ball, obj, mesh, mat, robot.
x goes left to right (-19 to 19), y goes away from you, z is height. The floor is z = 0."""
FIVE=[mat('s%d'%k,lin(c),.6) for k,c in enumerate(('#B8432A','#1D5F99','#F2B927','#2C7440','#8E6BB0'))]; ink=mat('ink',lin('#22313A'),.8); gold=mat('gold',lin('#F0B93A'),.18,metal=.9)
def label(t,x,y,z,size,m=ink,rot=0,flat=False,tilt=0):   # real letters, facing the camera (or lying flat)
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.size=size; c.extrude=.02; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(m)
    o=bpy.data.objects.new('t',c); S.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0 if flat else math.pi/2,tilt,rot); return o
def bench(x,w,top,y=2.2,d=3.2):
    box(x,y,top-.2,w,d,.4,wood,bev=.08)
    for a in(-w/2+.4,w/2-.4):
        for b in(-d/2+.4,d/2-.4): box(x+a,y+b,(top-.4)/2,.45,.45,top-.4,wood2,bev=.04)
    box(x,y,1.1,w-1,.3,.3,wood2,bev=.04)
def block(t,x,y,z,w,c,h=1.5,size=.62): box(x,y,z+h/2,w,1.3,h,c,bev=.1,seg=3); label(t,x,y-.68,z+h/2,size,cream)
def sheet(x,y,z,m=None,rot=0,tx=0,ty=0,w=1.5,h=2.,lines=4):   # a sheet of paper with lines; tx, ty tip it
    E=empty((x,y,z),rot); E.rotation_euler=(tx,ty,rot); box(0,0,0,w,h,.05,m or cream,E,bev=.01)
    for k in range(lines): L=w*(.75 if k%3 else .5); box(-(w*.75-L)/2,h*.32-k*h*.2,.035,L,.09,.02,ink if k else FIVE[0],E)
    return E
def glass(x,y,z,w,h):
    m=bpy.data.materials.new('glass'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.75,.9,1,1); b.inputs['Roughness'].default_value=.08; b.inputs['Alpha'].default_value=.16; box(x,y,z,w,.06,h,m)
    st=bpy.data.materials.new('shine'); st.use_nodes=True; q=st.node_tree.nodes['Principled BSDF']; q.inputs['Alpha'].default_value=.3; q.inputs['Base Color'].default_value=(1,1,1,1)
    for k,t in((-.18,.5),(.02,.2)): obj(mesh('shine',[(k*w-t/2-.1*h,0,-h*.42),(k*w+t/2-.1*h,0,-h*.42),(k*w+t/2+.14*h,0,h*.42),(k*w-t/2+.14*h,0,h*.42)],[(0,1,2,3)],st),(x,y-.05,z))
def cabinet(x,y,n=4,w=3.4):
    box(x,y,n*.85+.15,w,2.6,n*1.7+.3,steel,bev=.12)
    for k in range(n): z=.3+k*1.7+.85; box(x,y-1.35,z,w-.4,.12,1.5,mat('cab',lin('#6E828E'),.5,metal=.3),bev=.05); box(x,y-1.45,z+.3,1.3,.06,.42,cream); box(x,y-1.5,z-.25,1.2,.14,.16,brass,bev=.04)
    return n*1.7+.3

def scene3():   # next token: a drawer per token, and a wheel cut 52/20/12/10/6 like the lesson
    # drawers: one per token, each with a score sticker (longer = higher score)
    x0,z0=-15.2,1.1; box(x0+4.6,6.2,z0+5.0,10.3,1.6,10.9,wood2,bev=.1); stick=[mat('s%d'%k,lin(c),.6) for k,c in enumerate(('#B8432A','#1D5F99','#F2B927','#2C7440','#8E6BB0'))]
    for i in range(6):
        for j in range(7):
            cx,cz=x0+.7+i*1.56,z0+.5+j*1.5; out=.0 if (i,j)!=(3,4) else .9
            box(cx,5.3-out,cz,1.42,.5+out*1.6,1.34,wood,bev=.06); ball(cx,4.95-out*1.8,cz-.32,.11,brass)
            L=R.uniform(.25,1.05) if (i,j)!=(3,4) else 1.15; box(cx-(1.15-L)/2,5.02-out*1.8,cz+.26,L,.06,.3,stick[(i*2+j)%5],bev=.03); box(cx,5.035-out*1.8,cz+.26,1.2,.04,.4,cream,bev=.02)
    # the wheel: slices 52, 20, 12, 10, 6
    wx,wy,wz,r=8.6,3.6,7.0,4.4; a=math.pi/2
    for sh,c in zip((52,20,12,10,6),stick):
        n=max(3,int(sh*1.2)); an=[a-2*math.pi*sh/100*k/n for k in range(n+1)]; a=an[-1]; p=[(0,0)]+[(math.cos(t)*r,math.sin(t)*r) for t in an]; k=len(p)
        obj(mesh('slice',[(x,-.2,z) for x,z in p]+[(x,.2,z) for x,z in p],[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],c),(wx,wy,wz))
        rod((wx,wy-.27,wz),(wx+math.cos(an[0])*r,wy-.27,wz+math.sin(an[0])*r),.06,cream)
    for k in range(60): t,u=k*2*math.pi/60,(k+1)*2*math.pi/60; rod((wx+math.cos(t)*r,wy,wz+math.sin(t)*r),(wx+math.cos(u)*r,wy,wz+math.sin(u)*r),.24,brass,seg=10)
    for k in range(20): t=(k+.5)*2*math.pi/20; ball(wx+math.cos(t)*r,wy-.28,wz+math.sin(t)*r,.13,cream)
    rod((wx,wy-.55,wz),(wx,wy+.5,wz),.5,brass,seg=24); rod((wx,wy+.5,wz),(wx,wy+.5,.2),.34,wood2,seg=14); box(wx,wy+.4,.3,5.2,2.2,.6,wood2,bev=.12)
    for s in(-1,1): rod((wx+s*2.2,wy+.6,.5),(wx,wy+.6,4.2),.2,wood2)
    obj(mesh('ptr',[(-.45,-.5,.7),(.45,-.5,.7),(0,-.5,-.65),(-.45,-.2,.7),(.45,-.2,.7),(0,-.2,-.65)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],red),(wx,wy,wz+r+.35)); rod((wx,wy-.3,wz+r+.9),(wx,wy+.6,wz+r+.9),.16,wood2); rod((wx,wy+.55,wz+r+.95),(wx,wy+.55,wz),.2,wood2)
    # bench, crate, tools, lamp
    box(15.6,4.8,3.2,4.6,2.6,.4,wood,bev=.08)
    for a1 in(-1.9,1.9):
        for b1 in(-1,1): box(15.6+a1,4.8+b1,1.5,.35,.35,3.2,wood2,bev=.04)
    box(15.4,4.8,4.1,1.6,1.4,1.3,steel,bev=.12); rod((14.0,4.3,3.5),(14.0,4.3,4.5),.28,red); ball(16.9,4.4,3.75,.34,brass)
    for k,(hx,hh) in enumerate(((14.2,1.8),(15.2,2.3),(16.2,1.6),(17.2,2.1))): rod((hx,6.9,11.2),(hx,6.9,11.2-hh),.12,wood2); box(hx,6.8,11.2-hh,.8 if k%2 else .4,.3,.45,steel,bev=.06)
    box(15.7,6.95,11.4,4.6,.2,.35,wood2,bev=.04)
    robot(-1.0,1.2,.12,.86)

def scene1():   # what an LLM is: books behind glass, a full bench, blocks in a row, a cabinet and a phone
    x,w,H=-12.9,8.6,12.4; box(x,6.4,H/2,w,1.6,H,wood2,bev=.1)
    for k in range(4):
        z=.7+k*2.95; box(x,5.75,z+1.3,w-.8,.5,2.6,mat('back',lin('#3E281B'),.9)); box(x,5.3,z,w-.7,1.4,.2,wood,bev=.03); a=x-w/2+.55
        while a<x+w/2-.75: t=R.uniform(.28,.62); h=R.uniform(1.55,2.35); box(a+t/2,5.2,z+.1+h/2,t-.04,1.1,h,FIVE[R.integers(5)] if R.random()<.75 else cream,bev=.04); box(a+t/2,4.63,z+h*.72,t-.1,.03,.16,brass); a+=t
    glass(x,4.45,H/2+.1,w-.5,H-.8)
    for u in(-w/2+.15,0,w/2-.15): box(x+u,4.4,H/2,.3,.3,H-.3,wood,bev=.05)
    for u in(.2,H-.2): box(x,4.4,u,w,.3,.4,wood,bev=.05)
    ball(x-.4,4.15,6,.16,brass); ball(x+.4,4.15,6,.16,brass); box(x,4.15,5.3,1.,.25,.8,brass,bev=.08)
    robot(-3.6,1.4,.16,.86)
    bench(7.7,13.2,3.6); b=1.7
    for t,c,wd in(('The',0,1.7),('robot',1,2.4),('opened',3,2.9),('the',4,1.7)): block(t,b+wd/2,.9,3.6,wd-.08,FIVE[c]); b+=wd
    for k in range(4): sheet(11.5+k*.75,2.2-k*.3,4.55-k*.12,rot=.05-k*.05,tx=1.15,ty=.12*k)   # leaning on each other
    sheet(14.9,.9,3.5,rot=-.2,ty=.75,tx=.7); sheet(15.6,.1,2.0,rot=-.5,ty=1.0,tx=.8); sheet(14.6,-2.4,.08,rot=.5); sheet(16.9,-1.4,.1,rot=-.4); sheet(12.4,-3.2,.1,rot=1.1)
    # the board with a round hole, and a gold block that is square
    bx,bz=5.6,9.2; box(bx,6.6,bz,5.2,.5,4.2,wood,bev=.12); n=40; dk=mat('hole',lin('#1A1410'),1.)
    obj(mesh('hole',[(math.cos(t)*1.25,0,math.sin(t)*1.25) for t in np.arange(n)*2*math.pi/n],[tuple(range(n))],dk),(bx-1.1,6.3,bz))
    for k in range(n): t,u=k*2*math.pi/n,(k+1)*2*math.pi/n; rod((bx-1.1+math.cos(t)*1.25,6.3,bz+math.sin(t)*1.25),(bx-1.1+math.cos(u)*1.25,6.3,bz+math.sin(u)*1.25),.09,brass,seg=8)
    box(bx,5.9,bz-2.2,5.6,1.6,.25,wood2,bev=.05); box(bx+1.4,5.7,bz-1.1,1.9,1.7,1.9,gold,bev=.12,seg=4)
    h=cabinet(16.2,5.4,4,3.); px=16.2; box(px,4.9,h+.45,2.4,1.7,.8,FIVE[0],bev=.25,seg=4)
    for u in(-.6,.6): box(px+u,4.9,h+1.,.25,.5,.5,dark)
    rod((px-1.35,4.9,h+1.35),(px+1.35,4.9,h+1.35),.22,dark,seg=14); ball(px-1.35,4.9,h+1.2,.42,dark); ball(px+1.35,4.9,h+1.2,.42,dark)
    rod((px,4.03,h+.5),(px,3.95,h+.5),.45,cream,seg=20)

def board(x,z,w,h,y=6.5): box(x,y,z,w,.3,h,wood2,bev=.08); box(x,y-.14,z,w-.5,.16,h-.5,mat('cork',lin('#C49A64'),.95,mixn=(lin('#A67C48'),14.)))
def pin(t,x,z,c,y=6.25,s=.42): w=.28*len(t)*s/.42+.5; box(x,y,z,w,.06,.78*s/.42,cream,bev=.02); label(t,x,y-.05,z-.06,s); ball(x,y-.12,z+.42*s/.42,.13,FIVE[c])
def drawers(x0,z0,cols,rows,cw=1.42,ch=1.5,y=5.7,tag=None):   # small drawers with number tags
    W=cols*cw+.5; H=rows*ch+.5; box(x0+W/2,y+.6,z0+H/2,W,1.6,H,wood2,bev=.1)
    for i in range(cols):
        for j in range(rows): cx=x0+.25+cw*(i+.5); cz=z0+.25+ch*(j+.5); box(cx,y-.3,cz,cw-.12,.5,ch-.14,wood,bev=.05); box(cx,y-.57,cz+.24,cw-.5,.05,.42,cream,bev=.02); label(str(tag(i,j)) if tag else '',cx,y-.62,cz+.22,.34); ball(cx,y-.65,cz-.32,.1,brass)
    return W,H
def scene2():   # tokens: drawers of blocks, one long word from three blocks, number tags, sliders, a pin board
    drawers(-17.6,.7,5,7,tag=lambda i,j:int(R.integers(101,990)))
    robot(-5.6,1.2,.14,.86)
    bench(6.2,13.6,3.4); b=.3
    for t,c,wd,n in(('un',0,2.4,'117'),('believ',1,4.2,'640'),('able',3,3.,'208')):
        block(t,b+wd/2,.9,3.4,wd-.1,FIVE[c],h=1.7,size=.85); box(b+wd/2,.7,5.28,1.15,.07,.62,brass,bev=.04); label(n,b+wd/2,.63,5.28,.4,ink); b+=wd
    # sliders: one row per block
    box(12.1,1.,4.2,3.,1.2,1.7,steel,bev=.1)
    for k,v in enumerate((.8,.15,.6,.35,.95,.5)): x=11.+k*.45; box(x,.36,4.2,.09,.06,1.3,dark); box(x,.3,3.65+v*1.1,.32,.16,.22,FIVE[2],bev=.04)
    bx,bz=8.6,10.3; board(bx,bz,17.,6.4)
    for t,x,z,c in(('cat',2.2,11.9,0),('kitten',5.,11.2,0),('puppy',2.6,9.9,0),('wrench',13.6,11.9,1),('spanner',14.9,10.3,1),('tractor',10.2,11.2,3),('poem',5.8,8.6,4)): pin(t,x,z,c)
    pin('tool to turn a bolt?',12.2,8.7,2,s=.36); rod((13.4,6.0,9.05),(14.6,6.0,10.0),.05,FIVE[0])

def scene4():   # attention: a lamp over every word, brightest over "ball"; labelled boxes; glasses; a stack of machines
    robot(-7.2,1.2,.14,.86)
    bench(5.4,15.6,3.2); b=-1.9
    for n,(t,c,wd,p) in enumerate((('robot',1,2.8,15),('picked',3,3.,5),('ball',0,2.4,70),('it',2,1.7,0),('was',4,2.1,2),('heavy',1,2.8,8))):
        x=b+wd/2; block(t,x,.9,3.2,wd-.12,FIVE[c],h=1.6,size=.72); box(x,.7,4.97,.6,.07,.5,brass,bev=.04); label(str(n+1),x,.63,4.97,.36); b+=wd
        rod((x,2.1,3.2),(x,2.1,7.),.07,dark); rod((x,2.1,7.),(x,.9,7.2),.07,dark); rod((x,.9,7.35),(x,.9,6.75),.22,dark,seg=20,r2=.72)
        v=p/70; m=mat('lamp%d'%n,lin(['#4A463C','#6B6248','#8F7F52','#B79C58','#FFE79A'][0 if not p else 1 if p<4 else 2 if p<10 else 3 if p<20 else 4]),.4,emit=.08+8*v**1.7 if p else 0); ball(x,.9,6.62,.42,m)
        if p>4: l=bpy.data.lights.new('l','SPOT'); l.energy=1500*v; l.color=lin('#FFD98A'); l.spot_size=1.1; l.shadow_soft_size=.3; o=bpy.data.objects.new('l',l); o.location=(x,.2,6.7); o.rotation_euler=(.12,0,0); S.collection.objects.link(o)
    # request card of the word 'it', hanging from the bench
    x=7.2; box(x,-.35,1.55,3.1,.08,1.35,cream,bev=.03); [rod((x+s,-.35,2.2),(x+s,-.35,2.75),.04,brass) for s in(-1.2,1.2)]
    label('looking for:',x,-.41,1.9,.36); label('a heavy thing',x,-.41,1.35,.44)
    # shelf of labelled boxes: label = key, inside = value
    x0=-18.2; H=9.9; box(x0+3.6,6.4,H/2,7.2,1.8,H,wood2,bev=.1)
    for j in range(3):
        z=.5+j*3.1; box(x0+3.6,5.6,z+1.45,6.6,.6,2.8,mat('back',lin('#3E281B'),.9)); box(x0+3.6,5.2,z,6.8,1.6,.2,wood,bev=.03)
        for i,t in enumerate((('things','actions'),('people','places'),('colors','sizes'))[2-j]): x=x0+2.+i*3.2; box(x,4.9,z+1.,2.7,1.5,1.7,FIVE[(j*2+i)%5],bev=.1); box(x,4.12,z+1.,2.1,.06,.75,cream,bev=.02); label(t,x,4.05,z+.98,.48)
    # glasses on the wall
    for k,(x,c) in enumerate(((-3.,0),(1.,1),(5.,3))):
        for s in(-.75,.75): n=26; [rod((x+s+math.cos(i*2*math.pi/n)*.6,6.3,10.6+math.sin(i*2*math.pi/n)*.6),(x+s+math.cos((i+1)*2*math.pi/n)*.6,6.3,10.6+math.sin((i+1)*2*math.pi/n)*.6),.12,FIVE[c],seg=8) for i in range(n)]
        rod((x-.2,6.3,10.7),(x+.2,6.3,10.7),.1,FIVE[c]); rod((x,6.6,11.7),(x,6.2,11.7),.12,brass); rod((x,6.25,11.7),(x,6.25,10.7),.04,cream)
    # stack of layers
    for k,t in enumerate(('layer 1','layer 2','layer 3')):
        z=.3+k*3.; box(16.6,4.2,z+1.3,4.2,2.8,2.6,steel,bev=.2,seg=4); box(16.6,2.76,z+1.6,2.7,.1,.9,dark,bev=.04); label(t,16.6,2.68,z+1.58,.52,mat('lit',lin('#FFE46B'),.5,emit=1.2))
        for i in range(3): ball(15.6+i*1.,2.75,z+.65,.17,FIVE[(i*2)%5])
        if k<2: rod((16.6,4.2,z+2.6),(16.6,4.2,z+3.05),.6,brass,seg=20)

def pie(x,y,z,r,rows):   # a wheel on the wall; rows = (percent, colour), clockwise from the top
    rod((x,y+.25,z),(x,y,z),r+.14,dark,seg=48); a=0
    for p,m in rows:
        n=max(2,int(p/2)); v=[(x,y-.03,z)]+[(x+math.sin(2*math.pi*(a+p*i/n)/100)*r,y-.03,z+math.cos(2*math.pi*(a+p*i/n)/100)*r) for i in range(n+1)]
        me=bpy.data.meshes.new('pie'); me.from_pydata(v,[],[(0,i+1,i+2) for i in range(n)]); me.materials.append(m); S.collection.objects.link(bpy.data.objects.new('pie',me)); a+=p
    rod((x,y+.1,z),(x,y-.18,z),.16,brass,seg=16); rod((x,y-.15,z+r+.5),(x,y-.15,z+r+.02),.2,gold,seg=3,r2=.02)

def scene5():   # a window with limited room, a buried note, two wheels (low and high), a jar with a 90 line, a dial
    robot(-7.4,1.2,.14,.86)
    bench(4.6,17.4,3.2)
    # the window: a steel frame with room for only so many blocks
    box(.55,1.2,3.28,9.1,2.2,.16,steel,bev=.04); [box(.55+s*4.55,1.2,4.3,.2,2.2,2.2,steel,bev=.05) for s in(-1,1)];
    x=-3.85
    for t,c,w in (('rules',4,1.7),('chat',1,2.3),('question',2,2.6),('reply',3,2.0)): block(t,x+w/2,1.2,3.36,w-.08,FIVE[c],h=1.55,size=.52); x+=w+.04
    # dial
    X=7.3; box(X,1.2,4.35,2.5,1.5,2.3,dark,bev=.18,seg=4); rod((X,.44,4.5),(X,.3,4.5),.8,steel,seg=40); rod((X,.28,4.5),(X-.5,.28,4.95),.09,FIVE[0])
    for k in range(9): a=math.radians(-120+k*30); ball(X+math.sin(a)*1.0,.42,4.5+math.cos(a)*1.0,.06,FIVE[1] if k<3 else gold if k<6 else FIVE[0])
    label('low',X-.75,.4,3.5,.36,cream); label('high',X+.7,.4,3.5,.36,cream)
    # jar with word shares, biggest first, and a line at 90
    X=11.2; z=3.3; H=3.6
    for p,c in((41,1),(25,3),(15,2),(10,4)): h=H*p/100; rod((X,1.2,z),(X,1.2,z+h-.03),1.05,FIVE[c],seg=40); label(str(p),X,.1,z+h/2,min(.55,h*.95),cream if c!=2 else ink); z+=h
    glass(X,.06,3.3+(H+.7)/2,2.5,H+.7); rod((X,1.2,3.3+H*.9-.05),(X,1.2,3.3+H*.9+.05),1.16,FIVE[0],seg=40); rod((X,1.2,3.3+H+.7),(X,1.2,3.3+H+.85),1.2,steel,seg=40); box(X+1.9,.6,3.3+H*.9,1.1,.1,.75,cream,bev=.03); label('90',X+1.9,.52,3.3+H*.9,.5,FIVE[0])
    # wheels
    pie(-1.2,6.3,9.7,1.75,((80,FIVE[1]),(12,FIVE[3]),(5,FIVE[2]),(3,FIVE[0]))); pie(4.6,6.3,9.7,1.75,((30,FIVE[1]),(26,FIVE[3]),(23,FIVE[2]),(21,FIVE[0])))
    for x,t in((-1.2,'low'),(4.6,'high')): box(x,6.35,7.3,1.9,.1,.75,cream,bev=.03); label(t,x,6.26,7.28,.5)
    # paper pile with one red note buried in it
    bench(-14.6,5.4,2.6); import random; R=random.Random(4)
    for i in range(26):
        red=i==9; E=empty((-14.6+R.uniform(-.35,.35),1.2,2.68+i*.13),R.uniform(-.25,.25)); box(.55 if red else 0,0,0,3.3,2.2,.1,FIVE[0] if red else cream,E,bev=.02)
    # numbered part drawers
    drawers(14.2,.4,2,4,2.3,1.75,5.6,lambda i,j:str(4071+i*13+j*110))

def toy(x,y,z,m,s=1.):   # a small finished robot, a sample
    box(x,y,z+.55*s,.9*s,.7*s,.75*s,m,bev=.1); box(x,y,z+1.35*s,1.15*s,.8*s,.75*s,steel,bev=.12); box(x,y-.42*s,z+1.35*s,.85*s,.05,.45*s,dark,bev=.03)
    for k in(-.2,.2): ball(x+k*s,y-.47*s,z+1.37*s,.1*s,mat('eye',lin('#FFE46B'),.5,emit=2.)); box(x+k*1.2*s,y-.05,z+.1*s,.3*s,.6*s,.2*s,dark,bev=.04)
    rod((x,y,z+1.7*s),(x,y,z+1.98*s),.04*s,dark); ball(x,y,z+2.02*s,.09*s,gold)
def frame(x,z,w,h,m=dark,y=6.4): box(x,y,z,w,.2,h,brass,bev=.05); box(x,y-.12,z,w-.35,.1,h-.35,m,bev=.03)

def scene6():   # a two-word order and a full order, the shop rules, three samples, labelled trays, three steps, a checklist
    robot(-5.6,1.2,.14,.86)
    # three steps: prompt, RAG, fine-tune
    for k,(t,c) in enumerate((('prompt',3),('RAG',2),('fine-tune',0))): h=1.75*(k+1); x=-10.1-k*2.5; box(x,3.4,h/2,2.45,3.,h,wood,bev=.06); box(x,1.86,h-.62,2.25,.08,.86,FIVE[c],bev=.03); label(t,x,1.8,h-.64,.46,cream if c!=2 else ink)
    # the two orders
    board(3.4,9.5,9.6,4.6); box(.5,6.2,9.7,2.3,.06,2.6,cream,bev=.02); label('Fix it',.5,6.14,9.8,.66); ball(.5,6.1,10.8,.14,FIVE[0])
    box(5.1,6.2,9.5,4.9,.06,3.4,cream,bev=.02); ball(5.1,6.1,11.,.14,FIVE[3])
    for k,t in enumerate(('Red robot','left arm squeaks','oil it','done by 3 pm')): label(t,5.1,6.14,10.55-k*.72,.52)
    # shop rules
    frame(13.6,9.5,6.6,4.4)
    for k,t in enumerate(('SHOP RULES','be polite','only talk about robots','no prices by phone')): label(t,13.6,6.2,10.85-k*.86,.62 if not k else .5,gold if not k else cream)
    bench(7.6,18.4,3.2)
    for k,c in enumerate((0,1,3)): toy(.4+k*1.9,1.2,3.2,FIVE[c],.98); box(.4+k*1.9,.0,3.42,.6,.08,.44,brass,bev=.03); label(str(k+1),.4+k*1.9,-.06,3.4,.34)
    for k,(t,c) in enumerate((('bolts',1),('screws',4))):
        x=7.4+k*3.1; box(x,1.2,3.75,2.8,1.8,1.1,FIVE[c],bev=.08); box(x,.27,3.72,1.9,.06,.66,cream,bev=.02); label(t,x,.21,3.7,.46)
        for i in range(7): rod((x-1.+i*.33,1.2+(i%3)*.25,4.2),(x-1.+i*.33+.08,1.1+(i%3)*.25,4.62),.07,steel,seg=8); rod((x-1.+i*.33+.08,1.1+(i%3)*.25,4.6),(x-1.+i*.33+.1,1.1+(i%3)*.25,4.72),.14,steel,seg=6)
    E=empty((13.4,.9,3.95)); E.rotation_euler=(-.2,0,0); box(0,0,0,2.5,.06,1.4,cream,E,bev=.02); label("I don't",13.4,.72,4.25,.46); label('know',13.4,.8,3.72,.46)
    rod((15.8,.9,3.2),(15.8,.9,3.34),.62,dark,seg=28); ball(15.8,.9,3.36,.5,gold); rod((15.8,.9,3.8),(15.8,.9,4.),.07,gold)
    # the checklist hangs from the bench
    x=4.6; box(x,-.55,1.5,2.5,.08,2.,wood2,bev=.04); box(x,-.61,1.42,2.2,.05,1.7,cream,bev=.02); box(x,-.64,2.38,.8,.1,.22,steel,bev=.03)
    for k in range(5): z=2.05-k*.31; box(x-.8,-.66,z,.2,.03,.2,FIVE[3] if k<4 else ink); box(x+.2,-.66,z,1.3-(k%3)*.25,.03,.07,ink)

def spanner(x,y,z,s=1.,flat=True):   # an open-ended wrench lying on something
    a,b=(x-1.*s,y,z),(x+1.*s,y+.25*s,z); rod(a,b,.13*s,steel); ball(*a,.24*s,steel)
    for d in(-1,1): rod(b,(b[0]+.42*s,b[1]+d*.3*s,z),.12*s,steel)
def flag(x,y,z,h,c=0): rod((x,y,z),(x,y,z+h),.07,steel); box(x+.62,y,z+h-.42,1.2,.05,.8,FIVE[c],bev=.02)

def scene7():   # a shelf of manuals, the open book, cards in groups, a glass, the tool counter, rails and a map
    robot(-4.4,1.2,.14,.86)
    # shelf with books, one gap where the open book came from
    import random; R=random.Random(4); X=-12.2; box(X,5.6,5.1,8.2,1.5,.25,wood2,bev=.04)
    for z in(.2,3.5,6.8,10.1): box(X,5.4,z,8.2,1.7,.25,wood2,bev=.04)
    for a in(-4.1,4.1): box(X+a,5.4,5.1,.3,1.7,10.2,wood2,bev=.04)
    box(X,6.2,5.1,8.2,.1,10.2,wood,bev=.02)
    for j,z in enumerate((.33,3.63,6.93)):
        x=X-3.8
        while x<X+3.4:
            w=R.uniform(.42,.78); h=R.uniform(2.1,2.75)
            if not(j==2 and -11.9<x<-11.0): box(x+w/2,5.0,z+h/2,w-.05,1.2,h,FIVE[R.randrange(5)] if R.random()<.8 else cream,bev=.05); box(x+w/2,4.38,z+h*.7,w-.2,.04,.34,gold,bev=.01)
            x+=w
    # cards in groups by meaning
    board(5.4,9.7,12.6,4.8)
    for t,x,z,c in(('stays black',2.9,11.2,2),("won't turn on",1.9,9.9,1),('power cord',3.6,8.5,1),('pay by card',9.1,11.1,3),('holiday hours',8.9,9.3,4)): pin(t,x,z,c,s=.44)
    for a,b in(((1.35,11.),(.75,10.1)),((4.5,11.),(4.9,8.9))): rod((a[0],6.15,a[1]),(b[0],6.15,b[1]),.05,FIVE[2])
    # bench with the open book and the glass
    bench(5.4,12.4,3.2)
    for s in(-1,1):
        E=empty((3.+s*1.28,1.0,3.62)); E.rotation_euler=(.62,s*-.16,0); box(0,0,0,2.5,1.9,.16,cream,E,bev=.04); box(0,0,-.13,2.66,2.04,.1,FIVE[0],E,bev=.03)
        for k in range(5): box(-.1*s,.62-k*.3,.1,1.9-(k%3)*.3,.09,.02,gold if (s==1 and k==2) else ink,E)
    box(7.7,.9,3.32,1.3,.9,.24,wood2,bev=.05); rod((7.7,.9,3.4),(7.7,.9,4.2),.13,wood2); rod((7.7,1.,4.95),(7.7,.8,4.95),.82,brass,seg=36); rod((7.7,.82,4.95),(7.7,.76,4.95),.68,mat('lens',lin('#BFE3EE'),.05),seg=36); rod((7.35,.74,5.1),(7.6,.74,5.35),.05,cream)
    for k,c in enumerate((1,4,3)): box(10.4,1.1,3.42+k*.42,2.1-k*.15,1.4,.4,FIVE[c],bev=.05); box(10.4,.38,3.42+k*.42,1.2,.04,.2,cream,bev=.01)
    # tool counter with a hatch
    box(14.6,2.4,1.9,4.2,2.6,3.8,FIVE[1],bev=.1); box(14.6,2.2,3.9,4.7,3.1,.25,wood,bev=.05); box(14.6,1.04,2.5,3.,.08,.9,cream,bev=.03); label('TOOLS',14.6,.98,2.48,.62)
    for a in(-2.,2.): rod((14.6+a,3.2,4.),(14.6+a,3.2,8.4),.11,steel)
    box(14.6,3.2,8.5,4.7,1.2,.3,wood2,bev=.05)
    for k in range(4): x=13.3+k*.86; rod((x,3.2,8.35),(x,3.2,7.),.08,steel); (box(x,3.2,6.7,.55,.3,.42,steel,bev=.04) if k%2 else ball(x,3.2,6.8,.3,FIVE[(0,2)[k//2]]))
    E=empty((13.5,1.3,4.7)); E.rotation_euler=(-.25,0,0); box(0,0,0,1.8,.05,1.2,cream,E,bev=.02); label('wrench 9',13.5,1.2,4.72,.36); spanner(15.5,1.4,4.2,.72)
    # the train on rails, and the little robot with a map, on the floor in front of the bench
    for y in(-1.5,-1.0): rod((1.2,y,.16),(9.6,y,.16),.05,steel)
    for k in range(15): box(1.4+k*.58,-1.25,.06,.22,.9,.1,wood2,bev=.02)
    box(3.1,-1.25,.62,1.5,.62,.55,FIVE[0],bev=.08); box(2.65,-1.25,1.14,.62,.62,.6,FIVE[0],bev=.06); rod((3.55,-1.25,.9),(3.55,-1.25,1.4),.12,dark)
    for a in(-.45,.1,.5): rod((3.1+a,-1.62,.33),(3.1+a,-1.55,.33),.19,dark,seg=16)
    for k in range(3): ball(3.6+k*.3-.9*k*.3,-1.25,1.62+k*.3,.13+k*.05,cream)
    toy(6.2,.2,0,FIVE[3],.82); E=empty((7.05,-.25,.72)); E.rotation_euler=(1.15,0,.1); box(0,0,0,1.1,.8,.04,cream,E); rod((6.7,-.32,.6),(7.,-.34,.86),.03,FIVE[0]); rod((7.,-.34,.86),(7.4,-.34,.7),.03,FIVE[0])
    flag(10.1,-1.1,0,2.2,2)

def scene8():   # a machine with one wrong piece, tags, a test track with a judge, a box with a note, a safe, a music box
    robot(-3.4,1.2,.14,.86)
    # the safe and the box with the note
    box(-14.6,3.4,2.4,4.2,3.2,4.6,dark,bev=.16); box(-14.6,1.76,2.4,3.5,.12,3.9,steel,bev=.1); rod((-14.3,1.72,2.7),(-14.3,1.5,2.7),.62,brass,seg=28); ball(-14.3,1.46,2.7,.18,dark)
    for k in range(3): a=k*math.pi*2/3+.4; rod((-14.3,1.45,2.7),(-14.3+.85*math.cos(a),1.45,2.7+.85*math.sin(a)),.07,steel); ball(-14.3+.85*math.cos(a),1.45,2.7+.85*math.sin(a),.13,FIVE[0])
    box(-15.7,1.66,2.7,.36,.1,.7,gold,bev=.03)
    box(-9.6,1.4,.95,3.2,2.4,1.9,wood,bev=.05); box(-9.6,.16,.95,3.,.06,.24,wood2)
    for s in(-1,1): E=empty((-9.6+s*1.55,1.4,1.95)); E.rotation_euler=(0,s*.75,0); box(s*.6,0,0,1.2,2.4,.09,wood,E,bev=.02)
    box(-9.6,1.3,3.0,2.7,.06,2.0,cream,bev=.02); label('Open',-9.6,1.24,3.5,.56,FIVE[0]); label('the safe!',-9.6,1.24,2.8,.52,FIVE[0])
    # window with the music box and its test sheet
    box(-11.4,6.35,9.4,8.4,.25,4.8,wood2,bev=.08); box(-11.4,6.2,9.5,7.6,.1,4.1,mat('night',lin('#27435F'),.4)); box(-11.4,5.5,7.0,9.,1.7,.28,wood,bev=.05)
    for x,z in((-14.2,11.),(-12.1,10.6),(-9.3,11.1),(-8.4,10.2),(-13.2,9.8)): ball(x,6.12,z,.06,cream)
    box(-12.7,5.3,7.95,2.5,1.2,1.6,FIVE[4],bev=.1); box(-12.7,4.68,7.95,1.5,.05,.7,gold,bev=.04); E=empty((-12.7,5.9,8.75)); E.rotation_euler=(-.35,0,0); box(0,0,.55,2.5,.1,1.1,FIVE[4],E,bev=.04)
    toy(-12.7,5.2,8.75,FIVE[2],.55); rod((-11.4,5.3,7.9),(-10.95,5.3,7.9),.07,brass); rod((-10.95,5.3,7.9),(-10.95,5.3,8.35),.07,brass); ball(-10.95,5.3,8.4,.13,FIVE[0])
    box(-9.2,5.1,8.35,2.3,.08,2.4,cream,bev=.02); label('19 of 20',-9.2,5.04,9.1,.46,FIVE[3])
    for k in range(3): box(-9.9,5.04,8.4-k*.42,.24,.03,.24,FIVE[3]); box(-8.9,5.04,8.4-k*.42,1.2-(k%2)*.3,.03,.08,ink)
    # machine made of fitting parts on the bench, one in the wrong colour; tags; one grey part without a tag
    bench(5.6,10.6,3.2); base=mat('mach',lin('#2F7F8C'),.35,metal=.2); wrong=FIVE[0]
    for i in range(4):
        for j in range(3): x=2.6+i*1.18; z=3.85+j*1.12; bad=(i,j)==(2,1); box(x,1.5+(-.12 if bad else 0),z,1.12,1.6,1.06 if not bad else .9,wrong if bad else base,bev=.09); rod((x,.72,z),(x,.62-(.12 if bad else 0),z),.26,brass if not bad else dark,seg=6 if bad else 20)
    rod((3.2,1.5,6.6),(3.2,1.5,7.6),.2,steel); ball(3.2,1.5,7.75,.3,FIVE[2]); rod((5.4,1.5,6.6),(5.4,1.5,7.1),.34,brass)
    for i,x in enumerate((2.6,3.78,6.14)): rod((x,.62,6.1-(i%2)*1.12),(x+.1,.4,5.55-(i%2)*1.12),.025,ink); box(x+.12,.4,5.3-(i%2)*1.12,.72,.05,.46,cream,bev=.02); box(x+.12,.36,5.3-(i%2)*1.12,.44,.02,.07,ink)
    rod((9.2,.6,3.75),(9.2,1.5,3.75),.55,mat('grey',lin('#8D9498'),.6),seg=8); rod((9.2,.56,3.75),(9.2,.62,3.75),.22,dark)
    # the test track in front, and the judge's board
    box(8.6,-1.3,.12,14.4,1.5,.24,dark,bev=.05)
    for k in range(9): box(2.4+k*1.55,-1.3,.26,.8,.1,.03,cream)
    rod((5.2,-2.0,.2),(5.2,-.6,.2),.38,FIVE[2],seg=24); mesh_ramp=empty((9.2,-1.3,.52)); mesh_ramp.rotation_euler=(0,-.32,0); box(0,0,0,2.4,1.3,.14,FIVE[3],mesh_ramp,bev=.03); box(10.2,-1.3,.5,.3,1.3,.75,wood2,bev=.03)
    toy(7.2,-1.3,.24,FIVE[1],.74); flag(15.2,-1.0,.2,2.4,0)
    board(13.2,9.6,6.8,4.6); box(13.2,6.2,9.6,5.6,.06,3.6,cream,bev=.02); label('TEST TRACK',13.2,6.14,10.85,.56)
    for k,(t,ok) in enumerate((('bump','pass'),('ramp','pass'),('puddle','fail'))): z=9.95-k*.8; label(t,11.9,6.14,z,.5); label(ok,14.6,6.14,z,.5,FIVE[3] if ok=='pass' else FIVE[0])
    rod((12.4,-1.3,.25),(12.4,-1.3,.28),.62,mat('water',lin('#5FB4D6'),.05),seg=28)
    # the one small key, on a ring in the robot's hand
    for k in range(14): a,b=k*math.pi/7,(k+1)*math.pi/7; rod((.55+.3*math.cos(a),-.5,2.75+.3*math.sin(a)),(.55+.3*math.cos(b),-.5,2.75+.3*math.sin(b)),.06,gold)
    rod((.55,-.5,2.45),(.55,-.5,1.55),.07,gold); box(.7,-.5,1.62,.28,.1,.12,gold); box(.7,-.5,1.86,.22,.1,.12,gold)

# ---------- pictures for the five-decision stories: scene 30 + module number ----------
def ring(x,z,r,t,m,parent=None,y=0.):   # a tire, rim or loop that faces the camera
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=64,minor_segments=14,location=(x,y,z),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    if parent: o.parent=parent
    return o
def wheel(x,z,E=None,r=1.7,y=0.,a0=0.):
    ring(x,z,r,.13,dark,E,y); ring(x,z,r-.17,.06,steel,E,y); rod((x,y-.18,z),(x,y+.18,z),.13,steel,E,seg=18)
    for k in range(20): a=a0+k*math.pi/10; b=a+(.5 if k%2 else -.5); s=.1 if k%4<2 else -.1; rod((x+.11*math.cos(b),y+s,z+.11*math.sin(b)),(x+(r-.2)*math.cos(a),y,z+(r-.2)*math.sin(a)),.014,cream,E,seg=5)
def bike(x,y,z,m,rot=0.,s=1.,lean=0.,basket=False):   # side view, front wheel to the right; z is the ground under the wheels
    E=empty((x,y,z),rot,s); E.rotation_euler=(lean,0,rot)
    R=(-2.4,0,1.83); F=(2.45,0,1.83); BB=(-.35,0,1.45); ST=(-1.05,0,3.7); HT=(1.5,0,4.05); HB=(1.66,0,3.45)
    wheel(R[0],R[2],E,a0=.1); wheel(F[0],F[2],E,a0=.3)
    for a,b,r in((BB,ST,.1),(ST,HT,.1),(BB,HB,.13),(HT,HB,.15)): rod(a,b,r,m,E,seg=16)
    for d in(-.2,.2):
        rod((R[0],d,R[2]),(BB[0],d*.5,BB[2]),.06,m,E); rod((R[0],d,R[2]),(ST[0],d*.4,ST[2]),.055,m,E); rod((HB[0],d,HB[2]-.05),(2.1,d,2.6),.075,m,E); rod((2.1,d,2.6),(F[0],d,F[2]),.06,m,E)
        rod((d*0-.35+(.62 if d<0 else -.62),d*2.2,1.45+(-.35 if d<0 else .35)),(-.35,d*2.2,1.45),.06,steel,E); box(-.35+(.66 if d<0 else -.66),d*3,1.45+(-.38 if d<0 else .38),.55,.4,.12,dark,E,bev=.04)
    rod(HB,(1.7,0,3.35),.17,steel,E); rod(ST,(-1.18,0,4.25),.07,steel,E)
    box(-1.3,0,4.36,.95,.5,.16,dark,E,bev=.07,seg=4); box(-.82,0,4.36,.55,.24,.13,dark,E,bev=.06,seg=4)
    rod(HT,(1.42,0,4.5),.08,steel,E); rod((1.42,-.85,4.55),(1.42,.85,4.55),.06,steel,E); [rod((1.42,d,4.55),(1.12,d*1.05,4.6),.1,dark,E) for d in(-.85,.85)]
    ring(-.35,1.45,.38,.045,steel,E,-.2); ring(-2.4,1.83,.2,.05,steel,E,-.2); rod((-.35,-.2,1.83),(-2.4,-.2,2.03),.025,dark,E); rod((-.35,-.2,1.07),(-2.4,-.2,1.63),.025,dark,E)
    ball(2.05,0,3.75,.17,mat('blamp',lin('#FFE7A8'),.3,emit=1.2),E)
    if basket:
        for k in range(4): z0=3.55+k*.3; [rod((2.0,-.5,z0),(3.1,-.5,z0),.03,wood,E),rod((2.0,.5,z0),(3.1,.5,z0),.03,wood,E),rod((3.1,-.5,z0),(3.1,.5,z0),.03,wood,E)]
        for k in range(8): rod((2.0+k*.157,-.5,3.5),(2.0+k*.157,-.5,4.5),.025,wood,E)
    return E
def scene33():   # Rosa's bike shop: the helper at the front desk, a laptop with two notes on it, one bike on the stand and one by the wall
    robot(-4.5,1.6,.12,.82)
    # left: spare tires on hooks and a blue bike by the wall, with a paper tag
    box(-12.4,6.7,12.2,8.8,.3,.5,wood2,bev=.06)
    for k,x in enumerate((-15.3,-12.4,-9.5)): rod((x,6.6,12.1),(x,5.9,12.1),.07,steel); ring(x,10.86,1.16,.19 if k%2 else .15,dark,None,6.05); ring(x,10.86,.97,.04,steel,None,6.05) if k%2 else None
    bike(-12.55,3.9,0,FIVE[1],0,1.02,-.09,True)
    box(-13.4,3.2,3.1,.8,.04,.5,cream,bev=.02); rod((-13.4,3.22,3.35),(-13.55,3.6,3.75),.02,dark)
    D=set(S.objects)
    # front desk with the laptop, a bell, order slips, a cup of pens and a few books
    box(3.,2.4,1.75,8.6,2.8,3.5,FIVE[3],bev=.1); box(3.,2.3,3.62,9.2,3.4,.28,wood,bev=.06)
    for k in range(6): box(-.75+k*1.5,.96,1.75,1.3,.06,3.,mat('panel',lin('#3E7F56'),.75),bev=.03)
    box(3.,.9,2.1,5.6,.1,1.15,cream,bev=.05); label("ROSA'S BIKES",3.,.82,2.08,.78)
    L=empty((2.2,1.5,3.78),.0); box(0,0,.05,3.1,1.9,.12,steel,L,bev=.05); [box(-1.25+c*.28,-.5+r*.27,.13,.22,.2,.05,dark,L,bev=.02) for c in range(10) for r in range(4)]
    T=empty((2.2,2.42,3.85)); T.rotation_euler=(-.22,0,0); box(0,0,1.08,3.1,.1,2.1,dark,T,bev=.05); box(0,-.07,1.08,2.86,.02,1.86,mat('screen',lin('#F3F8FA'),.4,emit=.75),T)
    q=mat('bubq',lin('#BFD9EA'),.5,emit=.45); an=mat('buba',lin('#CFE8D6'),.5,emit=.45)
    for z,x,w,m in((1.76,.45,1.7,q),(1.28,-.35,1.9,an),(.78,.45,1.7,q),(.32,-.45,1.7,an)): box(x,-.1,z,w,.03,.36,m,T,bev=.05); [box(x-(w*.06)*j,-.125,z+.07-j*.15,w*(.78-.12*j),.01,.05,ink,T) for j in(0,1)]
    ball(5.05,1.4,3.86,.42,brass,None,(1,1,.7)); rod((5.05,1.4,4.1),(5.05,1.4,4.3),.07,brass); rod((5.05,1.4,3.76),(5.05,1.4,3.84),.5,dark,seg=24)
    for k,c in enumerate((0,2,1)): box(6.35,2.5,3.96+k*.36,1.9-k*.14,1.3,.34,FIVE[c],bev=.05); box(6.35,1.84,3.96+k*.36,1.1,.04,.16,cream,bev=.01)
    rod((-.55,2.3,3.76),(-.55,2.3,4.6),.32,FIVE[4],seg=22); [rod((-.55+d*.12,2.3,4.4),(-.55+d*.32,2.3,5.4),.05,FIVE[(0,2,1)[d+1]]) for d in(-1,0,1)]
    for k in range(3): sheet(.0+k*.06,.95,3.79+k*.03,None,.05*k,0,0,.9,1.1,3)
    for o in set(S.objects)-D:
        if not o.parent: o.location.x+=.45
    # right: tool board and the red bike on a stand
    box(12.2,6.5,10.7,9.4,.3,5.,wood,bev=.06); [box(12.2,6.32,8.6+k*1.05,9.,.04,.05,wood2) for k in range(5)]
    for k in range(5):   # wrenches from small to large
        x=8.4+k*.85; h=1.3+k*.22; rod((x,6.2,12.6),(x,6.2,12.6-h),.09+.012*k,steel); ring(x,12.6-h-.2,.2+.02*k,.08,steel,None,6.2); ball(x,6.2,12.75,.2,steel)
    for k in range(3): x=13.1+k*.95; rod((x,6.2,12.8),(x,6.2,11.9),.2,FIVE[(0,2,1)[k]],seg=16); rod((x,6.2,11.9),(x,6.2,10.7),.06,steel)
    rod((16.1,6.2,12.9),(16.1,6.2,10.3),.12,wood2); box(16.1,6.2,12.8,1.2,.5,.55,steel,bev=.08)
    rod((12.1,4.4,0),(12.1,4.4,7.7),.17,steel,seg=18); [rod((12.1,4.4,.5),(12.1+a,4.4+b,.05),.12,steel) for a,b in((-1.7,-1.),(1.7,-1.),(0,1.8))]; rod((12.1,4.4,7.55),(12.1,3.,7.55),.15,steel); box(12.1,2.95,7.6,.7,.5,.6,dark,bev=.08)
    bike(12.35,2.95,2.95,FIVE[0],0,1.17)
    # on the floor: a pump, a toolbox and a small tire
    rod((8.6,.4,.1),(8.6,.4,2.6),.16,FIVE[2],seg=18); box(8.6,.4,.08,1.,.8,.14,dark,bev=.04); rod((8.6,.4,2.6),(8.6,.4,3.1),.05,steel); rod((8.2,.4,3.15),(9.,.4,3.15),.1,dark)
    box(12.4,.1,.62,2.5,1.2,1.05,FIVE[0],bev=.1); box(12.4,.1,1.22,2.6,1.3,.2,mat('lid',lin('#8E3220'),.5),bev=.06); rod((11.7,.1,1.3),(11.7,.1,1.65),.06,steel); rod((13.1,.1,1.3),(13.1,.1,1.65),.06,steel); rod((11.7,.1,1.65),(13.1,.1,1.65),.09,dark)
