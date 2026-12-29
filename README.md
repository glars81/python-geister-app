# Python-Geister-App

Eine konsolenbasierte Geister-App als Lernprojekt aus meiner Umschulung zum Fachinformatiker für Anwendungsentwicklung. Das Projekt entstand im Unterricht und wurde schrittweise modularisiert.

## Funktionen

- Geister anzeigen und neue Geister erstellen
- Geisteraktionen über ein Menü ausführen
- Geister und Geisterjäger aus JSON-Dateien laden
- Geister beim Beenden über Menüpunkt `0` in `ghosts.json` speichern

## Techniken

Python, objektorientierte Programmierung, Vererbung, Module, JSON und pathlib. Ein einfacher Test für die Serialisierung ist enthalten.

## Starten

Python 3 installieren und im Projektordner ausführen:

```bash
python app.py
```

Die Dateien `ghosts.json` und `hunters.json` müssen neben `app.py` liegen. Beim Beenden mit `0` wird `ghosts.json` überschrieben; die Datei enthält Beispieldaten.

## Projektstruktur

- `app.py`: Menü und Programmstart
- `aktionen/`: Menüaktionen und JSON-Verarbeitung
- `template/`: Klassen für Geister und Geisterjäger
- `tests/`: Test zur Serialisierung
- `ghosts.json`, `hunters.json`: Beispieldaten

## Status

Lernprojekt in Entwicklung. Die Behandlung ungültiger Menüeingaben und weitere Randfälle können noch verbessert werden.
