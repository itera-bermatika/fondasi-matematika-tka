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
  function configure(spec){
    if(!spec||typeof spec!=='object'||Array.isArray(spec))throw new TypeError('Learning configuration must be an object');
    const id=spec.id,topic=spec.topic,stages=spec.stages;
    if(typeof id!=='string'||!/^SMA-[A-Z0-9-]+$/.test(id))throw new TypeError('Invalid learning unit id');
    if(typeof topic!=='string'||!topic.trim())throw new TypeError('Topic required');
    if(!Array.isArray(stages)||stages.length!==4||stages.some((stage,i)=>stage!==['explore','guided','formative','reflection'][i])){
      throw new TypeError('Expected four ordered learning stages');
    }
    return Object.freeze({id,topic:topic.trim(),stages:Object.freeze(stages.slice()),formativeFields:Object.freeze(['claim','evidence','revision']),reflectionCount:4});
  }
  root.FondasiLearning=Object.freeze({inspect,empty,configure});
})(window);
