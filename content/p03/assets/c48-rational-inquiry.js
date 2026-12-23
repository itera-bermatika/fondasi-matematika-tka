/* P03-C48: inquiry prompts for rational parameter transformations; no scoring or persistence. */
(function(root){'use strict';
function mount(host){
 if(!host||!host.ownerDocument)return false;
 const d=host.ownerDocument, panel=d.createElement('section');panel.id='rationalInquiryPanel';
 const heading=d.createElement('h3');heading.textContent='Investigasi perubahan parameter';panel.append(heading);
 const intro=d.createElement('p');intro.textContent='Ubah satu parameter saja pada slider C47. Bandingkan grafik sebelum dan sesudah, lalu tulis alasan matematis Anda.';panel.append(intro);
 const tasks=[
  {id:'a',title:'Parameter a',prompt:'Pertahankan h dan k. Bandingkan a positif dan negatif. Apa yang berubah pada orientasi cabang? Apakah asimtot berpindah?',hint:'Amati tanda f(x)−k ketika x−h positif dan negatif.'},
  {id:'h',title:'Parameter h',prompt:'Pertahankan a dan k. Ubah h. Bagaimana letak garis yang tidak boleh dilalui domain dan posisi grafik?',hint:'Tentukan kapan penyebut x−h sama dengan nol.'},
  {id:'k',title:'Parameter k',prompt:'Pertahankan a dan h. Ubah k. Bagaimana asimtot horizontal dan nilai yang tidak tercapai dalam range?',hint:'Periksa apakah a/(x−h) dapat bernilai nol saat a tidak nol.'}
 ];
 const nav=d.createElement('div');nav.setAttribute('role','group');nav.setAttribute('aria-label','Pilih investigasi');
 const prompt=d.createElement('p');prompt.id='rationalInquiryPrompt';
 const label=d.createElement('label');label.htmlFor='rationalInquiryAnswer';label.textContent='Dugaan dan alasan';
 const answer=d.createElement('textarea');answer.id='rationalInquiryAnswer';answer.rows=4;
 const hint=d.createElement('button');hint.type='button';hint.id='rationalInquiryHint';hint.textContent='Petunjuk bertahap';
 const feedback=d.createElement('p');feedback.id='rationalInquiryFeedback';feedback.setAttribute('role','status');
 const verify=d.createElement('button');verify.type='button';verify.id='rationalInquiryCheck';verify.textContent='Periksa kelengkapan alasan';
 let current=0,attempts=0;
 function select(index){current=index;attempts=0;answer.value='';feedback.textContent='';prompt.textContent=tasks[index].prompt;Array.from(nav.children).forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));}
 tasks.forEach((task,i)=>{const b=d.createElement('button');b.type='button';b.textContent=task.title;b.addEventListener('click',()=>select(i));nav.append(b);});
 hint.addEventListener('click',()=>{if(!answer.value.trim()){feedback.textContent='Tuliskan pengamatan awal sebelum meminta petunjuk.';return;}attempts++;feedback.textContent=attempts===1?'Bandingkan dua keadaan dengan hanya satu parameter berubah.':tasks[current].hint;});
 verify.addEventListener('click',()=>{feedback.textContent=answer.value.trim().length<20?'Tambahkan dugaan dan alasan yang dapat diperiksa.':'Jawaban sudah dicatat pada halaman ini. Bandingkan dengan grafik; kelengkapan teks bukan bukti kebenaran matematis.';});
 panel.append(nav,prompt,label,answer,hint,verify,feedback);host.append(panel);select(0);return true;
}
root.FondasiRationalInquiry=Object.freeze({mount});
})(window);
