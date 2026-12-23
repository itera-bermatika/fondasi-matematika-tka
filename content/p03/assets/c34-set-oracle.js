/* P03-C34: domain/codomain/range oracle for explicitly declared polynomial domains. */
(function(root){
'use strict';
const finite=x=>typeof x==='number'&&Number.isFinite(x);
const equal=(a,b)=>Math.abs(a-b)<=1e-9*Math.max(1,Math.abs(a),Math.abs(b));
const unique=xs=>xs.filter((x,i)=>xs.findIndex(y=>equal(x,y))===i).sort((a,b)=>a-b);
const same=(a,b)=>a.length===b.length&&a.every((x,i)=>equal(x,b[i]));
function validate(unit){
 const fail=reason=>Object.freeze({ok:false,reason});
 const d=unit&&unit.domain, c=unit&&unit.codomain, r=unit&&unit.range;
 const m=unit&&unit.model;
 if(!d||!c||!r||!m||!Array.isArray(m.coefficients)||!['linear','quadratic'].includes(m.kind))return fail('missing-declarations');
 const coeff=m.coefficients;
 if(coeff.length!==(m.kind==='linear'?2:3)||coeff.some(x=>!finite(x))||(m.kind==='quadratic'&&coeff[0]===0))return fail('invalid-model');
 const evaluate=x=>coeff.reduce((v,a)=>v*x+a,0);
 if(d.kind==='finite'){
  if(!Array.isArray(d.values)||!d.values.length||d.values.some(x=>!finite(x))||unique(d.values).length!==d.values.length)return fail('invalid-finite-domain');
  const outputs=d.values.map(evaluate);
  if(outputs.some(x=>!finite(x)))return fail('nonfinite-output');
  if(!Array.isArray(unit.example)||unit.example.length!==d.values.length||unit.example.some((p,i)=>!Array.isArray(p)||p.length!==2||!equal(p[0],d.values[i])||!equal(p[1],outputs[i])))return fail('table-does-not-cover-domain');
  if(r.kind!=='finite'||!Array.isArray(r.values)||r.values.some(x=>!finite(x))||unique(r.values).length!==r.values.length||!same(unique(r.values),unique(outputs)))return fail('incorrect-finite-range');
  if(c.kind==='finite'){
   if(!Array.isArray(c.values)||!c.values.length||c.values.some(x=>!finite(x))||unique(c.values).length!==c.values.length||outputs.some(y=>!c.values.some(z=>equal(y,z))))return fail('codomain-excludes-output');
  }else if(c.kind!=='real')return fail('invalid-codomain');
  return Object.freeze({ok:true,reason:null,computedRange:Object.freeze(unique(outputs))});
 }
 if(d.kind!=='real'||c.kind!=='real')return fail('unsupported-real-declaration');
 if(m.kind==='linear'){
  const constant=coeff[0]===0;
  if(constant){
   if(r.kind!=='finite'||!Array.isArray(r.values)||r.values.length!==1||!finite(r.values[0])||!equal(r.values[0],coeff[1]))return fail('incorrect-constant-range');
  }else if(r.kind!=='real')return fail('incorrect-linear-range');
 }else{
  const [a,b,k]=coeff, vertex=k-b*b/(4*a);
  if(!finite(vertex)||r.kind!=='interval'||r.boundary!==(a>0?'lower':'upper')||!finite(r.value)||!equal(r.value,vertex)||r.inclusive!==true)return fail('incorrect-quadratic-range');
 }
 return Object.freeze({ok:true,reason:null});
}
root.FondasiSetOracle=Object.freeze({validate});
})(window);
