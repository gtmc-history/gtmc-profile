import { chromium } from 'playwright';
import fs from 'node:fs/promises';
const browser=await chromium.launch({headless:true});
const files=['index.html','projects.html','research.html','talks.html','media.html','about.html','card.html'];
const results=[];
await fs.mkdir('qa-results',{recursive:true});
for(const width of [1440,768,390,320]){
 const page=await browser.newPage({viewport:{width,height:900},deviceScaleFactor:1});
 await page.route('**/*',route=>{const u=new URL(route.request().url());return u.hostname==='127.0.0.1'?route.continue():route.abort()});
 let errors=[]; page.on('pageerror',e=>errors.push(e.message));
 for(const file of files){
  errors=[];await page.goto('http://127.0.0.1:8000/'+file);await page.evaluate(()=>document.fonts.ready);
  await page.locator('img').evaluateAll(imgs=>Promise.all(imgs.map(i=>{i.loading='eager';return i.decode().catch(()=>{})})));
  const details=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth+2,brokenImages:[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.getAttribute('src')),overflowElements:[...document.querySelectorAll('main *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.right>innerWidth+3&&getComputedStyle(e).position!=='absolute'}).slice(0,8).map(e=>e.className?.baseVal||e.className||e.tagName),coverClips:[...document.querySelectorAll('.v5-cover')].flatMap(c=>{const a=c.getBoundingClientRect();return [...c.querySelectorAll('.v5-cover-top,.v5-cover-foot,.v5-research-main,.v5-photo-main,.v5-tool-main,.v5-workshop-main,.v5-news-title')].filter(x=>{const b=x.getBoundingClientRect();return b.width>0&&(b.right>a.right+2||b.bottom>a.bottom+2||b.left<a.left-2||b.top<a.top-2)}).map(x=>x.className)}),h1:document.querySelectorAll('h1').length}));
  let filterOK=true,menuOK=true;
  if(file==='index.html'){await page.locator('[data-filter="역사 콘텐츠"]').click();filterOK=await page.locator('.gp-project:visible').count()===2;await page.locator('[data-filter="전체"]').click();filterOK&&=await page.locator('.gp-project:visible').count()===5}
  if(width<=760){const menu=page.locator('.gp-menu-toggle');await menu.click();menuOK=await menu.getAttribute('aria-expanded')==='true'&&await page.locator('#gp-nav').isVisible();await page.keyboard.press('Escape');menuOK&&=await menu.getAttribute('aria-expanded')==='false'}
  await page.evaluate(()=>document.activeElement?.blur()); if(width===1440||width===390)await page.screenshot({path:'qa-results/'+file.replace('.html','')+'-'+width+'.png',fullPage:true});
  results.push({file,width,...details,filterOK,menuOK,errors:[...errors]});
 }
 await page.close();
}
await browser.close();await fs.writeFile('qa-results/report.json',JSON.stringify(results,null,2));console.log(JSON.stringify(results,null,2));if(results.some(r=>r.overflow||r.overflowElements.length||r.coverClips.length||r.brokenImages.length||!r.filterOK||!r.menuOK||r.errors.length||r.h1!==1))process.exitCode=1;
