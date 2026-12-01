const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:827,height:1170},deviceScaleFactor:3.28205});
await p.goto('file://'+process.cwd()+'/cover2.html');await p.waitForTimeout(800);
await p.screenshot({path:'portada2_4k.png'});await b.close()})();
