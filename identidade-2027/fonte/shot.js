// uso: node shot.js arquivo.(svg|html) saida.png largura altura [escala]
const {chromium}=require('/opt/node-tools/node_modules/playwright');const path=require('path');const [,,f,o,w,h,s]=process.argv;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+(s||1)});
p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+path.resolve(f));await p.evaluate(()=>document.fonts&&document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:o});await b.close()})();
