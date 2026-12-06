const { chromium } = require('/root/.nvm/versions/node/v24.11.1/lib/node_modules/playwright/index.js');
(async()=>{
 const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:1440,height:1000},deviceScaleFactor:1});
 await p.goto('https://barbeariacariocapa.netlify.app/',{waitUntil:'networkidle',timeout:90000});
 await p.screenshot({path:'ref-top.png'});
 await p.screenshot({path:'ref-full.png',fullPage:true});
 console.log(await p.title());
 console.log((await p.content()).length);
 await b.close();
})().catch(e=>{console.error(e.message);process.exit(1)});
