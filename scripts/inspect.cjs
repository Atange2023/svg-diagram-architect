// node inspect.cjs file.svg [preview.png]  (requires Playwright + Chromium)
const {chromium} = require("playwright")
const fs = require("node:fs")
;(async()=>{
 const [, ,file,out] = process.argv
 const browser=await chromium.launch({channel:process.env.BROWSER_CHANNEL || undefined})
 try {
 const page=await browser.newPage({viewport:{width:1600,height:900}})
 await page.route("**/*",route=>route.abort())
 const raw=fs.readFileSync(file,"utf8")
 if(/<script\b|\son\w+\s*=|<foreignObject\b/i.test(raw)) throw Error("Only static input supported")
 await page.setContent('<style>body{margin:0}svg{display:block;width:100%;height:auto}</style>'+raw)
 await page.evaluate(()=>document.fonts.ready)
 const results=await page.evaluate(()=>[...document.querySelectorAll('svg:not(svg svg)')].map((s,i)=>{
 const box=s.getBoundingClientRect(), issues=[]
 const labels=[...s.querySelectorAll('text')].map(t=>[t.textContent.trim(),t.getBoundingClientRect()])
 if(!s.querySelector(':scope > title')||!s.querySelector(':scope > desc')||s.getAttribute('role')!=='img')issues.push("缺少无障碍信息")
 for(const [j,[name,a]] of labels.entries()){
 if(!a.width||a.left<box.left-1||a.right>box.right+1||a.top<box.top-1||a.bottom>box.bottom+1) issues.push("不可见或出界 "+name)
 for(const [other,b] of labels.slice(0,j)){
 const dx=Math.min(a.right,b.right)-Math.max(a.left,b.left),dy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)
 if(dx>2&&dy>2)issues.push([other,name,Math.round(dx),Math.round(dy)])
 }}
 return {figure:i+1,labels:labels.length,issues}
 }))
 if(!results.length)throw Error("No SVG")
 console.log(JSON.stringify(results,null,1))
 if(out)await page.locator("svg").first().screenshot({path:out})
 if(results.some(r=>r.issues.length))process.exitCode=1
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=2})
