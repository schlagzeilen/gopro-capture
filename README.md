# GoPro Video Stream Capture

Ein Python-Skript zum Empfangen und Anzeigen des Videostreams einer GoPro-Kamera.
**Verwendet das offizielle Open GoPro Python SDK von GoPro.**

## Features

- ✅ Nutzt die **offizielle Open GoPro API**
- 📹 Live-Videostream von GoPro-Kameras anzeigen
- 💾 Optional: Stream als Video-Datei speichern
- 📸 Einzelne Frames als Bilder speichern
- 📊 FPS-Anzeige im Stream
- 🔌 Unterstützt WiFi und Bluetooth-Verbindung
- 🎥 Kompatibel mit GoPro Hero 9, 10, 11, 12 und neueren Modellen

## Voraussetzungen

- Python 3.11 bis 3.13 (vom Open GoPro SDK benötigt)
- GoPro-Kamera (Hero 9 Black oder neuer)
- WiFi und Bluetooth auf dem Computer aktiviert

## Installation

1. Repository klonen oder herunterladen

2. Abhängigkeiten installieren:
```bash
pip install -r requirements.txt
```

3. Zusätzlich wird FFmpeg benötigt:
   - **Ubuntu/Debian**: `sudo apt-get install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Windows**: FFmpeg von [ffmpeg.org](https://ffmpeg.org/download.html) herunterladen

4. **Bluetooth aktivieren** auf deinem Computer (für die Verbindung zur GoPro)

## Verwendung

### 1. GoPro vorbereiten

1. GoPro einschalten
2. Stelle sicher, dass WiFi auf der GoPro aktiviert ist
3. **Verbinde dich NICHT manuell** mit dem WiFi - das SDK macht das automatisch
4. Bluetooth muss auf deinem Computer aktiviert sein

### 2. Stream nur anzeigen

```bash
python gopro_stream.py
```

Das Skript wird automatisch:
- Deine GoPro über Bluetooth finden
- Sich mit der WiFi-Verbindung verbinden
- Den Preview-Stream starten
- Das Video anzeigen

### 3. Stream anzeigen und aufnehmen

```bash
python gopro_stream.py --save output.mp4
```

### 4. Spezifische GoPro verwenden

Wenn du mehrere GoPros hast, kannst du eine spezifische Kamera angeben:

```bash
# Mit Seriennummer
python gopro_stream.py --identifier C1234567890123

# Mit Namen
python gopro_stream.py --identifier "My GoPro"
```

## Steuerung während der Wiedergabe

- **q**: Stream beenden
- **s**: Aktuellen Frame als Bild speichern

## Troubleshooting

### "Failed to connect to GoPro"

1. **Bluetooth**: Stelle sicher, dass Bluetooth auf deinem Computer aktiviert ist
2. **GoPro**: Überprüfe, ob die GoPro eingeschaltet ist
3. **WiFi auf GoPro**: Aktiviere WiFi in den GoPro-Einstellungen
4. **Pairing**: Bei der ersten Verbindung musst du eventuell das Pairing auf der GoPro bestätigen
5. **Neustart**: Versuche die GoPro neu zu starten

### "Failed to open video stream"

1. Stelle sicher, dass FFmpeg installiert ist: `ffmpeg -version`
2. Warte ein paar Sekunden länger, bis der Stream startet
3. Überprüfe, ob die WiFi-Verbindung zur GoPro stabil ist
4. Starte das Skript erneut

### Schlechte Bildqualität oder niedrige FPS

- Reduziere die Auflösung in den GoPro-Einstellungen
- Stelle sicher, dass du eine gute WiFi-Verbindung hast
- Schließe andere Programme, die Bandbreite nutzen
- Bewege dich näher zur GoPro (besseres WiFi-Signal)

### Python-Version-Fehler

Das Open GoPro SDK benötigt Python 3.11 bis 3.13. Prüfe deine Version:
```bash
python --version
```

## Kompatible GoPro-Modelle

Vollständig unterstützt:
- ✅ GoPro Hero 12 Black
- ✅ GoPro Hero 11 Black / Mini
- ✅ GoPro Hero 10 Black / Bones
- ✅ GoPro Hero 9 Black

**Hinweis**: Ältere Modelle (Hero 8 und früher) werden vom Open GoPro SDK nicht unterstützt.

## Technische Details

- **SDK**: [Open GoPro Python SDK](https://github.com/gopro/OpenGoPro) (offizielle GoPro API)
- **Verbindung**: Bluetooth Low Energy (BLE) + WiFi
- **Stream-Protokoll**: UDP auf Port 8554
- **Video-Verarbeitung**: OpenCV mit FFmpeg
- **Lizenz**: MIT (sowohl dieses Projekt als auch das Open GoPro SDK)

## Nützliche Links

- 📚 [Open GoPro Python SDK Dokumentation](https://gopro.github.io/OpenGoPro/python_sdk/)
- 🐙 [Open GoPro GitHub Repository](https://github.com/gopro/OpenGoPro)
- 📦 [open-gopro auf PyPI](https://pypi.org/project/open_gopro/)
- 🌐 [GoPro Open GoPro Website](https://gopro.com/en/us/info/open-gopro)

## Lizenz

MIT License

## Beiträge

Pull Requests und Issues sind willkommen!
