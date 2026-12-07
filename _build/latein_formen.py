#!/usr/bin/env python3
"""Lateinische Verbformen (Präsens, Imperfekt, Futur I) nach den Regeln aus dem Begleitbuch S. 59–60.
Wird von latein.py benutzt. Aufruf allein: python3 _build/latein_formen.py (prüft die Formen)."""

P = ["1. P. Sg.", "2. P. Sg.", "3. P. Sg.", "1. P. Pl.", "2. P. Pl.", "3. P. Pl."]
WERDEN = ["ich werde", "du wirst", "er/sie/es wird", "wir werden", "ihr werdet", "sie werden"]
KONJ = {"a": "a-Konjugation", "e": "e-Konjugation", "i": "i-Konjugation",
        "g": "gemischte Konjugation", "k": "konsonantische Konjugation", "x": "unregelmäßig"}

# inf, deutsch, Konjugation, Wortstamm ohne Bindevokal, 1. Sg. Präsens, 1. Sg. Perfekt
VERBEN = [
 ("rogāre", "fragen", "a", "rog", "rogō", "rogāvī"),
 ("habitāre", "wohnen, bewohnen", "a", "habit", "habitō", "habitāvī"),
 ("vocāre", "rufen", "a", "voc", "vocō", "vocāvī"),
 ("pugnāre", "kämpfen", "a", "pugn", "pugnō", "pugnāvī"),
 ("adiuvāre", "unterstützen, helfen", "a", "adiuv", "adiuvō", "adiūvī"),
 ("exspectāre", "erwarten", "a", "exspect", "exspectō", "exspectāvī"),
 ("dubitāre", "zögern", "a", "dubit", "dubitō", "dubitāvī"),
 ("temptāre", "versuchen", "a", "tempt", "temptō", "temptāvī"),
 ("vidēre", "sehen", "e", "vid", "videō", "vīdī"),
 ("prōvidēre", "voraussehen, vorhersehen", "e", "prōvid", "prōvideō", "prōvīdī"),
 ("habēre", "haben", "e", "hab", "habeō", "habuī"),
 ("timēre", "fürchten", "e", "tim", "timeō", "timuī"),
 ("tenēre", "halten", "e", "ten", "teneō", "tenuī"),
 ("audīre", "hören", "i", "aud", "audiō", "audīvī"),
 ("pūnīre", "bestrafen", "i", "pūn", "pūniō", "pūnīvī"),
 ("venīre", "kommen", "i", "ven", "veniō", "vēnī"),
 ("capere", "fangen", "g", "cap", "capiō", "cēpī"),
 ("facere", "machen, tun", "g", "fac", "faciō", "fēcī"),
 ("fugere", "fliehen", "g", "fug", "fugiō", "fūgī"),
 ("quaerere", "suchen", "k", "quaer", "quaerō", "quaesīvī"),
 ("dēligere", "auswählen", "k", "dēlig", "dēligō", "dēlēgī"),
 ("īnstituere", "errichten, veranstalten, ausrichten", "k", "īnstitu", "īnstituō", "īnstituī"),
 ("cōgnōscere", "erfahren, erkennen", "k", "cōgnōsc", "cōgnōscō", "cōgnōvī"),
 ("cōnsistere", "haltmachen, sich aufstellen", "k", "cōnsist", "cōnsistō", "cōnstitī"),
 ("cōnsīdere", "sich hinsetzen, sich niederlassen", "k", "cōnsīd", "cōnsīdō", "cōnsēdī"),
 ("cēdere", "gehen, (zurück)weichen, nachgeben", "k", "cēd", "cēdō", "cessī"),
 ("relinquere", "verlassen", "k", "relinqu", "relinquō", "relīquī"),
 ("vincere", "siegen, besiegen", "k", "vinc", "vincō", "vīcī"),
 ("dīcere", "sagen", "k", "dīc", "dīcō", "dīxī"),
 ("currere", "laufen", "k", "curr", "currō", "cucurrī"),
 ("sinere", "erlauben, zulassen", "k", "sin", "sinō", "sīvī"),
]
LANG = {"a": "ā", "e": "ē", "i": "ī"}

# Unregelmäßige: Präsens, Imperfekt, Futur (Futur mit Markierung: Teil vor | ist der Stamm, [..] = Futurzeichen)
IRR = {
 "esse": dict(de="sein", lern="esse, sum, fuī",
   pr=["sum", "es", "est", "sumus", "estis", "sunt"],
   im=["eram", "erās", "erat", "erāmus", "erātis", "erant"],
   fu=["[er]ō", "[eri]s", "[eri]t", "[eri]mus", "[eri]tis", "[eru]nt"]),
 "posse": dict(de="können", lern="posse, possum, potuī",
   pr=["possum", "potes", "potest", "possumus", "potestis", "possunt"],
   im=["poteram", "poterās", "poterat", "poterāmus", "poterātis", "poterant"],
   fu=["pot[er]ō", "pot[eri]s", "pot[eri]t", "pot[eri]mus", "pot[eri]tis", "pot[eru]nt"]),
 "īre": dict(de="gehen", lern="īre, eō, iī", ghost=True,
   pr=["eō", "īs", "it", "īmus", "ītis", "eunt"],
   im=["ībam", "ībās", "ībat", "ībāmus", "ībātis", "ībant"],
   fu=["ī[b]ō", "ī[bi]s", "ī[bi]t", "ī[bi]mus", "ī[bi]tis", "ī[bu]nt"]),
 "adīre": dict(de="herangehen, sich nähern", lern="adīre, adeō, adiī", ghost=True,
   pr=["adeō", "adīs", "adit", "adīmus", "adītis", "adeunt"],
   im=["adībam", "adībās", "adībat", "adībāmus", "adībātis", "adībant"],
   fu=["adī[b]ō", "adī[bi]s", "adī[bi]t", "adī[bi]mus", "adī[bi]tis", "adī[bu]nt"]),
 "exīre": dict(de="hinausgehen, verlassen", lern="exīre, exeō, exiī", ghost=True,
   pr=["exeō", "exīs", "exit", "exīmus", "exītis", "exeunt"],
   im=["exībam", "exībās", "exībat", "exībāmus", "exībātis", "exībant"],
   fu=["exī[b]ō", "exī[bi]s", "exī[bi]t", "exī[bi]mus", "exī[bi]tis", "exī[bu]nt"]),
 "subīre": dict(de="ertragen, auf sich nehmen", lern="subīre, subeō, subiī", ghost=True,
   pr=["subeō", "subīs", "subit", "subīmus", "subītis", "subeunt"],
   im=["subībam", "subībās", "subībat", "subībāmus", "subībātis", "subībant"],
   fu=["subī[b]ō", "subī[bi]s", "subī[bi]t", "subī[bi]mus", "subī[bi]tis", "subī[bu]nt"]),
 "adesse": dict(de="da sein, helfen", lern="adesse, adsum, adfuī",
   pr=["adsum", "ades", "adest", "adsumus", "adestis", "adsunt"],
   im=["aderam", "aderās", "aderat", "aderāmus", "aderātis", "aderant"],
   fu=["ad[er]ō", "ad[eri]s", "ad[eri]t", "ad[eri]mus", "ad[eri]tis", "ad[eru]nt"]),
}

END_BO = ["ō", "s", "t", "mus", "tis", "nt"]
TZ_BO = ["b", "bi", "bi", "bi", "bi", "bu"]
END_KA = ["m", "s", "t", "mus", "tis", "nt"]
TZ_KA = ["a", "ē", "e", "ē", "ē", "e"]


def forms(inf):
    """Gibt dict mit pr, im, fu (reine Formen) und fum (Futur mit [Futurzeichen]) zurück."""
    if inf in IRR:
        d = IRR[inf]
        fum = d["fu"]
        return dict(pr=d["pr"], im=d["im"], fu=[f.replace("[", "").replace("]", "") for f in fum], fum=fum)
    v = next(x for x in VERBEN if x[0] == inf)
    _, _, t, b, _, _ = v
    if t in "ae":
        s = b + LANG[t]  # Präsensstamm rogā-, vidē-
        if t == "a":
            pr = [b + "ō", s + "s", b + "at", s + "mus", s + "tis", b + "ant"]
        else:
            pr = [b + "eō", s + "s", b + "et", s + "mus", s + "tis", b + "ent"]
        im = [s + e for e in ["bam", "bās", "bat", "bāmus", "bātis", "bant"]]
        fum = [s + "[" + z + "]" + e for z, e in zip(TZ_BO, END_BO)]
    else:
        if t == "i":
            pr = [b + "iō", b + "īs", b + "it", b + "īmus", b + "ītis", b + "iunt"]
        elif t == "g":
            pr = [b + "iō", b + "is", b + "it", b + "imus", b + "itis", b + "iunt"]
        else:
            pr = [b + "ō", b + "is", b + "it", b + "imus", b + "itis", b + "unt"]
        fs = b + ("i" if t in "ig" else "")  # audi-, capi-, quaer-
        im = [b + ("iē" if t in "ig" else "ē") + e for e in ["bam", "bās", "bat", "bāmus", "bātis", "bant"]]
        fum = [fs + "[" + z + "]" + e for z, e in zip(TZ_KA, END_KA)]
    return dict(pr=pr, im=im, fu=[f.replace("[", "").replace("]", "") for f in fum], fum=fum)


def html_mark(f):
    """[bi] -> <b class=tz>bi</b>"""
    return f.replace("[", '<b class="tz">').replace("]", "</b>")


def info(inf):
    if inf in IRR:
        d = IRR[inf]
        return dict(inf=inf, de=d["de"], t="x", lern=d["lern"], ghost=bool(d.get("ghost")))
    v = next(x for x in VERBEN if x[0] == inf)
    return dict(inf=v[0], de=v[1], t=v[2], lern=f"{v[0]}, {v[4]}, {v[5]}", ghost=v[2] in "ae")


def stamm(inf):
    v = next((x for x in VERBEN if x[0] == inf), None)
    if not v:
        return ""
    t, b = v[2], v[3]
    return {"a": b + "ā-", "e": b + "ē-", "i": b + "i-", "g": b + "i-", "k": b + "-"}[t]


ALLE = [v[0] for v in VERBEN] + list(IRR)


def _check():
    F = forms
    # Begleitbuch S. 59 (Tabelle)
    assert F("rogāre")["fu"] == ["rogābō", "rogābis", "rogābit", "rogābimus", "rogābitis", "rogābunt"]
    assert F("vidēre")["fu"] == ["vidēbō", "vidēbis", "vidēbit", "vidēbimus", "vidēbitis", "vidēbunt"]
    assert F("audīre")["fu"] == ["audiam", "audiēs", "audiet", "audiēmus", "audiētis", "audient"]
    assert F("capere")["fu"] == ["capiam", "capiēs", "capiet", "capiēmus", "capiētis", "capient"]
    assert F("quaerere")["fu"] == ["quaeram", "quaerēs", "quaeret", "quaerēmus", "quaerētis", "quaerent"]
    # Lektionstext Z. 11–16 (Odas Arbeitsblatt)
    assert F("vidēre")["fu"][0] == "vidēbō" and F("adiuvāre")["fu"][2] == "adiuvābit"
    assert F("habēre")["fu"][3] == "habēbimus" and F("facere")["fu"][3] == "faciēmus"
    assert F("dēligere")["fu"][0] == "dēligam" and F("īnstituere")["fu"][3] == "īnstituēmus"
    assert F("esse")["fu"][5] == "erunt"
    # Begleitbuch S. 46 Beispiele: habēbimus, vincētis
    assert F("vincere")["fu"][4] == "vincētis"
    # Präsens / Imperfekt
    assert F("vidēre")["pr"] == ["videō", "vidēs", "videt", "vidēmus", "vidētis", "vident"]
    assert F("audīre")["pr"] == ["audiō", "audīs", "audit", "audīmus", "audītis", "audiunt"]
    assert F("capere")["pr"] == ["capiō", "capis", "capit", "capimus", "capitis", "capiunt"]
    assert F("quaerere")["im"] == ["quaerēbam", "quaerēbās", "quaerēbat", "quaerēbāmus", "quaerēbātis", "quaerēbant"]
    assert F("audīre")["im"][0] == "audiēbam" and F("capere")["im"][5] == "capiēbant"
    assert F("rogāre")["im"][2] == "rogābat" and F("vidēre")["im"][0] == "vidēbam"
    assert F("pūnīre")["fu"][2] == "pūniet" and F("venīre")["fu"][4] == "veniētis"
    assert F("posse")["fu"] == ["poterō", "poteris", "poterit", "poterimus", "poteritis", "poterunt"]
    assert F("exīre")["fu"][2] == "exībit" and F("subīre")["fu"][5] == "subībunt" and F("cōgnōscere")["fu"][0] == "cōgnōscam"
    assert F("prōvidēre")["fu"][1] == "prōvidēbis" and F("habitāre")["fu"][5] == "habitābunt" and F("cēdere")["pr"][2] == "cēdit"
    assert F("īre")["fu"] == ["ībō", "ībis", "ībit", "ībimus", "ībitis", "ībunt"]
    # Keine Form darf in zwei Tempora gleich sein (sonst wäre "bestimme das Tempus" nicht eindeutig)
    for inf in ALLE:
        f = F(inf)
        for p in range(6):
            assert len({f["pr"][p], f["im"][p], f["fu"][p]}) == 3, (inf, p)
    print("Formen ok:", len(ALLE), "Verben")


if __name__ == "__main__":
    _check()
