#!/usr/bin/env python3
"""Baut die Englisch-Seiten (eine Seite pro Thema, Stand: Klassenarbeit 7.12. Tagebucheintrag) nach ../englisch/ – gleicher Baukasten wie Chemie
(app.src.js + app.css). Aufruf: python3 _build/englisch.py"""
import json, os, random
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "englisch")
VER = "3"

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


# =====================================================================================
#  Klassenarbeit Montag, 7.12.: I Listening/Reading · II Writing (diary entry)
#  Buch: Camden Town 7, Theme 2, S. 36–38 (A6, A10, A11, A12), Wordbank 1 S. 214
# =====================================================================================
WHY1 = "Typ 1: if-Satz im simple present, Hauptsatz mit will / can / must + Grundform. Das kann gut passieren."
WHY2 = "Typ 2: if-Satz im simple past, Hauptsatz mit would / could + Grundform. Das ist unwahrscheinlich oder ausgedacht."

TOPICS = [
 dict(id="a1", file="aufbau.html", nav="1 Aufbau", title="So baust du einen Tagebucheintrag", dur="10 Minuten", desc="Datum, Dear diary, Einstieg, Hauptteil, Schluss."),
 dict(id="a2", file="gefuehle.html", nav="2 Gefühle", title="Gefühle: adjectives", dur="15 Minuten", desc="Die Gefühlswörter aus der Wordbank S. 214, richtig geschrieben."),
 dict(id="a3", file="adverbs.html", nav="3 -ly", title="Adverbs of manner: happily, nervously …", dur="10 Minuten", desc="Wie jemand etwas tut (Buch S. 209–210)."),
 dict(id="a4", file="bindewoerter.html", nav="4 Bindewörter", title="Connectives: and, but, then, because …", dur="10 Minuten", desc="Sätze verbinden und ordnen."),
 dict(id="a5", file="modal.html", nav="5 Modalverben", title="Modal verbs: can, must, should …", dur="10 Minuten", desc="Und der Unterschied mustn't / don't have to."),
 dict(id="a6", file="locker.html", nav="6 Locker", title="Locker schreiben: informal language", dur="10 Minuten", desc="Kurzformen, Ausrufe, unvollständige Sätze, Fragen."),
 dict(id="a7", file="if-saetze.html", nav="7 if-Sätze", title="if-Sätze Typ 1 und Typ 2", dur="15 Minuten", desc="Wiederholung, mit Tagebuch-Beispielen."),
 dict(id="a8", file="fehler.html", nav="8 Fehler", title="Fehler-Detektiv", dur="10 Minuten", desc="Diese Fehler kosten Punkte. Hier lernst du sie ab."),
 dict(id="a9", file="hoeren.html", nav="9 Hören", title="Hören: Lucy's diary", dur="10 Minuten", desc="Ein Hörtext, normal und langsamer."),
 dict(id="a10", file="lesen.html", nav="10 Lesen", title="Lesen: Ben's diary", dur="15 Minuten", desc="Ein neuer Text, so wie in der Arbeit."),
 dict(id="a11", file="schreiben.html", nav="11 Schreiben", title="Schreibwerkstatt: Caroline's diary entry", dur="30 Minuten", desc="Selbst schreiben, der Prüfer hilft dir."),
]
EXTRA = [
 dict(id="gem", file="gemischt.html", nav="12 Quiz", title="Großes Quiz: alles gemischt", dur="15 Minuten", desc="Jedes Mal 30 zufällige Fragen aus allen Themen."),
 dict(id="probe", file="probe.html", nav="13 Probe", title="Probe-Klassenarbeit", dur="45 Minuten", desc="Lesen und Schreiben auf Papier, dann vergleichen."),
]
STEPS = TOPICS + EXTRA
OLD = [  # Wiederholung vom Test am 30.11.
 dict(id="t1", file="vokabeln-1.html", title="Vokabeln Teil 1: join bis switch"),
 dict(id="t2", file="vokabeln-2.html", title="Vokabeln Teil 2: be into bis give a hug"),
 dict(id="t3", file="vokabeln-3.html", title="Vokabeln Teil 3: awkward bis structure"),
 dict(id="t4", file="formen.html", title="Wortformen: taught, gave, either …"),
]

def ex(text, note):  # Beispielzeile mit Etikett
    return f'<p class="ex"><i>{text}</i> <span class="lbl">{note}</span></p>'

def ltext(lines, start=1):
    return '<div class="ltext">' + "".join(f'<p><span class="ln">{i}</span>{l}</p>' for i, l in enumerate(lines, start)) + "</div>"

LESEN, CARDS, QUIZ = {}, {}, {}
for i, g in enumerate(GROUPS):
    LESEN[f"t{i+1}"] = ('<div class="box merke"><h3>So lernst du</h3><p>Lies jedes Wort <b>laut</b> und schau genau auf die <b>Schreibweise</b>. '
                        'Dein Buch schreibt <b>britisch</b>: kilometre, neighbourhood.</p></div>\n'
                        f'<div class="box"><h3>Die Wörter</h3>{vocab_table(g)}</div>\n')
    CARDS[f"t{i+1}"] = vocab_cards(g)
    QUIZ[f"t{i+1}"] = vocab_quiz(g, i + 7)
LESEN["t4"] = """<div class="box merke"><h3>Das musst du wissen</h3>
<ul><li><b>teach – taught – taught</b> (unterrichten, beibringen): My dad <b>taught</b> me to play the piano.</li>
<li><b>give – gave – given</b>: He <b>gave</b> me a hug.</li>
<li><b>make – made – made</b>: I <b>made</b> lots of friends.</li>
<li><b>not … either</b> = auch nicht: It's <b>not</b> in my bag <b>either</b>.</li>
<li><b>yourself</b> (ein „du“) – <b>yourselves</b> (mehrere „ihr“)</li>
<li><b>evidence</b> hat keine Mehrzahl: nie „evidences“.</li></ul></div>
"""
CARDS["t4"] = [
 ["teach – ? – ?", "<b>teach – taught – taught</b>"], ["give – ? – ?", "<b>give – gave – given</b>"],
 ["make – ? – ?", "<b>make – made – made</b>"], ["auch nicht", "<b>not … either</b><br><i>It's not in my bag either.</i>"],
 ["du selbst / ihr selbst", "<b>yourself / yourselves</b>"], ["Mehrzahl von evidence?", "Keine! <b>evidence</b> hat keine Mehrzahl."],
 ["Mehrzahl von kilometre?", "<b>kilometres</b> (britisch)"],
]
QUIZ["t4"] = [[q, o, e] for q, o, e in FORMS]

# ---------- 1 Aufbau ----------
LESEN["a1"] = """<div class="box merke"><h3>Was ist ein Tagebucheintrag?</h3>
<p>Ein Tagebuch (<i>diary</i>) ist ganz <b>privat</b>. Niemand sonst liest es. Deshalb schreibst du ehrlich über deine <b>Gefühle, Gedanken, Meinungen, Erinnerungen und Pläne</b>.</p>
<p>In der Arbeit schreibst du als eine Figur, zum Beispiel als Caroline oder Rhys. <b>„I“ ist dann diese Figur.</b></p></div>
<div class="box"><h3>Der Bauplan</h3>
<ol class="plan">
<li><b>Datum und/oder Tag</b> ganz oben – so wie im Buch: <i>Saturday, 13th August</i></li>
<li><b>Dear diary,</b> (mit Komma)</li>
<li><b>Erster Satz: Wie fühlst du dich?</b><br><i>What a fantastic day! · You'll never guess what happened! · Best day in a long time!!!</i></li>
<li><b>Hauptteil: Was ist passiert – und was denkst und fühlst du dabei?</b><br>Nicht nur erzählen! Schreib <b>ausführlich</b>, wie du dich fühlst und <b>warum</b>.</li>
<li><b>Schluss (die letzten Sätze): Wie war der Tag insgesamt?</b><br><i>All in all, it was the best day ever. · I'm so tired now. Good night!</i></li>
</ol></div>
<div class="box"><h3>Das gehört hinein (deine Liste aus dem Unterricht)</h3>
<ul class="tick">
<li>Gefühlswörter (<b>adjectives</b>) und <b>adverbs of manner</b> (happily, nervously)</li>
<li><b>connectives</b>: and, then, but, because …</li>
<li><b>if-Sätze</b>: mindestens einmal <b>Typ 1</b> und einmal <b>Typ 2</b></li>
<li><b>modal verbs</b>: can, must, should …</li>
<li><b>Ausrufe</b> (exclamations), <b>unvollständige Sätze</b> und <b>rhetorische Fragen</b></li>
<li><b>lockere Sprache</b>: I'm, can't, yay, argh</li>
<li><b>Privates</b>: Gedanken, die du sonst niemandem sagst</li>
<li><b>Was du über die Figur weißt</b> und was in Gillians Leben passiert (Buch S. 38, A12)</li>
</ul></div>
<div class="box"><h3>Welche Zeitform?</h3>
<div class="tbl"><table>
<tr><th>Wofür?</th><th>Zeitform</th><th>Beispiel</th></tr>
<tr><td>Was heute passiert ist</td><td>simple past</td><td><i>Gillian <b>called</b> me. I <b>was</b> so happy.</i></td></tr>
<tr><td>Wie du dich jetzt fühlst</td><td>simple present</td><td><i>I<b>'m</b> so excited!</i></td></tr>
<tr><td>Was noch kommt</td><td>will / going to</td><td><i>We<b>'ll</b> have so much fun! I<b>'m going to</b> pack my bag.</i></td></tr>
</table></div></div>
<div class="box"><h3>Ein kurzes Beispiel (Ben nach seinem Fußballspiel)</h3>
<div class="diaryex">
""" + ex("Friday, 4th December", "Datum") + ex("Dear diary,", "Anrede") + ex("You'll never guess what happened today!", "Einstieg mit Gefühl") + \
ex("Our team played against Hill Street School, and I scored a goal!", "was passiert ist") + \
ex("I was so nervous before the match, but then I played really well.", "Gefühl + but / then + Adverb") + \
ex("Yay! Everybody cheered loudly.", "lockeres Wort + Adverb") + \
ex("If we win next week, we'll be in the final.", "if Typ 1") + \
ex("If my best friend Tom still lived here, he would be so proud of me.", "if Typ 2") + \
ex("I must call him tomorrow. Can't wait!", "Modalverb + unvollständiger Satz") + \
ex("What a brilliant day! Best day ever!", "Schluss") + "</div></div>\n"

CARDS["a1"] = [
 ["Was schreibst du ganz oben?", "Das <b>Datum</b> und/oder den <b>Tag</b>.<br><i>Saturday, 13th August</i>"],
 ["Wie beginnt ein Tagebucheintrag oft?", "<b>Dear diary,</b> (mit Komma)"],
 ["Was zeigt der erste Satz?", "Wie du dich <b>fühlst</b>.<br><i>What a fantastic day!</i>"],
 ["Was gehört in den Hauptteil?", "Was passiert ist <b>und</b> was du denkst und fühlst – ausführlich, mit <b>warum</b>."],
 ["Was ist der Schluss?", "Die letzten Sätze: ein <b>Fazit</b> über den Tag.<br><i>All in all, it was the best day ever!</i>"],
 ["Zeitform für das, was heute passiert ist?", "<b>simple past</b><br><i>Gillian called me.</i>"],
 ["Zeitform für das, was noch kommt?", "<b>will / going to</b><br><i>We'll have so much fun!</i>"],
 ["Förmlich oder locker?", "<b>Locker</b> (informal): I'm, can't, yay, argh!"],
 ["Wie viele if-Sätze?", "Mindestens <b>einen Typ 1</b> und <b>einen Typ 2</b>."],
 ["Warum darfst du im Tagebuch alles schreiben?", "Es ist <b>privat</b> – niemand sonst liest es."],
]
QUIZ["a1"] = [
 ["Was steht ganz oben in einem Tagebucheintrag?", ["Das Datum und/oder der Tag", "Eine Überschrift", "Deine Adresse", "Gar nichts"], "Ganz oben steht das Datum, z. B. <b>Saturday, 13th August</b>."],
 ["Welcher Anfang passt?", ["Dear diary,", "Dear Sir or Madam,", "Hello everybody!", "Yours sincerely,"], "Ein Tagebucheintrag beginnt oft mit <b>Dear diary,</b>. Die anderen passen zu Briefen oder Reden."],
 ["Welcher erste Satz zeigt sofort ein Gefühl?", ["What a fantastic day!", "Today is Saturday.", "I got up at seven o'clock.", "The weather was cloudy."], "Der erste Satz soll zeigen, <b>wie du dich fühlst</b>."],
 ["Was gehört NICHT in einen Tagebucheintrag?", ["Sehr förmliche Sprache wie in einem Brief an die Schulleitung", "Gefühle und Gedanken", "Kurzformen wie I'm und can't", "Ausrufe wie Yay!"], "Ein Tagebuch ist privat, deshalb schreibst du <b>locker</b>."],
 ["Welche Zeitform nimmst du für das, was heute passiert ist?", ["simple past: Gillian called me.", "simple present: Gillian calls me.", "will-future: Gillian will call me."], "Was schon passiert ist, steht im <b>simple past</b>."],
 ["Was ist ein guter Schluss?", ["All in all, it was the best day ever. Good night!", "Dear diary,", "Gillian lives in Wales.", "Yours sincerely, Caroline"], "Der Schluss ist ein <b>Fazit</b>: Wie war der Tag insgesamt?"],
 ["Welcher Satz erzählt nicht nur, sondern zeigt auch ein Gefühl mit Grund?", ["I'm a bit nervous because I've never been to Wales.", "I'm going to Wales.", "Wales is next to England.", "Gillian lives in Wales."], "Gut ist: <b>Gefühl + Grund</b> (because …)."],
 ["Wie viele if-Sätze sollst du mindestens schreiben?", ["Einen Typ 1 und einen Typ 2", "Gar keinen", "Nur einen Typ 1", "Nur einen Typ 2"], "So steht es auf deinem Blatt: mindestens <b>ein Typ 1 und ein Typ 2</b>."],
 ["Was machst du, wenn du fertig bist?", ["Ich prüfe den Text mit meiner Checkliste und suche Rechtschreib- und Grammatikfehler.", "Ich schreibe alles nochmal ab.", "Ich streiche alle Gefühle.", "Nichts, fertig ist fertig."], "<b>Edit your text</b>: mit der Checkliste vergleichen und Fehler suchen."],
 ["Warum kannst du im Tagebuch ganz offen schreiben?", ["Weil niemand sonst es liest – es ist privat.", "Weil die Lehrerin es liest.", "Weil es in der Zeitung steht.", "Weil es alle Freunde lesen."], "Ein Tagebuch ist ein <b>privater</b> Text."],
]

# ---------- 2 Gefühle ----------
POS = [("amused", "belustigt, amüsiert"), ("calm", "ruhig, gelassen"), ("cheerful", "fröhlich, gut gelaunt"), ("confident", "selbstbewusst, zuversichtlich"),
       ("delighted", "hocherfreut"), ("excited", "aufgeregt (vor Freude), gespannt"), ("glad", "froh"), ("grateful", "dankbar"), ("great", "super (I feel great.)"),
       ("happy", "glücklich, froh"), ("optimistic", "optimistisch"), ("pleased", "zufrieden, erfreut"), ("proud", "stolz"), ("relieved", "erleichtert"),
       ("surprised", "überrascht"), ("thrilled", "außer sich vor Freude")]
NEG = [("annoyed", "genervt, verärgert"), ("angry", "wütend"), ("bored", "gelangweilt"), ("cross", "sauer, verärgert"), ("depressed", "niedergeschlagen"),
       ("disappointed", "enttäuscht"), ("embarrassed", "verlegen, peinlich berührt"), ("frightened", "verängstigt"), ("frustrated", "frustriert"),
       ("hurt", "verletzt, gekränkt"), ("insecure", "unsicher"), ("lonely", "einsam"), ("miserable", "todunglücklich, elend"), ("nervous", "nervös"),
       ("unhappy", "unglücklich"), ("scared", "ängstlich, hat Angst"), ("shocked", "schockiert"), ("upset", "aufgebracht, traurig"),
       ("terrible", "schrecklich (I feel terrible.)"), ("worried", "besorgt"), ("sad", "traurig")]
def ftable(rows):
    return '<div class="tbl"><table>' + "".join(f"<tr><td><b>{e}</b></td><td>{d}</td></tr>" for e, d in rows) + "</table></div>"
LESEN["a2"] = f"""<div class="box merke"><h3>So lernst du</h3><p>Das sind die Gefühlswörter aus der <b>Wordbank 1 (Buch S. 214)</b>, dazu <i>thrilled</i> und <i>sad</i>. Such dir für die Arbeit <b>5–6 Lieblingswörter</b> aus und lerne, sie richtig zu schreiben.</p></div>
<div class="box"><h3>😊 Gute Gefühle</h3>{ftable(POS)}</div>
<div class="box"><h3>😟 Schlechte Gefühle</h3>{ftable(NEG)}</div>
<div class="box"><h3>Achtung, Rechtschreibung!</h3>
<ul><li><b>lonely</b> – mit e: lon<b>e</b>ly</li><li><b>surprised</b> – sur-prised, mit r nach dem u</li>
<li><b>excited</b> – mit c und t: ex<b>c</b>i<b>t</b>ed</li><li><b>disappointed</b> – ein s, zwei p: di<b>s</b>a<b>pp</b>ointed</li>
<li><b>embarrassed</b> – zwei r, zwei s: emba<b>rr</b>a<b>ss</b>ed</li><li><b>nervous</b>, <b>worried</b>, <b>angry</b></li></ul></div>
<div class="box"><h3>Gefühle stärker oder schwächer machen</h3>
<p><b>so · really · very · super</b> (stärker) – <b>a bit · quite</b> (etwas)</p>
<p><i>I'm <b>so</b> happy! · I'm <b>super</b> excited. · I feel <b>a bit</b> nervous.</i></p>
<p>Mehr Gefühl zeigen: <i>I feel … · It makes me sad. · I was … because … · I felt like crying.</i></p></div>
<div class="box"><h3>-ed oder -ing?</h3>
<p><b>-ed</b> = wie <b>ich mich fühle</b>. <b>-ing</b> = wie <b>etwas ist</b>.</p>
<div class="tbl"><table><tr><th>-ed (Gefühl)</th><th>-ing (Sache)</th></tr>
<tr><td><i>I'm <b>bored</b>.</i> Mir ist langweilig.</td><td><i>The village is <b>boring</b>.</i></td></tr>
<tr><td><i>I'm <b>excited</b>.</i></td><td><i>The trip is <b>exciting</b>.</i></td></tr>
<tr><td><i>I was <b>surprised</b>.</i></td><td><i>The news was <b>surprising</b>.</i></td></tr>
<tr><td><i>I was <b>disappointed</b>.</i></td><td><i>The film was <b>disappointing</b>.</i></td></tr></table></div>
<p>Vorsicht: <i>I'm boring</i> heißt „Ich bin langweilig“ – das willst du nicht schreiben!</p></div>
"""
CARDS["a2"] = [[d.split(" (")[0], f"<b>{e}</b>"] for e, d in POS + NEG if e not in ("great", "terrible")] + [
 ["Mir ist langweilig.", "<b>I'm bored.</b> (nicht: I'm boring!)"], ["ein bisschen nervös", "<b>a bit nervous</b>"]]
QUIZ["a2"] = [
 ["Was heißt „einsam“?", ["lonely", "lovely", "lucky", "lazy"], "<b>lonely</b> = einsam. <i>lovely</i> = schön, lieb."],
 ["Was heißt „enttäuscht“?", ["disappointed", "desperate", "surprised", "embarrassed"], "<b>disappointed</b> = enttäuscht."],
 ["Was heißt „erleichtert“?", ["relieved", "worried", "bored", "proud"], "<b>relieved</b> = erleichtert."],
 ["Was heißt „besorgt“?", ["worried", "excited", "glad", "angry"], "<b>worried</b> = besorgt."],
 ["Was heißt „außer sich vor Freude“?", ["thrilled", "frustrated", "scared", "upset"], "<b>thrilled</b> – im Buch: <i>She was thrilled</i> (S. 38, A10, Zeile 2)."],
 ["Was heißt „dankbar“?", ["grateful", "great", "glad", "generous"], "<b>grateful</b> = dankbar. <i>generous</i> = großzügig."],
 ["Was heißt „verlegen, peinlich berührt“?", ["embarrassed", "annoyed", "amused", "insecure"], "<b>embarrassed</b> = verlegen."],
 ["Wie schreibt man „einsam“ richtig?", ["lonely", "lonly", "lonley", "loneley"], "Richtig: <b>lonely</b>."],
 ["Wie schreibt man „überrascht“ richtig?", ["surprised", "suprised", "surprist", "surpriced"], "Richtig: <b>surprised</b>."],
 ["Wie schreibt man „aufgeregt (vor Freude)“ richtig?", ["excited", "excidet", "exsited", "excitet"], "Richtig: <b>excited</b>."],
 ["Wie schreibt man „enttäuscht“ richtig?", ["disappointed", "dissapointed", "disapointed", "dissappointed"], "Ein s, zwei p: <b>disappointed</b>."],
 ["Wie schreibt man „nervös“ richtig?", ["nervous", "nervos", "nerveous", "nervouse"], "Richtig: <b>nervous</b>."],
 ["The village is really ___. There's nothing to do.", ["boring", "bored"], "Wie etwas ist → <b>-ing</b>: <i>The village is boring.</i>"],
 ["I was so ___ yesterday. I didn't know what to do.", ["bored", "boring"], "Wie ich mich fühle → <b>-ed</b>: <i>I was bored.</i>"],
 ["I'm really ___ about my trip to Wales!", ["excited", "exciting"], "Gefühl → <b>excited</b>."],
 ["Ich bin ein bisschen nervös.", ["I'm a bit nervous.", "I'm a bite nervous.", "I'm bit nervous.", "I'm a bit nervously."], "<b>a bit</b> = ein bisschen. Nach <i>be</i> kommt das Adjektiv <i>nervous</i>."],
]

# ---------- 3 Adverbs of manner ----------
LESEN["a3"] = """<div class="box merke"><h3>Was ist ein adverb of manner?</h3>
<p>Es sagt, <b>wie</b> jemand etwas <b>tut</b> oder wie etwas geschieht (Buch S. 209, G24).</p>
<p><i>The boys speak <b>loudly</b>.</i> – Wie sprechen sie? Laut.<br>
<i>Toby jumped <b>happily</b> around the garden.</i> – Wie sprang Toby? Fröhlich.</p></div>
<div class="box"><h3>So bildest du es</h3>
<div class="tbl"><table><tr><th>Regel</th><th>Adjektiv → Adverb</th></tr>
<tr><td>meistens: <b>+ ly</b></td><td>bad → bad<b>ly</b> · sad → sad<b>ly</b> · loud → loud<b>ly</b> · nervous → nervous<b>ly</b> · careful → careful<b>ly</b> (zwei l!)</td></tr>
<tr><td>-y → <b>-ily</b></td><td>happy → happ<b>ily</b> · angry → angr<b>ily</b> · easy → eas<b>ily</b></td></tr>
<tr><td>-le → <b>-ly</b></td><td>terrible → terrib<b>ly</b> · gentle → gent<b>ly</b></td></tr>
<tr><td>-ic → <b>-ally</b></td><td>fantastic → fantastic<b>ally</b></td></tr>
<tr><td><b>Sonderformen</b> (wie Vokabeln lernen)</td><td>good → <b>well</b> · fast → <b>fast</b> · hard → <b>hard</b></td></tr>
</table></div></div>
<div class="box"><h3>Wo steht das Adverb?</h3>
<p><b>Nach dem Verb.</b> Wenn es ein Objekt gibt: <b>nach dem Objekt</b>.</p>
<div class="tbl"><table><tr><th>Subjekt</th><th>Verb</th><th>Objekt</th><th>Adverb</th></tr>
<tr><td>She</td><td>runs</td><td></td><td><b>fast</b>.</td></tr>
<tr><td>He</td><td>plays</td><td>the guitar</td><td><b>well</b>.</td></tr></table></div>
<p>Nicht: <s>He plays well the guitar.</s></p></div>
<div class="box"><h3>Aufpassen: Adjektiv nach look, feel … (Buch S. 210, G25)</h3>
<p>Nach Verben der Sinneswahrnehmung – <b>look, sound, smell, taste, feel</b> – kommt das <b>Adjektiv</b>, kein -ly. Auch nach <b>be</b>.</p>
<p><i>Gillian feels <b>terrible</b>.</i> (nicht <s>terribly</s>) · <i>She looks <b>beautiful</b>.</i> · <i>The biscuits smell <b>delicious</b>.</i> · <i>I feel <b>sad</b>.</i></p>
<p><b>friendly, lonely, lovely, silly</b> sind <b>Adjektive</b>, obwohl sie auf -ly enden. Als Adverb sagst du: <i>in a friendly way</i>.</p></div>
<div class="box"><h3>Fürs Tagebuch</h3>
<p><i>Gillian told me the news <b>excitedly</b>. · I danced <b>happily</b> around my room. · I waited <b>nervously</b> for her call. · Rhys explained everything <b>patiently</b>.</i></p></div>
"""
CARDS["a3"] = [
 ["happy → Adverb?", "<b>happily</b> (-y → -ily)"], ["bad → Adverb?", "<b>badly</b>"], ["nervous → Adverb?", "<b>nervously</b>"],
 ["careful → Adverb?", "<b>carefully</b> (zwei l)"], ["terrible → Adverb?", "<b>terribly</b> (-le → -ly)"], ["fantastic → Adverb?", "<b>fantastically</b> (-ic → -ally)"],
 ["good → Adverb?", "<b>well</b>"], ["fast / hard → Adverb?", "<b>fast</b> / <b>hard</b> (bleiben gleich)"],
 ["Wo steht das Adverb?", "Nach dem Verb, bei Objekt <b>nach dem Objekt</b>:<br><i>He plays the guitar well.</i>"],
 ["Gillian feels ___ (terrible).", "<b>terrible</b> – nach feel, look, sound, smell, taste kommt das Adjektiv!"],
 ["Wozu gehört ein adverb of manner?", "Zu einem <b>Verb</b>: Es sagt, <b>wie</b> jemand etwas tut."],
]
QUIZ["a3"] = [
 ["Gillian smiled ___ when she told me the news. (happy)", ["happily", "happyly", "happy", "happly"], "-y → -ily: <b>happily</b>."],
 ["I waited ___ for her phone call. (nervous)", ["nervously", "nervous", "nervousely", "nervosly"], "nervous + ly = <b>nervously</b>."],
 ["Adam sings ___. (bad)", ["badly", "bad", "badily", "badlly"], "bad + ly = <b>badly</b> (Buch S. 209)."],
 ["Emily played ___. (fantastic)", ["fantastically", "fantasticly", "fantastic", "fantasticaly"], "-ic → <b>-ally</b>: fantastically."],
 ["Gillian feels ___.", ["terrible", "terribly"], "Nach <b>feel</b> kommt das Adjektiv: <i>Gillian feels terrible.</i> (Buch S. 209/210)"],
 ["The biscuits smell ___.", ["delicious", "deliciously"], "Nach <b>smell</b> (Sinneswahrnehmung) kommt das Adjektiv."],
 ["She plays the guitar very ___.", ["well", "good", "goodly", "better"], "good → <b>well</b>."],
 ["Welcher Satz ist richtig?", ["He plays the guitar well.", "He plays well the guitar.", "He well plays the guitar.", "Well he plays the guitar."], "Das Adverb steht <b>nach dem Objekt</b>."],
 ["We had to run ___ to catch the train. (fast)", ["fast", "fastly", "fastily", "fasted"], "fast bleibt <b>fast</b>."],
 ["Carry the cake ___!", ["carefully", "careful"], "Wie trägst du den Kuchen? Adverb: <b>carefully</b>."],
 ["terrible → ?", ["terribly", "terriblely", "terribley", "terrible"], "-le → -ly: <b>terribly</b>."],
 ["Welches Wort ist ein Adjektiv (kein Adverb)?", ["friendly", "quickly", "sadly", "quietly"], "<b>friendly</b> ist ein Adjektiv, obwohl es auf -ly endet."],
]

# ---------- 4 Connectives ----------
LESEN["a4"] = """<div class="box merke"><h3>Wozu Bindewörter?</h3><p>Sie verbinden Sätze und ordnen deinen Text. Dann liest er sich viel besser als lauter kurze Sätze.</p><p class="meta">Im Buch: G5 auf S. 195.</p></div>
<div class="box"><h3>Die wichtigsten</h3><div class="tbl"><table>
<tr><th>Wofür?</th><th>Wörter</th></tr>
<tr><td>dazu</td><td><b>and</b> (und) · <b>also</b> (auch) · <b>too</b> (auch, am Satzende)</td></tr>
<tr><td>Gegensatz</td><td><b>but</b> (aber) · <b>although</b> (obwohl)</td></tr>
<tr><td>Grund und Folge</td><td><b>because</b> (weil) · <b>so</b> (deshalb, also)</td></tr>
<tr><td>Reihenfolge</td><td><b>first</b> (zuerst) · <b>then</b> (dann) · <b>after that</b> (danach) · <b>later</b> (später) · <b>finally</b> (schließlich, endlich) · <b>in the end</b> (am Ende)</td></tr>
<tr><td>Zeit</td><td><b>when</b> (als, wenn) · <b>while</b> (während) · <b>suddenly</b> (plötzlich)</td></tr>
</table></div></div>
<div class="box"><h3>Aufpassen!</h3>
<ul><li><b>because</b> sagt den Grund, <b>so</b> die Folge:<br><i>I was sad <b>because</b> Gillian moved away.</i><br><i>Gillian moved away, <b>so</b> I was sad.</i></li>
<li><b>then</b> = dann · <b>than</b> = als (beim Vergleichen):<br><i>Her new room is bigger <b>than</b> her old room.</i> (nicht <s>bigger as</s>)</li></ul></div>
<div class="box"><h3>Beispiel</h3><p><i><b>First</b>, I helped Mum in the kitchen. <b>Then</b> the phone rang. It was Gillian! <b>After that</b>, I couldn't stop smiling. I'm happy, <b>but</b> I'm also a bit nervous <b>because</b> I've never been to Wales.</i></p></div>
"""
CARDS["a4"] = [
 ["weil", "<b>because</b>"], ["deshalb, also", "<b>so</b>"], ["aber", "<b>but</b>"], ["obwohl", "<b>although</b>"],
 ["zuerst", "<b>first</b>"], ["dann", "<b>then</b>"], ["danach", "<b>after that</b>"], ["schließlich, endlich", "<b>finally</b>"],
 ["während", "<b>while</b>"], ["plötzlich", "<b>suddenly</b>"],
 ["„als“ beim Vergleichen", "<b>than</b>: bigger than"],
]
QUIZ["a4"] = [
 ["I was tired, ___ I was really happy.", ["but", "because", "so", "then"], "Gegensatz: <b>but</b>."],
 ["I was sad ___ Gillian moved to Wales.", ["because", "so", "but", "then"], "Grund: <b>because</b> (weil)."],
 ["Gillian moved to Wales, ___ I was sad.", ["so", "because", "although", "than"], "Folge: <b>so</b> (deshalb)."],
 ["First, I helped Mum. ___ Gillian called me.", ["Then", "Than", "Because", "But"], "Reihenfolge: <b>Then</b> (dann)."],
 ["Gillian's new room is bigger ___ her old room.", ["than", "then", "as", "that"], "Vergleich: <b>than</b>."],
 ["Was heißt „danach“?", ["after that", "before", "at first", "in the end"], "<b>after that</b> = danach."],
 ["Was heißt „plötzlich“?", ["suddenly", "finally", "usually", "slowly"], "<b>suddenly</b> = plötzlich."],
 ["Was heißt „schließlich, endlich“?", ["finally", "first", "suddenly", "later"], "<b>finally</b> = schließlich."],
 ["___ I was watching TV, the phone rang.", ["While", "Because", "So", "Than"], "<b>While</b> = während."],
 ["Welches Wort verbindet zwei Gegensätze?", ["but", "and", "then", "because"], "<b>but</b> = aber."],
]

# ---------- 5 Modal verbs ----------
LESEN["a5"] = """<div class="box merke"><h3>Die Modalverben</h3><div class="tbl"><table>
<tr><th>Englisch</th><th>Deutsch</th><th>Beispiel</th></tr>
<tr><td><b>can / can't</b></td><td>kann / kann nicht</td><td><i>I <b>can't</b> wait!</i></td></tr>
<tr><td><b>could</b></td><td>konnte / könnte</td><td><i>Maybe I <b>could</b> stay for a week.</i></td></tr>
<tr><td><b>must</b></td><td>muss</td><td><i>I <b>must</b> tell Mum!</i></td></tr>
<tr><td><b>mustn't</b></td><td>darf nicht ‼️</td><td><i>I <b>mustn't</b> forget my ticket.</i></td></tr>
<tr><td><b>have to / has to</b></td><td>muss</td><td><i>Gillian <b>has to</b> go to a new school.</i></td></tr>
<tr><td><b>don't have to</b></td><td>muss nicht</td><td><i>I <b>don't have to</b> pay for the ticket.</i></td></tr>
<tr><td><b>should / shouldn't</b></td><td>sollte / sollte nicht</td><td><i>I <b>should</b> be happy for her.</i></td></tr>
<tr><td><b>may</b></td><td>darf / vielleicht</td><td><i>Mum says I <b>may</b> go.</i></td></tr>
<tr><td><b>might</b></td><td>könnte (vielleicht)</td><td><i>It <b>might</b> rain in Wales.</i></td></tr>
</table></div></div>
<p class="meta">Im Buch: G23 auf S. 207.</p>
<div class="box"><h3>Drei Regeln</h3><ol>
<li>Danach kommt die <b>Grundform ohne to</b>: <i>I can <b>swim</b>.</i> (nicht <s>can to swim</s>, nicht <s>would to be</s>). Nur bei <b>have to</b> steht to.</li>
<li><b>Kein -s</b> bei he / she / it: <i>She <b>can</b> swim.</i> (nicht <s>cans</s>). Aber: <i>She <b>has to</b> go.</i></li>
<li>Fragen und Verneinung <b>ohne do</b>: <i><b>Can</b> I come? · I <b>can't</b> come.</i></li></ol></div>
<div class="box"><h3>Achtung, falscher Freund!</h3><p><b>You mustn't tell anybody.</b> = Du <b>darfst</b> es niemandem erzählen.<br><b>You don't have to come.</b> = Du <b>musst nicht</b> kommen.</p></div>
"""
CARDS["a5"] = [
 ["Ich kann es kaum erwarten!", "<b>I can't wait!</b>"], ["mustn't heißt …", "<b>darf nicht</b>"], ["don't have to heißt …", "<b>muss nicht</b>"],
 ["sollte", "<b>should</b>"], ["könnte (vielleicht)", "<b>might</b> oder <b>could</b>"], ["konnte nicht (Vergangenheit)", "<b>couldn't</b>"],
 ["Was kommt nach can / must / would?", "Die <b>Grundform ohne to</b>: I would <b>be</b> sad."],
 ["She ___ swim. (can)", "<b>She can swim.</b> – kein -s!"],
]
QUIZ["a5"] = [
 ["Ich kann es kaum erwarten!", ["I can't wait!", "I can wait!", "I mustn't wait!", "I don't can wait!"], "<b>I can't wait!</b> – steht auch im Buch."],
 ["She ___ swim very well.", ["can", "cans", "can to", "is can"], "Modalverben bekommen <b>kein -s</b>."],
 ["I ___ call Gillian tomorrow. I promised!", ["must", "mustn't", "may", "might"], "Versprochen → ich <b>muss</b>: <b>must</b>."],
 ["You ___ tell anybody! It's a secret.", ["mustn't", "don't have to", "can", "should"], "<b>mustn't</b> = darf nicht."],
 ["Was bedeutet „You don't have to come.“?", ["Du musst nicht kommen.", "Du darfst nicht kommen.", "Du kannst nicht kommen.", "Du sollst kommen."], "<b>don't have to</b> = muss nicht."],
 ["Was bedeutet „You mustn't come.“?", ["Du darfst nicht kommen.", "Du musst nicht kommen.", "Du willst nicht kommen.", "Du wirst kommen."], "<b>mustn't</b> = darf nicht."],
 ["I ___ be happy for her, but I miss her so much.", ["should", "should to", "shoulds", "am should"], "should + Grundform: <b>should be</b>."],
 ["___ I visit Gillian in the summer holidays?", ["Can", "Do I can", "Cans", "Am I can"], "Fragen mit Modalverb ohne do: <b>Can I …?</b>"],
 ["Welcher Satz ist richtig?", ["He has to go home now.", "He have to go home now.", "He must to go home now.", "He musts go home now."], "he → <b>has to</b>. Nach must kein to."],
 ["Ich könnte sie vielleicht im Sommer besuchen.", ["I might visit her in the summer.", "I must visit her in the summer.", "I mustn't visit her in the summer.", "I have to visit her in the summer."], "könnte vielleicht = <b>might</b>."],
 ["I ___ come to your party last week because I was ill.", ["couldn't", "can't", "mustn't", "shouldn't"], "Vergangenheit von can't: <b>couldn't</b>."],
]

# ---------- 6 Locker schreiben ----------
LESEN["a6"] = """<div class="box merke"><h3>Warum locker?</h3><p>Ein Tagebuch ist ein <b>persönlicher Text für dich selbst</b> (Buch S. 38, A11b). Deshalb schreibst du <b>informal</b>.</p></div>
<div class="box"><h3>1. Kurzformen (short forms)</h3><div class="tbl"><table>
<tr><td>I am → <b>I'm</b></td><td>I have → <b>I've</b></td><td>I will → <b>I'll</b></td></tr>
<tr><td>it is → <b>it's</b></td><td>she is → <b>she's</b></td><td>we are → <b>we're</b></td></tr>
<tr><td>do not → <b>don't</b></td><td>did not → <b>didn't</b></td><td>cannot → <b>can't</b></td></tr>
<tr><td>will not → <b>won't</b></td><td>would not → <b>wouldn't</b></td><td>I would → <b>I'd</b></td></tr>
<tr><td>is not → <b>isn't</b></td><td>was not → <b>wasn't</b></td><td>that is → <b>that's</b></td></tr></table></div>
<p>Der Apostroph ist <b>'</b> – nicht ´.<br><b>it's</b> = it is · <b>its</b> = sein/ihr: <i>The dog wagged <b>its</b> tail.</i></p></div>
<div class="box"><h3>2. Lockere Wörter (informal words)</h3><p><b>Yay! · Wow! · Argh! · Oh no! · Ugh! · Phew! · super · cool · brilliant · BFF · Guess what?</b></p>
<p>Im Buch: <i>super</i> (A10, Zeile 9), <i>yay</i> (A10, Zeile 2), <i>argh</i> (A10, Zeile 12).</p></div>
<div class="box"><h3>3. Ausrufe (exclamations)</h3>
<p><b>What a</b> + Nomen: <i>What a day! · What a fantastic day!</i><br>
<b>How</b> + Adjektiv: <i>How cool! · How sad!</i><br>
Und viele <b>Ausrufezeichen</b>!</p></div>
<div class="box"><h3>4. Unvollständige Sätze (incomplete sentences)</h3>
<p><i>Can't wait! · So excited! · Brilliant! · Best day in a long time!!! · Awkward!!!</i><br>Im echten Leben fehlt da „I“ oder „It was“. Im Tagebuch ist das erlaubt.</p></div>
<div class="box"><h3>5. Rhetorische Fragen</h3>
<p>Fragen, auf die du keine Antwort erwartest:<br><i>How generous is that? · Why did she have to move so far away? · Can you believe it?</i></p></div>
<div class="box"><h3>Aber nicht übertreiben</h3><p>Mische: ganze Sätze mit Gefühlen und Gründen <b>plus</b> ein paar Ausrufe. Nur „Yay! Wow! Cool!“ ist zu wenig.</p></div>
"""
CARDS["a6"] = [
 ["Kurzform von I am", "<b>I'm</b>"], ["Kurzform von cannot", "<b>can't</b>"], ["Kurzform von will not", "<b>won't</b>"],
 ["Kurzform von did not", "<b>didn't</b>"], ["it's oder its? „Es ist“", "<b>it's</b> = it is"],
 ["Ausruf mit „What a“", "<i>What a day! · What a fantastic day!</i>"], ["Ausruf mit „How“", "<i>How cool! · How generous is that?</i>"],
 ["Beispiel für einen unvollständigen Satz", "<i>Can't wait! · So excited! · Best day in a long time!!!</i>"],
 ["Was ist eine rhetorische Frage?", "Eine Frage ohne erwartete Antwort.<br><i>Why did she have to move so far away?</i>"],
]
QUIZ["a6"] = [
 ["Kurzform von „I am“?", ["I'm", "Im", "I'am", "I´m"], "<b>I'm</b> mit Apostroph ' (nicht ´)."],
 ["Kurzform von „cannot“?", ["can't", "cann't", "ca'nt", "cant"], "<b>can't</b>"],
 ["Kurzform von „did not“?", ["didn't", "did'nt", "dint", "didnt"], "<b>didn't</b>: Der Apostroph steht da, wo das o fehlt."],
 ["Welcher Ausruf ist richtig?", ["What a day!", "What day!", "How a day!", "What a days!"], "<b>What a</b> + Nomen."],
 ["Welcher Ausruf ist richtig?", ["How cool!", "What cool!", "How a cool!", "What a cool!"], "<b>How</b> + Adjektiv."],
 ["Welches ist ein unvollständiger Satz (incomplete sentence)?", ["Can't wait!", "I can't wait to see her.", "We went to the cinema.", "Gillian lives in Wales."], "Bei <b>Can't wait!</b> fehlt das „I“."],
 ["Was ist eine rhetorische Frage?", ["Eine Frage, auf die man keine Antwort erwartet", "Eine Frage an die Lehrerin", "Eine Frage mit Ja oder Nein", "Eine Frage am Telefon"], "Beispiel: <i>How generous is that?</i>"],
 ["Welches Wort ist locker (informal)?", ["Yay!", "Yours sincerely", "Dear Sir", "Furthermore"], "<b>Yay!</b> passt ins Tagebuch."],
 ["The dog wagged ___ tail.", ["its", "it's", "its'", "it is"], "<b>its</b> = sein (gehört dem Hund). it's = it is."],
 ["___ so unfair!", ["It's", "Its", "It", "Its'"], "<b>It's</b> = It is."],
 ["Welcher Satz ist zu förmlich für ein Tagebuch?", ["I would like to inform you that I had a pleasant day.", "What a day!", "Can't wait!", "Argh, I'm so nervous!"], "Klingt wie ein Geschäftsbrief – im Tagebuch schreibst du locker."],
]

# ---------- 7 if-Sätze ----------
LESEN["a7"] = """<div class="box merke"><h3>Typ 1: Das kann gut passieren</h3>
<p><b>If + simple present, → will / can / must + Grundform</b></p>
<p><i>If it <b>rains</b> this afternoon, we <b>will stay</b> at home.</i><br>
<i>If students have problems with a subject, teachers <b>will help</b> them get better.</i> (Buch S. 36, A4)</p>
<p>Fürs Tagebuch: <i>If Mum <b>says</b> yes, I<b>'ll stay</b> for a whole week.</i></p></div>
<div class="box merke"><h3>Typ 2: Das ist unwahrscheinlich oder ausgedacht</h3>
<p><b>If + simple past, → would / could + Grundform</b></p>
<p><i>If Gillian <b>had</b> friends, Gwynn's garden <b>would be</b> perfect for playing football.</i> (Buch S. 37, A7)<br>
<i>If I <b>went</b> to the school in the village, I <b>would</b> at least <b>have</b> a friend already.</i> (Gillian, S. 38, A10)</p>
<p>Fürs Tagebuch: <i>If I <b>had</b> to move far away from my friends, I <b>would be</b> really unhappy.</i></p>
<p>Das simple past heißt hier <b>nicht</b> Vergangenheit!</p></div>
<div class="box"><h3>Aufpassen!</h3><ul>
<li>Im if-Satz steht <b>nie will</b> und <b>nie would</b>. Falsch: <s>If it will rain</s> · <s>If I would have</s></li>
<li>Nach would <b>kein to</b>: <i>I would <b>be</b> sad.</i> (nicht <s>I would to be sad</s>)</li>
<li>he / she / it → <b>-s</b>: <i>If Rhys <b>is</b> nice …</i> · Nach don't: Grundform: <i>If you don't <b>like</b> …</i></li>
<li>Unregelmäßig: have → <b>had</b>, go → <b>went</b>, know → <b>knew</b> · be → <b>was / were</b></li>
<li>if-Satz <b>vorne</b> → Komma. if-Satz <b>hinten</b> → kein Komma.</li></ul></div>
<div class="box"><h3>Typ 1 oder Typ 2?</h3><div class="tbl"><table><tr><th></th><th>if-Satz</th><th>Hauptsatz</th></tr>
<tr><td><b>Typ 1</b> (wahrscheinlich)</td><td>simple present</td><td>will / can / must + Grundform</td></tr>
<tr><td><b>Typ 2</b> (unwahrscheinlich)</td><td>simple past</td><td>would / could + Grundform</td></tr></table></div><p class="meta">Im Buch: G7 auf S. 196 und G8 auf S. 197.</p></div>
"""
CARDS["a7"] = [
 ["Typ 1: if-Satz?", "<b>simple present</b><br><i>If it rains …</i>"], ["Typ 1: Hauptsatz?", "<b>will / can / must + Grundform</b>"],
 ["Typ 2: if-Satz?", "<b>simple past</b><br><i>If I had …</i>"], ["Typ 2: Hauptsatz?", "<b>would / could + Grundform</b>"],
 ["Wann Typ 2?", "Wenn es <b>unwahrscheinlich</b> oder ausgedacht ist."],
 ["Darf im if-Satz will oder would stehen?", "<b>Nein!</b>"],
 ["I would ___ sad. (be)", "<b>I would be sad.</b> – ohne to!"],
 ["Wie würdest du dich fühlen, wenn du wegziehen müsstest?", "<i>If I had to move far away from my friends, I would be really unhappy.</i>"],
]
QUIZ["a7"] = [
 ["If it ___ this afternoon, we will stay at home.", ["rains", "will rain", "rained", "rain"], WHY1],
 ["If you ___ sports, you can join the band or the choir.", ["don't like", "don't likes", "doesn't like", "won't like"], "Nach don't kommt die Grundform: <b>don't like</b>."],
 ["If Mum says yes, I ___ for a whole week.", ["will stay", "would stay", "stayed", "stays"], WHY1],
 ["If Rhys ___ nice, I'll be happy for Gillian.", ["is", "will be", "was", "be"], "Typ 1: Rhys → <b>is</b>."],
 ["If I ___ to move far away from my friends, I would be really unhappy.", ["had", "have", "would have", "has"], "Typ 2: simple past <b>had</b>."],
 ["If Gillian still lived in London, we ___ each other every day.", ["would see", "will see", "saw", "would saw"], "would + Grundform: <b>would see</b>."],
 ["If I ___ the answer, I would tell you.", ["knew", "know", "knowed", "would know"], "know → <b>knew</b> (unregelmäßig)."],
 ["Welcher Satz ist richtig?", ["If I had more time, I would read more.", "If I would have more time, I would read more.", "If I have more time, I would read more.", "If I had more time, I will read more."], WHY2],
 ["Welcher Satz ist richtig?", ["I would be very sad.", "I would to be very sad.", "I would being very sad.", "I would am very sad."], "Nach would kommt die Grundform <b>ohne to</b>."],
 ["Welcher Satz ist richtig?", ["We will stay at home if it rains.", "We will stay at home, if it rains.", "We will stay at home if it will rain.", "We stay at home if it will rain."], "if-Satz hinten → <b>kein Komma</b>, kein will im if-Satz."],
 ["Typ 1 oder Typ 2? „If I went to the school in the village, I would at least have a friend already.“", ["Typ 2", "Typ 1"], WHY2],
 ["Typ 1 oder Typ 2? „If Mum says yes, I'll stay for a week.“", ["Typ 1", "Typ 2"], WHY1],
 ["Wann benutzt man Typ 2?", ["Wenn die Bedingung unwahrscheinlich oder ausgedacht ist", "Wenn die Bedingung wahrscheinlich ist", "Wenn etwas in der Vergangenheit passiert ist"], "Typ 2 sieht aus wie Vergangenheit, meint aber <b>jetzt oder später</b>."],
]

# ---------- 8 Fehler-Detektiv ----------
FEHLER = [
 ("I would to find some friends.", "I would try to find some friends.", "Nach <b>would</b> kommt die Grundform ohne to."),
 ("I would to be shocked and sad.", "I would be shocked and sad.", "would + Grundform: <b>would be</b>."),
 ("I would to be kind too him.", "I would be kind to him.", "<b>to</b> = zu (zu jemandem) · <b>too</b> = auch, zu viel."),
 ("If you don't likes sports, …", "If you don't like sports, …", "Nach <b>don't</b> kommt die Grundform ohne -s."),
 ("… teachers will help them to go better.", "… teachers will help them get better.", "„besser werden“ = <b>get better</b>. So steht es im Buch (S. 36)."),
 ("much bigger as in the old house", "much bigger than in the old house", "„als“ beim Vergleichen = <b>than</b>."),
 ("the new room from Gillian", "Gillian's new room", "Besitz mit <b>'s</b>."),
 ("Gillian's families new house", "Gillian's family's new house", "Die Familie (eine) besitzt das Haus: <b>family's</b>."),
 ("we were in the cinema, in a cool movie", "we watched a cool film at the cinema", "„in a movie“ heißt: Wir haben im Film mitgespielt. 😄"),
 ("She is horrible.", "She feels horrible.", "<i>She is horrible</i> = Sie ist ein schrecklicher Mensch. Gemeint war: Sie <b>fühlt</b> sich schrecklich."),
 ("Gillian is unfairly.", "Gillian thinks it's unfair. / It's so unfair!", "<i>unfair</i> ist kein Gefühl, sondern sagt, wie etwas ist."),
 ("his friends plays an instrument", "his friend plays (ein Freund) / his friends play (mehrere)", "he / she / it → -s. Mehrere → kein -s."),
 ("Caroline's feels", "Caroline's feelings", "<b>feel</b> ist das Verb, <b>feelings</b> das Nomen (Gefühle)."),
]
SPELLFIX = [("lonly", "lonely"), ("suprised", "surprised"), ("excidet", "excited"), ("dissapointed", "disappointed"), ("angrey", "angry"),
            ("I visitet", "I visited"), ("sciense", "science"), ("subjekt", "subject"), ("adjektives", "adjectives"), ("infinitiv", "infinitive"), ("eccepted", "accepted")]
LESEN["a8"] = """<div class="box merke"><h3>Warum diese Seite?</h3><p>Diese Fehler stehen in deinem Heft. Das ist normal, die machen sehr viele! Aber in der Arbeit kosten sie Punkte. Lern hier die richtige Form.</p></div>
<div class="box"><h3>⚠️ Der wichtigste Punkt für Carolines Tagebuch</h3>
<p>Caroline schreibt über <b>Samstag, 13th August</b>. An dem Tag erzählt Gillian ihr am Telefon die gute Nachricht (Buch S. 38, A10). <b>Der Besuch in Wales ist noch nicht passiert!</b> Caroline freut sich darauf.</p>
<p>❌ <s>We were in the cinema. We played with Toby.</s><br>✅ <i>Gwynn is going to take us to Aberystwyth for some shopping and the cinema. I can't wait to meet Rhys and his dog Toby!</i></p></div>
<div class="box"><h3>Grammatik</h3><div class="tbl"><table><tr><th>❌ falsch</th><th>✅ richtig</th><th>Warum?</th></tr>""" + \
"".join(f"<tr><td><s>{a}</s></td><td><b>{b}</b></td><td>{c}</td></tr>" for a, b, c in FEHLER) + """</table></div></div>
<div class="box"><h3>Rechtschreibung</h3><div class="tbl"><table><tr><th>❌</th><th>✅</th></tr>""" + \
"".join(f"<tr><td><s>{a}</s></td><td><b>{b}</b></td></tr>" for a, b in SPELLFIX) + """</table></div>
<p>Und: Im Englischen ist alles klein außer Namen, Satzanfängen und <b>I</b>. Nomen schreibst du klein: <i>the <b>d</b>og, my <b>f</b>riends</i>.</p></div>
"""
CARDS["a8"] = [[f"Was ist falsch? <i>{a}</i>", f"<b>{b}</b><br>{c}"] for a, b, c in FEHLER[:11]] + [[f"Richtig schreiben: {a}", f"<b>{b}</b>"] for a, b in SPELLFIX[:6]]
QUIZ["a8"] = [
 ["Welcher Satz ist richtig?", ["I would be very sad.", "I would to be very sad.", "I would being very sad.", "I would sad."], "would + Grundform, <b>ohne to</b>."],
 ["Welcher Satz ist richtig?", ["Her new room is much bigger than her old room.", "Her new room is much bigger as her old room.", "Her new room is much more big than her old room.", "Her new room is much biggest than her old room."], "Vergleich: <b>bigger than</b>."],
 ["Welcher Satz ist richtig?", ["We played in Gillian's new room.", "We played in the new room from Gillian.", "We played in the Gillians new room.", "We played in Gillians' new room."], "Besitz: <b>Gillian's</b>."],
 ["Welcher Satz ist richtig?", ["We watched a cool film at the cinema.", "We were in a cool movie in the cinema.", "We looked a cool film in the cinema.", "We saw in the cinema a cool film."], "<b>watch a film</b>. Und die Reihenfolge: Subjekt – Verb – Objekt."],
 ["Gillian fühlt sich schrecklich.", ["Gillian feels horrible.", "Gillian is horrible.", "Gillian feels horribly.", "Gillian horrible feels."], "Nach <b>feel</b> kommt das Adjektiv. <i>She is horrible</i> heißt: Sie ist gemein."],
 ["„Das ist unfair!“", ["It's unfair!", "It's unfairly!", "I'm unfairly!", "Its unfair!"], "<b>It's</b> (= it is) <b>unfair</b>."],
 ["Sein Freund spielt ein Instrument.", ["His friend plays an instrument.", "His friend play an instrument.", "His friends plays an instrument.", "His friend playing an instrument."], "he → <b>plays</b>."],
 ["I would be kind ___ him.", ["to", "too", "two"], "kind <b>to</b> somebody = nett zu jemandem."],
 ["Was passt in Carolines Eintrag für Samstag, 13th August?", ["I can't wait to visit Gillian in Wales!", "Yesterday I visited Gillian in Wales.", "We were in the cinema in Aberystwyth.", "Today we played with Toby."], "Der Besuch kommt <b>erst noch</b> – Caroline freut sich darauf."],
 ["Gwynn hat versprochen, mit uns ins Kino zu gehen. Wie schreibt Caroline das?", ["Gwynn is going to take us to the cinema.", "Gwynn took us to the cinema.", "We were in the cinema.", "Gwynn takes us to the cinema yesterday."], "Das ist ein <b>Plan</b> für später: <b>going to</b> oder <b>will</b>."],
 ["Caroline's ___ (Gefühle)", ["feelings", "feels", "feelinks", "fealings"], "Das Nomen heißt <b>feelings</b>."],
 ["Wie schreibt man „besucht“ (Vergangenheit)?", ["visited", "visitet", "visitted", "visted"], "visit + ed = <b>visited</b>."],
]

# ---------- 9 Hören ----------
HOER = ["Sunday, 29th November", "Dear diary,",
 "What a weekend! I'm on the train home from Edinburgh now, and I'm really tired, but so happy.",
 "Two months ago, my best friend Emma moved to Scotland with her family. I was so sad and lonely. I cried a lot.",
 "But on Friday, Mum and I took the train to Edinburgh to visit her! Emma waited at the station and hugged me tightly.",
 "On Saturday, we walked up to the castle. It was windy and cold, but the view was amazing. After that, we had hot chocolate in a little café.",
 "Emma says her new school is OK, and she has got a new friend called Lily. I felt a bit jealous at first. Silly, I know!",
 "If Emma lived next door, we would see each other every day. But she doesn't. Argh!",
 "Anyway, Emma is going to visit me in the summer holidays. If she comes in July, we'll go to the beach together. Can't wait!"]
LESEN["a9"] = f"""<div class="box merke"><h3>So geht's</h3><ol>
<li>Lies zuerst, <b>worauf</b> du achten sollst (unten).</li>
<li>Tippe unten auf <b>▶</b>. Du hörst Lucys Tagebucheintrag (ca. 1 Minute). Lauter stellen oder Kopfhörer nehmen!</li>
<li>Hör ihn <b>zweimal</b> an. In der Arbeit hörst du den Text meistens auch zweimal.</li>
<li>Mach dann das Quiz. Den Text liest du erst ganz am Ende.</li></ol></div>
<div class="box"><h3>Darauf achtest du</h3><p>Wo ist Lucy? · Wer ist Emma, und wohin ist sie gezogen? · Was haben die beiden gemacht? · Wie war das Wetter? · Wie fühlt sich Lucy? · Was ist für den Sommer geplant?</p></div>
<div class="box"><h3>🎧 Normal</h3><audio controls preload="none" src="lucy.mp3?v={VER}" style="width:100%"></audio>
<h3 style="margin-top:1rem">🐢 Langsamer (zum Üben)</h3><audio controls preload="none" src="lucy-langsam.mp3?v={VER}" style="width:100%"></audio>
<details class="loes"><summary>Text anzeigen (erst nach dem Quiz!)</summary>{ltext(HOER)}</details></div>
"""
CARDS["a9"] = [
 ["Was hilft beim Hören?", "Vorher die <b>Fragen lesen</b> und auf diese Stellen achten."],
 ["Du verstehst ein Wort nicht. Was tun?", "<b>Weiterhören!</b> Du musst nicht jedes Wort verstehen, nur die Antworten auf die Fragen."],
 ["Worauf achtest du bei Gefühlen?", "Auf Wörter wie <b>sad, lonely, happy, jealous</b> – und auf den Ton: <i>Argh! Yay!</i>"],
 ["Worauf achtest du bei Zeiten und Plänen?", "<b>ago, on Friday, in July</b> · <b>going to</b>, <b>will</b>"],
]
QUIZ["a9"] = [
 ["Where is Lucy when she writes her diary entry?", ["on the train home", "at Emma's house", "at school", "in a café"], "<i>I'm on the train home from Edinburgh now.</i>"],
 ["Where does Emma live now?", ["in Scotland (Edinburgh)", "in Wales", "in London", "in Ireland"], "<i>Emma moved to Scotland.</i> Lucy visited her in Edinburgh."],
 ["When did Emma move?", ["two months ago", "two years ago", "last week", "two days ago"], "<i>Two months ago …</i>"],
 ["How did Lucy feel after Emma moved away?", ["sad and lonely", "angry and bored", "happy and excited", "nervous and proud"], "<i>I was so sad and lonely.</i>"],
 ["What did Emma do at the station?", ["She hugged Lucy tightly.", "She cried.", "She bought a ticket.", "She was late."], "<i>Emma … hugged me tightly.</i>"],
 ["What did the girls do on Saturday?", ["They walked up to the castle and had hot chocolate.", "They went to the cinema.", "They went swimming.", "They played football."], "Castle, dann hot chocolate in a café."],
 ["What was the weather like?", ["windy and cold", "sunny and hot", "rainy and warm", "snowy"], "<i>It was windy and cold.</i>"],
 ["Who is Lily?", ["Emma's new friend", "Emma's sister", "Lucy's mum", "Emma's teacher"], "<i>… a new friend called Lily.</i>"],
 ["How did Lucy feel about Lily at first?", ["a bit jealous", "very angry", "scared", "bored"], "<i>I felt a bit jealous at first.</i>"],
 ["When is Emma going to visit Lucy?", ["in the summer holidays", "at Christmas", "next weekend", "never"], "<i>… in the summer holidays.</i>"],
 ["What will they do if Emma comes in July?", ["go to the beach", "go to the castle", "go to the cinema", "have hot chocolate"], "<i>If she comes in July, we'll go to the beach.</i>"],
 ["„If Emma lived next door, we would see each other every day.“ Welcher Typ?", ["Typ 2", "Typ 1"], WHY2],
]

# ---------- 10 Lesen ----------
BEN = ["Thursday, 3rd December", "Dear diary,",
 "Ugh, what a week! Three months ago, we moved from busy Manchester to a tiny",
 "village in the north of Wales. Mum loves it here, but I don't. There's no cinema,",
 "no skate park, and the bus to town only comes twice a day. How boring is that?",
 "At my new school, a lot of kids speak Welsh in the breaks, and I don't understand",
 "a word. I usually sit alone at lunch and wait nervously for the bell. I feel so lonely!",
 "But today something surprising happened. A girl called Megan sat down next to me",
 "and asked me about my football shirt. She's mad about football, too!",
 "We talked and laughed for the whole lunch break. She even taught me three Welsh words.",
 "Tomorrow, after school, she's going to show me the farm where she lives. They've got",
 "four horses and a very old dog. If her mum says yes, I'll stay for dinner.",
 "If I still lived in Manchester, I would see my old friends every day. But maybe this",
 "village isn't so bad after all. Fingers crossed!"]
LESEN["a10"] = f"""<div class="box merke"><h3>So liest du einen Text in der Arbeit</h3><ol>
<li><b>Überfliegen</b>: Wer schreibt? Worum geht es?</li>
<li><b>Fragen lesen</b>, dann die Stellen im Text suchen.</li>
<li><b>Beweis</b> (evidence) angeben: die Zeile, in der die Antwort steht.</li></ol></div>
<div class="box"><h3>Ben's diary</h3>{ltext(BEN)}</div>
<p class="hint">Im Quiz steht bei jeder Antwort die Zeile, in der der Beweis steht. Scroll ruhig nach oben und schau nach.</p>
"""
CARDS["a10"] = [
 ["Was heißt „Give evidence from the text“?", "Gib einen <b>Beweis</b> aus dem Text an: die Zeile oder ein kurzes Zitat."],
 ["Was heißt „true or false“?", "<b>richtig oder falsch</b>"], ["Was heißt „scan the text“?", "Den Text nach einer bestimmten Information <b>absuchen</b>."],
 ["Was heißt „Fingers crossed!“?", "<b>Daumen drücken!</b>"],
]
QUIZ["a10"] = [
 ["Where did Ben live before?", ["in Manchester", "in a tiny village", "in London", "on a farm"], "Zeile 3: <i>we moved from busy Manchester</i>."],
 ["What does Ben think about the village at first?", ["It's boring.", "It's exciting.", "It's too busy.", "It's beautiful."], "Zeile 4–5: no cinema, no skate park … <i>How boring is that?</i>"],
 ["True or false? Ben's mum doesn't like the village.", ["false", "true"], "Zeile 4: <i>Mum loves it here.</i>"],
 ["How often does the bus to town come?", ["twice a day", "every hour", "once a week", "never"], "Zeile 5: <i>only comes twice a day</i>."],
 ["Why does Ben feel lonely at school?", ["He sits alone at lunch and doesn't understand Welsh.", "He has too many friends.", "The teachers are unfriendly.", "He doesn't like football."], "Zeile 6–7."],
 ["Which word in line 7 is an adverb of manner?", ["nervously", "lonely", "usually", "alone"], "Zeile 7: <i>wait <b>nervously</b></i> – wie wartet er? <i>lonely</i> ist ein Adjektiv."],
 ["What is Megan mad about?", ["football", "horses", "the cinema", "Manchester"], "Zeile 9: <i>She's mad about football, too!</i>"],
 ["What did Megan teach Ben?", ["three Welsh words", "how to ride a horse", "a song", "football tricks"], "Zeile 10."],
 ["What is Ben going to do tomorrow?", ["visit Megan's farm after school", "go back to Manchester", "go to the cinema", "play football with his old friends"], "Zeile 11: <i>she's going to show me the farm</i>."],
 ["Will Ben stay for dinner?", ["Only if Megan's mum says yes.", "Yes, definitely.", "No, never.", "Only if it rains."], "Zeile 12: <i>If her mum says yes, I'll stay for dinner.</i> (Typ 1)"],
 ["Which sentence is an if-clause type 2?", ["If I still lived in Manchester, I would see my old friends every day.", "If her mum says yes, I'll stay for dinner.", "How boring is that?", "She's mad about football, too!"], "Zeile 13: <b>lived</b> + <b>would see</b>."],
 ["How does Ben feel at the end?", ["more hopeful", "still very angry", "bored", "scared"], "Zeile 13–14: <i>maybe this village isn't so bad after all. Fingers crossed!</i>"],
 ["„How boring is that?“ (Zeile 5) is …", ["a rhetorical question", "a question to his mum", "an if-clause", "an incomplete sentence"], "Ben erwartet keine Antwort: eine <b>rhetorische Frage</b>."],
]

# ---------- 11 Schreibwerkstatt ----------
MUSTER_C = [
 ("Saturday, 13th August", "Datum"), ("Dear diary,", "Anrede"),
 ("Best news ever!!! Gillian called this afternoon: I can visit her in Wales! Yay!", "Einstieg mit Gefühl"),
 ("To be honest, the morning was pretty boring. I went to Camden Market with Mum, but without Gillian it just wasn't the same.", "was heute passiert ist"),
 ("I miss her so much! Why did she have to move to a tiny village miles away from London? It's so unfair!", "Gefühl + rhetorische Frage"),
 ("Poor Gillian! Everything is new for her, and next week she's got an interview with the head teacher at St Bernard's College.", "was du über Gillian weißt"),
 ("If I had to move far away from my friends, I would be really unhappy and lonely.", "if Typ 2"),
 ("But now I've got something to look forward to! It was Gwynn's idea, and he's going to pay for my train ticket. How generous is that?", "Plan + Ausruf"),
 ("When I heard the news, I danced happily around my room.", "when + Adverb"),
 ("Gwynn is going to take us to Aberystwyth for some shopping and the cinema. I'm super excited, but I'm also a bit nervous because I've never been to Wales.", "Zukunft + Gefühl mit Grund"),
 ("I'm curious about Rhys, the boy from next door. He's got a dog called Toby. If Rhys is nice, I'll be really happy for Gillian.", "if Typ 1"),
 ("I must ask Mum when I can go. And I mustn't forget my camera!", "Modalverben"),
 ("What a day! I'm sure we'll have so much fun. Can't wait! Good night!", "Schluss"),
]
FAKTEN = """<div class="box"><h3>Was du über die Figuren weißt (Buch S. 36 und 38)</h3><ul>
<li><b>Gillian</b> ist mit ihrer Mum zu <b>Gwynn</b> in ein kleines Dorf in <b>Wales</b> gezogen. Es gibt ein <b>neues Baby</b>.</li>
<li>Gillian vermisst <b>London</b>, ihre Freunde und ihre alte Schule. Sie findet das Dorf langweilig.</li>
<li>Sie soll vielleicht auf das Internat <b>St Bernard's College</b>. Nächste Woche hat sie ein <b>interview</b> mit dem head teacher und ist nervös.</li>
<li><b>Rhys</b> wohnt nebenan (next door). Er hat einen Hund, <b>Toby</b>, spielt <b>Rugby</b> statt Fußball und ist zwei Jahre älter. Er will Gillian beim Vorbereiten helfen.</li>
<li><b>Samstag, 13th August</b>: Gillian erzählt Caroline, dass sie zu Besuch kommen darf. Caroline ist <b>thrilled</b>.</li>
<li>Es war <b>Gwynns Idee</b>, er <b>bezahlt das Zugticket</b>. Er hat versprochen, mit den Mädchen nach <b>Aberystwyth</b> zum Shoppen und ins Kino zu fahren.</li>
</ul></div>"""
BAUSTEINE = """<div class="box"><h3>Satz-Bausteine für Caroline</h3><div class="tbl"><table>
<tr><th>Teil</th><th>Bausteine</th></tr>
<tr><td>Einstieg</td><td><i>Best news ever!!! · You'll never guess what happened! · What a day!</i></td></tr>
<tr><td>Gillian zieht weg</td><td><i>I still can't believe that Gillian lives in Wales now. · I feel so lonely without her. · It's so unfair!</i></td></tr>
<tr><td>Wenn ich wegziehen müsste (Typ 2)</td><td><i>If I had to move far away from my friends, I would be miserable. · If Gillian still lived in Camden, we would see each other every day.</i></td></tr>
<tr><td>Besuch bald</td><td><i>I'm super excited! · I'm a bit nervous because … · Gwynn is going to take us to … · Can't wait!</i></td></tr>
<tr><td>Typ 1</td><td><i>If Mum says yes, I'll stay for a whole week. · If Rhys is nice, I'll be happy for Gillian.</i></td></tr>
<tr><td>Was ich am Samstag gemacht habe</td><td><i>This morning I … · Then Gillian called me. · After that, I …</i></td></tr>
<tr><td>Schluss</td><td><i>All in all, it was a brilliant day. · I'm so tired now, but so happy. Good night!</i></td></tr>
</table></div></div>"""
MANUELL = [
 ("m1", "Mein erster Satz zeigt, wie ich mich fühle."),
 ("m2", "Ich schreibe nicht nur, was passiert ist, sondern auch, was ich denke und fühle – und warum."),
 ("m3", "Ich schreibe als die Figur (I = Caroline) und benutze, was ich über sie und Gillian weiß."),
 ("m4", "Was heute passiert ist: simple past. Was noch kommt: will / going to / can't wait."),
 ("m5", "Mein Schluss sagt, wie der Tag insgesamt war."),
 ("m6", "Ich habe meinen Text Wort für Wort auf Fehler geprüft (Gefühlswörter, I groß, 's, than)."),
]
def muster(rows):
    return '<div class="diaryex">' + "".join(ex(t, n) for t, n in rows) + "</div>"
LESEN["a11"] = f"""<div class="box merke"><h3>Die Aufgabe (Buch S. 38, A12)</h3>
<p><b>Write Caroline's diary entry for Saturday.</b></p><ul>
<li>Write what you think about Gillian moving away.</li>
<li>Describe how you would feel if you had to move far away from your friends.</li>
<li>Say how you feel about visiting your friend in Wales soon.</li>
<li>Write about what you did on Saturday.</li></ul>
<p>In der Arbeit kann auch eine andere Figur kommen, zum Beispiel <b>Rhys</b>. Das übst du im Probe-Test.</p></div>
{FAKTEN}
{BAUSTEINE}
"""
SCHREIB = """<h2 class="part"><span class="num">2</span> Selbst schreiben</h2>
<p class="hint">Schreib deinen Eintrag hier hinein, so wie in der Arbeit. Dein Text wird auf diesem iPad gespeichert. Tippe dann auf <b>„Prüfen“</b>: Der Prüfer schaut, ob alle Bausteine drin sind, und findet manche typischen Fehler.</p>
<textarea id="diary" rows="16" spellcheck="false" autocapitalize="sentences" placeholder="Saturday, 13th August&#10;Dear diary,&#10;…"></textarea>
<div class="row"><button class="btn" id="diary-check">Prüfen</button><button class="btn ghost small" id="diary-clear">Text löschen</button><span class="meta" id="diary-wc"></span></div>
<div id="diary-res" aria-live="polite"></div>
<div class="box" id="diary-man"><h3>Das prüfst du selbst</h3>""" + "".join(
    f'<label class="chkl"><input type="checkbox" id="{i}"> {t}</label>' for i, t in MANUELL) + """</div>
<h2 class="part"><span class="num">3</span> Ein Beispiel ansehen</h2>
<p class="hint">Erst selbst schreiben, dann vergleichen! Die grauen Etiketten zeigen, welcher Baustein das ist.</p>
<details class="loes"><summary>Beispiel: Caroline's diary entry</summary>""" + muster(MUSTER_C) + """</details>
<h2 class="part"><span class="num">4</span> Quiz: Was weißt du über die Geschichte?</h2>
<p class="hint">Tippe auf die richtige Antwort.</p>
<div id="quiz"></div>
"""
CARDS["a11"] = [
 ["Für welchen Tag schreibt Caroline?", "<b>Saturday, 13th August</b> – der Tag, an dem Gillian ihr die gute Nachricht erzählt."],
 ["Ist Caroline am Samstag schon in Wales?", "<b>Nein!</b> Der Besuch kommt erst noch."],
 ["Wessen Idee war der Besuch?", "<b>Gwynn's</b> – er bezahlt auch das Zugticket."],
 ["Wohin will Gwynn mit den Mädchen?", "Nach <b>Aberystwyth</b>: shopping and the cinema."],
 ["Warum ist Gillian nervös?", "Sie hat nächste Woche ein <b>interview</b> mit dem head teacher von <b>St Bernard's College</b>."],
 ["Wer ist Rhys?", "Gillians Nachbar (next door), zwei Jahre älter, Hund <b>Toby</b>, spielt <b>rugby</b>."],
]
QUIZ["a11"] = [
 ["Für welchen Tag schreibt Caroline ihren Eintrag?", ["Saturday, 13th August – den Tag mit der guten Nachricht", "Den Tag nach ihrem Besuch in Wales", "Friday, 12th August", "Christmas Day"], "Buch S. 38: Gillians Eintrag vom Samstag, 13th August, und A12: <i>diary entry for Saturday</i>."],
 ["Ist Caroline an diesem Samstag schon in Wales?", ["Nein, der Besuch kommt erst noch.", "Ja, sie ist schon da."], "A12: <i>how you feel about visiting your friend in Wales <b>soon</b></i>."],
 ["Whose idea was it that Caroline can visit?", ["Gwynn's", "Rhys's", "Caroline's mum's", "the head teacher's"], "A10, Zeile 3."],
 ["Who is going to pay for Caroline's train ticket?", ["Gwynn", "Gillian", "Caroline", "Rhys"], "A10, Zeile 3–4. <i>How generous is that?</i>"],
 ["Where is Gwynn going to take the girls?", ["to Aberystwyth for shopping and the cinema", "to London", "to St Bernard's College", "to a rugby match"], "A10, Zeile 6–8."],
 ["How did Caroline feel when Gillian told her the news?", ["She was thrilled.", "She was angry.", "She was bored.", "She was disappointed."], "A10, Zeile 2."],
 ["Why is Gillian nervous?", ["She's going to have an interview with the head teacher at St Bernard's.", "She has to play rugby.", "She lost her dog.", "Caroline can't come."], "A10, Zeile 9–11."],
 ["Who is Rhys?", ["Gillian's neighbour – he lives next door and has a dog called Toby", "Gillian's brother", "Caroline's cousin", "a teacher at St Bernard's"], "A6, Zeile 14–18."],
 ["Which sport does Rhys play?", ["rugby", "football", "hockey", "tennis"], "A6, Zeile 18: <i>Rhys isn't into football, but plays rugby.</i>"],
 ["What does Gillian miss?", ["her friends, her old school and London", "her dog", "her brother", "the village"], "A6, Zeile 6 und 12."],
 ["Welcher Satz passt in Carolines Eintrag?", ["I can't wait to visit Gillian in Wales!", "Yesterday I visited Gillian in Wales.", "Gillian visited me in London today.", "We were in the cinema in Aberystwyth."], "Der Besuch kommt <b>erst noch</b>."],
]

# ---------- Probe-Klassenarbeit ----------
JACK = ["Wednesday, 2nd December", "Dear diary,",
 "You'll never guess what happened today! Our class went on a trip to the Natural History",
 "Museum in London. I was so excited that I couldn't sleep last night.",
 "On the bus, I sat next to Leo. He's the new boy in our class, and he usually doesn't",
 "talk much. At first it was a bit awkward, but then we started talking about dinosaurs.",
 "He knows everything about them! In the museum, we stood in front of a huge skeleton,",
 "and Leo explained every bone to me. Our teacher, Mr Hall, listened carefully and",
 "said, “Leo, you could be a museum guide!” Leo went red, but he smiled proudly.",
 "On the way home, Leo told me that he misses his old school in Bristol. Poor Leo!",
 "If I had to change schools, I would be really nervous, too.",
 "Next Saturday, we're going to watch a film about dinosaurs together. If it's good,",
 "we'll watch the second part, too. I think I've found a new friend. Yay!"]
MUSTER_R = [
 ("Saturday, 13th August", "Datum"), ("Dear diary,", "Anrede"),
 ("What a busy day! My brother took me to rugby training this morning, and we won our practice match. Yay!", "Einstieg + was passiert ist"),
 ("In the afternoon, I took Toby for a walk and met Gillian, the new girl from next door. She was back from St Bernard's College. She looked tired, but she was in a really good mood because her best friend Caroline can visit her soon.", "was du über Gillian weißt"),
 ("I feel a bit sorry for Gillian. She doesn't know anybody here, and I think she misses London a lot.", "Gefühl + Grund"),
 ("If I had to move far away from my friends, I would be miserable, too.", "if Typ 2"),
 ("Next week Gillian has got an interview with the head teacher at St Bernard's, and she's really nervous. So I offered to help her prepare.", "St Bernard's + so"),
 ("I think St Bernard's is OK, but I'm happy at our village school. Why does everybody want to go to a boarding school?", "Meinung + rhetorische Frage"),
 ("Toby really likes her – he jumped happily around her all the time.", "Adverb"),
 ("If Caroline comes soon, I'll show them the village. It isn't boring at all! I must think of some cool places.", "if Typ 1 + Modalverb"),
 ("All in all, a good day. Time for bed now. Good night!", "Schluss"),
]
def probe():
    b = '<div class="box">\n<h2>Probe-Klassenarbeit Englisch: Theme 2</h2>\n<p class="meta">Zeit: 45 Minuten · Teil I: Lesen · Teil II: Schreiben · Das Hören übst du auf Seite 9.</p>\n'
    b += '<h3>Teil I: Reading – Jack\'s diary</h3>' + ltext(JACK)
    tf = [("The class went to a museum in London.", "right (l. 3–4)"),
          ("Jack slept very well the night before.", "wrong – he couldn't sleep because he was so excited (l. 4)"),
          ("Leo usually talks a lot.", "wrong – he usually doesn't talk much (l. 5–6)"),
          ("Leo knows a lot about dinosaurs.", "right (l. 7)"),
          ("Leo's old school is in Bristol.", "right (l. 10)")]
    b += task(1, "Right or wrong? Correct the wrong sentences and give the line.",
              "<p>" + "<br>".join(f"{chr(97+i)}) {s}" for i, (s, _) in enumerate(tf)) + "</p>",
              "<br>".join(f"{chr(97+i)}) {a}" for i, (_, a) in enumerate(tf)), 4)
    qs = [("Why was the start of the bus trip awkward?", "Because Leo is new and usually doesn't talk much. (l. 5–6)"),
          ("What did Mr Hall say about Leo?", "He said that Leo could be a museum guide. (l. 9)"),
          ("How did Leo feel when Mr Hall said that?", "He was embarrassed (he went red), but he was also proud (he smiled proudly). (l. 9)"),
          ("What are Jack and Leo going to do next Saturday?", "They're going to watch a film about dinosaurs together. (l. 12)")]
    b += task(2, "Answer the questions in English.",
              "<p>" + "<br>".join(f"{chr(97+i)}) {s}" for i, (s, _) in enumerate(qs)) + "</p>",
              "<br>".join(f"{chr(97+i)}) {a}" for i, (_, a) in enumerate(qs)), 5)
    b += task(3, "Find in the text:", "<p>a) two adverbs of manner<br>b) an if-clause type 2<br>c) an if-clause type 1<br>d) two exclamations or incomplete sentences<br>e) a modal verb</p>",
              "a) carefully (l. 8), proudly (l. 9)<br>b) If I had to change schools, I would be really nervous, too. (l. 11)<br>c) If it's good, we'll watch the second part, too. (l. 12–13)<br>d) z. B. Poor Leo! (l. 10) · Yay! (l. 13) · He knows everything about them! (l. 7)<br>e) could (l. 9) oder couldn't (l. 4)", 4)
    b += '<h3>Teil II: Writing</h3>'
    b += task(4, "Write Rhys's diary entry for Saturday, 13th August.",
              "<ul><li>Write about how you feel about Gillian, your new neighbour.</li><li>Describe how you would feel if you had to move far away from your friends.</li>"
              "<li>Say what you think of St Bernard's College and of Gillian's interview with the head teacher.</li><li>Write about what you did on Saturday.</li></ul>"
              "<p class=\"meta\">Denk an: Datum · Dear diary · Gefühle (adjectives + adverbs) · connectives · if Typ 1 und Typ 2 · modal verbs · Ausrufe und unvollständige Sätze · locker · Schluss</p>",
              "<b>Beispiel (es gibt viele richtige Lösungen):</b>" + muster(MUSTER_R), 18)
    return b + "</div>"

# ---------- Merkzettel ----------
def merkzettel():
    return """<h1>Merkzettel: Tagebucheintrag</h1>
<p class="noprint"><button class="btn" data-print="0">Drucken</button></p>
<div class="merk">
<div class="box"><h3>Bauplan</h3><ol><li><b>Datum</b>: Saturday, 13th August</li><li><b>Dear diary,</b></li><li><b>Einstieg</b> mit Gefühl: What a day! · You'll never guess what happened!</li>
<li><b>Hauptteil</b>: was passiert ist + was ich denke und fühle + warum</li><li><b>Schluss</b>: All in all, it was … · Good night!</li></ol>
<p>Zeiten: passiert → <b>simple past</b> · jetzt → <b>present</b> · kommt noch → <b>will / going to</b></p></div>
<div class="box"><h3>if-Sätze</h3><p><b>Typ 1</b>: If + present, will + Grundform<br><i>If Mum says yes, I'll stay for a week.</i></p>
<p><b>Typ 2</b>: If + past, would + Grundform<br><i>If I had to move far away, I would be miserable.</i></p><p>Kein will/would im if-Satz · <b>would be</b>, nie <s>would to be</s></p></div>
<div class="box"><h3>Gefühle</h3><p>😊 happy · glad · excited · thrilled · relieved · proud · surprised · optimistic · grateful<br>
😟 sad · lonely · nervous · worried · disappointed · frustrated · angry · upset · miserable · embarrassed · bored</p>
<p>so / really / super · a bit · I'm bored (nicht boring!)</p></div>
<div class="box"><h3>Adverbs of manner</h3><p>happily · sadly · badly · nervously · excitedly · carefully · loudly · terribly · fantastically · good → <b>well</b> · fast · hard<br>Stellung: nach dem Verb / nach dem Objekt<br>Nach look, sound, smell, taste, feel, be: Adjektiv! <i>Gillian feels terrible.</i></p></div>
<div class="box"><h3>Connectives</h3><p>and · but · because · so · first · then · after that · later · finally · when · while · although<br><b>than</b> = als (bigger than) · <b>then</b> = dann</p></div>
<div class="box"><h3>Modal verbs</h3><p>can / can't · could · must · <b>mustn't = darf nicht</b> · have to · <b>don't have to = muss nicht</b> · should · may · might<br>Danach: Grundform ohne to</p></div>
<div class="box"><h3>Locker schreiben</h3><p>I'm · can't · don't · it's · won't · I'll · Yay! · Argh! · Wow! · super<br>What a day! · How cool! · How generous is that?<br>Can't wait! · So excited! · Best day ever!</p></div>
</div>
"""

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
<script src="app.js?v={ver}"></script>{extra}
</body>
</html>
"""

EXTRA_CSS = """
/* Englisch: Tagebuch */
.ex{margin:.25rem 0}.lbl{display:inline-block;font-size:.75rem;font-weight:700;color:var(--muted);background:var(--violetbg);border-radius:4px;padding:0 .35rem;font-style:normal}
.diaryex{border-left:4px solid var(--violet);padding-left:.8rem}
ol.plan li{margin:.5rem 0}
ul.tick{list-style:none;padding-left:0}ul.tick li::before{content:"☐ ";font-weight:700;color:var(--violet)}
.ltext{font-size:1rem}.ltext p{margin:0;padding-left:2.2rem;position:relative}
.ln{position:absolute;left:0;width:1.7rem;text-align:right;color:var(--muted);font-size:.8rem;top:.2rem}
textarea#diary{width:100%;font:17px/1.6 "Atkinson Hyperlegible",system-ui,sans-serif;padding:.8rem;border:2px solid var(--line);border-radius:10px;background:var(--surface);color:var(--ink);-webkit-appearance:none}
textarea#diary:focus{outline:3px solid var(--violet);outline-offset:1px}
ul.chk{list-style:none;padding-left:0}ul.chk li{margin:.35rem 0}ul.chk li.n{color:var(--bad)}
.chkl{display:flex;gap:.6rem;align-items:flex-start;margin:.55rem 0;cursor:pointer}.chkl input{width:1.4rem;height:1.4rem;flex:none;margin-top:.15rem}
details.loes summary{cursor:pointer;font-weight:700;color:var(--violet);padding:.4rem 0}
.oldlist{margin-top:2rem}
@media print{.merk .box{break-inside:avoid;margin-bottom:.4rem;padding:.5rem .7rem}.merk{font-size:.85rem}.merk h3{margin:0 0 .2rem}.merk p{margin:.2rem 0}}
"""

def nav(cur):
    items = [("../index.html", "← Fächer", None), ("index.html", "🏠 Start", "start")]
    items += [(s["file"], s["nav"], s["id"]) for s in STEPS]
    items.append(("merkzettel.html", "📝 Merkzettel", "merk"))
    return "\n".join(f'  <a href="{h}"{" aria-current=\"page\"" if i == cur else ""}>{t}</a>' for h, t, i in items)

def page(pid, title, body, extra=False):
    x = f'\n<script src="extra.js?v={VER}"></script>' if extra else ""
    return HEAD.format(title=title, pid=pid, nav=nav(pid), ver=VER) + body + FOOT.format(ver=VER, extra=x)

def nextbtn(i):
    s = STEPS[i]
    if i + 1 < len(STEPS):
        n = STEPS[i + 1]
        return f'<a class="btn big noprint" data-finish="{s["id"]}" href="{n["file"]}">Fertig ✓ – weiter zu {n["nav"]} →</a>'
    return f'<a class="btn big noprint" data-finish="{s["id"]}" href="index.html">Fertig ✓ – zurück zum Start</a>'

def part(n, name, hint):
    return f'<h2 class="part"><span class="num">{n}</span> {name}</h2>\n<p class="hint">{hint}</p>\n'

def task(n, q, body, sol, lines=0):
    l = '<div class="lines"></div>' * lines
    return f'<div class="task"><h3>{n}. {q}</h3>{body}{l}<div class="sol">{sol}</div></div>\n'

def write(name, text):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(text)

def sketchnote(fach, key):
    """Sketchnote vom Test am 30.11.: Bild und PDF aus _build/sketchnotes/ ins Fach kopieren."""
    import shutil
    src = os.path.join(ROOT, "_build", "sketchnotes")
    shutil.copy(os.path.join(src, key + ".png"), os.path.join(OUT, "sketchnote.png"))
    shutil.copy(os.path.join(src, key + ".pdf"), os.path.join(OUT, "sketchnote.pdf"))
    b = '<h1>Sketchnote: Vokabeln und if-Sätze (Test 30.11.)</h1>\n'
    b += '<p class="hint">Hier siehst du das Thema vom letzten Test auf einer Seite. Tippe auf das Bild, um es groß zu sehen.</p>\n'
    b += f'<p class="noprint"><a class="btn" href="sketchnote.pdf?v={VER}">PDF zum Ausdrucken</a></p>\n'
    b += f'<a href="sketchnote.png?v={VER}"><img src="sketchnote.png?v={VER}" alt="Sketchnote {fach}: Vokabeln und if-Sätze" style="display:block;width:100%;height:auto;border:1px solid #ccc;border-radius:12px"></a>\n'
    write("sketchnote.html", page("sketch", "Sketchnote", b))

def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):  # alte Englisch-Dateien entfernen
        os.remove(os.path.join(OUT, f))
    # Start
    b = '<h1>Englisch</h1>\n<p class="sub">Nachschreiben am Montag, 14.12. · Teil I: Hören und Lesen · Teil II: Schreiben (diary entry)</p>\n'
    b += '<div class="box merke"><h3>So lernst du</h3><p>Mach die Themen <b>der Reihe nach</b>. Jedes Thema ist eine eigene Seite: erst lesen, dann Karten, dann Quiz. Unten tippst du auf <b>„Fertig ✓“</b>.</p>'
    b += '<p><b>Wenig Zeit?</b> Dann mach unbedingt <b>1 Aufbau</b>, <b>7 if-Sätze</b>, <b>8 Fehler</b> und <b>11 Schreiben</b>.</p><p class="meta" id="st-left"></p></div>\n'
    for i, s in enumerate(STEPS):
        b += f'<a class="step" data-step="{s["id"]}" href="{s["file"]}"><span class="num">{i+1}</span><span class="stxt"><b>{s["title"]}</b><span class="meta"> · {s["dur"]}</span><br><span class="meta">{s["desc"]}</span></span></a>\n'
    b += '<a class="step extra" href="merkzettel.html"><span class="num">📝</span><span class="stxt"><b>Merkzettel: alles auf einen Blick</b><br><span class="meta">Zum Ausdrucken und für den Abend vor der Arbeit.</span></span></a>\n'
    b += '<div class="box" id="st-all" hidden><h3>🎉 Super, alles geschafft!</h3><p>Du bist gut vorbereitet. Am Abend vor der Arbeit: Merkzettel lesen und das große Quiz nochmal machen.</p></div>\n'
    b += '<p><button class="btn ghost small" id="st-reset">Alle Haken löschen</button></p>'
    b += '<div class="oldlist"><h2 class="part" style="font-size:1.15rem">Zum Wiederholen: Test vom 30.11.</h2>'
    for s in OLD:
        b += f'<a class="step extra" href="{s["file"]}"><span class="num">↺</span><span class="stxt"><b>{s["title"]}</b></span></a>\n'
    b += '<a class="step extra" href="sketchnote.html"><span class="num">🗺️</span><span class="stxt"><b>Sketchnote: Vokabeln und if-Sätze</b></span></a></div>\n'
    write("index.html", page("start", "Start", b))
    # Themen
    for i, s in enumerate(TOPICS):
        t = s["id"]
        b = f'<p class="crumb">Thema {i+1} von {len(TOPICS)}</p>\n<h1>{s["title"]}</h1>\n'
        if t == "a11":
            b += part(1, "Lesen", "Lies zuerst die Aufgabe und was du über die Figuren weißt.") + LESEN[t] + SCHREIB
        else:
            b += part(1, "Lesen" if t != "a9" else "Hören", "Lies alles einmal in Ruhe durch." if t != "a9" else "Hör dir den Text zweimal an.") + LESEN[t]
            b += part(2, "Karten", "Überleg dir die Antwort. Dann tippe auf die Karte.") + '<div id="cards"></div>\n'
            b += part(3, "Quiz", "Tippe auf die richtige Antwort.") + '<div id="quiz"></div>\n'
        b += nextbtn(i)
        write(s["file"], page(t, s["title"], b, extra=t == "a11"))
    # Großes Quiz
    b = '<h1>Großes Quiz</h1>\n<p class="hint">Jedes Mal kommen 30 zufällige Fragen aus allen Themen. Ziel: höchstens 5 Fehler. Danach einfach nochmal – es kommen andere Fragen.</p>\n<div id="quiz"></div>\n' + nextbtn(len(TOPICS))
    write("gemischt.html", page("gem", "Großes Quiz", b))
    # Probe
    tools = '<div class="row noprint"><button class="btn ghost" data-sol>Lösungen zeigen</button><button class="btn" data-print="0">Drucken</button><button class="btn ghost" data-print="1">Mit Lösungen drucken</button></div>\n'
    b = '<p class="hint noprint">So geht\'s: Drucke den Test aus oder schreib auf Papier. Nimm dir 45 Minuten. Erst danach tippst du auf „Lösungen zeigen“ und vergleichst.</p>\n' + tools + probe() + "\n" + nextbtn(len(STEPS) - 1)
    write("probe.html", page("probe", "Probe-Klassenarbeit", b))
    # Merkzettel
    write("merkzettel.html", page("merk", "Merkzettel", merkzettel()))
    # Wiederholung Test 30.11.
    for s in OLD:
        t = s["id"]
        b = f'<p class="crumb">Wiederholung: Test vom 30.11.</p>\n<h1>{s["title"]}</h1>\n'
        b += part(1, "Lesen", "Lies alles einmal in Ruhe durch.") + LESEN[t]
        b += part(2, "Karten", "Überleg dir die Antwort. Dann tippe auf die Karte.") + '<div id="cards"></div>\n'
        b += part(3, "Quiz", "Tippe auf die richtige Antwort.") + '<div id="quiz"></div>\n'
        b += '<a class="btn big noprint" href="index.html">Zurück zum Start</a>'
        write(s["file"], page(t, s["title"], b))
    sketchnote("Englisch", "englisch")
    # Skripte
    js = open(os.path.join(ROOT, "_build", "app.src.js"), encoding="utf-8").read()
    js = js.replace('"chem-', '"engl-ka-')  # eigene Speicher-Schlüssel für diese Klassenarbeit
    old = 'const list=page==="gem"?D.topics.flatMap(t=>D.quiz[t]):D.quiz[page]'
    assert old in js
    js = js.replace(old, 'const list=page==="gem"?shuffle(D.topics.flatMap(t=>D.quiz[t])).slice(0,30):D.quiz[page]')
    data = dict(cards=CARDS, quiz=QUIZ, steps=[s["id"] for s in STEPS], topics=[s["id"] for s in TOPICS])
    write("app.js", js.replace("__DATA__", json.dumps(data, ensure_ascii=False)))
    import shutil
    for a in ("lucy.mp3", "lucy-langsam.mp3"):
        shutil.copy(os.path.join(ROOT, "_build", "audio", a), os.path.join(OUT, a))
    write("extra.js", open(os.path.join(ROOT, "_build", "englisch.extra.js"), encoding="utf-8").read())
    write("app.css", open(os.path.join(ROOT, "_build", "app.css"), encoding="utf-8").read() + EXTRA_CSS)
    print("gebaut:", sorted(os.listdir(OUT)))

if __name__ == "__main__":
    main()
