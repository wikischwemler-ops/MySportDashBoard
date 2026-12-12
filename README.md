<div align="center">

# 🏃 MySportDashBoard

**Dein Garmin-Training auf einen Blick – Laufen, Rad, Schwimmen, Schlaf, Wettkämpfe und Laufstil-Analyse in einem Dashboard.**

Alle Daten seit deiner ersten Aufzeichnung · zuhause im Browser oder unterwegs verschlüsselt auf GitHub Pages · kein Abo, keine fremde Cloud

![Überblick, Events, Schlaf und Laufoptimum](docs/screenshots/hero.png)

<sub>Alle Bilder zeigen <b>erfundene Demo-Daten</b>.</sub>

</div>

## ✨ Was dich erwartet

![Rundgang durch die Reiter](docs/screenshots/tour.gif)

| | |
|---|---|
| **📊 Überblick** – HF-Zonen, Trainingsstatus mit Empfehlung, Laufoptimierung, Laktatkurve | ![Überblick](docs/screenshots/overview.png) |
| **🗓️ Training** – heute zu tun, Woche und Monat deines Plans, Schritte wie in Garmin Connect | ![Training](docs/screenshots/plan.png) |
| **🏁 Events** – Countdown und Zeitstrahl bis zu deinen Wettkämpfen | ![Events](docs/screenshots/events.png) |
| **🎯 Laufoptimum** – deine Stellschrauben mit Ampel, Ziel und konkreter Maßnahme | ![Laufoptimum](docs/screenshots/coach.png) |
| **😴 Schlaf** – jede Nacht im Detail, Schlafschuld, Schlaf gegen Training | ![Schlaf](docs/screenshots/sleep.png) |
| **📅 Aktivitäten** – Trainingstage, Kalender, Verläufe und Laufkinematik | ![Aktivitäten](docs/screenshots/acts.png) |
| **💪 Fitness & Gesundheit** – VO2max, Last, Laktatschwelle, Ruhepuls, HRV, Gewicht | ![Fitness & Last](docs/screenshots/fit.png) |

## 🚀 In 1 Minute ausprobieren – ohne Garmin-Konto

```bash
git clone https://github.com/wikischwemler-ops/MySportDashBoard.git
cd MySportDashBoard
python tools/demo_data.py
python -m http.server -d demo 8000
```

Dann <http://localhost:8000> öffnen: drei Jahre erfundener Trainingsdaten.

## 🔗 Mit deinen eigenen Daten

- **Zuhause:** `Dashboard_starten.bat` → einmal bei Garmin anmelden → `http://127.0.0.1:8765`. Aktualisiert sich selbst.
- **Unterwegs:** GitHub Pages (unten). Ein Workflow holt alle 2 Stunden neue Daten und veröffentlicht sie **mit deinem Passwort verschlüsselt**.

Voraussetzung: Python 3, `pip install "garminconnect>=0.2.25"`.

---

## Einrichtung GitHub Pages (einmalig)

1. **Pages aktivieren:** Settings → Pages → Source: **GitHub Actions**. Mit GitHub Free muss das Repository öffentlich sein; deine Daten liegen trotzdem nie im Repository, auf Pages nur verschlüsselt.
2. **Secrets anlegen:** Settings → Secrets and variables → Actions

   | Name | Inhalt |
   |---|---|
   | `DASHBOARD_PASSWORD` | Passwort für die Seite (Pflicht, mind. 8 Zeichen) |
   | `GARMIN_TOKENS` | `tools\garmin_tokens_fuer_github.bat` doppelklicken, Strg+V (nötig bei Zwei-Faktor-Anmeldung) |
   | `GARMIN_EMAIL`, `GARMIN_PASSWORD` | optional, ohne Zwei-Faktor statt Tokens |

3. **Erster Lauf:** Actions → Garmin Sync → Run workflow (30–60 min, danach nur neue Tage).
4. **Öffnen:** Adresse unter Settings → Pages, Passwort eingeben.

**Sync:** alle 2 Stunden (ca. 5–23 Uhr), bei jedem Push nach `main`, manuell in Actions oder mit dem Knopf **„Sync starten“** im Dashboard (einmalig ein [fine-grained Token](https://github.com/settings/personal-access-tokens/new) nur für dieses Repository mit *Actions: Read and write*).

**Sicherheit:** AES-256-GCM mit PBKDF2 (250.000 Runden), entschlüsselt nur im Browser. Tokens, Cache und Rohdaten nie im Repository (`.gitignore`).

**Eigene Wettkampfziele** ohne Garmin-Eintrag: in `config.json` unter `goals` (`{"d": "2027-08-22", "name": "…", "km": 51.5}`).

## Dateien

| Datei | Zweck |
|---|---|
| `index.html` | das Dashboard (lokal und auf Pages identisch) |
| `garmin_export.py` | Garmin-Abruf und Kennlinien |
| `garmin_dashboard.py` | lokales Programm mit Auto-Update |
| `tools/demo_data.py` | erfundene Demo-Daten zum Ausprobieren |
| `tools/build_pages.py` | verschlüsselte Pages-Seite im Workflow |
| `.github/workflows/garmin-sync.yml` | Workflow |

Branch-Namen nur als `typ/name` (z. B. `fix/garmin-tokens`), geprüft per Hook: `tools\git_hooks_einrichten.bat`. Details: `docs/branch-naming-setup.md`.

<sub>Garmin bietet keine offizielle Schnittstelle für Privatnutzer. Blockiert Garmin Anfragen aus GitHub-Rechenzentren, scheitert nur der Workflow; zuhause läuft alles weiter.</sub>
