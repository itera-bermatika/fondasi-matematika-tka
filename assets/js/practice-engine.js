/* P02-C deterministic fraction-answer checker; no dependencies or network. */
(function(root,factory){const api=factory();if(typeof module==="object"&&module.exports)module.exports=api;root.PracticeEngine=api;})(typeof globalThis!=="undefined"?globalThis:this,function(){
"use strict";
function parseFraction(value){
 if(typeof value!=="string"||!/^\s*[+-]?\d+(?:\s*\/\s*[+-]?\d+)?\s*$/.test(value))return null;
 const parts=value.trim().split("/").map(x=>x.trim());try{
 let n=BigInt(parts[0]),d=parts.length===2?BigInt(parts[1]):1n;
 if(d===0n)return null;if(d<0n){n=-n;d=-d}return {n,d};
 }catch{return null}
}
function evaluate(answer,expected){
 const a=parseFraction(answer),b=parseFraction(expected);
 if(!a)return {valid:false,correct:false,message:"Masukkan bilangan bulat atau pecahan, misalnya 3/4."};
 if(!b)return {valid:false,correct:false,message:"Kunci jawaban tidak valid. Hubungi pengelola."};
 return {valid:true,correct:a.n*b.d===b.n*a.d,message:a.n*b.d===b.n*a.d?"Jawaban benar.":"Jawaban belum tepat."};
}
return {parseFraction,evaluate};
});
