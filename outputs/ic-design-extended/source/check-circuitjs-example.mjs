import {chromium} from 'playwright';
import {readFileSync} from 'node:fs';
import {resolve,extname} from 'node:path';
import {createServer} from 'node:http';
import {once} from 'node:events';

const root=resolve(process.argv[2] || 'circuitjs-offline/src');
const out=resolve(process.argv[3] || '.');
const mime={'.html':'text/html','.js':'text/javascript','.css':'text/css','.txt':'text/plain','.gif':'image/gif','.png':'image/png'};
const server=createServer((req,res)=>{
 const name=resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));
 if(!name.startsWith(root+'/'))return res.writeHead(404).end();
 try{res.writeHead(200,{'Content-Type':mime[extname(name)]||'application/octet-stream'}).end(readFileSync(name));}
 catch{return res.writeHead(404).end();}
});
server.listen(0,'127.0.0.1');
await once(server,'listening');
const origin='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,executablePath:'/usr/bin/chromium',args:['--no-sandbox']});
try {
 const page=await browser.newPage({viewport:{width:1180,height:750}});
 await page.route('**/*',route=>route.request().url().startsWith(origin)?route.continue():route.abort());
 const text=readFileSync(root+'/circuitjs22/circuits/halfadd.txt','utf8');
 const url=new URL('/circuitjs.html',origin);
 url.searchParams.set('cct',text);
 await page.goto(url.href,{waitUntil:'domcontentloaded'});
 await page.locator('canvas').first().waitFor({state:'visible',timeout:15000});
 await page.getByText('Reset',{exact:true}).first().waitFor({timeout:15000}).catch(()=>{});
 const before=await page.screenshot({path:out+'/circuitjs-halfadd-initial.png'});
 console.log('Canvas count',await page.locator('canvas').count(),'run controls',(await page.locator('body').innerText()).slice(0,250).replaceAll('\n',' '));
 if(process.env.TOGGLE_CIRCUIT) {
  const [ax,ay,bx,by]=process.env.TOGGLE_CIRCUIT.split(',').map(Number);
  await page.mouse.click(ax,ay);
  await page.mouse.click(bx,by);
  const after=await page.screenshot({path:out+'/circuitjs-halfadd-toggled.png'});
  console.log('Changed snapshot',!before.equals(after));
 }
} finally {await browser.close();server.close();}
