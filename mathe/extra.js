/* Mathe-Extras: Prozentrechnung. Bewusst ohne neue JS-Syntax (altes iOS). */
(function(){
var M={"conv": [["50 %", "<span class=\"fr\"><i>1</i><i>2</i></span>", "0,5", "50 % = die Hälfte"], ["25 %", "<span class=\"fr\"><i>1</i><i>4</i></span>", "0,25", "25 % = ein Viertel"], ["75 %", "<span class=\"fr\"><i>3</i><i>4</i></span>", "0,75", "75 % = drei Viertel"], ["20 %", "<span class=\"fr\"><i>1</i><i>5</i></span>", "0,2", "20 % = ein Fünftel"], ["40 %", "<span class=\"fr\"><i>2</i><i>5</i></span>", "0,4", "40 % = 40 von 100 = 4 von 10 = 2 von 5"], ["60 %", "<span class=\"fr\"><i>3</i><i>5</i></span>", "0,6", ""], ["10 %", "<span class=\"fr\"><i>1</i><i>10</i></span>", "0,1", "10 % = ein Zehntel"], ["1 %", "<span class=\"fr\"><i>1</i><i>100</i></span>", "0,01", "1 % = ein Hundertstel"], ["12,5 %", "<span class=\"fr\"><i>1</i><i>8</i></span>", "0,125", "12,5 % = ein Achtel = die Hälfte von 25 %"], ["33<span class=\"fr\"><i>1</i><i>3</i></span> %", "<span class=\"fr\"><i>1</i><i>3</i></span>", "0,<span class=\"ov\">3</span>", "Ein Drittel: 0,333… (die 3 wiederholt sich)"], ["66<span class=\"fr\"><i>2</i><i>3</i></span> %", "<span class=\"fr\"><i>2</i><i>3</i></span>", "0,<span class=\"ov\">6</span>", "Zwei Drittel: 0,666… (die 6 wiederholt sich)"], ["5 %", "<span class=\"fr\"><i>1</i><i>20</i></span>", "0,05", "5 % = die Hälfte von 10 %"], ["2 %", "<span class=\"fr\"><i>1</i><i>50</i></span>", "0,02", ""], ["30 %", "<span class=\"fr\"><i>3</i><i>10</i></span>", "0,3", ""]], "scen": [{"gw": 25, "p": 40, "pw": 10, "unit": "", "gwt": "25 Kinder", "pwt": "10 Jungen", "q_pw": "In einer Klasse sind 25 Kinder. 40 % davon sind Jungen. Wie viele Jungen sind es?", "q_ps": "In einer Klasse sind 25 Kinder. 10 davon sind Jungen. Wie viel Prozent der Kinder sind Jungen?", "q_gw": "In einer Klasse sind 10 Jungen. Das sind 40 % aller Kinder. Wie viele Kinder hat die Klasse?", "a_pw": "Es sind 10 Jungen.", "a_ps": "40 % der Kinder sind Jungen.", "a_gw": "Die Klasse hat 25 Kinder.", "pst": "40 %"}, {"gw": 80, "p": 25, "pw": 20, "unit": "€", "gwt": "80 €", "pwt": "20 €", "q_pw": "Eine Jacke kostet 80 €. Es gibt 25 % Rabatt. Wie viel Euro spart man?", "q_ps": "Eine Jacke kostet 80 €. Mit Rabatt spart man 20 €. Wie viel Prozent Rabatt sind das?", "q_gw": "Bei 25 % Rabatt spart man bei einer Jacke 20 €. Wie viel hat die Jacke vorher gekostet?", "a_pw": "Man spart 20 €.", "a_ps": "Das sind 25 % Rabatt.", "a_gw": "Die Jacke hat vorher 80 € gekostet.", "pst": "25 %"}, {"gw": 600, "p": 15, "pw": 90, "unit": "", "gwt": "600 Kinder", "pwt": "90 Kinder", "q_pw": "Eine Schule hat 600 Schülerinnen und Schüler. 15 % kommen mit dem Fahrrad. Wie viele sind das?", "q_ps": "Von 600 Schülerinnen und Schülern kommen 90 mit dem Fahrrad. Wie viel Prozent sind das?", "q_gw": "90 Schülerinnen und Schüler kommen mit dem Fahrrad. Das sind 15 % aller Kinder der Schule. Wie viele Kinder hat die Schule?", "a_pw": "90 Kinder kommen mit dem Fahrrad.", "a_ps": "15 % kommen mit dem Fahrrad.", "a_gw": "Die Schule hat 600 Kinder.", "pst": "15 %"}, {"gw": 30, "p": 20, "pw": 6, "unit": "€", "gwt": "30 €", "pwt": "6 €", "q_pw": "Mia bekommt 30 € Taschengeld im Monat. Sie spart 20 % davon. Wie viel Euro spart sie?", "q_ps": "Mia bekommt 30 € Taschengeld im Monat. Sie spart 6 €. Wie viel Prozent spart sie?", "q_gw": "Mia spart 6 € im Monat. Das sind 20 % ihres Taschengelds. Wie viel Taschengeld bekommt sie?", "a_pw": "Mia spart 6 €.", "a_ps": "Mia spart 20 %.", "a_gw": "Mia bekommt 30 € Taschengeld.", "pst": "20 %"}, {"gw": 12, "p": 75, "pw": 9, "unit": "km", "gwt": "12 km", "pwt": "9 km", "q_pw": "Eine Wanderung ist 12 km lang. Die Gruppe hat schon 75 % geschafft. Wie viele Kilometer sind das?", "q_ps": "Eine Wanderung ist 12 km lang. Die Gruppe ist schon 9 km gelaufen. Wie viel Prozent hat sie geschafft?", "q_gw": "Eine Gruppe ist schon 9 km gewandert. Das sind 75 % der ganzen Strecke. Wie lang ist die Wanderung?", "a_pw": "Die Gruppe ist schon 9 km gelaufen.", "a_ps": "Sie hat 75 % geschafft.", "a_gw": "Die Wanderung ist 12 km lang.", "pst": "75 %"}, {"gw": 400, "p": 30, "pw": 120, "unit": "MB", "gwt": "400 MB", "pwt": "120 MB", "q_pw": "Eine Datei ist 400 MB groß. 30 % sind schon heruntergeladen. Wie viel MB sind das?", "q_ps": "Von einer 400 MB großen Datei sind 120 MB heruntergeladen. Wie viel Prozent sind das?", "q_gw": "120 MB sind schon heruntergeladen. Die Anzeige sagt: 30 %. Wie groß ist die ganze Datei?", "a_pw": "120 MB sind heruntergeladen.", "a_ps": "30 % sind heruntergeladen.", "a_gw": "Die Datei ist 400 MB groß.", "pst": "30 %"}, {"gw": 5, "p": 20, "pw": 1, "unit": "ℓ", "gwt": "5 ℓ", "pwt": "1 ℓ", "q_pw": "Es gibt 5 ℓ Bowle. 20 % davon sind Orangensaft. Wie viel Liter Orangensaft sind das?", "q_ps": "In 5 ℓ Bowle ist 1 ℓ Orangensaft. Wie viel Prozent der Bowle sind Orangensaft?", "q_gw": "In einer Bowle ist 1 ℓ Orangensaft. Das sind 20 % der ganzen Bowle. Wie viel Liter Bowle sind es?", "a_pw": "Es ist 1 ℓ Orangensaft.", "a_ps": "20 % der Bowle sind Orangensaft.", "a_gw": "Es sind 5 ℓ Bowle.", "pst": "20 %"}, {"gw": 40, "p": 85, "pw": 34, "unit": "", "gwt": "40 Punkte", "pwt": "34 Punkte", "q_pw": "In einem Test gibt es 40 Punkte. Lea hat 85 % geschafft. Wie viele Punkte hat sie?", "q_ps": "In einem Test gibt es 40 Punkte. Lea hat 34 Punkte. Wie viel Prozent sind das?", "q_gw": "Lea hat 34 Punkte. Das sind 85 % der Punkte im Test. Wie viele Punkte gibt es insgesamt?", "a_pw": "Lea hat 34 Punkte.", "a_ps": "Lea hat 85 % geschafft.", "a_gw": "Es gibt 40 Punkte.", "pst": "85 %"}, {"gw": 300, "p": 12, "pw": 36, "unit": "", "gwt": "300 Stimmen", "pwt": "36 Stimmen", "q_pw": "Bei der Wahl zum Schülersprecher werden 300 Stimmen abgegeben. Ben bekommt 12 %. Wie viele Stimmen sind das?", "q_ps": "Bei der Wahl zum Schülersprecher werden 300 Stimmen abgegeben. Ben bekommt 36 Stimmen. Wie viel Prozent sind das?", "q_gw": "Ben bekommt 36 Stimmen. Das sind 12 % aller Stimmen. Wie viele Stimmen wurden abgegeben?", "a_pw": "Ben bekommt 36 Stimmen.", "a_ps": "Ben bekommt 12 %.", "a_gw": "Es wurden 300 Stimmen abgegeben.", "pst": "12 %"}, {"gw": 800, "p": 5, "pw": 40, "unit": "g", "gwt": "800 g", "pwt": "40 g", "q_pw": "Ein Kuchenteig wiegt 800 g. 5 % davon sind Zucker. Wie viel Gramm Zucker sind das?", "q_ps": "In 800 g Kuchenteig sind 40 g Zucker. Wie viel Prozent sind das?", "q_gw": "In einem Kuchenteig sind 40 g Zucker. Das sind 5 % des Teigs. Wie schwer ist der Teig?", "a_pw": "Es sind 40 g Zucker.", "a_ps": "5 % des Teigs sind Zucker.", "a_gw": "Der Teig wiegt 800 g.", "pst": "5 %"}, {"gw": 20, "p": 35, "pw": 7, "unit": "", "gwt": "20 Spiele", "pwt": "7 Spiele", "q_pw": "Ein Verein hat 20 Spiele gespielt und 35 % davon gewonnen. Wie viele Spiele sind das?", "q_ps": "Ein Verein hat 20 Spiele gespielt und 7 davon gewonnen. Wie viel Prozent sind das?", "q_gw": "Ein Verein hat 7 Spiele gewonnen. Das sind 35 % aller Spiele. Wie viele Spiele hat er gespielt?", "a_pw": "Der Verein hat 7 Spiele gewonnen.", "a_ps": "Er hat 35 % gewonnen.", "a_gw": "Er hat 20 Spiele gespielt.", "pst": "35 %"}, {"gw": 50, "p": 60, "pw": 30, "unit": "ℓ", "gwt": "50 ℓ", "pwt": "30 ℓ", "q_pw": "Ein Tank fasst 50 ℓ. Er ist zu 60 % gefüllt. Wie viel Liter sind drin?", "q_ps": "Ein Tank fasst 50 ℓ. Es sind 30 ℓ drin. Zu wie viel Prozent ist er gefüllt?", "q_gw": "In einem Tank sind 30 ℓ. Er ist damit zu 60 % gefüllt. Wie viel Liter passen in den Tank?", "a_pw": "Es sind 30 ℓ drin.", "a_ps": "Der Tank ist zu 60 % gefüllt.", "a_gw": "In den Tank passen 50 ℓ.", "pst": "60 %"}], "pure": {"pw": [{"gw": 360.0, "p": 90.0, "pw": 324.0, "unit": "kg", "q": "Berechne <b>90 %</b> von <b>360 kg</b>."}, {"gw": 800.0, "p": 10.0, "pw": 80.0, "unit": "ℓ", "q": "Berechne <b>10 %</b> von <b>800 ℓ</b>."}, {"gw": 150.0, "p": 80.0, "pw": 120.0, "unit": "km", "q": "Berechne <b>80 %</b> von <b>150 km</b>."}, {"gw": 1200.0, "p": 4.0, "pw": 48.0, "unit": "ℓ", "q": "Berechne <b>4 %</b> von <b>1200 ℓ</b>."}, {"gw": 50.0, "p": 15.0, "pw": 7.5, "unit": "ℓ", "q": "Berechne <b>15 %</b> von <b>50 ℓ</b>."}, {"gw": 450.0, "p": 80.0, "pw": 360.0, "unit": "g", "q": "Berechne <b>80 %</b> von <b>450 g</b>."}, {"gw": 800.0, "p": 2.0, "pw": 16.0, "unit": "km", "q": "Berechne <b>2 %</b> von <b>800 km</b>."}, {"gw": 400.0, "p": 4.0, "pw": 16.0, "unit": "m", "q": "Berechne <b>4 %</b> von <b>400 m</b>."}, {"gw": 450.0, "p": 10.0, "pw": 45.0, "unit": "m", "q": "Berechne <b>10 %</b> von <b>450 m</b>."}, {"gw": 600.0, "p": 80.0, "pw": 480.0, "unit": "€", "q": "Berechne <b>80 %</b> von <b>600 €</b>."}, {"gw": 160.0, "p": 2.0, "pw": 3.2, "unit": "ℓ", "q": "Berechne <b>2 %</b> von <b>160 ℓ</b>."}, {"gw": 400.0, "p": 60.0, "pw": 240.0, "unit": "m", "q": "Berechne <b>60 %</b> von <b>400 m</b>."}, {"gw": 360.0, "p": 30.0, "pw": 108.0, "unit": "g", "q": "Berechne <b>30 %</b> von <b>360 g</b>."}, {"gw": 200.0, "p": 40.0, "pw": 80.0, "unit": "ℓ", "q": "Berechne <b>40 %</b> von <b>200 ℓ</b>."}, {"gw": 1200.0, "p": 60.0, "pw": 720.0, "unit": "kg", "q": "Berechne <b>60 %</b> von <b>1200 kg</b>."}, {"gw": 20.0, "p": 1.0, "pw": 0.2, "unit": "€", "q": "Berechne <b>1 %</b> von <b>20 €</b>."}, {"gw": 600.0, "p": 10.0, "pw": 60.0, "unit": "€", "q": "Berechne <b>10 %</b> von <b>600 €</b>."}, {"gw": 600.0, "p": 75.0, "pw": 450.0, "unit": "€", "q": "Berechne <b>75 %</b> von <b>600 €</b>."}, {"gw": 1200.0, "p": 30.0, "pw": 360.0, "unit": "€", "q": "Berechne <b>30 %</b> von <b>1200 €</b>."}, {"gw": 200.0, "p": 10.0, "pw": 20.0, "unit": "m", "q": "Berechne <b>10 %</b> von <b>200 m</b>."}, {"gw": 360.0, "p": 15.0, "pw": 54.0, "unit": "ℓ", "q": "Berechne <b>15 %</b> von <b>360 ℓ</b>."}, {"gw": 160.0, "p": 40.0, "pw": 64.0, "unit": "ℓ", "q": "Berechne <b>40 %</b> von <b>160 ℓ</b>."}, {"gw": 80.0, "p": 20.0, "pw": 16.0, "unit": "km", "q": "Berechne <b>20 %</b> von <b>80 km</b>."}, {"gw": 300.0, "p": 50.0, "pw": 150.0, "unit": "ℓ", "q": "Berechne <b>50 %</b> von <b>300 ℓ</b>."}, {"gw": 240.0, "p": 2.0, "pw": 4.8, "unit": "km", "q": "Berechne <b>2 %</b> von <b>240 km</b>."}], "ps": [{"gw": 360.0, "p": 12.5, "pw": 45.0, "unit": "ℓ", "q": "Wie viel Prozent sind <b>45 ℓ</b> von <b>360 ℓ</b>?"}, {"gw": 250.0, "p": 90.0, "pw": 225.0, "unit": "ℓ", "q": "Wie viel Prozent sind <b>225 ℓ</b> von <b>250 ℓ</b>?"}, {"gw": 600.0, "p": 50.0, "pw": 300.0, "unit": "kg", "q": "Wie viel Prozent sind <b>300 kg</b> von <b>600 kg</b>?"}, {"gw": 60.0, "p": 60.0, "pw": 36.0, "unit": "kg", "q": "Wie viel Prozent sind <b>36 kg</b> von <b>60 kg</b>?"}, {"gw": 250.0, "p": 2.0, "pw": 5.0, "unit": "ℓ", "q": "Wie viel Prozent sind <b>5 ℓ</b> von <b>250 ℓ</b>?"}, {"gw": 400.0, "p": 2.0, "pw": 8.0, "unit": "km", "q": "Wie viel Prozent sind <b>8 km</b> von <b>400 km</b>?"}, {"gw": 400.0, "p": 12.5, "pw": 50.0, "unit": "m", "q": "Wie viel Prozent sind <b>50 m</b> von <b>400 m</b>?"}, {"gw": 240.0, "p": 15.0, "pw": 36.0, "unit": "ℓ", "q": "Wie viel Prozent sind <b>36 ℓ</b> von <b>240 ℓ</b>?"}, {"gw": 400.0, "p": 1.0, "pw": 4.0, "unit": "km", "q": "Wie viel Prozent sind <b>4 km</b> von <b>400 km</b>?"}, {"gw": 160.0, "p": 15.0, "pw": 24.0, "unit": "g", "q": "Wie viel Prozent sind <b>24 g</b> von <b>160 g</b>?"}, {"gw": 40.0, "p": 40.0, "pw": 16.0, "unit": "m", "q": "Wie viel Prozent sind <b>16 m</b> von <b>40 m</b>?"}, {"gw": 1200.0, "p": 10.0, "pw": 120.0, "unit": "km", "q": "Wie viel Prozent sind <b>120 km</b> von <b>1200 km</b>?"}, {"gw": 800.0, "p": 90.0, "pw": 720.0, "unit": "m", "q": "Wie viel Prozent sind <b>720 m</b> von <b>800 m</b>?"}, {"gw": 360.0, "p": 80.0, "pw": 288.0, "unit": "g", "q": "Wie viel Prozent sind <b>288 g</b> von <b>360 g</b>?"}, {"gw": 80.0, "p": 40.0, "pw": 32.0, "unit": "m", "q": "Wie viel Prozent sind <b>32 m</b> von <b>80 m</b>?"}, {"gw": 800.0, "p": 60.0, "pw": 480.0, "unit": "kg", "q": "Wie viel Prozent sind <b>480 kg</b> von <b>800 kg</b>?"}, {"gw": 200.0, "p": 75.0, "pw": 150.0, "unit": "m", "q": "Wie viel Prozent sind <b>150 m</b> von <b>200 m</b>?"}, {"gw": 500.0, "p": 20.0, "pw": 100.0, "unit": "kg", "q": "Wie viel Prozent sind <b>100 kg</b> von <b>500 kg</b>?"}, {"gw": 250.0, "p": 60.0, "pw": 150.0, "unit": "ℓ", "q": "Wie viel Prozent sind <b>150 ℓ</b> von <b>250 ℓ</b>?"}, {"gw": 500.0, "p": 40.0, "pw": 200.0, "unit": "m", "q": "Wie viel Prozent sind <b>200 m</b> von <b>500 m</b>?"}, {"gw": 200.0, "p": 12.5, "pw": 25.0, "unit": "ℓ", "q": "Wie viel Prozent sind <b>25 ℓ</b> von <b>200 ℓ</b>?"}, {"gw": 60.0, "p": 20.0, "pw": 12.0, "unit": "km", "q": "Wie viel Prozent sind <b>12 km</b> von <b>60 km</b>?"}, {"gw": 450.0, "p": 5.0, "pw": 22.5, "unit": "kg", "q": "Wie viel Prozent sind <b>22,5 kg</b> von <b>450 kg</b>?"}, {"gw": 400.0, "p": 40.0, "pw": 160.0, "unit": "g", "q": "Wie viel Prozent sind <b>160 g</b> von <b>400 g</b>?"}, {"gw": 60.0, "p": 4.0, "pw": 2.4, "unit": "km", "q": "Wie viel Prozent sind <b>2,4 km</b> von <b>60 km</b>?"}], "gw": [{"gw": 1200.0, "p": 75.0, "pw": 900.0, "unit": "kg", "q": "<b>900 kg</b> sind <b>75 %</b>. Wie groß ist der Grundwert?"}, {"gw": 60.0, "p": 15.0, "pw": 9.0, "unit": "ℓ", "q": "<b>9 ℓ</b> sind <b>15 %</b>. Wie groß ist der Grundwert?"}, {"gw": 800.0, "p": 15.0, "pw": 120.0, "unit": "g", "q": "<b>120 g</b> sind <b>15 %</b>. Wie groß ist der Grundwert?"}, {"gw": 120.0, "p": 25.0, "pw": 30.0, "unit": "€", "q": "<b>30 €</b> sind <b>25 %</b>. Wie groß ist der Grundwert?"}, {"gw": 600.0, "p": 25.0, "pw": 150.0, "unit": "m", "q": "<b>150 m</b> sind <b>25 %</b>. Wie groß ist der Grundwert?"}, {"gw": 60.0, "p": 2.0, "pw": 1.2, "unit": "km", "q": "<b>1,2 km</b> sind <b>2 %</b>. Wie groß ist der Grundwert?"}, {"gw": 20.0, "p": 2.0, "pw": 0.4, "unit": "m", "q": "<b>0,4 m</b> sind <b>2 %</b>. Wie groß ist der Grundwert?"}, {"gw": 240.0, "p": 90.0, "pw": 216.0, "unit": "ℓ", "q": "<b>216 ℓ</b> sind <b>90 %</b>. Wie groß ist der Grundwert?"}, {"gw": 800.0, "p": 20.0, "pw": 160.0, "unit": "km", "q": "<b>160 km</b> sind <b>20 %</b>. Wie groß ist der Grundwert?"}, {"gw": 800.0, "p": 5.0, "pw": 40.0, "unit": "g", "q": "<b>40 g</b> sind <b>5 %</b>. Wie groß ist der Grundwert?"}, {"gw": 50.0, "p": 2.0, "pw": 1.0, "unit": "g", "q": "<b>1 g</b> sind <b>2 %</b>. Wie groß ist der Grundwert?"}, {"gw": 60.0, "p": 5.0, "pw": 3.0, "unit": "kg", "q": "<b>3 kg</b> sind <b>5 %</b>. Wie groß ist der Grundwert?"}, {"gw": 240.0, "p": 10.0, "pw": 24.0, "unit": "g", "q": "<b>24 g</b> sind <b>10 %</b>. Wie groß ist der Grundwert?"}, {"gw": 50.0, "p": 25.0, "pw": 12.5, "unit": "ℓ", "q": "<b>12,5 ℓ</b> sind <b>25 %</b>. Wie groß ist der Grundwert?"}, {"gw": 80.0, "p": 80.0, "pw": 64.0, "unit": "ℓ", "q": "<b>64 ℓ</b> sind <b>80 %</b>. Wie groß ist der Grundwert?"}, {"gw": 800.0, "p": 75.0, "pw": 600.0, "unit": "km", "q": "<b>600 km</b> sind <b>75 %</b>. Wie groß ist der Grundwert?"}, {"gw": 450.0, "p": 4.0, "pw": 18.0, "unit": "ℓ", "q": "<b>18 ℓ</b> sind <b>4 %</b>. Wie groß ist der Grundwert?"}, {"gw": 1200.0, "p": 1.0, "pw": 12.0, "unit": "g", "q": "<b>12 g</b> sind <b>1 %</b>. Wie groß ist der Grundwert?"}, {"gw": 200.0, "p": 50.0, "pw": 100.0, "unit": "€", "q": "<b>100 €</b> sind <b>50 %</b>. Wie groß ist der Grundwert?"}, {"gw": 1200.0, "p": 2.0, "pw": 24.0, "unit": "kg", "q": "<b>24 kg</b> sind <b>2 %</b>. Wie groß ist der Grundwert?"}, {"gw": 80.0, "p": 12.5, "pw": 10.0, "unit": "ℓ", "q": "<b>10 ℓ</b> sind <b>12,5 %</b>. Wie groß ist der Grundwert?"}, {"gw": 20.0, "p": 50.0, "pw": 10.0, "unit": "kg", "q": "<b>10 kg</b> sind <b>50 %</b>. Wie groß ist der Grundwert?"}, {"gw": 250.0, "p": 25.0, "pw": 62.5, "unit": "ℓ", "q": "<b>62,5 ℓ</b> sind <b>25 %</b>. Wie groß ist der Grundwert?"}, {"gw": 500.0, "p": 60.0, "pw": 300.0, "unit": "km", "q": "<b>300 km</b> sind <b>60 %</b>. Wie groß ist der Grundwert?"}, {"gw": 250.0, "p": 30.0, "pw": 75.0, "unit": "g", "q": "<b>75 g</b> sind <b>30 %</b>. Wie groß ist der Grundwert?"}]}, "ds": [{"q": "In einer Klasse sind 25 Kinder. 40 % davon sind Jungen. Wie viele Jungen sind es? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["100 %", "25 Kinder"], ["1 %", "0,25"], ["40 %", "10 Jungen"]], "ops": [[": 100", ": 100"], ["· 40", "· 40"]], "v1": 0.25, "v2": 10.0, "a": "Es sind 10 Jungen."}, {"q": "In einer Klasse sind 10 Jungen. Das sind 40 % aller Kinder. Wie viele Kinder hat die Klasse? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["40 %", "10 Jungen"], ["1 %", "0,25"], ["100 %", "25 Kinder"]], "ops": [[": 40", ": 40"], ["· 100", "· 100"]], "v1": 0.25, "v2": 25.0, "a": "Die Klasse hat 25 Kinder."}, {"q": "Eine Jacke kostet 80 €. Es gibt 25 % Rabatt. Wie viel Euro spart man? <b>Rechne mit dem Dreisatz.</b>", "unit": "€", "rows": [["100 %", "80 €"], ["1 %", "0,8 €"], ["25 %", "20 €"]], "ops": [[": 100", ": 100"], ["· 25", "· 25"]], "v1": 0.8, "v2": 20.0, "a": "Man spart 20 €."}, {"q": "Bei 25 % Rabatt spart man bei einer Jacke 20 €. Wie viel hat die Jacke vorher gekostet? <b>Rechne mit dem Dreisatz.</b>", "unit": "€", "rows": [["25 %", "20 €"], ["1 %", "0,8 €"], ["100 %", "80 €"]], "ops": [[": 25", ": 25"], ["· 100", "· 100"]], "v1": 0.8, "v2": 80.0, "a": "Die Jacke hat vorher 80 € gekostet."}, {"q": "Eine Schule hat 600 Schülerinnen und Schüler. 15 % kommen mit dem Fahrrad. Wie viele sind das? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["100 %", "600 Kinder"], ["1 %", "6"], ["15 %", "90 Kinder"]], "ops": [[": 100", ": 100"], ["· 15", "· 15"]], "v1": 6.0, "v2": 90.0, "a": "90 Kinder kommen mit dem Fahrrad."}, {"q": "90 Schülerinnen und Schüler kommen mit dem Fahrrad. Das sind 15 % aller Kinder der Schule. Wie viele Kinder hat die Schule? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["15 %", "90 Kinder"], ["1 %", "6"], ["100 %", "600 Kinder"]], "ops": [[": 15", ": 15"], ["· 100", "· 100"]], "v1": 6.0, "v2": 600.0, "a": "Die Schule hat 600 Kinder."}, {"q": "Mia bekommt 30 € Taschengeld im Monat. Sie spart 20 % davon. Wie viel Euro spart sie? <b>Rechne mit dem Dreisatz.</b>", "unit": "€", "rows": [["100 %", "30 €"], ["1 %", "0,3 €"], ["20 %", "6 €"]], "ops": [[": 100", ": 100"], ["· 20", "· 20"]], "v1": 0.3, "v2": 6.0, "a": "Mia spart 6 €."}, {"q": "Mia spart 6 € im Monat. Das sind 20 % ihres Taschengelds. Wie viel Taschengeld bekommt sie? <b>Rechne mit dem Dreisatz.</b>", "unit": "€", "rows": [["20 %", "6 €"], ["1 %", "0,3 €"], ["100 %", "30 €"]], "ops": [[": 20", ": 20"], ["· 100", "· 100"]], "v1": 0.3, "v2": 30.0, "a": "Mia bekommt 30 € Taschengeld."}, {"q": "Eine Wanderung ist 12 km lang. Die Gruppe hat schon 75 % geschafft. Wie viele Kilometer sind das? <b>Rechne mit dem Dreisatz.</b>", "unit": "km", "rows": [["100 %", "12 km"], ["1 %", "0,12 km"], ["75 %", "9 km"]], "ops": [[": 100", ": 100"], ["· 75", "· 75"]], "v1": 0.12, "v2": 9.0, "a": "Die Gruppe ist schon 9 km gelaufen."}, {"q": "Eine Gruppe ist schon 9 km gewandert. Das sind 75 % der ganzen Strecke. Wie lang ist die Wanderung? <b>Rechne mit dem Dreisatz.</b>", "unit": "km", "rows": [["75 %", "9 km"], ["1 %", "0,12 km"], ["100 %", "12 km"]], "ops": [[": 75", ": 75"], ["· 100", "· 100"]], "v1": 0.12, "v2": 12.0, "a": "Die Wanderung ist 12 km lang."}, {"q": "Eine Datei ist 400 MB groß. 30 % sind schon heruntergeladen. Wie viel MB sind das? <b>Rechne mit dem Dreisatz.</b>", "unit": "MB", "rows": [["100 %", "400 MB"], ["1 %", "4 MB"], ["30 %", "120 MB"]], "ops": [[": 100", ": 100"], ["· 30", "· 30"]], "v1": 4.0, "v2": 120.0, "a": "120 MB sind heruntergeladen."}, {"q": "120 MB sind schon heruntergeladen. Die Anzeige sagt: 30 %. Wie groß ist die ganze Datei? <b>Rechne mit dem Dreisatz.</b>", "unit": "MB", "rows": [["30 %", "120 MB"], ["1 %", "4 MB"], ["100 %", "400 MB"]], "ops": [[": 30", ": 30"], ["· 100", "· 100"]], "v1": 4.0, "v2": 400.0, "a": "Die Datei ist 400 MB groß."}, {"q": "Es gibt 5 ℓ Bowle. 20 % davon sind Orangensaft. Wie viel Liter Orangensaft sind das? <b>Rechne mit dem Dreisatz.</b>", "unit": "ℓ", "rows": [["100 %", "5 ℓ"], ["1 %", "0,05 ℓ"], ["20 %", "1 ℓ"]], "ops": [[": 100", ": 100"], ["· 20", "· 20"]], "v1": 0.05, "v2": 1.0, "a": "Es ist 1 ℓ Orangensaft."}, {"q": "In einer Bowle ist 1 ℓ Orangensaft. Das sind 20 % der ganzen Bowle. Wie viel Liter Bowle sind es? <b>Rechne mit dem Dreisatz.</b>", "unit": "ℓ", "rows": [["20 %", "1 ℓ"], ["1 %", "0,05 ℓ"], ["100 %", "5 ℓ"]], "ops": [[": 20", ": 20"], ["· 100", "· 100"]], "v1": 0.05, "v2": 5.0, "a": "Es sind 5 ℓ Bowle."}, {"q": "In einem Test gibt es 40 Punkte. Lea hat 85 % geschafft. Wie viele Punkte hat sie? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["100 %", "40 Punkte"], ["1 %", "0,4"], ["85 %", "34 Punkte"]], "ops": [[": 100", ": 100"], ["· 85", "· 85"]], "v1": 0.4, "v2": 34.0, "a": "Lea hat 34 Punkte."}, {"q": "Lea hat 34 Punkte. Das sind 85 % der Punkte im Test. Wie viele Punkte gibt es insgesamt? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["85 %", "34 Punkte"], ["1 %", "0,4"], ["100 %", "40 Punkte"]], "ops": [[": 85", ": 85"], ["· 100", "· 100"]], "v1": 0.4, "v2": 40.0, "a": "Es gibt 40 Punkte."}, {"q": "Bei der Wahl zum Schülersprecher werden 300 Stimmen abgegeben. Ben bekommt 12 %. Wie viele Stimmen sind das? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["100 %", "300 Stimmen"], ["1 %", "3"], ["12 %", "36 Stimmen"]], "ops": [[": 100", ": 100"], ["· 12", "· 12"]], "v1": 3.0, "v2": 36.0, "a": "Ben bekommt 36 Stimmen."}, {"q": "Ben bekommt 36 Stimmen. Das sind 12 % aller Stimmen. Wie viele Stimmen wurden abgegeben? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["12 %", "36 Stimmen"], ["1 %", "3"], ["100 %", "300 Stimmen"]], "ops": [[": 12", ": 12"], ["· 100", "· 100"]], "v1": 3.0, "v2": 300.0, "a": "Es wurden 300 Stimmen abgegeben."}, {"q": "Ein Kuchenteig wiegt 800 g. 5 % davon sind Zucker. Wie viel Gramm Zucker sind das? <b>Rechne mit dem Dreisatz.</b>", "unit": "g", "rows": [["100 %", "800 g"], ["1 %", "8 g"], ["5 %", "40 g"]], "ops": [[": 100", ": 100"], ["· 5", "· 5"]], "v1": 8.0, "v2": 40.0, "a": "Es sind 40 g Zucker."}, {"q": "In einem Kuchenteig sind 40 g Zucker. Das sind 5 % des Teigs. Wie schwer ist der Teig? <b>Rechne mit dem Dreisatz.</b>", "unit": "g", "rows": [["5 %", "40 g"], ["1 %", "8 g"], ["100 %", "800 g"]], "ops": [[": 5", ": 5"], ["· 100", "· 100"]], "v1": 8.0, "v2": 800.0, "a": "Der Teig wiegt 800 g."}, {"q": "Ein Verein hat 20 Spiele gespielt und 35 % davon gewonnen. Wie viele Spiele sind das? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["100 %", "20 Spiele"], ["1 %", "0,2"], ["35 %", "7 Spiele"]], "ops": [[": 100", ": 100"], ["· 35", "· 35"]], "v1": 0.2, "v2": 7.0, "a": "Der Verein hat 7 Spiele gewonnen."}, {"q": "Ein Verein hat 7 Spiele gewonnen. Das sind 35 % aller Spiele. Wie viele Spiele hat er gespielt? <b>Rechne mit dem Dreisatz.</b>", "unit": "", "rows": [["35 %", "7 Spiele"], ["1 %", "0,2"], ["100 %", "20 Spiele"]], "ops": [[": 35", ": 35"], ["· 100", "· 100"]], "v1": 0.2, "v2": 20.0, "a": "Er hat 20 Spiele gespielt."}, {"q": "Ein Tank fasst 50 ℓ. Er ist zu 60 % gefüllt. Wie viel Liter sind drin? <b>Rechne mit dem Dreisatz.</b>", "unit": "ℓ", "rows": [["100 %", "50 ℓ"], ["1 %", "0,5 ℓ"], ["60 %", "30 ℓ"]], "ops": [[": 100", ": 100"], ["· 60", "· 60"]], "v1": 0.5, "v2": 30.0, "a": "Es sind 30 ℓ drin."}, {"q": "In einem Tank sind 30 ℓ. Er ist damit zu 60 % gefüllt. Wie viel Liter passen in den Tank? <b>Rechne mit dem Dreisatz.</b>", "unit": "ℓ", "rows": [["60 %", "30 ℓ"], ["1 %", "0,5 ℓ"], ["100 %", "50 ℓ"]], "ops": [[": 60", ": 60"], ["· 100", "· 100"]], "v1": 0.5, "v2": 50.0, "a": "In den Tank passen 50 ℓ."}], "est": [{"q": "Etwa wie viel sind <b>9,8 % von 2 012 €</b>?", "o": ["≈ 200 €", "≈ 20 €", "≈ 2 000 €"], "w": "9,8 % ≈ 10 % und 2 012 € ≈ 2 000 €. 10 % von 2 000 € = 200 €."}, {"q": "Anton bekommt <b>4,5 %</b> Gewinn auf <b>39 750 €</b>. Wie viel Euro? (Arbeitsheft S. 20, Nr. 18a)", "o": ["1 788,75 €", "178,75 €", "17 887,50 €"], "w": "4,5 % ≈ 5 % und 39 750 € ≈ 40 000 €. 5 % von 40 000 € sind 2 000 €. Etwas weniger: 1 788,75 €."}, {"q": "Stefan hat schon <b>23 von 30</b> Trainingsversuchen gemacht. Wie viel Prozent sind das? (AH S. 20, Nr. 18b)", "o": ["76,7 %", "56 %", "86,5 %"], "w": "24 von 30 wären 80 % (24 : 30 = 0,8). 23 ist etwas weniger, also knapp unter 80 %: 76,7 %."}, {"q": "<b>5,6 %</b> von <b>241 643</b> Einwohnern haben ein Motorrad. Wie viele sind das? (AH S. 20, Nr. 18c)", "o": ["13 532", "10 234", "23 456"], "w": "5 % von 240 000 sind 12 000. 6 % sind 14 400. Die Lösung liegt dazwischen: 13 532."}, {"q": "Julia hat <b>140 €</b> von <b>250 €</b> gespart. Wie viel Prozent? (AH S. 20, Nr. 18d)", "o": ["56 %", "66 %", "75 %"], "w": "125 € wären 50 % (die Hälfte). 140 € ist etwas mehr. Genau: 140 : 250 = 0,56 = 56 %."}, {"q": "<b>23 Zelte</b> stehen schon. Das sind <b>ungefähr 70 %</b> des Platzes. Wie viele Zelte passen insgesamt? (AH S. 20, Nr. 18e)", "o": ["33", "30", "31"], "w": "Gw = 23 : 0,7 ≈ 32,9, also etwa 33 Zelte. Probe: 70 % von 33 = 23,1 ✓"}, {"q": "Etwa wie viel sind <b>24,7 % von 8 040 kg</b>?", "o": ["≈ 2 000 kg", "≈ 200 kg", "≈ 6 000 kg"], "w": "24,7 % ≈ 25 % = ein Viertel. Ein Viertel von 8 000 kg = 2 000 kg."}, {"q": "Etwa wie viel Prozent sind <b>49 von 201</b> Kindern?", "o": ["≈ 25 %", "≈ 50 %", "≈ 4 %"], "w": "49 ≈ 50 und 201 ≈ 200. 50 von 200 = ein Viertel = 25 %."}, {"q": "Etwa wie viel sind <b>51 % von 598 ℓ</b>?", "o": ["≈ 300 ℓ", "≈ 30 ℓ", "≈ 500 ℓ"], "w": "51 % ≈ 50 % = die Hälfte. Die Hälfte von 600 ℓ = 300 ℓ."}, {"q": "<b>99 €</b> sind <b>20 %</b>. Wie groß ist der Grundwert etwa?", "o": ["≈ 500 €", "≈ 20 €", "≈ 120 €"], "w": "20 % = ein Fünftel. Das Ganze ist 5-mal so groß: 5 · 100 € = 500 €."}, {"q": "Etwa wie viel Prozent sind <b>33 von 99</b>?", "o": ["≈ 33 %", "≈ 3 %", "≈ 66 %"], "w": "33 von 99 ist ein Drittel. Ein Drittel = 33⅓ %."}, {"q": "Etwa wie viel sind <b>0,99 % von 5 040 €</b>?", "o": ["≈ 50 €", "≈ 500 €", "≈ 5 €"], "w": "0,99 % ≈ 1 % und 5 040 € ≈ 5 000 €. 1 % heißt durch 100: 5 000 € : 100 = 50 €."}, {"q": "Download: <b>371 KByte von 2 682 KByte</b>. Die Anzeige sagt <b>13,8 %</b>. Stimmt das ungefähr? (AH S. 21, Nr. 22)", "o": ["Ja, 13,8 % passt.", "Nein, es wären etwa 25 %.", "Nein, es wären etwa 1,4 %."], "w": "10 % von 2 682 sind etwa 268, 15 % etwa 402. 371 liegt dazwischen. Genau: 371 : 2 682 ≈ 0,138 = 13,8 %. Aber Achtung: Oben in der Leiste steht 15 %. Das stimmt nicht!"}]};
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
