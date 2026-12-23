"""The robot workshop: the "picture it like this" scene of every AI module. Run:
/Applications/Blender.app/Contents/MacOS/Blender -b -P workshop.py -- OUT.png [--scene 3] [--px 1] [--samples 64]
The room, the robot, the lamps and the camera are here. What stands in the room for each module is in workshop_scenes.py."""
import bpy, sys, math, ast, os
import numpy as np
from mathutils import Vector as V, Matrix as M
A=sys.argv[sys.argv.index('--')+1:]; arg=lambda k,d:type(d)(A[A.index(k)+1]) if k in A else d
OUT=A[0]; PX=arg('--px',1.); SPP=arg('--samples',64); SCENE=arg('--scene',3); NIGHT=True; KIND='llm'; F=1000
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
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'workshop_scenes.py')).read(),'scenes','exec'))
if SCENE>30 and SCENE!=33: exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'story_scenes.py')).read(),'stories','exec'))
globals()['scene%d'%SCENE]()
for lx in(-9,1.5,11): rod((lx,2,20),(lx,2,14.4),.05,dark); rod((lx,2,14.5),(lx,2,13.4),.35,dark,r2=1.2,seg=28); ball(lx,2,13.3,.5,glow); lamp((lx,1.2,12.2),900,.9,'#FFD9A0')
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(*lin('#BBD3E2'),1); bg.inputs[1].default_value=.55
al=bpy.data.lights.new('k','AREA'); al.energy=2600; al.size=14; al.color=lin('#FFF3E2'); ao=bpy.data.objects.new('k',al); S.collection.objects.link(ao); ao.location=(-10,-22,20); ao.rotation_euler=(V((9,24,-15))).to_track_quat('-Z','Y').to_euler()
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; c.lens=52; co.location=(0,-47,10.2); co.rotation_euler=(V((.4,5,6.1))-co.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(x,'use',x.type=='METAL') for x in pr.devices]; S.cycles.device='GPU'
S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.render.resolution_x=int(1528*PX); S.render.resolution_y=int(680*PX); S.view_settings.view_transform='Standard'
S.render.image_settings.file_format='PNG'; S.render.filepath=OUT; bpy.ops.render.render(write_still=True); print('DONE workshop',flush=True)
