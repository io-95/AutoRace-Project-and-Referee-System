## Grundlegende Informationen und Regeln zum AutoRace
\
von

Ibrahim Özel

---
### Was ist AutoRace?
- Ins Leben gerufen von ROBOTIS Co. Ltd.
- Turtlebot 3 muss autonom, eine Strecke so schnell es geht meistern
---
### Was ist AutoRace?
- Ziel: Entwicklung von verschiedenen Robotik-Anwendungen fördern
- Regularien so gering wie möglich halten
- besagte Robotik-Anwendungen wären z.B. Bilderkennung, Hindernissen ausweichen usw.
---
### Was ist AutoRace?
- Referee System: steuert Hardware auf der Rennstrecke und überwacht erfüllung der Aufgaben
---
### Was ist AutoRace?
![Turnier](/AutoRace.jpg "AutoRace Turnier Taiwan")
---
### Weiterführende Informationen
- AutoRace ist Teil des STEAM CUP
- letzter AutoRace 2022
- hauptsächlich in Südkorea¹
- nicht viele Informationen im Internet zu finden
---
### Weiterführende Informationen
- 2020 wurden Modifikationen erlaubt
- TURTLEBOT3, OpenCr 1.0 und Dynamixel 430 pflicht²
---
### Weiterführende Informationen
![Robot1](/Steamcup_2020_1.png "Modifizierter TB3 1")
---
### Weiterführende Informationen
![Robot1](/Steamcup_2020_2.png "Modifizierter TB3 2")
---
### STEAM CUP AutoRace Regeln⁴
- gerichtet an Highschool Schüler oder höher
- 2-4 Personen pro Gruppe
- Roboter muss bereits zusammen gebaut sein
- es handelt sich, um ein Ranking game
- Roboter ist von Typ Remote Type
---
### STEAM CUP AutoRace Regeln
- der Code muss mit ROS entwickelt werden
- STEAM CUP erlaubt modifikationen, ROBOTIS womöglich nicht³
- keine Einschränkungen in Gewicht und Größe 
&rarr; wenn Gefahr für beschädigung der Arena besteht, kann eingeschränkt werden
---
### STEAM CUP AutoRace Regeln
- Roboter muss autonom fahren
- Roboter muss die Aufgaben autonom erfüllen
- jede Gruppe hat **ein Versuch**
- jedes Team hat 10 Minuten (5 Minuten Vorbereitung, 5 Minuten für alle Missionen)
- Rang wird durch Anzahl versuche, Strafpunkte und Rundenzeit festgelegt
---
### STEAM CUP AutoRace Regeln
> - wenn ein Roboter länger als 30 Sekunden pausiert 
> 
> &rarr; Disqualifikation

> - **WICHTIG**:
> Interaktionen mit dem Rechner während dem Rennen sind verboten
> 
> &rarr; 5 Punkte Abzug für jede berührung
---
### STEAM CUP AutoRace Regeln
- Verkehrsampel &rarr; 20P
- Weggabelung &rarr; 20P
- Hindernisse &rarr; 20P
- Parken &rarr; 20P
- Schranke &rarr; 20P
- Tunnel &rarr; 20P
- <= 5 Min. &rarr; 20P
---
### STEAM CUP AutoRace Regeln (Verkehrsampel)
- Grün leuchtet 5 Sekunden auf
- 5-Minütige Zeit startet automatisch, wenn Ampel auf grün schaltet
- Sensor **muss** passiert werden während grün
---
### STEAM CUP AutoRace Regeln (Weggabelung)
- zufällig linkes oder rechtes Schild wird hochgeklappt
- wenn roboter falsche Richtung wählt &rarr; Aufgabe gescheitert
---
### STEAM CUP AutoRace Regeln (Hindernisse)
- Kollision mit allen Hindernissen muss vermieden werden
- Hindernisse sind auf Fahrbahn fixiert
- interaktion mit Rechner führt zum Scheitern der Aufgabe
---
### STEAM CUP AutoRace Regeln (Parken)
- TB3 muss auf leeren Parkplatz parken
- Aufgabe gescheitert, wenn nicht leerer Parkplatz gewählt wird
---
### STEAM CUP AutoRace Regeln (Schranke)
- 3 Sensoren
- Sensor 1 aktiviert &rarr; Schranke schließt
- Sensor 2 aktiviert &rarr; ein paar Sekunden später öffnet sich Schranke
- Sensor 3 aktiviert und Schranke geschlossen &rarr; Aufgabe gescheitert
- Sensor 3 ist 6 cm vor Schranke, Sensor 1 und 2 frei wählbar
---
### STEAM CUP AutoRace Regeln (Tunnel)
- kein Licht in Tunnel
- Tunnel = 1,8m x 1,8m
- Eingang = 30cm x 24cm
- Farbe innen und außen = "schwarzer Schaumstoff"
- Aufgabe gescheitert, wenn nicht verlassen wird, wenn verlassen wird erfolgreich
- Hindernisse in Tunnel Position und Größe zufällig
- in Tunnel muss Kamera ausgeschaltet werden⁵
---
### STEAM CUP AutoRace Regeln (Tunnel)
![Map](/AutoRace%20Map.png "AutoRace Map")
---
### Referee System
- besteht aus Hardware (Motoren, Sensoren) und Software
- misst Zeit, steuert Motoren und Ampel⁶
---
### AutoRace an der Hochschule
- Referee System braucht noch feinschliff
- Verkehrsschilder und Hindernisse fehlen noch
- ein TB3 reicht, wenn Modifikationen nicht erlaubt sind
- wenn Modifikationen erlaubt, genug Platz für alle Gruppen
---
### AutoRace an der Hochschule
- Tunnel muss nicht abgedeckt werden, wenn Kamera aus ist
- zweiter Parkplatz fehlt
- Referee System muss manuell nach jeder neu gestartet werden
- Boden im Keller ist uneben
---
## Fragen?

---

### Quellen:
1. http://www.steamcup.org/en/history/
2. https://www.youtube.com/watch?v=74NnDkFFGV8
3. https://www.youtube.com/watch?v=JNj_STs3OSg
4. http://www.steamcup.org/en/img/sub/2020STEAMCUP_TB3AUTORACE_v2020.pdf
5. https://www.youtube.com/watch?v=QtBx_MKLsPs
6. https://github.com/ROBOTIS-GIT/autorace_referee/tree/master/autorace_rbizchallenge2017/arduino_lib_ros_msg
---

### Bilder:
1. https://www.facebook.com/photo/?fbid=2783005711804489&set=pcb.2783015568470170
2. https://www.youtube.com/watch?v=74NnDkFFGV8 (Screenshot 0:37)
3. https://www.youtube.com/watch?v=74NnDkFFGV8 (Screenshot 0:43)