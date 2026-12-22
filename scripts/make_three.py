"""Pack the parts of Three.js that src/street.js uses into one small file, three/three.js (sets window.THREE).
Uses copies of three and esbuild that are already on this Mac. Nothing is downloaded. Only needed again if street.js uses a new THREE name."""
import os,re,subprocess,tempfile
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); H=os.path.expanduser('~/creative-studio')
names=sorted(set(re.findall(r'\bTHREE\.([A-Z]\w+)',open(os.path.join(R,'src/street.js')).read())))
with tempfile.NamedTemporaryFile('w',suffix='.js',delete=False) as f:
    f.write("export {%s} from '%s';\n"%(', '.join(names),H+'/tools/node_modules/three/build/three.module.js'))
out=os.path.join(R,'three/three.js')
subprocess.run([H+'/trials/hyperframes/node_modules/esbuild/bin/esbuild',f.name,'--bundle','--minify','--format=iife','--global-name=THREE','--legal-comments=inline','--log-level=warning','--outfile='+out],check=True); os.unlink(f.name)
lic=open(H+'/tools/node_modules/three/LICENSE').read(); body=open(out).read(); open(out,'w').write('/*! Three.js, https://threejs.org\n'+lic+'*/\n'+body)
print(len(names),'parts,',os.path.getsize(out)//1024,'KB')
