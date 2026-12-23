'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const context=vm.createContext({window:{}});
vm.runInContext(fs.readFileSync(path.resolve(__dirname,'../../content/p03/assets/c42-rational-prototype-oracle.js'),'utf8'),context);
const validate=context.window.FondasiRationalOracle.validate;
const finite=()=>({model:{kind:'shifted-reciprocal',a:2,h:1,k:3},
 domain:{kind:'finite',values:[-1,0,2,3]},codomain:{kind:'real'},
 range:{kind:'finite',values:[2,1,5,4]},example:[[-1,2],[0,1],[2,5],[3,4]]});
const real=()=>({model:{kind:'shifted-reciprocal',a:2,h:1,k:3},
 domain:{kind:'real-except',excluded:1},codomain:{kind:'real'},
 range:{kind:'real-except',excluded:3}});
test('finite domain sample is valid',()=>assert.equal(validate(finite()).ok,true));
test('real domain and range exclude pole and horizontal asymptote',()=>assert.equal(validate(real()).ok,true));
test('pole cannot occur in finite domain',()=>{const u=finite();u.domain.values[1]=1;assert.equal(validate(u).reason,'invalid-finite-domain')});
test('real domain must exclude correct pole',()=>{const u=real();u.domain.excluded=0;assert.equal(validate(u).reason,'incorrect-domain-exclusion')});
test('real range must exclude correct asymptote',()=>{const u=real();u.range.excluded=2;assert.equal(validate(u).reason,'incorrect-range-exclusion')});
test('zero numerator coefficient is rejected',()=>{const u=real();u.model.a=0;assert.equal(validate(u).reason,'invalid-coefficients')});
test('finite range must match outputs',()=>{const u=finite();u.range.values[0]=3;assert.equal(validate(u).reason,'incorrect-finite-range')});
test('table must agree with rational formula',()=>{const u=finite();u.example[0][1]=3;assert.equal(validate(u).reason,'incorrect-table')});
test('finite domain cannot repeat values',()=>{const u=finite();u.domain.values[1]=-1;assert.equal(validate(u).reason,'invalid-finite-domain')});
test('unsupported model is rejected',()=>{const u=finite();u.model.kind='quadratic';assert.equal(validate(u).reason,'unsupported-model')});
