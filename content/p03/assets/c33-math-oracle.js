/* P03-C33: restricted polynomial table oracle. No eval, parsing or automatic student grading. */
(function(root){
'use strict';
function validate(unit){
 const model=unit&&unit.model;
 if(!model||!Array.isArray(model.coefficients)||!Array.isArray(unit.example))return Object.freeze({ok:false,reason:'model-or-example-missing'});
 const coeff=model.coefficients;
 if(coeff.length<2||coeff.length>3||coeff.some(v=>typeof v!=='number'||!Number.isFinite(v)))return Object.freeze({ok:false,reason:'invalid-coefficients'});
 if((coeff.length===2&&model.kind!=='linear')||(coeff.length===3&&model.kind!=='quadratic')||(coeff.length===3&&coeff[0]===0))return Object.freeze({ok:false,reason:'invalid-model-kind'});
 if(unit.example.length===0||unit.example.some(pair=>!Array.isArray(pair)||pair.length!==2||pair.some(v=>typeof v!=='number'||!Number.isFinite(v))))return Object.freeze({ok:false,reason:'invalid-example'});
 const mismatches=[];
 unit.example.forEach(([x,y],index)=>{
  const expected=coeff.reduce((acc,c)=>acc*x+c,0);
  if(!Number.isFinite(expected)||Math.abs(expected-y)>1e-9*Math.max(1,Math.abs(expected),Math.abs(y)))mismatches.push(index);
 });
 return Object.freeze({ok:mismatches.length===0,reason:mismatches.length?'table-mismatch':null,mismatches:Object.freeze(mismatches)});
}
root.FondasiMathOracle=Object.freeze({validate});
})(window);
