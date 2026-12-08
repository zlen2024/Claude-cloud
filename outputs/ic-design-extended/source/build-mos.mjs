import {chromium} from 'playwright';
import {createServer} from 'node:http';
import {readFileSync, mkdirSync} from 'node:fs';
import {once} from 'node:events';

const directory=new URL('.',import.meta.url);
const allowed=new Map([['/','mos.html'],['/mos.mjs','mos.mjs'],
  ['/three.module.js','node_modules/three/build/three.module.js'],
  ['/three.core.js','node_modules/three/build/three.core.js']]);
const server=createServer((req,res)=>{
  const path=allowed.get(new URL(req.url,'http://localhost').pathname);
  if(!path){res.writeHead(404).end();return;}
  res.writeHead(200,{'Content-Type':path.endsWith('.html')?'text/html':'application/javascript'});
  res.end(readFileSync(new URL(path,directory)));
});
server.listen(0,'127.0.0.1');
await once(server,'listening');
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH || '/usr/bin/chromium',headless:true,
  args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
try{
  const out=new URL('mos-frames/',directory);
  mkdirSync(out,{recursive:true});
  const page=await browser.newPage({viewport:{width:780,height:376},deviceScaleFactor:1});
  page.on('pageerror',e=>console.error(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port);
  await page.waitForFunction(()=>typeof window.drawMOS==='function');
  for(let i=0;i<32;i++){
    await page.evaluate(i=>window.drawMOS(i),i);
    await page.screenshot({path:new URL('frame-'+String(i).padStart(2,'0')+'.png',out).pathname});
  }
} finally {
  await browser.close();
  server.close();
}
