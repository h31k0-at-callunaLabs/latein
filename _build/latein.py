#!/usr/bin/env python3
"""Baut die Latein-Seiten (Lektion 13, Lateinarbeit Nr. 2 am 10.12.2026) nach ../latein/.
Eine Seite pro Thema, gemeinsame Bausteine aus app.src.js + app.css, Formen-Trainer in latein.extra.js.
Aufruf: python3 _build/latein.py"""
import json, os, random, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from latein_formen import P, WERDEN, KONJ, VERBEN, IRR, forms, html_mark, info, stamm, ALLE, _check

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "latein")
VER = "1"
ARBEIT = "Donnerstag, 10.12."

TOPICS = [
 dict(id="l1", file="vokabeln.html", nav="Checkliste", title="Vokabeln: die Checkliste", dur="10 Minuten", desc="labor, pūnīre, sinere, hostis … und die Verben aus dem Text."),
 dict(id="lv", file="vokabeln-13.html", nav="Vokabeln L13", title="Vokabeln: Lektion 13 (S. 174)", dur="20 Minuten", desc="Alle neuen Wörter aus dem Buch, von post bis cēdere."),
 dict(id="l2", file="gespenst.html", nav="Gespenst", title="Das Futur, Teil 1: das Gespenst (bo, bi, bu)", dur="15 Minuten", desc="a- und e-Konjugation: rogābō, vidēbis …"),
 dict(id="l3", file="kamel.html", nav="Kamel", title="Das Futur, Teil 2: das Kamel (am, ē, e)", dur="15 Minuten", desc="i-, gemischte und konsonantische Konjugation: audiam, capiēs, quaeret …"),
 dict(id="l4", file="esse.html", nav="esse, posse, īre", title="Futur von esse, posse und īre", dur="10 Minuten", desc="erō, poterō, ībō – und adesse, adīre."),
 dict(id="l5", file="achtung.html", nav="Achtung!", title="Präsens, Imperfekt oder Futur?", dur="15 Minuten", desc="Die gemeinen Verwechslungen: vidēs, quaeret, erat …"),
 dict(id="l6", file="uebersetzen.html", nav="Übersetzen", title="Futur übersetzen (T7 und T8)", dur="10 Minuten", desc="werden + Infinitiv, mox, und futūra = die Zukunft."),
 dict(id="l7", file="aeneas.html", nav="Aeneas", title="Aeneas in Italien (Sachinfo S. 96)", dur="15 Minuten", desc="Unterwelt, Lavinia, Turnus – und warum Aeneas für Rom so wichtig ist."),
 dict(id="l8", file="ipse.html", nav="ipse", title="Extra: ipse (S. 60)", dur="5 Minuten", desc="Nicht auf der Checkliste. Nur wenn du noch Zeit hast."),
]
EXTRA = [
 dict(id="gem", file="gemischt.html", nav="Großes Quiz", title="Großes Quiz: alles gemischt", dur="15 Minuten", desc="Jedes Mal 30 zufällige Fragen aus allen Themen."),
 dict(id="probe", file="probe.html", nav="Probe-Arbeit", title="Probe-Arbeit", dur="45 Minuten", desc="Wie die echte Arbeit, auf Papier. Am besten am Mittwoch."),
]
STEPS = TOPICS + EXTRA
for _i, _s in enumerate(STEPS):
    _s["nav"] = f"{_i+1} {_s['nav']}"


# ---------------------------------------------------------------- Vokabeln
import re as _re
# [Lernform, Deutsch, Merke]
CHECK = [
 ["labor, labōris m.", "die Mühe, die Anstrengung", ""],
 ["pūnīre, pūniō, pūnīvī", "bestrafen", "i-Konjugation → Futur: pūniam, pūniēs, pūniet …"],
 ["sinere, sinō, sīvī", "erlauben, zulassen", "Auf der Checkliste ist die Perfektform abgeschnitten. Sie heißt sīvī."],
 ["dēbēre, dēbeō, dēbuī", "müssen", ""],
 ["hostis, hostis m.", "der Feind", "Gen. Pl. hostium · Plural hostēs = die Feinde"],
 ["prīmum (Adv.)", "zunächst, zuerst", ""],
 ["saevus, -a, -um", "wild, heftig", ""],
 ["eius", "sein, ihr", "eius zeigt auf eine andere Person als das Subjekt. Gehört es dem Subjekt selbst, heißt es suus."],
 ["pugnāre, pugnō, pugnāvī", "kämpfen", "a-Konjugation → Futur: pugnābō, pugnābis …"],
]
TEXT = [  # schon bekannt, stehen im Lektionstext im Futur
 ["vidēre, videō, vīdī", "sehen", "Im Lektionstext: vidēbō = ich werde sehen"],
 ["adiuvāre, adiuvō, adiūvī", "unterstützen, helfen", "Im Lektionstext: adiuvābit = er wird helfen"],
 ["habēre, habeō, habuī", "haben", "Im Lektionstext: habēbimus = wir werden haben"],
 ["facere, faciō, fēcī", "machen, tun", "Im Lektionstext: faciēmus = wir werden machen"],
]
L13 = [  # Buch S. 174–175
 ["post (Präp. + Akk.)", "nach", "post bellum = nach dem Krieg"],
 ["error, errōris m.", "die Irrfahrt", "Englisch: error (der Fehler)"],
 ["exīre, exeō, exiī", "hinausgehen, herausgehen, verlassen", "Futur wie īre: exībō, exībis …"],
 ["habitāre, habitō", "wohnen, bewohnen", ""],
 ["futūrus, -a, -um", "zukünftig", "futūra (Neutrum Plural) = die Zukunft (T8)"],
 ["voluntās, voluntātis f.", "der Wille, der Wunsch", ""],
 ["cōgnōscere, cōgnōscō, cōgnōvī", "erfahren, erkennen", ""],
 ["ipse, ipsa, ipsum", "selbst, persönlich, direkt, unmittelbar", "Demonstrativpronomen (Thema ipse)"],
 ["cōnsistere, cōnsistō, cōnstitī", "haltmachen, sich aufstellen", ""],
 ["tempus, temporis n.", "die Zeit, der Zeitpunkt", ""],
 ["deinde (Adv.)", "hierauf, dann", ""],
 ["prōvidēre, prōvideō, prōvīdī", "voraussehen, vorhersehen", ""],
 ["quandō? (Adv.)", "wann?", "Quandō patriam novam habēbimus?"],
 ["fīnis, fīnis m.", "das Ende, das Ziel", "Gen. Pl. fīnium · Deutsch: das Finale"],
 ["tot", "so viele", ""],
 ["cōnsīdere, cōnsīdō, cōnsēdī", "sich hinsetzen, sich niederlassen", ""],
 ["grātia, grātiae f.", "der Dank", "grātiam habēre = dankbar sein"],
 ["īnstituere, īnstituō, īnstituī", "veranstalten, ausrichten; errichten", "Im Lektionstext im Futur: īnstituēmus"],
 ["dēligere, dēligō, dēlēgī", "auswählen", "Im Lektionstext: dēligam = ich werde auswählen"],
 ["subīre, subeō, subiī", "ertragen, auf sich nehmen", "Futur wie īre: subībō, subībis …"],
 ["adīre, adeō, adiī", "an jdn. herangehen, sich jdm. nähern; auf sich nehmen", "Futur wie īre: adībō, adībis …"],
 ["terra, terrae f.", "die Erde, das Land", ""],
 ["in (Präp. + Akk.)", "in (… hinein); gegen; nach", "Mit Ablativ heißt in: in, an, auf (Wo?)."],
 ["mox (Adv.)", "bald", "Steht mox beim Futur, darfst du mit Präsens übersetzen (T7)."],
 ["hostis, hostis m.", "der Feind", "Gen. Pl. hostium · steht auch auf der Checkliste"],
 ["bellum, bellī n.", "der Krieg", ""],
 ["adesse, adsum, adfuī", "da sein, anwesend sein; (+ Dat.) jdm. beistehen, helfen", "Futur: aderō, aderis …"],
 ["cēdere, cēdō, cessī", "gehen, (zurück)weichen; nachgeben", ""],
]
WDH = [  # Wiederholungskasten S. 174
 ["cūnctī, -ae, -a (Pl.)", "alle", ""],
 ["prope (Präp. + Akk.)", "nahe bei", ""],
 ["praeclārus, -a, -um", "berühmt, ausgezeichnet", ""],
 ["vōx, vōcis f.", "die Stimme", ""],
 ["semper (Adv.)", "immer", ""],
 ["obsecrāre, obsecrō", "anflehen", ""],
]
EIGEN = "Italia (Italien) · Cūmae, Cūmārum f. Pl. (Kolonie in Kampanien) · Apollō, Apollinis m. (Apoll, ein Gott) · Sibylla (Sibylle, eine Seherin) · Latium, Latiī n. (Region um Rom) · Iūnō, Iūnōnis f. (Juno, eine Göttin)"
ALLVOK = CHECK + TEXT + L13 + WDH

def vk(v): return _re.sub(r"\s*\(.*?\)", "", v[0].split(",")[0]).strip()
def parts(de): return {_re.sub(r"\(.*?\)|jdm\.|jdn\.|\+ Dat\.", "", x).strip() for x in _re.split(r"[,;]", de)} - {""}
def same(a, b): return bool(parts(a[1]) & parts(b[1])) or vk(a) == vk(b)

def vtab(lst):
    return '<div class="tbl"><table><tr><th>Latein</th><th>Deutsch</th></tr>' + "".join(
        f'<tr><td class="lat">{v[0]}</td><td>{v[1]}{f"<br><small>{v[2]}</small>" if v[2] else ""}</td></tr>' for v in lst) + "</table></div>"

def vok_cards(lst):
    c = [[f'<span class="lat">{v[0]}</span>', v[1] + (f'<br><small>{v[2]}</small>' if v[2] else "")] for v in lst]
    c += [[v[1], f'<span class="lat">{v[0]}</span>' + (f'<br><small>{v[2]}</small>' if v[2] else "")] for v in lst]
    return c

def vok_quiz(lst, seed, n_back=99):
    rnd = random.Random(seed)
    q = []
    for v in lst:
        others = [o[1] for o in ALLVOK if not same(o, v)]
        q.append([f'Was heißt <span class="lat">{v[0]}</span>?', [v[1]] + rnd.sample(sorted(set(others)), 3), v[2] or f"{vk(v)} = {v[1]}"])
    for v in lst[:n_back]:
        others = [vk(o) for o in ALLVOK if not same(o, v)]
        q.append([f"Wie heißt „{v[1]}“ auf Latein?", [vk(v)] + rnd.sample(sorted(set(others)), 3), f'Lernform: <span class="lat">{v[0]}</span>'])
    return q

def vok_typing(lst):
    """[[erlaubte Antworten], Deutsch, Lernform] – Wörter mit gleicher Bedeutung zählen auch."""
    return [[sorted({vk(o) for o in ALLVOK if same(o, v)}), v[1], v[0]] for v in lst]

# ---------------------------------------------------------------- Tabellen
def ftab(infs, tense="fu", marked=True, de=True):
    head = "".join(f'<th><span class="lat">{i}</span><br><small>{info(i)["de"]}</small></th>' for i in infs)
    rows = ""
    for p in range(6):
        cells = ""
        for i in infs:
            f = forms(i)
            x = html_mark(f["fum"][p]) if (tense == "fu" and marked) else f[tense][p]
            g = f'<br><small>{WERDEN[p]} {info(i)["de"].split(",")[0]}</small>' if (de and tense == "fu") else ""
            cells += f'<td><span class="lat">{x}</span>{g}</td>'
        rows += f"<tr><th>{P[p]}</th>{cells}</tr>"
    return f'<div class="tbl"><table class="ft"><tr><th></th>{head}</tr>{rows}</table></div>'

def vergleich(inf):
    f = forms(inf)
    rows = "".join(f'<tr><th>{P[p]}</th><td class="lat">{f["pr"][p]}</td><td class="lat">{f["im"][p]}</td><td class="lat">{html_mark(f["fum"][p])}</td></tr>' for p in range(6))
    return f'<div class="tbl"><table class="ft"><tr><th><span class="lat">{inf}</span></th><th>Präsens</th><th>Imperfekt</th><th>Futur</th></tr>{rows}</table></div>'


# ---------------------------------------------------------------- Lesen
LESEN = {}
LESEN["l1"] = """
<div class="box merke"><h3>Das musst du wissen</h3>
<p>Auf der Checkliste stehen neun Vokabeln, die für die Arbeit <b>besonders wichtig</b> sind. Dazu kommen alle Vokabeln von Lektion 13 (nächstes Thema).</p>
<p>Lerne immer die <b>ganze Lernform</b> mit, also bei Verben auch die 1. Person und das Perfekt. Daran erkennst du die Konjugation, und die brauchst du fürs Futur!</p></div>
""" + '<div class="box"><h3>Die Checkliste</h3>' + vtab(CHECK) + '</div>' + \
'<div class="box"><h3>Schon bekannt: Diese Verben stehen im Lektionstext im Futur</h3>' + vtab(TEXT) + '</div>'

LESEN["lv"] = """
<div class="box merke"><h3>Das musst du wissen</h3>
<p>Das sind alle neuen Wörter von Lektion 13 aus dem Buch (S. 174–175). Lies sie einmal laut, dann übst du mit Karten, Tippen und Quiz.</p>
<p><b>Tipp:</b> exīre, subīre und adīre sind Zusammensetzungen von īre. Sie bilden das Futur wie das Gespenst: exībō, subībō, adībō.</p></div>
<div class="box"><h3>Wiederholung (steht oben auf der Seite)</h3>""" + vtab(WDH) + """</div>
<div class="box"><h3>Die neuen Wörter</h3>""" + vtab(L13) + """</div>
<div class="box"><h3>Eigennamen</h3><p>""" + EIGEN + """</p></div>
"""

LESEN["l2"] = f"""
<div class="box merke"><h3>Das musst du wissen</h3>
<p>Bisher kennst du die Gegenwart (Präsens) und zwei Vergangenheiten (Imperfekt und Perfekt). Jetzt kommt die <b>Zukunft: das Futur</b>.</p>
<p>Auf Deutsch übersetzt du das Futur mit <b>werden</b> + Grundform:</p>
<p class="latbig">Quandō patriam novam <b>habēbimus</b>?</p><p>Wann <b>werden</b> wir eine neue Heimat <b>haben</b>?</p>
<p>Das Futur hat <b>zwei Bildungsarten</b>. Die erste ist das <b>Gespenst-Futur</b>.</p></div>
<div class="box ghostbox"><h3>👻 Das Gespenst ruft: „bo, bi, buuuh!“</h3>
<p>Für die <b>a-Konjugation</b> und die <b>e-Konjugation</b>:</p>
<div class="schema">Präsensstamm + <b class="tz">b / bi / bu</b> + Endung</div>
<ul><li>1. Person Singular: <b class="tz">b</b> + ō → rogā<b class="tz">b</b>ō</li>
<li>3. Person Plural: <b class="tz">bu</b> + nt → rogā<b class="tz">bu</b>nt</li>
<li>Alle anderen: <b class="tz">bi</b> → rogā<b class="tz">bi</b>s, rogā<b class="tz">bi</b>t, rogā<b class="tz">bi</b>mus, rogā<b class="tz">bi</b>tis</li></ul>
<p>Die Endungen kennst du schon: <b>-ō, -s, -t, -mus, -tis, -nt</b>.</p></div>
<div class="box"><h3>Die Tabelle aus dem Buch (S. 59)</h3>{ftab(["rogāre", "vidēre"])}</div>
<div class="box warn"><h3>⚠️ Achtung: -ba- ist Vergangenheit!</h3>
<p><span class="lat">vocā<b>ba</b>t</span> = er <b>rief</b> (Imperfekt) · <span class="lat">vocā<b class="tz">bi</b>t</span> = er <b>wird rufen</b> (Futur)</p>
<p>Merksatz: <b>Mit a ist es vorbei. Mit i, o, u kommt es noch.</b></p></div>
"""

LESEN["l3"] = f"""
<div class="box merke"><h3>Das musst du wissen</h3>
<p>Die zweite Bildungsart ist das <b>Kamel-Futur</b>. Es gilt für die <b>i-Konjugation</b>, die <b>gemischte</b> und die <b>konsonantische Konjugation</b>.</p></div>
<div class="box camelbox"><h3>🐪 Das K-<b class="tz">am</b>-<b class="tz">e</b>-l trägt „am“ und „e“ auf den Höckern</h3>
<div class="schema">Präsensstamm + <b class="tz">a / ē / e</b> + Endung</div>
<ul><li>1. Person Singular: <b class="tz">a</b> + m → audi<b class="tz">a</b>m, quaer<b class="tz">a</b>m</li>
<li>Alle anderen: <b class="tz">ē</b> oder <b class="tz">e</b> → audi<b class="tz">ē</b>s, audi<b class="tz">e</b>t, audi<b class="tz">ē</b>mus, audi<b class="tz">ē</b>tis, audi<b class="tz">e</b>nt</li></ul>
<p>Die Endungen: <b>-m, -s, -t, -mus, -tis, -nt</b> (wie beim Imperfekt).</p></div>
<div class="box"><h3>Die Tabelle aus dem Buch (S. 59)</h3>{ftab(["audīre", "capere", "quaerere"])}</div>
<div class="box"><h3>Gespenst oder Kamel? So findest du es heraus</h3>
<p>Schau dir die <b>Lernform</b> an, also Grundform und 1. Person:</p>
<div class="tbl"><table><tr><th>Lernform</th><th>Konjugation</th><th>Futur</th></tr>
<tr><td class="lat">rogāre, rogō</td><td>a-Konjugation (-āre)</td><td>👻 rogābō</td></tr>
<tr><td class="lat">vidēre, videō</td><td>e-Konjugation (-ēre, -eō)</td><td>👻 vidēbō</td></tr>
<tr><td class="lat">audīre, audiō</td><td>i-Konjugation (-īre)</td><td>🐪 audiam</td></tr>
<tr><td class="lat">capere, capiō</td><td>gemischte Konjugation (-ere, -iō)</td><td>🐪 capiam</td></tr>
<tr><td class="lat">quaerere, quaerō</td><td>konsonantische Konjugation (-ere, -ō)</td><td>🐪 quaeram</td></tr></table></div>
<p><b>Trick:</b> vidēre und quaerere sehen fast gleich aus. Der Unterschied steckt in der 1. Person: <span class="lat">vid<b>e</b>ō</span> hat ein e, <span class="lat">quaerō</span> nicht. Mit e → Gespenst.</p>
<p class="latbig">Merksatz: Bei a und e ruft das Gespenst. Bei i, gemischt und konsonantisch läuft das Kamel.</p></div>
<div class="box"><h3>Aus dem Lektionstext (Z. 11–16)</h3>
<div class="vs"><div><b>👻 Gespenst</b><br><span class="lat">vidē<b class="tz">b</b>ō, adiuvā<b class="tz">bi</b>t, habē<b class="tz">bi</b>mus</span></div>
<div><b>🐪 Kamel</b><br><span class="lat">dēlig<b class="tz">a</b>m, faci<b class="tz">ē</b>mus, īnstitu<b class="tz">ē</b>mus</span></div></div>
<p class="meta">Und <span class="lat">erunt</span> ist das Futur von esse. Das kommt im nächsten Thema.</p></div>
"""

LESEN["l4"] = f"""
<div class="box merke"><h3>Das musst du wissen</h3>
<p><b>esse</b> und <b>posse</b> haben eigene Futurformen. Die musst du auswendig lernen. Die Endungen sind aber die alten: -ō, -s, -t, -mus, -tis, -nt.</p>
<p><b>īre</b> bildet das Futur wie das <b>Gespenst</b>: ī<b class="tz">b</b>ō, ī<b class="tz">bi</b>s … (obwohl es auf -īre endet!).</p></div>
<div class="box"><h3>Die Tabelle aus dem Buch (S. 60)</h3>{ftab(["esse", "posse", "īre"])}</div>
<div class="box"><h3>Tipps zum Merken</h3>
<ul><li><b>posse</b> = <b>pot</b> + Formen von esse: pot-erō, pot-eris … pot-erunt.</li>
<li>esse: <span class="lat">erō, eris, erit, erimus, eritis, erunt</span>. Nicht verwechseln mit dem Imperfekt <span class="lat">eram, erās, erat …</span> (mit a!).</li>
<li><b>Komposita</b> (zusammengesetzte Wörter) gehen genauso: <span class="lat">adīre → adībō</span>, <span class="lat">exīre → exībō</span>, <span class="lat">subīre → subībō</span>, <span class="lat">adesse → aderō</span>.</li></ul></div>
"""

LESEN["l5"] = f"""
<div class="box merke"><h3>Das musst du wissen</h3>
<p>In der Arbeit musst du Formen <b>bestimmen</b>. Hier sind die Fallen, in die man am leichtesten tappt.</p></div>
<div class="box warn"><h3>Falle 1: -ba- oder -bi-?</h3>
<p><span class="lat">rogā<b>ba</b>t</span> = er fragte (Imperfekt) · <span class="lat">rogā<b class="tz">bi</b>t</span> = er wird fragen (Futur)</p>
<p>Imperfekt hat <b>-ba-</b> oder <b>-ēba-</b>. Futur hat <b>-b-, -bi-, -bu-</b> ohne a.</p></div>
<div class="box warn"><h3>Falle 2: Das ē der e-Konjugation</h3>
<p><span class="lat">vidēs</span> heißt <b>du siehst</b> (Präsens)! Das ē gehört bei der e-Konjugation schon zum Stamm (vidē-).</p>
<p>Das Futur wäre <span class="lat">vidē<b class="tz">bi</b>s</span>. Bei der e-Konjugation ist ē also <b>kein</b> Futurzeichen.</p></div>
<div class="box warn"><h3>Falle 3: i oder e bei der konsonantischen Konjugation</h3>
<p><span class="lat">quaer<b>i</b>t</span> = er sucht · <span class="lat">quaer<b class="tz">e</b>t</span> = er wird suchen</p>
<p><span class="lat">quaer<b>u</b>nt</span> = sie suchen · <span class="lat">quaer<b class="tz">e</b>nt</span> = sie werden suchen</p>
<p>Genauso: <span class="lat">audit / audiet</span>, <span class="lat">audiunt / audient</span>, <span class="lat">capis / capiēs</span>.</p></div>
<div class="box warn"><h3>Falle 4: esse und īre</h3>
<p><span class="lat">est</span> (er ist) · <span class="lat">erat</span> (er war) · <span class="lat">erit</span> (er wird sein)</p>
<p><span class="lat">erant</span> (sie waren) · <span class="lat">erunt</span> (sie werden sein)</p>
<p><span class="lat">it</span> (er geht) · <span class="lat">ībat</span> (er ging) · <span class="lat">ībit</span> (er wird gehen)</p></div>
<div class="box"><h3>Drei Verben im Vergleich</h3>{vergleich("vidēre")}{vergleich("quaerere")}{vergleich("esse")}</div>
"""

LESEN["l6"] = """
<div class="box merke"><h3>Das musst du wissen</h3>
<p>Normalerweise übersetzt du das Futur mit <b>werden</b> + Grundform:</p>
<p class="latbig">Hostēs vincētis.</p><p>Ihr <b>werdet</b> die Feinde <b>besiegen</b>.</p></div>
<div class="box"><h3>T7: Futur mit Präsens übersetzen</h3>
<p class="latbig">Mox patriam novam habēbitis.</p>
<p>Bald <b>habt</b> ihr eine neue Heimat.</p>
<p>Das darfst du, wenn ein <b>Zeitwort</b> (Adverb) schon zeigt, dass es um die Zukunft geht, zum Beispiel <b>mox</b> (bald). Im Deutschen benutzen wir das Futur nämlich immer seltener.</p>
<p><b>Ohne so ein Wort</b> bleibst du bei „werden“. „Ihr besiegt die Feinde“ würde nach jetzt klingen.</p></div>
<div class="box"><h3>T8: futūra = die Zukunft</h3>
<p class="latbig">Sibylla: „Tibi futūra dīcam.“</p>
<p>Ein Adjektiv im <b>Neutrum Plural</b> ohne Substantiv dazu heißt „<b>… Dinge</b>“.</p>
<ol><li><b>Hilfsübersetzung:</b> Ich werde dir <b>zukünftige Dinge</b> voraussagen.</li>
<li><b>Besseres Wort, oft im Singular:</b> Ich werde dir <b>die Zukunft</b> voraussagen.</li></ol>
<div class="tbl"><table><tr><th>Latein</th><th>Hilfsübersetzung</th><th>besser</th></tr>
<tr><td class="lat">futūra</td><td>zukünftige Dinge</td><td>die Zukunft</td></tr>
<tr><td class="lat">multa</td><td>viele Dinge</td><td>vieles</td></tr>
<tr><td class="lat">omnia</td><td>alle Dinge</td><td>alles</td></tr>
<tr><td class="lat">nova</td><td>neue Dinge</td><td>Neues</td></tr>
<tr><td class="lat">magna</td><td>große Dinge</td><td>Großes</td></tr></table></div>
<p><b>Achtung:</b> Die Endung -a kann auch Femininum Singular sein: <span class="lat">magna fēmina</span> = eine große Frau. Frag dich: <b>Gehört ein Substantiv dazu?</b> Wenn nicht, ist es „Dinge“.</p></div>
"""

LESEN["l7"] = """
<div class="box merke"><h3>Das musst du wissen</h3>
<p>Aeneas ist der <b>Stammvater der Römer</b>. Er kommt nach langer Irrfahrt in Italien an, besiegt Turnus, heiratet Lavinia und gründet mit Trojanern und Latinern <b>ein neues Volk</b>. Aus diesem Volk werden später die Römer.</p></div>
<div class="box"><h3>1. Ausflug in die Unterwelt</h3>
<p>Mit Hilfe der <b>Sibylle</b> darf Aeneas kurz in die Unterwelt hinabsteigen. Dort trifft er seinen toten Vater <b>Anchises</b>. Der sagt ihm voraus: Die Irrfahrten waren nicht umsonst. Aeneas wird in Italien ein neues Volk gründen, das einmal <b>die Welt beherrschen</b> wird.</p>
<p>Das macht Aeneas Mut. Er segelt weiter nach Norden. An der <b>Mündung des Tibers</b> gehen die Trojaner an Land.</p></div>
<div class="box"><h3>2. König Latinus und Lavinia</h3>
<p>Zuerst sieht alles friedlich aus. <b>König Latinus</b> herrscht über die Ureinwohner in <b>Latium</b> (das Gebiet ist nach ihm benannt). Er nimmt die Trojaner gastfreundlich auf.</p>
<p>Ein <b>Orakel</b> hat gesagt: Seine Tochter <b>Lavinia</b> soll einen Fremden heiraten. Latinus sieht in Aeneas sofort einen würdigen Schwiegersohn.</p></div>
<div class="box"><h3>3. Krieg gegen Turnus</h3>
<p>Aber Lavinia ist schon <b>Turnus</b> versprochen, dem Herrscher der <b>Rutuler</b>. Turnus will nicht auf sie verzichten. Deshalb gibt es <b>Krieg zwischen Rutulern und Trojanern</b>. Viele Krieger sterben.</p>
<p>Am Ende entscheidet ein <b>Zweikampf</b>: Aeneas tötet Turnus.</p></div>
<div class="box"><h3>4. Latein – wie alles begann</h3>
<ul><li>Aeneas <b>heiratet Lavinia</b> und herrscht über Latiner und Trojaner. Sie werden <b>ein einziges Volk</b>.</li>
<li><b>Latein</b> (lingua Latīna), die Sprache der Ureinwohner, wird die gemeinsame Sprache.</li>
<li>Die neue Hauptstadt nennt Aeneas nach seiner Frau: <b>Lavinium</b>.</li>
<li>Nach seinem Tod wird Aeneas von seinem Volk <b>als Gott verehrt</b>.</li></ul></div>
<div class="box"><h3>Der Spruch im Buch</h3>
<p class="latbig">Tantae mōlis erat Rōmānam condere gentem.</p>
<p>So große Mühe kostete es, das römische Volk zu gründen. Das ist ein berühmter Satz des Dichters <b>Vergil</b> aus der <b>Aeneis</b>.</p></div>
<div class="box"><h3>Aufgabe 1 im Buch: Welches Bild zeigt was?</h3>
<div class="tbl"><table><tr><th>Bild</th><th>Was man sieht</th><th>Ereignis</th></tr>
<tr><td><b>A</b> Brueghel</td><td>dunkel, Feuer, viele Ungeheuer, zwei Gestalten gehen hindurch</td><td>Aeneas und die Sibylle in der <b>Unterwelt</b></td></tr>
<tr><td><b>B</b> Lorrain</td><td>Schiffe an einer Küste, Menschen gehen an Land</td><td>Die Trojaner <b>landen an der Tibermündung</b></td></tr>
<tr><td><b>C</b> Giordano</td><td>Krieger mit Schwert und Schild über einem Mann am Boden</td><td>Der <b>Zweikampf</b>: Aeneas besiegt Turnus</td></tr></table></div></div>
<div class="box"><h3>Aufgabe 2 im Buch: Adjektive für Aeneas</h3>
<p><b>pflichtbewusst</b> (pius) · <b>mutig</b> · <b>tapfer</b> · <b>gottesfürchtig</b> (er gehorcht den Göttern) · <b>ausdauernd</b> (er gibt nach den Irrfahrten nicht auf) · <b>verantwortungsvoll</b> (er sorgt für Vater, Sohn und Gefährten)</p></div>
<div class="box merke"><h3>Checkliste: Welche Bedeutung hat Aeneas für die römische Geschichte?</h3>
<p>So könntest du in der Arbeit antworten:</p>
<p class="musterantw">Aeneas gilt als <b>Stammvater der Römer</b>. Er flieht aus Troja nach Italien. Dort vereint er Trojaner und Latiner zu <b>einem Volk</b>, aus dem später die Römer hervorgehen. <b>Latein</b> wird ihre gemeinsame Sprache. Er gründet die Stadt <b>Lavinium</b>. Sein Vater sagt ihm voraus, dass sein Volk einmal die <b>Welt beherrschen</b> wird. Weil er so <b>pflichtbewusst</b> (pius) ist, ist er für die Römer ein <b>Vorbild</b>. Nach seinem Tod wird er als Gott verehrt.</p>
<p class="meta"><b>Zusatzwissen:</b> Sein Sohn Ascanius (auch Iulus genannt) gründet später die Stadt Alba Longa. Von den Königen dort stammen Romulus und Remus ab, die Gründer Roms. Die Familie von Caesar und Augustus, die Julier, führte sich auf Iulus und damit auf Aeneas und die Göttin Venus zurück.</p></div>
"""

LESEN["l8"] = """
<div class="box merke"><h3>Das musst du wissen</h3>
<p><b>ipse, ipsa, ipsum</b> hebt eine Person oder Sache hervor. Es richtet sich nach seinem Bezugswort (<b>KöNiGs-Regel</b>: gleicher Kasus, Numerus, Genus) und steht meistens dahinter.</p>
<p>Übersetzung je nach Satz: <b>selbst, persönlich, direkt, unmittelbar</b>.</p></div>
<div class="box"><h3>Beispiele aus dem Buch (S. 60)</h3>
<p class="latbig">Aenēās <b>ipse</b> templum Apollinis petīvit.</p><p>Aeneas <b>selbst</b> suchte den Apollotempel auf.</p>
<p class="latbig">Prope templum <b>ipsum</b> Aenēās iam vōcem Sibyllae <b>ipsīus</b> audīvit.</p><p><b>Unmittelbar</b> am Tempel hörte Aeneas schon die Stimme der Sibylle <b>persönlich</b>.</p></div>
<div class="box"><h3>Die Formen</h3><div class="tbl"><table class="ft">
<tr><th></th><th>m.</th><th>f.</th><th>n.</th></tr>
<tr><th>Nom. Sg.</th><td class="lat">ipse</td><td class="lat">ipsa</td><td class="lat">ipsum</td></tr>
<tr><th>Gen.</th><td class="lat">ipsīus</td><td class="lat">ipsīus</td><td class="lat">ipsīus</td></tr>
<tr><th>Dat.</th><td class="lat">ipsī</td><td class="lat">ipsī</td><td class="lat">ipsī</td></tr>
<tr><th>Akk.</th><td class="lat">ipsum</td><td class="lat">ipsam</td><td class="lat">ipsum</td></tr>
<tr><th>Abl.</th><td class="lat">ipsō</td><td class="lat">ipsā</td><td class="lat">ipsō</td></tr>
<tr><th>Nom. Pl.</th><td class="lat">ipsī</td><td class="lat">ipsae</td><td class="lat">ipsa</td></tr>
<tr><th>Gen.</th><td class="lat">ipsōrum</td><td class="lat">ipsārum</td><td class="lat">ipsōrum</td></tr>
<tr><th>Dat.</th><td class="lat">ipsīs</td><td class="lat">ipsīs</td><td class="lat">ipsīs</td></tr>
<tr><th>Akk.</th><td class="lat">ipsōs</td><td class="lat">ipsās</td><td class="lat">ipsa</td></tr>
<tr><th>Abl.</th><td class="lat">ipsīs</td><td class="lat">ipsīs</td><td class="lat">ipsīs</td></tr></table></div>
<p class="meta">Genitiv -īus und Dativ -ī kennst du schon von ille: illīus, illī.</p></div>
"""


# ---------------------------------------------------------------- Karten
CARDS = {
"l1": vok_cards(CHECK + TEXT),
"lv": vok_cards(WDH + L13),
"l2": [
 ["Was ist das Futur?", "Ein Tempus der Zukunft. Deutsch: werden + Grundform (ich werde fragen)."],
 ["Für welche Konjugationen gilt das bo-bi-bu-Futur (Gespenst)?", "Für die a- und die e-Konjugation. (Und für īre: ībō.)"],
 ["Wann b, wann bi, wann bu?", "1. Sg.: b (rogābō) · 3. Pl.: bu (rogābunt) · alle anderen: bi (rogābis, rogābit, rogābimus, rogābitis)"],
 ["Futur von vocāre, 3. P. Sg.", "vocābit – er wird rufen"],
 ["Futur von vidēre, 1. P. Sg.", "vidēbō – ich werde sehen"],
 ["Futur von habēre, 1. P. Pl.", "habēbimus – wir werden haben"],
 ["vocābat oder vocābit: Was ist Futur?", "vocābit (er wird rufen). vocābat ist Imperfekt (er rief)."],
 ["Personalendungen beim Gespenst-Futur", "-ō, -s, -t, -mus, -tis, -nt"],
],
"l3": [
 ["Für welche Konjugationen gilt das Kamel-Futur?", "Für die i-Konjugation, die gemischte und die konsonantische Konjugation."],
 ["Was trägt das Kamel auf den Höckern?", "„am“ und „e“: 1. Sg. mit -a- (audiam), alle anderen mit -ē- oder -e- (audiēs, audiet …)."],
 ["Futur von audīre, 1. P. Sg.", "audiam – ich werde hören"],
 ["Futur von capere, 2. P. Sg.", "capiēs – du wirst fangen"],
 ["Futur von quaerere, 3. P. Sg.", "quaeret – er wird suchen"],
 ["Futur von quaerere, 3. P. Pl.", "quaerent – sie werden suchen"],
 ["Futur von facere, 1. P. Pl.", "faciēmus – wir werden machen"],
 ["Wie erkennst du die e-Konjugation an der Lernform?", "An der 1. Person mit -eō: videō, habeō. Dann gilt das Gespenst (vidēbō)."],
 ["dēligam, īnstituēmus: welches Futur?", "Kamel-Futur. dēligere und īnstituere sind konsonantische Konjugation."],
],
"l4": [
 ["Futur von esse", "erō, eris, erit, erimus, eritis, erunt"],
 ["Futur von posse", "poterō, poteris, poterit, poterimus, poteritis, poterunt"],
 ["Futur von īre", "ībō, ībis, ībit, ībimus, ībitis, ībunt"],
 ["erunt", "sie werden sein (Futur von esse)"],
 ["erat oder erit: Was ist Futur?", "erit (er wird sein). erat ist Imperfekt (er war)."],
 ["Futur von adīre, 1. P. Sg.", "adībō – ich werde herangehen"],
 ["Futur von adesse, 1. P. Sg.", "aderō – ich werde da sein"],
 ["Futur von exīre und subīre, 1. P. Sg.", "exībō, subībō – wie īre (Gespenst)"],
 ["poterit", "er/sie/es wird können"],
],
"l5": [
 ["vidēs", "du siehst – Präsens! (Futur: vidēbis)"],
 ["quaeret", "er wird suchen – Futur (Präsens: quaerit)"],
 ["audient", "sie werden hören – Futur (Präsens: audiunt)"],
 ["rogābat", "er fragte – Imperfekt (Futur: rogābit)"],
 ["ībit", "er wird gehen – Futur (Imperfekt: ībat, Präsens: it)"],
 ["erant", "sie waren – Imperfekt (Futur: erunt)"],
 ["capiēs", "du wirst fangen – Futur (Präsens: capis)"],
 ["vidēmus", "wir sehen – Präsens! (Futur: vidēbimus)"],
],
"l6": [
 ["Wie übersetzt du das Futur normalerweise?", "Mit werden + Grundform: vincētis = ihr werdet besiegen."],
 ["Wann darfst du das Futur mit Präsens übersetzen?", "Wenn ein Adverb wie mox (bald) zeigt, dass es um die Zukunft geht. (T7)"],
 ["Mox patriam novam habēbitis.", "Bald habt ihr eine neue Heimat. (oder: Bald werdet ihr eine neue Heimat haben.)"],
 ["Tibi futūra dīcam.", "Ich werde dir die Zukunft voraussagen. (Hilfsübersetzung: zukünftige Dinge)"],
 ["Wie übersetzt du ein Adjektiv im Neutrum Plural ohne Substantiv? (T8)", "Erst mit „Dinge“ (zukünftige Dinge), dann ein besseres Wort suchen, oft im Singular (die Zukunft)."],
 ["multa", "viele Dinge → vieles"],
 ["omnia", "alle Dinge → alles"],
],
"l7": [
 ["Wen trifft Aeneas in der Unterwelt?", "Seinen toten Vater Anchises. Die Sibylle hilft ihm hinunter."],
 ["Was sagt Anchises voraus?", "Aeneas wird in Italien ein neues Volk gründen, das einmal die Welt beherrschen wird."],
 ["Wo gehen die Trojaner an Land?", "An der Mündung des Tibers."],
 ["Wer ist Latinus?", "Der König der Ureinwohner in Latium. Er nimmt die Trojaner gastfreundlich auf."],
 ["Wer ist Lavinia?", "Die Tochter von König Latinus. Ein Orakel sagt, dass sie einen Fremden heiraten soll."],
 ["Wer ist Turnus?", "Der Herrscher der Rutuler. Ihm war Lavinia schon versprochen. Er kämpft gegen Aeneas und verliert im Zweikampf."],
 ["Wie heißt die Stadt, die Aeneas gründet?", "Lavinium – nach seiner Frau Lavinia."],
 ["Welche Sprache wird die gemeinsame Sprache?", "Latein (lingua Latīna), die Sprache der Ureinwohner."],
 ["Welche Bedeutung hat Aeneas für die römische Geschichte?", "Er ist der Stammvater der Römer: Aus Trojanern und Latinern macht er ein Volk, aus dem die Römer hervorgehen. Er ist ein Vorbild (pius) und wird nach seinem Tod als Gott verehrt."],
 ["Tantae mōlis erat Rōmānam condere gentem.", "So große Mühe kostete es, das römische Volk zu gründen. (Vergil)"],
 ["Drei Adjektive für Aeneas", "pflichtbewusst, mutig, tapfer (auch: gottesfürchtig, ausdauernd, verantwortungsvoll)"],
],
"l8": [
 ["Was macht ipse?", "Es hebt eine Person oder Sache hervor: selbst, persönlich, direkt, unmittelbar."],
 ["Aenēās ipse", "Aeneas selbst"],
 ["prope templum ipsum", "unmittelbar beim Tempel"],
 ["vōx Sibyllae ipsīus", "die Stimme der Sibylle persönlich"],
 ["Nach welcher Regel richtet sich ipse?", "Nach der KöNiGs-Regel: gleicher Kasus, Numerus und Genus wie das Bezugswort."],
],
}


# ---------------------------------------------------------------- Quiz (erste Antwort richtig)
QUIZ = {"l1": vok_quiz(CHECK + TEXT, 13, 9) + [
 ["Was heißt <span class=\"lat\">hostēs</span>?", ["die Feinde", "der Feind", "die Gäste", "die Mühen"], "hostis = der Feind, Plural hostēs = die Feinde."],
 ["Latīnus rēx est. Aenēās fīliam <b>eius</b> amat. Wessen Tochter liebt Aeneas?", ["die Tochter von Latinus", "seine eigene Tochter", "die Tochter der Sibylle", "Das kann man nicht sagen."], "eius zeigt nicht auf das Subjekt (Aeneas), sondern auf jemand anderen: hier Latinus. Seine eigene Tochter wäre fīliam suam."],
 ["Welche Perfektform hat sinere?", ["sīvī", "sinuī", "sinēvī", "sīnī"], "sinere, sinō, sīvī – erlauben, zulassen."],
], "lv": vok_quiz(L13 + WDH, 174) + [
 ["Was heißt <span class=\"lat\">grātiam habēre</span>?", ["dankbar sein", "Gnade haben", "gratulieren", "Dank verlangen"], "grātia = der Dank. grātiam habēre = dankbar sein."],
 ["Was heißt <span class=\"lat\">error</span> in Lektion 13?", ["die Irrfahrt", "der Fehler", "der Irrtum im Test", "der Zorn"], "Im Englischen heißt error „Fehler“. Im Buch lernst du: die Irrfahrt."],
 ["Welches Geschlecht hat <span class=\"lat\">tempus, temporis</span>?", ["Neutrum", "Maskulinum", "Femininum", "Es hat keins."], "tempus, temporis n. – wie corpus oder nōmen."],
 ["Wie heißt der Genitiv Plural von <span class=\"lat\">fīnis</span>?", ["fīnium", "fīnum", "fīnōrum", "fīnārum"], "fīnis bildet den Gen. Pl. auf -ium, genauso wie hostis → hostium."],
 ["Wie heißt das Futur von <span class=\"lat\">exīre</span> in der 3. P. Sg.?", ["exībit", "exiet", "exībat", "exit"], "exīre geht wie īre: exībō, exībis, exībit …"],
 ["Was ist <span class=\"lat\">Cūmae</span>?", ["eine Kolonie in Kampanien", "eine Göttin", "die Region um Rom", "ein Fluss"], "In Cūmae lebt die Sibylle. Latium ist die Region um Rom."],
 ["Was heißt <span class=\"lat\">in</span> mit Akkusativ?", ["in (… hinein), gegen, nach", "in, an, auf (Wo?)", "nahe bei", "nach (zeitlich, wie post)"], "in + Akk.: Wohin? in Italiam = nach Italien. in + Abl.: Wo?"],
]}
QUIZ["l2"] = [
 ["Für welche Konjugationen gilt das bo-bi-bu-Futur?", ["a- und e-Konjugation", "i- und konsonantische Konjugation", "nur die a-Konjugation", "alle Konjugationen"], "Das Gespenst ruft bei der a- und e-Konjugation. (Auch īre: ībō.)"],
 ["Wie heißt das Futur von rogāre in der 1. P. Sg.?", ["rogābō", "rogābam", "rogābit", "rogam"], "rogā + b + ō. rogābam wäre Imperfekt."],
 ["Wie heißt das Futur von vidēre in der 3. P. Pl.?", ["vidēbunt", "vidēbant", "vidēbint", "vident"], "Bei der 3. Person Plural ruft das Gespenst „bu“: vidē-bu-nt."],
 ["Wie heißt das Futur von pugnāre in der 1. P. Pl.?", ["pugnābimus", "pugnābāmus", "pugnābumus", "pugnāmus"], "pugnā + bi + mus = wir werden kämpfen."],
 ["Was heißt adiuvābit?", ["er wird helfen", "er half", "er hilft", "sie werden helfen"], "adiuvā + bi + t: 3. P. Sg. Futur."],
 ["Was heißt habēbimus?", ["wir werden haben", "wir hatten", "wir haben", "ihr werdet haben"], "habē + bi + mus: 1. P. Pl. Futur. So fragt Aeneas: Quandō patriam novam habēbimus?"],
 ["Welche Form ist Futur?", ["vocābit", "vocābat", "vocat", "vocāvit"], "vocābat ist Imperfekt, vocat Präsens, vocāvit Perfekt."],
 ["Was heißt timēbis?", ["du wirst fürchten", "du fürchtest", "du fürchtetest", "ihr werdet fürchten"], "timē + bi + s: 2. P. Sg. Futur."],
 ["Wie heißt das Futur von dēbēre in der 2. P. Pl.?", ["dēbēbitis", "dēbētis", "dēbēbātis", "dēbēbuntis"], "dēbē + bi + tis = ihr werdet müssen."],
]
QUIZ["l3"] = [
 ["Für welche Konjugationen gilt das Kamel-Futur?", ["i-, gemischte und konsonantische Konjugation", "a- und e-Konjugation", "nur die konsonantische Konjugation", "esse und posse"], "Das Kamel läuft bei i, gemischt und konsonantisch."],
 ["Wie heißt das Futur von audīre in der 1. P. Sg.?", ["audiam", "audiēbam", "audībō", "audiō"], "Kamel: 1. Sg. mit -am: audi-a-m."],
 ["Wie heißt das Futur von quaerere in der 3. P. Sg.?", ["quaeret", "quaerit", "quaerēbat", "quaerēbit"], "quaer + e + t. quaerit ist Präsens."],
 ["Wie heißt das Futur von capere in der 2. P. Sg.?", ["capiēs", "capis", "capiēbās", "capiēbis"], "capi + ē + s = du wirst fangen."],
 ["Was heißt faciēmus?", ["wir werden machen", "wir machen", "wir machten", "sie werden machen"], "faci + ē + mus: 1. P. Pl. Futur."],
 ["Was heißt dēligam?", ["ich werde auswählen", "ich wählte aus", "ich wähle aus", "er wird auswählen"], "dēlig + a + m: 1. P. Sg. Futur (Kamel)."],
 ["Was heißt audient?", ["sie werden hören", "sie hören", "sie hörten", "ihr werdet hören"], "audi + e + nt. Präsens wäre audiunt."],
 ["Welches Futur hat vidēre, videō?", ["Gespenst: vidēbō", "Kamel: videam", "Kamel: vidam", "Gespenst: vidēbam"], "videō hat ein e: e-Konjugation → Gespenst."],
 ["Welches Futur hat vincere, vincō?", ["Kamel: vincam", "Gespenst: vincēbō", "Gespenst: vincābō", "Kamel: vincēbam"], "vincere ist konsonantisch → Kamel. Vgl. Hostēs vincētis."],
 ["Welches Futur hat pūnīre, pūniō?", ["Kamel: pūniam", "Gespenst: pūnībō", "Gespenst: pūniēbō", "Kamel: pūnam"], "i-Konjugation → Kamel: pūniam, pūniēs, pūniet …"],
 ["Wie heißt das Futur von īnstituere in der 1. P. Pl.?", ["īnstituēmus", "īnstituimus", "īnstituēbimus", "īnstituāmus"], "īnstitu + ē + mus. Steht so im Lektionstext."],
]
QUIZ["l4"] = [
 ["Was heißt erunt?", ["sie werden sein", "sie waren", "sie sind", "sie sind gewesen"], "erunt ist Futur von esse. erant = sie waren, sunt = sie sind."],
 ["Wie heißt das Futur von esse in der 1. P. Sg.?", ["erō", "eram", "sum", "erim"], "erō, eris, erit, erimus, eritis, erunt"],
 ["Was heißt poteritis?", ["ihr werdet können", "ihr konntet", "ihr könnt", "sie werden können"], "pot + eritis = ihr werdet können."],
 ["Wie heißt das Futur von īre in der 3. P. Sg.?", ["ībit", "ībat", "it", "iet"], "īre bildet das Futur wie das Gespenst: ībō, ībis, ībit …"],
 ["Welche Form ist Futur von esse?", ["erit", "erat", "est", "fuit"], "erit = er wird sein."],
 ["Wie heißt das Futur von adesse in der 1. P. Sg.?", ["aderō", "adsum", "aderam", "adībō"], "ad + erō = ich werde da sein."],
 ["Wie heißt das Futur von posse in der 3. P. Pl.?", ["poterunt", "poterant", "possunt", "potuērunt"], "pot + erunt."],
 ["Was heißt adībimus?", ["wir werden herangehen", "wir gingen heran", "wir gehen heran", "wir werden da sein"], "adīre geht wie īre: adībō, adībis … adībimus."],
]
QUIZ["l5"] = [
 ["Bestimme: vidēs", ["2. P. Sg. Präsens", "2. P. Sg. Futur", "2. P. Sg. Imperfekt", "3. P. Sg. Futur"], "Das ē gehört zum Stamm vidē-. Futur wäre vidēbis."],
 ["Bestimme: quaeret", ["3. P. Sg. Futur", "3. P. Sg. Präsens", "3. P. Sg. Imperfekt", "2. P. Sg. Futur"], "Präsens: quaerit. Futur: quaeret."],
 ["Bestimme: rogābat", ["3. P. Sg. Imperfekt", "3. P. Sg. Futur", "3. P. Sg. Präsens", "1. P. Sg. Futur"], "-ba- zeigt das Imperfekt. Futur wäre rogābit."],
 ["Bestimme: audient", ["3. P. Pl. Futur", "3. P. Pl. Präsens", "3. P. Pl. Imperfekt", "2. P. Pl. Futur"], "Präsens: audiunt. Futur: audient."],
 ["Bestimme: erant", ["3. P. Pl. Imperfekt", "3. P. Pl. Futur", "3. P. Pl. Präsens", "3. P. Pl. Perfekt"], "erant = sie waren. Futur: erunt."],
 ["Bestimme: capiēs", ["2. P. Sg. Futur", "2. P. Sg. Präsens", "2. P. Sg. Imperfekt", "1. P. Sg. Futur"], "Präsens: capis. Futur: capiēs."],
 ["Bestimme: vidēmus", ["1. P. Pl. Präsens", "1. P. Pl. Futur", "1. P. Pl. Imperfekt", "1. P. Pl. Perfekt"], "Präsens der e-Konjugation! Futur: vidēbimus."],
 ["Bestimme: ībat", ["3. P. Sg. Imperfekt", "3. P. Sg. Futur", "3. P. Sg. Präsens", "3. P. Pl. Imperfekt"], "ībat = er ging. Futur: ībit, Präsens: it."],
 ["Bestimme: quaerēs", ["2. P. Sg. Futur", "2. P. Sg. Präsens", "2. P. Sg. Imperfekt", "2. P. Pl. Futur"], "Bei der konsonantischen Konjugation ist ē ein Futurzeichen. Präsens: quaeris."],
 ["In welchem Satz steht ein Futur?", ["Mox ad lītus veniēmus.", "Diū ad lītus veniēbāmus.", "Nunc ad lītus venīmus.", "Tandem ad lītus vēnimus."], "veniēmus = wir werden kommen (Kamel). venīmus Präsens, veniēbāmus Imperfekt, vēnimus Perfekt."],
]
QUIZ["l6"] = [
 ["Wie übersetzt du: Hostēs vincētis.", ["Ihr werdet die Feinde besiegen.", "Ihr besiegt die Feinde.", "Ihr habt die Feinde besiegt.", "Die Feinde werden euch besiegen."], "Kein Zeitwort wie mox, also mit „werden“. hostēs ist hier Akkusativ."],
 ["Darfst du Mox patriam novam habēbitis mit Präsens übersetzen?", ["Ja: „Bald habt ihr eine neue Heimat.“ – mox zeigt die Zukunft.", "Nein, Futur immer mit „werden“.", "Ja, das Futur immer mit Präsens.", "Nein, habēbitis ist Imperfekt."], "Regel T7: Mit einem Adverb wie mox darfst du das Präsens nehmen."],
 ["Wie übersetzt du am besten: Tibi futūra dīcam.", ["Ich werde dir die Zukunft voraussagen.", "Ich sagte dir die Zukunft.", "Du wirst mir die Zukunft sagen.", "Ich werde dir zukünftig sagen."], "futūra: erst „zukünftige Dinge“, besser „die Zukunft“ (T8)."],
 ["Was heißt hier omnia? Sibylla omnia dīcet.", ["alles", "alle Menschen", "die Allerbeste", "ganz"], "Neutrum Plural ohne Substantiv: alle Dinge → alles. Die Sibylle wird alles sagen."],
 ["Was heißt multa? Aenēās multa vidēbit.", ["vieles", "viele Männer", "eine große Frau", "oft"], "Neutrum Plural: viele Dinge → vieles. Aeneas wird vieles sehen."],
 ["Ist magna in magna fēmina ein substantiviertes Adjektiv?", ["Nein, es gehört zu fēmina: eine große Frau.", "Ja: große Dinge.", "Ja: Großes.", "Nein, es ist ein Verb."], "Gehört ein Substantiv dazu, ist es kein „Dinge“-Fall."],
 ["Wie übersetzt du: Trōiānī cum Rutulīs pugnābunt.", ["Die Trojaner werden mit den Rutulern kämpfen.", "Die Trojaner kämpften mit den Rutulern.", "Die Trojaner kämpfen mit den Rutulern.", "Die Rutuler werden mit den Trojanern kämpfen."], "pugnābunt = sie werden kämpfen. Subjekt sind die Trojaner."],
 ["Wie übersetzt du: Deī vōs nōn relinquent.", ["Die Götter werden euch nicht verlassen.", "Die Götter verließen euch nicht.", "Ihr werdet die Götter nicht verlassen.", "Die Götter verlassen uns nicht."], "relinquent: konsonantisch, Kamel-Futur. vōs = euch."],
 ["Wie übersetzt du: Labor magnus erit.", ["Die Mühe wird groß sein.", "Die Mühe war groß.", "Die Mühe ist groß.", "Die Arbeit wird klein sein."], "erit = er/sie/es wird sein. labor = die Mühe."],
]
QUIZ["l7"] = [
 ["Wer hilft Aeneas, in die Unterwelt zu kommen?", ["die Sibylle", "Venus", "Lavinia", "Merkur"], "Mit Hilfe der Sibylle steigt Aeneas kurz in die Unterwelt hinab."],
 ["Wen trifft Aeneas in der Unterwelt?", ["seinen Vater Anchises", "seine Frau Kreusa", "König Latinus", "Turnus"], "Anchises ist auf Sizilien gestorben. In der Unterwelt sieht Aeneas ihn wieder."],
 ["Was sagt Anchises voraus?", ["Aeneas wird in Italien ein Volk gründen, das die Welt beherrschen wird.", "Aeneas wird nach Troja zurückkehren.", "Aeneas wird König von Karthago.", "Die Irrfahrten waren umsonst."], "Diese Prophezeiung macht Aeneas Mut."],
 ["Wo gehen die Trojaner in Latium an Land?", ["an der Mündung des Tibers", "in Karthago", "auf Sizilien", "in Troja"], "Sie segeln nach Norden bis zur Tibermündung."],
 ["Wer ist Latinus?", ["der König der Ureinwohner in Latium", "der Sohn von Aeneas", "der Herrscher der Rutuler", "ein trojanischer Soldat"], "Latium ist nach ihm benannt."],
 ["Warum soll Lavinia Aeneas heiraten?", ["Ein Orakel sagt, dass sie einen Fremden heiraten soll.", "Aeneas hat sie entführt.", "Turnus will das so.", "Venus befiehlt es ihr direkt."], "Latinus sieht in Aeneas sofort einen würdigen Schwiegersohn."],
 ["Warum kommt es zum Krieg?", ["Lavinia war schon Turnus versprochen, und Turnus will nicht verzichten.", "Latinus will die Trojaner vertreiben.", "Die Trojaner wollen Latium erobern.", "Die Griechen greifen an."], "Turnus ist der Herrscher der Rutuler."],
 ["Wie endet der Krieg?", ["Im Zweikampf tötet Aeneas Turnus.", "Turnus besiegt Aeneas.", "Sie schließen Frieden ohne Kampf.", "Latinus tötet Turnus."], "Der Zweikampf der Anführer bringt die Entscheidung."],
 ["Welche Sprache wird die gemeinsame Sprache des neuen Volkes?", ["Latein", "Griechisch", "die Sprache der Trojaner", "Etruskisch"], "In diesem Punkt setzen sich die Ureinwohner durch: Latein wird die gemeinsame Sprache."],
 ["Wie heißt die neue Hauptstadt?", ["Lavinium", "Rom", "Troja", "Latium"], "Aeneas benennt sie nach seiner Frau Lavinia."],
 ["Was geschieht nach dem Tod von Aeneas?", ["Sein Volk verehrt ihn als Gott.", "Er wird vergessen.", "Er kehrt als Schatten nach Troja zurück.", "Turnus wird König."], "So wird seine Leistung belohnt."],
 ["Welche Bedeutung hat Aeneas für die römische Geschichte?", ["Er gilt als Stammvater der Römer.", "Er hat die Stadt Rom selbst gegründet.", "Er war der erste römische Kaiser.", "Er hat Troja zerstört."], "Aus Trojanern und Latinern wird ein Volk, aus dem später die Römer hervorgehen. Rom selbst gründet später Romulus."],
 ["Bild C (Luca Giordano) zeigt einen Krieger über einem Mann am Boden. Welches Ereignis ist das?", ["der Zweikampf: Aeneas besiegt Turnus", "Aeneas in der Unterwelt", "die Landung an der Tibermündung", "die Hochzeit mit Lavinia"], "Bild A zeigt die Unterwelt, Bild B die Landung."],
 ["Wer hat die Geschichte von Aeneas aufgeschrieben?", ["Vergil", "Homer", "Caesar", "Romulus"], "Vergil schrieb die Aeneis. Von ihm stammt: Tantae mōlis erat Rōmānam condere gentem."],
 ["Was bedeutet: Tantae mōlis erat Rōmānam condere gentem?", ["So große Mühe kostete es, das römische Volk zu gründen.", "Rom wurde an einem Tag gegründet.", "Die Römer waren ein großes Volk.", "Aeneas hatte große Angst vor den Römern."], "Ein sprichwörtlich gewordenes Vergil-Zitat."],
]
QUIZ["l8"] = [
 ["Was heißt Aenēās ipse?", ["Aeneas selbst", "Aeneas allein", "dieser Aeneas", "Aeneas’ Sohn"], "ipse hebt hervor: selbst."],
 ["Welche Form von ipse passt? templum ___ (Akk. Sg. n.)", ["ipsum", "ipsam", "ipse", "ipsō"], "templum ist Neutrum, Akkusativ Singular → ipsum."],
 ["Welche Form passt? vōcem Sibyllae ___ (Gen. Sg. f.)", ["ipsīus", "ipsae", "ipsam", "ipsārum"], "Genitiv Singular in allen Geschlechtern: ipsīus."],
 ["Wo steht ipse meistens?", ["hinter seinem Bezugswort", "immer am Satzanfang", "immer am Satzende", "vor dem Verb"], "Aenēās ipse, templum ipsum."],
]


# ---------------------------------------------------------------- Trainer-Daten für extra.js
def trainer_data():
    V = {}
    for inf in ALLE:
        f = forms(inf); i = info(inf)
        V[inf] = dict(de=i["de"], t=i["t"], lern=i["lern"], ghost=i["ghost"], st=stamm(inf),
                      pr=f["pr"], im=f["im"], fu=f["fu"], fum=[html_mark(x) for x in f["fum"]])
    return dict(V=V, P=P, W=WERDEN, K=KONJ,
        sets=dict(bo=[v[0] for v in VERBEN if v[2] in "ae"],
                  ka=[v[0] for v in VERBEN if v[2] in "igk"],
                  irr=["esse", "posse", "īre", "adīre", "exīre", "subīre", "adesse"],
                  sort=[v[0] for v in VERBEN] + ["īre", "adīre", "exīre", "subīre"],
                  all=ALLE),
        trap=[["vidēre", "pr", 1], ["vidēre", "pr", 3], ["habēre", "pr", 4], ["quaerere", "fu", 2], ["quaerere", "pr", 2],
              ["quaerere", "fu", 5], ["audīre", "fu", 5], ["audīre", "pr", 5], ["capere", "fu", 1], ["capere", "pr", 1],
              ["rogāre", "im", 2], ["rogāre", "fu", 2], ["vocāre", "im", 5], ["esse", "im", 2], ["esse", "fu", 2],
              ["esse", "im", 5], ["esse", "fu", 5], ["īre", "im", 2], ["īre", "fu", 2], ["īre", "pr", 2], ["vincere", "fu", 4], ["dīcere", "fu", 0]],
        vok=dict(check=vok_typing(CHECK + TEXT), l13=vok_typing(L13 + WDH)))


# ---------------------------------------------------------------- Probe-Arbeit
def task(n, q, body, sol, lines=0, pts=""):
    l = '<div class="lines"></div>' * lines
    p = f'<b class="pts">{pts}</b>' if pts else ""
    return f'<div class="task"><h3>{n}. {q}{p}</h3>{body}{l}<div class="sol">{sol}</div></div>\n'

def probe():
    b = '<h1>Probe-Arbeit Latein: Lektion 13</h1>\n<p class="meta">Zeit: 45 Minuten · Hilfsmittel: keine</p>\n'
    b += '<h2 class="part"><span class="num">I</span> Übersetzung</h2>\n'
    b += '<div class="box"><h3>Die Sibylle sagt Aeneas seine Zukunft voraus</h3><p class="latbig ptext">Sibylla Aenēae dīcit: „Audī, Aenēā! Tibi futūra dīcam. Mox ad lītus Italiae veniētis. Ibi multī hostēs saevī erunt. Diū cum Rutulīs pugnābitis; labor magnus erit. Sed deī vōs nōn relinquent. Tū Turnum vincēs et fīliam rēgis in mātrimōnium dūcēs. Posteā Trōiānī et Latīnī ūnus populus erunt.“</p>'
    b += '<p class="meta">Angaben: Aenēā: Anrede an Aeneas („Aeneas!“) · Rutulī, -ōrum: die Rutuler · in mātrimōnium dūcere: heiraten · ūnus populus: ein einziges Volk · posteā: später</p></div>'
    b += task(1, "Übersetze den Text ins Deutsche.", "", "Die Sibylle sagt zu Aeneas: „Hör zu, Aeneas! Ich werde dir die Zukunft voraussagen. Bald kommt ihr an die Küste Italiens (oder: Bald werdet ihr … kommen). Dort werden viele wilde Feinde sein. Lange werdet ihr mit den Rutulern kämpfen; die Mühe wird groß sein. Aber die Götter werden euch nicht verlassen. Du wirst Turnus besiegen und die Tochter des Königs heiraten. Später werden die Trojaner und die Latiner ein einziges Volk sein.“<br><small>Achte auf: futūra = die Zukunft (T8) · mox + Futur darf Präsens sein (T7) · hostēs = die Feinde · labor = die Mühe.</small>", 9, "20 P.")
    b += '<h2 class="part"><span class="num">II</span> Grammatik</h2>\n'
    tb = lambda rows: '<div class="tbl"><table>' + "".join(f'<tr><td class="lat">{a}</td><td style="width:55%"></td></tr>' for a in rows) + "</table></div>"
    b += task(2, "Schreibe alle Futurformen aus dem Text heraus. Trage sie in zwei Spalten ein: Gespenst-Futur (bo, bi, bu) und Kamel-Futur (am, ē, e). Die Futurformen von esse schreibst du extra auf.", "", "👻 Gespenst: pugnābitis<br>🐪 Kamel: dīcam, veniētis, relinquent, vincēs, dūcēs<br>esse: erunt (2×), erit", 4, "6 P.")
    b += task(3, "Bilde das Futur in derselben Person.", tb(["vocat", "vidēmus", "audiunt", "capis", "est", "potestis", "it", "quaerō"]), "vocābit · vidēbimus · audient · capiēs · erit · poteritis · ībit · quaeram", 0, "8 P.")
    b += task(4, "Bestimme Person und Tempus und übersetze.", tb(["rogābant", "dēligēs", "vidēs", "pūniet", "pugnābō", "quaerit", "erātis", "adībimus"]),
              "rogābant: 3. P. Pl. Imperfekt – sie fragten · dēligēs: 2. P. Sg. Futur – du wirst auswählen · vidēs: 2. P. Sg. Präsens – du siehst · pūniet: 3. P. Sg. Futur – er wird bestrafen · pugnābō: 1. P. Sg. Futur – ich werde kämpfen · quaerit: 3. P. Sg. Präsens – er sucht · erātis: 2. P. Pl. Imperfekt – ihr wart · adībimus: 1. P. Pl. Futur – wir werden herangehen", 0, "8 P.")
    b += task(5, "Für welche Konjugationen gilt das bo-bi-bu-Futur, für welche das Kamel-Futur?", "", "bo-bi-bu (Gespenst): a- und e-Konjugation (dazu īre: ībō). Kamel: i-Konjugation, gemischte und konsonantische Konjugation.", 2, "3 P.")
    b += task(6, "Übersetze zweimal: einmal mit „werden“ und einmal mit Präsens. Begründe, warum das Präsens hier erlaubt ist.", '<p class="latbig">Mox patriam novam habēbitis.</p>', "Bald werdet ihr eine neue Heimat haben. / Bald habt ihr eine neue Heimat. Das Präsens ist erlaubt, weil das Adverb mox (bald) schon zeigt, dass es um die Zukunft geht (T7).", 3, "3 P.")
    b += task(7, "Übersetze. Schreib zuerst die Hilfsübersetzung mit „Dinge“ auf, dann eine bessere.", '<p class="latbig">Aenēās multa nova vidēbit.</p>', "Hilfsübersetzung: Aeneas wird viele neue Dinge sehen. Besser: Aeneas wird viel Neues sehen.", 2, "2 P.")
    b += '<h2 class="part"><span class="num">III</span> Kulturkompetenz</h2>\n'
    b += task(8, "Welche Bedeutung hat Aeneas für die römische Geschichte? Erkläre in ganzen Sätzen.", "", "Aeneas gilt als Stammvater der Römer. In Italien vereint er Trojaner und Latiner zu einem Volk, aus dem die Römer hervorgehen; Latein wird die gemeinsame Sprache. Er gründet Lavinium. Anchises sagt voraus, dass sein Volk die Welt beherrschen wird. Wegen seiner pietās ist er ein Vorbild; nach seinem Tod wird er als Gott verehrt.", 5, "4 P.")
    b += task(9, "Wer ist Turnus, und warum kämpft er gegen Aeneas? Wie endet der Kampf?", "", "Turnus ist der Herrscher der Rutuler. Ihm war Lavinia, die Tochter von König Latinus, versprochen. Er will nicht auf sie verzichten. Deshalb gibt es Krieg. Am Ende tötet Aeneas Turnus im Zweikampf.", 3, "3 P.")
    b += task(10, "Nenne drei deutsche Adjektive, die Aeneas charakterisieren.", "", "zum Beispiel: pflichtbewusst, mutig, tapfer, gottesfürchtig, ausdauernd, verantwortungsvoll", 1, "3 P.")
    b += '<p class="meta noprint">Insgesamt 60 Punkte. Die echte Arbeit kann anders aufgebaut sein. Die Probe-Arbeit hat Claude geschrieben, nicht deine Lehrerin.</p>'
    return b


# ---------------------------------------------------------------- Sketchnote (Merkzettel auf einer Seite)
SKETCH = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Sketchnote Latein Lektion 13</title>
<link href="https://fonts.googleapis.com/css2?family=Kalam:wght@400;700&family=Gochi+Hand&display=swap" rel="stylesheet">
<style>
@page{size:A4 landscape;margin:0}
html,body{margin:0;background:#FFFDF6}
body{width:297mm;height:210mm;font:13.5px/1.35 Kalam,cursive;color:#1E1E2A;position:relative;overflow:hidden}
.t{position:absolute;left:9mm;top:7mm;display:flex;align-items:baseline;gap:5mm}
.t h1{font:400 40px "Gochi Hand",cursive;margin:0;background:#D7E8F5;padding:1mm 4mm;border-radius:3mm}
.t span{font:400 24px "Gochi Hand",cursive}
.when{position:absolute;right:9mm;top:10mm;font:400 18px "Gochi Hand",cursive}
.b{position:absolute;background:#fff;border:2.4px solid #1E1E2A;border-radius:4mm 2mm 5mm 2mm;box-shadow:2.5px 3px 0 #1E1E2A;padding:2.5mm 3.5mm;box-sizing:border-box}
.b.d{border-style:dashed;box-shadow:none;background:transparent}
.b h2{font:400 19px "Gochi Hand",cursive;margin:0 0 1.2mm;display:inline-block;padding:0 2mm;border-radius:2mm}
.b p{margin:.6mm 0}
.lat{font-weight:700}
.tz{color:#C0392B;font-weight:700}
.c1{background:#E3D9F7}.c2{background:#FBE0C8}.c3{background:#D6EFDD}.c4{background:#FFF0A8}.c5{background:#F9D6DE}.c6{background:#D7E8F5}
.mid{position:absolute;left:111mm;top:83mm;width:75mm;height:38mm;border:2.6px solid #1E1E2A;border-radius:50%;background:#D7E8F5;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.mid b{font:400 30px "Gochi Hand",cursive}
table{border-collapse:collapse;font-size:12.5px;line-height:1.25}td{padding:0 2.5mm 0 0}
svg.ar{position:absolute;left:0;top:0;width:297mm;height:210mm;pointer-events:none}
.lab{position:absolute;font-size:12px;color:#444}
</style></head><body>
<svg class="ar" viewBox="0 0 297 210"><defs><marker id="m" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#1E1E2A"/></marker></defs>
<g stroke="#1E1E2A" stroke-width=".7" fill="none" marker-end="url(#m)">
<path d="M117,96 L102,78"/><path d="M180,96 L195,78"/><path d="M148.5,83 L148.5,77"/><path d="M111,106 L101,106"/><path d="M186,106 L196,106"/><path d="M148.5,121 L148.5,131"/>
</g></svg>
<div class="t"><h1>LATEIN</h1><span>Lektion 13 · Das Futur · Aeneas in Italien</span></div>
<div class="when">Arbeit am Donnerstag, 10.12.</div>

<div class="b" style="left:9mm;top:24mm;width:92mm;height:54mm"><h2 class="c1">👻 Gespenst: bo, bi, buuuh!</h2>
<p><b>a- und e-Konjugation</b> (+ īre)</p>
<p>Präsensstamm + <span class="tz">b / bi / bu</span> + <span style="white-space:nowrap">-ō, -s, -t, -mus, -tis, -nt</span></p>
<table><tr><td class="lat">rogā<span class="tz">b</span>ō</td><td class="lat">vidē<span class="tz">b</span>ō</td><td>ich werde …</td></tr>
<tr><td class="lat">rogā<span class="tz">bi</span>s</td><td class="lat">vidē<span class="tz">bi</span>s</td><td>du wirst …</td></tr>
<tr><td class="lat">rogā<span class="tz">bi</span>t</td><td class="lat">vidē<span class="tz">bi</span>t</td><td>er wird …</td></tr>
<tr><td class="lat">rogā<span class="tz">bi</span>mus</td><td class="lat">vidē<span class="tz">bi</span>mus</td><td>wir werden …</td></tr>
<tr><td class="lat">rogā<span class="tz">bi</span>tis</td><td class="lat">vidē<span class="tz">bi</span>tis</td><td>ihr werdet …</td></tr>
<tr><td class="lat">rogā<span class="tz">bu</span>nt</td><td class="lat">vidē<span class="tz">bu</span>nt</td><td>sie werden …</td></tr></table></div>

<div class="b" style="left:107mm;top:24mm;width:83mm;height:53mm"><h2 class="c2">🐪 Kamel: am, ē, e</h2>
<p><b>i-, gemischte, kons. Konjugation</b></p>
<p>Präsensstamm + <span class="tz">a / ē / e</span> + <span style="white-space:nowrap">-m, -s, -t, -mus, -tis, -nt</span></p>
<table><tr><td class="lat">audi<span class="tz">a</span>m</td><td class="lat">capi<span class="tz">a</span>m</td><td class="lat">quaer<span class="tz">a</span>m</td></tr>
<tr><td class="lat">audi<span class="tz">ē</span>s</td><td class="lat">capi<span class="tz">ē</span>s</td><td class="lat">quaer<span class="tz">ē</span>s</td></tr>
<tr><td class="lat">audi<span class="tz">e</span>t</td><td class="lat">capi<span class="tz">e</span>t</td><td class="lat">quaer<span class="tz">e</span>t</td></tr>
<tr><td class="lat">audi<span class="tz">ē</span>mus</td><td class="lat">capi<span class="tz">ē</span>mus</td><td class="lat">quaer<span class="tz">ē</span>mus</td></tr>
<tr><td class="lat">audi<span class="tz">ē</span>tis</td><td class="lat">capi<span class="tz">ē</span>tis</td><td class="lat">quaer<span class="tz">ē</span>tis</td></tr>
<tr><td class="lat">audi<span class="tz">e</span>nt</td><td class="lat">capi<span class="tz">e</span>nt</td><td class="lat">quaer<span class="tz">e</span>nt</td></tr></table></div>

<div class="b" style="left:196mm;top:24mm;width:92mm;height:54mm"><h2 class="c3">✔ esse · posse · īre</h2>
<table><tr><td class="lat">erō</td><td class="lat">poterō</td><td class="lat">ībō</td></tr>
<tr><td class="lat">eris</td><td class="lat">poteris</td><td class="lat">ībis</td></tr>
<tr><td class="lat">erit</td><td class="lat">poterit</td><td class="lat">ībit</td></tr>
<tr><td class="lat">erimus</td><td class="lat">poterimus</td><td class="lat">ībimus</td></tr>
<tr><td class="lat">eritis</td><td class="lat">poteritis</td><td class="lat">ībitis</td></tr>
<tr><td class="lat">erunt</td><td class="lat">poterunt</td><td class="lat">ībunt</td></tr></table>
<p>adesse → <span class="lat">aderō</span> · adīre → <span class="lat">adībō</span> · exīre → <span class="lat">exībō</span></p></div>

<div class="b" style="left:9mm;top:86mm;width:92mm;height:40mm"><h2 class="c6">🔍 Gespenst oder Kamel?</h2>
<p>Schau auf die Lernform:</p>
<p><span class="lat">-āre</span> → 👻 · <span class="lat">-ēre, -eō</span> → 👻</p>
<p><span class="lat">-īre</span>, <span class="lat">-ere</span> (-ō oder -iō) → 🐪</p>
<p>Ausnahme: <span class="lat">īre → ībō</span> 👻</p></div>

<div class="mid"><b>FUTUR</b><span>Tempus der Zukunft</span><span>werden + Grundform</span></div>

<div class="b" style="left:196mm;top:86mm;width:92mm;height:40mm"><h2 class="c5">⚠ Achtung, Falle!</h2>
<p><span class="lat">rogābat</span> war · <span class="lat">rogā<span class="tz">bi</span>t</span> wird</p>
<p><span class="lat">vidēs</span> = du siehst (Präsens!)</p>
<p><span class="lat">quaerit</span> sucht · <span class="lat">quaer<span class="tz">e</span>t</span> wird suchen</p>
<p><span class="lat">erat</span> war · <span class="lat">erit</span> wird sein · <span class="lat">erant / erunt</span></p></div>

<div class="b d" style="left:9mm;top:134mm;width:92mm;height:68mm"><h2 class="c4">✎ Übersetzen (T7, T8)</h2>
<p><b>T7:</b> mit Zeitwort wie <span class="lat">mox</span> darf es Präsens sein:</p>
<p><span class="lat">Mox patriam novam habēbitis.</span><br>Bald habt ihr eine neue Heimat.</p>
<p><b>T8:</b> Neutrum Plural ohne Substantiv → „Dinge“</p>
<p><span class="lat">futūra</span> → zukünftige Dinge → <b>die Zukunft</b></p>
<p><span class="lat">multa</span> → vieles · <span class="lat">omnia</span> → alles</p></div>

<div class="b" style="left:107mm;top:134mm;width:83mm;height:68mm"><h2 class="c6">🏛 Aeneas in Italien</h2>
<p>Unterwelt mit der <b>Sibylle</b>: Vater <b>Anchises</b> sagt ein Weltreich voraus.</p>
<p>Landung an der <b>Tibermündung</b> · König <b>Latinus</b> · Tochter <b>Lavinia</b></p>
<p><b>Turnus</b> (Rutuler) → Krieg → Zweikampf: Aeneas siegt.</p>
<p>Hochzeit · ein Volk · Sprache <b>Latein</b> · Stadt <b>Lavinium</b> · nach dem Tod als Gott verehrt</p></div>

<div class="b d" style="left:196mm;top:134mm;width:92mm;height:68mm"><h2 class="c3">★ Bedeutung für Rom</h2>
<p>Aeneas = <b>Stammvater der Römer</b>.</p>
<p>Aus Trojanern + Latinern wird ein Volk → später die Römer.</p>
<p>Vorbild: <b>pius</b> = pflichtbewusst, mutig, tapfer</p>
<p class="lat">Tantae mōlis erat Rōmānam condere gentem.</p>
<p>So viel Mühe kostete es, das römische Volk zu gründen. (Vergil)</p>
<p><b>Vokabeln:</b> labor · pūnīre · sinere · dēbēre · hostis · prīmum · saevus · eius · pugnāre</p></div>
</body></html>"""


# ---------------------------------------------------------------- Seiten
HEAD = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} – Latein</title>
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Marcellus&display=swap" rel="stylesheet">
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
<script src="extra.js?v={ver}"></script>
</body>
</html>
"""
EXTRA_CSS = """
/* Latein */
.lat,.latbig{font-family:"Marcellus","Palatino Linotype",Palatino,Georgia,serif}
.latbig{font-size:1.25rem;margin:.6rem 0 .2rem}
.tz{color:var(--bad);font-weight:700}
table.ft td,table.ft th{white-space:nowrap}
table.ft td small,.box td small{color:var(--muted)}
.ghostbox{border-left:6px solid var(--violet)}
.camelbox{border-left:6px solid var(--th)}
.warn{border-left:6px solid var(--bad)}
.musterantw{background:var(--violetbg);border-radius:10px;padding:.7rem .9rem}
.ptext{line-height:1.8}
.tr-q{font-size:1.15rem;margin:.2rem 0 .8rem}
.tr-big{font-family:"Marcellus",Georgia,serif;font-size:1.9rem;display:block;margin:.3rem 0}
.tr-in{display:flex;gap:.5rem}
.tr-in input{flex:1;min-width:0;font:1.35rem "Marcellus",Georgia,serif;padding:.6rem .8rem;border:2px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);-webkit-appearance:none}
.tr-in input:focus{outline:3px solid var(--violet);outline-offset:1px}
.tr-in input.right{border-color:var(--ok);background:var(--okbg)}.tr-in input.wrong{border-color:var(--bad);background:var(--badbg)}
.tr-two{display:grid;grid-template-columns:1fr 1fr;gap:.6rem}
.tr-two .opt,.tr-three .opt{text-align:center;font-weight:700;font-size:1.15rem;padding:1rem .5rem}
.tr-three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:.5rem}
.tr-again{color:var(--th);font-weight:700;font-size:.9rem;margin:0 0 .3rem}
@media (max-width:420px){.tr-three{grid-template-columns:1fr}}
"""

def nav(cur):
    items = [("../index.html", "← Fächer", None), ("index.html", "🏠 Start", "start")]
    items += [(s["file"], s["nav"], s["id"]) for s in STEPS]
    items.append(("sketchnote.html", "🗺️ Sketchnote", "sketch"))
    items.append(("l12.html", "↺ Lektion 12", "l12"))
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

# Trainer pro Thema: (Überschrift, Hinweis, HTML)
TRAINER = {
 "l1": [("Vokabeln tippen", "Du siehst das deutsche Wort. Tippe das lateinische Wort (nur das erste Wort der Lernform). Längenstriche wie ā musst du nicht tippen.", '<div class="box" data-trainer="vok" data-set="check"></div>')],
 "lv": [("Vokabeln tippen", "Du siehst das deutsche Wort. Tippe das lateinische Wort (nur das erste Wort der Lernform). Längenstriche wie ā musst du nicht tippen.", '<div class="box" data-trainer="vok" data-set="l13"></div>')],
 "l2": [("Futur bilden", "Bilde die Futurform und tippe sie ein. Längenstriche musst du nicht tippen.", '<div class="box" data-trainer="build" data-set="bo"></div>')],
 "l3": [("Gespenst oder Kamel?", "Schau dir die Lernform an. Welches Futur hat das Verb?", '<div class="box" data-trainer="sort"></div>'),
        ("Futur bilden", "Jetzt mit dem Kamel. Tippe die Form ein.", '<div class="box" data-trainer="build" data-set="ka"></div>')],
 "l4": [("Futur bilden", "esse, posse, īre, adesse, adīre, exīre und subīre. Tippe die Form ein.", '<div class="box" data-trainer="build" data-set="irr"></div>')],
 "l5": [("Präsens, Imperfekt oder Futur?", "Tippe auf das richtige Tempus. Hier sind extra viele Fallen dabei!", '<div class="box" data-trainer="which"></div>'),
        ("Alles gemischt bilden", "Jetzt alle Verben durcheinander. Tippe die Futurform ein.", '<div class="box" data-trainer="build" data-set="all"></div>')],
}

def main():
    _check()
    os.makedirs(OUT, exist_ok=True)
    # alte Einzelseite Lektion 12 als Wiederholung behalten
    old = os.path.join(OUT, "index.html")
    if os.path.exists(old) and "Lektion 12" in open(old, encoding="utf-8").read()[:400]:
        shutil.move(old, os.path.join(OUT, "l12.html"))
    keep = {"l12.html"}
    for f in os.listdir(OUT):
        if f not in keep:
            os.remove(os.path.join(OUT, f))
    # Start
    b = f'<h1>Latein</h1>\n<p class="sub">Lateinarbeit Nr. 2 am {ARBEIT} · Lektion 13: Aeneas in Italien</p>\n'
    b += '<div class="box merke"><h3>So lernst du</h3><p>Mach die Themen <b>der Reihe nach</b>. Jedes Thema ist eine eigene Seite: erst lesen, dann Karten, dann üben. Unten tippst du auf <b>„Fertig ✓“</b>.</p>'
    b += '<p><b>Plan:</b> Montag 1–3 · Dienstag 4–6 · Mittwoch 7–8, Großes Quiz und Probe-Arbeit.</p>'
    b += '<p><b>Wenig Zeit?</b> Dann mach unbedingt <b>2 Vokabeln</b>, <b>3 Gespenst</b>, <b>4 Kamel</b>, <b>6 Achtung!</b> und <b>8 Aeneas</b>.</p><p class="meta" id="st-left"></p></div>\n'
    for i, s in enumerate(STEPS):
        b += f'<a class="step" data-step="{s["id"]}" href="{s["file"]}"><span class="num">{i+1}</span><span class="stxt"><b>{s["title"]}</b><span class="meta"> · {s["dur"]}</span><br><span class="meta">{s["desc"]}</span></span></a>\n'
    b += '<a class="step extra" href="sketchnote.html"><span class="num">🗺️</span><span class="stxt"><b>Sketchnote: alles auf einen Blick</b><br><span class="meta">Das ganze Thema auf einer Seite, mit PDF zum Ausdrucken.</span></span></a>\n'
    b += '<div class="box" id="st-all" hidden><h3>🎉 Optimē! Alles geschafft!</h3><p>Du bist gut vorbereitet. Am Abend vor der Arbeit: Sketchnote anschauen und das große Quiz nochmal machen.</p></div>\n'
    b += '<p><button class="btn ghost small" id="st-reset">Alle Haken löschen</button></p>'
    b += '<div class="oldlist" style="margin-top:2rem"><h2 class="part" style="font-size:1.15rem">Zum Wiederholen</h2>'
    b += '<a class="step extra" href="l12.html"><span class="num">↺</span><span class="stxt"><b>Lektion 12 (Arbeit vom 12.11.)</b><br><span class="meta">Imperfekt und Perfekt, Pronomina, Aeneas flieht aus Troja</span></span></a></div>\n'
    write("index.html", page("start", "Start", b))
    # Themen
    for i, s in enumerate(TOPICS):
        t = s["id"]
        b = f'<p class="crumb">Thema {i+1} von {len(TOPICS)}</p>\n<h1>{s["title"]}</h1>\n'
        b += part(1, "Lesen", "Lies alles einmal in Ruhe durch.") + LESEN[t]
        b += part(2, "Karten", "Überleg dir die Antwort. Dann tippe auf die Karte.") + '<div id="cards"></div>\n'
        n = 3
        for name, hint, html in TRAINER.get(t, []):
            b += part(n, name, hint) + html + "\n"; n += 1
        b += part(n, "Quiz", "Tippe auf die richtige Antwort.") + '<div id="quiz"></div>\n'
        b += nextbtn(i)
        write(s["file"], page(t, s["title"], b))
    # Großes Quiz
    b = '<h1>Großes Quiz</h1>\n<p class="hint">Jedes Mal kommen 30 zufällige Fragen aus allen Themen. Ziel: höchstens 5 Fehler. Danach einfach nochmal – es kommen andere Fragen.</p>\n<div id="quiz"></div>\n'
    b += part("+", "Formen-Mix", "Noch mehr Formen: Präsens, Imperfekt oder Futur?") + '<div class="box" data-trainer="which"></div>\n' + nextbtn(len(TOPICS))
    write("gemischt.html", page("gem", "Großes Quiz", b))
    # Probe
    tools = '<div class="row noprint"><button class="btn ghost" data-sol>Lösungen zeigen</button><button class="btn" data-print="0">Drucken</button><button class="btn ghost" data-print="1">Mit Lösungen drucken</button></div>\n'
    b = '<p class="hint noprint">So geht\'s: Drucke die Probe-Arbeit aus oder schreib auf Papier. Nimm dir 45 Minuten. Erst danach tippst du auf „Lösungen zeigen“ und vergleichst.</p>\n' + tools + probe() + "\n" + nextbtn(len(STEPS) - 1)
    write("probe.html", page("probe", "Probe-Arbeit", b))
    # Sketchnote
    sk = os.path.join(ROOT, "_build", "sketchnotes")
    open(os.path.join(sk, "latein.html"), "w", encoding="utf-8").write(SKETCH)
    if os.path.exists(os.path.join(sk, "latein.png")):
        shutil.copy(os.path.join(sk, "latein.png"), os.path.join(OUT, "sketchnote.png"))
        shutil.copy(os.path.join(sk, "latein.pdf"), os.path.join(OUT, "sketchnote.pdf"))
    b = '<h1>Sketchnote: alles auf einen Blick</h1>\n'
    b += '<p class="hint">Hier siehst du das ganze Thema auf einer Seite. Schau zuerst in die Mitte, dann folge den Pfeilen. Tippe auf das Bild, um es groß zu sehen.</p>\n'
    b += f'<p class="noprint"><a class="btn" href="sketchnote.pdf?v={VER}">PDF zum Ausdrucken</a></p>\n'
    b += f'<a href="sketchnote.png?v={VER}"><img src="sketchnote.png?v={VER}" alt="Sketchnote Latein: Futur und Aeneas in Italien auf einer Seite" style="display:block;width:100%;height:auto;border:1px solid #ccc;border-radius:12px"></a>\n'
    write("sketchnote.html", page("sketch", "Sketchnote", b))
    # Skripte
    js = open(os.path.join(ROOT, "_build", "app.src.js"), encoding="utf-8").read()
    js = js.replace('"chem-', '"lat-l13-')
    old_q = 'const list=page==="gem"?D.topics.flatMap(t=>D.quiz[t]):D.quiz[page]'
    assert old_q in js
    js = js.replace(old_q, 'const list=page==="gem"?shuffle(D.topics.flatMap(t=>D.quiz[t])).slice(0,30):D.quiz[page]')
    data = dict(cards=CARDS, quiz=QUIZ, steps=[s["id"] for s in STEPS], topics=[s["id"] for s in TOPICS])
    write("app.js", js.replace("__DATA__", json.dumps(data, ensure_ascii=False)))
    ex = open(os.path.join(ROOT, "_build", "latein.extra.js"), encoding="utf-8").read()
    write("extra.js", ex.replace("__LAT__", json.dumps(trainer_data(), ensure_ascii=False)))
    write("app.css", open(os.path.join(ROOT, "_build", "app.css"), encoding="utf-8").read() + EXTRA_CSS)
    for t in QUIZ:
        for q in QUIZ[t]:
            assert len(set(q[1])) == len(q[1]), q
    print("gebaut:", sorted(os.listdir(OUT)))

if __name__ == "__main__":
    main()
