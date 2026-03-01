# Downloads-Aufräumer

Ein einfaches und nützliches Python-Skript, um Dateiverzeichnisse (wie z.B. den Downloads-Ordner) automatisch zu organisieren, indem Dateien in Unterordner basierend auf ihrem Dateityp verschoben werden.

## Funktionen

*   **Automatische Kategorisierung:** Dateien werden intelligent nach gängigen Kategorien wie "Bilder", "Dokumente", "Videos", "Musik", "Archive", "Programme", "Code" und "Andere" sortiert.
*   **Einfache Bedienung:** Kann über die Kommandozeile mit einem Zielverzeichnis aufgerufen werden oder fragt den Benutzer interaktiv.
*   **Sicher:** Überspringt Verzeichnisse und versteckte Dateien. Behandelt doppelte Dateinamen, indem es sie umbenennt (z.B. `datei.txt` wird zu `datei_1.txt`).
*   **Standard-Bibliotheken:** Verwendet ausschließlich die Python Standard Library, keine externen Abhängigkeiten.

## Installation

Da dieses Skript nur Standard-Bibliotheken verwendet, ist keine spezielle Installation erforderlich. Stellen Sie lediglich sicher, dass Sie Python 3 auf Ihrem System installiert haben.

## Verwendung

### 1. Skript herunterladen

Speichern Sie den Inhalt der `main.py` Datei auf Ihrem Computer, z.B. als `organizer.py`.

### 2. Ausführung über die Kommandozeile

Öffnen Sie ein Terminal oder eine Eingabeaufforderung und navigieren Sie zu dem Verzeichnis, in dem Sie das Skript gespeichert haben.

*   **Mit Angabe eines Verzeichnisses:**
    ```bash
    python organizer.py /pfad/zum/zu/organisierenden/ordner
    ```
    Beispiel:
    ```bash
    python organizer.py C:\Users\IhrBenutzer\Downloads
    ```
    oder auf Linux/macOS:
    ```bash
    python organizer.py ~/Downloads
    ```

*   **Ohne Angabe eines Verzeichnisses (interaktiv):**
    ```bash
    python organizer.py
    ```
    Das Skript wird Sie dann fragen, ob Sie den aktuellen Arbeitsordner organisieren möchten oder Sie auffordern, einen Pfad einzugeben.

### Beispiel

Angenommen, Ihr Ordner `/pfad/zum/downloads` enthält folgende Dateien:
```
/pfad/zum/downloads/
├── bild.jpg
├── bericht.pdf
├── video.mp4
├── lied.mp3
├── setup.exe
├── archiv.zip
├── skript.py
└── unbekannt.xyz
```

Nachdem Sie das Skript ausgeführt haben, wird der Ordner so aussehen:
```
/pfad/zum/downloads/
├── Bilder/
│   └── bild.jpg
├── Dokumente/
│   └── bericht.pdf
├── Videos/
│   └── video.mp4
├── Musik/
│   └── lied.mp3
├── Programme/
│   └── setup.exe
├── Archive/
│   └── archiv.zip
├── Code/
│   └── skript.py
└── Andere/
    └── unbekannt.xyz
```

## Lizenz

Dieses Projekt steht unter keiner spezifischen Lizenz, es ist zur freien Nutzung und Modifikation bestimmt.
