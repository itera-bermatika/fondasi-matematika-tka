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
    else {
      const svg = fs.readFileSync(a.path,'utf8');
      if (!/<svg\b/.test(svg) || !/<title\b/.test(svg) || !/<desc\b/.test(svg)) errors.push('SVG missing title/desc '+a.id);
      if (/<script\b|<foreignObject\b|\bon\w+\s*=|\bhref\s*=\s*["']https?:/i.test(svg)) errors.push('SVG contains disallowed active/external content '+a.id);
    }
  }
  if (!Array.isArray(d.objectives) || d.objectives.length === 0 || !Array.isArray(d.worked_examples) || d.worked_examples.length === 0) errors.push('missing instructional substance');
  if (!Array.isArray(d.diagnostic.choices) || !d.diagnostic.choices.some(c=>c.key===d.diagnostic.correct)) errors.push('invalid diagnostic key');
  if (d.quality_checks.official_verbatim_verified === true && (!Array.isArray(d.source_scope.verified_official_bullets) || d.source_scope.verified_official_bullets.length===0 || !Number.isInteger(d.source_scope.verified_printed_page))) errors.push('source verification missing evidence');
  if (d.quality_checks.independent_academic_signoff !== false) errors.push('unsupported independent signoff');
  if (d.diagnostic.access_blocking !== false || d.quality_checks.diagnostic_access_blocking !== false) errors.push('diagnostic blocks access');
  if (d.freeze !== 'DO_NOT_FREEZE') errors.push('freeze gate mismatch');
  console.log(JSON.stringify({path,unit_id:d.unit_id,passed:errors.length===0,errors}));
  if (errors.length) failures++;
}
process.exitCode = failures ? 1 : 0;
