// Exercise the same relative URLs as a GitHub Pages project, with no external requests.
const {chromium} = require(process.env.PLAYWRIGHT_PATH || "playwright");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const {pathToFileURL} = require("node:url");
const site = path.resolve(__dirname, "../docs");
const root = "https://astifer.github.io/historical-gales/";
(async()=>{
  const browser=await chromium.launch();
  try {
    for (const width of [1280,390,320]) {
      const errors=[];
      const p=await browser.newPage({viewport:{width,height:920}});
      p.setDefaultTimeout(4500);
      p.on("pageerror",e=>errors.push(e.message));
      await p.route("**/*", route=>{
        const url=route.request().url();
        if(!url.startsWith(root)) return route.abort();
        const file=path.join(site,new URL(url).pathname.slice(new URL(root).pathname.length)||"index.html");
        if(!fs.existsSync(file)) {
          errors.push("Missing "+file);
          return route.abort();
        }
        return route.fulfill({path:file});
      });
      const check=async name=>{
        await p.waitForLoadState("load");
        await p.evaluate(()=>document.fonts.ready);
        assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),name);
        assert.equal(await p.getAttribute("html","lang"),"en");
        assert.doesNotMatch(await p.locator("body").textContent(),/\p{Script=Cyrillic}/u);
        assert.equal(await p.locator('nav [aria-current]').count(),1);
        assert.deepEqual(errors,[]);
        if(process.env.SCREENSHOTS)await p.screenshot({path:"build/"+name+width+".png"});
      };
      await p.goto(root);
      await check("index");
      assert.equal(await p.getAttribute('meta[property="og:image"]',"content"),root+"cover.png");
      for (const href of await p.locator("a[download]").evaluateAll(nodes=>nodes.map(n=>n.getAttribute("href")))){
        assert(fs.existsSync(path.join(site,href)),href);
      }
      await p.click(".actions a:first-child");
      await check("calendar");
      assert.equal(await p.locator("#days button").count(),38);
      assert.equal(await p.locator("#days .offset").count(),28);
      assert.equal(await p.locator("#scans a").count(),2);
      await p.locator("#days button").nth(4).click();
      assert.match(await p.innerText("#written"),/August 1/);
      assert.match(await p.innerText("#inferred"),/July 31/);
      await p.reload();
      assert.match(await p.innerText("#inferred"),/July 31/);
      await p.click('#visit');
      assert.match(await p.innerText("#written"),/August 22/);
      await p.click('nav a[href="map.html"]');
      await check("map");
      assert.equal(await p.locator("#day option").count(),183);
      assert.match(await p.innerText("#position"),/125\.43 km[\s\S]*0\.37 km/);
      await p.click("#closeup");
      await check("near");
      assert(await p.locator("#day").evaluate(s=>s.clientWidth>150));
      await p.click("#forward");
      assert.notEqual(await p.inputValue("#day"),"1837-11-05");
      await p.click("#back");
      await p.selectOption("#vessel","Howard");
      assert.equal(await p.locator("#day option").count(),24);
      await p.selectOption("#vessel","Oscar");
      await p.locator("#reference a").last().click();
      await check("pairs");
      assert.equal(await p.locator("#grid tbody tr").count(),3);
      await p.locator('#grid a[href^="map.html"]').first().click();
      await p.waitForLoadState("load");
      assert.deepEqual(errors,[]);
      assert.equal(await p.inputValue("#day"),"1837-11-05");
      await p.click('nav a[href="tables.html"]');
      await check("tables");
      assert.equal(await p.locator("#dataset option").count(),14);
      for(const set of await p.locator("#dataset option").evaluateAll(nodes=>nodes.map(n=>n.value))){
        await p.selectOption("#dataset",set);
        assert(await p.locator("#grid tbody tr").count()>0);
        const href=await p.getAttribute("#download","href");
        assert.deepEqual(fs.readFileSync(path.join(site,href)),fs.readFileSync(path.resolve(href)));
        await p.locator("thead button").first().click();
        assert.equal(await p.locator("th").first().getAttribute("aria-sort"),"ascending");
      }
      await p.selectOption("#dataset","icoads");
      await p.fill("#query","008XLS");
      assert.match(await p.innerText("#grid tbody"),/1837-11-06/);
      await p.fill("#query","no-such-id");
      assert.match(await p.innerText("#grid tbody"),/No matches/);
      await p.click("#reset");
      await p.selectOption("#ship","Oscar");
      await p.click("#next");
      assert.match(await p.innerText("#counter"),/^2 /);
      await p.reload();
      assert.equal(await p.inputValue("#ship"),"Oscar");
      assert.match(await p.innerText("#counter"),/^2 /);
      await p.click('nav a[href="storm.html"]');
      await check("storm");
      const initial=await p.innerText("#clock");
      await p.click("#next");
      assert.notEqual(await p.innerText("#clock"),initial);
      assert.equal(await p.locator("#press tr").count(),8);
      assert(await p.locator("#plot circle").count()>10);
      assert.deepEqual(errors,[]);
      await p.close();
      console.log("Pages OK",width);
    }
    const offline=await browser.newPage({offline:true});
    const errors=[];
    offline.on("pageerror",e=>errors.push(e.message));
    for(const file of ["calendar","map","tables"]){
      await offline.goto(pathToFileURL(path.join(site,file+".html")).href);
      assert.deepEqual(errors,[]);
      assert(await offline.locator("main button").count()>0);
    }
    console.log("Local files OK");
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
