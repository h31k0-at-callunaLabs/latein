#!/usr/bin/env python3
"""Baut die Englisch-Seiten (eine Seite pro Thema) nach ../englisch/ – gleicher Baukasten wie Chemie
(app.src.js + app.css). Aufruf: python3 _build/englisch.py"""
import json, os, random
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "englisch")
VER = "2"

# ---------- Vokabeln: S. 228 ab „to join“, S. 229 nur fett gedruckte ----------
V = [
 ("to join", "verbinden, sich anschließen", "Jane <b>joined</b> the girls' basketball team."),
 ("to teach, taught, taught", "unterrichten, beibringen", "My dad <b>taught</b> me to play the piano."),
 ("to enjoy yourself", "sich amüsieren", "Did you <b>enjoy yourself</b> on your holiday?"),
 ("entry", "Eintrag, Eintritt", "<b>Entry</b> to the castle costs £5."),
 ("village", "Dorf", "I live in a small <b>village</b> in the countryside."),
 ("not … either", "auch nicht", "It's not on my desk, and it's <b>not</b> in my bag <b>either</b>."),
 ("boarding school", "Internat", "Meg goes to <b>boarding school</b> and comes home at the weekend."),
 ("anything", "(irgend)etwas, (irgend)was", "Is there <b>anything</b> I can do to help?"),
 ("to make friends (with sb)", "(mit jdm) Freundschaft schließen", "You will <b>make</b> lots of <b>friends</b> at your new school."),
 ("next door", "nebenan, benachbart", "I really like my neighbour. He lives right <b>next door</b>."),
 ("to switch", "wechseln", "The teacher tells us to <b>switch</b> to English."),
 ("to be into sb/sth", "an jdm/etw interessiert sein", "I don't like reading but I'm really <b>into</b> dancing."),
 ("to be mad about sb/sth", "nach jdm/etw verrückt sein", "I love football. I'm <b>mad about</b> it."),
 ("to go to sleep", "(ein)schlafen", "I <b>go to sleep</b> at around 9 pm when I have school in the morning."),
 ("evidence (no pl)", "Beweis(e)", "Give <b>evidence</b> from the text."),
 ("to continue", "weitermachen, fortfahren", "After dinner, they <b>continued</b> to watch TV."),
 ("kilometre", "Kilometer", "My house is 14 <b>kilometres</b> from my school."),
 ("neighbourhood", "Nachbarschaft, (Wohn)viertel, Gegend", "I think that girl lives in my <b>neighbourhood</b>."),
 ("himself", "sich, (sich) selbst", "The last time I met Sam he only talked about <b>himself</b>."),
 ("thrilled", "außer sich vor Freude", "I'm so <b>thrilled</b> that Zoe is going to visit me!"),
 ("generous", "großzügig, freigebig", "Gwynn offered to pay for Caroline's train ticket. That is very <b>generous</b>."),
 ("to give sb a hug", "jdn umarmen", "Rani was so happy after the match that he <b>gave</b> me a <b>hug</b>."),
 ("awkward", "schwierig, unangenehm, peinlich", "Nobody said a word. That was <b>awkward</b>."),
 ("interview", "Interview, hier: Vorstellungsgespräch", "He was very nervous during his <b>interview</b>."),
 ("somebody can't wait (to do sth)", "jemand kann es kaum erwarten(, etw. zu tun)", "I <b>can't wait</b> to go swimming! I'm really excited!"),
 ("thought", "Gedanke", "In a diary entry, you write about your <b>thoughts</b> and feelings."),
 ("informal", "informell, locker, zwanglos", "<b>informal</b> ↔ formal"),
 ("personal", "persönlich, privat", "I don't want to talk about it. It's <b>personal</b>."),
 ("yourself (pl yourselves)", "dich, dir, (du/Sie) selbst", "Did you make the dress <b>yourself</b>?"),
 ("incomplete", "unvollständig, unfertig", "<b>incomplete</b> = something is missing"),
 ("exclamation", "Ausruf", "“No way!” is an <b>exclamation</b>."),
 ("typical (of)", "typisch (für)", "This is so <b>typical of</b> Tom! He is always late!"),
 ("to structure", "strukturieren", "Please <b>structure</b> your presentation with an introduction, a main part and a conclusion."),
]
assert len(V) == 33
GROUPS = [V[0:11], V[11:22], V[22:33]]

# Falsche Schreibweisen für Rechtschreib-Fragen (jede Option eindeutig falsch)
SPELL = {
 "village": ["vilage", "villige", "villag"], "boarding school": ["bording school", "boarding scool", "bourding school"],
 "anything": ["anythink", "enything", "anithing"], "switch": ["swich", "switsch", "swittch"],
 "entry": ["entrie", "entery", "entri"],
 "evidence": ["evidense", "evidents", "evedence"], "kilometre": ["kilometer", "kilometere", "kilomitre"],
 "neighbourhood": ["neighborhood", "neighbourhod", "neibourhood"], "himself": ["hisself", "himselve", "himsef"],
 "thrilled": ["thriled", "thrillt", "trilled"], "generous": ["generos", "generouse", "genorous"],
 "awkward": ["awkard", "akward", "awkwerd"], "interview": ["interwiew", "intervew", "enterview"],
 "thought": ["thougt", "tought", "thougth"], "exclamation": ["exclemation", "exclamasion", "exclamaition"],
 "typical": ["typikal", "tipical", "typicall"], "incomplete": ["uncomplete", "incompleat", "incomplet"],
}
SPELL_NOTE = {
 "kilometre": "<b>kilometre</b> ist britisch – so steht es in deinem Buch. <i>kilometer</i> ist die amerikanische Schreibweise.",
 "neighbourhood": "<b>neighbourhood</b> ist britisch – so steht es in deinem Buch. <i>neighborhood</i> ist die amerikanische Schreibweise.",
}
# Lücken-Fragen mit Formen (unregelmäßige Verben, Mehrzahl)
FORMS = [
 ("My dad ___ me to play the piano.", ["taught", "teached", "teach", "tought"], "teach – <b>taught</b> – taught ist unregelmäßig."),
 ("Rani was so happy that he ___ me a hug.", ["gave", "gived", "give", "gaved"], "give – <b>gave</b> – given ist unregelmäßig."),
 ("Jane ___ the girls' basketball team.", ["joined", "joint", "joins", "joyned"], "join ist regelmäßig: <b>joined</b>."),
 ("After dinner, they ___ to watch TV.", ["continued", "continueed", "continud", "continue"], "continue + d = <b>continued</b>."),
 ("My house is 14 ___ from my school.", ["kilometres", "kilometre", "kilometers", "kilometress"], "Mehrzahl, britisch: <b>kilometres</b>."),
 ("In a diary entry, you write about your ___ and feelings.", ["thoughts", "thought", "thinks", "thougths"], "Mehrzahl von thought: <b>thoughts</b>."),
 ("It's not on my desk, and it's not in my bag ___.", ["either", "too", "also", "neither"], "Bei verneinten Sätzen heißt „auch nicht“: not … <b>either</b>."),
 ("Did you make the dress ___?", ["yourself", "yourselfs", "youself", "himself"], "du selbst = <b>yourself</b> (Mehrzahl: yourselves)."),
]

def strip_to(w):
    return w[3:] if w.startswith("to ") else w

def short(w):  # Kernwort für Rechtschreibung
    return {"typical (of)": "typical", "evidence (no pl)": "evidence"}.get(w, w)

def vocab_cards(g):
    c = []
    for en, de, ex in g:
        c.append([en, f"{de}<br><i>{ex}</i>"])
    for en, de, ex in g:
        c.append([de, f"<b>{en}</b><br><i>{ex}</i>"])
    return c

def vocab_quiz(g, seed):
    rnd = random.Random(seed)
    q = []
    for en, de, ex in g:
        others = [x[0] for x in g if x[0] != en]
        opts = [en] + rnd.sample(others, 3)
        q.append([f"Was heißt „{de}“ auf Englisch?", opts, f"<b>{en}</b> = {de}. <i>{ex}</i>"])
    for en, de, ex in g:
        k = short(en)
        if k in SPELL:
            lab = {"interview": "Vorstellungsgespräch", "himself": "(er) sich selbst"}.get(k, de.split(',')[0].strip())
            q.append([f"Wie schreibt man „{lab}“ richtig?", [k] + SPELL[k],
                      SPELL_NOTE.get(k, f"Richtig ist <b>{k}</b>. Präg dir die Buchstaben gut ein!")])
    return q

def vocab_table(g):
    rows = "".join(f"<tr><td><b>{en}</b></td><td>{de}</td><td><i>{ex}</i></td></tr>" for en, de, ex in g)
    return f'<div class="tbl"><table><tr><th>Englisch</th><th>Deutsch</th><th>Beispiel</th></tr>{rows}</table></div>'

WHY1 = "Typ 1: if-Satz im simple present, Hauptsatz mit will / can / must + Grundform. Das kann gut passieren."
WHY2 = "Typ 2: if-Satz im simple past, Hauptsatz mit would / could + Grundform. Das ist unwahrscheinlich oder ausgedacht."

TOPICS = [
 dict(id="t1", file="vokabeln-1.html", nav="1 Wörter A", title="Vokabeln Teil 1: join bis switch", dur="15 Minuten", desc="11 Wörter von S. 228 und S. 229."),
 dict(id="t2", file="vokabeln-2.html", nav="2 Wörter B", title="Vokabeln Teil 2: be into bis give a hug", dur="15 Minuten", desc="11 Wörter von S. 229."),
 dict(id="t3", file="vokabeln-3.html", nav="3 Wörter C", title="Vokabeln Teil 3: awkward bis structure", dur="15 Minuten", desc="11 Wörter von S. 229."),
 dict(id="t4", file="formen.html", nav="4 Wortformen", title="Wortformen: taught, gave, either …", dur="10 Minuten", desc="Unregelmäßige Verben, Mehrzahl, not … either."),
 dict(id="t5", file="if-typ1.html", nav="5 if Typ 1", title="if-Sätze Typ 1", dur="15 Minuten", desc="If + simple present → will + Grundform."),
 dict(id="t6", file="if-typ2.html", nav="6 if Typ 2", title="if-Sätze Typ 2", dur="15 Minuten", desc="If + simple past → would + Grundform."),
]
EXTRA = [
 dict(id="gem", file="gemischt.html", nav="7 Großes Quiz", title="Großes Quiz: alles gemischt", dur="15 Minuten", desc="Alle Fragen aus allen Themen durcheinander."),
 dict(id="probe", file="probe.html", nav="8 Probe-Test", title="Probe-Test", dur="30 Minuten", desc="Wie der echte Test. Auf Papier, dann mit den Lösungen vergleichen."),
]
STEPS = TOPICS + EXTRA

LESEN = {}
for i, g in enumerate(GROUPS):
    LESEN[f"t{i+1}"] = ('<div class="box merke"><h3>So lernst du</h3><p>Lies jedes Wort <b>laut</b> und schau genau auf die <b>Schreibweise</b>. '
                        'Im Test musst du die Wörter richtig schreiben. Dein Buch schreibt <b>britisch</b>: kilometre, neighbourhood.</p></div>\n'
                        f'<div class="box"><h3>Die Wörter</h3>{vocab_table(g)}</div>\n')
LESEN["t4"] = """<div class="box merke"><h3>Das musst du wissen</h3>
<ul><li><b>teach – taught – taught</b> (unterrichten, beibringen): My dad <b>taught</b> me to play the piano.</li>
<li><b>give – gave – given</b>: He <b>gave</b> me a hug.</li>
<li><b>make – made – made</b>: I <b>made</b> lots of friends.</li>
<li><b>not … either</b> = auch nicht: It's <b>not</b> in my bag <b>either</b>.</li>
<li><b>yourself</b> (ein „du“) – <b>yourselves</b> (mehrere „ihr“)</li>
<li><b>evidence</b> hat keine Mehrzahl: nie „evidences“.</li></ul></div>
"""
LESEN["t5"] = """<div class="box merke"><h3>Typ 1: Das kann gut passieren</h3>
<p><b>If + simple present, → will / can / must + Grundform</b></p>
<p><i>If it <b>rains</b> this afternoon, we <b>will stay</b> at home.</i><br>Es ist <b>wahrscheinlich</b>, dass es regnet.</p>
<p><i>If you <b>don't like</b> sports, you <b>can join</b> the band or the choir.</i></p></div>
<div class="box"><h3>Aufpassen!</h3>
<ul><li>Im if-Satz steht <b>nie „will“</b>. Falsch: <s>If it will rain</s></li>
<li>he / she / it → <b>-s</b>: If Tom <b>likes</b> …</li>
<li>Nach <b>don't / doesn't</b> kommt die Grundform: If you don't <b>like</b> … (nicht <s>likes</s>)</li></ul></div>
<div class="box"><h3>Komma und Kurzformen</h3>
<p>if-Satz <b>vorne</b> → Komma: <i>If it rains, we will stay at home.</i><br>
if-Satz <b>hinten</b> → kein Komma: <i>We will stay at home if it rains.</i></p>
<p>will → <b>'ll</b> · will not → <b>won't</b></p></div>
"""
LESEN["t6"] = """<div class="box merke"><h3>Typ 2: Das ist unwahrscheinlich oder ausgedacht</h3>
<p><b>If + simple past, → would / could + Grundform</b></p>
<p><i>If it <b>rained</b> this afternoon, we <b>would stay</b> at home.</i><br>Es ist eher <b>unwahrscheinlich</b>, dass es regnet. Das simple past heißt hier <b>nicht</b> Vergangenheit!</p>
<p><i>If Gillian <b>had</b> friends, Gwynn's garden <b>would be</b> perfect for playing football.</i></p></div>
<div class="box"><h3>Aufpassen!</h3>
<ul><li>Im if-Satz steht <b>nie „would“</b>. Falsch: <s>If I would have</s></li>
<li>Unregelmäßige Verben: have → <b>had</b>, go → <b>went</b>, know → <b>knew</b>, win → <b>won</b></li>
<li>be → <b>was</b> oder <b>were</b>, beides ist richtig. <i>If I were you, …</i> sagt man, wenn man einen Tipp gibt.</li></ul></div>
<div class="box"><h3>Typ 1 oder Typ 2?</h3>
<div class="tbl"><table><tr><th></th><th>if-Satz</th><th>Hauptsatz</th></tr>
<tr><td><b>Typ 1</b> (wahrscheinlich)</td><td>simple present</td><td>will / can / must + Grundform</td></tr>
<tr><td><b>Typ 2</b> (unwahrscheinlich)</td><td>simple past</td><td>would / could + Grundform</td></tr></table></div>
<p>would not → <b>wouldn't</b> · would → <b>'d</b></p></div>
"""

CARDS = {f"t{i+1}": vocab_cards(g) for i, g in enumerate(GROUPS)}
CARDS["t4"] = [
 ["teach – ? – ?", "<b>teach – taught – taught</b>"], ["give – ? – ?", "<b>give – gave – given</b>"],
 ["make – ? – ?", "<b>make – made – made</b>"], ["auch nicht", "<b>not … either</b><br><i>It's not in my bag either.</i>"],
 ["du selbst / ihr selbst", "<b>yourself / yourselves</b>"], ["Mehrzahl von evidence?", "Keine! <b>evidence</b> hat keine Mehrzahl."],
 ["Mehrzahl von kilometre?", "<b>kilometres</b> (britisch)"],
]
CARDS["t5"] = [
 ["Typ 1: Was steht im if-Satz?", "<b>simple present</b><br><i>If it rains …</i>"],
 ["Typ 1: Was steht im Hauptsatz?", "<b>will / can / must + Grundform</b><br><i>… we will stay at home.</i>"],
 ["Wann benutzt man Typ 1?", "Wenn die Bedingung <b>wahrscheinlich</b> erfüllt wird – das kann gut passieren."],
 ["Darf im if-Satz „will“ stehen?", "<b>Nein!</b> Falsch: If it will rain. Richtig: If it rains."],
 ["If you don't ___ sports … (like)", "<b>don't like</b> – nach don't kommt die Grundform, ohne -s."],
 ["If Tom ___ late again … (be)", "<b>is</b> – he / she / it im simple present"],
 ["Wann setzt man ein Komma?", "if-Satz <b>vorne</b> → Komma. if-Satz <b>hinten</b> → kein Komma."],
 ["Kurzform von „will not“?", "<b>won't</b>"],
]
CARDS["t6"] = [
 ["Typ 2: Was steht im if-Satz?", "<b>simple past</b><br><i>If it rained …</i>"],
 ["Typ 2: Was steht im Hauptsatz?", "<b>would / could + Grundform</b><br><i>… we would stay at home.</i>"],
 ["Wann benutzt man Typ 2?", "Wenn die Bedingung <b>unwahrscheinlich</b> oder ausgedacht ist. Das simple past meint hier nicht die Vergangenheit."],
 ["Darf im if-Satz „would“ stehen?", "<b>Nein!</b> Falsch: If I would have. Richtig: If I had."],
 ["simple past: have, go, know, win", "<b>had – went – knew – won</b>"],
 ["simple past von be", "<b>was / were</b> – beides richtig. <i>If I were you …</i>"],
 ["Kurzform von „would not“?", "<b>wouldn't</b>"],
 ["Typ 1 oder 2? If I had a dog, I would walk it every day.", "<b>Typ 2</b>: had (simple past) + would walk"],
]

QUIZ = {f"t{i+1}": vocab_quiz(g, i + 7) for i, g in enumerate(GROUPS)}
QUIZ["t4"] = [[q, o, e] for q, o, e in FORMS]
QUIZ["t5"] = [
 ["If it ___ this afternoon, we will stay at home.", ["rains", "will rain", "rained", "rain"], "Typ 1: im if-Satz simple present. it → <b>rains</b> (mit -s)."],
 ["If it rains this afternoon, we ___ at home.", ["will stay", "would stay", "stayed", "stays"], "Typ 1: Hauptsatz <b>will + Grundform</b>."],
 ["If you ___ sports, you can join the band or the choir.", ["don't like", "don't likes", "doesn't like", "won't like"], "Nach don't kommt die Grundform: <b>don't like</b>."],
 ["If Tom ___ late again, the teacher will be angry.", ["is", "will be", "be", "was"], "if-Satz: simple present. Tom → <b>is</b>."],
 ["If we hurry, we ___ the bus.", ["will catch", "would catch", "catched", "catches"], "Hauptsatz: <b>will + Grundform</b>."],
 ["If Meg ___ the choir, she will make lots of friends.", ["joins", "join", "will join", "joined"], "she → <b>joins</b> (mit -s)."],
 ["If he ___ his homework, the teacher won't be happy.", ["doesn't do", "don't do", "doesn't does", "won't do"], "he → <b>doesn't</b> + Grundform <b>do</b>."],
 ["Welcher Satz ist richtig?", ["If it rains, we will stay at home.", "If it will rain, we stay at home.", "If it rains, we would stay at home.", "If it rain, we will stay at home."], WHY1],
 ["Welcher Satz ist richtig?", ["We will stay at home if it rains.", "We will stay at home, if it rains.", "We will stay at home if it will rain.", "We stay at home if it will rain."], "if-Satz hinten → <b>kein Komma</b>. Im if-Satz steht kein will."],
 ["Welcher Satz ist richtig?", ["If she studies, she will pass the test.", "If she studied, she will pass the test.", "If she study, she will pass the test.", "If she will study, she passes the test."], "she → <b>studies</b>, dazu will pass. Typ 1 und Typ 2 nicht mischen!"],
 ["Was ist die Kurzform von „will not“?", ["won't", "willn't", "wont", "wo'nt"], "will not → <b>won't</b> (mit Apostroph)."],
 ["Typ 1 oder Typ 2? „If I see Sam tomorrow, I'll tell him.“", ["Typ 1", "Typ 2"], WHY1],
 ["Typ 1 oder Typ 2? „You must wear a helmet if you ride your bike.“", ["Typ 1", "Typ 2"], WHY1],
]
QUIZ["t6"] = [
 ["If it ___ this afternoon, we would stay at home.", ["rained", "rains", "would rain", "will rain"], "Typ 2: im if-Satz <b>simple past</b>."],
 ["If Gillian had friends, she ___ happier.", ["would feel", "will feel", "felt", "feels"], "Hauptsatz Typ 2: <b>would + Grundform</b>."],
 ["If I ___ the answer, I would tell you.", ["knew", "know", "knowed", "would know"], "know ist unregelmäßig: know → <b>knew</b>."],
 ["If I lived in Wales, I ___ to boarding school.", ["would go", "will go", "went", "would went"], "would + Grundform: <b>would go</b>."],
 ["If I ___ a lot of money, I would buy a horse.", ["won", "win", "winned", "would win"], "win → <b>won</b> (unregelmäßig)."],
 ["If she ___ so shy, she would make friends more easily.", ["wasn't", "isn't", "won't be", "wouldn't be"], "Typ 2: simple past von be: <b>wasn't</b> (weren't geht auch)."],
 ["If we had a 3-D printer, we ___ small things out of plastic.", ["could make", "can make", "could made", "will make"], "could + Grundform: <b>could make</b>."],
 ["Welcher Satz ist richtig?", ["If I had more time, I would read more.", "If I would have more time, I would read more.", "If I have more time, I would read more.", "If I had more time, I will read more."], WHY2],
 ["Welcher Satz ist richtig?", ["If he lived in London, he could visit the museums.", "If he lives in London, he could visit the museums.", "If he lived in London, he can visit the museums.", "If he would live in London, he could visit the museums."], "Typ 2: <b>lived</b> + <b>could visit</b>."],
 ["Welcher Satz ist richtig?", ["If I were you, I would ask the teacher.", "If I am you, I would ask the teacher.", "If I would be you, I would ask the teacher.", "If I were you, I will ask the teacher."], "<i>If I were you …</i> ist eine feste Wendung für einen Tipp. <i>If I was …</i> ist auch richtig."],
 ["Typ 1 oder Typ 2? „If it's sunny, we'll go to the beach.“", ["Typ 1", "Typ 2"], WHY1],
 ["Typ 1 oder Typ 2? „If she lived next door, we could meet every day.“", ["Typ 2", "Typ 1"], WHY2],
 ["Typ 1 oder Typ 2? „We would go to Wales if we had more time.“", ["Typ 2", "Typ 1"], WHY2],
 ["Wann benutzt man Typ 2?", ["Wenn die Bedingung unwahrscheinlich oder ausgedacht ist", "Wenn die Bedingung wahrscheinlich ist", "Wenn etwas in der Vergangenheit passiert ist"], "Typ 2 sieht aus wie Vergangenheit, meint aber <b>jetzt oder später</b>."],
]

# ---------- Probe-Test (Papier, Lösungen ein-/ausblendbar wie bei Chemie) ----------
def task(n, q, body, sol, lines=0):
    l = '<div class="lines"></div>' * lines
    return f'<div class="task"><h3>{n}. {q}</h3>{body}{l}<div class="sol">{sol}</div></div>\n'

def probe():
    t1 = ["Internat", "Dorf", "nebenan", "großzügig", "peinlich", "Nachbarschaft", "Gedanke", "Ausruf", "typisch (für)", "(ein)schlafen", "außer sich vor Freude", "wechseln"]
    a1 = ["boarding school", "village", "next door", "generous", "awkward", "neighbourhood", "thought", "exclamation", "typical (of)", "to go to sleep", "thrilled", "to switch"]
    b = '<div class="box">\n<h2>Probe-Test Englisch: Theme 2</h2>\n<p class="meta">Zeit: 30 Minuten</p>\n'
    b += task(1, "Schreib das englische Wort.", "<p>" + " · ".join(f"{chr(97+i)}) {w}" for i, w in enumerate(t1)) + "</p>",
              " · ".join(f"{chr(97+i)}) {w}" for i, w in enumerate(a1)), 4)
    gaps = [("I'm so ___ that Zoe is going to visit me!", "thrilled"), ("My dad ___ me to play the piano. (teach)", "taught"),
            ("He was very nervous during his ___.", "interview"), ("I can't find it. It's not in my bag ___.", "either"),
            ("I don't want to talk about it. It's ___.", "personal"), ("I ___ to go swimming! I'm really excited!", "can't wait")]
    b += task(2, "Setz das passende Wort ein.", "<p>" + "<br>".join(f"{chr(97+i)}) {s}" for i, (s, _) in enumerate(gaps)) + "</p>",
              " · ".join(f"{chr(97+i)}) {a}" for i, (_, a) in enumerate(gaps)), 3)
    g1 = [("If it (rain) this afternoon, we (stay) at home.", "rains – will stay"), ("If Meg (join) the choir, she (make) lots of friends.", "joins – will make"),
          ("If he (not do) his homework, the teacher (not be) happy.", "doesn't do – won't be"), ("If you (not like) sports, you can join the band.", "don't like")]
    b += task(3, "if-Sätze Typ 1: Setz die Verben in der richtigen Form ein.", "<p>" + "<br>".join(f"{chr(97+i)}) {s}" for i, (s, _) in enumerate(g1)) + "</p>",
              " · ".join(f"{chr(97+i)}) {a}" for i, (_, a) in enumerate(g1)), 3)
    g2 = [("If Gillian (have) friends, she (feel) happier.", "had – would feel"), ("If I (know) the answer, I (tell) you.", "knew – would tell"),
          ("If I (win) a lot of money, I (buy) a horse.", "won – would buy"), ("If she (not be) so shy, she (make) friends more easily.", "wasn't (oder weren't) – would make")]
    b += task(4, "if-Sätze Typ 2: Setz die Verben in der richtigen Form ein.", "<p>" + "<br>".join(f"{chr(97+i)}) {s}" for i, (s, _) in enumerate(g2)) + "</p>",
              " · ".join(f"{chr(97+i)}) {a}" for i, (_, a) in enumerate(g2)), 3)
    b += task(5, "Typ 1 oder Typ 2? Begründe kurz.", "<p>a) If I had a dog, I would walk it every day.<br>b) If we don't hurry, we'll miss the bus.</p>",
              "a) Typ 2: had (simple past) + would walk – das ist ausgedacht.<br>b) Typ 1: don't hurry (simple present) + 'll (will) miss – das kann gut passieren.", 2)
    err = [("If it will rain, we stay at home.", "If it rains, we will stay at home."), ("If you don't likes sports, you can join the choir.", "If you don't like sports, you can join the choir."),
           ("If I would have more time, I would read more.", "If I had more time, I would read more."), ("We will stay at home, if it rains.", "We will stay at home if it rains. (kein Komma)")]
    b += task(6, "Finde den Fehler und schreib den Satz richtig.", "<p>" + "<br>".join(f"{chr(97+i)}) {s}" for i, (s, _) in enumerate(err)) + "</p>",
              "<br>".join(f"{chr(97+i)}) {a}" for i, (_, a) in enumerate(err)), 4)
    b += task(7, "Schreib zwei eigene Sätze: einen if-Satz Typ 1 und einen Typ 2.", "",
              "Zum Beispiel: Typ 1: If it is sunny tomorrow, we will go to the beach.<br>Typ 2: If I lived in Wales, I would go to boarding school.", 2)
    return b + "</div>"

# ---------- Seiten (Vorlage wie chemie.py) ----------
HEAD = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} – Englisch</title>
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="app.css?v={ver}">
</head>
<body data-page="{pid}">
<nav class="noprint" aria-label="Themen"><div class="wrap">
{nav}
</div></nav>
<main><div class="wrap">
"""
FOOT = """
</div></main>
<script src="app.js?v={ver}"></script>
</body>
</html>
"""

def nav(cur):
    items = [("../index.html", "← Fächer", None), ("index.html", "🏠 Start", "start")]
    items += [(s["file"], s["nav"], s["id"]) for s in STEPS]
    items.append(("sketchnote.html", "🗺️ Sketchnote", "sketch"))
    return "\n".join(f'  <a href="{h}"{" aria-current=\"page\"" if i == cur else ""}>{t}</a>' for h, t, i in items)

def page(pid, title, body):
    return HEAD.format(title=title, pid=pid, nav=nav(pid), ver=VER) + body + FOOT.format(ver=VER)

def nextbtn(i):
    s = STEPS[i]
    if i + 1 < len(STEPS):
        n = STEPS[i + 1]
        return f'<a class="btn big noprint" data-finish="{s["id"]}" href="{n["file"]}">Fertig ✓ – weiter zu {n["nav"]} →</a>'
    return f'<a class="btn big noprint" data-finish="{s["id"]}" href="index.html">Fertig ✓ – zurück zum Start</a>'

def part(n, name, hint):
    return f'<h2 class="part"><span class="num">{n}</span> {name}</h2>\n<p class="hint">{hint}</p>\n'

def write(name, text):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(text)

def sketchnote(fach, key):
    """Sketchnote-Seite: Bild und PDF aus _build/sketchnotes/ ins Fach kopieren."""
    import shutil
    src = os.path.join(ROOT, "_build", "sketchnotes")
    shutil.copy(os.path.join(src, key + ".png"), os.path.join(OUT, "sketchnote.png"))
    shutil.copy(os.path.join(src, key + ".pdf"), os.path.join(OUT, "sketchnote.pdf"))
    b = '<h1>Sketchnote: alles auf einen Blick</h1>\n'
    b += '<p class="hint">Hier siehst du das ganze Thema auf einer Seite. Schau zuerst in die Mitte, dann folge den Pfeilen. Tippe auf das Bild, um es groß zu sehen.</p>\n'
    b += f'<p class="noprint"><a class="btn" href="sketchnote.pdf?v={VER}">PDF zum Ausdrucken</a></p>\n'
    b += f'<a href="sketchnote.png?v={VER}"><img src="sketchnote.png?v={VER}" alt="Sketchnote {fach}: alle Themen auf einer Seite" style="display:block;width:100%;height:auto;border:1px solid #ccc;border-radius:12px"></a>\n'
    write("sketchnote.html", page("sketch", "Sketchnote", b))

def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):  # alte Englisch-Dateien entfernen
        os.remove(os.path.join(OUT, f))
    b = '<h1>Englisch</h1>\n<p class="sub">Test am Montag, 30.11. · Theme 2: Welcome to Wales!</p>\n'
    b += '<div class="box merke"><h3>So lernst du</h3><p>Mach die Themen <b>der Reihe nach</b>. Jedes Thema ist eine eigene Seite: erst lesen, dann Karten, dann Quiz. Unten tippst du auf <b>„Fertig ✓“</b>.</p><p class="meta" id="st-left"></p></div>\n'
    for i, s in enumerate(STEPS):
        b += f'<a class="step" data-step="{s["id"]}" href="{s["file"]}"><span class="num">{i+1}</span><span class="stxt"><b>{s["title"]}</b><span class="meta"> · {s["dur"]}</span><br><span class="meta">{s["desc"]}</span></span></a>\n'
    b += '<a class="step extra" href="sketchnote.html"><span class="num">🗺️</span><span class="stxt"><b>Sketchnote: alles auf einen Blick</b><br><span class="meta">Alle Themen auf einer Seite, mit PDF zum Ausdrucken.</span></span></a>\n'
    b += '<div class="box" id="st-all" hidden><h3>🎉 Super, alles geschafft!</h3><p>Du bist gut vorbereitet. Am Abend vor dem Test: nochmal das große Quiz.</p></div>\n'
    b += '<p><button class="btn ghost small" id="st-reset">Alle Haken löschen</button></p>'
    write("index.html", page("start", "Start", b))
    for i, s in enumerate(TOPICS):
        t = s["id"]
        b = f'<p class="crumb">Thema {i+1} von {len(TOPICS)}</p>\n<h1>{s["title"]}</h1>\n'
        b += part(1, "Lesen", "Lies alles einmal in Ruhe durch.") + LESEN[t]
        b += part(2, "Karten", "Überleg dir die Antwort. Dann tippe auf die Karte.") + '<div id="cards"></div>\n'
        b += part(3, "Quiz", "Tippe auf die richtige Antwort.") + '<div id="quiz"></div>\n'
        b += nextbtn(i)
        write(s["file"], page(t, s["title"], b))
    b = '<h1>Großes Quiz</h1>\n<p class="hint">Alle Fragen aus allen Themen, bunt gemischt. Ziel: höchstens 8 Fehler.</p>\n<div id="quiz"></div>\n' + nextbtn(len(TOPICS))
    write("gemischt.html", page("gem", "Großes Quiz", b))
    tools = '<div class="row noprint"><button class="btn ghost" data-sol>Lösungen zeigen</button><button class="btn" data-print="0">Drucken</button><button class="btn ghost" data-print="1">Mit Lösungen drucken</button></div>\n'
    b = '<p class="hint noprint">So geht\'s: Schreib die Antworten auf einen Zettel oder drucke den Test aus. Nimm dir 30 Minuten. Erst danach tippst du auf „Lösungen zeigen“ und vergleichst.</p>\n' + tools + probe() + "\n" + nextbtn(len(STEPS) - 1)
    write("probe.html", page("probe", "Probe-Test", b))
    sketchnote("Englisch", "englisch")
    js = open(os.path.join(ROOT, "_build", "app.src.js"), encoding="utf-8").read()
    js = js.replace('"chem-', '"engl-')  # eigene Speicher-Schlüssel, damit Chemie-Haken unberührt bleiben
    data = dict(cards=CARDS, quiz=QUIZ, steps=[s["id"] for s in STEPS], topics=[s["id"] for s in TOPICS])
    write("app.js", js.replace("__DATA__", json.dumps(data, ensure_ascii=False)))
    write("app.css", open(os.path.join(ROOT, "_build", "app.css"), encoding="utf-8").read())
    print("gebaut:", sorted(os.listdir(OUT)))

if __name__ == "__main__":
    main()
