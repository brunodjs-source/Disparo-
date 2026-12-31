/* Junta as camadas PNG em um PSD com nome em cada camada, recortadas na caixa util. uso: node psd.js destino nome... */
const NM='/tmp/claude-0/s/342089934394/scratchpad/node/node_modules/';const {writePsdBuffer,readPsd}=require(NM+'ag-psd');const sharp=require(NM+'sharp');const fs=require('fs');
const [,,dest,...N]=process.argv;
(async()=>{fs.mkdirSync(dest,{recursive:true});await Promise.all(N.map(async n=>{const m=JSON.parse(fs.readFileSync(n+'.json'));let W,H;const ch=[];
for(let i=0;i<m.camadas.length;i++){const {data,info}=await sharp(`cam/${n}/${i}.png`).ensureAlpha().raw().toBuffer({resolveWithObject:true});W=info.width;H=info.height;let x0=W,y0=H,x1=-1,y1=-1;
for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(data[(y*W+x)*4+3]){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}
if(x1<0)continue;const w=x1-x0+1,h=y1-y0+1,o=new Uint8ClampedArray(w*h*4);for(let y=0;y<h;y++)o.set(data.subarray(((y+y0)*W+x0)*4,((y+y0)*W+x0+w)*4),y*w*4);ch.push({name:m.camadas[i],left:x0,top:y0,imageData:{width:w,height:h,data:o}})}
const c=await sharp(n+'@psd.png').ensureAlpha().raw().toBuffer({resolveWithObject:true});
const buf=writePsdBuffer({width:W,height:H,imageResources:{resolutionInfo:{horizontalResolution:144,horizontalResolutionUnit:'PPI',widthUnit:'Inches',verticalResolution:144,verticalResolutionUnit:'PPI',heightUnit:'Inches'}},children:ch,imageData:{width:W,height:H,data:new Uint8ClampedArray(c.data)}},{generateThumbnail:false,noBackground:true,compress:true});
fs.writeFileSync(`${dest}/${n}.psd`,buf);const r=readPsd(buf,{skipLayerImageData:true,skipCompositeImageData:true,skipThumbnail:true});console.log(n,(buf.length/1e6).toFixed(1)+' MB',r.width+'x'+r.height,r.children.map(k=>k.name).join(' | '))}))})();
