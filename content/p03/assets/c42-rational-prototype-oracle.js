/* P03-C42: isolated rational-function prototype; not wired into the student template. */
(function(root){
'use strict';
const finite=x=>typeof x==='number'&&Number.isFinite(x);
const close=(x,y)=>Math.abs(x-y)<=1e-10*Math.max(1,Math.abs(x),Math.abs(y));
const sameSet=(a,b)=>a.length===b.length&&a.every(x=>b.some(y=>close(x,y)));
const fail=reason=>Object.freeze({ok:false,reason});
function validate(unit){
 if(!unit||!unit.model||unit.model.kind!=='shifted-reciprocal')return fail('unsupported-model');
 const {a,h,k}=unit.model;
 if(![a,h,k].every(finite)||a===0)return fail('invalid-coefficients');
 const domain=unit.domain,codomain=unit.codomain,range=unit.range;
 if(!domain||!codomain||!range||codomain.kind!=='real')return fail('invalid-declarations');
 const evaluate=x=>a/(x-h)+k;
 if(domain.kind==='finite'){
  const xs=domain.values;
  if(!Array.isArray(xs)||xs.length===0||xs.some(x=>!finite(x)||x===h)||new Set(xs).size!==xs.length)return fail('invalid-finite-domain');
  const ys=xs.map(evaluate);
  if(ys.some(y=>!finite(y)))return fail('nonfinite-output');
  if(!Array.isArray(unit.example)||unit.example.length!==xs.length||unit.example.some((p,i)=>!Array.isArray(p)||p.length!==2||p[0]!==xs[i]||!finite(p[1])||!close(p[1],ys[i])))return fail('incorrect-table');
  if(range.kind!=='finite'||!Array.isArray(range.values)||range.values.some(y=>!finite(y))||new Set(range.values).size!==range.values.length||!sameSet(range.values,[...new Set(ys)]))return fail('incorrect-finite-range');
  return Object.freeze({ok:true,reason:null});
 }
 if(domain.kind==='real-except'){
  if(domain.excluded!==h)return fail('incorrect-domain-exclusion');
  if(range.kind!=='real-except'||range.excluded!==k)return fail('incorrect-range-exclusion');
  return Object.freeze({ok:true,reason:null});
 }
 return fail('unsupported-domain');
}
root.FondasiRationalOracle=Object.freeze({validate});
})(window);
