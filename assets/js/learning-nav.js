"use strict";
(function(){
 const button=document.getElementById("learning-menu");
 const nav=document.getElementById("learning-nav");
 if(!button||!nav)return;
 const mq=window.matchMedia("(max-width:760px)");
 function close(){button.setAttribute("aria-expanded","false");nav.classList.remove("open")}
 button.addEventListener("click",()=>{const open=button.getAttribute("aria-expanded")==="true";button.setAttribute("aria-expanded",String(!open));nav.classList.toggle("open",!open)});
 nav.addEventListener("click",e=>{if(e.target.closest("a"))close()});
 document.addEventListener("keydown",e=>{if(e.key==="Escape"&&button.getAttribute("aria-expanded")==="true"){close();button.focus()}});
 document.addEventListener("click",e=>{if(!nav.contains(e.target)&&!button.contains(e.target))close()});
 mq.addEventListener("change",close);
})();
