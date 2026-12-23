/* P03-C36: composed validation facade. Individual mathematical oracles remain independent. */
(function(root){
'use strict';
function validate(unit){
 const fail=(stage,reason)=>Object.freeze({ok:false,stage,reason});
 if(!root.FondasiLearning||!root.FondasiMathOracle||!root.FondasiSetOracle)return fail('dependencies','missing-validator');
 try{
  root.FondasiLearning.configure(unit);
 }catch(error){return fail('learning-contract','invalid-learning-configuration');}
 if(!unit||typeof unit.title!=='string'||!unit.title.trim()||typeof unit.explore!=='string'||!unit.explore.trim()||typeof unit.guide!=='string'||!unit.guide.trim()||!Array.isArray(unit.hints)||!unit.hints.length||unit.hints.some(h=>typeof h!=='string'||!h.trim())||!Array.isArray(unit.example)||!unit.example.length||unit.example.some(pair=>!Array.isArray(pair)||pair.length!==2||pair.some(x=>typeof x!=='number'||!Number.isFinite(x))))return fail('presentation-contract','invalid-presentation-configuration');
 const model=root.FondasiMathOracle.validate(unit);
 if(!model.ok)return fail('polynomial-table',model.reason||'invalid-model');
 const sets=root.FondasiSetOracle.validate(unit);
 if(!sets.ok)return fail('domain-codomain-range',sets.reason||'invalid-sets');
 return Object.freeze({ok:true,stage:'complete',reason:null});
}
root.FondasiUnitValidator=Object.freeze({validate});
})(window);
