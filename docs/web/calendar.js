"use strict";
const entries=records("roscoe");
const buttons=entries.map((r,i)=>{
  const d = new Date(r.inferred+"T00:00:00Z");
  const item=element(el("days"),"button",d.getUTCDate());
  if (i===0) item.style.gridColumnStart = (d.getUTCDay()+6)%7+1;
  if (r.delta!=="0") {
    item.classList.add("offset");
    element(item,"small",r.written.slice(5).split("-").reverse().join("."));
  } else if (i===0 || d.getUTCDate()===1) {
    element(item,"small",["июл","авг","сен"][d.getUTCMonth()-6]);
  }
  if (r.other) item.classList.add("encounter");
  item.setAttribute("aria-label",dateText(r.inferred)+", в журнале "+dateText(r.written));
  item.onclick=()=>choose(i);
  return item;
});
let current;
function choose(i) {
  const r=entries[i];
  current=i;
  buttons.forEach((button,j)=>button.setAttribute("aria-pressed",String(i===j)));
  el("weekday").textContent=new Date(r.inferred+"T00:00:00Z").toLocaleDateString("ru-RU",{weekday:"long",timeZone:"UTC"});
  el("written").textContent=dateText(r.written);
  el("inferred").textContent=dateText(r.inferred);
  el("note").textContent=r.note || (r.delta==="0" ? "Дата в журнале совпала с календарём." : "Число в журнале расходится с днём недели.");
  el("latitude").textContent=r.ddmm ? "Широта в журнале "+r.ddmm.slice(0,2)+"°"+r.ddmm.slice(2)+"′ с. ш." : "Для этой записи у нас нет проверенной широты.";
  el("scans").replaceChildren();
  manuscript(el("scans"),"Журнал Roscoe",r.scan);
  manuscript(el("scans"),"Запись другого судна",r.other);
  el("earlier").disabled=i===0;
  el("later").disabled=i===entries.length-1;
  saveView({day:r.inferred});
}
el("earlier").onclick=()=>choose(current-1);
el("later").onclick=()=>choose(current+1);
const visit=entries.findIndex(r=>r.inferred==="1864-08-21");
el("visit").onclick=()=>choose(visit);
const requested=entries.findIndex(r=>r.inferred===params.get("day"));
choose(requested<0?visit:requested);
