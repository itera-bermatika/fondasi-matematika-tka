/* P02-D: optional local-only learning progress. No personal identifiers or raw answers. */
(function(root,factory){const api=factory();if(typeof module==="object"&&module.exports)module.exports=api;root.LearningProgress=api;})(typeof globalThis!=="undefined"?globalThis:this,function(){
"use strict";
const KEY="fondasi-tka-progress-v1",VERSION=1;
function validId(id){return typeof id==="string"&&/^[a-z0-9-]{1,80}$/.test(id)}
function create(storage){let enabled=false,available=false,records={};
 function safeGet(){try{return storage.getItem(KEY)}catch{return null}}
 function init(){try{available=!!storage&&typeof storage.getItem==="function"&&typeof storage.setItem==="function"&&typeof storage.removeItem==="function";if(!available)return;const raw=safeGet();if(raw===null)return;const data=JSON.parse(raw);if(data&&data.version===VERSION&&data.enabled===true&&data.records&&typeof data.records==="object"&&!Array.isArray(data.records)){enabled=true;for(const [id,item] of Object.entries(data.records)){if(validId(id)&&item&&Number.isSafeInteger(item.attempts)&&item.attempts>=0&&Number.isSafeInteger(item.correct)&&item.correct>=0&&item.correct<=item.attempts){records[id]={attempts:item.attempts,correct:item.correct}}}}}catch{enabled=false;records={}}}
 function persist(){if(!enabled||!available)return false;try{storage.setItem(KEY,JSON.stringify({version:VERSION,enabled:true,records}));return true}catch{return false}}
 function enable(){if(!available)return false;enabled=true;if(!persist()){enabled=false;return false}return true}
 function disable(){enabled=false;records={};try{storage.removeItem(KEY);return true}catch{return false}}
 function record(id,correct){if(!enabled||!validId(id)||typeof correct!=="boolean")return false;const old=records[id]||{attempts:0,correct:0};const next={attempts:old.attempts+1,correct:old.correct+(correct?1:0)};if(!Number.isSafeInteger(next.attempts)||!Number.isSafeInteger(next.correct))return false;records[id]=next;return persist()}
 function get(id){return validId(id)&&records[id]?{...records[id]}:{attempts:0,correct:0}}
 init();return {isEnabled:()=>enabled,isAvailable:()=>available,enable,disable,record,get,KEY};
}
return {create,KEY,VERSION};
});
