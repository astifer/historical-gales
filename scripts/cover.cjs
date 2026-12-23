// Render the repository banner with the same offline fonts and illustration as the article.
const {chromium}=require(process.env.PLAYWRIGHT_PATH || "playwright");
const {pathToFileURL}=require("node:url");
(async()=>{
  const browser=await chromium.launch();
  try{
    const page=await browser.newPage({viewport:{width:1280,height:300},offline:true});
    await page.goto(pathToFileURL("docs/index.html").href);
    await page.evaluate(()=>{
      const mast=document.querySelector(".brand");
      const icon=mast.querySelector("svg");
      const defs=document.querySelector("body>svg");
      document.body.replaceChildren(defs,mast);
      icon.setAttribute("width",80);
      icon.setAttribute("height",80);
      const witness=document.createElement("div");
      witness.className="visit";
      witness.innerHTML="<span>Sarah · 21 августа</span><i></i><span>Roscoe · 22 августа</span>";
      document.body.append(witness);
    });
    await page.addStyleTag({content:`
      body {height:300px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;padding-left:55px;
        background:linear-gradient(90deg,#021022e6,#03152cbd 35%,transparent 67%),url("web/gale.webp") center 43%/cover}
      .brand {font:400 69px/1.15 var(--book);gap:19px;letter-spacing:-.025em}
      .visit {margin:20px 0 0 6px;border-top:1px solid #9e8559;padding-top:18px;display:flex;align-items:center;gap:23px;color:var(--foam);font:400 28px/1 var(--book)}
      .visit span+ i+span {color:var(--gold)}
      i {width:8px;height:8px;transform:rotate(45deg);background:var(--gold)}
    `});
    await page.evaluate(async()=>{
      const painting=new Image();
      painting.src="web/gale.webp";
      await Promise.all([painting.decode(),document.fonts.ready]);
    });
    await page.screenshot({path:"docs/cover.png"});
  }finally{await browser.close()}
})().catch(error=>{console.error(error);process.exitCode=1});
