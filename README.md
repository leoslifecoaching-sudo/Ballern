# Ballern
# Ohrwurm (früher Hit-Jahrgang)

Musik-Partyspiel: Lied hören, Jahr, Interpret und Titel raten, Punkte sammeln.

- `hit/`: Fertige Webversion mit QR-Code. Sie läuft unter morningshow2grow.eu/hit. Zum Veröffentlichen den Ordner in das Projekt der Webseite kopieren.
- `hit/index.html`: direkt bearbeiten. `bau/app.py` übersetzt es für ältere Fernseher-Browser (braucht `npm install`).
- Spielarten: nur Handys (`#host`, läuft von allein), großer Bildschirm (`#TV`, kurz morningshow2grow.eu/tv), Anzeige eines laufenden Spiels (`#TV` plus Code), Handy hat den QR-Code vom Fernseher gescannt (`#ZU` plus Code). Test: `node tests/qr-modi.js WEBSITE-ORDNER`.
- `bau/laender.txt`: Herkunftsländer. `bau/laender.py` trägt sie in `hit/songs.json` ein, nach jedem Lauf von `katalog/final.py` ausführen.
- `bau/hinweise.txt`: Ereignisse je Jahr für die Hinweise im Spiel, mit `|` getrennt.
- `claude-version/`: Erste Version als Claude-Artifact, ein Handy geht herum. `build.py` setzt die Lieder in `page.html` ein, `ids.py` sucht die YouTube-Links.
- `katalog/`: Liederliste erweitern. `get.py it` und `get.py dz` laden die Lieder je Interpret von Apple und Deezer, `pick.py` macht Vorschläge, `wahl.txt` enthält die Auswahl mit geprüften Jahren, `final.py` schreibt `hit/songs.json`.
- `katalog/mehr.txt` und `mehr.py`: einzeln ausgesuchte Lieder mit Jahr und Land. `mehr.py hol 0 1` sucht sie bei Apple, `mehr.py bau ja` hängt sie an `hit/songs.json` an.
- `tests/`: Automatische Durchläufe mit Playwright. Einmal `npm install`, dann `npm test`. Playwright muss installiert sein.

Die Schriften liegen auf der Webseite unter `/fonts/`.

# Spielefabrik Denker-Quiz

Alle neuen Spiele heißen „Spielefabrik“ plus Spielname. `hustlebro/` ist die Startseite der Serie (morningshow2grow.eu/hustlebro).

Quiz allein oder gegen Freunde: Zitate, Denker, Geschichte, Wissen, Mythen, Jahre schätzen. Läuft unter morningshow2grow.eu/denker.

- `denker/`: die fertige App (`index.html` direkt bearbeiten). `sw.js` macht sie offline nutzbar.
- `bau/mehr.txt`: Allgemeinwissen, eine Frage pro Zeile.
- `bau/mehr.txt`: über 1.100 Fragen zum Allgemeinwissen, eine je Zeile, mit Wikipedia-Artikel als Quelle. Aufbau der Zeile steht in `bau/fragen.py`.
- `bau/fragen.py`: die übrigen Fragen mit Erklärung und Quelle. Nach Änderungen ausführen, es schreibt `denker/fragen.json`. Zahlen als Quelle stehen in `bau/quellen.json`.
- Test: `node tests/denker.js 1` (Ablauf) und `node tests/denker.js 2`, `3`, `4`, `5` (jede Frage einmal, nach Themen aufgeteilt).
- `denker/duell.js`: Modus gegen Freunde (Raum, Joker, Sonderfragen, ewige Rangliste). Verbindung über PeerJS wie beim Ohrwurm. Test: `node tests/duell.js`.
- `denker/zug.js`: Abwechselnd spielen, ohne gleichzeitig online zu sein. Der Spielstand steckt im Link. Test: `node tests/zug.js`.
- `bau/logo.py`: zeichnet das Spielefabrik-Logo (braucht fonttools und brotli).
- `hustlebro/`: App mit Menü für alle Spiele, neue Spiele in `spiele.js` eintragen. `bau/app.py` baut alles in die Website, Test: `node tests/app.js WEBSITE-ORDNER`.
- `denker/post.js`: verschlüsselte Züge und Push über ntfy.sh, `denker/geraet.js`: App und Browser verbinden, Kontakte. Tests: `node tests/post.js ORDNER`, `node tests/geraet.js ORDNER` (ntfy ist dort nachgebaut).
