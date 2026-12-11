#!/usr/bin/env python3
"""Baut die Mathe-Seiten (Prozentrechnung, Klassenarbeit am 16.12.2026) nach ../mathe/.
Eine Seite pro Thema, gemeinsame Bausteine aus app.src.js + app.css, Trainer in mathe.extra.js.
Grundlage: Odas Heft (%-Rechnung, Zahlen-/Situationsverständnis, Formeldreieck vom 3.12., %-Rechnung als Dreisatz),
Buch S. 64/65 (Nr. 1–8, 11–15) und Arbeitsheft S. 20/21.
Aufruf: python3 _build/mathe.py"""
import json, os, random, shutil
from fractions import Fraction as Fr

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "mathe")
VER = "1"
ARBEIT = "Mittwoch, 16.12."

TOPICS = [
 dict(id="m1", file="anteile.html", nav="Anteile", title="Prozent, Bruch, Dezimalzahl", dur="15 Minuten", desc="50 % = ½ = 0,5 – und warum das alles dasselbe ist."),
 dict(id="m2", file="woerter.html", nav="Pellworm", title="Grundwert, Prozentwert, Prozentsatz", dur="10 Minuten", desc="Die drei wichtigen Wörter. Und die Insel Pellworm."),
 dict(id="m3", file="dreieck.html", nav="Dreieck", title="Das Formeldreieck", dur="10 Minuten", desc="Zuhalten, was du suchst – und die Formel steht da."),
 dict(id="m4", file="prozentwert.html", nav="Pw", title="Den Prozentwert ausrechnen", dur="15 Minuten", desc="Pw = p% · Gw: 40 % von 200 € sind 80 €."),
 dict(id="m5", file="prozentsatz.html", nav="p%", title="Den Prozentsatz ausrechnen", dur="15 Minuten", desc="p% = Pw : Gw, und dann in Prozent umrechnen."),
 dict(id="m6", file="grundwert.html", nav="Gw", title="Den Grundwert ausrechnen", dur="15 Minuten", desc="Gw = Pw : p%: Wie groß ist das Ganze?"),
 dict(id="m7", file="dreisatz.html", nav="Dreisatz", title="Dreisatz geht IMMER", dur="15 Minuten", desc="Erst auf 1 % runter, dann hoch."),
 dict(id="m8", file="schaetzen.html", nav="Schätzen", title="Schätzen und Fallen", dur="15 Minuten", desc="Ohne Taschenrechner überschlagen. Und die gemeinen Aufgaben."),
 dict(id="m9", file="buch.html", nav="Buch-Lösungen", title="Buch und Arbeitsheft: Lösungen", dur="60 Minuten", desc="Die Übungsaufgaben für die Arbeit: erst auf Papier, dann vergleichen."),
]
EXTRA = [
 dict(id="gem", file="gemischt.html", nav="Großes Quiz", title="Großes Quiz: alles gemischt", dur="15 Minuten", desc="Jedes Mal 30 zufällige Fragen aus allen Themen."),
 dict(id="probe", file="probe.html", nav="Probe-Arbeit", title="Probe-Arbeit", dur="45 Minuten", desc="Wie die echte Arbeit, auf Papier. Am besten am Dienstag."),
]
STEPS = TOPICS + EXTRA
for _i, _s in enumerate(STEPS):
    _s["nav"] = f"{_i+1} {_s['nav']}"

# ---------------------------------------------------------------- Hilfen
def f(x, nd=2):
    """Zahl auf Deutsch: 12,5 · 29 412 · 0,72"""
    x = Fr(x) if not isinstance(x, float) else x
    v = round(float(x), nd)
    if abs(v - round(v)) < 1e-9:
        s = str(int(round(v)))
    else:
        s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    neg = s.startswith("-"); s = s.lstrip("-")
    if "." in s:
        g, d = s.split(".")
    else:
        g, d = s, ""
    if len(g) > 4:
        g = f"{int(g):,}".replace(",", " ")
    return ("−" if neg else "") + g + ("," + d if d else "")

def fr(a, b):
    return f'<span class="fr"><i>{a}</i><i>{b}</i></span>'

PW = '<b class="r-pw">Pw</b>'
GW = '<b class="r-gw">Gw</b>'
PS = '<b class="r-ps">p%</b>'
F_PW = f'{PW} = {PS} · {GW}'
F_PS = f'{PS} = {PW} : {GW}'
F_GW = f'{GW} = {PW} : {PS}'
def pw(t): return f'<span class="r-pw">{t}</span>'
def gw(t): return f'<span class="r-gw">{t}</span>'
def ps(t): return f'<span class="r-ps">{t}</span>'

def ds(head, rows, ops):
    """Dreisatz-Tabelle wie im Heft: zwei Spalten, Pfeile mit Rechenschritt auf beiden Seiten."""
    h = f'<table class="ds"><tr><th>{head[0]}</th><th>{head[1]}</th></tr>'
    for i, (a, b) in enumerate(rows):
        h += f'<tr><td>{a}</td><td>{b}</td></tr>'
        if i < len(ops):
            h += f'<tr class="op"><td>{ops[i]} ↓</td><td>↓ {ops[i]}</td></tr>'
    return h + '</table>'

OV = lambda d: f'<span class="ov">{d}</span>'
THIRD = "33" + fr(1, 3)
TWOTH = "66" + fr(2, 3)

# ---------------------------------------------------------------- Prozent, Bruch, Dezimal (Trainer)
CONV_SRC = [  # (Bruch, Prozent-HTML, Dezimal-HTML, Hinweis)
 (Fr(1, 2), "50 %", "0,5", "50 % = die Hälfte"),
 (Fr(1, 4), "25 %", "0,25", "25 % = ein Viertel"),
 (Fr(3, 4), "75 %", "0,75", "75 % = drei Viertel"),
 (Fr(1, 5), "20 %", "0,2", "20 % = ein Fünftel"),
 (Fr(2, 5), "40 %", "0,4", "40 % = 40 von 100 = 4 von 10 = 2 von 5"),
 (Fr(3, 5), "60 %", "0,6", ""),
 (Fr(1, 10), "10 %", "0,1", "10 % = ein Zehntel"),
 (Fr(1, 100), "1 %", "0,01", "1 % = ein Hundertstel"),
 (Fr(1, 8), "12,5 %", "0,125", "12,5 % = ein Achtel = die Hälfte von 25 %"),
 (Fr(1, 3), THIRD + " %", "0," + OV(3), "Ein Drittel: 0,333… (die 3 wiederholt sich)"),
 (Fr(2, 3), TWOTH + " %", "0," + OV(6), "Zwei Drittel: 0,666… (die 6 wiederholt sich)"),
 (Fr(1, 20), "5 %", "0,05", "5 % = die Hälfte von 10 %"),
 (Fr(1, 50), "2 %", "0,02", ""),
 (Fr(3, 10), "30 %", "0,3", ""),
]
def _check_conv():
    for q, p, d, _ in CONV_SRC:
        if q.denominator in (3,):
            continue
        assert p == f(q * 100) + " %", (q, p)
        assert d == f(q, 3), (q, d)
_check_conv()
CONV = [[p, fr(q.numerator, q.denominator), d, h] for q, p, d, h in CONV_SRC]

# ---------------------------------------------------------------- Sachaufgaben (Gw, p, Pw) in drei Fragen
SCEN = [
 dict(gw=25, p=40, pw=10, unit="", gwt="25 Kinder", pwt="10 Jungen",
      q_pw="In einer Klasse sind 25 Kinder. 40 % davon sind Jungen. Wie viele Jungen sind es?",
      q_ps="In einer Klasse sind 25 Kinder. 10 davon sind Jungen. Wie viel Prozent der Kinder sind Jungen?",
      q_gw="In einer Klasse sind 10 Jungen. Das sind 40 % aller Kinder. Wie viele Kinder hat die Klasse?",
      a_pw="Es sind 10 Jungen.", a_ps="40 % der Kinder sind Jungen.", a_gw="Die Klasse hat 25 Kinder."),
 dict(gw=80, p=25, pw=20, unit="€", gwt="80 €", pwt="20 €",
      q_pw="Eine Jacke kostet 80 €. Es gibt 25 % Rabatt. Wie viel Euro spart man?",
      q_ps="Eine Jacke kostet 80 €. Mit Rabatt spart man 20 €. Wie viel Prozent Rabatt sind das?",
      q_gw="Bei 25 % Rabatt spart man bei einer Jacke 20 €. Wie viel hat die Jacke vorher gekostet?",
      a_pw="Man spart 20 €.", a_ps="Das sind 25 % Rabatt.", a_gw="Die Jacke hat vorher 80 € gekostet."),
 dict(gw=600, p=15, pw=90, unit="", gwt="600 Kinder", pwt="90 Kinder",
      q_pw="Eine Schule hat 600 Schülerinnen und Schüler. 15 % kommen mit dem Fahrrad. Wie viele sind das?",
      q_ps="Von 600 Schülerinnen und Schülern kommen 90 mit dem Fahrrad. Wie viel Prozent sind das?",
      q_gw="90 Schülerinnen und Schüler kommen mit dem Fahrrad. Das sind 15 % aller Kinder der Schule. Wie viele Kinder hat die Schule?",
      a_pw="90 Kinder kommen mit dem Fahrrad.", a_ps="15 % kommen mit dem Fahrrad.", a_gw="Die Schule hat 600 Kinder."),
 dict(gw=30, p=20, pw=6, unit="€", gwt="30 €", pwt="6 €",
      q_pw="Mia bekommt 30 € Taschengeld im Monat. Sie spart 20 % davon. Wie viel Euro spart sie?",
      q_ps="Mia bekommt 30 € Taschengeld im Monat. Sie spart 6 €. Wie viel Prozent spart sie?",
      q_gw="Mia spart 6 € im Monat. Das sind 20 % ihres Taschengelds. Wie viel Taschengeld bekommt sie?",
      a_pw="Mia spart 6 €.", a_ps="Mia spart 20 %.", a_gw="Mia bekommt 30 € Taschengeld."),
 dict(gw=12, p=75, pw=9, unit="km", gwt="12 km", pwt="9 km",
      q_pw="Eine Wanderung ist 12 km lang. Die Gruppe hat schon 75 % geschafft. Wie viele Kilometer sind das?",
      q_ps="Eine Wanderung ist 12 km lang. Die Gruppe ist schon 9 km gelaufen. Wie viel Prozent hat sie geschafft?",
      q_gw="Eine Gruppe ist schon 9 km gewandert. Das sind 75 % der ganzen Strecke. Wie lang ist die Wanderung?",
      a_pw="Die Gruppe ist schon 9 km gelaufen.", a_ps="Sie hat 75 % geschafft.", a_gw="Die Wanderung ist 12 km lang."),
 dict(gw=400, p=30, pw=120, unit="MB", gwt="400 MB", pwt="120 MB",
      q_pw="Eine Datei ist 400 MB groß. 30 % sind schon heruntergeladen. Wie viel MB sind das?",
      q_ps="Von einer 400 MB großen Datei sind 120 MB heruntergeladen. Wie viel Prozent sind das?",
      q_gw="120 MB sind schon heruntergeladen. Die Anzeige sagt: 30 %. Wie groß ist die ganze Datei?",
      a_pw="120 MB sind heruntergeladen.", a_ps="30 % sind heruntergeladen.", a_gw="Die Datei ist 400 MB groß."),
 dict(gw=5, p=20, pw=1, unit="ℓ", gwt="5 ℓ", pwt="1 ℓ",
      q_pw="Es gibt 5 ℓ Bowle. 20 % davon sind Orangensaft. Wie viel Liter Orangensaft sind das?",
      q_ps="In 5 ℓ Bowle ist 1 ℓ Orangensaft. Wie viel Prozent der Bowle sind Orangensaft?",
      q_gw="In einer Bowle ist 1 ℓ Orangensaft. Das sind 20 % der ganzen Bowle. Wie viel Liter Bowle sind es?",
      a_pw="Es ist 1 ℓ Orangensaft.", a_ps="20 % der Bowle sind Orangensaft.", a_gw="Es sind 5 ℓ Bowle."),
 dict(gw=40, p=85, pw=34, unit="", gwt="40 Punkte", pwt="34 Punkte",
      q_pw="In einem Test gibt es 40 Punkte. Lea hat 85 % geschafft. Wie viele Punkte hat sie?",
      q_ps="In einem Test gibt es 40 Punkte. Lea hat 34 Punkte. Wie viel Prozent sind das?",
      q_gw="Lea hat 34 Punkte. Das sind 85 % der Punkte im Test. Wie viele Punkte gibt es insgesamt?",
      a_pw="Lea hat 34 Punkte.", a_ps="Lea hat 85 % geschafft.", a_gw="Es gibt 40 Punkte."),
 dict(gw=300, p=12, pw=36, unit="", gwt="300 Stimmen", pwt="36 Stimmen",
      q_pw="Bei der Wahl zum Schülersprecher werden 300 Stimmen abgegeben. Ben bekommt 12 %. Wie viele Stimmen sind das?",
      q_ps="Bei der Wahl zum Schülersprecher werden 300 Stimmen abgegeben. Ben bekommt 36 Stimmen. Wie viel Prozent sind das?",
      q_gw="Ben bekommt 36 Stimmen. Das sind 12 % aller Stimmen. Wie viele Stimmen wurden abgegeben?",
      a_pw="Ben bekommt 36 Stimmen.", a_ps="Ben bekommt 12 %.", a_gw="Es wurden 300 Stimmen abgegeben."),
 dict(gw=800, p=5, pw=40, unit="g", gwt="800 g", pwt="40 g",
      q_pw="Ein Kuchenteig wiegt 800 g. 5 % davon sind Zucker. Wie viel Gramm Zucker sind das?",
      q_ps="In 800 g Kuchenteig sind 40 g Zucker. Wie viel Prozent sind das?",
      q_gw="In einem Kuchenteig sind 40 g Zucker. Das sind 5 % des Teigs. Wie schwer ist der Teig?",
      a_pw="Es sind 40 g Zucker.", a_ps="5 % des Teigs sind Zucker.", a_gw="Der Teig wiegt 800 g."),
 dict(gw=20, p=35, pw=7, unit="", gwt="20 Spiele", pwt="7 Spiele",
      q_pw="Ein Verein hat 20 Spiele gespielt und 35 % davon gewonnen. Wie viele Spiele sind das?",
      q_ps="Ein Verein hat 20 Spiele gespielt und 7 davon gewonnen. Wie viel Prozent sind das?",
      q_gw="Ein Verein hat 7 Spiele gewonnen. Das sind 35 % aller Spiele. Wie viele Spiele hat er gespielt?",
      a_pw="Der Verein hat 7 Spiele gewonnen.", a_ps="Er hat 35 % gewonnen.", a_gw="Er hat 20 Spiele gespielt."),
 dict(gw=50, p=60, pw=30, unit="ℓ", gwt="50 ℓ", pwt="30 ℓ",
      q_pw="Ein Tank fasst 50 ℓ. Er ist zu 60 % gefüllt. Wie viel Liter sind drin?",
      q_ps="Ein Tank fasst 50 ℓ. Es sind 30 ℓ drin. Zu wie viel Prozent ist er gefüllt?",
      q_gw="In einem Tank sind 30 ℓ. Er ist damit zu 60 % gefüllt. Wie viel Liter passen in den Tank?",
      a_pw="Es sind 30 ℓ drin.", a_ps="Der Tank ist zu 60 % gefüllt.", a_gw="In den Tank passen 50 ℓ."),
]
for s in SCEN:
    assert Fr(s["gw"]) * Fr(s["p"]) / 100 == Fr(s["pw"]), s
    for k, v in (("gw", "gwt"), ("pw", "pwt")):
        assert s[v].startswith(f(s[k]) + " "), s[v]
    for k in ("pw", "ps", "gw"):  # in jeder Frage stehen genau die zwei gegebenen Zahlen
        q = s["q_" + k]
        has = {"gw": f(s["gw"]) in q.split() or f(s["gw"]) + "-ℓ" in q, "pw": f(s["pw"]) in q.split(), "ps": f(s["p"]) + " %" in q}
        for x in ("gw", "pw", "ps"):
            if x != k:
                assert has[x], (k, x, q)
    s["pst"] = f(s["p"]) + " %"

# Reine Rechenaufgaben (zufällig, aber geprüft)
def pure():
    rnd = random.Random(16122026)
    P = [1, 2, 4, 5, 10, 12.5, 15, 20, 25, 30, 40, 50, 60, 75, 80, 90]
    G = [20, 40, 50, 60, 80, 120, 150, 160, 200, 240, 250, 300, 360, 400, 450, 500, 600, 800, 1200]
    U = ["€", "kg", "m", "ℓ", "g", "km"]
    out = {"pw": [], "ps": [], "gw": []}
    seen = set()
    while min(len(v) for v in out.values()) < 25:
        p, g, u = Fr(str(rnd.choice(P))), rnd.choice(G), rnd.choice(U)
        w = g * p / 100
        if (w * 10).denominator != 1 or (p, g) in seen:
            continue
        seen.add((p, g))
        k = rnd.choice(["pw", "ps", "gw"])
        if len(out[k]) >= 25:
            continue
        d = dict(gw=float(g), p=float(p), pw=float(w), unit=u)
        if k == "pw":
            d["q"] = f"Berechne <b>{f(p)} %</b> von <b>{f(g)} {u}</b>."
        elif k == "ps":
            if w == 0: continue
            d["q"] = f"Wie viel Prozent sind <b>{f(w)} {u}</b> von <b>{f(g)} {u}</b>?"
        else:
            d["q"] = f"<b>{f(w)} {u}</b> sind <b>{f(p)} %</b>. Wie groß ist der Grundwert?"
        out[k].append(d)
    return out
PURE = pure()

# Dreisatz-Aufgaben aus den Sachaufgaben
def ds_items():
    out = []
    for s in SCEN:
        u = s["unit"]; us = (" " + u) if u else ""
        g, p, w = Fr(s["gw"]), Fr(s["p"]), Fr(s["pw"])
        one_pw, one_gw = g / 100, w / p
        for v in (one_pw, one_gw):
            assert (v * 100).denominator == 1, (s, v)
        out.append(dict(q=s["q_pw"] + " <b>Rechne mit dem Dreisatz.</b>", unit=u,
            rows=[["100 %", s["gwt"]], ["1 %", f(one_pw) + us], [f(p) + " %", s["pwt"]]],
            ops=[[": 100", ": 100"], ["· " + f(p), "· " + f(p)]], v1=float(one_pw), v2=float(w), a=s["a_pw"]))
        out.append(dict(q=s["q_gw"] + " <b>Rechne mit dem Dreisatz.</b>", unit=u,
            rows=[[f(p) + " %", s["pwt"]], ["1 %", f(one_gw) + us], ["100 %", s["gwt"]]],
            ops=[[": " + f(p), ": " + f(p)], ["· 100", "· 100"]], v1=float(one_gw), v2=float(g), a=s["a_gw"]))
    return out
DS = ds_items()

# Schätzaufgaben: erste Antwort richtig
EST = [
 dict(q="Etwa wie viel sind <b>9,8 % von 2 012 €</b>?", o=["≈ 200 €", "≈ 20 €", "≈ 2 000 €"],
      w="9,8 % ≈ 10 % und 2 012 € ≈ 2 000 €. 10 % von 2 000 € = 200 €.", chk=(0.098 * 2012, 200)),
 dict(q="Anton bekommt <b>4,5 %</b> Gewinn auf <b>39 750 €</b>. Wie viel Euro? (Arbeitsheft S. 20, Nr. 18a)", o=["1 788,75 €", "178,75 €", "17 887,50 €"],
      w="4,5 % ≈ 5 % und 39 750 € ≈ 40 000 €. 5 % von 40 000 € sind 2 000 €. Etwas weniger: 1 788,75 €.", chk=(0.045 * 39750, 1788.75)),
 dict(q="Stefan hat schon <b>23 von 30</b> Trainingsversuchen gemacht. Wie viel Prozent sind das? (AH S. 20, Nr. 18b)", o=["76,7 %", "56 %", "86,5 %"],
      w="24 von 30 wären 80 % (24 : 30 = 0,8). 23 ist etwas weniger, also knapp unter 80 %: 76,7 %.", chk=(23 / 30 * 100, 76.7)),
 dict(q="<b>5,6 %</b> von <b>241 643</b> Einwohnern haben ein Motorrad. Wie viele sind das? (AH S. 20, Nr. 18c)", o=["13 532", "10 234", "23 456"],
      w="5 % von 240 000 sind 12 000. 6 % sind 14 400. Die Lösung liegt dazwischen: 13 532.", chk=(0.056 * 241643, 13532)),
 dict(q="Julia hat <b>140 €</b> von <b>250 €</b> gespart. Wie viel Prozent? (AH S. 20, Nr. 18d)", o=["56 %", "66 %", "75 %"],
      w="125 € wären 50 % (die Hälfte). 140 € ist etwas mehr. Genau: 140 : 250 = 0,56 = 56 %.", chk=(140 / 250 * 100, 56)),
 dict(q="<b>23 Zelte</b> stehen schon. Das sind <b>ungefähr 70 %</b> des Platzes. Wie viele Zelte passen insgesamt? (AH S. 20, Nr. 18e)", o=["33", "30", "31"],
      w="Gw = 23 : 0,7 ≈ 32,9, also etwa 33 Zelte. Probe: 70 % von 33 = 23,1 ✓", chk=(23 / 0.7, 33)),
 dict(q="Etwa wie viel sind <b>24,7 % von 8 040 kg</b>?", o=["≈ 2 000 kg", "≈ 200 kg", "≈ 6 000 kg"],
      w="24,7 % ≈ 25 % = ein Viertel. Ein Viertel von 8 000 kg = 2 000 kg.", chk=(0.247 * 8040, 2000)),
 dict(q="Etwa wie viel Prozent sind <b>49 von 201</b> Kindern?", o=["≈ 25 %", "≈ 50 %", "≈ 4 %"],
      w="49 ≈ 50 und 201 ≈ 200. 50 von 200 = ein Viertel = 25 %.", chk=(49 / 201 * 100, 25)),
 dict(q="Etwa wie viel sind <b>51 % von 598 ℓ</b>?", o=["≈ 300 ℓ", "≈ 30 ℓ", "≈ 500 ℓ"],
      w="51 % ≈ 50 % = die Hälfte. Die Hälfte von 600 ℓ = 300 ℓ.", chk=(0.51 * 598, 300)),
 dict(q="<b>99 €</b> sind <b>20 %</b>. Wie groß ist der Grundwert etwa?", o=["≈ 500 €", "≈ 20 €", "≈ 120 €"],
      w="20 % = ein Fünftel. Das Ganze ist 5-mal so groß: 5 · 100 € = 500 €.", chk=(99 / 0.2, 500)),
 dict(q="Etwa wie viel Prozent sind <b>33 von 99</b>?", o=["≈ 33 %", "≈ 3 %", "≈ 66 %"],
      w="33 von 99 ist ein Drittel. Ein Drittel = 33⅓ %.", chk=(33 / 99 * 100, 33)),
 dict(q="Etwa wie viel sind <b>0,99 % von 5 040 €</b>?", o=["≈ 50 €", "≈ 500 €", "≈ 5 €"],
      w="0,99 % ≈ 1 % und 5 040 € ≈ 5 000 €. 1 % heißt durch 100: 5 000 € : 100 = 50 €.", chk=(0.0099 * 5040, 50)),
 dict(q="Download: <b>371 KByte von 2 682 KByte</b>. Die Anzeige sagt <b>13,8 %</b>. Stimmt das ungefähr? (AH S. 21, Nr. 22)", o=["Ja, 13,8 % passt.", "Nein, es wären etwa 25 %.", "Nein, es wären etwa 1,4 %."],
      w="10 % von 2 682 sind etwa 268, 15 % etwa 402. 371 liegt dazwischen. Genau: 371 : 2 682 ≈ 0,138 = 13,8 %. Aber Achtung: Oben in der Leiste steht 15 %. Das stimmt nicht!", chk=(371 / 2682 * 100, 13.8)),
]
for e in EST:
    got, want = e.pop("chk")
    assert abs(got - want) / want < 0.06, (e["q"], got, want)

# ---------------------------------------------------------------- Lesen
LESEN = {}
LESEN["m1"] = f"""
<div class="box merke"><h3>Das steht im Heft</h3>
<p><b>Prozentzahlen</b>, <b>Bruchzahlen</b> und <b>Dezimalzahlen</b> können einen <b>Anteil</b> von etwas angeben.</p>
<p class="big">40 % &nbsp;=&nbsp; das 0,4-fache &nbsp;=&nbsp; {fr(2, 5)} &nbsp;(= {fr(4, 10)})</p>
<p><b>Prozentsatz = Anteil in Hundertsteln.</b> Er hat <b>keine Einheit</b>. Also kein €, kein kg, kein m.</p>
<p>„Prozent“ heißt „von Hundert“: 40 % = 40 von 100 = {fr(40, 100)}.</p></div>
<div class="box"><h3>Die Tabelle aus dem Heft</h3>
<div class="tbl"><table class="conv"><tr><th>Prozent</th><th>Bruch</th><th>Dezimalzahl</th></tr>
<tr><td>50 %</td><td>{fr(1, 2)}</td><td>0,5</td></tr>
<tr><td>{THIRD} %</td><td>{fr(1, 3)}</td><td>0,{OV(3)}</td></tr>
<tr><td>20 %</td><td>{fr(1, 5)}</td><td>0,20</td></tr>
<tr><td>12,5 %</td><td>{fr(1, 8)}</td><td>0,125</td></tr>
<tr><td>1 %</td><td>{fr(1, 100)}</td><td>0,01</td></tr>
<tr><td>{TWOTH} %</td><td>{fr(2, 3)}</td><td>0,{OV(6)}</td></tr></table></div>
<p class="meta">Der Strich über der Ziffer heißt: Die Ziffer wiederholt sich immer weiter. 0,{OV(3)} = 0,3333…</p>
<p><b>Gut zu wissen, auch wenn es nicht in der Tabelle steht:</b> 25 % = {fr(1, 4)} = 0,25 · 75 % = {fr(3, 4)} = 0,75 · 10 % = {fr(1, 10)} = 0,1</p></div>
<div class="box"><h3>So rechnest du um</h3>
<ul><li><b>Prozent → Dezimalzahl:</b> durch 100. Das Komma rutscht 2 Stellen nach links.<br>40 % → 0,40 &nbsp;·&nbsp; 7 % → 0,07 &nbsp;·&nbsp; 12,5 % → 0,125</li>
<li><b>Dezimalzahl → Prozent:</b> mal 100. Das Komma rutscht 2 Stellen nach rechts.<br>0,25 → 25 % &nbsp;·&nbsp; 0,6 → 60 % &nbsp;·&nbsp; 0,125 → 12,5 %</li>
<li><b>Bruch → Prozent:</b> auf Hundertstel erweitern: {fr(2, 5)} = {fr(40, 100)} = 40 %.<br>Oder kürzen, bis du den Bruch kennst. Oder Zähler durch Nenner rechnen: 3 : 8 = 0,375 = 37,5 %.</li></ul></div>
<div class="box"><h3>Beispiel aus dem Heft</h3>
<p><b>8 von 32 Kindern waren krank.</b></p>
<p class="big">Anteil: {fr(8, 32)} = {fr(1, 4)} = 25 % = 0,25</p>
<p class="meta">{fr(8, 32)} kürzt du durch 8. Dann steht da {fr(1, 4)}, und das sind 25 %.</p></div>
"""
LESEN["m2"] = f"""
<div class="box merke"><h3>Die drei wichtigen Wörter</h3>
<div class="tbl"><table class="roles">
<tr><td>{gw("<b>Grundwert</b>")}<br>{GW}</td><td>Das <b>Ganze</b>. Er ist immer <b>100 %</b>.</td></tr>
<tr><td>{pw("<b>Prozentwert</b>")}<br>{PW}</td><td>Der <b>Teil</b> vom Ganzen. Er hat dieselbe Einheit wie der Grundwert (€, kg, Kinder …). Im Heft hieß er zuerst <b>Teilwert</b>.</td></tr>
<tr><td>{ps("<b>Prozentsatz</b>")}<br>{PS}</td><td>Der <b>Anteil in Prozent</b>, zum Beispiel 40 %. Ohne Einheit.</td></tr></table></div></div>
<div class="box pellworm"><h3>🏝️ Der Merksatz aus dem Heft</h3>
<p class="big">„Auf der Insel <b class="r-pw">P</b>ell<b class="r-pw">w</b>orm herrscht <b class="r-ps">p%</b> <b class="r-gw">G</b>egen<b class="r-gw">w</b>ind.“</p>
<p><b class="r-pw">Pellworm</b> = {PW} &nbsp;·&nbsp; <b class="r-ps">p%</b> = {PS} &nbsp;·&nbsp; <b class="r-gw">Gegenwind</b> = {GW}</p>
<p>Die Reihenfolge im Satz ist auch die Reihenfolge im Formeldreieck: <b>oben</b> Pellworm, <b>unten</b> p% Gegenwind. Das kommt im nächsten Thema.</p></div>
<div class="box"><h3>Beispiel aus dem Heft</h3>
<p class="big">{ps("40 %")} von {gw("200 €")} sind {pw("80 €")}.</p>
<ul><li>{ps("40 %")} ist der Prozentsatz: Da steht das %-Zeichen.</li>
<li>{gw("200 €")} ist der Grundwert: Das ist das Ganze. Er steht hinter „von“.</li>
<li>{pw("80 €")} ist der Prozentwert: Das ist der Teil davon.</li></ul></div>
<div class="box"><h3>So erkennst du, was was ist</h3>
<ul><li>Hat die Zahl ein <b>%-Zeichen</b>? Dann ist es der {ps("Prozentsatz")}.</li>
<li>Ist es <b>das Ganze</b>? Achte auf Wörter wie <b>von</b>, <b>alle</b>, <b>insgesamt</b>, <b>vorher</b>, <b>ursprünglich</b>. Dann ist es der {gw("Grundwert")}.</li>
<li>Ist es nur <b>ein Teil</b> davon? Dann ist es der {pw("Prozentwert")}.</li>
<li>Zwei Werte stehen immer in der Aufgabe. Der dritte ist <b>gesucht</b>.</li></ul></div>
"""
LESEN["m3"] = f"""
<div class="box merke"><h3>Das Formeldreieck zur %-Rechnung (Heft, 3.12.)</h3>
<div class="fd fd-static" aria-label="Formeldreieck: oben Pw, Bruchstrich, unten p% mal Gw"><div class="fd-tri"></div><span class="fd-top">Pw</span><div class="fd-line"></div><span class="fd-l">p%</span><span class="fd-dot">·</span><span class="fd-r">Gw</span></div>
<p class="meta" style="text-align:center">Pellworm oben, p% Gegenwind unten. Der Strich in der Mitte ist ein Bruchstrich.</p>
<p><b>Also:</b></p>
<p class="big">{F_PW}<br>{F_PS}<br>{F_GW}</p>
<p><b>Abgesehen davon: Dreisatz geht IMMER!</b> 🙂</p></div>
<div class="box"><h3>So benutzt du das Dreieck</h3>
<ol><li>Überleg, was <b>gesucht</b> ist.</li>
<li><b>Halte es mit dem Finger zu.</b></li>
<li>Was übrig bleibt, ist die Formel:<br>Zwei Sachen <b>nebeneinander</b> heißt <b>mal</b>.<br>Eine Sache <b>über</b> der anderen heißt <b>geteilt</b>.</li></ol></div>
<div class="box warn"><h3>Achtung beim Rechnen mit p%</h3>
<p>Mit {PS} rechnest du als <b>Dezimalzahl</b>: 40 % = 0,4 · 7 % = 0,07 · 12,5 % = 0,125.</p>
<p>Und wenn du {PS} ausrechnest, kommt eine Dezimalzahl heraus. Die musst du noch <b>in Prozent umrechnen</b>: 0,4 → 40 %.</p></div>
"""
LESEN["m4"] = f"""
<div class="box merke"><h3>Das steht im Heft</h3>
<p><b>Multipliziere den Anteil mit dem Ganzen.</b> Dann bekommst du den Teilwert (später: {pw("Prozentwert")}).</p>
<p class="big">{F_PW}</p>
<p class="big">40 % von 200 € = 0,4 · 200 € = <b>80 €</b></p>
<p>Der Prozentwert hat <b>dieselbe Einheit</b> wie der Grundwert.</p></div>
<div class="box"><h3>Die Beispiele aus dem Heft</h3>
<ul><li>25 % von 96 km² = 0,25 · 96 km² = <b>24 km²</b></li>
<li>{fr(2, 3)} von 480 m = 480 m : 3 · 2 = <b>320 m</b></li>
<li>0,11 · 66 kg = <b>7,26 kg</b></li>
<li>3 % von 270 ℓ = 0,03 · 270 ℓ = <b>8,1 ℓ</b></li></ul></div>
<div class="box"><h3>Tricks für den Kopf</h3>
<div class="tbl"><table>
<tr><td><b>50 %</b></td><td>die Hälfte: durch 2</td><td>50 % von 86 kg = 43 kg</td></tr>
<tr><td><b>25 %</b></td><td>ein Viertel: durch 4</td><td>25 % von 96 = 24</td></tr>
<tr><td><b>20 %</b></td><td>ein Fünftel: durch 5</td><td>20 % von 45 € = 9 €</td></tr>
<tr><td><b>10 %</b></td><td>ein Zehntel: durch 10</td><td>10 % von 350 € = 35 €</td></tr>
<tr><td><b>5 %</b></td><td>die Hälfte von 10 %</td><td>5 % von 350 € = 17,50 €</td></tr>
<tr><td><b>1 %</b></td><td>durch 100</td><td>1 % von 270 ℓ = 2,7 ℓ</td></tr>
<tr><td><b>30 %</b></td><td>3-mal 10 %</td><td>30 % von 250 € = 3 · 25 € = 75 €</td></tr></table></div>
<p class="meta">Aus dem Buch (S. 64, Nr. 5): Bei 10 % darfst du mal {fr(1, 10)}, durch 10 oder mal 0,10 rechnen. Das ist alles dasselbe. Aber nicht mal 10 und nicht durch 0,10!</p></div>
"""
LESEN["m5"] = f"""
<div class="box merke"><h3>Das steht im Heft</h3>
<p><b>p% ist gesucht:</b> Berechne {F_PS}. Dann <b>umrechnen in %</b>.</p>
<p class="big">8 von 32 Kindern: {PS} = 8 : 32 = 0,25 = <b>25 %</b></p>
<p>Umrechnen heißt: Die Dezimalzahl <b>mal 100</b> nehmen und % dahinter schreiben.</p></div>
<div class="box"><h3>Beispiel aus dem Buch (S. 64, Nr. 2)</h3>
<p>Eine Glocke aus Bronze wiegt {gw("160 kg")}. Darin sind {pw("104 kg")} Kupfer. Der Rest ist Zinn.</p>
<p>Kupfer: {PS} = 104 : 160 = 0,65 = <b>65 %</b><br>Zinn: 100 % − 65 % = <b>35 %</b></p>
<p class="meta">Der Rest ist immer <b>100 % minus</b> den Teil, den du schon hast.</p></div>
<div class="box"><h3>Ohne Taschenrechner: als Bruch</h3>
<p>Schreib den Anteil als Bruch. Dann kürzen oder auf Hundertstel erweitern:</p>
<ul><li>{fr(10, 25)} = {fr(40, 100)} = 40 % &nbsp;(mal 4 erweitern)</li>
<li>{fr(18, 24)} = {fr(3, 4)} = 75 % &nbsp;(durch 6 kürzen)</li>
<li>{fr(140, 250)} = {fr(56, 100)} = 56 % &nbsp;(durch 5 kürzen, dann mal 2)</li></ul></div>
<div class="box warn"><h3>Die häufigsten Fehler</h3>
<ul><li>Falsch herum geteilt: <b>Teil durch Ganzes</b>, also {PW} : {GW}. Nicht andersrum!</li>
<li>Vergessen umzurechnen: 0,25 ist noch nicht die Antwort. Die Antwort ist 25 %.</li>
<li>Nach dem <b>anderen</b> Teil gefragt? Dann noch 100 % minus rechnen.</li></ul></div>
"""
LESEN["m6"] = f"""
<div class="box merke"><h3>Der Grundwert ist gesucht</h3>
<p>Halte im Formeldreieck {GW} zu. Übrig bleibt {PW} über {PS}:</p>
<p class="big">{F_GW}</p>
<p>Beispiel aus dem Heft: {pw("80 €")} sind {ps("40 %")}. &nbsp;{GW} = 80 € : 0,4 = <b>200 €</b></p></div>
<div class="box"><h3>Beispiel aus dem Buch (S. 65, Nr. 11a)</h3>
<p>{pw("144")} Schüler kommen zu Fuß. Das sind {ps("25 %")} aller Schüler. Wie viele Schüler hat die Schule?</p>
<p>{GW} = 144 : 0,25 = <b>576</b> &nbsp; <span class="meta">(25 % ist ein Viertel, also geht auch 144 · 4 = 576)</span></p>
<p><b>Antwort:</b> Die Schule hat 576 Schüler.</p>
<p class="meta">Probe: 25 % von 576 = 0,25 · 576 = 144 ✓</p></div>
<div class="box"><h3>Durch eine Kommazahl teilen</h3>
<p>Schiebe bei <b>beiden</b> Zahlen das Komma gleich weit nach rechts, bis hinten keine Kommazahl mehr steht:</p>
<ul><li>144 : 0,25 → 14 400 : 25 = 576 &nbsp;(2 Stellen)</li>
<li>80 : 0,4 → 800 : 4 = 200 &nbsp;(1 Stelle)</li>
<li>Abkürzungen: <b>: 0,5</b> ist mal 2 · <b>: 0,25</b> ist mal 4 · <b>: 0,1</b> ist mal 10 · <b>: 0,2</b> ist mal 5</li></ul></div>
<div class="box warn"><h3>Woran erkennst du die Grundwert-Aufgabe?</h3>
<ul><li>Gefragt ist nach dem <b>Ganzen</b>: „Wie viele Schüler hat die Schule?“, „ursprünglich“, „vorher“, „insgesamt“, „Fassungsvermögen“.</li>
<li>Der Grundwert ist <b>größer</b> als der Prozentwert (wenn p% unter 100 % ist). Ist deine Lösung kleiner? Dann hast du mal statt geteilt gerechnet.</li></ul></div>
"""
LESEN["m7"] = f"""
<div class="box merke"><h3>%-Rechnung als Dreisatz (Heft)</h3>
<p><b>a)</b> {PS} ist gegeben, also ist {PW} <b>oder</b> {GW} gesucht. Dann berechne {PW} bzw. {GW} mit dem <b>Dreisatz</b>.</p>
<p><b>b)</b> {PS} ist gesucht: Berechne {F_PS} und rechne in % um.</p>
<p>Der Trick ist wie bei den Zuordnungen: <b>Erst auf 1 % runterrechnen, dann hoch.</b> Und in beiden Spalten machst du immer <b>dasselbe</b>, weil Prozent und Wert proportional sind.</p></div>
<div class="box"><h3>Prozentwert mit Dreisatz: 40 % von 200 €</h3>
{ds(("Prozent", "Wert"), [("100 %", gw("200 €")), ("1 %", "2 €"), (ps("40 %"), pw("<b>80 €</b>"))], [": 100", "· 40"])}
<p>Oben steht immer der Grundwert bei 100 %.</p></div>
<div class="box"><h3>Grundwert mit Dreisatz: der Tank (Buch S. 64, Nr. 7)</h3>
<p>Der Tank ist noch zu 25 % voll. Herr Krause tankt {pw("54 ℓ")}, dann ist er voll. Die 54 ℓ sind also 100 % − 25 % = {ps("75 %")}.</p>
{ds(("Prozent", "Wert"), [(ps("75 %"), pw("54 ℓ")), ("1 %", "0,72 ℓ"), ("100 %", gw("<b>72 ℓ</b>"))], [": 75", "· 100"])}
<p><b>Antwort:</b> In den Tank passen 72 ℓ.</p>
<p class="meta">Schlauer Weg: Von 75 % durch 3 auf 25 % (18 ℓ), dann mal 4 auf 100 % (72 ℓ). Beide Wege sind richtig.</p></div>
"""
LESEN["m8"] = f"""
<div class="box merke"><h3>Schätzen (Arbeitsheft S. 20, Nr. 18)</h3>
<p>Ohne Taschenrechner: Runde die Zahlen so, dass du im Kopf rechnen kannst.</p>
<ul><li>4,5 % von 39 750 € → etwa 5 % von 40 000 € = 2 000 €. Also: <b>1 788,75 €</b> passt.</li>
<li>23 von 30 → 24 von 30 wären 80 %. Also knapp darunter: <b>76,7 %</b>.</li>
<li>Gute Zahlen zum Runden: 1 %, 10 %, 25 %, 50 % und 100, 1 000, 10 000.</li></ul></div>
<div class="box warn"><h3>Die gemeinen Aufgaben</h3>
<p><b>1. „Um 6,8 % gesunken“ (Buch S. 64, Nr. 1):</b> Der Rückgang von {pw("2 000")} Einwohnern ist der <b>Prozentwert</b> zu {ps("6,8 %")}. Der Grundwert ist die Einwohnerzahl <b>vorher</b>. Gw = 2 000 : 0,068 ≈ 29 412. Heute sind es also nur noch etwa 29 412 − 2 000 = 27 412.</p>
<p><b>2. Nach dem anderen Teil gefragt (Buch S. 65, Nr. 11c):</b> 126 von 840 sind in Klasse 7. Gefragt sind die <b>anderen</b>: 840 − 126 = 714, und 714 : 840 = 0,85 = 85 %.</p>
<p><b>3. Prozent vom Prozent (AH S. 21, Nr. 20):</b> 60 % gehen wählen. Die Partei bekommt 40 % davon. Das sind 40 % von 60 % = 0,4 · 0,6 = 0,24 = <b>24 %</b> aller Wahlberechtigten.</p>
<p><b>4. Einheit:</b> Der Prozentwert hat eine Einheit (€, kg, Kinder). Der Prozentsatz hat keine.</p>
<p><b>5. „Um 10 erhöht“ ist nicht dasselbe wie „um 10 % erhöht“.</b></p>
<p><b>6. Die Gurke (Buch S. 65, Nr. 15):</b> Wenn die Gurke Wasser verliert, ändert sich auch der Grundwert. Rechne erst aus, was <b>gleich bleibt</b>: der Teil, der kein Wasser ist.</p></div>
"""

# ---------------------------------------------------------------- Karten
CARDS = {
"m1": [
 ["Was ist ein Prozentsatz?", "Ein Anteil in Hundertsteln. Er hat keine Einheit."],
 ["Was heißt 40 %?", f"40 von 100. Also {fr(40, 100)} = {fr(2, 5)} = 0,4 = das 0,4-fache."],
 ["50 % als Bruch und Dezimalzahl", f"{fr(1, 2)} = 0,5"],
 ["25 % als Bruch und Dezimalzahl", f"{fr(1, 4)} = 0,25"],
 ["20 % als Bruch und Dezimalzahl", f"{fr(1, 5)} = 0,2"],
 ["12,5 % als Bruch und Dezimalzahl", f"{fr(1, 8)} = 0,125"],
 ["1 % als Bruch und Dezimalzahl", f"{fr(1, 100)} = 0,01"],
 [f"{THIRD} % als Bruch und Dezimalzahl", f"{fr(1, 3)} = 0,{OV(3)} (0,333…)"],
 [f"{TWOTH} % als Bruch und Dezimalzahl", f"{fr(2, 3)} = 0,{OV(6)} (0,666…)"],
 ["Wie wird aus Prozent eine Dezimalzahl?", "Durch 100. Das Komma rutscht 2 Stellen nach links: 40 % = 0,40."],
 ["Wie wird aus einer Dezimalzahl Prozent?", "Mal 100. Das Komma rutscht 2 Stellen nach rechts: 0,125 = 12,5 %."],
 ["8 von 32 Kindern waren krank. Wie groß ist der Anteil?", f"{fr(8, 32)} = {fr(1, 4)} = 25 % = 0,25"],
],
"m2": [
 ["Was ist der Grundwert (Gw)?", "Das Ganze. Er ist immer 100 %."],
 ["Was ist der Prozentwert (Pw)?", "Der Teil vom Ganzen. Er hat dieselbe Einheit wie der Grundwert."],
 ["Was ist der Prozentsatz (p%)?", "Der Anteil in Prozent, zum Beispiel 40 %. Ohne Einheit."],
 ["Wie heißt der Merksatz?", "„Auf der Insel Pellworm herrscht p% Gegenwind.“ Pellworm = Pw, p% = p%, Gegenwind = Gw."],
 ["40 % von 200 € sind 80 €. Was ist was?", f"{ps('40 %')} = Prozentsatz · {gw('200 €')} = Grundwert · {pw('80 €')} = Prozentwert"],
 ["Woran erkennst du oft den Grundwert?", "Er ist das Ganze. Er steht oft hinter „von“. Wörter: alle, insgesamt, vorher, ursprünglich."],
 ["Wie hieß der Prozentwert zuerst im Heft?", "Teilwert"],
 ["Wie viele Werte stehen in einer Aufgabe, wie viele sind gesucht?", "Zwei sind gegeben, einer ist gesucht."],
],
"m3": [
 ["Wie sieht das Formeldreieck aus?", "Oben Pw. Darunter ein Bruchstrich. Unten p% · Gw."],
 ["Was bedeutet „nebeneinander“ im Dreieck?", "mal (·)"],
 ["Was bedeutet der Bruchstrich im Dreieck?", "geteilt (:)"],
 ["Formel für den Prozentwert", F_PW],
 ["Formel für den Prozentsatz", F_PS + "<br>Danach in % umrechnen."],
 ["Formel für den Grundwert", F_GW],
 ["Womit rechnest du, wenn p% = 7 % ist?", "Mit der Dezimalzahl 0,07."],
 ["Was geht laut Heft IMMER?", "Der Dreisatz! 🙂"],
],
"m4": [
 ["Wie rechnest du den Prozentwert aus?", "Anteil mal Ganzes: " + F_PW],
 ["40 % von 200 €", "0,4 · 200 € = 80 €"],
 ["10 % von etwas", "durch 10"],
 ["1 % von etwas", "durch 100"],
 ["50 % von etwas", "die Hälfte: durch 2"],
 ["25 % von etwas", "ein Viertel: durch 4"],
 ["20 % von etwas", "ein Fünftel: durch 5"],
 ["5 % von etwas", "die Hälfte von 10 %"],
 ["Welche Einheit hat der Prozentwert?", "Dieselbe wie der Grundwert, zum Beispiel € oder kg."],
 ["3 % von 270 ℓ", "0,03 · 270 ℓ = 8,1 ℓ"],
],
"m5": [
 ["Wie rechnest du den Prozentsatz aus?", F_PS + ". Dann mal 100 und % dahinter."],
 ["8 von 32 Kindern", "8 : 32 = 0,25 = 25 %"],
 ["Was ist der letzte Schritt beim Prozentsatz?", "Umrechnen in %: 0,65 → 65 %"],
 ["104 kg Kupfer in 160 kg Bronze", "104 : 160 = 0,65 = 65 % Kupfer. Zinn: 100 % − 65 % = 35 %."],
 ["Was teilst du durch was?", "Teil durch Ganzes: Pw : Gw"],
 ["Wie viel Prozent sind 10 von 25?", f"{fr(10, 25)} = {fr(40, 100)} = 40 %"],
 ["Gefragt ist nach dem Rest. Was machst du?", "100 % minus den Teil, den du schon hast."],
],
"m6": [
 ["Wie rechnest du den Grundwert aus?", F_GW],
 ["80 € sind 40 %. Grundwert?", "80 € : 0,4 = 200 €"],
 ["144 Schüler sind 25 %. Wie viele insgesamt?", "144 : 0,25 = 576 (oder 144 · 4)"],
 ["Wie teilst du durch 0,25?", "Komma bei beiden 2 Stellen schieben: 144 : 0,25 = 14 400 : 25 = 576. Oder kurz: mal 4."],
 ["Woran erkennst du eine Grundwert-Aufgabe?", "Das Ganze ist gesucht: insgesamt, vorher, ursprünglich, Fassungsvermögen."],
 ["Ist der Grundwert größer oder kleiner als der Prozentwert?", "Größer (wenn p% unter 100 % ist)."],
 ["Wie machst du die Probe?", "Rechne p% von deinem Grundwert. Dann muss der Prozentwert herauskommen."],
],
"m7": [
 ["Wann rechnest du laut Heft mit Dreisatz?", "Wenn p% gegeben ist und Pw oder Gw gesucht ist."],
 ["Was ist der Trick beim Dreisatz?", "Erst auf 1 % runterrechnen, dann hoch."],
 ["Warum machst du links und rechts dasselbe?", "Weil Prozent und Wert proportional sind."],
 ["100 % → 200 €. Was gehört zu 1 %?", "200 € : 100 = 2 €"],
 ["75 % → 54 ℓ. Was gehört zu 1 %?", "54 ℓ : 75 = 0,72 ℓ"],
 ["75 % → 54 ℓ. Was gehört zu 100 %?", "0,72 ℓ · 100 = 72 ℓ"],
 ["Was machst du, wenn p% gesucht ist?", "p% = Pw : Gw und dann in % umrechnen."],
],
"m8": [
 ["Wie schätzt du 4,5 % von 39 750 €?", "Etwa 5 % von 40 000 € = 2 000 €."],
 ["Wie schätzt du 23 von 30?", "24 von 30 = 80 %. Also knapp darunter (76,7 %)."],
 ["Einwohnerzahl um 6,8 % gesunken: 2 000 weniger. Was sind die 2 000?", "Der Prozentwert. Der Grundwert ist die Einwohnerzahl vorher."],
 ["60 % gehen wählen, 40 % davon wählen die Partei. Wie viel Prozent aller Wahlberechtigten?", "0,4 · 0,6 = 0,24 = 24 %"],
 ["Ist „um 10 erhöht“ dasselbe wie „um 10 % erhöht“?", "Nein. 10 % ist ein Anteil vom Grundwert."],
 ["Was rechnest du, wenn nach dem anderen Teil gefragt ist?", "Den Rest: Ganzes minus Teil, oder 100 % minus p%."],
],
}

# ---------------------------------------------------------------- Quiz (erste Antwort richtig)
QUIZ = {
"m1": [
 ["Was ist 25 % als Bruch?", [fr(1, 4), fr(1, 25), fr(2, 5), fr(1, 2)], "25 % = 25 von 100. Gekürzt durch 25: ein Viertel."],
 ["0,125 sind …", ["12,5 %", "1,25 %", "125 %", "0,125 %"], "Mal 100: Das Komma rutscht 2 Stellen nach rechts."],
 [f"{fr(1, 5)} sind …", ["20 %", "5 %", "15 %", "50 %"], f"{fr(1, 5)} = {fr(20, 100)} = 20 %"],
 [f"Welche Zahl ist {THIRD} %?", [fr(1, 3), fr(3, 10), fr(1, 33), fr(33, 10)], "Ein Drittel ist 33,333… %."],
 ["Wie viel Prozent sind 0,07?", ["7 %", "70 %", "0,7 %", "0,07 %"], "0,07 = 7 Hundertstel = 7 %."],
 ["12 von 48 Kindern haben ein Haustier. Wie groß ist der Anteil?", [f"{fr(1, 4)} = 25 %", "12 %", "48 %", f"{fr(1, 12)}"], f"{fr(12, 48)} kürzt du durch 12. Das ist {fr(1, 4)} = 25 %."],
 ["Hat ein Prozentsatz eine Einheit?", ["Nein, er ist ein Anteil ohne Einheit.", "Ja, immer Euro.", "Ja, dieselbe wie der Grundwert.", "Nur bei Geld."], "Im Heft steht: Prozentsatz = Anteil in Hundertsteln, ohne Einheit."],
 [f"Was ist {fr(2, 3)} als Dezimalzahl?", [f"0,{OV(6)} (0,666…)", "0,23", "0,32", "0,6"], "2 : 3 = 0,666… Die 6 wiederholt sich."],
 ["Was ist NICHT dasselbe wie 40 %?", ["das 4-fache", "das 0,4-fache", fr(2, 5), fr(4, 10)], "40 % ist weniger als das Ganze. Das 4-fache wäre viermal so viel."],
 ["Was ist 12,5 % als Bruch?", [fr(1, 8), fr(1, 12), fr(1, 5), fr(12, 5)], "12,5 % ist die Hälfte von 25 %. Die Hälfte von einem Viertel ist ein Achtel."],
],
"m2": [
 ["40 % von 200 € sind 80 €. Was ist der Grundwert?", ["200 €", "80 €", "40 %", "120 €"], "Der Grundwert ist das Ganze. Er steht hinter „von“."],
 ["40 % von 200 € sind 80 €. Was ist der Prozentwert?", ["80 €", "200 €", "40 %", "0,4"], "Der Prozentwert ist der Teil vom Ganzen."],
 ["Von 550 Schülern kommen 38 % von auswärts. Wie viele Schüler sind das? Was ist gesucht?", ["der Prozentwert", "der Grundwert", "der Prozentsatz"], "Gegeben sind das Ganze (550) und der Prozentsatz (38 %). Gesucht ist der Teil."],
 ["144 Schüler kommen zu Fuß. Das sind 25 % aller Schüler. Wie viele Schüler hat die Schule? Was ist gesucht?", ["der Grundwert", "der Prozentwert", "der Prozentsatz"], "Gesucht ist das Ganze: alle Schüler der Schule."],
 ["Eine Glocke wiegt 160 kg und enthält 104 kg Kupfer. Wie viel Prozent Kupfer sind das? Was ist gesucht?", ["der Prozentsatz", "der Grundwert", "der Prozentwert"], "Gefragt ist „wie viel Prozent“."],
 ["Welcher Wert ist immer 100 %?", ["der Grundwert", "der Prozentwert", "der Prozentsatz"], "Der Grundwert ist das Ganze."],
 ["„Auf der Insel Pellworm herrscht p% Gegenwind.“ Wofür steht „Pellworm“?", ["Pw (Prozentwert)", "Gw (Grundwert)", "p% (Prozentsatz)"], "P-ell-w-orm: Pw. Gegenwind: Gw."],
 ["Welcher Wert hat KEINE Einheit wie € oder kg?", ["der Prozentsatz", "der Grundwert", "der Prozentwert"], "Der Prozentsatz ist ein Anteil ohne Einheit."],
 ["Wie hieß der Prozentwert zuerst im Heft?", ["Teilwert", "Grundwert", "Anteilwert", "Restwert"], "Im Heft steht: Teilwert (später: Prozentwert)."],
],
"m3": [
 ["Welche Formel stimmt?", ["Pw = p% · Gw", "Pw = Gw : p%", "Pw = p% : Gw", "Pw = p% + Gw"], "Halte Pw oben zu. Unten bleibt p% · Gw."],
 ["Du suchst den Grundwert. Welche Formel brauchst du?", ["Gw = Pw : p%", "Gw = Pw · p%", "Gw = p% : Pw", "Gw = Pw − p%"], "Halte Gw zu. Pw steht über p%: geteilt."],
 ["Du suchst den Prozentsatz. Welche Formel brauchst du?", ["p% = Pw : Gw", "p% = Gw : Pw", "p% = Pw · Gw", "p% = Gw − Pw"], "Halte p% zu. Pw steht über Gw: geteilt."],
 ["Was steht im Formeldreieck oben?", ["Pw", "Gw", "p%"], "Oben Pellworm, unten p% Gegenwind."],
 ["Du rechnest p% = 30 : 120 = 0,25. Was ist der Prozentsatz?", ["25 %", "0,25 %", "2,5 %", "250 %"], "Mal 100 und % dahinter: 0,25 = 25 %."],
 ["Mit welcher Zahl rechnest du für 7 %?", ["0,07", "0,7", "7", "700"], "7 % = 7 Hundertstel = 0,07."],
 ["Was bedeutet der Strich im Formeldreieck?", ["geteilt", "mal", "plus", "minus"], "Es ist ein Bruchstrich. Bruchstrich heißt geteilt."],
 ["Was kannst du laut Heft statt der Formeln IMMER benutzen?", ["den Dreisatz", "nur den Taschenrechner", "das kleine Einmaleins", "nichts anderes"], "Im Heft steht: Dreisatz geht IMMER! 🙂"],
],
"m4": [
 ["25 % von 96 km²", ["24 km²", "2,4 km²", "240 km²", "71 km²"], "25 % ist ein Viertel: 96 : 4 = 24."],
 ["3 % von 270 ℓ", ["8,1 ℓ", "81 ℓ", "0,81 ℓ", "90 ℓ"], "0,03 · 270 ℓ = 8,1 ℓ. Oder: 1 % = 2,7 ℓ, also 3 % = 8,1 ℓ."],
 [f"{fr(2, 3)} von 480 m", ["320 m", "160 m", "240 m", "720 m"], "480 : 3 = 160, mal 2 = 320."],
 ["0,11 · 66 kg", ["7,26 kg", "72,6 kg", "0,726 kg", "6,6 kg"], "0,1 · 66 = 6,6 und 0,01 · 66 = 0,66. Zusammen 7,26."],
 ["10 % von 350 €", ["35 €", "3,50 €", "340 €", "3 500 €"], "10 % heißt durch 10."],
 ["50 % von 86 kg", ["43 kg", "86 kg", "21,5 kg", "4,3 kg"], "50 % ist die Hälfte."],
 ["Bei 10 % bekommst du den Prozentwert, wenn du den Grundwert … (Buch S. 64, Nr. 5)", ["durch 10 teilst", "mit 10 malnimmst", "um 10 erhöhst", "durch 0,10 teilst"], "10 % = 0,1 = ein Zehntel. Mal 0,1 ist dasselbe wie durch 10."],
 ["Welche Rechnung ist für 10 % FALSCH?", ["Gw · 10", f"Gw · {fr(1, 10)}", "Gw : 10", "Gw · 0,10"], "Mal 10 macht den Wert zehnmal so groß. 10 % ist aber nur ein Zehntel."],
 ["15 % von 200 €", ["30 €", "15 €", "3 €", "185 €"], "10 % = 20 €, 5 % = 10 €. Zusammen 30 €."],
 ["75 % von 40 Schülern", ["30 Schüler", "10 Schüler", "75 Schüler", "3 Schüler"], "75 % sind drei Viertel: 40 : 4 = 10, mal 3 = 30."],
],
"m5": [
 ["8 von 32 Kindern waren krank. Wie viel Prozent?", ["25 %", "8 %", "32 %", "4 %"], "8 : 32 = 0,25 = 25 %."],
 ["Eine Glocke wiegt 160 kg. Darin sind 104 kg Kupfer. Wie viel Prozent Kupfer?", ["65 %", "35 %", "104 %", "1,54 %"], "104 : 160 = 0,65 = 65 %."],
 ["Und wie viel Prozent Zinn (der Rest)?", ["35 %", "65 %", "56 %", "100 %"], "100 % − 65 % = 35 %."],
 ["Aus 50 t Kartoffeln gewinnt man 9 t Stärke. Wie viel Prozent Stärke? (Buch S. 64, Nr. 4a)", ["18 %", "9 %", "41 %", "5,6 %"], "9 : 50 = 0,18 = 18 %."],
 ["Du hast p% = 0,25 ausgerechnet. Was kommt jetzt?", ["Mal 100: 25 %", "Fertig, die Antwort ist 0,25 %", "Durch 100: 0,0025 %", "Mal 10: 2,5 %"], "Die Dezimalzahl musst du noch in Prozent umrechnen."],
 ["Von 840 Schülern sind 126 in Klasse 7. Wie viel Prozent sind in den anderen Klassen? (Buch S. 65, Nr. 11c)", ["85 %", "15 %", "714 %", "126 %"], "Andere: 840 − 126 = 714. 714 : 840 = 0,85 = 85 %."],
 ["Julia hat 140 € von 250 € gespart. Wie viel Prozent?", ["56 %", "140 %", "44 %", "1,79 %"], "140 : 250 = 0,56 = 56 %."],
 ["Was teilst du beim Prozentsatz durch was?", ["den Teil durch das Ganze", "das Ganze durch den Teil", "den Teil durch 100", "das Ganze durch 100"], "p% = Pw : Gw"],
],
"m6": [
 ["144 Schüler sind 25 %. Wie viele Schüler sind es insgesamt?", ["576", "36", "169", "3 600"], "144 : 0,25 = 576. Oder: 25 % ist ein Viertel, also mal 4."],
 ["Ein Tank ist noch zu 25 % voll. Man tankt 54 ℓ, dann ist er voll. Wie viel passt hinein? (Buch S. 64, Nr. 7)", ["72 ℓ", "216 ℓ", "40,5 ℓ", "79 ℓ"], "Die 54 ℓ sind 75 %. 54 : 0,75 = 72."],
 ["Wann ist der Grundwert gesucht?", ["Wenn das Ganze gesucht ist", "Wenn ein Teil gesucht ist", "Wenn nach Prozent gefragt ist"], "Wörter wie insgesamt, vorher, ursprünglich zeigen das Ganze."],
 ["30 € sind 20 %. Grundwert?", ["150 €", "6 €", "60 €", "15 €"], "30 : 0,2 = 150. Oder: 20 % ist ein Fünftel, also mal 5."],
 ["Blauwal: Heute gibt es 3 000. Das sind 1 % des ursprünglichen Bestands. Wie viele waren es? (Buch S. 64, Nr. 8)", ["300 000", "30 000", "3 000 000", "30"], "3 000 : 0,01 = 300 000. 1 % mal 100 = 100 %."],
 ["Ist der Grundwert größer oder kleiner als der Prozentwert, wenn p% unter 100 % ist?", ["größer", "kleiner", "gleich groß"], "Der Grundwert ist das Ganze, der Prozentwert nur ein Teil."],
 ["36 € sind 12 %. Grundwert?", ["300 €", "4,32 €", "3 €", "432 €"], "36 : 0,12 = 3 600 : 12 = 300."],
 ["In Kartoffeln sind 18 % Stärke. Wie viel kg Kartoffeln braucht man für 60 kg Stärke? (Buch S. 64, Nr. 4c)", ["etwa 333,3 kg", "10,8 kg", "78 kg", "etwa 3 333 kg"], "60 : 0,18 ≈ 333,3 kg."],
],
"m7": [
 ["Was ist der erste Schritt beim Dreisatz?", ["auf 1 % runterrechnen", "gleich mal 100 rechnen", "das %-Zeichen weglassen", "plus 100 rechnen"], "Erst auf 1 % runter, dann hoch."],
 ["100 % → 200 €. Was gehört zu 1 %?", ["2 €", "20 €", "0,20 €", "200 €"], "200 € : 100 = 2 €."],
 ["75 % → 54 ℓ. Was gehört zu 1 %?", ["0,72 ℓ", "72 ℓ", "7,2 ℓ", "0,54 ℓ"], "54 : 75 = 0,72."],
 ["Wann rechnest du laut Heft mit dem Dreisatz?", ["wenn p% gegeben ist und Pw oder Gw gesucht ist", "nur wenn p% gesucht ist", "nie"], "So steht es im Heft unter „%-Rechnung als Dreisatz“, Punkt a)."],
 ["p% ist gesucht. Was machst du laut Heft?", ["p% = Pw : Gw, dann in % umrechnen", "Dreisatz mit 1 €", "Pw · Gw rechnen"], "Das ist Punkt b) im Heft."],
 ["Warum machst du in beiden Spalten dasselbe?", ["Weil Prozent und Wert proportional sind.", "Weil es schöner aussieht.", "Weil die Zuordnung antiproportional ist."], "Doppelt so viel Prozent heißt doppelt so viel Wert."],
 ["40 % → 80 €. Was gehört zu 100 %?", ["200 €", "120 €", "32 €", "800 €"], "80 : 40 = 2 € für 1 %. Mal 100 = 200 €."],
],
"m8": [
 ["Die Einwohnerzahl ist um 6,8 % gesunken. Das sind 2 000 Einwohner weniger. Was sind die 2 000?", ["der Prozentwert zu 6,8 %", "der Grundwert", "der Prozentsatz"], "Die 2 000 sind der Teil, der weggefallen ist. Der Grundwert ist die Einwohnerzahl vorher."],
 ["60 % gehen wählen. Eine Partei bekommt 40 % der Stimmen. Wie viel Prozent aller Wahlberechtigten haben sie gewählt? (AH S. 21, Nr. 20)", ["24 %", "40 %", "100 %", "20 %"], "40 % von 60 % = 0,4 · 0,6 = 0,24 = 24 %."],
 ["„Wir 13 Jungen sind 52 % der Klasse.“ Wie viele Kinder hat die Klasse? (AH S. 21, Nr. 21b)", ["25", "13", "52", "27"], "13 : 0,52 = 25."],
 ["65 % der 80 Lehrkräfte sind Frauen. Wie viele Frauen? (AH S. 21, Nr. 21a)", ["52", "65", "28", "15"], "0,65 · 80 = 52."],
 ["243 von 712 Schülern sind Fahrschüler. Ungefähr wie viel Prozent? (AH S. 21, Nr. 21c)", ["etwa 34 %", "etwa 3,4 %", "etwa 66 %", "etwa 24 %"], "243 : 712 ≈ 0,34 = 34 %. Schätzen: 240 von 720 = ein Drittel ≈ 33 %."],
 ["Ein Preis wird „um 10 erhöht“. Ist das dasselbe wie „um 10 % erhöht“?", ["Nein, 10 % ist ein Anteil vom Preis.", "Ja, immer.", "Nur bei 100 €.", "Nur bei Prozentwerten."], "Nur bei einem Preis von genau 100 € wären 10 % auch 10 €."],
 ["Eine Gurke wiegt 400 g und hat 90 % Wasser. Wie viel Gramm sind nicht Wasser?", ["40 g", "360 g", "10 g", "90 g"], "10 % von 400 g = 40 g."],
 ["Ein Download zeigt oben 15 % und unten 371 von 2 682 KByte = 13,8 %. Was stimmt? (AH S. 21, Nr. 22)", ["13,8 % stimmt, die 15 % oben nicht.", "15 % stimmt.", "Beides stimmt.", "Keins von beiden stimmt."], "371 : 2 682 ≈ 0,138 = 13,8 %."],
],
}
for t in QUIZ:
    for q in QUIZ[t]:
        assert len(set(q[1])) == len(q[1]), q

# ---------------------------------------------------------------- Buch und Arbeitsheft: Lösungen
def L(nr, frage, rolle, rech, antwort):
    return dict(nr=nr, frage=frage, rolle=rolle, rech=rech, antwort=antwort)

BUCH = [
 ("Buch S. 64 · Vermischte Übungen zu den Grundaufgaben", [
  L("1", "Einwohnerzahl um 6,8 % gesunken, das sind 2 000 Einwohner. Wie viele Einwohner hat die Stadt?",
    f"{pw('Pw = 2 000')} (der Rückgang) · {ps('p% = 6,8 %')} · {gw('Gw gesucht')} (die Einwohner vorher)",
    "Gw = 2 000 : 0,068 ≈ 29 412<br>Heute: 29 412 − 2 000 ≈ 27 412",
    "Vorher hatte die Stadt etwa 29 400 Einwohner. Heute sind es noch etwa 27 400. <span class='meta'>Achtung Falle: Die 2 000 sind nicht die Einwohner, sondern nur der Rückgang.</span>"),
  L("2", "Eine 160 kg schwere Glocke aus Bronze enthält 104 kg Kupfer. Wie viel Prozent Kupfer, wie viel Prozent Zinn?",
    f"{gw('Gw = 160 kg')} · {pw('Pw = 104 kg')} · {ps('p% gesucht')}",
    "Kupfer: p% = 104 : 160 = 0,65 = 65 %<br>Zinn: 100 % − 65 % = 35 % &nbsp;(oder 56 kg : 160 kg = 0,35)",
    "Die Bronze enthält 65 % Kupfer und 35 % Zinn."),
  L("3", "Werbung: „Sie sparen 937,– = ca. 31 %“. Nimm Stellung.",
    f"{pw('Pw = 937 €')} (die Ersparnis) · {ps('p% = 31 %')} · {gw('Gw gesucht')} (der alte Preis)",
    "Gw = 937 : 0,31 ≈ 3 022,58 €<br>Neuer Preis: 3 022,58 € − 937 € ≈ 2 085,58 €",
    "Wenn 937 € etwa 31 % sind, hat das Gerät vorher etwa 3 023 € gekostet und kostet jetzt etwa 2 086 €. Die Werbung sagt aber nicht, was das Gerät vorher gekostet hat. Und „ca.“ heißt: Die 31 % sind gerundet. Prüfen kann man das nur mit dem alten Preis."),
  L("4", "a) Aus 50 t Kartoffeln gewinnt man 9 t Stärke. Wie viel Prozent? b) Wie viel t Stärke aus 400 t? c) Wie viel kg Kartoffeln für 60 kg Stärke?",
    f"a) {ps('p% gesucht')} · b) {pw('Pw gesucht')} · c) {gw('Gw gesucht')}",
    "a) p% = 9 : 50 = 0,18 = 18 %<br>b) Pw = 0,18 · 400 t = 72 t<br>c) Gw = 60 kg : 0,18 ≈ 333,3 kg",
    "a) Kartoffeln enthalten 18 % Stärke. b) Aus 400 t Kartoffeln bekommt man 72 t Stärke. c) Für 60 kg Stärke braucht man etwa 333,3 kg Kartoffeln."),
  L("5", "Bei 10 % bekommt man den Prozentwert, indem man den Grundwert (1) mit 1/10 multipliziert (2) durch 10 dividiert (3) mit 10 multipliziert (4) mit 0,10 multipliziert (5) um 10 erhöht (6) durch 0,10 dividiert.",
    "10 % = 10/100 = 1/10 = 0,1",
    "(1) wahr · (2) wahr · (3) falsch · (4) wahr · (5) falsch · (6) falsch",
    "Richtig sind (1), (2) und (4): Das ist alles „ein Zehntel davon“. Mal 10 und durch 0,10 machen den Wert zehnmal so groß. „Um 10 erhöhen“ heißt plus 10, das hat mit Prozent nichts zu tun."),
  L("6", "Verkehrskontrolle: 86 Fahrräder, davon 31,4 % mit defekter Beleuchtung · 57 Motorräder, davon 2,8 % zu laut · 371 Autos, davon 12,4 % nicht angeschnallt. (Ihr stellt euch selbst Fragen. Hier die naheliegenden.)",
    f"Jeweils {gw('Gw')} und {ps('p%')} gegeben, {pw('Pw gesucht')}",
    "Fahrräder: 0,314 · 86 ≈ 27,0 → 27<br>Motorräder: 0,028 · 57 ≈ 1,6 → 2<br>Autos: 0,124 · 371 ≈ 46,0 → 46",
    "27 Fahrräder hatten kaputtes Licht, 2 Motorräder waren zu laut, 46 Fahrer waren nicht angeschnallt. Es sind Fahrzeuge, darum wird auf ganze Zahlen gerundet."),
  L("7", "Der Tank ist noch zu 25 % gefüllt. Herr Krause tankt 54 ℓ, dann ist er voll. Wie viel passt in den Tank?",
    f"{pw('Pw = 54 ℓ')} · {ps('p% = 100 % − 25 % = 75 %')} · {gw('Gw gesucht')}",
    "Gw = 54 ℓ : 0,75 = 72 ℓ<br>" + ds(("Prozent", "Liter"), [("75 %", "54 ℓ"), ("1 %", "0,72 ℓ"), ("100 %", "72 ℓ")], [": 75", "· 100"]),
    "In den Tank passen 72 ℓ. <span class='meta'>Falle: Die 54 ℓ sind nicht 25 %, sondern die fehlenden 75 %.</span>"),
  L("8", "Wale: Heutiger Bestand und wie viel Prozent das vom ursprünglichen Bestand ist. Berechne den ursprünglichen Bestand.",
    f"{pw('Pw = heutiger Bestand')} · {ps('p%')} · {gw('Gw gesucht')} (ursprünglich)",
    "<div class='tbl'><table><tr><th>Wal</th><th>heute</th><th>%</th><th>ursprünglich (Gw = Pw : p%)</th></tr>"
    "<tr><td>Blauwal</td><td>3 000</td><td>1 %</td><td>300 000</td></tr>"
    "<tr><td>Südlicher Glattwal</td><td>7 000</td><td>12 %</td><td>≈ 58 333</td></tr>"
    "<tr><td>Pottwal</td><td>360 000</td><td>33 %</td><td>≈ 1 090 909</td></tr>"
    "<tr><td>Finnwal</td><td>25 000</td><td>5 %</td><td>500 000</td></tr>"
    "<tr><td>Zwergwal</td><td>760 000</td><td>88 %</td><td>≈ 863 636</td></tr>"
    "<tr><td>Buckelwal</td><td>42 000</td><td>36 %</td><td>≈ 116 667</td></tr>"
    "<tr><td>Grönlandwal</td><td>10 000</td><td>33 %</td><td>≈ 30 303</td></tr>"
    "<tr><td>Seiwal</td><td>55 000</td><td>21 %</td><td>≈ 261 905</td></tr></table></div>",
    "Beispiel Blauwal: 3 000 : 0,01 = 300 000. Früher gab es also etwa 300 000 Blauwale. <span class='meta'>Die Prozentzahlen auf der Grafik sind geschätzt. Darum sind die Ergebnisse auch nur ungefähr.</span>"),
 ]),
 ("Buch S. 65", [
  L("11", "a) 144 Schüler kommen zu Fuß, das sind 25 %. Wie viele Schüler hat die Schule? b) Von 550 Schülern kommen 38 % von auswärts. Wie viele? c) Von 840 Schülern sind 126 in Klasse 7. Wie viel Prozent sind in den anderen Klassenstufen?",
    f"a) {gw('Gw gesucht')} · b) {pw('Pw gesucht')} · c) {ps('p% gesucht')}",
    "a) Gw = 144 : 0,25 = 576<br>b) Pw = 0,38 · 550 = 209<br>c) andere: 840 − 126 = 714 → p% = 714 : 840 = 0,85 = 85 %",
    "a) Die Schule hat 576 Schüler. b) 209 Schüler kommen von auswärts. c) 85 % sind in den anderen Klassenstufen. <span class='meta'>Falle bei c: nicht die 15 % von Klasse 7!</span>"),
  L("12", "Jan trinkt 3 Flaschen zu je 0,7 ℓ. Wie viel gezuckertes Wasser hätte er bei Orangennektar (50 % Fruchtsaft), Orangenfruchtsaftgetränk (6 %) oder Orangenlimonade (3 %) getrunken?",
    f"{gw('Gw = 3 · 0,7 ℓ = 2,1 ℓ')} · Wasser = 100 % minus Fruchtsaft · {pw('Pw gesucht')}",
    "Nektar: 50 % Wasser → 0,5 · 2,1 ℓ = 1,05 ℓ<br>Fruchtsaftgetränk: 94 % → 0,94 · 2,1 ℓ = 1,974 ℓ<br>Limonade: 97 % → 0,97 · 2,1 ℓ = 2,037 ℓ",
    "Beim Nektar wären es 1,05 ℓ gezuckertes Wasser, beim Fruchtsaftgetränk etwa 1,97 ℓ und bei der Limonade etwa 2,04 ℓ. <span class='meta'>Falle: Gefragt ist nach dem Wasser, nicht nach dem Saft.</span>"),
  L("13", "Stromerzeugung 2012: insgesamt 629 Mrd. kWh. a) kWh je Energieträger? b) Anteil von Wasserkraft, Wind und Photovoltaik an der gesamten Strommenge? c) Ihr Anteil an den erneuerbaren Energien?",
    f"{gw('Gw = 629 Mrd. kWh')} · a) {pw('Pw gesucht')} · b), c) {ps('p% gesucht')}",
    "<div class='tbl'><table><tr><th>Energieträger</th><th>%</th><th>Mrd. kWh</th></tr>"
    "<tr><td>Braunkohle</td><td>26 %</td><td>163,54</td></tr><tr><td>Erneuerbare</td><td>22 %</td><td>138,38</td></tr>"
    "<tr><td>Steinkohle</td><td>19 %</td><td>119,51</td></tr><tr><td>Kernenergie</td><td>16 %</td><td>100,64</td></tr>"
    "<tr><td>Erdgas</td><td>12 %</td><td>75,48</td></tr><tr><td>Sonstige</td><td>5 %</td><td>31,45</td></tr>"
    "<tr><td>· Windenergie</td><td>8 %</td><td>50,32</td></tr><tr><td>· Biomasse</td><td>6 %</td><td>37,74</td></tr>"
    "<tr><td>· Fotovoltaik</td><td>4 %</td><td>25,16</td></tr><tr><td>· Wasserkraft</td><td>4 %</td><td>25,16</td></tr></table></div>"
    "b) 4 % + 8 % + 4 % = 16 %<br>c) 16 % von 22 %: 16 : 22 ≈ 0,727 ≈ 72,7 %",
    "b) Wasser, Wind und Sonne machen zusammen 16 % des ganzen Stroms aus. c) An den erneuerbaren Energien haben sie einen Anteil von etwa 72,7 %. <span class='meta'>Bei c ist der Grundwert nur der grüne Teil (22 %), nicht der ganze Kreis. Einzeln: Wasserkraft und Fotovoltaik je ≈ 18,2 %, Wind ≈ 36,4 %.</span>"),
  L("14", "Meerwasser hat 2,5 % bis 3,9 % Salz. Wie viel Meerwasser braucht man für 250 g Salz?",
    f"{pw('Pw = 250 g')} · {ps('p% = 2,5 % bzw. 3,9 %')} · {gw('Gw gesucht')}",
    "bei 2,5 %: Gw = 250 g : 0,025 = 10 000 g = 10 kg<br>bei 3,9 %: Gw = 250 g : 0,039 ≈ 6 410 g ≈ 6,4 kg",
    "Man braucht etwa 6,4 kg bis 10 kg Meerwasser. <span class='meta'>Mehr Salz im Wasser heißt: weniger Wasser nötig.</span>"),
  L("15", "Eine Gurke mit 90 % Wasser wiegt 400 g. Sie verliert nur Wasser und wiegt dann 300 g. Wie hoch ist jetzt der Wassergehalt?",
    "Was bleibt gleich? Der Teil, der kein Wasser ist!",
    "Kein Wasser: 10 % von 400 g = 40 g (bleibt gleich)<br>Nachher: Wasser = 300 g − 40 g = 260 g<br>p% = 260 : 300 ≈ 0,867 ≈ 86,7 %",
    "Die ausgetrocknete Gurke hat noch etwa 86,7 % Wasser. <span class='meta'>Schätzen: Viele denken an 60 % oder so. Aber die Gurke hat ja immer noch fast nur Wasser!</span>"),
 ]),
 ("Arbeitsheft S. 20", [
  L("15", "Orangensaftgetränk mit mindestens 12 % Fruchtsaft, 10 Trinkpacks zu je 200 ml. Wie viel ml Fruchtsaft in einem Pack, wie viel in allen 10?",
    f"{gw('Gw = 200 ml')} · {ps('p% = 12 %')} · {pw('Pw gesucht')}",
    "ein Pack: 0,12 · 200 ml = 24 ml<br>10 Packs: 10 · 24 ml = 240 ml",
    "In einem Pack sind mindestens 24 ml Fruchtsaft, in allen 10 Packs zusammen mindestens 240 ml."),
  L("16", "Kalbsleberwurst: Fettgehalt 35 % ± 5 %, 150 g. a) Wie viel Prozent Fett mindestens, höchstens? b) Wie viel Gramm?",
    "± 5 % heißt: 5 % weniger oder 5 % mehr",
    "a) mindestens 35 % − 5 % = 30 %, höchstens 35 % + 5 % = 40 %<br>b) 0,30 · 150 g = 45 g und 0,40 · 150 g = 60 g",
    "a) Mindestens 30 %, höchstens 40 % Fett. b) Das sind mindestens 45 g und höchstens 60 g Fett."),
  L("17", "Bowle (5 ℓ): 1,0 ℓ Orangensaft, 0,25 ℓ Zitronensaft, 0,75 ℓ roter Traubensaft, 1,25 ℓ Mineralwasser, 1,75 ℓ Pfirsichnektar. Anteile in Prozent?",
    f"{gw('Gw = 5 ℓ')} · {pw('Pw = die Zutat')} · {ps('p% gesucht')}",
    "Orangensaft: 1 : 5 = 0,2 = 20 %<br>Zitronensaft: 0,25 : 5 = 0,05 = 5 %<br>Traubensaft: 0,75 : 5 = 0,15 = 15 %<br>Mineralwasser: 1,25 : 5 = 0,25 = 25 %<br>Pfirsichnektar: 1,75 : 5 = 0,35 = 35 %",
    "20 % + 5 % + 15 % + 25 % + 35 % = 100 % ✓ <span class='meta'>Zusammen muss immer 100 % herauskommen. So kannst du dich selbst prüfen.</span>"),
  L("18", "Schätze mal: Genau eine Antwort ist richtig (ohne Taschenrechner).",
    "Runden und im Kopf rechnen",
    "a) 4,5 % von 39 750 € ≈ 5 % von 40 000 € = 2 000 € → <b>1 788,75 €</b><br>b) 23 von 30 ≈ knapp unter 80 % → <b>76,7 %</b><br>c) 5,6 % von 241 643 ≈ zwischen 12 000 und 14 500 → <b>13 532</b><br>d) 140 € von 250 € → 125 € wären 50 %, etwas mehr → <b>56 %</b><br>e) 23 Zelte ≈ 70 % → 23 : 0,7 ≈ 32,9 → <b>33</b>",
    "a) 1 788,75 € · b) 76,7 % · c) 13 532 · d) 56 % · e) 33"),
 ]),
 ("Arbeitsheft S. 21 · Bist du kompetent?", [
  L("20", "Wahlbeteiligung 60 %. Die Partei bekommt 40 % der Stimmen. Wie viel Prozent der Wahlberechtigten wählten sie?",
    "Prozent vom Prozent: 40 % von 60 %",
    "0,4 · 0,6 = 0,24 = 24 %",
    "24 % der Wahlberechtigten haben die Partei gewählt. <span class='meta'>Falle: nicht 40 %! Die 40 % sind nur von denen, die gewählt haben.</span>"),
  L("21", "Prüfe die Aussagen: a) 65 % der 80 Lehrkräfte sind Frauen. b) „Wir 13 Jungen sind 52 % der Klasse 6a.“ c) 243 der 712 Schüler sind Fahrschüler.",
    f"a) {pw('Pw gesucht')} · b) {gw('Gw gesucht')} · c) {ps('p% gesucht')}",
    "a) 0,65 · 80 = 52<br>b) 13 : 0,52 = 25<br>c) 243 : 712 ≈ 0,341 ≈ 34,1 %",
    "a) 52 Lehrkräfte sind Frauen. b) Die Klasse hat 25 Kinder (also 12 Mädchen). c) Etwa 34 % sind Fahrschüler."),
  L("22", "Download: 371 KByte von 2 682 KByte, die Anzeige sagt 13,8 %. Ist das exakt?",
    f"{pw('Pw = 371')} · {gw('Gw = 2 682')} · {ps('p% gesucht')}",
    "p% = 371 : 2 682 ≈ 0,13833 ≈ 13,8 %",
    "13,8 % stimmt (gerundet). Ganz exakt ist es nicht, genau sind es 13,833… %. <span class='meta'>Und oben im Fenster steht „15 % abgeschlossen“. Das passt nicht dazu!</span>"),
 ]),
]

def buch_page():
    b = '<p class="crumb">Thema 9 von 9</p>\n<h1>Buch und Arbeitsheft: Lösungen</h1>\n'
    b += '<div class="box merke"><h3>So geht\'s</h3><p>Das sind die Übungsaufgaben für die Klassenarbeit: <b>Buch S. 64 Nr. 1–8</b>, <b>S. 65 Nr. 11–15</b> und <b>Arbeitsheft S. 20 und 21</b>.</p>'
    b += '<ol><li>Rechne die Aufgabe zuerst <b>im Heft</b>.</li><li>Schreib immer dazu: Was ist {GW}, {PW}, {PS}? Was ist gesucht?</li><li>Dann tippe auf <b>„Lösung zeigen“</b> und vergleiche.</li></ol>'.format(GW=GW, PW=PW, PS=PS)
    b += '<p class="meta">Im Arbeitsheft fehlen hier Nr. 19 (Figur) und Nr. 23 (Kreisdiagramm). Die musst du an der Zeichnung im Heft ablesen.</p></div>\n'
    for head, tasks in BUCH:
        b += f'<h2 class="part" style="font-size:1.2rem">{head}</h2>\n'
        for t in tasks:
            b += f'<div class="box bt"><h3><span class="btn-nr">Nr. {t["nr"]}</span> {t["frage"]}</h3>'
            b += f'<details class="loes"><summary>Lösung zeigen</summary><p class="meta">{t["rolle"]}</p><div class="rech">{t["rech"]}</div><p><b>Antwort:</b> {t["antwort"]}</p></details></div>\n'
    b += nextbtn(8)
    return b

# ---------------------------------------------------------------- Probe-Arbeit
def task(n, q, body, sol, lines=0, pts=""):
    l = '<div class="lines"></div>' * lines
    p = f'<b class="pts">{pts}</b>' if pts else ""
    return f'<div class="task"><h3>{n}. {q}{p}</h3>{body}{l}<div class="sol">{sol}</div></div>\n'

def probe():
    # Kontrolle aller Lösungen
    assert Fr(30, 100) * 450 == 135 and Fr(125, 1000) * 64 == 8 and Fr(3, 100) * 900 == 27 and Fr(75, 100) * 36 == 27
    assert Fr(18, 24) == Fr(75, 100) and Fr(42, 120) == Fr(35, 100) and Fr(7, 200) == Fr(35, 1000)
    assert 45 / Fr(15, 100) == 300 and 9 / Fr(4, 100) == 225 and 27 / Fr(90, 100) == 30
    assert Fr(15, 100) * 640 == 96 and 640 - 96 == 544
    assert 42 / Fr(70, 100) == 60 and Fr(7, 28) == Fr(1, 4)
    assert 48 / Fr(80, 100) == 60
    b = '<h1>Probe-Arbeit Mathe: Prozentrechnung</h1>\n<p class="meta">Zeit: 45 Minuten · Schreib zu jeder Aufgabe die Rechnung und einen Antwortsatz auf.</p>\n'
    tbl = ('<div class="tbl"><table class="conv"><tr><th>Prozent</th><th>Bruch</th><th>Dezimalzahl</th></tr>'
           f'<tr><td>50 %</td><td></td><td></td></tr><tr><td></td><td>{fr(1, 4)}</td><td></td></tr><tr><td></td><td></td><td>0,2</td></tr>'
           f'<tr><td>12,5 %</td><td></td><td></td></tr><tr><td></td><td>{fr(3, 4)}</td><td></td></tr><tr><td>1 %</td><td></td><td></td></tr></table></div>')
    b += task(1, "Ergänze die Tabelle.", tbl, f"50 % = {fr(1, 2)} = 0,5 · 25 % = {fr(1, 4)} = 0,25 · 20 % = {fr(1, 5)} = 0,2 · 12,5 % = {fr(1, 8)} = 0,125 · 75 % = {fr(3, 4)} = 0,75 · 1 % = {fr(1, 100)} = 0,01", 0, "6 P.")
    b += task(2, "Berechne den Prozentwert.", "<p>a) 30 % von 450 € &nbsp; b) 12,5 % von 64 kg &nbsp; c) 3 % von 900 ℓ &nbsp; d) 75 % von 36 m</p>",
              "a) 0,3 · 450 € = 135 € · b) 64 kg : 8 = 8 kg · c) 0,03 · 900 ℓ = 27 ℓ · d) 36 m : 4 · 3 = 27 m", 3, "8 P.")
    b += task(3, "Berechne den Prozentsatz.", "<p>a) 18 von 24 Kindern &nbsp; b) 42 € von 120 € &nbsp; c) 7 kg von 200 kg</p>",
              f"a) 18 : 24 = 0,75 = 75 % · b) 42 : 120 = 0,35 = 35 % · c) 7 : 200 = 0,035 = 3,5 %", 3, "6 P.")
    b += task(4, "Berechne den Grundwert.", "<p>a) 45 Schüler sind 15 %. &nbsp; b) 9 € sind 4 %. &nbsp; c) 27 m sind 90 %.</p>",
              "a) 45 : 0,15 = 300 Schüler · b) 9 € : 0,04 = 225 € · c) 27 m : 0,9 = 30 m", 3, "6 P.")
    b += task(5, "Ein Fahrrad kostet 640 €. Im Angebot ist es 15 % billiger. Wie viel Euro spart man? Was kostet das Fahrrad jetzt?", "",
              "Pw = 0,15 · 640 € = 96 €. Neuer Preis: 640 € − 96 € = 544 €. Antwort: Man spart 96 €. Das Fahrrad kostet jetzt 544 €.", 4, "4 P.")
    b += task(6, "Ein Tank ist noch zu 30 % gefüllt. Lisa tankt 42 ℓ, dann ist er voll. Wie viel Liter passen in den Tank? Rechne mit dem Dreisatz.", "",
              ds(("Prozent", "Liter"), [("70 %", "42 ℓ"), ("1 %", "0,6 ℓ"), ("100 %", "60 ℓ")], [": 70", "· 100"]) + "Die 42 ℓ sind 100 % − 30 % = 70 %. Antwort: In den Tank passen 60 ℓ.", 5, "5 P.")
    b += task(7, "In einer Klasse sind 28 Kinder. 7 Kinder sind krank. a) Wie viel Prozent sind krank? b) Wie viel Prozent sind gesund?", "",
              f"a) 7 : 28 = {fr(1, 4)} = 0,25 = 25 % · b) 100 % − 25 % = 75 %", 3, "4 P.")
    b += task(8, "Bei 20 % bekommt man den Prozentwert, wenn man den Grundwert … Kreuze an: wahr oder falsch?",
              "<p>(1) durch 5 teilt &nbsp; (2) mit 0,2 multipliziert &nbsp; (3) mit 20 multipliziert &nbsp; (4) um 20 verringert</p>",
              "(1) wahr · (2) wahr · (3) falsch · (4) falsch. 20 % = 0,2 = ein Fünftel.", 1, "4 P.")
    b += task(9, "Schätze ohne genau zu rechnen: Etwa wie viel sind 9,8 % von 3 012 €? Schreib auf, wie du gerundet hast.", "",
              "9,8 % ≈ 10 % und 3 012 € ≈ 3 000 €. 10 % von 3 000 € = 300 €. Also etwa 300 €.", 2, "3 P.")
    b += task(10, "Knobelaufgabe: Ein Pullover kostet nach 20 % Rabatt noch 48 €. Wie teuer war er vorher?", "",
              "Nach dem Rabatt zahlt man 100 % − 20 % = 80 %. Gw = 48 € : 0,8 = 60 €. Antwort: Der Pullover hat vorher 60 € gekostet. Probe: 20 % von 60 € = 12 €, 60 € − 12 € = 48 € ✓", 4, "4 P.")
    b += '<p class="meta noprint">Insgesamt 50 Punkte. Die echte Arbeit kann anders aufgebaut sein. Die Probe-Arbeit hat Claude geschrieben, nicht dein Lehrer.</p>'
    return b

# ---------------------------------------------------------------- Seite bauen
HEAD = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} – Mathe</title>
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
<script src="extra.js?v={ver}"></script>
</body>
</html>
"""
EXTRA_CSS = """
/* Mathe: Prozentrechnung */
:root{--pw:#1F56B0;--gw:#1F7A3A;--ps:#C7372C;--pwbg:#E3ECFA;--gwbg:#E0F1E5;--psbg:#FBE4E1}
@media (prefers-color-scheme:dark){:root{--pw:#86B2F5;--gw:#7DD69A;--ps:#F59389;--pwbg:#1D2B45;--gwbg:#1A3324;--psbg:#43211E}}
.r-pw{color:var(--pw)}.r-gw{color:var(--gw)}.r-ps{color:var(--ps)}
b.r-pw,b.r-gw,b.r-ps{font-weight:700}
.big{font-size:1.2rem;line-height:1.7}
.fr{display:inline-block;vertical-align:middle;text-align:center;font-size:.85em;line-height:1.15;margin:0 .1em}
.fr i{display:block;font-style:normal;padding:0 .2em}
.fr i:first-child{border-bottom:1.5px solid currentColor}
.ov{text-decoration:overline}
table.conv td,table.conv th{text-align:center;min-width:5.5rem;padding:.35rem .5rem}
table.roles td{vertical-align:top;padding:.4rem .5rem}
table.roles td:first-child{white-space:nowrap}
.pellworm{border-left:6px solid var(--pw)}
.warn{border-left:6px solid var(--bad)}
table.ds{border-collapse:collapse;margin:.6rem 0;font-size:1.1rem}
table.ds th{padding:.2rem 1rem;border-bottom:2px solid var(--line)}
table.ds td{padding:.25rem 1rem;text-align:center}
table.ds tr.op td{font-size:.85rem;color:var(--violet);font-weight:700;padding:0 1rem}
.ds-q{display:inline-block;min-width:2.2rem;border:2px dashed var(--violet);border-radius:8px;padding:0 .4rem;font-weight:700;color:var(--violet)}
.tr-q{font-size:1.1rem;margin:.2rem 0 .8rem}
.tr-big{display:block;font-size:1.9rem;font-weight:700;margin:.4rem 0}
.tr-lab{display:block;font-weight:700;margin:.6rem 0 .3rem}
.tr-in{display:flex;gap:.5rem;align-items:center}
.tr-in input{flex:1;min-width:0;max-width:14rem;font:1.35rem "Atkinson Hyperlegible",sans-serif;padding:.55rem .8rem;border:2px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);-webkit-appearance:none}
.tr-in input:focus{outline:3px solid var(--violet);outline-offset:1px}
.tr-in input.right{border-color:var(--ok);background:var(--okbg)}.tr-in input.wrong{border-color:var(--bad);background:var(--badbg)}
.tr-unit{font-size:1.2rem;font-weight:700;min-width:2rem}
.tr-three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:.5rem}
.tr-three .opt{text-align:center;font-weight:700;font-size:1.1rem;padding:.9rem .4rem}
.tr-three .opt small{font-weight:400;color:var(--muted)}
.tr-formel .opt{font-size:1rem}
.tr-again{color:var(--th);font-weight:700;font-size:.9rem;margin:0 0 .3rem}
@media (max-width:520px){.tr-three{grid-template-columns:1fr}}
/* Formeldreieck */
.fd{position:relative;width:260px;height:200px;margin:.8rem auto}
.fd-tri{position:absolute;inset:0;background:var(--violetbg);clip-path:polygon(50% 0,100% 100%,0 100%);-webkit-clip-path:polygon(50% 0,100% 100%,0 100%)}
.fd-line{position:absolute;left:62px;right:62px;top:108px;height:3px;background:var(--ink)}
.fd-top,.fd-l,.fd-r{position:absolute;font:800 1.9rem "Bricolage Grotesque",sans-serif;background:none;border:0;padding:.1rem .4rem;border-radius:10px;cursor:pointer;line-height:1.2}
.fd-top{left:50%;top:52px;margin-left:-1.6rem;color:var(--pw)}
.fd-l{left:44px;top:128px;color:var(--ps)}
.fd-r{right:40px;top:128px;color:var(--gw)}
.fd-dot{position:absolute;left:50%;top:128px;margin-left:-.25rem;font:800 1.9rem sans-serif;line-height:1.2}
button.fd-top,button.fd-l,button.fd-r{border:2px dashed currentColor;background:var(--surface)}
.fd-k.cov{background:var(--ink)!important;color:var(--ink)!important;border-style:solid}
.fd-out{min-height:7rem}
.fd-f{font-size:1.35rem}
.bt h3{font-size:1.05rem;line-height:1.4}
.btn-nr{display:inline-block;background:var(--violet);color:var(--surface);border-radius:8px;padding:0 .5rem;margin-right:.3rem;font-size:.95rem}
.rech{background:var(--bg);border-radius:10px;padding:.6rem .8rem;line-height:1.7;margin:.4rem 0}
.rech table{font-size:.95rem}
@media print{.fd-tri{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
"""

def nav(cur):
    items = [("../index.html", "← Fächer", None), ("index.html", "🏠 Start", "start")]
    items += [(s["file"], s["nav"], s["id"]) for s in STEPS]
    items.append(("sketchnote.html", "🗺️ Sketchnote", "sketch"))
    items.append(("zuordnungen.html", "↺ Zuordnungen", "zu"))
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

TRAINER = {
 "m1": [("Umrechnen", "Was ist dasselbe? Tippe auf die richtige Zahl.", '<div class="box" data-trainer="conv"></div>')],
 "m2": [("Was ist gesucht?", "Lies die Aufgabe. Ist der Grundwert, der Prozentwert oder der Prozentsatz gesucht?", '<div class="box" data-trainer="role"></div>')],
 "m3": [("Zuhalten", "Probier das Dreieck aus.", '<div class="box" data-trainer="dreieck"></div>'),
        ("Welche Formel?", "Lies die Aufgabe. Welche Formel brauchst du? Du musst noch nicht rechnen.", '<div class="box" data-trainer="formel"></div>')],
 "m4": [("Rechnen", "Rechne auf einem Zettel. Dann tippe die Zahl ein.", '<div class="box" data-trainer="calc" data-set="pw"></div>')],
 "m5": [("Rechnen", "Rechne auf einem Zettel. Tippe die Lösung in Prozent ein.", '<div class="box" data-trainer="calc" data-set="ps"></div>')],
 "m6": [("Rechnen", "Rechne auf einem Zettel. Dann tippe die Zahl ein.", '<div class="box" data-trainer="calc" data-set="gw"></div>')],
 "m7": [("Dreisatz-Tabelle ausfüllen", "Fülle die Lücken ① und ② aus. Die Rechenschritte stehen an den Pfeilen.", '<div class="box" data-trainer="ds"></div>')],
 "m8": [("Schätzen", "Welche Antwort passt? Erst überschlagen, dann tippen.", '<div class="box" data-trainer="est"></div>')],
}

def trainer_data():
    return dict(conv=CONV, scen=SCEN, pure=PURE, ds=DS, est=EST)

# ---------------------------------------------------------------- Sketchnote
SKETCH = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Sketchnote Mathe Prozentrechnung</title>
<link href="https://fonts.googleapis.com/css2?family=Kalam:wght@400;700&family=Gochi+Hand&display=swap" rel="stylesheet">
<style>
@page{size:A4 landscape;margin:0}
html,body{margin:0;background:#FFFDF6}
body{width:297mm;height:210mm;font:13.5px/1.35 Kalam,cursive;color:#1E1E2A;position:relative;overflow:hidden}
.t{position:absolute;left:9mm;top:7mm;display:flex;align-items:baseline;gap:5mm}
.t h1{font:400 40px "Gochi Hand",cursive;margin:0;background:#FFF0A8;padding:1mm 4mm;border-radius:3mm}
.t span{font:400 24px "Gochi Hand",cursive}
.when{position:absolute;right:9mm;top:10mm;font:400 18px "Gochi Hand",cursive}
.b{position:absolute;background:#fff;border:2.4px solid #1E1E2A;border-radius:4mm 2mm 5mm 2mm;box-shadow:2.5px 3px 0 #1E1E2A;padding:2.5mm 3.5mm;box-sizing:border-box}
.b h2{font:400 19px "Gochi Hand",cursive;margin:0 0 1.2mm;display:inline-block;padding:0 2mm;border-radius:2mm}
.b p{margin:.7mm 0}
.c1{background:#E3D9F7}.c2{background:#FBE0C8}.c3{background:#D6EFDD}.c4{background:#FFF0A8}.c5{background:#F9D6DE}.c6{background:#D7E8F5}
.pw{color:#1F56B0;font-weight:700}.gw{color:#1F7A3A;font-weight:700}.ps{color:#C7372C;font-weight:700}
.fr{display:inline-block;vertical-align:middle;text-align:center;font-size:.85em;line-height:1.1}.fr i{display:block;font-style:normal;padding:0 .15em}.fr i:first-child{border-bottom:1.3px solid currentColor}
table{border-collapse:collapse;font-size:13px;line-height:1.25}td,th{padding:.3mm 2mm .3mm 0;text-align:left}
.ds td{text-align:center;padding:0 3mm}.ds .op td{font-size:11px;color:#6A4FC4}
.tri{position:absolute;left:115mm;top:73mm;width:67mm;height:53mm}
.tri svg{width:100%;height:100%}
svg.ar{position:absolute;left:0;top:0;width:297mm;height:210mm;pointer-events:none}
.big{font-size:16px}
</style></head><body>
<svg class="ar" viewBox="0 0 297 210"><defs><marker id="m" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#1E1E2A"/></marker></defs>
<g stroke="#1E1E2A" stroke-width=".7" fill="none" marker-end="url(#m)">
<path d="M126,82 L106,72"/><path d="M171,82 L191,72"/><path d="M148.5,74 L148.5,70"/><path d="M118,118 L105,124"/><path d="M180,118 L193,124"/>
</g></svg>
<div class="t"><h1>MATHE</h1><span>Prozentrechnung</span></div>
<div class="when">Klassenarbeit am Mittwoch, 16.12.</div>

<div class="b" style="left:9mm;top:24mm;width:96mm;height:57mm"><h2 class="c1">🔢 Prozent · Bruch · Dezimalzahl</h2>
<p>Alle drei geben einen <b>Anteil</b> an. <b>Prozentsatz = Anteil in 100steln</b>, ohne Einheit.</p>
<table><tr><td>50 %</td><td>= <span class="fr"><i>1</i><i>2</i></span></td><td>= 0,5</td><td style="padding-left:4mm">25 %</td><td>= <span class="fr"><i>1</i><i>4</i></span></td><td>= 0,25</td></tr>
<tr><td>20 %</td><td>= <span class="fr"><i>1</i><i>5</i></span></td><td>= 0,2</td><td style="padding-left:4mm">12,5 %</td><td>= <span class="fr"><i>1</i><i>8</i></span></td><td>= 0,125</td></tr>
<tr><td>1 %</td><td>= <span class="fr"><i>1</i><i>100</i></span></td><td>= 0,01</td><td style="padding-left:4mm">33⅓ %</td><td>= <span class="fr"><i>1</i><i>3</i></span></td><td>= 0,333…</td></tr></table>
<p>% → Dezimal: <b>: 100</b> &nbsp; Dezimal → %: <b>· 100</b></p>
<p>8 von 32 Kindern: <span class="fr"><i>8</i><i>32</i></span> = <span class="fr"><i>1</i><i>4</i></span> = 25 % = 0,25</p></div>

<div class="b" style="left:110mm;top:24mm;width:78mm;height:44mm"><h2 class="c6">🏝️ Die drei Wörter</h2>
<p class="big">„Auf der Insel <span class="pw">Pellworm</span> herrscht <span class="ps">p%</span> <span class="gw">Gegenwind</span>.“</p>
<p><span class="gw">Gw</span> = Grundwert = das Ganze = 100 %</p>
<p><span class="pw">Pw</span> = Prozentwert = der Teil</p>
<p><span class="ps">p%</span> = Prozentsatz = wie viel %</p></div>

<div class="b" style="left:193mm;top:24mm;width:95mm;height:57mm"><h2 class="c2">✖ Prozentwert gesucht</h2>
<p class="big"><span class="pw">Pw</span> = <span class="ps">p%</span> · <span class="gw">Gw</span></p>
<p>„Anteil mal Ganzes“: 40 % von 200 € = 0,4 · 200 € = <b>80 €</b></p>
<p><b>Kopf-Tricks:</b> 50 % = : 2 · 25 % = : 4 · 20 % = : 5<br>10 % = : 10 · 1 % = : 100 · 5 % = Hälfte von 10 %</p>
<p>Einheit wie beim Grundwert (€, kg …)</p></div>

<div class="tri"><svg viewBox="0 0 146 120"><path d="M73 4 L142 116 L4 116 Z" fill="#FFF0A8" stroke="#1E1E2A" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="38" y1="66" x2="108" y2="66" stroke="#1E1E2A" stroke-width="2.4"/>
<text x="73" y="58" text-anchor="middle" font-family="Gochi Hand" font-size="28" fill="#1F56B0">Pw</text>
<text x="73" y="100" text-anchor="middle" font-family="Gochi Hand" font-size="26"><tspan fill="#C7372C">p%</tspan><tspan fill="#1E1E2A"> · </tspan><tspan fill="#1F7A3A">Gw</tspan></text></svg></div>
<div style="position:absolute;left:108mm;top:127mm;width:81mm;text-align:center;font:400 14px/1.25 'Gochi Hand',cursive">Halte zu, was du suchst!<br>nebeneinander = mal · Bruchstrich = geteilt</div>

<div class="b" style="left:9mm;top:87mm;width:96mm;height:50mm"><h2 class="c3">➗ Prozentsatz gesucht</h2>
<p class="big"><span class="ps">p%</span> = <span class="pw">Pw</span> : <span class="gw">Gw</span> → in % umrechnen</p>
<p>Teil durch Ganzes!<br>104 kg von 160 kg: 104 : 160 = 0,65 = <b>65 %</b></p>
<p>Rest? 100 % − 65 % = 35 %</p>
<p>Ohne TR: <span class="fr"><i>18</i><i>24</i></span> = <span class="fr"><i>3</i><i>4</i></span> = 75 %</p></div>

<div class="b" style="left:193mm;top:87mm;width:95mm;height:50mm"><h2 class="c5">➗ Grundwert gesucht</h2>
<p class="big"><span class="gw">Gw</span> = <span class="pw">Pw</span> : <span class="ps">p%</span></p>
<p>144 Schüler sind 25 %: 144 : 0,25 = <b>576</b></p>
<p>Wörter: insgesamt, vorher, ursprünglich</p>
<p>Gw ist <b>größer</b> als Pw. Probe: 25 % von 576 = 144 ✓</p></div>

<div class="b" style="left:9mm;top:143mm;width:120mm;height:60mm"><h2 class="c4">🙂 Dreisatz geht IMMER</h2>
<p>p% gegeben → Pw oder Gw mit Dreisatz. Erst auf <b>1 %</b>, dann hoch.</p>
<div style="display:flex;gap:8mm">
<table class="ds"><tr><td>100 %</td><td>200 €</td></tr><tr class="op"><td>: 100 ↓</td><td>↓ : 100</td></tr><tr><td>1 %</td><td>2 €</td></tr><tr class="op"><td>· 40 ↓</td><td>↓ · 40</td></tr><tr><td>40 %</td><td><b>80 €</b></td></tr></table>
<table class="ds"><tr><td>75 %</td><td>54 ℓ</td></tr><tr class="op"><td>: 75 ↓</td><td>↓ : 75</td></tr><tr><td>1 %</td><td>0,72 ℓ</td></tr><tr class="op"><td>· 100 ↓</td><td>↓ · 100</td></tr><tr><td>100 %</td><td><b>72 ℓ</b></td></tr></table></div></div>

<div class="b" style="left:135mm;top:143mm;width:153mm;height:60mm"><h2 class="c1">⚠️ Fallen und Schätzen</h2>
<p>• „Um 6,8 % <b>gesunken</b>, 2 000 weniger“: 2 000 ist der <span class="pw">Pw</span>, nicht der Grundwert!</p>
<p>• Tank 25 % voll, man tankt 54 ℓ: Die 54 ℓ sind <b>75 %</b>.</p>
<p>• Nach dem <b>anderen</b> Teil gefragt? 100 % minus …</p>
<p>• Prozent vom Prozent: 40 % von 60 % = 0,4 · 0,6 = 24 %</p>
<p>• „um 10 erhöht“ ist nicht „um 10 % erhöht“</p>
<p>• Schätzen: runden! 4,5 % von 39 750 € ≈ 5 % von 40 000 € = 2 000 €</p></div>
</body></html>"""

def render_sketch():
    """PNG und PDF der Sketchnote erzeugen (braucht Playwright + Chrome). Ohne die beiden bleibt das alte Bild."""
    sk = os.path.join(ROOT, "_build", "sketchnotes")
    html = os.path.join(sk, "mathe.html")
    open(html, "w", encoding="utf-8").write(SKETCH)
    if os.environ.get("SKETCH") != "1":
        return
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1123, "height": 794}, device_scale_factor=2)
        pg.goto("file://" + html); pg.wait_for_timeout(2500)
        pg.screenshot(path=os.path.join(sk, "mathe.png"))
        pg.pdf(path=os.path.join(sk, "mathe.pdf"), width="297mm", height="210mm", print_background=True)
        br.close()

def main():
    os.makedirs(OUT, exist_ok=True)
    # alte Seite (Zuordnungen) als Wiederholung behalten
    old = os.path.join(OUT, "index.html")
    if os.path.exists(old) and "data-page" not in open(old, encoding="utf-8").read()[:3000]:
        shutil.move(old, os.path.join(OUT, "zuordnungen.html"))
    keep = {"zuordnungen.html"}
    for fn in os.listdir(OUT):
        if fn not in keep:
            os.remove(os.path.join(OUT, fn))
    # Start
    b = f'<h1>Mathe</h1>\n<p class="sub">Klassenarbeit am {ARBEIT} · Prozentrechnung</p>\n'
    b += '<div class="box merke"><h3>So lernst du</h3><p>Mach die Themen <b>der Reihe nach</b>. Jedes Thema ist eine eigene Seite: erst lesen, dann Karten, dann üben. Unten tippst du auf <b>„Fertig ✓“</b>.</p>'
    b += '<p><b>Plan:</b> Samstag 1–3 · Sonntag 4–6 · Montag (nach Englisch) 7–8 · Dienstag 9, Großes Quiz und Probe-Arbeit.</p>'
    b += '<p><b>Wenig Zeit?</b> Dann mach unbedingt <b>2 Pellworm</b>, <b>3 Dreieck</b>, <b>7 Dreisatz</b> und <b>9 Buch-Lösungen</b>.</p><p class="meta" id="st-left"></p></div>\n'
    for i, s in enumerate(STEPS):
        b += f'<a class="step" data-step="{s["id"]}" href="{s["file"]}"><span class="num">{i+1}</span><span class="stxt"><b>{s["title"]}</b><span class="meta"> · {s["dur"]}</span><br><span class="meta">{s["desc"]}</span></span></a>\n'
    b += '<a class="step extra" href="sketchnote.html"><span class="num">🗺️</span><span class="stxt"><b>Sketchnote: alles auf einen Blick</b><br><span class="meta">Das ganze Thema auf einer Seite, mit PDF zum Ausdrucken.</span></span></a>\n'
    b += '<div class="box" id="st-all" hidden><h3>🎉 Super, alles geschafft!</h3><p>Du bist gut vorbereitet. Am Abend vor der Arbeit: Sketchnote anschauen und das große Quiz nochmal machen.</p></div>\n'
    b += '<p><button class="btn ghost small" id="st-reset">Alle Haken löschen</button></p>'
    b += '<div class="oldlist" style="margin-top:2rem"><h2 class="part" style="font-size:1.15rem">Zum Wiederholen</h2>'
    b += '<a class="step extra" href="zuordnungen.html"><span class="num">↺</span><span class="stxt"><b>Zuordnungen (Test vom 18.11.)</b><br><span class="meta">proportional und antiproportional, Dreisatz mit Pfeilen</span></span></a></div>\n'
    write("index.html", page("start", "Start", b))
    # Themen
    for i, s in enumerate(TOPICS):
        t = s["id"]
        if t == "m9":
            write(s["file"], page(t, s["title"], buch_page()))
            continue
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
    b += part("+", "Alles gemischt rechnen", "Prozentwert, Prozentsatz und Grundwert durcheinander. Erst überlegen: Was ist gesucht?") + '<div class="box" data-trainer="calc" data-set="mix"></div>\n' + nextbtn(len(TOPICS))
    write("gemischt.html", page("gem", "Großes Quiz", b))
    # Probe
    tools = '<div class="row noprint"><button class="btn ghost" data-sol>Lösungen zeigen</button><button class="btn" data-print="0">Drucken</button><button class="btn ghost" data-print="1">Mit Lösungen drucken</button></div>\n'
    b = '<p class="hint noprint">So geht\'s: Drucke die Probe-Arbeit aus oder schreib auf Papier. Nimm dir 45 Minuten. Erst danach tippst du auf „Lösungen zeigen“ und vergleichst.</p>\n' + tools + probe() + "\n" + nextbtn(len(STEPS) - 1)
    write("probe.html", page("probe", "Probe-Arbeit", b))
    # Sketchnote
    render_sketch()
    sk = os.path.join(ROOT, "_build", "sketchnotes")
    if os.path.exists(os.path.join(sk, "mathe.png")):
        shutil.copy(os.path.join(sk, "mathe.png"), os.path.join(OUT, "sketchnote.png"))
        shutil.copy(os.path.join(sk, "mathe.pdf"), os.path.join(OUT, "sketchnote.pdf"))
    b = '<h1>Sketchnote: alles auf einen Blick</h1>\n'
    b += '<p class="hint">Hier siehst du das ganze Thema auf einer Seite. Schau zuerst in die Mitte auf das Formeldreieck, dann folge den Pfeilen. Tippe auf das Bild, um es groß zu sehen.</p>\n'
    b += f'<p class="noprint"><a class="btn" href="sketchnote.pdf?v={VER}">PDF zum Ausdrucken</a></p>\n'
    b += f'<a href="sketchnote.png?v={VER}"><img src="sketchnote.png?v={VER}" alt="Sketchnote Mathe: Prozentrechnung auf einer Seite" style="display:block;width:100%;height:auto;border:1px solid #ccc;border-radius:12px"></a>\n'
    write("sketchnote.html", page("sketch", "Sketchnote", b))
    # Skripte
    js = open(os.path.join(ROOT, "_build", "app.src.js"), encoding="utf-8").read()
    js = js.replace('"chem-', '"mathe-pr-')
    old_q = 'const list=page==="gem"?D.topics.flatMap(t=>D.quiz[t]):D.quiz[page]'
    assert old_q in js
    js = js.replace(old_q, 'const list=page==="gem"?shuffle(D.topics.flatMap(t=>D.quiz[t]||[])).slice(0,30):D.quiz[page]')
    data = dict(cards=CARDS, quiz=QUIZ, steps=[s["id"] for s in STEPS], topics=[s["id"] for s in TOPICS])
    write("app.js", js.replace("__DATA__", json.dumps(data, ensure_ascii=False)))
    ex = open(os.path.join(ROOT, "_build", "mathe.extra.js"), encoding="utf-8").read()
    write("extra.js", ex.replace("__MATHE__", json.dumps(trainer_data(), ensure_ascii=False)))
    write("app.css", open(os.path.join(ROOT, "_build", "app.css"), encoding="utf-8").read() + EXTRA_CSS)
    print("gebaut:", sorted(os.listdir(OUT)))

if __name__ == "__main__":
    main()
