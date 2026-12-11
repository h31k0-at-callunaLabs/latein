/* Mathe-Extras: Prozentrechnung. Bewusst ohne neue JS-Syntax (altes iOS). */
(function(){
var M=__MATHE__;
function rnd(n){return Math.floor(Math.random()*n)}
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=rnd(i+1),t=a[i];a[i]=a[j];a[j]=t}return a}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]})}
var ROLE={gw:"<b class=\"r-gw\">Grundwert (Gw)</b>",pw:"<b class=\"r-pw\">Prozentwert (Pw)</b>",ps:"<b class=\"r-ps\">Prozentsatz (p%)</b>"};
var FORM={pw:"<b class=\"r-pw\">Pw</b> = <b class=\"r-ps\">p%</b> · <b class=\"r-gw\">Gw</b>",ps:"<b class=\"r-ps\">p%</b> = <b class=\"r-pw\">Pw</b> : <b class=\"r-gw\">Gw</b>",gw:"<b class=\"r-gw\">Gw</b> = <b class=\"r-pw\">Pw</b> : <b class=\"r-ps\">p%</b>"};

/* Zahl aus der Eingabe lesen: 12,5 · 12.5 · 1.000 · 1 000 · 40 % · 80 € */
function num(s){
  s=String(s||"").replace(/[\s  ]/g,"");
  s=s.replace(/[^0-9,.\-]/g,"");
  if(!s)return null;
  if(/^\d{1,3}(\.\d{3})+(,\d+)?$/.test(s))s=s.replace(/\./g,"");
  s=s.replace(",",".");
  if((s.match(/\./g)||[]).length>1)return null;
  var v=parseFloat(s);return isNaN(v)?null:v;
}
/* Zahl schön auf Deutsch: 12,5 · 29 412 */
function fmt(x){
  var neg=x<0;x=Math.abs(Math.round(x*10000)/10000);
  var s=String(x),parts=s.split("."),g=parts[0];
  if(g.length>4)g=g.replace(/\B(?=(\d{3})+(?!\d))/g,"\u00a0");
  return (neg?"−":"")+g+(parts[1]?","+parts[1]:"");
}
function same(a,b){return Math.abs(a-b)<0.0051}

/* Grundgerüst: Runde mit n Aufgaben, Falsches kommt am Ende nochmal */
function Round(el,make,draw,n){this.el=el;this.make=make;this.draw=draw;this.n=n||10;this.start()}
Round.prototype.start=function(){this.items=this.make(this.n);this.base=this.items.length;this.i=0;this.score=0;this.render()};
Round.prototype.render=function(){
  var me=this,el=me.el;
  if(me.i>=me.items.length){
    var msg=me.score===me.base?"Alles richtig! 🎉":me.score>=me.base*0.8?"Sehr gut!":"Übe ruhig noch eine Runde. Es kommen neue Aufgaben.";
    el.innerHTML="<h3>"+me.score+" von "+me.base+" richtig</h3><p>"+msg+"</p><div class=\"row\"><button class=\"btn\" data-new>Neue Runde</button></div>";
    el.querySelector("[data-new]").onclick=function(){me.start()};return;
  }
  var it=me.items[me.i];me.answered=false;
  el.innerHTML="<p class=\"meta\">Aufgabe "+(me.i+1)+" von "+me.items.length+"</p><div class=\"bar\"><i style=\"width:"+(me.i/me.items.length*100)+"%\"></i></div>"+
    (it.rep?"<p class=\"tr-again\">Wiederholung: Das war vorhin falsch.</p>":"")+"<div data-body></div><div data-fb></div>";
  me.draw(it,el.querySelector("[data-body]"),function(ok,fb){me.answer(ok,fb)});
};
Round.prototype.answer=function(ok,fb){
  var me=this;if(me.answered)return;me.answered=true;
  var it=me.items[me.i];
  if(ok&&!it.rep)me.score++;
  if(!ok&&!it.rep){var c={};for(var k in it)c[k]=it[k];c.rep=true;me.items.push(c)}
  var f=me.el.querySelector("[data-fb]");
  f.innerHTML="<div class=\"fb "+(ok?"right":"wrong")+"\"><b>"+(ok?"Richtig!":"Nicht ganz.")+"</b> "+fb+"</div><div class=\"row\"><button class=\"btn\" data-next>Weiter</button></div>";
  f.querySelector("[data-next]").onclick=function(){me.i++;me.render()};
};

/* Knöpfe zur Auswahl */
function chooser(body,html,labels,right,cls,cb,show){
  var h="<div class=\"tr-q\">"+html+"</div><div class=\""+cls+"\">";
  for(var i=0;i<labels.length;i++)h+="<button class=\"opt\" data-i=\""+i+"\">"+labels[i]+"</button>";
  body.innerHTML=h+"</div>";
  var bs=body.querySelectorAll(".opt");
  for(var j=0;j<bs.length;j++)bs[j].onclick=function(){
    var k=+this.getAttribute("data-i");for(var m=0;m<bs.length;m++){bs[m].disabled=true;if(m===right)bs[m].className+=" right"}
    if(k!==right)this.className+=" wrong";cb(k===right,show(k===right,k))};
}

/* Eingabefelder mit Prüfen-Knopf. fields: [{label, unit}] · check(values) -> [ok, feedback] */
function inputs(body,html,fields,check){
  var h="<div class=\"tr-q\">"+html+"</div>";
  for(var i=0;i<fields.length;i++)h+="<label class=\"tr-lab\">"+fields[i].label+"</label><div class=\"tr-in\"><input type=\"text\" inputmode=\"decimal\" autocomplete=\"off\" autocorrect=\"off\" spellcheck=\"false\" enterkeyhint=\"done\" aria-label=\""+esc(fields[i].label.replace(/<[^>]+>/g,""))+"\"><span class=\"tr-unit\">"+(fields[i].unit||"")+"</span></div>";
  h+="<div class=\"row\"><button class=\"btn\" data-chk>Prüfen</button></div><p class=\"meta\">Kommazahlen mit Komma, zum Beispiel 12,5. Die Einheit musst du nicht tippen.</p>";
  body.innerHTML=h;
  var ins=body.querySelectorAll("input"),btn=body.querySelector("[data-chk]"),done=false;
  function go(){
    if(done)return;var vals=[],k;
    for(k=0;k<ins.length;k++){var v=num(ins[k].value);if(v===null){ins[k].focus();return}vals.push(v)}
    done=true;btn.disabled=true;
    var r=check(vals);
    for(k=0;k<ins.length;k++){ins[k].disabled=true;ins[k].className=r[2]?(r[2][k]?"right":"wrong"):(r[0]?"right":"wrong")}
    r[3](r[0],r[1]);
  }
  btn.onclick=go;
  for(var j=0;j<ins.length;j++)ins[j].addEventListener("keydown",function(e){if(e.key==="Enter"||e.keyCode===13){e.preventDefault();var nx=this.parentNode.nextSibling;
    while(nx&&!(nx.querySelector&&nx.querySelector("input")))nx=nx.nextSibling;
    var ni=nx?nx.querySelector("input"):null;if(ni&&!ni.value)ni.focus();else go()}});
}

/* ---------- 1. Prozent, Bruch, Dezimalzahl */
var FN=["Prozent","Bruch","Dezimalzahl"];
function mkConv(n){
  var out=[],pool=shuffle(M.conv);
  for(var i=0;i<n;i++){var it=pool[i%pool.length],a=rnd(3),b=(a+1+rnd(2))%3;out.push({row:it,from:a,to:b})}
  return out}
function drawConv(it,body,cb){
  var others=shuffle(M.conv.filter(function(r){return r!==it.row})).slice(0,2);
  var opts=shuffle([it.row].concat(others)),right=opts.indexOf(it.row);
  chooser(body,"Was ist dasselbe als <b>"+FN[it.to]+"</b>?<span class=\"tr-big\">"+it.row[it.from]+"</span>",
    opts.map(function(r){return r[it.to]}),right,"tr-three",cb,function(){
      return it.row[0]+" = "+it.row[1]+" = "+it.row[2]+(it.row[3]?"<br>"+it.row[3]:"")});
}

/* ---------- 2. Was ist gesucht? */
function mkRole(n){
  var out=[],sc=shuffle(M.scen),k=["pw","ps","gw"];
  for(var i=0;i<n;i++)out.push({s:sc[i%sc.length],k:k[i%3]});
  return shuffle(out)}
function rolesLine(s,k){
  function v(x,t){return x===k?"<b>gesucht</b>":t}
  return "<span class=\"r-gw\">Gw</span> = "+v("gw",s.gwt)+" · <span class=\"r-pw\">Pw</span> = "+v("pw",s.pwt)+" · <span class=\"r-ps\">p%</span> = "+v("ps",s.pst)}
function drawRole(it,body,cb){
  var s=it.s,K=["gw","pw","ps"];
  chooser(body,s["q_"+it.k]+"<p class=\"meta\">Was wird gesucht?</p>",
    ["<span class=\"r-gw\">Grundwert</span><br><small>das Ganze</small>","<span class=\"r-pw\">Prozentwert</span><br><small>der Teil</small>","<span class=\"r-ps\">Prozentsatz</span><br><small>wie viel %</small>"],
    K.indexOf(it.k),"tr-three",cb,function(){return "Gesucht ist der "+ROLE[it.k]+".<br>"+rolesLine(s,it.k)});
}

/* ---------- 3. Welche Formel? */
function drawFormel(it,body,cb){
  var s=it.s,K=["pw","ps","gw"];
  chooser(body,s["q_"+it.k]+"<p class=\"meta\">Welche Formel brauchst du?</p>",
    [FORM.pw,FORM.ps,FORM.gw],K.indexOf(it.k),"tr-three tr-formel",cb,function(){
      return "Gesucht ist der "+ROLE[it.k]+". Halte ihn im Dreieck zu: "+FORM[it.k]+"<br>"+rolesLine(s,it.k)});
}

/* ---------- 4. Ausrechnen */
function mkCalc(set){return function(n){
  /* jede Aufgabe höchstens einmal pro Runde */
  var ks=set==="mix"?["pw","ps","gw"]:[set],out=[],i,sc=shuffle(M.scen),pu={pw:shuffle(M.pure.pw),ps:shuffle(M.pure.ps),gw:shuffle(M.pure.gw)},si=0,pi={pw:0,ps:0,gw:0};
  for(i=0;i<n;i++){var k=ks[i%ks.length];
    if(i%2===0)out.push({k:k,s:sc[si++%sc.length]});
    else out.push({k:k,t:pu[k][pi[k]++%pu[k].length]})}
  return shuffle(out)}}
function drawCalc(it,body,cb){
  var t=it.s?it.s:it.t,k=it.k,q=it.s?t["q_"+k]:t.q,unit=k==="ps"?"%":t.unit;
  var want=k==="pw"?t.pw:k==="gw"?t.gw:t.p;
  inputs(body,q,[{label:"Deine Lösung",unit:unit}],function(v){
    var ok=same(v[0],want),hint="";
    if(!ok&&k==="ps"&&same(v[0]*100,want))hint="<br>Fast! <b>"+fmt(v[0])+"</b> ist der Anteil als Dezimalzahl. Jetzt noch <b>mal 100</b>, dann hast du Prozent: "+fmt(want)+" %.";
    if(!ok&&k==="pw"&&same(v[0],t.gw*t.p))hint="<br>Achtung: Du hast mit "+fmt(t.p)+" gerechnet. Rechne mit der Dezimalzahl: "+fmt(t.p)+" % = "+fmt(t.p/100)+".";
    if(!ok&&k==="gw"&&same(v[0],t.pw*t.p/100))hint="<br>Achtung: Du hast <b>mal</b> gerechnet. Beim Grundwert teilst du: "+FORM.gw+". Der Grundwert ist das Ganze, also größer als der Teil.";
    return [ok,sol(t,k)+hint,null,cb]});
}
function sol(t,k){
  var u=t.unit?" "+t.unit:"",P=fmt(t.p),d=fmt(t.p/100),r;
  if(k==="pw")r=FORM.pw+"<br><span class=\"r-pw\">Pw</span> = "+d+" · "+fmt(t.gw)+u+" = <b>"+fmt(t.pw)+u+"</b>";
  else if(k==="ps")r=FORM.ps+"<br><span class=\"r-ps\">p%</span> = "+fmt(t.pw)+" : "+fmt(t.gw)+" = "+d+" = <b>"+P+" %</b>";
  else r=FORM.gw+"<br><span class=\"r-gw\">Gw</span> = "+fmt(t.pw)+u+" : "+d+" = <b>"+fmt(t.gw)+u+"</b>";
  return r+(t["a_"+k]?"<br><i>"+t["a_"+k]+"</i>":"");
}

/* ---------- 5. Dreisatz mit Tabelle */
function dsTable(rows,ops,blank){
  /* rows: [[links, rechts] x3], ops: [[links, rechts] x2]; blank: Zeilen, die leer bleiben */
  var h="<table class=\"ds\"><tr><th>Prozent</th><th>Wert</th></tr>";
  for(var i=0;i<3;i++){
    h+="<tr><td>"+rows[i][0]+"</td><td>"+(blank&&blank[i]?"<span class=\"ds-q\">"+blank[i]+"</span>":rows[i][1])+"</td></tr>";
    if(i<2)h+="<tr class=\"op\"><td>"+ops[i][0]+" ↓</td><td>↓ "+ops[i][1]+"</td></tr>"}
  return h+"</table>"}
function mkDs(n){var a=shuffle(M.ds),out=[];for(var i=0;i<n;i++)out.push(a[i%a.length]);return out}
function drawDs(it,body,cb){
  var u=it.unit?" "+it.unit:"";
  var tbl=dsTable(it.rows,it.ops,[null,"①","②"]);
  inputs(body,it.q+tbl,[{label:"① Was gehört zu "+it.rows[1][0]+"?",unit:it.unit},{label:"② Was gehört zu "+it.rows[2][0]+"?",unit:it.unit}],function(v){
    var a=same(v[0],it.v1),b=same(v[1],it.v2);
    return [a&&b,dsTable(it.rows,it.ops)+"<i>"+it.a+"</i>"+(a?"":"<br>Tipp zu ①: Rechne in beiden Spalten dasselbe ("+it.ops[0][0]+")."),[a,b],cb]});
}

/* ---------- 6. Schätzen */
function mkEst(n){return shuffle(M.est).slice(0,n)}
function drawEst(it,body,cb){
  var opts=shuffle(it.o.map(function(x,i){return [x,i]})),right=0;
  for(var i=0;i<opts.length;i++)if(opts[i][1]===0)right=i;
  chooser(body,it.q+"<p class=\"meta\">Schätze ohne genaues Rechnen.</p>",opts.map(function(x){return x[0]}),right,"tr-three",cb,function(){return it.w});
}

/* ---------- Formeldreieck zum Antippen */
function mountDreieck(el){
  el.innerHTML="<p class=\"hint\" style=\"margin-top:0\">👆 Tippe auf das, was du <b>suchst</b>. Es wird zugehalten. Was übrig bleibt, ist deine Formel.</p>"+
   "<div class=\"fd\"><div class=\"fd-tri\" aria-hidden=\"true\"></div>"+
   "<button class=\"fd-top fd-k\" data-k=\"pw\">Pw</button><div class=\"fd-line\"></div>"+
   "<button class=\"fd-l fd-k\" data-k=\"ps\">p%</button><span class=\"fd-dot\">·</span><button class=\"fd-r fd-k\" data-k=\"gw\">Gw</button></div>"+
   "<div class=\"fd-out\" aria-live=\"polite\"><p class=\"meta\">Noch nichts zugehalten.</p></div>";
  var bs=el.querySelectorAll(".fd-k"),out=el.querySelector(".fd-out");
  var TXT={pw:"Halte <b class=\"r-pw\">Pw</b> zu. Unten bleibt <b class=\"r-ps\">p%</b> · <b class=\"r-gw\">Gw</b> stehen, nebeneinander heißt <b>mal</b>.",
    ps:"Halte <b class=\"r-ps\">p%</b> zu. Übrig bleibt <b class=\"r-pw\">Pw</b> über dem Bruchstrich und <b class=\"r-gw\">Gw</b> darunter. Bruchstrich heißt <b>geteilt</b>.",
    gw:"Halte <b class=\"r-gw\">Gw</b> zu. Übrig bleibt <b class=\"r-pw\">Pw</b> über dem Bruchstrich und <b class=\"r-ps\">p%</b> darunter. Bruchstrich heißt <b>geteilt</b>."};
  var EX={pw:"Beispiel: 40 % von 200 € → Pw = 0,4 · 200 € = 80 €",ps:"Beispiel: 80 € von 200 € → p% = 80 : 200 = 0,4 = 40 %",gw:"Beispiel: 80 € sind 40 % → Gw = 80 € : 0,4 = 200 €"};
  for(var i=0;i<bs.length;i++)bs[i].onclick=function(){
    var k=this.getAttribute("data-k");
    for(var j=0;j<bs.length;j++)bs[j].className=bs[j].className.replace(" cov","")+(bs[j]===this?" cov":"");
    out.innerHTML="<p>Du suchst den "+ROLE[k]+".</p><p>"+TXT[k]+"</p><p class=\"fd-f\">"+FORM[k]+"</p><p class=\"meta\">"+EX[k]+"</p>"};
}

var all=document.querySelectorAll("[data-trainer]");
for(var i=0;i<all.length;i++){var el=all[i],k=el.getAttribute("data-trainer");
  if(k==="conv")new Round(el,mkConv,drawConv,10);
  else if(k==="role")new Round(el,mkRole,drawRole,9);
  else if(k==="formel")new Round(el,mkRole,drawFormel,9);
  else if(k==="calc")new Round(el,mkCalc(el.getAttribute("data-set")||"mix"),drawCalc,8);
  else if(k==="ds")new Round(el,mkDs,drawDs,6);
  else if(k==="est")new Round(el,mkEst,drawEst,8);
  else if(k==="dreieck")mountDreieck(el);
}
})();
