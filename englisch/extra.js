/* Englisch-Extras: Vorlesen (Hören) und Tagebuch-Prüfer. Bewusst ohne neue JS-Syntax (altes iOS). */
(function(){
function store(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(k));localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}}
function $(id){return document.getElementById(id)}

/* ===== Hören: Text vorlesen lassen ===== */
var hs=$("hear-src");
if(hs){
  var say=hs.getAttribute("data-say"),info=$("hear-info"),slow=false,plays=0;
  var can=("speechSynthesis" in window)&&(typeof SpeechSynthesisUtterance!=="undefined");
  if(!can){info.innerHTML="Dein Gerät kann leider nicht vorlesen. Öffne unten „Text anzeigen“ und lies den Text stattdessen.";$("hear-play").disabled=true;$("hear-slow").disabled=true}
  var parts=say.match(/[^.!?]+[.!?]+/g)||[say];
  function voice(){var vs=speechSynthesis.getVoices()||[],i;for(i=0;i<vs.length;i++)if(vs[i].lang==="en-GB"||vs[i].lang==="en_GB")return vs[i];for(i=0;i<vs.length;i++)if(/^en/.test(vs[i].lang))return vs[i];return null}
  function play(){
    speechSynthesis.cancel();var v=voice();
    parts.forEach(function(p,i){var u=new SpeechSynthesisUtterance(p.trim());u.lang="en-GB";u.rate=slow?0.72:0.9;if(v)u.voice=v;
      if(i===parts.length-1)u.onend=function(){info.textContent="Fertig. Du hast den Text "+plays+"× gehört."};speechSynthesis.speak(u)});
    plays++;info.textContent="Hör gut zu … (Durchgang "+plays+")";
  }
  if(can){
    $("hear-play").onclick=play;
    $("hear-stop").onclick=function(){speechSynthesis.cancel();info.textContent="Gestoppt."};
    $("hear-slow").onclick=function(){slow=!slow;this.textContent=slow?"🐢 Langsam: an":"🐢 Langsam: aus";this.setAttribute("aria-pressed",slow)};
    if(speechSynthesis.getVoices)speechSynthesis.getVoices();
  }
}

/* ===== Tagebuch-Prüfer ===== */
var ta=$("diary");
if(!ta)return;
var KEY="engl-ka-diary",MKEY="engl-ka-diary-man";
ta.value=store(KEY)||"";
var tm=null;
function words(){var w=ta.value.trim().split(/\s+/);return ta.value.trim()?w.length:0}
function upd(){$("diary-wc").textContent=words()+" Wörter"}
ta.addEventListener("input",function(){clearTimeout(tm);tm=setTimeout(function(){store(KEY,ta.value)},400);upd()});
upd();
var man=store(MKEY)||{};
var boxes=document.querySelectorAll("#diary-man input[type=checkbox]");
for(var b=0;b<boxes.length;b++){(function(cb){cb.checked=!!man[cb.id];cb.onchange=function(){man[cb.id]=cb.checked;store(MKEY,man)}})(boxes[b])}
$("diary-clear").onclick=function(){if(confirm("Willst du deinen Text wirklich löschen?")){ta.value="";store(KEY,"");upd();$("diary-res").innerHTML=""}};

function uniq(a){var o=[],i;for(i=0;i<a.length;i++)if(o.indexOf(a[i])<0)o.push(a[i]);return o}
function find(low,list){var f=[],i,re;for(i=0;i<list.length;i++){re=new RegExp("(^|[^a-z'])"+list[i].replace(/ /g,"\\s+")+"(?=[^a-z']|$)");if(re.test(low))f.push(list[i])}return f}
var FEEL=["amused","calm","cheerful","confident","delighted","excited","glad","grateful","great","happy","happier","optimistic","pleased","proud","relieved","surprised","thrilled","annoyed","angry","bored","cross","depressed","disappointed","embarrassed","frightened","frustrated","hurt","insecure","lonely","miserable","nervous","unhappy","scared","shocked","upset","terrible","worried","sad","sadder","jealous","desperate","curious","awful","hopeful"];
var ADV=["happily","sadly","quietly","loudly","nervously","excitedly","carefully","quickly","slowly","angrily","tightly","badly","easily","terribly","gently","politely","patiently","proudly","suddenly","seriously","calmly","cheerfully","kindly","nicely","perfectly","softly","fantastically","well","hard","fast"];
var CONN=["and","but","then","because","so","after that","first","finally","later","when","while","although","in the end","also","too"];
var MOD=["can't","cannot","can","couldn't","could","mustn't","must","shouldn't","should","may","might","have to","has to","had to"];
var SHORT=/(^|[^a-z'])(i'm|i've|i'll|i'd|it's|that's|what's|he's|she's|there's|let's|we're|they're|you're|we'll|you'll|she'll|he'll|they'll|we've|they've|you've|[a-z]+n't)(?=[^a-z']|$)/g;
var INF=["yay","wow","argh","ugh","phew","oh no","super","cool","awesome","brilliant","guess what","bff","no way","hmm"];
var DAYS=/(monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|february|march|april|may|june|july|august|september|october|november|december|[0-9])/;
var SPELL={lonly:"lonely",lonley:"lonely",suprised:"surprised",surprized:"surprised",excidet:"excited",excitet:"excited",exited:"excited (exited heißt „hinausgegangen“)",dissapointed:"disappointed",disapointed:"disappointed",angrey:"angry",visitet:"visited",freind:"friend",freinds:"friends",realy:"really",becouse:"because",beacause:"because",tommorow:"tomorrow",tomorow:"tomorrow",nervos:"nervous",hapy:"happy",happyly:"happily",familys:"family's",tought:"thought (Gedanke) oder taught (beigebracht)",allways:"always",alot:"a lot",frustated:"frustrated",embarassed:"embarrassed",jalous:"jealous",jelous:"jealous",desparate:"desperate",generos:"generous",wich:"which",untill:"until",playd:"played",cinemaa:"cinema"};

$("diary-check").onclick=function(){
  var raw=ta.value,t=raw.replace(/[’‘´`]/g,"'"),low=t.toLowerCase();
  var res=[];
  if(!raw.trim()){$("diary-res").innerHTML='<div class="fb wrong">Schreib zuerst deinen Tagebucheintrag in das Feld.</div>';return}
  function item(ok,txt,extra){res.push('<li class="'+(ok?"y":"n")+'">'+(ok?"✅ ":"⬜ ")+txt+(extra?' <span class="meta">'+extra+'</span>':"")+"</li>")}
  var head=low.slice(0,120);
  item(DAYS.test(head),"Datum oder Tag oben","z. B. Saturday, 13th August");
  item(/dear\s+diary/.test(low),"„Dear diary,“");
  var f=find(low,FEEL);item(f.length>=3,"Mindestens 3 Gefühlswörter",f.length?"gefunden: "+f.join(", "):"z. B. thrilled, excited, nervous, lonely");
  var a=find(low,ADV);item(a.length>=1,"Mindestens 1 adverb of manner",a.length?"gefunden: "+a.join(", "):"z. B. happily, nervously, carefully");
  var c=find(low,CONN);item(c.length>=4,"Mindestens 4 verschiedene Bindewörter",c.length?"gefunden: "+c.join(", "):"z. B. and, but, because, then, after that");
  var m=find(low,MOD);item(m.length>=1,"Mindestens 1 Modalverb",m.length?"gefunden: "+m.join(", "):"z. B. can't, must, should, could");
  var s=[],x;SHORT.lastIndex=0;while((x=SHORT.exec(low)))s.push(x[2]);s=uniq(s);item(s.length>=2,"Mindestens 2 Kurzformen",s.length?"gefunden: "+s.join(", "):"z. B. I'm, can't, it's");
  var inf=find(low,INF);item(inf.length>=1,"Lockere Wörter",inf.length?"gefunden: "+inf.join(", "):"z. B. yay, argh, wow, super");
  var ex=(t.match(/!/g)||[]).length;item(ex>=2,"Ausrufe mit „!“",ex+"× Ausrufezeichen");
  item(/\?/.test(t),"Eine (rhetorische) Frage","z. B. How generous is that?");
  var sents=low.split(/[.!?\n]+/),i1=false,i2=false,k;
  for(k=0;k<sents.length;k++){var se=sents[k];if(!/(^|[^a-z])if(?=[^a-z])/.test(se))continue;
    var two=/(^|[^a-z'])(would|could|wouldn't|couldn't)(?=[^a-z']|$)|(^|[^a-z'])(i|you|he|she|it|we|they)'d(?=[^a-z]|$)/.test(se);
    var one=/(^|[^a-z'])(will|won't|can|can't|must|may|might)(?=[^a-z']|$)|'ll(?=[^a-z]|$)/.test(se);
    if(two)i2=true;else if(one)i1=true}
  item(i1,"if-Satz Typ 1","If + simple present → will / can / must");
  item(i2,"if-Satz Typ 2","If + simple past → would / could");
  /* typische Fehler */
  if(/(^|[^a-z])if\s+[a-z]+\s+(will|would)(?=[^a-z]|$)/.test(low)||/(^|[^a-z])if\s+[a-z]+'(ll|d)(?=[^a-z]|$)/.test(low))warn("Im <b>if-Satz</b> steht kein <b>will</b> und kein <b>would</b>. Richtig: <i>If I <b>had</b> …, I would …</i>");
  if(/(^|[^a-z])(would|could|can|must|should|might|will)\s+to(?=[^a-z]|$)/.test(low))warn("Nach <b>would / can / must …</b> kommt <b>kein to</b>: <i>I would <b>be</b> sad.</i> (nicht <s>would to be</s>)");
  if(/(^|[^a-z])(bigger|smaller|better|worse|nicer|older|younger|happier|sadder|longer|shorter|faster|more\s+[a-z]+)\s+as(?=[^a-z]|$)/.test(low))warn("Beim Vergleichen heißt „als“ <b>than</b>: <i>bigger <b>than</b></i> (nicht <s>bigger as</s>)");
  var fl=low.match(/(^|[^a-z])(feel|feels|felt|feeling|look|looks|looked|sound|sounds|sounded|smell|smells|smelled|smelt|taste|tastes|tasted)\s+(so\s+|really\s+|very\s+|a bit\s+)?[a-z]+ly(?=[^a-z]|$)/g)||[];
  fl.forEach(function(q){if(!/(lonely|friendly|lovely|silly|ugly)/.test(q))warn("Nach <b>feel / look / sound / smell / taste</b> kommt ein <b>Adjektiv</b>, kein -ly: <i>I feel <b>sad</b>.</i> Gefunden: „"+q.trim()+"“")});
  if(/(^|[\s(])i(?=[\s',.!?]|$)/.test(raw))warn("<b>I</b> (ich) schreibt man im Englischen <b>immer groß</b>.");
  if(/´/.test(raw))warn("Für Kurzformen nimmst du den Apostroph <b>'</b> (nicht ´): <i>I'm, can't</i>");
  var w=low.match(/[a-z']+/g)||[];uniq(w).forEach(function(x){if(SPELL[x])warn("Rechtschreibung: <s>"+x+"</s> → <b>"+SPELL[x]+"</b>")});
  function warn(h){warn.list=warn.list||[];if(warn.list.indexOf(h)<0)warn.list.push(h)}
  var W=warn.list||[];warn.list=[];
  var okN=res.filter(function(r){return r.indexOf('class="y"')>0}).length;
  $("diary-res").innerHTML='<div class="box"><h3>'+okN+" von "+res.length+' Bausteinen gefunden</h3><ul class="chk">'+res.join("")+"</ul>"+
    (W.length?'<h3>⚠️ Schau hier nochmal hin</h3><ul>'+W.map(function(h){return"<li>"+h+"</li>"}).join("")+"</ul>":"")+
    '<p class="meta">Der Computer sucht nur nach Bausteinen und typischen Fehlern. Ob dein Text gut und richtig ist, prüfst du selbst: Lies ihn Wort für Wort und hake unten die Liste ab.</p></div>';
};
})();
