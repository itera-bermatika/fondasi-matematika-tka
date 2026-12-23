#!/usr/bin/env node
// Actual Chromium rendering gate for the four pilot SVGs. Run with Playwright installed.
const { chromium } = require('playwright');
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const root = process.cwd();
const out = path.join(root,'artifacts','p03-a3-r8f6');
fs.mkdirSync(out,{recursive:true});
const mime={'.html':'text/html; charset=utf-8','.svg':'image/svg+xml; charset=utf-8'};
const server=http.createServer((req,res)=>{
  const pathname=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
  const full=path.resolve(root,'.'+pathname);
  if(!full.startsWith(root+path.sep)){res.writeHead(403);return res.end();}
  fs.readFile(full,(err,data)=>{if(err){res.writeHead(404);return res.end('not found');}res.writeHead(200,{'Content-Type':mime[path.extname(full)]||'application/octet-stream'});res.end(data);});
});
(async()=>{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  const port=server.address().port;
  const browser=await chromium.launch({headless:true});
  const results=[];
  let failures=0;
  try{
    for(const item of [{name:'mobile-360',width:360,height:800,scale:1},{name:'desktop-1280',width:1280,height:900,scale:1},{name:'mobile-360-zoom-200',width:360,height:800,scale:2}]){
      const page=await browser.newPage({viewport:{width:item.width,height:item.height},deviceScaleFactor:1});
      const pageErrors=[];
      page.on('pageerror',err=>pageErrors.push(err.message));
      const response=await page.goto('http://127.0.0.1:'+port+'/content/p03/a3-r8f5-visual-test-harness.html',{waitUntil:'load'});
      if(item.scale===2)await page.evaluate(()=>{document.documentElement.style.zoom='200%';});
      await page.locator('img').first().waitFor();
      const check=await page.evaluate(()=>{
        const images=[...document.querySelectorAll('img')].map(img=>({loaded:img.complete&&img.naturalWidth>0,alt:img.getAttribute('alt'),width:img.getBoundingClientRect().width}));
        const viewport=document.documentElement.clientWidth;
        const horizontalOverflow=document.documentElement.scrollWidth>viewport+2;
        const clipped=[...document.querySelectorAll('.panel')].some(el=>el.getBoundingClientRect().right>viewport+2);
        const regions=[...document.querySelectorAll('.diagram-viewport')].map(el=>({scrollable:el.scrollWidth>el.clientWidth+2,keyboardFocusable:el.tabIndex===0}));
        const alternatives=[...document.querySelectorAll('.math-alternative')].map(el=>({text:el.textContent.trim(),withinViewport:el.getBoundingClientRect().right<=viewport+2}));
        const regionLabels=[...document.querySelectorAll('.diagram-viewport')].map(el=>el.getAttribute('aria-label')||'');
        const panelHeadings=[...document.querySelectorAll('.panel > h2')].map(el=>el.textContent.trim());
        const mathExpressions=[...document.querySelectorAll('.math-equation')].map(el=>el.textContent.trim());
        const mathSteps=[...document.querySelectorAll('.math-steps > li')].map(el=>el.textContent.trim());
        const gridCells=[...document.querySelectorAll('.math-grid .math-cell')];
        const mathGrid={count:gridCells.length,selected:gridCells.filter(el=>el.classList.contains('selected')).length,unselected:gridCells.filter(el=>!el.classList.contains('selected')).length,role:document.querySelector('.math-grid')?.getAttribute('role'),name:document.querySelector('.math-grid')?.getAttribute('aria-label')};
        const exercise=alternatives[2]?.text||'';
        const exerciseAnswerLeaked=/9\s*\/\s*12\s*=\s*3\s*\/\s*4/.test(exercise);
        return {images,viewport,horizontalOverflow,clipped,regions,regionLabels,panelHeadings,mathExpressions,mathSteps,mathGrid,alternativesCount:alternatives.length,alternativesVisible:alternatives.every(x=>x.withinViewport),exerciseAnswerLeaked,links:document.querySelectorAll('a').length};
      });
      const focusSequence=[];
      const panChecks=[];
      await page.keyboard.press('Tab');
      for(let k=0;k<8;k++){
        const focus=await page.evaluate(()=>({tag:document.activeElement?.tagName,region:document.activeElement?.classList.contains('diagram-viewport')===true,href:document.activeElement?.getAttribute('href')}));
        focusSequence.push(focus);
        if(k%2===0){
          const before=await page.evaluate(()=>document.activeElement.scrollLeft);
          await page.keyboard.press('ArrowRight');
          await page.waitForTimeout(180);
          const right=await page.evaluate(()=>document.activeElement.scrollLeft);
          await page.keyboard.press('ArrowLeft');
          await page.waitForTimeout(180);
          const left=await page.evaluate(()=>document.activeElement.scrollLeft);
          panChecks.push({region:k/2,before,right,left,forward:item.width>500||right>before,reverse:item.width>500||left<right});
        }
        if(k<7)await page.keyboard.press('Tab');
      }
      const keyboardFocus=focusSequence[0]?.region===true;
      const keyboardOrderValid=focusSequence.length===8&&focusSequence.every((x,i)=>i%2===0?x.region:x.tag==='A'&&x.href?.endsWith('.svg'));
      await page.keyboard.press('Shift+Tab');
      const reverseFocus=await page.evaluate(()=>document.activeElement?.classList.contains('diagram-viewport')===true);
      const keyboardPanValid=panChecks.length===4&&panChecks.every(x=>x.forward&&x.reverse);
      const expectedLabels=['Pecahan senilai:','Contoh C1:','Latihan L2:','Operasi setara:'];
      const regionNamesValid=check.regionLabels.length===4&&check.regionLabels.every((x,i)=>x.startsWith(expectedLabels[i])&&x.includes('digeser horizontal'))&&new Set(check.regionLabels).size===4;
      const mathStructureValid=check.panelHeadings.length===4&&check.mathExpressions.includes('6/8 = 3/4')&&check.mathExpressions.includes('2/5 = 4/10')&&['2x + 6 = 14','2x = 8','x = 4'].every(x=>check.mathExpressions.includes(x))&&check.mathSteps.length===3&&check.mathGrid.count===12&&check.mathGrid.selected===9&&check.mathGrid.unselected===3&&check.mathGrid.role==='img'&&!!check.mathGrid.name;
      const passed=response.status()===200&&check.images.length===4&&check.images.every(i=>i.loaded&&i.alt&&i.width>0)&&!check.horizontalOverflow&&!check.clipped&&check.links===4&&check.alternativesCount===4&&check.alternativesVisible&&!check.exerciseAnswerLeaked&&check.regions.length===4&&check.regions.every(x=>x.keyboardFocusable)&&(item.width<=500?check.regions.every(x=>x.scrollable):true)&&regionNamesValid&&mathStructureValid&&keyboardFocus&&keyboardOrderValid&&reverseFocus&&keyboardPanValid&&pageErrors.length===0;
      if(!passed)failures++;
      await page.screenshot({path:path.join(out,item.name+'.png'),fullPage:true});
      results.push({case:item.name,passed,http_status:response.status(),...check,regionNamesValid,mathStructureValid,keyboardFocus,keyboardPanValid,keyboardOrderValid,reverseFocus,focusSequence,panChecks,pageErrors});
      await page.close();
    }
  }finally{await browser.close();await new Promise(resolve=>server.close(resolve));}
  fs.writeFileSync(path.join(out,'results.json'),JSON.stringify({stage:'P03-A3-R8F21',browser:'Chromium headless',results,failures},null,2)+'\n');
  console.log(JSON.stringify({stage:'P03-A3-R8F21',results,failures}));
  if(failures)process.exitCode=1;
})().catch(e=>{console.error(e);server.close();process.exitCode=1;});
