"""The Python pictures: winter places outside and inside. Run:
/Applications/Blender.app/Contents/MacOS/Blender -b -P winter.py -- OUT.png --scene N [--px 1] [--samples 64]
N = module number for the lesson picture, 10 + module number for the story picture.
The helpers and render settings come from workshop.py and golf_scenes.py; what stands in each place is in winter_scenes.py."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); full=open(os.path.join(HERE,'workshop.py')).read()
exec(compile(full.split('# room\n')[0].replace("bot=[n for n in src.body if","bot=[] and [n for n in src.body if").replace("][0].body","]").replace("want={","want={'pine','cabin','skier','tower','lift',"),'helpers','exec'))
load=lambda f: exec(compile(open(os.path.join(HERE,f)).read(),f,'exec'),globals())
load('workshop_scenes.py'); load('story_scenes.py'); load('golf_scenes.py'); load('winter_scenes.py')
OPT=SCENES[SCENE]; NIGHT=OPT.get('night',False)
(winter if OPT.get('out') else room)(OPT); globals()['w%d'%SCENE]()
if OPT.get('fog'):   # everything far away fades into the fog
    for m in bpy.data.materials:
        for n in (m.node_tree.nodes if m.node_tree else []):
            if n.type=='MAP_RANGE': n.inputs['From Min'].default_value=46; n.inputs['From Max'].default_value=100; n.inputs['To Max'].default_value=.93
            if n.type=='EMISSION': n.inputs[0].default_value=(*lin('#D3DDE3'),1)
tail='c=bpy.data.cameras.new'+full.split('c=bpy.data.cameras.new')[1]
cam=OPT.get('cam',((0,-47,10.2),(.4,5,6.1)))
tail=tail.replace('co.location=(0,-47,10.2)','co.location=cam[0]').replace('V((.4,5,6.1))','V(cam[1])').replace("print('DONE workshop'","print('DONE winter',SCENE")
exec(compile(tail,'render','exec'))
