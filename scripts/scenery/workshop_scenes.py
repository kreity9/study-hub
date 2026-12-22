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
