// node street_stills.mjs OUTDIR [1,2,3,4,5,hero] : pictures of the 3D corner (seat + above for each decision of Permit Module 5)
import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';import os from 'os';
const {chromium}=createRequire(os.homedir()+'/creative-studio/tools/')('playwright-core');
const R=path.resolve(path.dirname(new URL(import.meta.url).pathname),'..'),[out,which='1,2,3,4,5,hero']=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const steps=JSON.parse(fs.readFileSync(R+'/src/permit.content.json')).modules.find(m=>m.id==5).scenario.steps;
const hero={hero:1,at:'S',light:'green',cars:[['blue','N',-9],['white','W',0],['red','E',0],['green','S',-24],['yellow','S',14]],people:[['plum',7.9,1.6,'N'],['kid',7.2,2.6,'N'],['blue',-7.9,-2.4,'S'],['green',-9.6,8,'E']]};
const page0=`<!doctype html><style>body{margin:0}#m{width:1528px;height:680px;position:relative}canvas{width:100%;height:100%;display:block}</style><div id=m></div><script>const Scenario={views:{}}</script><script src=/three/three.js></script><script src=/src/street.js></script>`;
const srv=http.createServer((q,r)=>{if(q.url=='/'){r.setHeader('content-type','text/html');return r.end(page0)}try{const d=fs.readFileSync(R+q.url);r.setHeader('content-type','text/javascript');r.end(d)}catch(e){r.statusCode=404;r.end()}});await new Promise(k=>srv.listen(0,k));
const b=await chromium.launch({channel:'chrome',args:['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:1528,height:680}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>['error','warning'].includes(m.type())&&console.log('CON',m.text().slice(0,300)));
await p.goto(`http://localhost:${srv.address().port}/`);
console.log(await p.evaluate(()=>{const t=performance.now();window.v=Scenario.views.street.make(document.getElementById('m'),THREE,()=>console.error('dropped'));return 'built in '+Math.round(performance.now()-t)+' ms'}));
for(const w of which.split(',')){for(const seat of w=='hero'?[false]:[true,false]){const st=w=='hero'?hero:steps[w-1].scene;const ms=await p.evaluate(([s,c])=>{const t=performance.now();v.show(s,c);return Math.round(performance.now()-t)},[st,seat]);await p.waitForTimeout(120);await p.evaluate(([s,c])=>v.show(s,c),[st,seat]);await p.screenshot({path:`${out}/${w=='hero'?'hero':w+'-'+(seat?'seat':'above')}.png`});console.log(w,seat,ms+' ms')}}
await b.close();srv.close();
