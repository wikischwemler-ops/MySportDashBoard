"""Erfundene Demo-Daten für das Dashboard – zum Ausprobieren ohne Garmin-Konto und für die Screenshots in der README.

Erzeugt etwa drei Trainingsjahre eines fiktiven Triathleten (Laufen, Rad, Schwimmen, Kraft, Gesundheitswerte, Schlaf,
Trainingsstatus, Trainingsplan, Wettkämpfe) und rechnet sie mit derselben build()-Funktion wie der echte Export zu
data.json und activities.json. Alle Werte, Namen und Orte sind ausgedacht.

Aufruf:  python tools/demo_data.py [ZIELORDNER]      (Standard: demo/)
Danach:  ZIELORDNER/index.html über einen Webserver öffnen, z. B.  python -m http.server -d demo 8000
"""
from __future__ import annotations
import json, math, random, shutil, sys, datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import garmin_export as ge  # noqa: E402

R = random.Random(42)
TODAY = dt.date.today()
START = dt.date(TODAY.year - 3, 1, 1)
HFMAX, RHR0, LTHR = 184, 48, 168


def days(a, b):
    d = a
    while d <= b:
        yield d
        d += dt.timedelta(days=1)


def season(d):
    """0 im Winter … 1 im Hochsommer."""
    return (1 - math.cos((d.timetuple().tm_yday - 15) / 365 * 2 * math.pi)) / 2


def fitness(d):
    """Langsamer Aufbau über die Jahre mit Saisonwelle (0 … ~1)."""
    return min(1, (d - START).days / 900) * 0.7 + season(d) * 0.3


AID = [9_000_000_000]


def act(d, t, name, dist, dur, hr, **kw):
    AID[0] += R.randint(1000, 9000)
    a = {"id": AID[0], "name": name, "time": kw.pop("time", f"{R.choice([6, 7, 17, 18, 19])}:{R.choice(['05', '20', '35', '50'])}"),
         "cal": round(dur / 60 * (11 if t != "lap_swimming" else 9)), "maxhr": hr + R.randint(12, 25), "te": round(R.uniform(2.3, 3.9), 1),
         "d": d.isoformat(), "t": t, "dist": dist, "dur": dur, "mov": dur * 0.98, "elev": kw.pop("elev", 0), "hr": hr,
         "cad": None, "gct": None, "pwr": None, "np": None, "swolf": None, "spl": None, "vo2": None, "event": "uncategorized",
         "vo": None, "vr": None, "stride": None, "gap": None, "load": round(dur / 60 * (hr - 90) / 22), "tel": "AEROBIC_BASE"}
    a.update(kw)
    return a


RACES = {  # erfundene Wettkämpfe in der Vergangenheit: Tage ab heute zurück → (Name, km)
    40: ("Herbstlauf Musterstadt", 21.1), 110: ("Seetriathlon Beispielsee", None), 160: ("Bergmarathon Talheim", 42.2),
    300: ("Stadtlauf Musterstadt", 10.0), 400: ("Halbmarathon am Fluss", 21.1), 520: ("Frühjahrslauf Waldhausen", 10.0)}


def activities():
    out, race_days = [], {TODAY - dt.timedelta(days=k): v for k, v in RACES.items()}
    for d in days(START, TODAY):
        wd, f = d.weekday(), fitness(d)
        if d in race_days:
            name, km = race_days[d]
            if km:
                pace = 255 - f * 25 + (8 if km > 30 else 0)
                out.append(act(d, "running", name, km * 1000, km * pace, 164, time="09:00", event="race", tel="LACTATE_THRESHOLD", te=4.6,
                               cad=182, gct=232, vo=8.6, vr=7.4, stride=round(1000 / pace * 60 / 182 * 100, 1), gap=1000 / pace, elev=round(km * 12)))
            else:
                out.append(act(d, "road_biking", name + " (Rad)", 40000, 40000 / 9.0, 150, time="10:15", event="race", pwr=235))
            continue
        if R.random() < 0.12:
            continue  # ausgelassene Einheit
        if wd in (1, 3, 6):  # Laufen Di/Do/So
            long_ = wd == 6
            km = R.uniform(16, 28) if long_ else R.uniform(8, 13)
            pace = 330 - f * 35 + R.uniform(-8, 8) + (12 if long_ else 0) - (20 if wd == 3 else 0)
            hr = round(141 + (8 if wd == 3 else 0) - f * 4 + R.uniform(-3, 3))
            cad = round(171 + f * 6 + R.uniform(-2, 2))
            v = 1000 / pace
            vo = round(9.2 - f * 0.6 + R.uniform(-0.2, 0.2), 1)
            stride = round(v * 60 / cad * 100, 1)
            out.append(act(d, "running", "Intervalle" if wd == 3 else "Langer Lauf" if long_ else "Lockerer Lauf", km * 1000, km * pace, hr,
                           cad=cad, gct=round(252 - f * 14 + R.uniform(-4, 4)), vo=vo, vr=round(vo / stride * 100, 1), stride=stride, gap=v,
                           vo2=round(52 + f * 5), elev=round(km * R.uniform(4, 14)), tel="TEMPO" if wd == 3 else "AEROBIC_BASE"))
        if wd in (0, 2, 4):  # Schwimmen Mo/Mi/Fr
            m = R.choice([1500, 2000, 2500, 3000])
            out.append(act(d, "lap_swimming", "Schwimmen", m, m / 100 * (125 - f * 15), 128, swolf=round(44 - f * 5), spl=17))
        if wd == 5 and (season(d) > 0.3 or R.random() < 0.4):  # Rad am Samstag
            km = R.uniform(50, 110) * (0.6 + season(d) * 0.4)
            spd = 26 + f * 4 + R.uniform(-1.5, 1.5)
            out.append(act(d, "road_biking", "Radtour", km * 1000, km / spd * 3600, round(132 + R.uniform(-4, 4)),
                           pwr=round(175 + f * 40), np=round(190 + f * 42), elev=round(km * R.uniform(6, 14))))
        if wd == 0 and R.random() < 0.6:
            out.append(act(d, "strength_training", "Krafttraining", 0, 40 * 60, 98, time="20:00", load=18, tel="RECOVERY"))
    return out


def daily():
    out = {}
    for d in days(START, TODAY):
        f = fitness(d)
        out[d.isoformat()] = {"rhr": round(RHR0 - f * 4 + R.uniform(-2, 2)), "hrv": round(58 + f * 10 + R.uniform(-8, 8)),
                              "sleep": round(R.uniform(6.4, 8.2), 2), "sscore": R.randint(68, 90), "stress": R.randint(18, 34),
                              "bb": R.randint(70, 100), "resp": round(R.uniform(13, 15), 1), "spo2": round(R.uniform(95, 98), 1),
                              "steps": R.randint(6000, 16000), "im": R.choice([0, 20, 45, 60, 90])}
    return out


def weekly():
    out, sts = {}, ["PRODUCTIVE_1", "PRODUCTIVE_2", "MAINTAINING_1", "RECOVERY_1", "PEAKING_1", "UNPRODUCTIVE_1"]
    for d in days(START, TODAY):
        if d.weekday() != 6 and d != TODAY:
            continue
        f = fitness(d)
        ctl = round(550 + f * 350 + R.uniform(-30, 30))
        atl = round(ctl * R.uniform(0.85, 1.25))
        st = R.choices(sts, weights=[5, 3, 4, 1, 1, 1])[0]
        out[d.isoformat()] = {"status": st, "status_code": 7, "vo2run": round(52 + f * 5 + R.uniform(-0.4, 0.4), 1), "vo2bike": round(50 + f * 4, 1),
                              "atl": atl, "ctl": ctl, "acwr": round(atl / ctl, 1), "fage": round(36 - f * 4, 1),
                              "lf_low": round(900 + f * 500), "lf_low_min": 700, "lf_low_max": 1500, "lf_high": round(900 + f * 600),
                              "lf_high_min": 850, "lf_high_max": 1650, "lf_ana": round(250 + f * 250), "lf_ana_min": 280, "lf_ana_max": 840,
                              "lf_fb": "BALANCED"}
    return out


def ranges():
    rng = {k: {} for k in ge.RANGE_KEYS}
    for d in days(START, TODAY):
        k, f = d.isoformat(), fitness(d)
        if d.weekday() in (0, 4):
            w = 74 - f * 3 + R.uniform(-0.6, 0.6)
            fat = 16 - f * 3 + R.uniform(-0.5, 0.5)
            rng["weight"][k] = round(w, 1); rng["fat"][k] = round(fat, 1); rng["bmi"][k] = round(w / 1.8 ** 2, 1)
            rng["fatkg"][k] = round(w * fat / 100, 1); rng["lean"][k] = round(w * (1 - fat / 100), 1)
            rng["muscle"][k] = round(w * 0.46, 1); rng["bone"][k] = 3.3; rng["water"][k] = round(60 + f * 2, 1)
        if d.weekday() == 6:
            rng["endur"][k] = round(6800 + f * 1500); rng["hill"][k] = round(55 + f * 20)
            lt = 270 - f * 30
            rng["lthr"][k] = LTHR; rng["ltpace"][k] = round(lt); rng["ltpwr"][k] = round(300 + f * 40)
        if d.day == 1:
            s = 1 - f * 0.08
            rng["pred"][k] = {"time5K": round(1260 * s), "time10K": round(2640 * s), "timeHalfMarathon": round(5880 * s), "timeMarathon": round(12600 * s)}
    return rng


def plan_and_events():
    items, wid = [], 1
    z2 = "Z2 130-148 bpm"
    for d in days(TODAY - dt.timedelta(days=60), TODAY + dt.timedelta(days=150)):
        wd = d.weekday()
        spec = {1: ("run", "Locker 45 min + 6x20 s", 2700, 9000), 3: ("run", "Schwelle 3x10 min", 3600, 11000), 6: ("run", "Langer Lauf 18 km", 5800, 18000),
                0: ("swim", "Technik 2000 m", 2700, 2000), 2: ("swim", "Intervall 10x100 m", 2700, 2500), 4: ("swim", "Ausdauer 3000 m", 3600, 3000),
                5: ("bike", "Grundlage 2:30 h", 9000, 70000)}.get(wd)
        if not spec:
            continue
        sp, name, dur, m = spec
        steps = [{"t": "Einlaufen", "end": "10 min", "tgt": "Z1 100-129 bpm", "note": "locker einrollen"},
                 {"rep": 3, "steps": [{"t": "Belastung", "end": "10 min", "tgt": "Z4 160-168 bpm", "note": "an der Schwelle"},
                                      {"t": "Erholung", "end": "2 min", "tgt": "Z1 100-129 bpm", "note": "Traben"}]},
                 {"t": "Auslaufen", "end": "10 min", "tgt": "Z1 100-129 bpm", "note": ""}] if "Schwelle" in name else \
                [{"t": "Belastung", "end": f"{m // 1000} km" if m >= 1000 else f"{m} m", "tgt": z2, "note": "gleichmäßig " + z2}]
        items.append({"id": wid, "d": d.isoformat(), "sp": sp, "name": name, "desc": "", "dur": dur, "m": m, "aid": None, "race": False, "steps": steps})
        wid += 1
    future = [(45, "Winterlauf Musterstadt", "Musterstadt", 15.0), (120, "Trail am Berg (K42)", "Bergdorf", 42.0),
              (200, "Triathlon Beispielsee (Olympisch)", "Beispielsee", 51.5), (250, "Ironman 70.3 Seeland", "Seeland", 113.0)]
    events = [{"d": (TODAY + dt.timedelta(days=n)).isoformat(), "name": nm, "loc": loc, "km": km, "primary": n == 250} for n, nm, loc, km in future]
    events += [{"d": (TODAY - dt.timedelta(days=k)).isoformat(), "name": nm, "loc": "Musterstadt", "km": km, "primary": False} for k, (nm, km) in RACES.items()]
    events.append({"d": (TODAY + dt.timedelta(days=330)).isoformat(), "name": "Langdistanz (Ziel)", "loc": None, "km": 226.0, "primary": False, "goal": True})
    events.sort(key=lambda e: e["d"])
    return {"from": (TODAY - dt.timedelta(days=60)).isoformat(), "to": (TODAY + dt.timedelta(days=150)).isoformat(), "items": items, "events": events}


def trainstat(acts):
    sd = {}
    for i, d in enumerate(days(TODAY - dt.timedelta(days=ge.STATUS_DAYS - 1), TODAY)):
        ctl = 800 + 40 * math.sin(i / 9)
        atl = ctl * (1 + 0.25 * math.sin(i / 3.5))
        st = "PRODUCTIVE" if i > 60 else "MAINTAINING" if i > 30 else "RECOVERY" if i > 24 else "PRODUCTIVE"
        sd[d.isoformat()] = {"st": st, "since": (TODAY - dt.timedelta(days=23)).isoformat(), "atl": round(atl), "ctl": round(ctl),
                             "lo": round(ctl * 0.8), "hi": round(ctl * 1.5), "acwr": round(atl / ctl, 1), "acwr_st": "OPTIMAL",
                             "vo2": round(56 + i / 84, 1), "lf": [1180, 700, 1500, 1420, 850, 1650, 520, 280, 840], "lf_fb": "BALANCED"}
    return ge.build_trainstat(sd, acts)


def sleep():
    nights, detail = [], {}
    for k in range(60, -1, -1):
        d = TODAY - dt.timedelta(days=k)
        if R.random() < 0.15:
            continue
        start = 22 * 60 + R.randint(-25, 50)
        dur = R.randint(390, 480)
        deep, rem, awake = round(dur * R.uniform(.17, .26)), round(dur * R.uniform(.19, .26)), R.randint(5, 25)
        n = {"d": d.isoformat(), "start": f"{start // 60 % 24:02d}:{start % 60:02d}", "end": f"{(start + dur + awake) // 60 % 24:02d}:{(start + dur + awake) % 60:02d}",
             "dur": dur, "deep": deep, "light": dur - deep - rem, "rem": rem, "awake": awake, "awakes": R.randint(0, 3),
             "score": R.randint(72, 92), "q": "GOOD", "need": 480, "hr": R.randint(46, 52), "rhr": R.randint(44, 49), "hrv": R.randint(58, 76),
             "hrv_st": "BALANCED", "resp": round(R.uniform(13, 15), 1), "spo2": R.randint(95, 98), "spo2min": R.randint(89, 93),
             "restless": R.randint(10, 35), "stress": R.randint(8, 16), "bb": R.randint(45, 75), "skin": round(R.uniform(-.4, .4), 1),
             "fb": "POSITIVE_RESTFUL", "opt": {"deep": [16, 33], "light": [30, 64], "rem": [21, 31]}}
        nights.append(n)
        if k <= 20:
            tot, t, lv = dur + awake, 0, []
            for i, l in enumerate(["light", "deep", "light", "deep", "rem", "light", "deep", "rem", "light", "awake", "light", "rem", "light", "rem"]):
                step = tot / 14 * R.uniform(.7, 1.3)
                lv.append([round(t, 1), round(min(tot, t + step), 1), l]); t += step
            hr = [[m, round(n["hr"] + 6 * math.exp(-m / 40) - 4 * math.sin(m / tot * math.pi) + R.uniform(-1.5, 1.5))] for m in range(0, tot, 2)]
            detail[d.isoformat()] = {"levels": lv, "hr": hr,
                                     "hrv": [[m, round(n["hrv"] + 8 * math.sin(m / tot * math.pi) + R.uniform(-9, 9))] for m in range(5, tot, 5)],
                                     "resp": [[m, round(n["resp"] + R.uniform(-1.2, 1.2), 1)] for m in range(0, tot, 2)],
                                     "spo2": [[m, R.randint(94, 99)] for m in range(0, tot, 5)],
                                     "bb": [[m, round(25 + n["bb"] * m / tot)] for m in range(0, tot, 3)],
                                     "stress": [[m, R.randint(4, 22)] for m in range(0, tot, 3)]}
    return {"nights": nights, "detail": detail}


def main(out=ROOT / "demo"):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    acts = activities()
    data = ge.build(acts, daily(), weekly(), ranges(), START, TODAY)
    data["meta"]["title"] = "Garmin Dashboard (Demo)"
    data["meta"]["source"] = "Demo-Daten (erfunden)"
    data["meta"]["body"] = {"kg": 72.0, "cm": 180}
    data["hrzones"] = [{"sp": sp, "method": "HR_MAX", "max": HFMAX, "rest": RHR0 - 3, "lthr": LTHR, "z": [92, 110, 129, 147, 166]}
                       for sp in ("DEFAULT", "RUNNING", "CYCLING")]
    data["trainstat"] = trainstat(acts)
    data["sleep"] = sleep()
    data["plan"] = plan_and_events()
    act_list = data.pop("activities")
    (out / "data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), "utf-8")
    (out / "activities.json").write_text(json.dumps({"generated_at": data["meta"]["generated_at"], "activities": act_list},
                                                    ensure_ascii=False, separators=(",", ":")), "utf-8")
    shutil.copy(ROOT / "index.html", out / "index.html")
    print(f"Demo-Daten: {len(acts)} Aktivitäten, {len(data['series'])} Kennlinien → {out}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
