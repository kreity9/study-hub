"""The Azure pictures: golf places inside and outside. Run:
/Applications/Blender.app/Contents/MacOS/Blender -b -P golf.py -- OUT.png --scene N [--px 1] [--samples 64]
N = module number for the lesson picture, 10 + module number for the story picture.
The helpers and render settings come from workshop.py; what stands in each place is in golf_scenes.py."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); full=open(os.path.join(HERE,'workshop.py')).read()
exec(compile(full.split('# room\n')[0].replace("bot=[n for n in src.body if","bot=[] and [n for n in src.body if").replace("][0].body","]").replace("want={","want={'pine',"),'helpers','exec'))
load=lambda f: exec(compile(open(os.path.join(HERE,f)).read(),f,'exec'),globals())
load('workshop_scenes.py'); load('story_scenes.py'); load('golf_scenes.py')
OPT=SCENES[SCENE]; NIGHT=OPT.get('night',False)
(outside if OPT.get('out') else room)(OPT); globals()['g%d'%SCENE]()
tail='c=bpy.data.cameras.new'+full.split('c=bpy.data.cameras.new')[1]
cam=OPT.get('cam',((0,-47,10.2),(.4,5,6.1)))
tail=tail.replace('co.location=(0,-47,10.2)','co.location=cam[0]').replace('V((.4,5,6.1))','V(cam[1])').replace("print('DONE workshop'","print('DONE golf',SCENE")
exec(compile(tail,'render','exec'))
