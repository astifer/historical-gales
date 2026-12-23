// Optional end-to-end check with Playwright and local Chromium. No server or network.
const {chromium}=require(process.env.PLAYWRIGHT_PATH || 'playwright');
const {pathToFileURL}=require('node:url');
const assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({headless:true});
 try {
  for(const width of [1280,390,320]){
   const page=await browser.newPage({viewport:{width,height:960},offline:true,javaScriptEnabled:false});
   const errors=[];
   page.on('pageerror',e=>errors.push(e.message));
   await page.goto(pathToFileURL('reports/index.html').href);
   await page.evaluate(()=>document.fonts.ready);
   assert.equal(await page.evaluate(()=>document.fonts.check('400 40px Kurale','Судно Oscar')),true);
   const bg=await page.locator('.intro').evaluate(async element=>{
    const style=getComputedStyle(element,'::before');
    const match=style.backgroundImage.match(/url\("([^"]+)"\)/);
    const img=new Image();
    img.src=match[1];
    await img.decode();
    return [img.naturalWidth>1000 && match[1].startsWith('data:image/webp'),style.backgroundSize];
   });
   assert(bg[0]);
   assert.match(bg[1], /cover/);
   assert.deepEqual(errors,[]);
   assert.equal(await page.locator('select,button,script').count(),0);
   assert.match(await page.innerText('#finding-title'),/77 .*85/);
   assert.match(await page.innerText('.charts'),/46,33 км[\s\S]*0,37 км/);
   assert.match(await page.innerText('h1'),/31 июля/);
   assert.match(await page.innerText('.witnesses'),/22 августа[\s\S]*21 августа/);
   assert.equal(await page.locator('details[open]').count(),0);
   assert.equal(await page.locator('a[download]').count(),8);
   assert(await page.evaluate(()=>Array.from(document.querySelectorAll('a[href^="#"]')).every(a=>document.querySelector(a.hash))));
   assert(await page.evaluate(()=>Array.from(document.fonts).filter(f=>f.family==='Kurale' && f.status==='loaded').length===2));
   if(process.env.SCREENSHOTS)await page.screenshot({path:'build/'+width+'.png'});
   for(const summary of await page.locator('summary').all()) await summary.click();
   assert.match(await page.innerText('#oscar'),/00943V/);
   assert.match(await page.innerText('#calendar'),/20 случаях из 20/);
   assert.equal(await page.locator('#chronology tr').count(),38);
   assert.equal(await page.locator('#scores tr').count(),10);
   assert.equal(await page.locator('#metrics tr').count(),12);
   assert.equal(await page.locator('#gaps tr').count(),40);
   assert.equal(await page.locator('#folds tr').count(),18);
   if(process.env.SCREENSHOTS)await page.locator('#records > .scroll').screenshot({path:'build/records-'+width+'.png'});
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   assert.deepEqual(errors,[]);
   console.log('Browser checks OK',width);
   await page.close();
  }
  for(const width of [1280,390,320]){
   const page=await browser.newPage({viewport:{width,height:960},offline:true});
   const errors=[];
   page.on('pageerror',e=>errors.push(e.message));
   await page.goto(pathToFileURL('docs/storm-1864.html').href);
   const clock=await page.innerText('#clock');
   assert(clock.length>0);
   await page.locator('#next').click();
   assert.notEqual(await page.innerText('#clock'),clock);
   await page.locator('#prev').click();
   assert.equal(await page.innerText('#clock'),clock);
   for(const summary of await page.locator('summary').all()) await summary.click();
   assert.equal(await page.locator('#press tr').count(),8);
   assert(await page.locator('#map rect').count()>100);
   assert(await page.locator('#plot circle').count()>10);
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   assert.deepEqual(errors,[]);
   console.log('Storm report OK',width);
   await page.close();
  }
 } finally { await browser.close() }
})().catch(e=>{console.error(e);process.exitCode=1});
