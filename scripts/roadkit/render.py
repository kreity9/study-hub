"""Blender -b -P render.py -- SCENE.glb OUT.png [--px 1] [--samples 96] : renders a road scene made by glb.mjs with soft real light."""
import bpy, sys, json, math
from mathutils import Vector as V
A=sys.argv[sys.argv.index('--')+1:]; arg=lambda k,d:type(d)(A[A.index(k)+1]) if k in A else d
GLB,OUT=A[:2]; PX,SPP=arg('--px',1.),arg('--samples',96); J=json.load(open(GLB.replace('.glb','.json')))
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=GLB); lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5)); B=lambda p:V((p[0],-p[2],p[1]))
seen=set()
for o in S.objects:   # the kit paints its boxes by corner colours: hook them up
    if o.type!='MESH' or not o.data.color_attributes: continue
    for m in o.data.materials:
        if not m or m.name in seen: continue
        seen.add(m.name); t=m.node_tree; bs=next((n for n in t.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if not bs or any(n.type in('VERTEX_COLOR','ATTRIBUTE') for n in t.nodes): continue   # the importer already did it
        i=bs.inputs['Base Color']; ca=t.nodes.new('ShaderNodeVertexColor'); ca.layer_name=o.data.color_attributes[0].name; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1
        if i.links: src=i.links[0].from_socket; t.links.new(src,mx.inputs['A'])
        else: mx.inputs['A'].default_value=i.default_value
        t.links.new(ca.outputs['Color'],mx.inputs['B']); t.links.new(mx.outputs['Result'],i)
for m in bpy.data.materials:
    if m.node_tree and (bs:=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)):
        em=bs.inputs['Emission Color'].default_value
        if m.name.startswith('warm'):
            t=m.node_tree; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.9; n.inputs['Detail'].default_value=2; r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(*lin('#C9935A'),1); e[1].position=.62; e[1].color=(*lin('#FFDDA6'),1); tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],n.inputs[0]); t.links.new(n.outputs[0],r.inputs[0])
            for k in('Emission Color','Base Color'):
                for l in list(bs.inputs[k].links): t.links.remove(l)
            t.links.new(r.outputs[0],bs.inputs['Emission Color']); bs.inputs['Base Color'].default_value=(.02,.02,.02,1); bs.inputs['Emission Strength'].default_value=J.get('window',2.2 if J.get('night') else .8); bs.inputs['Roughness'].default_value=.08
night=J.get('night'); dim=J.get('dim')
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes['Background']; g=t.nodes.new('ShaderNodeTexGradient'); mp=t.nodes.new('ShaderNodeMapping'); tc=t.nodes.new('ShaderNodeTexCoord'); r=t.nodes.new('ShaderNodeValToRGB'); sp=t.nodes.new('ShaderNodeSeparateXYZ')
t.links.new(tc.outputs['Generated'],sp.inputs[0]); t.links.new(sp.outputs['Z'],r.inputs[0]); t.links.new(r.outputs[0],bg.inputs[0]); e=r.color_ramp.elements
cols=J.get('sky') or (['#46587E','#22335C','#0E1A3A'] if night else ['#C3CBD1','#A3AEB8','#7F8C99'] if dim else ['#E3EFF6','#A9D0EC','#5E9FD6'])
e[0].position=0; e[0].color=(*lin(cols[0]),1); e[1].position=.6; e[1].color=(*lin(cols[2]),1); q=r.color_ramp.elements.new(.16); q.color=(*lin(cols[1]),1); bg.inputs[1].default_value=J.get('fill',.55 if night else 1. if dim else .75)
if not J.get('nosun'):
    l=bpy.data.lights.new('sun','SUN'); l.energy=J.get('sun',.35 if night else 1.1 if dim else 3.6); l.angle=.02 if not dim else .6; l.color=lin('#9DB7FF' if night else '#EDF2F7' if dim else '#FFE6C4'); o=bpy.data.objects.new('sun',l); S.collection.objects.link(o); o.rotation_euler=(-B(J.get('sundir',[38,40,52]))).to_track_quat('-Z','Y').to_euler()
for x,y,z,pw,c,*k in J.get('lights',[]):
    if k and k[0]=='spot':   # a headlight: k = 'spot', aim x y z, cone degrees
        l=bpy.data.lights.new('l','SPOT'); l.spot_size=math.radians(k[4]); l.spot_blend=.6; rot=(B(k[1:4])-B([x,y,z])).to_track_quat('-Z','Y').to_euler()
    else: l=bpy.data.lights.new('l','POINT'); rot=(0,0,0)
    l.energy=pw; l.color=lin(c); l.shadow_soft_size=.15; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=B([x,y,z]); o.rotation_euler=rot
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; c.sensor_fit='VERTICAL'; c.sensor_height=24; c.lens=12/math.tan(math.radians(J.get('fov',33))/2); c.clip_end=900; c.clip_start=.05; co.location=B(J['cam']); co.rotation_euler=(B(J['look'])-co.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(x,'use',x.type=='METAL') for x in pr.devices]; S.cycles.device='GPU'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.cycles.sample_clamp_indirect=4
S.render.resolution_x=int(1528*PX); S.render.resolution_y=int(680*PX); S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.exposure=J.get('exp',0); S.render.image_settings.file_format='PNG'; S.render.filepath=OUT; bpy.ops.render.render(write_still=True); print('DONE road',flush=True)
