/* P03-C43: opt-in model dispatcher; existing C36 and student template remain unchanged. */
(function(root){
'use strict';
const fail=(stage,reason)=>Object.freeze({ok:false,stage,reason});
function validate(unit){
 if(!unit||typeof unit!=='object'||!unit.model||typeof unit.model.kind!=='string')return fail('model-contract','missing-model');
 const kind=unit.model.kind;
 if(kind==='linear'||kind==='quadratic'){
  if(!root.FondasiUnitValidator)return fail('dependencies','missing-polynomial-validator');
  return root.FondasiUnitValidator.validate(unit);
 }
 if(kind==='shifted-reciprocal'){
  if(!root.FondasiLearning||!root.FondasiRationalOracle)return fail('dependencies','missing-rational-validator');
  try{root.FondasiLearning.configure(unit);}catch(e){return fail('learning-contract','invalid-learning-configuration');}
  if(typeof unit.title!=='string'||!unit.title.trim()||typeof unit.explore!=='string'||!unit.explore.trim()||typeof unit.guide!=='string'||!unit.guide.trim()||!Array.isArray(unit.hints)||!unit.hints.length||unit.hints.some(x=>typeof x!=='string'||!x.trim()))return fail('presentation-contract','invalid-presentation-configuration');
  const result=root.FondasiRationalOracle.validate(unit);
  return result.ok?Object.freeze({ok:true,stage:'complete',reason:null}):fail('rational-mathematics',result.reason);
 }
 return fail('model-contract','unsupported-model');
}
root.FondasiMultiModelValidator=Object.freeze({validate});
})(window);
