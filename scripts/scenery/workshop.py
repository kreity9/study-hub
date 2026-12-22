"""The robot workshop: the "picture it like this" scene for AI Module 3. Run:
/Applications/Blender.app/Contents/MacOS/Blender -b -P workshop.py -- OUT.png [--px 1] [--samples 64]
A robot next to a wall of drawers (one per token) and a prize wheel cut 52/20/12/10/6, the same numbers as the lesson."""
import bpy, sys, math, ast, os
import numpy as np
from mathutils import Vector as V, Matrix as M
A=sys.argv[sys.argv.index('--')+1:]; arg=lambda k,d:type(d)(A[A.index(k)+1]) if k in A else d
OUT=A[0]; PX=arg('--px',1.); SPP=arg('--samples',64); NIGHT=True; KIND='llm'; F=1000
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; R=np.random.default_rng(6)
src=ast.parse(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scenery.py')).read())
want={'lin','mat','mesh','obj','box','rod','ball','empty','lamp','noise','fbm'}
def names(n): return {t.id for a in ast.walk(n) if isinstance(a,ast.Assign) for t in a.targets if isinstance(t,ast.Name)}
for n in src.body:
    if (isinstance(n,ast.FunctionDef) and n.name in want) or (isinstance(n,ast.Assign) and names(n)&{'P','G','MATS','GREENS','HAZE','steel','dark','wood','wood2','snowm','glow','red','stone'}):
        exec(compile(ast.Module([n],[]),'scenery','exec'))
bot=[n for n in src.body if isinstance(n,ast.If) and "'llm'" in ast.dump(n.test) and 'rb' in ast.dump(n)][0].body
bot=[n for n in bot if not names(n)&{'q'} and not (isinstance(n,ast.Assign) and names(n)&{'m'} and 'Translation' in ast.dump(n)) and not (isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and getattr(n.value.func,'id','') in('lamp','cabin','front','forest')) and not (isinstance(n,ast.Assign) and names(n)=={'E'})]
CODE=compile(ast.Module(bot,[]),'robot','exec')
def robot(x,y,rot,s):
    g=dict(globals()); g['E']=empty((x,y,0),rot,s); g['q']=None; g['snowm']=mat('cap',lin('#D9772F'),.5); before=set(S.objects); mat('eye',lin('#FFC452'),.4,emit=1.7); exec(CODE,g)
    for o in list(S.objects):   # no snow mound indoors
        if o.name.startswith('ball') and o.parent==g['E'] and abs(o.location.z-.05)<.001: bpy.data.objects.remove(o)
    return g['E']
plank=mat('plank',lin('#B98556'),.75,mixn=(lin('#A06F44'),5.)); wall=mat('wall',lin('#7A9BAF'),.9); wall2=mat('wall2',lin('#6B8CA0'),.9); brass=mat('brass',lin('#E0B04A'),.3,metal=.8); cream=mat('cream',lin('#F7EFDC'),.8)
# room
for i in range(26): box(-19.5+i*1.56,0,-.15,1.5,26,.3,plank,bev=.04)
for i in range(22): box(-19.5+i*1.86,7.2,9,1.8,.3,18,wall if i%2 else wall2,bev=.06)
box(0,6.95,.5,42,.3,1.,wood2,bev=.05)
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
for lx in(-9,1.5,11): rod((lx,2,20),(lx,2,14.4),.05,dark); rod((lx,2,14.5),(lx,2,13.4),.35,dark,r2=1.2,seg=28); ball(lx,2,13.3,.5,glow); lamp((lx,1.2,12.2),900,.9,'#FFD9A0')
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(*lin('#BBD3E2'),1); bg.inputs[1].default_value=.55
al=bpy.data.lights.new('k','AREA'); al.energy=2600; al.size=14; al.color=lin('#FFF3E2'); ao=bpy.data.objects.new('k',al); S.collection.objects.link(ao); ao.location=(-10,-22,20); ao.rotation_euler=(V((9,24,-15))).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; c.lens=52; co.location=(0,-47,10.2); co.rotation_euler=(V((.4,5,6.1))-co.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(x,'use',x.type=='METAL') for x in pr.devices]; S.cycles.device='GPU'
S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.render.resolution_x=int(1528*PX); S.render.resolution_y=int(680*PX); S.view_settings.view_transform='Standard'
S.render.image_settings.file_format='PNG'; S.render.filepath=OUT; bpy.ops.render.render(write_still=True); print('DONE workshop',flush=True)
