/* P03-C28 shared, topic-neutral formative utilities. Offline, no persistence or scoring. */
(function(root){
  'use strict';
  function inspect(fields, reflection, minimumLength){
    if(!Array.isArray(fields)||fields.length!==3||!Array.isArray(reflection)||reflection.length!==4){
      throw new TypeError('Expected three formative fields and four reflection indicators');
    }
    const names=['dugaan','bukti','revisi'];
    const missing=fields.map((value,i)=>String(value).trim()?null:names[i]).filter(Boolean);
    const short=fields.some(value=>String(value).trim().length<(minimumLength||0));
    const checked=reflection.filter(Boolean).length;
    return Object.freeze({missing,short,checked,unchecked:4-checked});
  }
  function empty(){return {claim:'',evidence:'',revision:'',feedback:'',reflection:[false,false,false,false]};}
  root.FondasiLearning=Object.freeze({inspect,empty});
})(window);
