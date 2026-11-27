(function(){
const D=__DATA__;
const page=document.body.dataset.page;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
function store(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(k));localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}}
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}

/* Haken: welche Schritte sind fertig */
const DONE=new Set(store("chem-themen")||[]);
const saveDone=()=>store("chem-themen",[...DONE]);
$$("[data-finish]").forEach(a=>a.addEventListener("click",()=>{DONE.add(a.dataset.finish);saveDone()}));
function paintDone(){
  const steps=$$("a.step[data-step]");
  let next=false;
  steps.forEach(s=>{const d=DONE.has(s.dataset.step);s.classList.toggle("done",d);s.classList.remove("next");if(!d&&!next){s.classList.add("next");next=true}});
  const left=D.steps.filter(id=>!DONE.has(id)).length;
  if($("#st-left"))$("#st-left").textContent=left?`Noch ${left} von ${D.steps.length} Schritten.`:"";
  if($("#st-all"))$("#st-all").hidden=left>0;
}
if(page==="start"){paintDone();$("#st-reset").onclick=()=>{DONE.clear();saveDone();paintDone()}}
const cur=$("nav [aria-current]");if(cur&&cur.scrollIntoView)try{cur.scrollIntoView({inline:"center",block:"nearest"})}catch(e){}

/* Pfeil-Bilder */
const E={ak:["Aktivierungs\u00adenergie","ak"],ed:["Enthal\u00adpie der Edukte","chem"],pr:["Enthal\u00adpie der Pro\u00addukte","chem"],th:["ther\u00admische Ener\u00adgie","th"],st:["Strah\u00adlungs\u00adener\u00adgie","st"],el:["elek\u00adtrische Ener\u00adgie","el"],be:["Bewe\u00adgungs\u00adener\u00adgie","be"],sc:["Schall\u00adener\u00adgie","sc"]};
const ORDER=["ed","pr","th","st","el","be","sc"];
function diag(pre,mid,post){const a=k=>`<div class="arrow e-${E[k][1]}">${E[k][0]}</div>`;
  return `<div class="diag"><div class="col">${pre.map(a).join("")}</div><div class="mid">${mid}</div><div class="col">${post.map(a).join("")}</div></div>`}
const SC=[
 {id:"feuer",name:"Lagerfeuer",text:"Holz brennt in einem Lagerfeuer. Es wurde mit einem Streichholz angezündet. Das Feuer leuchtet und gibt Wärme ab.",mid:"Chemische Reaktion (Ver\u00adbrennung)",pre:["ed","th"],post:["pr","th","st"],typ:"exo",why:"Zum Anzünden wird etwas Wärme zugeführt. Abgegeben werden viel Wärme und Licht. Deshalb ist die Verbrennung exotherm."},
 {id:"luminol",name:"Luminol",text:"Luminol reagiert und leuchtet blau. Die Temperatur ändert sich dabei nicht.",mid:"Chemische Reaktion",pre:["ed"],post:["pr","st"],typ:"exo",why:"Die Energie wird als Licht abgegeben, also exotherm. Weil es nicht wärmer wird, steht rechts keine thermische Energie."},
 {id:"ki",name:"Kaliumiodid lösen",text:"Kaliumiodid wird in Wasser gelöst. Die Lösung ist danach kälter als die Ausgangsstoffe.",mid:"Löse\u00advorgang",pre:["ed","th"],post:["pr"],typ:"endo",why:"Wärme wird aus der Umgebung aufgenommen, deshalb wird die Lösung kälter. Das ist endotherm."},
 {id:"knall",name:"Knalldose",text:"In der Knalldose wird ein Gasgemisch mit einem Zündfunken angezündet. Es gibt einen Lichtblitz und einen Knall, der Deckel fliegt weg, und die Dose wird wärmer.",mid:"Chemische Reaktion (Explosion)",pre:["ed","th"],post:["pr","th","st","be","sc"],typ:"exo",why:"Energie wird als Wärme, Licht, Bewegung des Deckels und Schall abgegeben. Das ist exotherm."},
 {id:"hand",name:"Handwärmer (Eisenpulver)",text:"In einem Einmal-Handwärmer ist Eisenpulver. Man muss nichts knicken oder drücken: Sobald man die Packung öffnet, kommt Luft an das Eisen, und es rostet. Der Handwärmer wird warm.",mid:"Chemische Reaktion (Rosten)",pre:["ed"],post:["pr","th"],typ:"exo",why:"Energie wird als Wärme abgegeben. Das ist exotherm."},
 {id:"led",name:"LED-Lampe",text:"Eine LED-Lampe ist eingeschaltet. Sie leuchtet und wird etwas warm.",mid:"Lampe (LED)",pre:["el"],post:["th","st"],typ:null,why:"Die LED ist ein Energiewandler. Es entsteht kein neuer Stoff, deshalb ist das keine chemische Reaktion."},
 {id:"kerze",name:"Kerze",text:"Eine Kerze wird mit einem Streichholz angezündet. Sie brennt ruhig, leuchtet und gibt Wärme ab.",mid:"Chemische Reaktion (Ver­brennung)",pre:["ed","th"],post:["pr","th","st"],typ:"exo",why:"Zum Anzünden braucht man etwas Wärme. Die Kerze gibt dann Wärme und Licht ab. Jede Verbrennung ist exotherm."},
 {id:"wunder",name:"Wunderkerze",text:"Eine Wunderkerze wird mit einem Feuerzeug angezündet. Sie sprüht helle Funken, wird heiß und knistert.",mid:"Chemische Reaktion (Ver­brennung)",pre:["ed","th"],post:["pr","th","st","sc"],typ:"exo",why:"Helle Funken sind Strahlungsenergie, heiß ist thermische Energie, Knistern ist Schallenergie. Die Energie wird abgegeben, also exotherm."},
 {id:"knick",name:"Knicklicht",text:"Ein Knicklicht wird geknickt. Im Inneren reagieren zwei Flüssigkeiten miteinander. Das Knicklicht leuchtet, wird aber nicht warm.",mid:"Chemische Reaktion",pre:["ed"],post:["pr","st"],typ:"exo",why:"Das ist wie beim Luminol: Die Energie wird nur als Licht abgegeben. Auch das ist exotherm."},
 {id:"kuehl",name:"Kühlpack",text:"In einem Kühlpack löst sich beim Draufdrücken ein Salz in Wasser. Das Kühlpack wird kalt.",mid:"Löse­vorgang",pre:["ed","th"],post:["pr"],typ:"endo",why:"Das ist wie beim Kaliumiodid: Wärme wird aus der Umgebung aufgenommen. Deshalb wird es kalt. Das ist endotherm."},
 {id:"zucker",name:"Zucker erhitzen",text:"Station 1: Zucker wird im Reagenzglas erhitzt und wird zu Karamell. Dafür muss man die ganze Zeit Wärme zuführen (konstante Energiezufuhr).",mid:"Chemische Reaktion (Karamel­lisieren)",pre:["ed","th"],post:["pr"],typ:"endo",why:"Es muss ständig Wärme zugeführt werden. Die Energie wird also aufgenommen. Das ist endotherm."},
 {id:"batt",name:"Batterie",text:"In einer Batterie läuft eine chemische Reaktion ab. Die Batterie liefert Strom für eine Taschenlampe. Sie wird dabei nicht warm.",mid:"Chemische Reaktion (in der Batterie)",pre:["ed"],post:["pr","el"],typ:"exo",why:"Die Energie wird als elektrische Energie abgegeben. Abgegebene Energie heißt exotherm."},
 {id:"foehn",name:"Föhn",text:"Ein Föhn ist eingeschaltet. Er bläst warme Luft heraus und ist dabei laut.",mid:"Föhn",pre:["el"],post:["th","be","sc"],typ:null,why:"Der Föhn ist ein Energiewandler wie die LED: Aus elektrischer Energie werden Wärme, Bewegung der Luft und Schall. Es entsteht kein neuer Stoff, deshalb ist das keine chemische Reaktion."},
 {id:"dynamo",name:"Fahrrad-Dynamo",text:"Beim Fahrradfahren dreht das Rad den Dynamo. Der Dynamo liefert Strom für die Lampe und wird dabei etwas warm.",mid:"Dynamo",pre:["be"],post:["el","th"],typ:null,why:"Der Dynamo wandelt Bewegungsenergie in elektrische Energie um, so wie der Generator im Kraftwerk. Es entsteht kein neuer Stoff, deshalb ist das keine chemische Reaktion."}
];
const DG=Object.fromEntries(SC.map(s=>[s.id,[s.pre,s.mid,s.post]]));
DG.wunder=[["ed","th"],"Chemische Reaktion (Ver\u00adbrennung)",["pr","th","st","sc"]];
DG.holzak=[["ak","ed"],"Chemische Reaktion (Ver\u00adbrennung)",["ak","st","th","pr"]];
DG.kuehl=[["ed","th"],"Löse\u00advorgang",["pr"]];
$$("[data-diag]").forEach(el=>{const d=DG[el.dataset.diag];if(d)el.innerHTML=diag(...d)});

/* Karten */
function mountCards(el,cards){
  let q=[],back=false,done=0;
  el.innerHTML='<p class="meta" data-m></p><div class="box card" role="button" tabindex="0" aria-live="polite"></div><div class="row" data-b><button class="btn ghost" data-again>Nochmal üben</button><button class="btn" data-ok>Gewusst</button></div><p><button class="btn ghost small" data-reset>Karten neu mischen</button></p>';
  const c=el.querySelector(".card"),m=el.querySelector("[data-m]"),b=el.querySelector("[data-b]");
  function render(){
    if(!q.length){c.className="box card";c.innerHTML="<div><b>Alle Karten gewusst! 🎉</b><br>Weiter geht es unten mit dem nächsten Teil.</div>";m.textContent="";b.style.display="none";return}
    b.style.display=back?"flex":"none";
    const [f,a]=cards[q[0]];
    c.className="box card"+(back?" back":"");
    c.innerHTML=back?`<div class="side">Antwort</div><div>${a}</div>`:`<div class="side">Antippen zum Umdrehen</div><div><b>${f}</b></div>`;
    m.textContent=`Noch ${q.length} ${q.length===1?"Karte":"Karten"} · ${done} gewusst`;
  }
  const start=()=>{q=shuffle(cards.map((_,i)=>i));done=0;back=false;render()};
  const flip=()=>{if(q.length){back=!back;render()}};
  c.addEventListener("click",flip);
  c.addEventListener("keydown",e=>{if(e.key===" "||e.key==="Enter"){e.preventDefault();flip()}});
  el.querySelector("[data-ok]").onclick=()=>{q.shift();done++;back=false;render()};
  el.querySelector("[data-again]").onclick=()=>{q.push(q.shift());back=false;render()};
  el.querySelector("[data-reset]").onclick=start;
  start();
}

/* Quiz */
function mountQuiz(el,QZ,key){
  let qs=[],qi=0,score=0,wrong=[];
  const start=list=>{qs=shuffle(list||QZ.map((_,i)=>i));qi=0;score=0;wrong=[];render()};
  function render(){
    if(qi>=qs.length){
      const full=qs.length===QZ.length;let best=store(key)||0;if(full){best=Math.max(best,score);store(key,best)}
      const msg=score===qs.length?"Alles richtig! 🎉":wrong.length<=1?"Fast alles richtig!":"Übe die falschen Fragen nochmal.";
      el.innerHTML=`<div class="box"><h3>${score} von ${qs.length} richtig</h3><p>${msg}</p>${full?`<p class="meta">Dein bestes Ergebnis: ${best} von ${QZ.length}</p>`:""}<div class="row">${wrong.length?'<button class="btn" data-retry>Falsche nochmal</button>':""}<button class="btn ghost" data-new>Quiz von vorn</button></div></div>`;
      const r=el.querySelector("[data-retry]");if(r)r.onclick=()=>start(wrong.slice());
      el.querySelector("[data-new]").onclick=()=>start();return;
    }
    const [q,opts,ex]=QZ[qs[qi]];const order=shuffle(opts.map((_,i)=>i));
    el.innerHTML=`<p class="meta">Frage ${qi+1} von ${qs.length}</p><div class="bar"><i style="width:${qi/qs.length*100}%"></i></div><div class="box"><h3>${q}</h3>${order.map(i=>`<button class="opt" data-i="${i}">${opts[i]}</button>`).join("")}<div data-fb></div></div>`;
    el.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{
      const ok=b.dataset.i==="0";
      el.querySelectorAll(".opt").forEach(x=>{x.disabled=true;if(x.dataset.i==="0")x.classList.add("right")});
      if(ok)score++;else{b.classList.add("wrong");wrong.push(qs[qi])}
      el.querySelector("[data-fb]").innerHTML=`<div class="fb ${ok?"right":"wrong"}"><b>${ok?"Richtig.":"Nicht ganz."}</b> ${ex}</div><div class="row"><button class="btn" data-next>Weiter</button></div>`;
      el.querySelector("[data-next]").onclick=()=>{qi++;render()};
    });
  }
  start();
}

/* Pfeil-Bilder bauen: Pfeile mit dem Finger ins Bild ziehen */
function mountBau(){
  let cur=0,sel,picked=null,checked=false;const done=new Set(store("chem-bau")||[]);
  const reset=()=>{sel={pre:new Set(),post:new Set(),typ:null};picked=null;checked=false};reset();
  const A=$("#b-area");
  /* Tippen sicher erkennen: Nach einem Zieh-Vorgang verschluckt der Browser manchmal den nächsten Klick. */
  function onTap(el,fn){let t=null,last=0;const run=e=>{const n=Date.now();if(n-last<450)return;last=n;fn(e)};
    el.addEventListener("click",e=>{clearTimeout(t);run(e)});
    el.addEventListener("pointerup",e=>{if(e.pointerType==="mouse")return;clearTimeout(t);t=setTimeout(()=>run(e),280)})}
  function pick(){$("#b-pick").innerHTML=SC.map((s,i)=>`<button class="${i===cur?"cur":""} ${done.has(s.id)?"done":""}" data-i="${i}">${s.name}</button>`).join("");
    $$("#b-pick button").forEach(b=>onTap(b,()=>{cur=+b.dataset.i;reset();render()}))}
  const zones=()=>[...A.querySelectorAll(".zone")];
  function zoneAt(x,y){return zones().find(z=>{const r=z.getBoundingClientRect();return x>=r.left-14&&x<=r.right+14&&y>=r.top-14&&y<=r.bottom+14})}
  function unmark(){if(checked){checked=false;A.querySelector("[data-fb]").innerHTML=""}}
  function paintZones(){
    const s=SC[cur];
    zones().forEach(z=>{const side=z.dataset.zone,keys=ORDER.filter(k=>sel[side].has(k));
      z.querySelector(".slots").innerHTML=keys.length?keys.map(k=>{const st=checked?(s[side].includes(k)?" ok":" no"):"";
        return `<button class="arrow e-${E[k][1]} placed${st}" data-k="${k}" data-from="${side}" aria-label="${E[k][0].replace(/­/g,"")} entfernen">${E[k][0]}<i aria-hidden="true">${st===" ok"?"✓":st===" no"?"falsch ✕":"✕"}</i></button>`}).join(""):'<div class="empty">Pfeil hierhin ziehen</div>';
      z.classList.toggle("armed",!!picked)});
    A.querySelectorAll(".placed").forEach(bindDrag);
    A.querySelectorAll(".tray .arrow").forEach(t=>t.classList.toggle("picked",t.dataset.k===picked));
    const tip=A.querySelector("[data-tip]");if(tip)tip.textContent=picked?"Tippe jetzt auf „Vorher“ oder „Nachher“.":"";
  }
  function place(k,to,from){if(from&&from!==to)sel[from].delete(k);sel[to].add(k);picked=null;unmark();paintZones()}
  function bindDrag(el){
    el.addEventListener("pointerdown",e=>{
      if(e.button>0)return;
      const k=el.dataset.k,from=el.dataset.from||null,sx=e.clientX,sy=e.clientY;let moved=false,ghost=null;
      try{el.setPointerCapture(e.pointerId)}catch(_){}
      const over=z=>zones().forEach(x=>x.classList.toggle("over",x===z));
      const move=ev=>{
        if(!moved&&Math.hypot(ev.clientX-sx,ev.clientY-sy)<8)return;
        if(!moved){moved=true;ghost=el.cloneNode(true);ghost.classList.add("ghost");ghost.style.width=el.offsetWidth+"px";document.body.appendChild(ghost);el.classList.add("dragging")}
        ghost.style.left=ev.clientX+"px";ghost.style.top=ev.clientY+"px";over(zoneAt(ev.clientX,ev.clientY));ev.preventDefault()};
      const end=ev=>{
        el.removeEventListener("pointermove",move);el.removeEventListener("pointerup",end);el.removeEventListener("pointercancel",end);
        if(ghost)ghost.remove();el.classList.remove("dragging");over(null);
        if(ev.type==="pointercancel")return;
        if(!moved){if(from){sel[from].delete(k);unmark();paintZones()}else{picked=picked===k?null:k;paintZones()}return}
        const z=zoneAt(ev.clientX,ev.clientY);
        if(z)place(k,z.dataset.zone,from);else if(from){sel[from].delete(k);unmark();paintZones()}};
      el.addEventListener("pointermove",move);el.addEventListener("pointerup",end);el.addEventListener("pointercancel",end);
    });
    /* Tastatur: Enter/Leertaste */
    el.addEventListener("click",e=>{if(e.detail!==0)return;const k=el.dataset.k,from=el.dataset.from;
      if(from){sel[from].delete(k);unmark()}else picked=picked===k?null:k;paintZones()});
  }
  function render(){
    pick();const s=SC[cur];
    A.innerHTML=`<h3>${s.name}</h3><p>${s.text}</p>
<p class="hint">👆 <b>Zieh die Pfeile mit dem Finger ins Bild.</b> Links kommt hin, was vorher da ist. Rechts kommt hin, was nachher da ist. Falsch gesetzt? Tippe den Pfeil an, dann ist er wieder weg.</p>
<div class="diag build">
 <div class="zone" data-zone="pre" role="button" tabindex="0" aria-label="Feld Vorher"><div class="zl">Vorher</div><div class="col slots"></div></div>
 <div class="mid">${s.mid}</div>
 <div class="zone" data-zone="post" role="button" tabindex="0" aria-label="Feld Nachher"><div class="zl">Nachher</div><div class="col slots"></div></div>
</div>
<p class="meta" data-tip aria-live="polite"></p>
<div class="tray" aria-label="Pfeile zum Ziehen">${ORDER.map(k=>`<button class="arrow e-${E[k][1]}" data-k="${k}">${E[k][0]}</button>`).join("")}</div>
${s.typ?`<p><b>Der Vorgang ist …</b></p><div class="seg"><button data-t="exo" aria-pressed="false">exotherm</button><button data-t="endo" aria-pressed="false">endotherm</button></div>`:""}
<div class="row"><button class="btn" data-check>Prüfen</button><button class="btn ghost" data-clear>Alles leeren</button></div><div data-fb></div>`;
    A.querySelectorAll(".tray .arrow").forEach(bindDrag);
    zones().forEach(z=>{const go=()=>{if(picked)place(picked,z.dataset.zone,null)};
      onTap(z,e=>{if(e.target.closest&&e.target.closest(".placed"))return;go()});
      z.addEventListener("keydown",e=>{if(e.target===z&&(e.key==="Enter"||e.key===" ")){e.preventDefault();go()}})});
    A.querySelectorAll(".seg button").forEach(b=>onTap(b,()=>{sel.typ=b.dataset.t;A.querySelectorAll(".seg button").forEach(x=>x.setAttribute("aria-pressed",x===b))}));
    onTap(A.querySelector("[data-check]"),check);
    onTap(A.querySelector("[data-clear]"),()=>{sel.pre.clear();sel.post.clear();picked=null;unmark();paintZones()});
    paintZones();
  }
  function check(){
    const s=SC[cur],msgs=[];
    const cmp=(side,want,label)=>{const miss=want.filter(k=>!sel[side].has(k)),extra=[...sel[side]].filter(k=>!want.includes(k));
      if(miss.length)msgs.push(`${label} ${miss.length===1?"fehlt noch 1 Pfeil":"fehlen noch "+miss.length+" Pfeile"}.`);
      if(extra.length)msgs.push(`${label}: ${extra.length===1?"Der rote Pfeil gehört":"Die roten Pfeile gehören"} nicht dazu. Tippe ${extra.length===1?"ihn":"sie"} an, dann ${extra.length===1?"ist er":"sind sie"} weg.`)};
    cmp("pre",s.pre,"Links (vorher)");cmp("post",s.post,"Rechts (nachher)");
    if(s.typ&&sel.typ!==s.typ)msgs.push(sel.typ?`Der Vorgang ist ${s.typ==="exo"?"exotherm":"endotherm"}.`:"Entscheide noch: exotherm oder endotherm?");
    const ok=!msgs.length;if(ok){done.add(s.id);store("chem-bau",[...done]);pick()}
    checked=true;picked=null;paintZones();
    A.querySelector("[data-fb]").innerHTML=`<div class="fb ${ok?"right":"wrong"}"><b>${ok?"Alles richtig! 🎉":"Noch nicht ganz."}</b>${ok?"":"<ul>"+msgs.map(m=>`<li>${m}</li>`).join("")+"</ul>"}${ok?`<p style="margin-bottom:0">${s.why}</p>`:""}</div>${ok?"":`<details class="loes"><summary>Ich komme nicht weiter: Lösung ansehen</summary>${diag(s.pre,s.mid,s.post)}<p>${s.why}</p>${s.typ?`<p><span class="badge b-${s.typ}">${s.typ==="exo"?"exotherm":"endotherm"}</span></p>`:""}</details>`}${ok?(cur<SC.length-1?'<div class="row"><button class="btn" data-nextb>Nächstes Pfeil-Bild →</button></div>':'<p><b>Das war das letzte Pfeil-Bild.</b> Weiter geht es unten mit dem Quiz.</p>'):'<p class="meta">Verbessere dein Bild und tippe nochmal auf „Prüfen“.</p>'}`;
    const n=A.querySelector("[data-nextb]");if(n)onTap(n,()=>{cur++;reset();render();const t=$("#b-pick");if(t.scrollIntoView)t.scrollIntoView({block:"start"})});
  }
  render();
}

/* ===== Energieniveaudiagramm ===== */
function nivBuild(mode){
  const b=(c,n)=>`<g class="nb ${c}"><circle r="12"/><text y="4.5" text-anchor="middle">${n}</text></g>`;
  return `<svg class="niv m-${mode}" viewBox="0 0 500 300" role="img" aria-label="Energieniveaudiagramm">
<path class="ax" d="M40 270V22M34 31l6-10 6 10M40 270H360M351 264l10 6-10 6"/>
<path class="dash"/><path class="lvl"/><path class="hump"/><path class="brA"/><path class="brR"/>
<text class="tx t1" x="52" y="30">Energieniveau E</text>
<text class="tx t2" x="362" y="291" text-anchor="end">Reaktionskoordinate (Reaktionsverlauf)</text>
<g class="tx tE"><text>Enthalpie der</text><text y="14">Edukte</text></g>
<g class="tx tP"><text>Enthalpie der</text><text y="14">Produkte</text></g>
<g class="tx tA"><text>Aktivierungs-</text><text y="14">energie</text></g>
<g class="tx tR"><text>Reaktions-</text><text y="14">enthalpie</text></g>
<g class="nb b1" transform="translate(62 30)"><circle r="12"/><text y="4.5" text-anchor="middle">1</text></g>
<g class="nb b2" transform="translate(384 270)"><circle r="12"/><text y="4.5" text-anchor="middle">2</text></g>
${b("b3",3)}${b("b4",4)}${b("b5",5)}${b("b6",6)}
<g class="hd hP"><circle r="17"/><path d="M0 -9l5 6h-10zM0 9l5 -6h-10z"/></g>
<g class="hd hR"><circle r="17"/><path d="M0 -9l5 6h-10zM0 9l5 -6h-10z"/></g>
</svg>`;
}
function nivSet(svg,o){
  const {yE,yP,yPr}=o,q=s=>svg.querySelector(s),tr=(s,x,y)=>q(s).setAttribute("transform",`translate(${x} ${y})`);
  q(".dash").setAttribute("d",`M150 ${yE}H402M200 ${yP}H367M345 ${yPr}H402`);
  q(".lvl").setAttribute("d",`M55 ${yE}H150M250 ${yPr}H345`);
  q(".hump").setAttribute("d",`M150 ${yE}C178 ${yE} 172 ${yP} 200 ${yP}C228 ${yP} 222 ${yPr} 250 ${yPr}`);
  q(".brA").setAttribute("d",`M358 ${yP}h10M363 ${yP}V${yE}M358 ${yE}h10`);
  q(".brR").setAttribute("d",`M393 ${yE}h10M398 ${yE}V${yPr}M393 ${yPr}h10`);
  tr(".tE",58,yE+17);tr(".tP",256,yPr+17);tr(".tA",410,yP+14);
  tr(".tR",410,Math.max((yE+yPr)/2-4,yP+46));
  tr(".b3",100,yE+20);tr(".b4",298,yPr+20);tr(".b5",380,(yP+yE)/2);tr(".b6",420,(yE+yPr)/2);
  tr(".hP",200,yP);tr(".hR",340,yPr);
}
const NIV={exo:{yE:150,yP:60,yPr:215},endo:{yE:205,yP:60,yPr:120}};
$$("[data-niveau]").forEach(el=>{el.innerHTML=nivBuild("full");nivSet(el.firstElementChild,NIV[el.dataset.niveau])});

function tapSafe(el,fn){let t=null,last=0;const run=e=>{const n=Date.now();if(n-last<450)return;last=n;fn(e)};
  el.addEventListener("click",e=>{clearTimeout(t);run(e)});
  el.addEventListener("pointerup",e=>{if(e.pointerType==="mouse")return;clearTimeout(t);t=setTimeout(()=>run(e),280)})}
function dragChip(el,o){
  el.addEventListener("pointerdown",e=>{
    if(e.button>0)return;const sx=e.clientX,sy=e.clientY;let moved=false,ghost=null;
    try{el.setPointerCapture(e.pointerId)}catch(_){}
    const at=(x,y)=>o.zones().find(z=>{const r=z.getBoundingClientRect();return x>=r.left-4&&x<=r.right+4&&y>=r.top-4&&y<=r.bottom+4});
    const over=z=>o.zones().forEach(x=>x.classList.toggle("over",x===z));
    const move=ev=>{if(!moved&&Math.hypot(ev.clientX-sx,ev.clientY-sy)<8)return;
      if(!moved){moved=true;ghost=el.cloneNode(true);ghost.classList.add("ghost");ghost.style.width=el.offsetWidth+"px";document.body.appendChild(ghost);el.classList.add("dragging")}
      ghost.style.left=ev.clientX+"px";ghost.style.top=ev.clientY+"px";over(at(ev.clientX,ev.clientY));ev.preventDefault()};
    const end=ev=>{el.removeEventListener("pointermove",move);el.removeEventListener("pointerup",end);el.removeEventListener("pointercancel",end);
      if(ghost)ghost.remove();el.classList.remove("dragging");over(null);
      if(ev.type==="pointercancel")return;
      if(!moved){o.tap();return}
      o.drop(at(ev.clientX,ev.clientY)||null)};
    el.addEventListener("pointermove",move);el.addEventListener("pointerup",end);el.addEventListener("pointercancel",end);
  });
  el.addEventListener("click",e=>{if(e.detail===0)o.tap()});
}

/* Diagramm beschriften */
function mountLabel(A){
  const LAB={1:"Energieniveau E",2:"Reaktionskoordinate",3:"Enthalpie der Edukte",4:"Enthalpie der Produkte",5:"Aktivierungsenergie",6:"Reaktionsenthalpie"};
  const ROUNDS=[{k:"exo",name:"Diagramm 1"},{k:"endo",name:"Diagramm 2"}];
  let r=0,asg,picked,typ,checked,order;
  const reset=()=>{asg={};picked=null;typ=null;checked=false;order=shuffle([1,2,3,4,5,6])};
  const slots=()=>[...A.querySelectorAll(".lslot")];
  function unmark(){if(checked){checked=false;A.querySelector("[data-fb]").innerHTML=""}}
  function put(k,n){for(const m in asg)if(asg[m]===k)delete asg[m];if(n)asg[n]=k;picked=null;unmark();paint()}
  function paint(){
    slots().forEach(s=>{const n=s.dataset.n,k=asg[n];const st=checked&&k?(String(k)===n?" ok":" no"):"";
      s.querySelector(".fill").innerHTML=k?`<button class="lab placed${st}" data-k="${k}">${LAB[k]}<i aria-hidden="true">${st===" ok"?"✓":st===" no"?"falsch ✕":"✕"}</i></button>`:'<span class="empty">hierhin ziehen</span>';
      s.classList.toggle("armed",!!picked&&!k)});
    A.querySelectorAll(".lslot .lab").forEach(el=>{const k=+el.dataset.k;dragChip(el,{zones:slots,tap:()=>put(k,null),drop:z=>put(k,z?z.dataset.n:null)})});
    const used=new Set(Object.values(asg));
    const tray=A.querySelector(".ltray");
    tray.innerHTML=order.filter(k=>!used.has(k)).map(k=>`<button class="lab${picked===k?" picked":""}" data-k="${k}">${LAB[k]}</button>`).join("")||'<span class="meta">Alle Wörter sind gesetzt. Tippe auf „Prüfen“.</span>';
    tray.querySelectorAll(".lab").forEach(el=>{const k=+el.dataset.k;dragChip(el,{zones:slots,tap:()=>{picked=picked===k?null:k;paint()},drop:z=>{if(z)put(k,z.dataset.n)}})});
    A.querySelector("[data-tip]").textContent=picked?"Tippe jetzt auf das Feld mit der richtigen Zahl.":"";
  }
  function render(){
    const R=ROUNDS[r];
    A.innerHTML=`<h3>${R.name} von ${ROUNDS.length}</h3>
<div class="nivwrap"></div>
<p class="hint">👆 <b>Zieh jedes Wort in das Feld mit der passenden Zahl.</b> Falsch gesetzt? Tippe das Wort an, dann ist es wieder frei.</p>
<div class="lslots">${[1,2,3,4,5,6].map(n=>`<div class="lslot" data-n="${n}" role="button" tabindex="0" aria-label="Feld ${n}"><span class="lnum">${n}</span><span class="fill"></span></div>`).join("")}</div>
<p class="meta" data-tip aria-live="polite"></p>
<div class="ltray" aria-label="Wörter zum Ziehen"></div>
<p><b>Diese Reaktion ist …</b></p><div class="seg"><button data-t="exo" aria-pressed="false">exotherm</button><button data-t="endo" aria-pressed="false">endotherm</button></div>
<div class="row"><button class="btn" data-check>Prüfen</button></div><div data-fb></div>`;
    const w=A.querySelector(".nivwrap");w.innerHTML=nivBuild("label");nivSet(w.firstElementChild,NIV[R.k]);
    slots().forEach(s=>tapSafe(s,e=>{if(e.target.closest&&e.target.closest(".lab"))return;if(picked&&!asg[s.dataset.n])put(picked,s.dataset.n)}));
    A.querySelectorAll(".seg button").forEach(b=>tapSafe(b,()=>{typ=b.dataset.t;A.querySelectorAll(".seg button").forEach(x=>x.setAttribute("aria-pressed",x===b))}));
    tapSafe(A.querySelector("[data-check]"),check);
    paint();
  }
  function check(){
    const R=ROUNDS[r],msgs=[];
    const empty=[1,2,3,4,5,6].filter(n=>!asg[n]).length,wrong=[1,2,3,4,5,6].filter(n=>asg[n]&&asg[n]!==n).length;
    if(empty)msgs.push(empty===1?"Ein Feld ist noch leer.":`${empty} Felder sind noch leer.`);
    if(wrong)msgs.push(wrong===1?"Ein Wort steht falsch (rot). Tippe es an und setz es neu.":`${wrong} Wörter stehen falsch (rot). Tippe sie an und setz sie neu.`);
    if(typ!==R.k)msgs.push(typ?(R.k==="exo"?"Schau auf die Produkte: Sie liegen tiefer als die Edukte. Es wird also Energie abgegeben.":"Schau auf die Produkte: Sie liegen höher als die Edukte. Es wird also Energie aufgenommen."):"Entscheide noch: exotherm oder endotherm?");
    const ok=!msgs.length;checked=true;picked=null;paint();
    const why=R.k==="exo"?"Die Produkte liegen tiefer als die Edukte. Energie wird abgegeben: exotherm.":"Die Produkte liegen höher als die Edukte. Energie wird aufgenommen: endotherm.";
    A.querySelector("[data-fb]").innerHTML=`<div class="fb ${ok?"right":"wrong"}"><b>${ok?"Alles richtig! 🎉":"Noch nicht ganz."}</b>${ok?`<p style="margin-bottom:0">${why}</p>`:"<ul>"+msgs.map(m=>`<li>${m}</li>`).join("")+"</ul>"}</div>${ok?(r<ROUNDS.length-1?'<div class="row"><button class="btn" data-nextl>Nächstes Diagramm →</button></div>':'<p><b>Beide Diagramme geschafft.</b> Weiter geht es unten.</p>'):`<details class="loes"><summary>Ich komme nicht weiter: Lösung ansehen</summary><div data-sol></div><p>${why}</p></details>`}`;
    const s=A.querySelector("[data-sol]");if(s){s.innerHTML=nivBuild("full");nivSet(s.firstElementChild,NIV[R.k])}
    const n=A.querySelector("[data-nextl]");if(n)tapSafe(n,()=>{r++;reset();render();if(A.scrollIntoView)A.scrollIntoView({block:"start"})});
  }
  reset();render();
}

/* Diagramm selbst einstellen */
function mountStell(A){
  const YE=165,T=[
   {q:"Stell eine <b>exotherme</b> Reaktion ein.",ok:s=>s.yPr>YE+12,no:"Bei einer exothermen Reaktion liegen die Produkte <b>tiefer</b> als die Edukte. Zieh den blauen Punkt nach unten.",why:"Die Produkte liegen tiefer als die Edukte. Die Energie dazwischen wird abgegeben."},
   {q:"Stell eine <b>endotherme</b> Reaktion ein.",ok:s=>s.yPr<YE-12,no:"Bei einer endothermen Reaktion liegen die Produkte <b>höher</b> als die Edukte. Zieh den blauen Punkt nach oben.",why:"Die Produkte liegen höher als die Edukte. Diese Energie wurde aufgenommen."},
   {q:"Stell eine exotherme Reaktion mit <b>niedriger Aktivierungsenergie</b> ein. So ist es bei der Knalldose.",ok:s=>s.yPr>YE+12&&YE-s.yP<=45,no:"Zwei Dinge müssen stimmen: Die Produkte liegen tiefer als die Edukte (blauer Punkt nach unten). Und der Berg ist nur ein kleiner Hügel (roter Punkt nach unten).",why:"Der Berg ist klein. Ein kleiner Zündfunke reicht, damit die Reaktion startet."},
   {q:"Stell eine exotherme Reaktion mit <b>hoher Aktivierungsenergie</b> ein. So ist es beim Lagerfeuer.",ok:s=>s.yPr>YE+12&&YE-s.yP>=90,no:"Zwei Dinge müssen stimmen: Die Produkte liegen tiefer als die Edukte (blauer Punkt nach unten). Und der Berg ist hoch (roter Punkt weit nach oben).",why:"Der Berg ist hoch. Man muss viel Energie hinzufügen, bis die Reaktion startet."}];
  let i=0,s,svg;
  const clamp=()=>{s.yPr=Math.max(70,Math.min(228,s.yPr));s.yP=Math.max(25,Math.min(Math.min(YE,s.yPr)-14,s.yP))};
  function render(){
    s={yE:YE,yP:YE-65,yPr:YE};
    A.innerHTML=`<h3>Aufgabe ${i+1} von ${T.length}</h3><p class="stq">${T[i].q}</p>
<p class="hint">👆 Zieh den <b>blauen Punkt</b> (Produkte) und den <b>roten Punkt</b> (Berg) mit dem Finger nach oben oder unten.</p>
<div class="nivwrap"></div>
<div class="row stbtn"><button class="btn ghost small" data-m="yPr,-12">Produkte ▲</button><button class="btn ghost small" data-m="yPr,12">Produkte ▼</button><button class="btn ghost small" data-m="yP,-12">Berg ▲</button><button class="btn ghost small" data-m="yP,12">Berg ▼</button></div>
<div class="row"><button class="btn" data-check>Prüfen</button></div><div data-fb></div>`;
    const w=A.querySelector(".nivwrap");w.innerHTML=nivBuild("stell");svg=w.firstElementChild;nivSet(svg,s);
    const upd=()=>{clamp();nivSet(svg,s);A.querySelector("[data-fb]").innerHTML=""};
    [["hR","yPr"],["hP","yP"]].forEach(([c,key])=>{const el=svg.querySelector("."+c);
      el.addEventListener("touchstart",e=>e.preventDefault(),{passive:false});
      el.addEventListener("pointerdown",e=>{try{el.setPointerCapture(e.pointerId)}catch(_){}
        const mv=ev=>{const r=svg.getBoundingClientRect();s[key]=Math.round((ev.clientY-r.top)*300/r.height);upd();ev.preventDefault()};
        const up=()=>{el.removeEventListener("pointermove",mv);el.removeEventListener("pointerup",up);el.removeEventListener("pointercancel",up)};
        el.addEventListener("pointermove",mv);el.addEventListener("pointerup",up);el.addEventListener("pointercancel",up)})});
    A.querySelectorAll("[data-m]").forEach(b=>tapSafe(b,()=>{const [k,d]=b.dataset.m.split(",");s[k]+=+d;upd()}));
    tapSafe(A.querySelector("[data-check]"),()=>{const ok=T[i].ok(s);
      A.querySelector("[data-fb]").innerHTML=`<div class="fb ${ok?"right":"wrong"}"><b>${ok?"Richtig! 🎉":"Noch nicht ganz."}</b> ${ok?T[i].why:T[i].no}</div>${ok?(i<T.length-1?'<div class="row"><button class="btn" data-nexts>Nächste Aufgabe →</button></div>':'<p><b>Alle vier Aufgaben geschafft.</b> Weiter geht es unten mit dem Quiz.</p>'):""}`;
      const n=A.querySelector("[data-nexts]");if(n)tapSafe(n,()=>{i++;render();if(A.scrollIntoView)A.scrollIntoView({block:"start"})})});
  }
  render();
}
if($("#niv-label"))mountLabel($("#niv-label"));
if($("#niv-stell"))mountStell($("#niv-stell"));

if($("#cards")&&D.cards[page])mountCards($("#cards"),D.cards[page]);
if($("#quiz")){const list=page==="gem"?D.topics.flatMap(t=>D.quiz[t]):D.quiz[page];if(list)mountQuiz($("#quiz"),list,"chem-q-"+page)}
if($("#b-area"))mountBau();

/* Lösungen und Drucken */
$$("[data-sol]").forEach(b=>b.onclick=()=>{const on=document.body.classList.toggle("showsol");$$("[data-sol]").forEach(x=>x.textContent=on?"Lösungen verstecken":"Lösungen zeigen")});
$$("[data-print]").forEach(b=>b.onclick=()=>{document.body.dataset.sol=b.dataset.print;window.print()});
window.addEventListener("afterprint",()=>{delete document.body.dataset.sol});
})();
