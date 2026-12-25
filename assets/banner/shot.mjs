import {chromium} from 'playwright-core';import fs from 'fs';
const [,,w,h,sx,frames,out,tf]=process.argv;const txt=fs.readFileSync(tf,'utf8');
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage();p.on('console',m=>/Driver/.test(m.text())||console.log(m.text()));await p.setContent(fs.readFileSync('dawn.html','utf8'));
await p.addStyleTag({content:`@font-face{font-family:HG;font-weight:100 900;src:url(data:font/ttf;base64,${fs.readFileSync('HankenGrotesk.ttf').toString('base64')})}`});
await p.evaluate(()=>Promise.all(['300 40px HG','500 40px HG','600 40px HG'].map(f=>document.fonts.load(f))));
await p.evaluate(([w,h,s,d])=>init(w,h,s,d),[+w,+h,+sx,+frames>1?1:0]);const N=+frames;
const S=+(process.argv[8]??0),M=+(process.argv[9]??1);for(let i=S;i<N;i+=M){const d=await p.evaluate(([t,x])=>draw(t,x),[i/N,txt]);fs.writeFileSync(N>1?`${out}${String(i).padStart(3,'0')}.jpg`:out,Buffer.from(d.split(',')[1],'base64'))}await b.close();
