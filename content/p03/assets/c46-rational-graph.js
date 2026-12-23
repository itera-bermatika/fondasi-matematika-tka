/* P03-C46: bounded SVG viewport, mathematical domain stays unchanged. */
(function(root){
'use strict';
function mount(host,model){
 if(!host||!model||model.kind!=='shifted-reciprocal'||![model.a,model.h,model.k].every(Number.isFinite)||model.a===0)return false;
 const d=host.ownerDocument,ns='http://www.w3.org/2000/svg';
 const el=(tag,attrs={})=>{const x=d.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))x.setAttribute(k,String(v));return x;};
 const controls=d.createElement('div'),label=d.createElement('label');label.textContent='Rentang tampilan x (simetris): ';
 const slider=d.createElement('input');slider.type='range';slider.min='3';slider.max='12';slider.step='1';slider.value='6';slider.id='rationalViewport';slider.setAttribute('aria-describedby','rationalViewportValue');
 label.htmlFor=slider.id;const output=d.createElement('output');output.id='rationalViewportValue';controls.append(label,slider,output);
 const svg=el('svg',{viewBox:'0 0 640 360',role:'img','aria-labelledby':'rationalGraphTitle rationalGraphDesc'});
 const title=el('title',{id:'rationalGraphTitle'});title.textContent='Grafik fungsi rasional dengan dua cabang';
 const desc=el('desc',{id:'rationalGraphDesc'});desc.textContent='Grafik f(x)=a/(x−h)+k. Garis putus-putus x=h adalah asimtot tegak, y=k adalah asimtot datar. Titik x=h tidak termasuk domain.';
 svg.append(title,desc);
 const summary=d.createElement('p');summary.id='rationalGraphSummary';summary.setAttribute('role','status');
 const table=d.createElement('table');table.id='rationalGraphTable';const caption=d.createElement('caption');caption.textContent='Tabel nilai contoh; x=h tidak terdefinisi';table.append(caption);
 const head=d.createElement('tr');for(const s of ['x','f(x)']){const th=d.createElement('th');th.scope='col';th.textContent=s;head.append(th)}table.append(head);
 function render(){
  const R=Number(slider.value), ymin=-R,ymax=R,xmin=model.h-R,xmax=model.h+R;
  output.textContent=' ['+xmin+', '+xmax+']';
  while(svg.childNodes.length>2)svg.removeChild(svg.lastChild);
  const X=x=>30+(x-xmin)/(xmax-xmin)*580,Y=y=>330-(y-ymin)/(ymax-ymin)*300;
  const line=(x1,y1,x2,y2,dash)=>svg.append(el('line',{x1,y1,x2,y2,stroke:'#607489','stroke-width':1.5,...(dash?{'stroke-dasharray':'7 5'}:{})}));
  if(xmin<=0&&xmax>=0)line(X(0),30,X(0),330,false);
  if(ymin<=0&&ymax>=0)line(30,Y(0),610,Y(0),false);
  line(X(model.h),30,X(model.h),330,true);
  if(model.k>=ymin&&model.k<=ymax)line(30,Y(model.k),610,Y(model.k),true);
  for(const side of [-1,1]){
   let points=[],path='';
   for(let i=0;i<=450;i++){
    const x=model.h+side*(0.00001+(R-0.00001)*i/450),y=model.a/(x-model.h)+model.k;
    if(!Number.isFinite(y)||y<ymin||y>ymax){if(points.length>1)path+=(path?' ':'')+points.join(' ');points=[];continue;}
    points.push((points.length?'L':'M')+X(x).toFixed(2)+' '+Y(y).toFixed(2));
   }
   if(points.length>1)path+=(path?' ':'')+points.join(' ');
   if(path)svg.append(el('path',{d:path,fill:'none',stroke:'#146a82','stroke-width':2.5}));
  }
  summary.textContent='Domain real: semua bilangan real kecuali '+model.h+'. Range real: semua bilangan real kecuali '+model.k+'. Asimtot tegak x='+model.h+' dan asimtot datar y='+model.k+'. Rentang tampilan grafik bukan domain fungsi.';
  while(table.rows.length>1)table.deleteRow(1);
  for(const x of [model.h-2,model.h-1,model.h,model.h+1,model.h+2]){
   const tr=d.createElement('tr'),v=x===model.h?'tidak terdefinisi':String(Number((model.a/(x-model.h)+model.k).toPrecision(8)));
   for(const s of [String(x),v]){const td=d.createElement('td');td.textContent=s;tr.append(td)}table.append(tr);
  }
 }
 slider.addEventListener('input',render);host.append(controls,svg,summary,table);render();return true;
}
root.FondasiRationalGraph=Object.freeze({mount});
})(window);
