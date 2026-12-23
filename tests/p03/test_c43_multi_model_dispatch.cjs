'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'../../content/p03/assets');
function setup(){
 const ctx=vm.createContext({window:{}});
 for(const file of ['c28-shared-learning.js','c33-math-oracle.js','c34-set-oracle.js','c36-unit-validator.js','c42-rational-prototype-oracle.js','c43-multi-model-validator.js','c30-unit-template-config.js','c31-quadratic-template-config.js','c43-rational-prototype-config.js'])
 vm.runInContext(fs.readFileSync(path.join(root,file),'utf8'),ctx,{filename:file});
 return ctx.window;
}
const copy=x=>JSON.parse(JSON.stringify(x));
test('linear configuration passes dispatch',()=>{const w=setup();assert.equal(w.FondasiMultiModelValidator.validate(w.FondasiUnitTemplate).ok,true)});
test('quadratic configuration passes dispatch',()=>{const w=setup();assert.equal(w.FondasiMultiModelValidator.validate(w.FondasiQuadraticTemplate).ok,true)});
test('rational prototype passes dispatch',()=>{const w=setup();assert.equal(w.FondasiMultiModelValidator.validate(w.FondasiRationalPrototype).ok,true)});
test('incorrect rational range is rejected',()=>{const w=setup(),u=copy(w.FondasiRationalPrototype);u.range.values=[1,2,4,6];assert.equal(w.FondasiMultiModelValidator.validate(u).stage,'rational-mathematics')});
test('rational pole in domain is rejected',()=>{const w=setup(),u=copy(w.FondasiRationalPrototype);u.domain.values[1]=1;assert.equal(w.FondasiMultiModelValidator.validate(u).reason,'invalid-finite-domain')});
test('incorrect polynomial table remains rejected',()=>{const w=setup(),u=copy(w.FondasiQuadraticTemplate);u.example[2][1]=0;assert.equal(w.FondasiMultiModelValidator.validate(u).ok,false)});
test('unknown model is rejected',()=>{const w=setup(),u=copy(w.FondasiRationalPrototype);u.model.kind='generic-rational';assert.equal(w.FondasiMultiModelValidator.validate(u).reason,'unsupported-model')});
test('invalid rational learning contract rejected',()=>{const w=setup(),u=copy(w.FondasiRationalPrototype);u.stages=[];assert.equal(w.FondasiMultiModelValidator.validate(u).stage,'learning-contract')});
test('invalid rational presentation rejected',()=>{const w=setup(),u=copy(w.FondasiRationalPrototype);u.hints=[];assert.equal(w.FondasiMultiModelValidator.validate(u).stage,'presentation-contract')});
test('dispatcher does not expose scoring or persistence',()=>{const w=setup();assert.deepEqual(Object.keys(w.FondasiMultiModelValidator),['validate'])});
