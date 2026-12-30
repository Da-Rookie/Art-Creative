/* global window */
/** Isolated GLB WebGL import check. Does not change/admit assets into the game. */
import { chromium } from '@playwright/test';
import { createServer } from 'node:http';
import { readFileSync, existsSync, writeFileSync, statSync, createReadStream } from 'node:fs';
import { resolve, sep, extname } from 'node:path';
const root=process.cwd(), out='production/generated/m4-production/review';
const assets=JSON.parse(readFileSync(process.env.DEDDROP_ASSET_RECEIPT??out+'/glb-receipt.json','utf8'));
const html=`<!doctype html><html><body style="margin:0"><script type="importmap">{"imports":{"three":"/node_modules/three/build/three.module.js","three/addons/":"/node_modules/three/examples/jsm/"}}</script><script type="module">
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {DRACOLoader} from 'three/addons/loaders/DRACOLoader.js';
const renderer=new T.WebGLRenderer({antialias:false});renderer.setSize(960,640);renderer.setPixelRatio(1);document.body.append(renderer.domElement);
const draco=new DRACOLoader();draco.setDecoderPath('/node_modules/three/examples/jsm/libs/draco/gltf/');
const loader=new GLTFLoader().setDRACOLoader(draco);
window.check=async function(url){
 const gltf=await loader.loadAsync(url),scene=new T.Scene();scene.background=new T.Color('#353d42');scene.add(gltf.scene,new T.HemisphereLight('#ffffff','#52646b',3));
 const light=new T.DirectionalLight('#fff2d7',3);light.position.set(3,7,5);scene.add(light);
 const box=new T.Box3().setFromObject(gltf.scene),sphere=box.getBoundingSphere(new T.Sphere()),cam=new T.PerspectiveCamera(55,1.5,.01,300);
 cam.position.copy(sphere.center).add(new T.Vector3(sphere.radius*1.3,sphere.radius*.7,sphere.radius*1.8));cam.lookAt(sphere.center);
 let meshes=0;gltf.scene.traverse(o=>{if(o.isMesh){meshes++;o.frustumCulled=false;}});
 await renderer.compileAsync(scene,cam);renderer.render(scene,cam);await new Promise(requestAnimationFrame);renderer.render(scene,cam);
 const gl=renderer.getContext(),ext=gl.getExtension('WEBGL_debug_renderer_info');
 const result={meshes,drawCalls:renderer.info.render.calls,triangles:renderer.info.render.triangles,webgl2:gl instanceof WebGL2RenderingContext,glError:gl.getError(),gpu:ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER)};
 gltf.scene.traverse(o=>{if(o.isMesh){o.geometry.dispose();for(const m of Array.isArray(o.material)?o.material:[o.material]){for(const v of Object.values(m))if(v?.isTexture)v.dispose();m.dispose();}}});scene.clear();renderer.renderLists.dispose();return result;
};window.ready=true;
</script></body></html>`;
const types={'.js':'text/javascript','.wasm':'application/wasm','.glb':'model/gltf-binary','.png':'image/png','.jpg':'image/jpeg'};
const server=createServer((req,res)=>{
 if(req.url==='/favicon.ico'){res.statusCode=204;res.end();return;}
 if(req.url==='/'){res.setHeader('Content-Type','text/html');res.end(html);return;}
 const file=resolve(root,'.'+new URL(req.url,'http://localhost').pathname);
 if(!file.startsWith(root+sep)||!existsSync(file)||!statSync(file).isFile()){res.statusCode=404;res.end('missing');return;}
 res.setHeader('Content-Type',types[extname(file)]??'application/octet-stream');createReadStream(file).pipe(res);
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
try{
 browser=await chromium.launch({executablePath:process.env.BROWSER_EXECUTABLE_PATH,headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const page=await browser.newPage({viewport:{width:960,height:640}}),errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='error')errors.push(m.text());});
 await page.goto('http://127.0.0.1:'+server.address().port);await page.waitForFunction(()=>window.ready,undefined,{timeout:45000});
 const results=[];
 for(const asset of assets){
  const r=await page.evaluate(url=>window.check('/'+url),asset.file);
  if(r.meshes<1||!r.webgl2||r.glError!==0||r.triangles<1)throw new Error('GPU import failed '+asset.file+' '+JSON.stringify(r));
  results.push({asset:asset.asset,tier:asset.tier,file:asset.file,sha256:asset.sha256,...r});
  writeFileSync(process.env.DEDDROP_ASSET_REPORT??out+'/glb-webgl-smoke.json',JSON.stringify({status:'PASS_SO_FAR_ISOLATED_IMPORT_NOT_M5_RUNTIME',browser:browser.version(),backend:'Headless software renderer; no FPS claim',errors,results},null,2)+'\n');
  console.log('WEBGL_IMPORT',asset.asset,asset.tier,r.triangles);
 }
 if(errors.length)throw new Error(errors.join('\n'));
 writeFileSync(process.env.DEDDROP_ASSET_REPORT??out+'/glb-webgl-smoke.json',JSON.stringify({status:'PASS_ISOLATED_WEBGL_IMPORT_NOT_M5_RUNTIME',browser:browser.version(),backend:'Headless software renderer; no physical-device or FPS claim',errors,results},null,2)+'\n');
}finally{if(browser)await browser.close();await new Promise(r=>server.close(r));}
