import {chromium} from 'playwright-core';import fs from 'fs';
const ts=process.argv[2]==='all'?Array.from({length:208},(_,i)=>(1.25+i/20)%10.4):process.argv.slice(2).map(Number);
const b=await chromium.launch({executablePath:process.env.CH,args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1280,height:520}});p.on('console',m=>/error/i.test(m.type())&&console.log(m.text()));
const f=fs.readFileSync(process.env.FONT).toString('base64');
await p.setContent(`<style>@font-face{font-family:HG;font-weight:100 900;src:url(data:font/ttf;base64,${f})}body{margin:0}</style>`);
await p.addScriptTag({path:'out.js'});await p.evaluate(()=>init());fs.mkdirSync('fr',{recursive:true});
const t0=Date.now();for(let i=0;i<ts.length;i++){const d=await p.evaluate(t=>draw(t),ts[i]);fs.writeFileSync(`fr/${process.argv[2]==='all'?'a':'t'}${String(i).padStart(3,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
console.log((Date.now()-t0)/ts.length,'ms/frame');await b.close();
