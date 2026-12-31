Full manual. Short version: [README.md](../README.md)

<div align="center">

# 🏃 MySportDashBoard

**Your Garmin training at a glance – running, cycling, swimming, sleep, races and running form analysis in one dashboard.**

All data since your first recording · at home in the browser or encrypted on GitHub Pages on the go · no subscription, no third-party cloud


<sub>All pictures show <b>invented demo data</b>.</sub>

</div>

## ✨ What you get

![Tour of the tabs](screenshots/tour.gif)

| | |
|---|---|
| **📊 Overview** – heart rate zones, training status with recommendation, running optimization, lactate curve | ![Overview](screenshots/overview.png) |
| **🗓️ Training** – what to do today, week and month of your plan, steps as in Garmin Connect | ![Training](screenshots/plan.png) |
| **🏁 Events** – countdown and timeline to your races | ![Events](screenshots/events.png) |
| **🎯 Running optimum** – your levers with traffic light, target and concrete action | ![Running optimum](screenshots/coach.png) |
| **😴 Sleep** – every night in detail, sleep debt, sleep versus training | ![Sleep](screenshots/sleep.png) |
| **📅 Activities** – training days, calendar, charts and running kinematics | ![Activities](screenshots/acts.png) |
| **💪 Fitness and health** – VO2max, load, lactate threshold, resting heart rate, HRV, weight | ![Fitness and load](screenshots/fit.png) |

## 🚀 Try it in 1 minute – without a Garmin account

```bash
git clone https://github.com/wikischwemler-ops/MySportDashBoard.git
cd MySportDashBoard
python tools/demo_data.py
python -m http.server -d demo 8000
```

Then open <http://localhost:8000>: three years of invented training data.

## 🔗 With your own data

- **At home:** `Dashboard_starten.bat` → sign in to Garmin once → `http://127.0.0.1:8765`. It updates itself.
- **On the go:** GitHub Pages (below). A workflow fetches new data every 2 hours and publishes it **encrypted with your password**.

You need Python 3 and `pip install "garminconnect>=0.2.25"`.

---

## Setting up GitHub Pages (once)

1. **Enable Pages:** Settings → Pages → Source: **GitHub Actions**. With GitHub Free the repository has to be public; even so, your data is never in the repository, and on Pages only encrypted.
2. **Create secrets:** Settings → Secrets and variables → Actions

   | Name | Content |
   |---|---|
   | `DASHBOARD_PASSWORD` | Password for the page (required, at least 8 characters) |
   | `GARMIN_TOKENS` | double-click `tools\garmin_tokens_fuer_github.bat`, Ctrl+V (needed with two-factor sign-in) |
   | `GARMIN_EMAIL`, `GARMIN_PASSWORD` | optional, instead of tokens if you have no two-factor sign-in |

3. **First run:** Actions → Garmin Sync → Run workflow (30–60 min, after that only new days).
4. **Open:** address under Settings → Pages, enter the password.

**Sync:** every 2 hours (about 5:00 to 23:00 German time), on every push to `main`, by hand in Actions or with the button **"Sync starten"** (start sync) in the dashboard (needs a [fine-grained token](https://github.com/settings/personal-access-tokens/new) once, only for this repository with *Actions: Read and write*).

**Security:** AES-256-GCM with PBKDF2 (250,000 rounds), decrypted only in the browser. Tokens, cache and raw data are never in the repository (`.gitignore`).

**Your own race goals** without a Garmin entry: in `config.json` under `goals` (`{"d": "2027-08-22", "name": "…", "km": 51.5}`).

## Files

| File | Purpose |
|---|---|
| `index.html` | the dashboard (identical locally and on Pages) |
| `garmin_export.py` | Garmin download and metrics |
| `garmin_dashboard.py` | local program with automatic update |
| `tools/demo_data.py` | invented demo data for trying it out |
| `tools/build_pages.py` | encrypted Pages site in the workflow |
| `.github/workflows/garmin-sync.yml` | workflow |

Branch names only as `type/name` (e.g. `fix/garmin-tokens`), checked by a hook: `tools\git_hooks_einrichten.bat`. Details: `docs/branch-naming-setup.md`.

<sub>Garmin offers no official interface for private users. If Garmin blocks requests from GitHub data centres, only the workflow fails; at home everything keeps running.</sub>
