{
const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
/* Tippen sicher auf alten iPads (wie in Chemie/Biologie): Klick ODER Finger loslassen, nie doppelt */
let lastTap=0;
function onTap(el,fn){if(!el)return;let t=null;const run=e=>{const n=Date.now();if(n-lastTap<450)return;lastTap=n;fn(e)};
  el.addEventListener('click',e=>{clearTimeout(t);run(e)});
  el.addEventListener('pointerup',e=>{if(e.pointerType==='mouse')return;clearTimeout(t);t=setTimeout(()=>run(e),280)})}
const SPK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9z" fill="currentColor"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg>';
const sayBtn=t=>`<button class="say" data-say="${esc(t)}" aria-label="Vorlesen">${SPK}</button>`;
/* gute US-Stimme wählen; macOS listet auch Spaß-Stimmen (Albert, Bad News, Zarvox …), die klingen kaputt */
const BADV=/\b(Albert|Bad News|Bahh|Bells|Boing|Bubbles|Cellos|Good News|Jester|Organ|Superstar|Trinoids|Whisper|Wobble|Zarvox|Junior|Ralph|Kathy|Fred|Hysterical|Deranged|Eddy|Flo|Grandma|Grandpa|Reed|Rocko|Sandy|Shelley)\b/i;
const VNAME={US:'USA',GB:'Großbritannien',AU:'Australien',IE:'Irland',IN:'Indien',ZA:'Südafrika',NZ:'Neuseeland',CA:'Kanada'};
const vscore=v=>(/^en[-_]US/i.test(v.lang)?8:0)+(/Premium|Enhanced|Erweitert/i.test(v.name)?4:0)+(/Samantha|Ava|Allison|Susan|Zoe|Evan|Nathan|Tom|Alex|Siri/i.test(v.name)?2:0)+(/Google|Microsoft/i.test(v.name)?1:0);
let VOICES=[];
function loadVoices(){
  try{VOICES=speechSynthesis.getVoices().filter(v=>/^en[-_]/i.test(v.lang)&&!BADV.test(v.name)).sort((a,b)=>vscore(b)-vscore(a)||a.name.localeCompare(b.name))}catch(e){VOICES=[]}
  const sel=document.getElementById('voice');if(!sel)return;
  let saved='';try{saved=localStorage.getItem('englischStimme')||''}catch(e){}
  const cur=sel.value||saved;
  sel.innerHTML=VOICES.length?VOICES.map(v=>{const r=(v.lang.split(/[-_]/)[1]||'').toUpperCase();return `<option value="${esc(v.voiceURI)}">${esc(v.name.replace(/\s*\(.*\)\s*$/,''))} – ${esc(VNAME[r]||v.lang)}</option>`}).join(''):'<option value="">Standard</option>';
  if(cur&&VOICES.some(v=>v.voiceURI===cur))sel.value=cur;
}
function pickVoice(){if(!VOICES.length)loadVoices();const sel=document.getElementById('voice');return VOICES.find(v=>sel&&v.voiceURI===sel.value)||VOICES[0]||null}
function say(t){try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);const vo=pickVoice();if(vo){u.voice=vo;u.lang=vo.lang}else u.lang='en-US';u.rate=.9;speechSynthesis.speak(u)}catch(e){}}
try{speechSynthesis.addEventListener('voiceschanged',loadVoices)}catch(e){}
if(document.getElementById('voice'))document.getElementById('voice').addEventListener('change',e=>{try{localStorage.setItem('englischStimme',e.target.value)}catch(_){}say("Hello! Let's learn English together.")});
const gear=document.getElementById('gear');onTap(gear,()=>{const p=document.getElementById('vset'),open=p.hidden;p.hidden=!open;gear.setAttribute('aria-expanded',open)});
loadVoices();

/* ---------- Vokabeln: S. 228 ab „to join“, S. 229 nur fett gedruckte ---------- */
const V=[
{en:"to join",de:"verbinden, sich anschließen",ex:"Jane joined the girls' basketball team.",acc:["join"],gap:["Jane ___ the girls' basketball team.",["joined"],"sich anschließen – Vergangenheit"]},
{en:"to teach, taught, taught",de:"unterrichten, beibringen",ex:"My dad taught me to play the piano.",acc:["teach","teach taught taught"],gap:["My dad ___ me to play the piano.",["taught"],"beibringen – Vergangenheit"],say:"to teach, taught, taught"},
{en:"to enjoy yourself",de:"sich amüsieren",ex:"Did you enjoy yourself on your holiday?",acc:["enjoy yourself"],gap:["Did you ___ on your holiday?",["enjoy yourself"],"sich amüsieren (2 Wörter)"]},
{en:"entry",de:"Eintrag, Eintritt",ex:"Entry to the castle costs £5.",acc:["entry"],gap:["___ to the castle costs £5.",["entry"],"Eintritt"]},
{en:"village",de:"Dorf",ex:"I live in a small village in the countryside.",acc:["village"],gap:["I live in a small ___ in the countryside.",["village"],"Dorf"]},
{en:"not … either",de:"auch nicht",ex:"Where is my book? It's not on my desk, and it's not in my bag either.",acc:["not either"],gap:["It's not on my desk, and it's not in my bag ___.",["either"],"auch nicht"],say:"not either"},
{en:"boarding school",de:"Internat",ex:"Meg goes to boarding school and comes home at the weekend.",acc:["boarding school"],gap:["Meg goes to ___ and comes home at the weekend.",["boarding school"],"Internat (2 Wörter)"]},
{en:"anything",de:"(irgend)etwas, (irgend)was",ex:"Is there anything I can do to help?",acc:["anything"],gap:["Is there ___ I can do to help?",["anything"],"irgendetwas"]},
{en:"to make friends (with sb)",de:"(mit jdm) Freundschaft schließen",ex:"You will make lots of friends at your new school.",acc:["make friends","make friends with sb","make friends with somebody","make friends with someone"],gap:["You will ___ lots of friends at your new school.",["make"],"Freundschaft schließen"],say:"to make friends"},
{en:"next door",de:"nebenan, benachbart",ex:"I really like my neighbour. He lives right next door.",acc:["next door"],gap:["I really like my neighbour. He lives right ___.",["next door"],"nebenan (2 Wörter)"]},
{en:"to switch",de:"wechseln",ex:"When we speak German in English lessons, the teacher tells us to switch to English.",acc:["switch"],gap:["The teacher tells us to ___ to English.",["switch"],"wechseln"]},
{en:"to be into sb/sth",de:"an jdm/etw interessiert sein",ex:"I don't like reading but I'm really into dancing.",acc:["be into","be into sb sth","be into sb","be into sth","be into somebody something","be into something","be into somebody"],gap:["I don't like reading but I'm really ___ dancing.",["into"],"interessiert an"],say:"to be into something"},
{en:"to be mad about sb/sth",de:"nach jdm/etw verrückt sein",ex:"I love football. I'm mad about it.",acc:["be mad about","be mad about sb sth","be mad about sb","be mad about sth","be mad about somebody something","be mad about something","be mad about somebody"],gap:["I love football. I'm ___ it.",["mad about"],"verrückt nach (2 Wörter)"],say:"to be mad about something"},
{en:"to go to sleep",de:"(ein)schlafen",ex:"I go to sleep at around 9 pm when I have school in the morning.",acc:["go to sleep"],gap:["I ___ at around 9 pm when I have school in the morning.",["go to sleep"],"einschlafen (3 Wörter)"]},
{en:"evidence (no pl)",de:"Beweis(e)",ex:"Give evidence from the text.",acc:["evidence","evidence no pl"],gap:["Give ___ from the text.",["evidence"],"Beweise, Belege"],note:"Kein Plural: nie „evidences“.",say:"evidence"},
{en:"to continue",de:"weitermachen, fortfahren",ex:"After dinner, they continued to watch TV.",acc:["continue"],gap:["After dinner, they ___ to watch TV.",["continued"],"weitermachen – Vergangenheit"]},
{en:"kilometre",de:"Kilometer",ex:"My house is 14 kilometres from my school.",acc:["kilometre"],us:["kilometer"],gap:["My house is 14 ___ from my school.",["kilometres"],"Kilometer (Mehrzahl)"],usgap:["kilometers"]},
{en:"neighbourhood",de:"Nachbarschaft, (Wohn)viertel, Gegend",ex:"I think that girl lives in my neighbourhood. I see her almost every day.",acc:["neighbourhood"],us:["neighborhood"],gap:["I think that girl lives in my ___.",["neighbourhood"],"Nachbarschaft"],usgap:["neighborhood"]},
{en:"himself",de:"sich, (sich) selbst",ex:"The last time I met Sam he only talked about himself.",acc:["himself"],gap:["The last time I met Sam he only talked about ___.",["himself"],"sich selbst"]},
{en:"thrilled",de:"außer sich vor Freude",ex:"I'm so thrilled that Zoe is going to visit me!",acc:["thrilled"],gap:["I'm so ___ that Zoe is going to visit me!",["thrilled"],"außer sich vor Freude"]},
{en:"generous",de:"großzügig, freigebig",ex:"Gwynn offered to pay for Caroline's train ticket. That is very generous.",acc:["generous"],gap:["Gwynn offered to pay for Caroline's train ticket. That is very ___.",["generous"],"großzügig"]},
{en:"to give sb a hug",de:"jdn umarmen",ex:"Rani was so happy after the match that he gave me a hug.",acc:["give sb a hug","give somebody a hug","give someone a hug"],gap:["Rani was so happy after the match that he ___ me a hug.",["gave"],"umarmen – Vergangenheit von give"],note:"give – gave – given",say:"to give somebody a hug"},
{en:"awkward",de:"schwierig, unangenehm, peinlich",ex:"Nobody said a word. That was awkward.",acc:["awkward"],gap:["Nobody said a word. That was ___.",["awkward"],"peinlich"]},
{en:"interview",de:"Interview, hier: Vorstellungsgespräch",ex:"He was very nervous during his interview.",acc:["interview"],gap:["He was very nervous during his ___.",["interview"],"Vorstellungsgespräch"]},
{en:"somebody can't wait (to do sth)",de:"jemand kann es kaum erwarten(, etw. zu tun)",ex:"I can't wait to go swimming! I'm really excited!",acc:["can't wait","cannot wait","can not wait","i can't wait","i cannot wait"],gap:["I ___ to go swimming! I'm really excited!",["can't wait","cannot wait","can not wait"],"kann es kaum erwarten (2 Wörter)"],say:"somebody can't wait to do something"},
{en:"thought",de:"Gedanke",ex:"When you write a diary entry, you write about your thoughts and feelings.",acc:["thought"],gap:["When you write a diary entry, you write about your ___ and feelings.",["thoughts"],"Gedanken (Mehrzahl)"]},
{en:"informal",de:"informell, locker, zwanglos",ex:"informal ↔ formal",acc:["informal"],gap:["“Hi!” is ___. “Good morning, Mr Jones.” is formal.",["informal"],"locker, zwanglos"]},
{en:"personal",de:"persönlich, privat",ex:"I don't want to talk about it. It's personal.",acc:["personal"],gap:["I don't want to talk about it. It's ___.",["personal"],"privat"]},
{en:"yourself (pl yourselves)",de:"dich, dir, (du/Sie) selbst",ex:"Did you make the dress yourself?",acc:["yourself","yourselves","yourself yourselves","yourself pl yourselves"],gap:["Did you make the dress ___?",["yourself"],"selbst"],say:"yourself, yourselves"},
{en:"incomplete",de:"unvollständig, unfertig",ex:"incomplete = something is missing",acc:["incomplete"],gap:["Something is missing. Your list is ___.",["incomplete"],"unvollständig"]},
{en:"exclamation",de:"Ausruf",ex:"“No way!” is an exclamation.",acc:["exclamation"],gap:["“No way!” is an ___.",["exclamation"],"Ausruf"]},
{en:"typical (of)",de:"typisch (für)",ex:"This is so typical of Tom! He is always late!",acc:["typical","typical of"],gap:["This is so ___ of Tom! He is always late!",["typical"],"typisch"],say:"typical of"},
{en:"to structure",de:"strukturieren",ex:"Please structure your presentation with an introduction, a main part and a conclusion.",acc:["structure"],gap:["Please ___ your presentation with an introduction, a main part and a conclusion.",["structure"],"strukturieren"]}
];
const sayOf=v=>v.say||v.en;

/* ---------- Antworten prüfen ---------- */
const norm=s=>String(s).toLowerCase().replace(/[’‘`´]/g,"'").replace(/[.…,!?;:()"“”„\/]/g,' ').replace(/\s+/g,' ').trim();
function forms(s){const n=norm(s).replace(/^to /,'');const a=n.replace(/^(somebody|someone|sb) /,'');const out=new Set([n,a]);[n,a].forEach(x=>out.add(x.replace(/ to do (sth|something)$/,'')));return [...out]}
function lev(a,b){const d=[];for(let i=0;i<=a.length;i++){d[i]=[i];for(let j=1;j<=b.length;j++)d[i][j]=i?Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]===b[j-1]?0:1)):j}return d[a.length][b.length]}
function judge(fs,acc,us,show){
  acc=acc.map(norm);
  if(fs.some(f=>acc.includes(f)))return{ok:true};
  if(us&&fs.some(f=>us.includes(f)))return{ok:false,msg:`Das ist die amerikanische Schreibweise. In deinem Buch (britisch): <b>${esc(show)}</b>`};
  if(fs.some(f=>acc.some(a=>a.length>3&&lev(f,a)===1)))return{ok:false,msg:'Fast! Nur ein Buchstabe ist falsch – achte genau auf die Schreibweise.'};
  return{ok:false};
}
const checkVocab=(v,s)=>judge(forms(s),v.acc,v.us,v.acc[0]);
const checkGapWord=(v,s)=>judge([norm(s)],v.gap[1],v.usgap,v.gap[1][0]);
const stripPron=s=>norm(s).replace(/^(i|you|he|she|it|we|they)(?=['\s])/,'').trim();

/* ---------- Grammatik ---------- */
const W1=["will stay","'ll stay"];
const G1=[
["If it [rain] this afternoon, we [stay] at home.",["rains"],W1],
["If you [not like] sports, you can join the band or the choir.",["don't like","do not like"]],
["If Tom [be] late again, the teacher [be] angry.",["is"],["will be","'ll be"]],
["If we [hurry], we [catch] the bus.",["hurry"],["will catch","'ll catch"]],
["If Meg [join] the choir, she [make] lots of friends.",["joins"],["will make","'ll make"]],
["If you [go] to sleep late, you [be] tired tomorrow.",["go"],["will be","'ll be"]],
["If he [not do] his homework, the teacher [not be] happy.",["doesn't do","does not do"],["won't be","will not be"]],
["If students [have] problems with a subject, teachers [help] them.",["have"],["will help","'ll help"]]
];
const WASNT=["wasn't","weren't","was not","were not"];
const G2=[
["If it [rain] this afternoon, we [stay] at home.",["rained"],["would stay","'d stay"]],
["If Gillian [have] friends, she [feel] happier.",["had"],["would feel","'d feel"]],
["If I [live] in Wales, I [go] to boarding school.",["lived"],["would go","'d go"]],
["If I [know] the answer, I [tell] you.",["knew"],["would tell","'d tell"]],
["If my neighbour [be] more generous, he [give] us some apples.",["was","were"],["would give","'d give"]],
["If she [not be] so shy, she [make] friends more easily.",WASNT,["would make","'d make"]],
["If we [have] a 3-D printer, we [could + make] small things out of plastic.",["had"],["could make"]],
["If I [win] a lot of money, I [buy] a horse.",["won"],["would buy","'d buy"]],
["If Gillian [not be] the “new girl” at school, she [feel] happier.",WASNT,["would feel","'d feel"]]
];
const TY=[
["If I see Sam tomorrow, I'll tell him.",1],["If I had a dog, I would walk it every day.",2],
["If you join the team, you can play on Saturdays.",1],["If she lived next door, we could meet every day.",2],
["If it's sunny, we'll go to the beach.",1],["If I was a teacher, I wouldn't give any homework.",2],
["If they won the match, they would be thrilled.",2],["If we don't hurry, we'll miss the bus.",1],
["We would go to Wales if we had more time.",2],["You must wear a helmet if you ride your bike.",1]
];
const WHY1='Typ 1: if-Satz im simple present, Hauptsatz mit will / can / must + Grundform. Das kann gut passieren.';
const WHY2='Typ 2: if-Satz im simple past, Hauptsatz mit would / could + Grundform. Das ist unwahrscheinlich oder ausgedacht.';
const RS=[
{o:["If it will rain, we stay at home.","If it rains, we will stay at home.","If it rains, we would stay at home."],c:1,w:"Typ 1: if-Satz simple present (rains), Hauptsatz will + Grundform. Im if-Satz steht nie will."},
{o:["If you don't likes sports, you can join the choir.","If you doesn't like sports, you can join the choir.","If you don't like sports, you can join the choir."],c:2,w:"Nach don't / doesn't kommt immer die Grundform: don't like (ohne -s). Und bei you heißt es don't, nicht doesn't."},
{o:["If I would have more time, I would read more.","If I had more time, I would read more.","If I have more time, I would read more."],c:1,w:"Typ 2: if-Satz simple past (had), Hauptsatz would + Grundform. Im if-Satz steht nie would."},
{o:["If she studies, she will pass the test.","If she studied, she will pass the test.","If she study, she will pass the test."],c:0,w:"Typ 1: she → studies (mit -s), dazu will pass. Typ 1 und Typ 2 nicht mischen!"},
{o:["If he lives in London, he could visit the museums.","If he lived in London, he could visit the museums.","If he lived in London, he can visit the museums."],c:1,w:"Typ 2: lived (simple past) + could + Grundform. Nicht mischen!"},
{o:["We will stay at home, if it rains.","We will stay at home if it rains.","We will stay at home if it will rain."],c:1,w:"Steht der if-Satz hinten, setzt man kein Komma. Und im if-Satz steht kein will."},
{o:["If Tom is late, the teacher will be angry.","If Tom will be late, the teacher is angry.","If Tom is late the teacher, will be angry."],c:0,w:"if-Satz vorne: simple present (is), dann Komma, dann will be."},
{o:["If I were you, I would ask the teacher.","If I am you, I would ask the teacher.","If I would be you, I would ask the teacher."],c:0,w:"Typ 2 mit be: If I were you … ist eine feste Wendung, wenn man einen Rat gibt. If I was … ist auch richtig."}
];
const RQ=[
{q:"Was steht beim Typ 1 im if-Satz?",o:["simple present","will + Grundform","simple past"],c:0},
{q:"Was steht beim Typ 1 im Hauptsatz?",o:["would + Grundform","will / can / must + Grundform","simple past"],c:1},
{q:"Was steht beim Typ 2 im if-Satz?",o:["simple present","would + Grundform","simple past"],c:2},
{q:"Was steht beim Typ 2 im Hauptsatz?",o:["would / could + Grundform","will + Grundform","simple present"],c:0},
{q:"Wann benutzt man Typ 2?",o:["Wenn die Bedingung wahrscheinlich erfüllt wird","Wenn die Bedingung unwahrscheinlich oder nur ausgedacht ist","Wenn etwas in der Vergangenheit passiert ist"],c:1,w:"Typ 2 sieht aus wie Vergangenheit (simple past), meint aber jetzt oder später – nur eben unwahrscheinlich oder ausgedacht."},
{q:"Wann setzt man ein Komma?",o:["Immer","Wenn der if-Satz vorne steht","Wenn der if-Satz hinten steht"],c:1},
{q:"Welche Wörter dürfen im if-Satz NICHT stehen?",o:["will und would","had und was","don't und doesn't"],c:0},
{q:"Was ist das simple past von „have“?",o:["haved","had","has"],c:1}
];

/* ---------- Aufgaben bauen ---------- */
const vCard=(v,de)=>({k:'card',front:de?v.de:v.en,back:de?v.en:v.de,ex:v.ex,say:sayOf(v),sol:v.en+' = '+v.de});
function vMC(v){const rev=Math.random()<.5;const opts=shuffle([v,...shuffle(V.filter(x=>x!==v)).slice(0,3)]);
  return{k:'mc',prompt:rev?v.de:v.en,sayP:rev?null:sayOf(v),sub:rev?'Wie heißt das auf Englisch?':'Was bedeutet das?',opts:opts.map(o=>rev?o.en:o.de),c:opts.indexOf(v),why:`<b>${esc(v.en)}</b> = ${esc(v.de)}`,say:sayOf(v),sol:v.en+' = '+v.de}}
const vSol=v=>`<b>${esc(v.en)}</b> = ${esc(v.de)}<br><span class="ex">${esc(v.ex)}</span>${v.note?'<br>'+esc(v.note):''}`;
const vWrite=v=>({k:'type',prompt:v.de,sub:'Schreib das englische Wort.',check:s=>checkVocab(v,s),solHtml:vSol(v),say:sayOf(v),sol:v.de+' = '+v.en});
const vGap=v=>({k:'type',sent:v.gap[0],sub:'Tipp: '+v.gap[2],check:s=>checkGapWord(v,s),solHtml:`<span class="ex">${esc(v.gap[0].replace('___',v.gap[1][0]))}</span><br>${esc(v.en)} = ${esc(v.de)}`,say:v.gap[0].replace('___',v.gap[1][0]),sol:v.gap[0].replace('___',v.gap[1][0])});
function gItem(t,typ){const parts=t[0].split(/\[([^\]]+)\]/);const gaps=t.slice(1);let sol='';parts.forEach((p,i)=>{sol+=i%2?gaps[(i-1)/2][0]:p});return{k:'gaps',parts,gaps,typ,sol,why:typ===1?WHY1:WHY2}}
const tyItem=t=>({k:'mc',prompt:t[0],sent:true,sayP:t[0],sub:'Ist das Typ 1 oder Typ 2?',opts:['Typ 1','Typ 2'],c:t[1]-1,why:t[1]===1?WHY1:WHY2,sol:t[0]+' → Typ '+t[1]});
const rsItem=r=>{const idx=shuffle([0,1,2]);return{k:'mc',sub:'Welcher Satz ist richtig?',opts:idx.map(i=>r.o[i]),c:idx.indexOf(r.c),why:esc(r.w),sol:r.o[r.c]}};
const rqItem=r=>({k:'mc',prompt:r.q,sub:'Regeln',opts:r.o,c:r.c,why:r.w?esc(r.w):'',sol:r.q+' → '+r.o[r.c]});

const MAKE={
 vCards:()=>shuffle(V).map(v=>vCard(v,false)),
 vCardsDe:()=>shuffle(V).map(v=>vCard(v,true)),
 vQuiz:()=>shuffle(V).map(vMC),
 vWrite:()=>shuffle(V).map(vWrite),
 vGap:()=>shuffle(V).map(vGap),
 gRules:()=>shuffle(RQ).map(rqItem),
 gType:()=>shuffle(TY).map(tyItem),
 g1:()=>shuffle(G1).map(t=>gItem(t,1)),
 g2:()=>shuffle(G2).map(t=>gItem(t,2)),
 gMix:()=>shuffle([...G1.map(t=>gItem(t,1)),...G2.map(t=>gItem(t,2))]).slice(0,12),
 gRight:()=>shuffle(RS).map(rsItem),
 test:()=>{const vs=shuffle(V);return[...vs.slice(0,8).map(vWrite),...vs.slice(8,12).map(vGap),...shuffle(G1).slice(0,3).map(t=>gItem(t,1)),...shuffle(G2).slice(0,3).map(t=>gItem(t,2)),...shuffle(RS).slice(0,2).map(rsItem)]}
};
const TITLE={vCards:'Karteikarten',vCardsDe:'Karteikarten umgedreht',vQuiz:'Vokabel-Quiz',vWrite:'Schreiben',vGap:'Lückensätze',gRules:'Regeln-Quiz',gType:'Typ 1 oder Typ 2?',g1:'Verben einsetzen: Typ 1',g2:'Verben einsetzen: Typ 2',gMix:'Verben einsetzen: gemischt',gRight:'Welcher Satz ist richtig?',test:'Probetest'};

/* ---------- Übungsrunde ---------- */
let R=null;
const box=$('#round');
function start(key,items){
  const its=items||MAKE[key]();
  R={key,items:its.map(x=>({...x})),i:0,total:its.length,right:0,wrong:[],requeue:key!=='test'};
  show('round');draw();
}
function draw(){
  const it=R.items[R.i];if(!it)return end();
  box.innerHTML=`<div class="rtop"><button class="ghost" id="quit">← Aufhören</button><span class="t">${esc(TITLE[R.key])}</span><span class="cnt">${R.i+1} / ${R.items.length}</span></div>
  <div class="bar"><i style="width:${R.i/R.items.length*100}%"></i></div>
  ${it._again?'<p class="sub"><b>Nochmal:</b> das war vorhin falsch.</p>':''}
  <div id="q"></div><div id="fb" class="fb"></div><div class="row" id="act"></div>`;
  onTap($('#quit'),()=>route());
  K[it.k](it);
  window.scrollTo(0,box.offsetTop-10);
}
function record(it,ok){
  if(it.done)return;it.done=1;
  if(!it._again){if(ok)R.right++;else R.wrong.push(it)}
  if(!ok&&R.requeue&&!it._again)R.items.push({...it,_again:1,done:0});
}
function feedback(it,ok,html){
  record(it,ok);
  const fb=$('#fb');fb.className='fb '+(ok?'ok':'no');
  fb.innerHTML=`<span class="big">${ok?'Richtig!':'Leider falsch.'}</span>${html||''}`;
  $('#act').innerHTML='<button class="main" id="next">Weiter →</button>';
  const n=$('#next');onTap(n,()=>{R.i++;draw()});n.focus();
}
const K={
 card(it){
  $('#q').innerHTML=`<p class="sub">Denk an die Bedeutung, dann tippe auf die Karte oder auf „Umdrehen“.</p><button class="flip" id="fl" type="button">${esc(it.front)}</button><div class="row">${sayBtn(it.say)}<span class="sub" style="align-self:center">Vorlesen</span></div>`;
  $('#act').innerHTML='<button class="main" id="turn" type="button">Umdrehen</button>';
  let turned=false;
  const flip=()=>{if(turned)return;turned=true;
   $('#fl').innerHTML=`${esc(it.back)}<small>${esc(it.ex)}</small>`;
   $('#act').innerHTML='<button class="main" id="y" type="button">Wusste ich</button><button class="sec" id="n" type="button">Noch nicht</button>';
   onTap($('#y'),()=>{record(it,true);R.i++;draw()});
   onTap($('#n'),()=>{record(it,false);R.i++;draw()});
  };
  onTap($('#fl'),flip);onTap($('#turn'),flip);
 },
 mc(it){
  const p=it.prompt?`<p class="prompt${it.sent?' sent':''}">${esc(it.prompt)}${it.sayP?' '+sayBtn(it.sayP):''}</p>`:'';
  $('#q').innerHTML=`<p class="sub">${esc(it.sub)}</p>${p}<div class="opts">${it.opts.map((o,i)=>`<button class="opt" data-i="${i}">${esc(o)}</button>`).join('')}</div>`;
  box.querySelectorAll('.opt').forEach(b=>onTap(b,()=>{if(b.disabled)return;
   const i=+b.dataset.i,ok=i===it.c;
   box.querySelectorAll('.opt').forEach(x=>{x.disabled=true;if(+x.dataset.i===it.c)x.classList.add('ok')});
   if(!ok)b.classList.add('no');
   feedback(it,ok,it.why?'<br>'+it.why:'');
   if(it.say)say(it.say);
  }));
 },
 type(it){
  const p=it.sent?`<p class="prompt sent">${esc(it.sent).replace('___','<span class="blank"></span>')}</p>`:`<p class="prompt">${esc(it.prompt)}</p>`;
  $('#q').innerHTML=`<p class="sub">${esc(it.sub)}</p>${p}<form id="f"><input type="text" id="in" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Antwort"><div class="row"><button class="main" type="button" id="chk">Prüfen</button></div></form>`;
  const inp=$('#in');inp.focus();
  const check=e=>{if(e&&e.preventDefault)e.preventDefault();if(!$('#chk'))return;
   if(!inp.value.trim()){inp.focus();return}
   const r=it.check(inp.value);inp.readOnly=true;inp.classList.add(r.ok?'ok':'no');
   $('#chk').closest('.row').remove();
   feedback(it,r.ok,(r.msg?'<br>'+r.msg:'')+'<br>'+it.solHtml+' '+sayBtn(it.say));
   if(r.ok)say(it.say);
  };
  $('#f').onsubmit=check;onTap($('#chk'),check);
 },
 gaps(it){
  let h='';it.parts.forEach((p,i)=>{if(i%2){const g=(i-1)/2;h+=`<input type="text" class="gap" data-g="${g}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Lücke ${g+1}: ${esc(p)}"> <span class="verb">(${esc(p)})</span> `}else h+=esc(p)});
  $('#q').innerHTML=`<span class="badge${it.typ===2?' t2':''}">Typ ${it.typ}: ${it.typ===1?'simple present + will':'simple past + would'}</span><p class="sub">Setz die Verben in der richtigen Form ein.</p><form id="f"><p class="prompt sent">${h}</p><div class="row"><button class="main" type="button" id="chk">Prüfen</button></div></form>`;
  const ins=[...box.querySelectorAll('input.gap')];ins[0].focus();
  const check=e=>{if(e&&e.preventDefault)e.preventDefault();if(!$('#chk'))return;
   if(ins.some(x=>!x.value.trim())){ins.find(x=>!x.value.trim()).focus();return}
   let ok=true,hint='';
   ins.forEach(x=>{const g=+x.dataset.g,acc=it.gaps[g].map(norm),v=stripPron(x.value),good=acc.includes(v);
    x.readOnly=true;x.classList.add(good?'ok':'no');if(!good)ok=false;
    if(!good&&g===0&&it.gaps.length>1&&/\b(will|would|'ll|'d|won't|wouldn't)\b/.test(' '+v))hint='<br><b>Achtung:</b> Im if-Satz steht nie will oder would!'});
   $('#chk').closest('.row').remove();
   feedback(it,ok,hint+`<br><span class="ex">${esc(it.sol)}</span> ${sayBtn(it.sol)}<br>${esc(it.why)}`);
  };
  $('#f').onsubmit=check;onTap($('#chk'),check);ins.forEach((x,i)=>x.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();if(i<ins.length-1&&!ins[i+1].value.trim())ins[i+1].focus();else check(e)}}));
 }
};
function end(){
  const pct=R.right/R.total;
  const msg=pct>=.9?'Super gemacht!':pct>=.7?'Gut gemacht!':'Weiter üben – du schaffst das!';
  box.innerHTML=`<div class="rtop"><span class="t">${esc(TITLE[R.key])}</span></div><div class="bar"><i style="width:100%"></i></div>
  <h2>${msg}</h2><p><span class="score">${R.right} / ${R.total}</span><br>beim ersten Versuch richtig</p>
  ${R.wrong.length?`<h3>Das solltest du nochmal üben:</h3><ul class="mist">${R.wrong.map(w=>`<li>${esc(w.sol)}</li>`).join('')}</ul>`:''}
  <div class="row">${R.wrong.length?'<button class="main red" id="mis">Nur die Fehler üben</button>':''}<button class="main" id="again">Neue Runde</button><button class="sec" id="back">Zurück</button></div>`;
  const wr=R.wrong.map(w=>{const c={...w};delete c.done;delete c._again;return c});
  onTap($('#mis'),()=>start(R.key,shuffle(wr)));
  onTap($('#again'),()=>start(R.key));
  onTap($('#back'),()=>route());
}

/* ---------- Seiten ---------- */
const VIEWS=['start','vokabeln','grammatik','probetest','round'];
function show(v){VIEWS.forEach(x=>{const el=$('#'+(x==='round'?'round':'v-'+x));if(el)el.classList.toggle('hide',x!==v)})}
const PAGE=document.body.dataset.page;
function route(){R=null;show(PAGE);window.scrollTo(0,0)}
if($('#vlist'))$('#vlist').innerHTML=V.map(v=>`<tr><td class="en">${esc(v.en)} ${sayBtn(sayOf(v))}</td><td>${esc(v.de)}</td></tr>`).join('');
function deleg(e){const el=e.target&&e.target.closest?e.target:null;if(!el)return;
  const s=el.closest('[data-say]'),r=el.closest('[data-run]');if(!s&&!r)return;
  const n=Date.now();if(n-lastTap<450)return;lastTap=n;
  if(s){say(s.dataset.say);return}
  start(r.dataset.run)}
let dt=null;
document.addEventListener('click',e=>{clearTimeout(dt);deleg(e)});
document.addEventListener('pointerup',e=>{if(e.pointerType==='mouse')return;clearTimeout(dt);dt=setTimeout(()=>deleg(e),280)});
route();
window.__T={V,G1,G2,TY,RS,RQ,checkVocab,checkGapWord,stripPron,norm,MAKE};
}
