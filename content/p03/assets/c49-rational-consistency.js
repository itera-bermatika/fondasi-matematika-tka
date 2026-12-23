/* P03-C49: local, deterministic parameter comparison; never grades student reasoning. */
(function(root){'use strict';
const keys=['a','h','k'];
function valid(m){return m&&keys.every(k=>Number.isFinite(m[k]))&&m.a!==0;}
function describe(m){if(!valid(m))return null;return Object.freeze({domainExcluded:m.h,rangeExcluded:m.k,vertical:m.h,horizontal:m.k,orientation:m.a>0?'positive':'negative'});}
function compare(before,after){
 if(!valid(before)||!valid(after))return Object.freeze({ok:false,reason:'invalid-model'});
 const changed=keys.filter(k=>before[k]!==after[k]);
 return Object.freeze({ok:true,changed,isolated:changed.length===1,unchanged:changed.length===0,before:describe(before),after:describe(after)});
}
function mount(host){
 if(!host||!host.ownerDocument)return false;
 const d=host.ownerDocument,controls=keys.map(k=>d.getElementById('rationalParam'+k));
 if(controls.some(x=>!x))return false;
 const read=()=>Object.fromEntries(keys.map((k,i)=>[k,Number(controls[i].value)]));
 let baseline=read();
 const section=d.createElement('section');section.id='rationalConsistencyPanel';
 const heading=d.createElement('h3');heading.textContent='Bandingkan dua keadaan parameter';section.append(heading);
 const explanation=d.createElement('p');explanation.textContent='Simpan keadaan awal, ubah satu slider, lalu bandingkan. Perbandingan ini bukan penilaian jawaban.';section.append(explanation);
 const capture=d.createElement('button');capture.type='button';capture.id='rationalCaptureBaseline';capture.textContent='Simpan keadaan awal';section.append(capture);
 const output=d.createElement('p');output.id='rationalConsistencyStatus';output.setAttribute('role','status');section.append(output);
 const table=d.createElement('table');table.id='rationalConsistencyTable';
 const caption=d.createElement('caption');caption.textContent='Parameter dan asimtot sebelum dan sesudah';table.append(caption);
 const head=d.createElement('tr');['Besaran','Sebelum','Sesudah'].forEach(t=>{const th=d.createElement('th');th.scope='col';th.textContent=t;head.append(th);});table.append(head);
 const body=d.createElement('tbody');table.append(body);section.append(table);host.append(section);
 function render(){
  const now=read(),c=compare(baseline,now);body.replaceChildren();
  if(!c.ok){output.textContent='Parameter tidak sah; perbandingan dibatalkan.';return;}
  const values=[['a',baseline.a,now.a],['h',baseline.h,now.h],['k',baseline.k,now.k],['Asimtot vertikal x',c.before.vertical,c.after.vertical],['Asimtot horizontal y',c.before.horizontal,c.after.horizontal],['Domain kecuali',c.before.domainExcluded,c.after.domainExcluded],['Range kecuali',c.before.rangeExcluded,c.after.rangeExcluded]];
  values.forEach(row=>{const tr=d.createElement('tr');row.forEach((v,i)=>{const cell=d.createElement(i===0?'th':'td');if(i===0)cell.scope='row';cell.textContent=String(v);tr.append(cell);});body.append(tr);});
  output.textContent=c.unchanged?'Belum ada perubahan parameter.':c.isolated?'Satu parameter berubah: '+c.changed[0]+'. Periksa dugaan Anda terhadap tabel dan grafik.':'Lebih dari satu parameter berubah ('+c.changed.join(', ')+'). Untuk menyelidiki sebab-akibat, ubah satu parameter saja.';
 }
 capture.addEventListener('click',()=>{baseline=read();render();});
 controls.forEach(el=>el.addEventListener('input',render));
 const reset=d.getElementById('rationalParameterReset');if(reset)reset.addEventListener('click',render);
 render();return true;
}
root.FondasiRationalConsistency=Object.freeze({valid,describe,compare,mount});
})(window);
