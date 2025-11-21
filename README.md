# GoPro Video Stream Capture

Ein Python-Skript zum Empfangen und Anzeigen des Videostreams einer GoPro-Kamera.

## Features

- Live-Videostream von GoPro-Kameras anzeigen
- Optional: Stream als Video-Datei speichern
- Einzelne Frames als Bilder speichern
- FPS-Anzeige im Stream
- Unterstützt GoPro Hero 9, 10, 11, 12 und neuere Modelle

## Voraussetzungen

- Python 3.7 oder höher
- GoPro-Kamera (Hero 9+)
- WiFi-Verbindung zur GoPro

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

## Verwendung

### 1. GoPro vorbereiten

1. GoPro einschalten
2. Mit dem WiFi-Netzwerk der GoPro verbinden
   - Netzwerkname und Passwort findest du in den GoPro-Einstellungen
3. Die Standard-IP der GoPro ist: `10.5.5.9`

### 2. Stream nur anzeigen

```bash
python gopro_stream.py
```

### 3. Stream anzeigen und aufnehmen

```bash
python gopro_stream.py --save output.mp4
```

### 4. Erweiterte Optionen

```bash
# Benutzerdefinierte IP-Adresse
python gopro_stream.py --ip 192.168.1.100

# Benutzerdefinierter Port
python gopro_stream.py --port 8080

# Stream ohne Start-Befehl (wenn bereits läuft)
python gopro_stream.py --no-start

# Kombiniert
python gopro_stream.py --ip 10.5.5.9 --save myvideo.mp4
```

## Steuerung während der Wiedergabe

- **q**: Stream beenden
- **s**: Aktuellen Frame als Bild speichern

## Troubleshooting

### "Cannot connect to GoPro"

1. Stelle sicher, dass du mit dem WiFi der GoPro verbunden bist
2. Überprüfe, ob die GoPro eingeschaltet ist
3. Teste die Verbindung im Browser: `http://10.5.5.9:8080`
4. Versuche die GoPro neu zu starten

### "Failed to open video stream"

1. Stelle sicher, dass FFmpeg installiert ist: `ffmpeg -version`
2. Prüfe, ob der Preview-Stream auf der GoPro aktiviert ist
3. Versuche die Option `--no-start` wenn der Stream bereits läuft

### Schlechte Bildqualität oder niedrige FPS

- Reduziere die Auflösung in den GoPro-Einstellungen
- Stelle sicher, dass du eine gute WiFi-Verbindung hast
- Schließe andere Programme, die Bandbreite nutzen

## GoPro-Modelle

Getestet mit:
- GoPro Hero 9 Black
- GoPro Hero 10 Black
- GoPro Hero 11 Black
- GoPro Hero 12 Black

Ältere Modelle (Hero 8 und früher) verwenden möglicherweise eine andere API.

## Technische Details

- Verwendet die GoPro Open API
- Stream-Protokoll: UDP auf Port 8554
- Video-Verarbeitung: OpenCV mit FFmpeg
- API-Port: 8080

## Lizenz

MIT License

## Beiträge

Pull Requests und Issues sind willkommen!
