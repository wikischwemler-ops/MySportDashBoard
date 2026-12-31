# MySportDashBoard

Dashboard for all Garmin data since the first recording: running, cycling, swimming, sleep, fitness and races. It runs at home in the browser or on the go on GitHub Pages, encrypted there with your own password.

| Training plan | Sleep | Overview |
|:---:|:---:|:---:|
| <img src="docs/screenshots/plan.png" alt="Training plan with week and month" width="270"> | <img src="docs/screenshots/sleep.png" alt="Sleep with one night in detail" width="270"> | <img src="docs/screenshots/overview.png" alt="Overview with heart rate zones and training status" width="270"> |

*Each picture is the whole page. Click one to enlarge it.*

*All pictures show invented demo data.*

## Key points

- Training status, load, lactate curve and recommendations
- Training plan from Garmin Connect and countdown to races
- Sleep, HRV, resting heart rate and weight over time
- Every activity with charts and running kinematics

## Try it without a Garmin account

```bash
python tools/demo_data.py
python -m http.server -d demo 8000
```

Then open <http://localhost:8000>.

With your own data: run `Dashboard_starten.bat` and sign in to Garmin once (needs Python 3). GitHub Pages, security and files: [manual](docs/manual.md).
