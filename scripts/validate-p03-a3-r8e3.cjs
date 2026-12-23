#!/usr/bin/env node
// P03-A3-R8E3 canonical pilot validator. Run: node scripts/validate-p03-a3-r8e3.cjs
const fs = require('node:fs');
const paths = [
  'content/p03/a3-r8e3-normalized-sd-pilot.json',
  'content/p03/a3-r8e3-normalized-smp-pilot.json'
];
let failures = 0;
for (const path of paths) {
  const d = JSON.parse(fs.readFileSync(path, 'utf8'));
  const errors = [];
  const required = ['unit_id','parent_subelement_id','level','title','source_scope','objectives','orientation','concepts','worked_examples','exercises','assessment_rubric','diagnostic','visual_assets','quality_checks','status'];
  for (const key of required) if (d[key] === undefined || d[key] === null) errors.push('missing '+key);
  const ids = new Set(d.exercises.map(e => e.id));
  const assetIds = new Set(d.visual_assets.map(a => a.id));
  if (ids.size !== d.exercises.length) errors.push('duplicate exercise id');
  if (assetIds.size !== d.visual_assets.length) errors.push('duplicate asset id');
  for (const e of d.exercises) {
    const row = d.assessment_rubric.item_criteria.find(r => r.exercise_id === e.id);
    if (!row || e.rubric_item_id !== e.id) errors.push('missing rubric '+e.id);
    else if (row.max_points !== e.points || row.criteria.reduce((s,c) => s+c.points,0) !== e.points) errors.push('rubric mismatch '+e.id);
  }
  if (d.assessment_rubric.item_criteria.length !== ids.size || d.assessment_rubric.item_criteria.some(r=>!ids.has(r.exercise_id))) errors.push('orphan rubric');
  if (d.assessment_rubric.total_points !== d.exercises.reduce((s,e)=>s+e.points,0)) errors.push('total points mismatch');
  for (const item of [...d.exercises,...d.worked_examples]) for (const id of item.visual_asset_ids || []) if (!assetIds.has(id)) errors.push('missing asset '+id);
  for (const a of d.visual_assets) {
    if (!a.alt_text || !a.path.endsWith('.svg')) errors.push('invalid visual '+a.id);
    if (!fs.existsSync(a.path)) errors.push('missing file '+a.path);
  }
  if (d.diagnostic.access_blocking !== false || d.quality_checks.diagnostic_access_blocking !== false) errors.push('diagnostic blocks access');
  if (d.freeze !== 'DO_NOT_FREEZE') errors.push('freeze gate mismatch');
  console.log(JSON.stringify({path,unit_id:d.unit_id,passed:errors.length===0,errors}));
  if (errors.length) failures++;
}
process.exitCode = failures ? 1 : 0;
