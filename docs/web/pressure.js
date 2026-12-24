"use strict";
const readings=records("rodgers");
const land=readings.filter(r=>r.station);
const plot=el("barometer");
const marks=[];
const fmt=value=>Number(value).toLocaleString("en-US");
const clock=r=>r.UTC.slice(11,16);
const shortDate=r=>"June "+Number(r.UTC.slice(8,10))+" · "+clock(r)+" UTC";
function svg(tag,attrs,text="") {
  const node=document.createElementNS("http://www.w3.org/2000/svg",tag);
  for(const [k,v] of Object.entries(attrs)) node.setAttribute(k,v);
  node.textContent=text;
  plot.append(node);
  return node;
}
function draw(active) {
  const width=Math.max(260,plot.clientWidth),height=Math.max(195,Math.min(width*.51,280));
  plot.setAttribute("viewBox","0 0 "+width+" "+height);
  plot.replaceChildren();
  const x=i=>42+(width-63)*i/(readings.length-1);
  const y=v=>18+(height-56)*(1019-v)/5;
  for(let t=1014;t<=1019;t++){
    svg("path",{d:"M42 "+y(t)+" H"+(width-21),stroke:"var(--line)"});
    svg("text",{x:0,y:y(t)+4},t);
  }
  for(const i of (width<470?[0,6,13,20]:[0,3,6,9,13,16,20,23]))
    svg("text",{x:x(i),y:height-9,"text-anchor":"middle"},clock(readings[i]));
  for(const row of land){
    const pos=x(readings.indexOf(row));
    svg("path",{d:"M"+pos+" 8 V"+(height-27),stroke:row===active?"var(--ivory)":"var(--dim)","stroke-dasharray":row===active?"":"2 5"});
  }
  for(const [key,color] of [["friday","var(--foam)"],["saturday","var(--gold)"]]){
    const points=readings.map((r,i)=>x(i)+","+y(+r[key])).join(" ");
    svg("polyline",{points,stroke:color,"stroke-width":2.5,fill:"none","stroke-linejoin":"round"});
    for(const row of land) svg("circle",{cx:x(readings.indexOf(row)),cy:y(+row[key]),r:row===active?5:3,fill:color,stroke:"var(--abyss)"});
  }
}
let selected;
function show(row) {
  selected=row;
  for(const [obs,button] of marks) button.setAttribute("aria-pressed",String(obs===row));
  const block=el("change");
  block.replaceChildren();
  element(block,"p",shortDate(row),"help");
  for (const [title,value] of [["On board",row.ship_change],["On land",row.station_change]]) {
    const line=element(block,"div","");
    element(line,"span",title);
    element(line,"strong",Number(value).toFixed(2).replace("-","−")+" hPa");
  }
  element(block,"p","Difference · "+(+row.error_next).toFixed(2)+" hPa","help");
  draw(row);
  saveView({time:clock(row)});
}
for(const row of land){
  const b=element(el("hours"),"button",clock(row));
  marks.push([row,b]);
  b.onclick=()=>show(row);
}
show(land.find(r=>clock(r)===params.get("time"))||land[1]);
new ResizeObserver(()=>draw(selected)).observe(plot.parentElement);
const months=new Map();
for(const r of records("pressure_links")){
  const key=r.ICOADS.slice(0,7);
  if(!months.has(key))months.set(key,{later:0,n:0});
  const bin=months.get(key);
  bin.n++;
  if(+r.delta_days>0)bin.later++;
}
for(const m of [...months.keys()].sort()){
  const {later,n}=months.get(m);
  const line=element(el("offset-months"),"div","");
  element(line,"span",new Date(m+"-01T00:00:00Z").toLocaleDateString("en-US",{month:"short",timeZone:"UTC"}));
  const track=element(line,"div","");
  element(track,"div","").style.width=(100*later/n)+"%";
  element(line,"span",fmt(later)+" / "+fmt(n));
}
