"use strict";
const descriptions = {
  roscoe:"Слева дата из рукописи, справа восстановленный день. Разница дана в сутках. Разница широт указана в градусах.",
  observations:"Для каждой записи WHOI у нас три даты ICOADS. Сдвиг +1 означает следующий день в ICOADS. Пустое поле означает, что для сравнения не хватает данных.",
  cases:"Медианная разница между источниками. Для широты и расстояния используем километры, для направления ветра — градусы. Счётчики сравнивают следующий день с исходным.",
  validation:"Средняя разница широт на отложенных днях, в километрах. Вклад каждого дня ограничен 100 км.",
  holdout:"Каждый месяц по очереди исключали из расчёта. В последних столбцах суммы отклонений по дням. Для среднего разделите сумму на число дат.",
  breaks:"Как меняется сдвиг в течение рейса. Пустые даты означают, что лучше оставить одну поправку. В таблицу вошли и суда, у которых совпало только название.",
  gaps:"Сравнение широт за 30 дней до и после перерыва. Перерыв сам по себе не подтверждает заход в порт.",
  screen:"Первичная проверка названий. Совпадение имени не гарантирует, что мы нашли один и тот же корабль. Разница широт дана в километрах.",
  "logbooks-1864":"Свидетельства шторма в Северной Атлантике. Даты оставлены так, как их записали моряки.",
  chronology:"Расшифровка журнала Roscoe. Широта DDMM записана в градусах и минутах. Разность широт дана в десятичных градусах.",
  aowl_20250916:"Записи Roscoe из American Offshore Whaling Logbooks. Версия от 16 сентября 2025 года.",
  oscar_dates:"Что мы прочитали на страницах Oscar и какие широты нашли в архиве AOWL.",
  whoi:"Наблюдения WHOI Tier 1. Координаты в десятичных градусах. Ветер показывает, откуда он дул.",
  icoads:"Коллекция US Maury, ICOADS. Долгота к западу от Гринвича отрицательная. Дата C99 взята из приложения к записи."
};
const headings={
  voyage:"Рейс",written:"Журнал",inferred:"Календарь",weekday:"День недели",delta:"Разница, сут.",ddmm:"Широта DDMM",written_error:"По журналу, °",inferred_error:"По календарю, °",note:"Событие",scan:"Скан",other:"Другое судно",
  day:"Дата WHOI",whoi:"ID WHOI",lag:"Сдвиг, сут.",archive_day:"Дата ICOADS",uid:"UID",latitude:"Широта, км",position:"Расстояние, км",direction:"Ветер, °",
  start:"Начало",end:"Конец",metric:"Показатель",n:"Дат",minus:"Накануне",same:"Тот же день",plus:"Назавтра",better:"Ближе",worse:"Дальше",
  months:"Месяцев",ambiguous:"В интервале смены",raw:"Без поправки",constant:"Постоянная",fit:"Со сменой",month:"Месяц",before:"До, сут.",after:"После, сут.",last:"Последняя до",first:"Первая после",
  raw_median:"Медиана до",fit_median:"Медиана после",raw_loss:"Сумма до",constant_loss:"Сумма с поправкой",fit_loss:"Сумма со сменой",cap:"Порог, км",constant_cost:"Сумма с поправкой",cost:"Сумма по модели",
  captain:"Капитан",port:"Порт",selected:"В выборке",ship:"Судно",log_date:"Дата в журнале",lat_N_deg_min:"Широта N",lon_W_deg_min:"Долгота W",wind_from_reading:"Ветер",note_ru:"Запись",source:"Источник",
  hand_weekday:"День недели",hand_date:"В журнале",inferred_heading:"По календарю",delta_days:"Сдвиг, сут.",hand_lat_ddmm:"Широта DDMM",match_note:"Событие",crosscheck:"Второй журнал",
  sequence:"Номер",date:"Дата",lat:"Широта",lon:"Долгота",encounter:"Встреча",species:"Вид",id:"ID",wind:"Ветер, °",attached_date:"Дата C99",
  context_date:"Дата",scan_n:"Страница",weekday_read:"В журнале",weekday_expected:"По календарю",latitude_read:"Широта",aowl_same:"AOWL в этот день",aowl_next:"AOWL назавтра"
};
for (const [name,title] of [["pre","До"],["post","После"]]) {
  for (const key of ["n","minus","same","plus","better","worse"]) headings[name+"_"+key]=title+" · "+headings[key];
}
for(const [name,title] of [["hand","Журнал"],["inferred","Календарь"]]) {
  for (const [suffix,label] of [["seq","№"],["lat","широта"],["abs_error_deg","разница, °"]])
    headings[name+"_date_"+suffix]=title+" · "+label;
}
const labels={latitude:"Широта, км",position:"Расстояние, км",direction:"Ветер, °",True:"Да",False:"Нет",Sun:"Вс",Mon:"Пн",Tue:"Вт",Wed:"Ср",Thu:"Чт",Fri:"Пт",Sat:"Сб"};
const display=value=>Object.hasOwn(labels,value)?labels[value]:value;
const shipName=s=>s.split(" (")[0];
const size=25;
const chooser=el("dataset"), filter=el("ship"), search=el("query"), sheet=document.querySelector(".sheet");
for(const [id,t] of Object.entries(catalog)) chooser.add(new Option(t.title,id));
const collate=new Intl.Collator("ru",{numeric:true});
let data, fields, shipIndex, rows, page, order, reverse;
function setup(init=false) {
  data=catalog[chooser.value];
  fields=data.fields;
  shipIndex=fields.findIndex(key=>key==="voyage"||key==="ship");
  const ships=shipIndex<0?[]:[...new Set(data.rows.map(r=>shipName(r[shipIndex])))].sort();
  filter.replaceChildren(new Option("Все суда",""),...ships.map(s=>new Option(s,s)));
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
    const b=element(th,"button",(headings[key]||key)+(i===order?(reverse?" ↓":" ↑"):""));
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
      if (v.startsWith("https://archive.org/")) manuscript(td,"Открыть",v);
      else if (key==="scan_n") manuscript(td,"Лист "+v,oscarScan(obj.context_date));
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
  if(!rows.length) element(element(body,"tr",""),"td","Совпадений нет. Попробуйте другой запрос.").colSpan=fields.length;
  el("found").textContent="Найдено строк · "+rows.length.toLocaleString("ru-RU")+" из "+data.rows.length.toLocaleString("ru-RU");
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
