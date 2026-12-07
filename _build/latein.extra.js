/* Latein-Extras: Formen-Trainer. Bewusst ohne neue JS-Syntax (altes iOS). */
(function(){
var L=__LAT__;
var TN={pr:"Präsens",im:"Imperfekt",fu:"Futur"};
var MAC={"ā":"a","ē":"e","ī":"i","ō":"o","ū":"u","ȳ":"y","Ā":"a","Ē":"e","Ī":"i","Ō":"o","Ū":"u"};
function norm(s){s=String(s||"").toLowerCase();var o="",i,c;for(i=0;i<s.length;i++){c=s.charAt(i);if(MAC[c])c=MAC[c];if(/[a-zäöüß]/.test(c))o+=c}
  /* Längenstriche, die als eigenes Zeichen kommen (z. B. a + ̄), fallen oben schon weg */
  return o}
function rnd(n){return Math.floor(Math.random()*n)}
function pick(a){return a[rnd(a.length)]}
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=rnd(i+1),t=a[i];a[i]=a[j];a[j]=t}return a}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]})}
function first(de){return de.split(",")[0]}
var REF=["mich","dich","sich","uns","euch","sich"];
function fde(de,p){var d=first(de);if(d.indexOf("sich ")===0)d=REF[p]+" "+d.slice(5);return L.W[p]+" "+d}
function rule(inf){var v=L.V[inf];
  if(v.t==="x")return "<b>"+inf+"</b> ist unregelmäßig"+(v.ghost?" (bildet das Futur wie das Gespenst)":"")+": "+v.fu.join(", ");
  return L.K[v.t]+" → "+(v.ghost?"👻 Gespenst: ":"🐪 Kamel: ")+"Präsensstamm <b>"+v.st+"</b> + "+(v.ghost?"b / bi / bu":"a / ē / e")+" + Endung"}

/* Grundgerüst: Runde mit 10 Aufgaben, Falsches kommt am Ende nochmal */
function Round(el,make,draw,n){
  var me=this;me.el=el;me.make=make;me.draw=draw;me.n=n||10;me.start();
}
Round.prototype.start=function(){this.items=this.make(this.n);this.base=this.items.length;this.i=0;this.score=0;this.done=false;this.render()};
Round.prototype.render=function(){
  var me=this,el=me.el;
  if(me.i>=me.items.length){
    var msg=me.score===me.base?"Alles richtig! Optimē! 🎉":me.score>=me.base*0.8?"Sehr gut!":"Übe ruhig noch eine Runde.";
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
  var nb=f.querySelector("[data-next]");
  nb.onclick=function(){me.i++;me.render();var inp=me.el.querySelector("input");if(inp)inp.focus();else{var b=me.el.querySelector(".opt");if(b)b.focus()}};
  nb.focus();
};

/* Eingabefeld mit Prüfen-Knopf */
function typer(body,html,answer,ph,cb,show){
  body.innerHTML="<div class=\"tr-q\">"+html+"</div><div class=\"tr-in\"><input type=\"text\" autocomplete=\"off\" autocapitalize=\"off\" autocorrect=\"off\" spellcheck=\"false\" enterkeyhint=\"done\" placeholder=\""+ph+"\" aria-label=\""+ph+"\"><button class=\"btn\">Prüfen</button></div><p class=\"meta\">Längenstriche wie ā musst du nicht tippen.</p>";
  var inp=body.querySelector("input"),btn=body.querySelector("button");
  function check(){if(btn.disabled)return;var v=norm(inp.value);if(!v){inp.focus();return}
    var ans=[].concat(answer),ok=false;for(var a=0;a<ans.length;a++)if(v===norm(ans[a]))ok=true;inp.className=ok?"right":"wrong";inp.disabled=true;btn.disabled=true;cb(ok,show(ok))}
  btn.onclick=check;
  inp.addEventListener("keydown",function(e){if(e.key==="Enter"||e.keyCode===13){e.preventDefault();check()}});
}
/* Knöpfe zur Auswahl */
function chooser(body,html,labels,right,cls,cb,show){
  var h="<div class=\"tr-q\">"+html+"</div><div class=\""+cls+"\">";
  for(var i=0;i<labels.length;i++)h+="<button class=\"opt\" data-i=\""+i+"\">"+labels[i]+"</button>";
  body.innerHTML=h+"</div>";
  var bs=body.querySelectorAll(".opt");
  for(var j=0;j<bs.length;j++)bs[j].onclick=function(){
    var k=+this.getAttribute("data-i");for(var m=0;m<bs.length;m++){bs[m].disabled=true;if(m===right)bs[m].className+=" right"}
    if(k!==right)this.className+=" wrong";cb(k===right,show(k===right))};
}

/* 1. Futur bilden */
function mkBuild(set){return function(n){
  var pool=L.sets[set],out=[],seen={},tries=0;
  while(out.length<n&&tries<500){tries++;var inf=pick(pool),p=rnd(6),key=inf+p;
    if(seen[key])continue;if(out.length&&out[out.length-1].inf===inf&&pool.length>3)continue;seen[key]=1;out.push({inf:inf,p:p})}
  return out}}
function drawBuild(it,body,cb){
  var v=L.V[it.inf];
  var html="Bilde das <b>Futur</b>: <b>"+L.P[it.p]+"</b><span class=\"tr-big\">"+it.inf+"</span><span class=\"meta\">"+esc(v.lern)+" · "+v.de+"</span><br><span class=\"meta\">→ "+fde(v.de,it.p)+"</span>";
  typer(body,html,v.fu[it.p],"Futurform eintippen",cb,function(ok){
    return "<span class=\"lat\" style=\"font-size:1.25rem\">"+v.fum[it.p]+"</span> = "+fde(v.de,it.p)+"<br>"+rule(it.inf)})}

/* 2. Gespenst oder Kamel */
function mkSort(n){return shuffle(L.sets.sort).slice(0,n).map(function(inf){return {inf:inf}})}
function drawSort(it,body,cb){
  var v=L.V[it.inf];
  chooser(body,"Welches Futur hat dieses Verb?<span class=\"tr-big\">"+esc(v.lern)+"</span><span class=\"meta\">"+v.de+"</span>",
    ["👻 Gespenst<br><small>bo, bi, bu</small>","🐪 Kamel<br><small>am, ē, e</small>"],v.ghost?0:1,"tr-two",cb,function(){
    var why=v.t==="x"?"īre (und adīre) bildet das Futur wie das Gespenst.":L.K[v.t]+(v.ghost?" → Gespenst.":" → Kamel.");
    return why+" <span class=\"lat\">"+v.fum[0]+", "+v.fum[1]+", "+v.fum[2]+" …</span>"})}

/* 3. Präsens, Imperfekt oder Futur? */
function mkWhich(n){
  var out=[],seen={},tries=0,T=["pr","im","fu"];
  while(out.length<n&&tries<500){tries++;var it;
    if(Math.random()<0.5){var t=pick(L.trap);it={inf:t[0],t:t[1],p:t[2]}}
    else it={inf:pick(L.sets.all),t:pick(T),p:rnd(6)};
    var key=it.inf+it.t+it.p;if(seen[key])continue;seen[key]=1;out.push(it)}
  return out}
function drawWhich(it,body,cb){
  var v=L.V[it.inf],T=["pr","im","fu"],form=v[it.t][it.p];
  chooser(body,"Welches Tempus ist das?<span class=\"tr-big\">"+form+"</span><span class=\"meta\">von "+it.inf+" ("+v.de+")</span>",
    ["Präsens","Imperfekt","Futur"],T.indexOf(it.t),"tr-three",cb,function(){
    return "<span class=\"lat\">"+form+"</span> = "+L.P[it.p]+" "+TN[it.t]+".<br>Präsens: <span class=\"lat\">"+v.pr[it.p]+"</span> · Imperfekt: <span class=\"lat\">"+v.im[it.p]+"</span> · Futur: <span class=\"lat\">"+v.fum[it.p]+"</span>"})}

/* 4. Vokabeln tippen */
function mkVok(set){return function(n){return shuffle(L.vok[set]).slice(0,n).map(function(v){return {v:v}})}}
function drawVok(it,body,cb){
  typer(body,"Wie heißt das auf Latein?<span class=\"tr-big\" style=\"font-family:inherit;font-size:1.5rem\">"+esc(it.v[1])+"</span>",it.v[0],"lateinisches Wort",cb,function(){
    return "Lernform: <span class=\"lat\">"+esc(it.v[2])+"</span>"})}

var all=document.querySelectorAll("[data-trainer]");
for(var i=0;i<all.length;i++){var el=all[i],k=el.getAttribute("data-trainer");
  if(k==="build")new Round(el,mkBuild(el.getAttribute("data-set")||"all"),drawBuild,10);
  else if(k==="sort")new Round(el,mkSort,drawSort,12);
  else if(k==="which")new Round(el,mkWhich,drawWhich,12);
  else if(k==="vok")new Round(el,mkVok(el.getAttribute("data-set")||"check"),drawVok,12);
}
})();
