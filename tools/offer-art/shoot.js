// node shoot.js [ids...] : exports each .board of art.html at 2x into out/<id>.png (transparent outside the board)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:2});
await p.goto('http://localhost:8767/tools/offer-art/art.html?'+Date.now(),{waitUntil:'networkidle'});await p.waitForSelector('body[data-ready]');await p.waitForTimeout(300);
await p.addStyleTag({content:'body{background:transparent!important}'});
fs.mkdirSync(__dirname+'/out',{recursive:true});
let ids=process.argv.slice(2);if(!ids.length)ids=await p.$$eval('.board',bs=>bs.map(b=>b.id));
for(const id of ids){await p.locator('#'+id).screenshot({path:__dirname+'/out/'+id+'.png',omitBackground:true});console.log(id)}
await b.close()})();
