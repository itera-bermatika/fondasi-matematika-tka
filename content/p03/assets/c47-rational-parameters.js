/* P03-C47: parameter exploration is isolated from the validated lesson example. */
(function(root){
'use strict';
function mount(host,graphHost,note){
 if(!host||!graphHost||!root.FondasiRationalGraph)return false;
 const d=host.ownerDocument,model={kind:'shifted-reciprocal',a:2,h:1,k:3};
 const panel=d.createElement('section');panel.id='rationalParameterPanel';
 const title=d.createElement('h3');title.textContent='Eksplorasi parameter a, h, k';panel.append(title);
 const controls=d.createElement('div');controls.id='rationalParameterControls';
 const outputs={};
 for(const [key,min,max,step] of [['a',-4,4,0.5],['h',-4,4,0.5],['k',-4,4,0.5]]){
  const label=d.createElement('label');label.htmlFor='rationalParam'+key;label.textContent=key+' = ';
  const input=d.createElement('input');input.id='rationalParam'+key;input.type='range';input.min=min;input.max=max;input.step=step;input.value=model[key];
  const value=d.createElement('output');value.id='rationalParamValue'+key;value.htmlFor=input.id;outputs[key]=value;
  input.setAttribute('aria-describedby','rationalParamValue'+key);
  label.append(input,value);controls.append(label);
  input.addEventListener('input',()=>{
   const next=Number(input.value);
   if(key==='a'&&next===0){input.value=String(model.a);status.textContent='Parameter a tidak boleh nol; nilai sebelumnya dipertahankan.';return;}
   if(!Number.isFinite(next))return;
   model[key]=next;render();
  });
 }
 panel.append(controls);
 const reset=d.createElement('button');reset.type='button';reset.id='rationalParameterReset';reset.textContent='Kembalikan parameter awal';panel.append(reset);
 const status=d.createElement('p');status.id='rationalParameterStatus';status.setAttribute('role','status');panel.append(status);
 reset.addEventListener('click',()=>{Object.assign(model,{a:2,h:1,k:3});for(const key of ['a','h','k'])d.getElementById('rationalParam'+key).value=model[key];render();});
 host.append(panel);
 function render(){
  for(const key of ['a','h','k'])outputs[key].textContent=String(model[key]);
  const previousViewport=d.getElementById('rationalViewport');
  const viewportValue=previousViewport?previousViewport.value:null;
  const restoreViewportFocus=previousViewport&&d.activeElement===previousViewport;
  graphHost.replaceChildren();
  if(!root.FondasiRationalGraph.mount(graphHost,model)){status.textContent='Grafik tidak dapat dimuat.';return;}
  const viewport=d.getElementById('rationalViewport');
  if(viewport&&viewportValue!==null){viewport.value=viewportValue;viewport.dispatchEvent(new Event('input',{bubbles:true}));}
  if(viewport&&restoreViewportFocus)viewport.focus({preventScroll:true});
  const domain='semua real kecuali '+model.h,range='semua real kecuali '+model.k;
  status.textContent='f(x) = '+model.a+'/(x − ('+model.h+')) + ('+model.k+'). Domain: '+domain+'. Range: '+range+'. Asimtot tegak x='+model.h+'; asimtot datar y='+model.k+'.';
  if(note)note.textContent='Eksplorasi parameter di atas mengubah grafik dan tabel interaktif. Tabel contoh pembelajaran di bawah tetap menggunakan fungsi awal f(x)=2/(x−1)+3, bukan parameter hasil eksplorasi.';
 }
 render();return true;
}
root.FondasiRationalParameters=Object.freeze({mount});
})(window);
