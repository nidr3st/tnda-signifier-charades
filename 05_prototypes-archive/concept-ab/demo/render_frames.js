const pp=require('puppeteer-core'),fs=require('fs');
const [,, page, outdir, fps, total, only] = process.argv;
(async()=>{
 const b=await pp.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox']});
 const pg=await b.newPage(); await pg.setViewport({width:1280,height:800});
 pg.on('pageerror',e=>console.log('PE',e.message)); pg.on('console',m=>{if(m.type()==='error')console.log('CE',m.text())});
 await pg.goto('http://localhost:8768/'+page); await pg.waitForFunction('window.ready===true',{timeout:20000});
 fs.mkdirSync(outdir,{recursive:true});
 const times = only ? only.split(',').map(Number) : Array.from({length:Math.round(total*fps)},(_,i)=>i/fps);
 for(let i=0;i<times.length;i++){
  const d=await pg.evaluate(t=>{draw(t);return document.getElementById('cv').toDataURL('image/jpeg',.85)},times[i]);
  fs.writeFileSync(`${outdir}/${only?'t'+times[i]:String(i).padStart(5,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'));
 }
 await b.close();
})();
