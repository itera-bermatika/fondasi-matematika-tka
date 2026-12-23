#!/usr/bin/env node
// Static accessibility/visual-metadata gate; not a browser or screen-reader test.
const fs=require('node:fs');
const assert=require('node:assert/strict');
const units=['content/p03/a3-r8e3-normalized-sd-pilot.json','content/p03/a3-r8e3-normalized-smp-pilot.json'];
let failed=0;
for(const file of units){
  const unit=JSON.parse(fs.readFileSync(file,'utf8'));
  for(const asset of unit.visual_assets){
    const issues=[];
    const svg=fs.readFileSync(asset.path,'utf8');
    const root=svg.match(/<svg\b([^>]*)>/);
    if(!root)issues.push('missing svg root');
    else{
      if(!/\bviewBox\s*=\s*["'][^"']+["']/.test(root[1]))issues.push('missing viewBox');
      if(!/\brole\s*=\s*["']img["']/.test(root[1]))issues.push('missing image role');
      const labelled=root[1].match(/\baria-labelledby\s*=\s*["']([^"']+)["']/);
      if(!labelled)issues.push('missing aria-labelledby');
      else for(const id of labelled[1].split(/\s+/)){
        if(!new RegExp('<(?:title|desc)\\b[^>]*\\bid=["\\x27]'+id+'["\\x27]').test(svg))issues.push('unresolved accessible label '+id);
      }
    }
    if(!/<title\b[^>]*>[^<]+<\/title>/.test(svg))issues.push('missing meaningful title');
    if(!/<desc\b[^>]*>[^<]+<\/desc>/.test(svg))issues.push('missing meaningful description');
    if(!asset.alt_text || asset.alt_text.trim().length<20)issues.push('missing informative alt text');
    if(/<script\b|<foreignObject\b|\bon\w+\s*=|<image\b/i.test(svg))issues.push('active or external SVG features');
    if(asset.path.includes('exercise-l2')&&/9\/12\s*=\s*3\/4/.test(svg))issues.push('exercise visual discloses answer');
    if(issues.length)failed++;
    console.log(JSON.stringify({unit:unit.unit_id,asset:asset.id,passed:issues.length===0,issues}));
  }
}
if(failed)process.exitCode=1;
