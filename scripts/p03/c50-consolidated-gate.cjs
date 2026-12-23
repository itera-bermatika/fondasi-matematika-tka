#!/usr/bin/env node
/* P03-C50: conservative local gate. PASS means only structural checks passed,
 * never substitutes for browser CI, independent academic review, or pilot. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process');
const root=path.resolve(__dirname,'../..');
const rel=p=>path.join(root,p);
const required=[
 'content/p03/assets/c43-multi-model-validator.js',
 'content/p03/assets/c45-rational-guided-steps.js',
 'content/p03/assets/c46-rational-graph.js',
 'content/p03/assets/c47-rational-parameters.js',
 'content/p03/assets/c48-rational-inquiry.js',
 'content/p03/assets/c49-rational-consistency.js',
 'content/p03/c47-rational-parameter-preview.html',
 'tests/p03/test_c43_multi_model_dispatch.cjs',
 'tests/p03/test_c44_three_model_preview.py',
 'tests/p03/test_c45_rational_guided.py',
 'tests/p03/test_c46_rational_graph.py',
 'tests/p03/test_c47_rational_parameters.py',
 'tests/p03/test_c49_rational_consistency.cjs'
];
let failures=0;
function check(label,ok){console.log((ok?'PASS ':'FAIL ')+label);if(!ok)failures++;}
for(const file of required)check('file '+file,fs.existsSync(rel(file)));
const html=fs.existsSync(rel('content/p03/c47-rational-parameter-preview.html'))?fs.readFileSync(rel('content/p03/c47-rational-parameter-preview.html'),'utf8'):'';
for(const script of ['c43-multi-model-validator','c45-rational-guided-steps','c46-rational-graph','c47-rational-parameters','c48-rational-inquiry','c49-rational-consistency'])check('script linked '+script,html.includes('assets/'+script+'.js'));
for(const mount of ['FondasiRationalGuidance.mount','FondasiRationalParameters.mount','FondasiRationalInquiry.mount','FondasiRationalConsistency.mount'])check('mounted '+mount,html.includes(mount));
check('rational-only inquiry',html.includes("if(selected==='rational')"));
for(const file of required.filter(x=>x.endsWith('.js')||x.endsWith('.cjs'))){
 if(!fs.existsSync(rel(file)))continue;
 const result=cp.spawnSync(process.execPath,['--check',rel(file)],{encoding:'utf8'});
 check('syntax '+file,result.status===0);
}
for(const file of ['tests/p03/test_c43_multi_model_dispatch.cjs','tests/p03/test_c49_rational_consistency.cjs']){
 if(!fs.existsSync(rel(file)))continue;
 const result=cp.spawnSync(process.execPath,[rel(file)],{encoding:'utf8'});
 check('node test '+file,result.status===0);
 if(result.status!==0)console.error((result.stderr||result.stdout||'').slice(0,1200));
}
console.log('STRUCTURAL_GATE='+(failures?'FAIL':'PASS'));
console.log('RELEASE_GATE=NO_GO (browser CI, accessibility and independent academic review require separate evidence)');
process.exitCode=failures?1:0;
