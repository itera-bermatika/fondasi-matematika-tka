/* P03-C38: dependency-free Node smoke tests for the three validators and configurations. */
'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const base=path.resolve(__dirname,'../../content/p03/assets');
const context=vm.createContext({window:{}});
for(const file of [
 'c33-math-oracle.js','c34-set-oracle.js','c30-unit-template-config.js',
 'c31-quadratic-template-config.js'
])vm.runInContext(fs.readFileSync(path.join(base,file),'utf8'),context,{filename:file});
const w=context.window;
const clone=u=>JSON.parse(JSON.stringify(u));
test('both canonical polynomial tables agree with model',()=>{
 for(const u of [w.FondasiUnitTemplate,w.FondasiQuadraticTemplate])
  assert.equal(w.FondasiMathOracle.validate(u).ok,true);
});
test('both finite domain, codomain and range declarations agree',()=>{
 for(const u of [w.FondasiUnitTemplate,w.FondasiQuadraticTemplate])
  assert.equal(w.FondasiSetOracle.validate(u).ok,true);
});
test('tampered table is rejected by both oracles',()=>{
 const u=clone(w.FondasiQuadraticTemplate);
 u.example[2][1]=0;
 assert.equal(w.FondasiMathOracle.validate(u).ok,false);
 assert.equal(w.FondasiSetOracle.validate(u).ok,false);
});
test('tampered range is rejected',()=>{
 const u=clone(w.FondasiQuadraticTemplate);
 u.range.values=[-1,0,4];
 assert.equal(w.FondasiSetOracle.validate(u).reason,'incorrect-finite-range');
});
test('finite codomain may be a proper superset of range',()=>{
 const u=clone(w.FondasiUnitTemplate);
 u.codomain={kind:'finite',values:[-1,1,3,7]};
 assert.equal(w.FondasiSetOracle.validate(u).ok,true);
});
test('finite codomain missing a function value is rejected',()=>{
 const u=clone(w.FondasiUnitTemplate);
 u.codomain={kind:'finite',values:[-1,1]};
 assert.equal(w.FondasiSetOracle.validate(u).reason,'codomain-excludes-output');
});
test('nearby but distinct domain values are not duplicates',()=>{
 const u={model:{kind:'linear',coefficients:[1,0]},
 domain:{kind:'finite',values:[0,1e-10]},codomain:{kind:'real'},
 range:{kind:'finite',values:[0,1e-10]},example:[[0,0],[1e-10,1e-10]]};
 assert.equal(w.FondasiSetOracle.validate(u).ok,true);
});
test('real quadratic range must include vertex and correct orientation',()=>{
 const u={model:{kind:'quadratic',coefficients:[1,-4,3]},
 domain:{kind:'real'},codomain:{kind:'real'},
 range:{kind:'interval',boundary:'lower',value:-1,inclusive:true}};
 assert.equal(w.FondasiSetOracle.validate(u).ok,true);
 u.range.inclusive=false;
 assert.equal(w.FondasiSetOracle.validate(u).ok,false);
});
test('non-finite computed outputs are rejected',()=>{
 const u={model:{kind:'quadratic',coefficients:[1e308,1,1]},
 domain:{kind:'finite',values:[1e308]},codomain:{kind:'real'},
 range:{kind:'finite',values:[0]},example:[[1e308,0]]};
 assert.equal(w.FondasiSetOracle.validate(u).reason,'nonfinite-output');
});
test('finite domain must be covered exactly by table',()=>{
 const u=clone(w.FondasiUnitTemplate);
 u.example.pop();
 assert.equal(w.FondasiSetOracle.validate(u).reason,'table-does-not-cover-domain');
});
