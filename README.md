# MySportDashBoard

Dashboard für alle Garmin-Daten seit der ersten Aufzeichnung: Laufen, Rad, Schwimmen, Schlaf, Fitness und Wettkämpfe. Es läuft zuhause im Browser oder unterwegs auf GitHub Pages, dort mit dem eigenen Passwort verschlüsselt.

![Überblick mit Herzfrequenzzonen und Trainingsstatus](docs/screenshots/overview.png)

![Trainingsplan mit Woche und Monat](docs/screenshots/plan.png)

![Schlaf mit einer Nacht im Detail](docs/screenshots/sleep.png)

*Alle Bilder zeigen erfundene Demo-Daten.*

## Kurz gesagt

- Trainingsstatus, Belastung, Laktatkurve und Empfehlungen
- Trainingsplan aus Garmin Connect und Countdown zu Wettkämpfen
- Schlaf, HRV, Ruhepuls und Gewicht im Verlauf
- Jede Aktivität mit Kurven und Laufkinematik

## Ausprobieren ohne Garmin-Konto

```bash
python tools/demo_data.py
python -m http.server -d demo 8000
```

Danach <http://localhost:8000> öffnen.

Mit eigenen Daten: `Dashboard_starten.bat` starten und einmal bei Garmin anmelden (Python 3 nötig). GitHub Pages, Sicherheit und Dateien: [Handbuch](docs/handbuch.md).
