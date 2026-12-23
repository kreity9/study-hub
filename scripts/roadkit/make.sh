#!/bin/zsh
# make.sh SCENE [px] [samples] : scene -> glb -> Blender picture in $OUT (default: the scratch folder) ; with FINAL=1 also img/pic/permit-SCENE.webp
D=${0:A:h}; O=${OUT:-${TMPDIR:-/tmp}/roadkit}; mkdir -p $O
node $D/glb.mjs $1 $O/$1.glb && /Applications/Blender.app/Contents/MacOS/Blender -b -P $D/render.py -- $O/$1.glb $O/$1.png --px ${2:-.5} --samples ${3:-48} 2>&1 | grep -E "DONE|Error|error|Traceback|line " | head -20
[ -n "$FINAL" ] && cwebp -quiet -q 86 $O/$1.png -o $D/../../img/pic/permit-$1.webp; ls -la $O/$1.png | awk '{print $5,$9}'
