const {chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs'),path=require('path');
const [,,psd,esc,...N]=process.argv;const NM='/tmp/claude-0/s/342089934394/scratchpad/node/node_modules/';
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
await Promise.all(N.map(async n=>{const m=JSON.parse(fs.readFileSync(n+'.json'));const p=await b.newPage({viewport:{width:m.W,height:m.H},deviceScaleFactor:+esc});
p.on('pageerror',e=>console.log('ERR',n,e.message));p.on('requestfailed',r=>console.log('FALHA',n,r.url().slice(-60)));
await p.goto('file://'+path.resolve(n+'.html'));await p.evaluate(async()=>{await Promise.all([...document.images].map(i=>i.decode().catch(()=>console.log('img')))) });
await p.screenshot({path:n+'.png'});
if(+psd){fs.mkdirSync('cam/'+n,{recursive:true});for(let i=0;i<m.camadas.length;i++){await p.evaluate(i=>document.querySelectorAll('.k').forEach((k,j)=>k.style.display=j===i?'block':'none'),i);await p.screenshot({path:`cam/${n}/${i}.png`,omitBackground:true})}}
await p.close()}));await b.close();console.log('ok',N.join(' '))})();
