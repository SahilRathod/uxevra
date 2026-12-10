// Optional read-only baseline. Requires an already installed Playwright package and browsers.
// Usage: node scripts/browser_audit.mjs http://localhost:5173/ /tmp/nova-audit / /projects
import { mkdir, writeFile } from 'node:fs/promises';
import { resolve, sep } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const [baseArg, outArg, ...routesArg] = process.argv.slice(2);
if (!baseArg || !outArg) {
  console.error('Usage: node scripts/browser_audit.mjs LOCAL_URL OUTPUT_DIR [PATHS...]');
  process.exit(2);
}
const base = new URL(baseArg);
if (!['http:', 'https:'].includes(base.protocol) || !['localhost','127.0.0.1','[::1]'].includes(base.hostname) || base.username || base.password) {
  throw new Error('Only authorized loopback servers are supported');
}
const out = resolve(outArg), source = resolve(fileURLToPath(new URL('..', import.meta.url)));
if (out === source || out.startsWith(source + sep)) throw new Error('Output must be outside the skill directory');
const routes = (routesArg.length ? routesArg : ['/']).map(p => {
  const u = new URL(p, base);
  if (u.origin !== base.origin) throw new Error('Routes must stay on the local origin');
  return u.href;
});
await mkdir(out,{recursive:true});
let playwright;
try { playwright = await import('playwright'); }
catch (first) {
  try { const requireFromProject=createRequire(resolve(process.cwd(),'package.json')); playwright=requireFromProject('playwright'); }
  catch (error) {
    await writeFile(resolve(out,'browser-audit.json'),JSON.stringify({status:'blocked',reason:'Playwright unavailable in skill or current authorized project; no installation attempted',detail:String(error)},null,2));
    process.exit(1);
  }
}
const results=[];
for (const engine of ['chromium','firefox','webkit']) {
  let browser;
  try { browser=await playwright[engine].launch({headless:true}); }
  catch (error) {results.push({engine,status:'blocked',reason:String(error)});continue;}
  try {
    for (const width of [390,768,1440]) for (const [index,url] of routes.entries()) {
      const context=await browser.newContext({viewport:{width,height:900},reducedMotion:'reduce',serviceWorkers:'block'});
      const page=await context.newPage();
      const consoleErrors=[],pageErrors=[],requestFailures=[],blockedExternal=[],httpErrors=[];
      await context.route('**/*', async route=>{
        const req=route.request(), target=new URL(req.url());
        if (target.origin!==base.origin || !['GET','HEAD','OPTIONS'].includes(req.method())) {blockedExternal.push({url:req.url(),method:req.method()});return route.abort();}
        return route.continue();
      });
      page.on('console',msg=>{if(msg.type()==='error')consoleErrors.push(msg.text());});
      page.on('pageerror',error=>pageErrors.push(String(error)));
      page.on('requestfailed',req=>requestFailures.push({url:req.url(),error:req.failure()?.errorText}));
      page.on('response',res=>{if(res.status()>=400)httpErrors.push({url:res.url(),status:res.status()});});
      const record={engine,browserVersion:browser.version(),width,url,status:'not_tested',consoleErrors,pageErrors,requestFailures,blockedExternal,httpErrors};
      try {
        const response=await page.goto(url,{waitUntil:'domcontentloaded',timeout:15000});
        if(new URL(page.url()).origin!==base.origin) throw new Error('Navigation left local origin');
        await page.locator('body').waitFor({timeout:5000});
        record.httpStatus=response?.status();
        record.document=await page.evaluate(()=>({title:document.title,viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth,overflow:Math.max(0,document.documentElement.scrollWidth-innerWidth),headings:document.querySelectorAll('h1').length,brokenImages:[...document.images].filter(i=>i.complete&&!i.naturalWidth).length,reducedMotion:matchMedia('(prefers-reduced-motion: reduce)').matches}));
        await page.evaluate(()=>document.fonts.ready);
        record.visualCapture=await page.evaluate(()=>{
          const visible=[...document.querySelectorAll('body *')].filter(e=>{
            const r=e.getBoundingClientRect(),s=getComputedStyle(e);
            return r.width>0 && r.height>0 && r.bottom>0 && r.top<innerHeight && s.visibility==='visible' && s.display!=='none' && Number(s.opacity)>0;
          });
          const candidates=visible.filter(e=>e.matches('h1,h2,h3,h4,h5,h6,nav,header,main,section,article,aside,footer,button,a,input,select,img,canvas,video,svg') || [...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()));
          return {width:innerWidth,height:innerHeight,totalCandidates:candidates.length,truncated:candidates.length>2000,
            fontFaces:[...document.fonts].map(f=>({family:f.family,status:f.status,weight:f.weight,style:f.style})),
            elements:candidates.slice(0,2000).map((e,i)=>{
              const r=e.getBoundingClientRect(),s=getComputedStyle(e);
              const textLength=[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent.trim()).join(' ').length;
              return {id:'element-'+i,role:e.getAttribute('role')||e.tagName.toLowerCase(),x:r.x,y:r.y,width:r.width,height:r.height,
                textLength,fontFamily:s.fontFamily,fontSize:parseFloat(s.fontSize),fontWeight:s.fontWeight,
                lineHeight:s.lineHeight==='normal'?null:parseFloat(s.lineHeight),letterSpacing:s.letterSpacing,
                fontStyle:s.fontStyle,fontStretch:s.fontStretch,fontVariationSettings:s.fontVariationSettings};
            })};
        });
        const screenshot=engine+'-'+width+'-'+index+'.png';
        await page.screenshot({path:resolve(out,screenshot),fullPage:true,timeout:10000});
        record.screenshot=screenshot;
        record.status=blockedExternal.length?'partial':(record.httpStatus>=400||record.document.overflow>1||pageErrors.length||consoleErrors.length||requestFailures.length||httpErrors.length?'findings':'observed');
      } catch(error) {record.status='blocked';record.reason=String(error);}
      finally {await context.close();results.push(record);}
    }
  } finally {await browser.close();}
}
await writeFile(resolve(out,'browser-audit.json'),JSON.stringify({scope:'read-only local rendering baseline, not functional or accessibility acceptance',results},null,2));
console.log('Report:',resolve(out,'browser-audit.json'));
if(results.some(r=>['blocked','findings','partial'].includes(r.status))) process.exitCode=1;
