/* P03-C45: guided inquiry prompts, no automatic mathematical judgment. */
(function(root){
'use strict';
const steps=Object.freeze([
 Object.freeze({name:'Penyebut dan domain',prompt:'Untuk x berapa penyebut x−1 bernilai nol? Jelaskan mengapa nilai tersebut tidak dapat dipakai sebagai input.',hint:'Periksa persamaan x−1=0 dan arti pembagian dengan nol.'}),
 Object.freeze({name:'Tabel dan range diskret',prompt:'Gunakan domain {−1,0,2,3}. Hitung nilai fungsi, lalu bedakan himpunan hasil dengan kodomain ℝ.',hint:'Substitusikan setiap x ke 2/(x−1)+3. Anggota range tidak perlu ditulis berulang.'}),
 Object.freeze({name:'Range pada domain real',prompt:'Apakah f(x)=3 mungkin untuk suatu x yang termasuk domain real? Jelaskan melalui persamaan, bukan hanya grafik.',hint:'Dari 2/(x−1)+3=3, apa syarat yang harus dipenuhi pecahan 2/(x−1)?'}),
 Object.freeze({name:'Asimtot dan representasi',prompt:'Jelaskan hubungan x=1 dan y=3 dengan grafik, serta bedakan asimtot dari domain dan range.',hint:'Pikirkan nilai f(x) ketika x mendekati 1 dan ketika |x| semakin besar; asimtot tidak berarti grafik harus memotong garis tersebut.'})
]);
function mount(host){
 if(!host||!host.ownerDocument)return false;
 const doc=host.ownerDocument,box=doc.createElement('div');box.id='rationalGuidedSteps';
 const title=doc.createElement('h3');title.textContent='Penalaran bertahap — fungsi rasional';box.appendChild(title);
 const nav=doc.createElement('div');nav.setAttribute('role','group');nav.setAttribute('aria-label','Pilih langkah penalaran');
 const prompt=doc.createElement('p');prompt.id='rationalStepPrompt';
 const hint=doc.createElement('p');hint.id='rationalStepHint';hint.setAttribute('role','status');hint.hidden=true;
 const hintButton=doc.createElement('button');hintButton.type='button';hintButton.id='rationalStepHintButton';hintButton.textContent='Petunjuk langkah ini';
 let active=0;
 function show(i){active=i;prompt.textContent=steps[i].prompt;hint.hidden=true;hint.textContent='';[...nav.children].forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));}
 steps.forEach((step,i)=>{const btn=doc.createElement('button');btn.type='button';btn.textContent=(i+1)+'. '+step.name;btn.addEventListener('click',()=>show(i));nav.appendChild(btn);});
 hintButton.addEventListener('click',()=>{hint.textContent=steps[active].hint;hint.hidden=false;});
 box.append(nav,prompt,hintButton,hint);host.appendChild(box);show(0);return true;
}
root.FondasiRationalGuidance=Object.freeze({mount});
})(window);
