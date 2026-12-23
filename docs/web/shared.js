"use strict";
const el = id => document.getElementById(id);
const params = new URLSearchParams(location.search);
const dateText = date => new Date(date + "T00:00:00Z").toLocaleDateString("en-US", {
  timeZone:"UTC", day:"numeric", month:"long", year:"numeric"
});
const km = value => Number(value).toLocaleString("en-US",{minimumFractionDigits:2, maximumFractionDigits:2}) + " km";
const byFields = (fields, row) => Object.fromEntries(fields.map((key,i)=>[key,row[i]]));
function records(name) {
  const data = catalog[name];
  return data.rows.map(row => byFields(data.fields, row));
}
function saveView(values) {
  const query = new URLSearchParams(Object.entries(values).filter(([,v])=>v!=="" && v!=null));
  history.replaceState(null, "", location.pathname + (query.size ? "?" + query : "") + location.hash);
}
function element(parent, tag, text, className) {
  const node=document.createElement(tag);
  node.textContent = text;
  if(className) node.className=className;
  parent.append(node);
  return node;
}
function manuscript(parent, title, url) {
  if(!url || !url.startsWith("https://archive.org/")) return;
  const a=element(parent, "a", title+" ↗");
  a.href=url; a.target="_blank"; a.rel="noopener";
}
function oscarScan(day) {
  const page = records("oscar_dates").find(r=>r.context_date===day)?.scan_n ||
    ({"1838-03-13":70,"1838-03-14":70})[day];
  return page ? "https://archive.org/details/logbookofoscarba1836osca/page/n"+page+"/mode/1up" : null;
}
