"use strict";
const descriptions = {
  collision_audit:"Every repeated ship timestamp in the complete revised observations also appears twice in ISPD. The labels describe evidence in the scans. Each row contains two measurements.",
  manuscript_links:"Manual readings of barometer and attached thermometer on four spreads, compared with published pressures. The archive readings were visible to us. Image numbers refer to scans in the Old Weather series.",
  shore_controls:"Seven other pairs of days on the Rodgers. Each rank compares the revised archive date with 28 possible starts at the same station. A rank of 1 means no other date fit better. Dates here are reference labels.",
  shore_windows:"Each row starts at 15:00 UTC. We compare 24-hour pressure changes at the station with the changes between the two ship pages at 15:00, 22:00 and the next 05:00. Values are in hPa.",
  rodgers:"Both weather sheets share these ISPD times. Ship pressure is reduced to sea level. The station reports surface pressure. Changes and absolute errors are in hPa. Blank cells mean no shore reading at that time.",
  pressure_links:"Unique links across four sources. Offset equals ISPD minus ICOADS in UTC days. Minute counts from midnight UTC. Pressure is in tenths of a hPa. Each page can supply many readings.",
  pressure_check:"Pressure was left out of the selection. Each ship and month uses the same UTC times for all three ISPD offsets. Exact means agreement to 0.1 hPa.",
  roscoe:"The manuscript date is on the left and the reconstructed date on the right. Date differences are in days, latitude differences in degrees.",
  observations:"Each WHOI entry has three ICOADS dates. A +1 offset selects the following day in ICOADS. Blank cells indicate missing data for that comparison.",
  cases:"Median differences between sources, in kilometers for latitude and distance and degrees for wind direction. Counts compare the following day with the same day.",
  validation:"Mean latitude difference in kilometers on held-out days. Each day contributes at most 100 km.",
  holdout:"We left out one month at a time. The final columns sum the daily differences. Divide each sum by the number of dates for the mean.",
  breaks:"Changes in date offset during a voyage. Blank dates favor a fixed offset. Some ships in this table share only a name.",
  gaps:"Latitudes in the 30 days on either side of each gap. A gap alone cannot establish a port call.",
  screen:"Initial name screening. Two ships can share a name. Latitude differences are in kilometers.",
  "logbooks-1864":"Accounts of the North Atlantic storm. Dates appear as the sailors wrote them.",
  chronology:"Roscoe transcription. DDMM gives latitude in degrees and minutes. Latitude differences are in decimal degrees.",
  aowl_20250916:"Roscoe records from American Offshore Whaling Logbooks, September 16, 2025 release.",
  oscar_dates:"Our readings of the Oscar manuscript and the latitudes we found in AOWL.",
  whoi:"WHOI Tier 1 observations. Coordinates are in decimal degrees. Wind direction indicates where the wind came from.",
  icoads:"US Maury collection, ICOADS. Longitudes west of Greenwich are negative. The C99 date comes from the record attachment."
};
const pressureLabels={
  pressure_links:{before:"Old Weather, earlier",after:"Old Weather, revised"},
  pressure_check:{n:"Times"}
};
const headings={
  archive_start:"Archive start",best_start:"Best by median",median_rank:"Rank by median",mean_rank:"Rank by mean",actual_median:"Archive gap",best_median:"Smallest gap",ship_change_15:"Ship 15:00",ship_change_22:"Ship 22:00",ship_change_05:"Ship 05:00",
  start_date:"Start date",change_15:"15:00",change_22:"22:00",change_05:"05:00",median_abs_error:"Median gap",mean_abs_error:"Mean gap",
  OW_page_1:"Page 1",OW_page_2:"Page 2",images:"Scans",observation:"Evidence",lat1_N:"Lat 1, °N",lat2_N:"Lat 2, °N",lon1_E:"Lon 1, °E",lon2_E:"Lon 2, °E",hPa_1:"Pressure 1",hPa_2:"Pressure 2",
  image:"Scan",written_date:"Date on page",ship_hour:"Ship hour",ICOADS_UTC:"ICOADS UTC",ISPD_UTC:"ISPD UTC",lat_N:"Lat, °N",lon_E:"Lon, °E",attached_F:"Temperature, °F",recalculated_hPa:"Calculated, hPa",archive_hPa:"Archive, hPa",agrees_to_tenth:"Matches",
  ICOADS_UID:"ICOADS UID",OW_page:"Old Weather page",minute_of_hour:"Minute in hour",utc_minute:"Minute of day",slp10:"Pressure × 10",ICOADS_month:"ICOADS month",lag_days:"ISPD offset, days",median_abs_hPa:"Median gap, hPa",exact:"Exact",above_5_hPa:"Over 5 hPa",
  friday:"Friday",saturday:"Saturday",friday_skip:"Fri skipped",friday_qc:"Fri failed QC",saturday_skip:"Sat skipped",saturday_qc:"Sat failed QC",station:"Station",station_next:"Station +1 day",ship_change:"Ship change",station_change:"Station change",error_same:"Gap, same day",error_next:"Gap, next day",
  voyage:"Voyage",written:"Log",inferred:"Calendar",weekday:"Weekday",delta:"Difference, days",ddmm:"Latitude DDMM",written_error:"Log error, °",inferred_error:"Calendar error, °",note:"Event",scan:"Scan",other:"Other ship",
  day:"WHOI date",whoi:"ID WHOI",lag:"Offset, days",archive_day:"ICOADS date",uid:"UID",latitude:"Latitude, km",position:"Distance, km",direction:"Wind, °",
  start:"Start",end:"End",metric:"Measure",n:"Dates",minus:"Day before",same:"Same day",plus:"Day after",better:"Closer",worse:"Farther",
  months:"Months",ambiguous:"In transition interval",raw:"Unadjusted",constant:"Fixed offset",fit:"One change allowed",month:"Month",before:"Before, days",after:"After, days",last:"Last before",first:"First after",
  raw_median:"Original median",fit_median:"Fitted median",raw_loss:"Original sum",constant_loss:"Fixed offset sum",fit_loss:"Fitted sum",cap:"Cap, km",constant_cost:"Fixed offset sum",cost:"Model sum",
  captain:"Captain",port:"Port",selected:"Selected",ship:"Ship",log_date:"Log date",lat_N_deg_min:"Latitude N",lon_W_deg_min:"Longitude W",wind_from_reading:"Wind",note_en:"Notes",source:"Source",
  hand_weekday:"Weekday",hand_date:"Log",inferred_heading:"Calendar",delta_days:"Offset, days",hand_lat_ddmm:"Latitude DDMM",match_note:"Event",crosscheck:"Other log",
  sequence:"Sequence",date:"Date",lat:"Latitude",lon:"Longitude",encounter:"Encounter",species:"Species",id:"ID",wind:"Wind, °",attached_date:"C99 date",
  context_date:"Date",scan_n:"Scan",weekday_read:"Log",weekday_expected:"Calendar",latitude_read:"Latitude",aowl_same:"AOWL same day",aowl_next:"AOWL next day"
};
for (const [name,title] of [["pre","Before"],["post","After"]]) {
  for (const key of ["n","minus","same","plus","better","worse"]) headings[name+"_"+key]=title+" · "+headings[key];
}
for(const [name,title] of [["hand","Log"],["inferred","Calendar"]]) {
  for (const [suffix,label] of [["seq","No."],["lat","latitude"],["abs_error_deg","difference, °"]])
    headings[name+"_date_"+suffix]=title+" · "+label;
}
const labels={latitude:"Latitude, km",position:"Distance, km",direction:"Wind, °",True:"Yes",False:"No",Sun:"Sun",Mon:"Mon",Tue:"Tue",Wed:"Wed",Thu:"Thu",Fri:"Fri",Sat:"Sat"};
const display=value=>Object.hasOwn(labels,value)?labels[value]:value;
const shipName=s=>s.split(" (")[0];
const size=25;
const chooser=el("dataset"), filter=el("ship"), search=el("query"), sheet=document.querySelector(".sheet");
for(const [id,t] of Object.entries(catalog)) chooser.add(new Option(t.title,id));
const collate=new Intl.Collator("en",{numeric:true});
let data, fields, shipIndex, rows, page, order, reverse;
function setup(init=false) {
  data=catalog[chooser.value];
  fields=data.fields;
  shipIndex=fields.findIndex(key=>key==="voyage"||key==="ship");
  const ships=shipIndex<0?[]:[...new Set(data.rows.map(r=>shipName(r[shipIndex])))].sort();
  filter.replaceChildren(new Option("All ships",""),...ships.map(s=>new Option(s,s)));
  el("ship-label").hidden=ships.length<2;
  if(init && ships.includes(params.get("ship"))) filter.value=params.get("ship");
  search.value=init?params.get("q")||"":"";
  el("description").textContent=descriptions[chooser.value];
  el("download").href=data.file;
  el("download").download=data.file.split("/").pop();
  order=init?fields.indexOf(params.get("sort")):-1;
  reverse=init&&params.get("dir")==="desc";
  sheet.scrollLeft=0;
  apply(init?Number(params.get("page"))-1:0);
}
function apply(target=0) {
  const words=search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  rows=data.rows.filter(row=>(!filter.value||shipName(row[shipIndex])===filter.value) &&
    (!words.length||words.every(w=>row.some(v=>v.toLowerCase().includes(w)||display(v).toLowerCase().includes(w)))));
  if (order>=0) rows.sort((a,b)=>{
    const x=a[order], y=b[order];
    if(!x||!y) return Number(!x)-Number(!y);
    const diff=Number.isFinite(+x)&&Number.isFinite(+y)?+x-+y:collate.compare(display(x),display(y));
    return reverse?-diff:diff;
  });
  const head=document.querySelector("#grid thead");
  head.replaceChildren();
  const tr=element(head,"tr","");
  fields.forEach((key,i)=>{
    const th=element(tr,"th","");
    th.setAttribute("aria-sort",i===order?(reverse?"descending":"ascending"):"none");
    const b=element(th,"button",(pressureLabels[chooser.value]?.[key]||headings[key]||key)+(i===order?(reverse?" ↓":" ↑"):""));
    b.title=key;
    b.onclick=()=>{reverse=order===i&&!reverse;order=i;apply();head.querySelectorAll("button")[i].focus({preventScroll:true})};
  });
  render(target);
}
function render(target) {
  const pages=Math.max(1,Math.ceil(rows.length/size));
  page=Math.max(0,Math.min(pages-1,Number.isInteger(target)?target:0));
  const body=document.querySelector("#grid tbody");
  body.replaceChildren();
  for (const row of rows.slice(page*size,(page+1)*size)) {
    const obj=byFields(fields,row);
    const tr=element(body,"tr","");
    row.forEach((v,i)=>{
      const key=fields[i];
      const td=element(tr,"td","");
      if (v.startsWith("https://archive.org/")) manuscript(td,"Open",v);
      else if (key==="image"&&chooser.value==="manuscript_links") {
        const stem=obj.ship==="Corwin"?"pics2%20"+v:"b001of010_"+v.padStart(4,"0");
        const link=element(td,"a",v+" ↗");
        link.href="https://oldweather.s3.amazonaws.com/ow3/USS%20"+obj.ship+"/"+obj.ship+"_1881/"+stem+"_0.jpg";
      }
      else if (key==="scan_n") manuscript(td,"Scan "+v,oscarScan(obj.context_date));
      else if (key==="inferred"||key==="inferred_heading") element(td,"a",v).href="calendar.html?day="+v;
      else if (key==="day"&&obj.position) element(td,"a",v).href="map.html?ship="+shipName(obj.voyage)+"&day="+v;
      else if (key==="uid") element(td,"a",v).href="tables.html?set=icoads&q="+encodeURIComponent(v);
      else if (key==="whoi") element(td,"a",v).href="tables.html?set=whoi&q="+encodeURIComponent(v);
      else {
        td.textContent=display(v)||"—";
        if(v.length>34)td.className="sentence";
      }
    });
  }
  if(!rows.length) element(element(body,"tr",""),"td","No matches. Try another search.").colSpan=fields.length;
  el("found").textContent="Rows · "+rows.length.toLocaleString("en-US")+" of "+data.rows.length.toLocaleString("en-US");
  el("counter").textContent=(page+1)+" / "+pages;
  el("prev").disabled=page===0;
  el("next").disabled=page+1===pages;
  sheet.scrollTop=0;
  saveView({set:chooser.value,ship:filter.value,q:search.value,page:page?page+1:null,sort:fields[order],dir:reverse?"desc":null});
}
chooser.onchange=()=>setup();
filter.onchange=search.oninput=()=>apply();
el("next").onclick=()=>render(page+1);
el("prev").onclick=()=>render(page-1);
el("reset").onclick=()=>setup();
if(Object.hasOwn(catalog,params.get("set"))) chooser.value=params.get("set");
setup(true);
