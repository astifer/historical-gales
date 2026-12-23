"use strict";
const canvas=el("ocean"), ctx=canvas.getContext("2d");
const vessel=el("vessel"), day=el("day"), slider=el("date-range");
const pairs=records("observations").filter(r=>r.position!==""&&r.lag!=="-1");
const index=(rows,field)=>new Map(rows.map(r=>[r[field],r]));
const logs=index(records("whoi"),"id");
const archive=records("icoads");
const byUid=index(archive,"id");
const iso=t=>Date.parse(t);
const degrees=(v,pos,neg)=>Math.abs(+v).toFixed(3)+"° "+(+v<0?neg:pos);
const coordinate=p=>degrees(p.lat,"N","S")+" · "+degrees(p.lon,"E","W");
const wrap=x=>((x+180)%360+360)%360-180;
const colors=["#fff5dc","#ffab60","#73f3dc"];
// One cached path in longitude and latitude. Repeat at the date line.
const land=new Path2D();
for (const ring of coast) {
  land.moveTo(...ring[0]);
  for(let j=1;j<ring.length;j++)land.lineTo(...ring[j]);
  land.closePath();
}
let entries,route,selection,points,mode="route",w,h,cx,cy,scale,targets=[];
function selectShip(initial) {
  const ship=vessel.value;
  route=archive.filter(r=>r.voyage.startsWith(ship+" ")&&r.lat&&r.lon).sort((a,b)=>iso(a.date)-iso(b.date));
  const shipPairs=pairs.filter(r=>r.voyage.startsWith(ship+" "));
  const next=index(shipPairs.filter(r=>r.lag==="1"),"day");
  entries=shipPairs.filter(r=>r.lag==="0").sort((a,b)=>iso(a.day)-iso(b.day)).map(cur=>[cur,next.get(cur.day)]);
  day.replaceChildren(...entries.map(([r])=>new Option(dateText(r.day),r.day)));
  slider.max=entries.length-1;
  const wanted=entries.findIndex(([r])=>r.day===initial);
  mode="route";
  selectDay(wanted>=0?wanted:entries.findIndex(([r])=>r.day>=(ship==="Oscar"?"1837-11-05":"1839-10-29")));
}
function selectDay(i) {
  selection=i;
  const [cur,next]=entries[i];
  points=[logs.get(cur.whoi),byUid.get(cur.uid),byUid.get(next.uid)];
  day.selectedIndex=i;
  slider.value=i;
  el("back").disabled=i===0;
  el("forward").disabled=i===entries.length-1;
  el("progress").textContent=(i+1)+" из "+entries.length;
  const box=el("position");
  box.replaceChildren();
  points.forEach((p,j)=>{
    const section=element(box,"div","",["original","amber","teal"][j]);
    element(section,"span",["Журнал WHOI","ICOADS · та же дата","ICOADS · день спустя"][j]);
    element(section,"strong",j?km(entries[i][j-1].position):dateText(p.date));
    element(section,"small",coordinate(p));
    if(j)element(section,"a",p.date+" · "+p.id).href="tables.html?set=icoads&q="+p.id;
  });
  el("reference").replaceChildren();
  if(vessel.value==="Oscar")manuscript(el("reference"),"Рукопись",oscarScan(cur.day));
  element(el("reference"),"a","Все три даты →").href="tables.html?set=observations&ship="+vessel.value+"&q="+cur.whoi;
  saveView({ship:vessel.value,day:cur.day});
  focusMap();
}
function focusMap() {
  const log=points[0];
  if(mode==="detail"){
    const xs=points.map(p=>wrap(p.lon-log.lon)),ys=points.map(p=>+p.lat);
    const mid=a=>(Math.min(...a)+Math.max(...a))/2;
    cx=+log.lon+mid(xs);cy=mid(ys);
    const size=a=>Math.max(...a)-Math.min(...a);
    scale=Math.min(w*.60/Math.max(.05,size(xs)),h*.62/Math.max(.05,size(ys)));
  } else {
    scale=Math.min(w/112,h/78);
    cx=Math.abs(wrap(+log.lon+151))>48 ? +log.lon : -151;
    cy=Math.abs(log.lat-17)>32?+log.lat:17;
  }
  el("closeup").textContent=mode==="route"?"Сравнить вблизи":"Показать маршрут";
  draw();
}
function xy(p){return [w/2+wrap(p.lon-cx)*scale,h/2-(p.lat-cy)*scale]}
function draw(){
  ctx.clearRect(0,0,w,h);
  ctx.save();
  ctx.translate(w/2-cx*scale,h/2+cy*scale);
  ctx.scale(scale,-scale);
  ctx.fillStyle="#305365";ctx.strokeStyle="#69919a";ctx.lineWidth=.65/scale;
  for(let i=-1;i<=1;i++){
    ctx.save();ctx.translate(i*360,0);ctx.fill(land,"evenodd");ctx.stroke(land);ctx.restore();
  }
  ctx.restore();
  const step=[.01,.02,.05,.1,.2,.5,1,2,5,10,15,30,60].find(n=>n*scale>72)||60;
  ctx.font="11px system-ui";ctx.fillStyle="#9dbfcf";ctx.strokeStyle="#7cb8d02e";ctx.lineWidth=1;
  ctx.beginPath();
  for(let a=Math.ceil((cx-w/2/scale)/step);a*step<cx+w/2/scale;a++){
    const x=w/2+scale*(a*step-cx);
    ctx.moveTo(x,0);ctx.lineTo(x,h);
    ctx.fillText(+Math.abs(wrap(a*step)).toFixed(2)+"°"+(wrap(a*step)<0?"W":"E"),x+4,17);
  }
  for(let a=Math.ceil((cy-h/2/scale)/step);a*step<cy+h/2/scale;a++){
    const y=h/2-scale*(a*step-cy);
    if(Math.abs(a*step)>90) continue;
    ctx.moveTo(0,y);ctx.lineTo(w,y);
    if(y>36)ctx.fillText(+Math.abs(a*step).toFixed(2)+"°"+(a<0?"S":"N"),8,y-4);
  }
  ctx.stroke();
  ctx.font="italic 15px Georgia";ctx.fillStyle="#dfd9b9";
  for(const [name,lat,lon] of [["Мауи",20.8,-156.3],["Сан-Франциско",37.8,-122.4],["Таити",-17.7,-149.4],["Камчатка",56,159],["Новая Зеландия",-42,173],["Япония",36,139]]){
    const [x,y]=xy({lon,lat});
    if(x<0||x+ctx.measureText(name).width+8>w-(y<175?55:0)||y<25||y>h)continue;
    ctx.fillRect(x-2,y-2,4,4);ctx.fillText(name,x+6,y-7);
  }
  ctx.strokeStyle="#99c6d1aa";ctx.lineWidth=1.35;ctx.beginPath();
  let previous;
  for(const p of route){
    const [x,y]=xy(p);
    if(!previous||iso(p.date)-previous.t!==86400000||Math.abs(x-previous.x)>180*scale)ctx.moveTo(x,y);
    else ctx.lineTo(x,y);
    previous={x,t:iso(p.date)};
  }
  ctx.stroke();
  function dot(x,y,r,fill,stroke) {
    ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);
    ctx.fillStyle=fill;ctx.fill();ctx.strokeStyle=stroke;ctx.lineWidth=1.6;ctx.stroke();
  }
  targets=entries.map(([r])=>xy(logs.get(r.whoi)));
  for(const [x,y] of targets)dot(x,y,2.5,"#f2dbad","#153652");
  const [x,y]=xy(points[0]);
  for(const i of [1,2]){
    const [a,b]=xy(points[i]);
    ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(a,b);
    ctx.strokeStyle=colors[i];ctx.stroke();dot(a,b,7,colors[i],"#001729");
  }
  dot(x,y,12,"#fff3cd19",colors[0]);dot(x,y,4,colors[0],"#001729");
}
let start;
const move=(e)=>[e.clientX-canvas.getBoundingClientRect().left,e.clientY-canvas.getBoundingClientRect().top];
canvas.onpointerdown=e=>{
  if(!e.isPrimary)return;
  start={xy:move(e),cx,cy,drag:false};canvas.setPointerCapture(e.pointerId);
};
canvas.onpointermove=e=>{
  if(!start||!e.isPrimary)return;
  const [x,y]=move(e),dx=x-start.xy[0],dy=y-start.xy[1];
  if(Math.hypot(dx,dy)>4)start.drag=true;
  if(start.drag){
    cx=wrap(start.cx-dx/scale);cy=Math.min(86,Math.max(-86,start.cy+dy/scale));draw();
  }
};
canvas.onpointercancel=()=>{start=null};
canvas.onpointerup=e=>{
  if(!start||!e.isPrimary)return;
  if(!start.drag){
    const [x,y]=move(e);
    let best=18, idx=-1;
    targets.forEach(([a,b],i)=>{const d=Math.hypot(a-x,b-y);if(d<best){best=d;idx=i}});
    if(idx>=0)selectDay(idx);
  }
  start=null;
};
function zoom(f) {
  scale=Math.max(Math.max(w/355,h/178),Math.min(20000,scale*f));draw();
}
el("in").onclick=()=>zoom(1.8);
el("out").onclick=()=>zoom(1/1.8);
el("home").onclick=()=>{mode="route";focusMap()};
el("back").onclick=()=>selectDay(selection-1);
el("forward").onclick=()=>selectDay(selection+1);
el("closeup").onclick=()=>{mode=mode==="route"?"detail":"route";focusMap()};
vessel.onchange=()=>selectShip();
day.onchange=()=>selectDay(day.selectedIndex);
slider.oninput=()=>selectDay(+slider.value);
function sizeMap(){
  w=canvas.clientWidth;h=canvas.clientHeight;
  const ratio=window.devicePixelRatio||1;
  canvas.width=w*ratio;canvas.height=h*ratio;
  ctx.setTransform(ratio,0,0,ratio,0,0);
}
if(params.get("ship")==="Howard")vessel.value="Howard";
sizeMap();
selectShip(params.get("day"));
new ResizeObserver(()=>{sizeMap();focusMap()}).observe(canvas);
