import calendar
import hashlib
import json
from pathlib import Path
import re
import subprocess

import numpy as np
import pandas as pd

ROOT = Path(__file__).parent
STATES = {"IL":"17", "IN":"18", "IA":"19", "MI":"26", "MN":"27", "NE":"31", "OH":"39", "SD":"46"}
REPO = ROOT / "yields"
COMMIT = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()

def normalize_name(name):
    name = re.sub(r"\s+COUNTY$", "", name.upper().strip())
    name = re.sub(r"[^A-Z0-9]", "", name).replace("SAINT", "ST")
    return name

def calculate_weather_features(tmax, prcp):
    """Input is one row per county and one column per valid calendar day."""
    return {
        "mean_tmax_c": tmax.mean(axis=1),
        "heat_days_30c": (tmax >= 30).sum(axis=1),
        "precip_mm": prcp.sum(axis=1),
        "dry_days_lt1mm": (prcp < 1).sum(axis=1),
    }

def read_yields():
    source_files = []
    yield_rows = []
    counties = {}
    for state, fips in STATES.items():
        for path in sorted((REPO / f"data/states/{fips}/counties").glob("*/corn.json")):
            county = path.parent.name
            if int(county) >= 990 or int(county) == 0:
                continue
            raw = path.read_bytes()
            info = json.loads(raw)
            entries = [
                series for series in info["series"]
                if series.get("canonical") and series["short_desc"] == "CORN, GRAIN - YIELD, MEASURED IN BU / ACRE"
                and series["prodn_practice"] == "ALL PRODUCTION PRACTICES"
            ]
            if not entries:
                continue
            if len(entries) != 1:
                raise ValueError(f"Multiple canonical yield series for {path}")
            county_key = fips + county
            name = info["county"]["name"]
            counties[county_key] = (state, name)
            source_files.append(("yield",f"https://raw.githubusercontent.com/ProductOfAmerica/usda-county-yields/{COMMIT}/{path.relative_to(REPO)}",hashlib.sha256(raw).hexdigest()))
            for year, value in entries[0]["values"].items():
                if 1980 <= int(year) <= 2024 and isinstance(value, (float, int)) and value > 0:
                    yield_rows.append((county_key, state, name, int(year), value))
    return pd.DataFrame(yield_rows, columns=["fips","state","county","year","yield_bu_ac"]), counties, source_files

def load_weather(path, month, variable, expected_year, counties):
    raw = path.read_bytes()
    frame = pd.read_csv(path, header=None, dtype={1: str})
    if frame.shape[1] != 37 or set(frame[0]) != {"cty"} or set(frame[3]) != {expected_year} or set(frame[4]) != {month} or set(frame[5]) != {variable.upper()}:
        raise ValueError(f"Unexpected NOAA file format: {path.name}")
    state = frame[2].str.split(":", n=1).str[0]
    name = frame[2].str.split(":", n=1).str[1]
    frame["fips"] = state.map(STATES) + frame[1].str.zfill(5).str[-3:]
    frame["state"] = state
    frame["county"] = name
    frame = frame[frame.fips.isin(counties)].set_index("fips", verify_integrity=True).sort_index()
    differences = [
        (fips, name, counties[fips][1]) for fips, name in frame["county"].items()
        if normalize_name(name) != normalize_name(counties[fips][1])
    ]
    if differences:
        raise ValueError(f"NOAA/NASS county crosswalk disagrees: {differences}")
    days = calendar.monthrange(expected_year,month)[1]
    values = frame.loc[:, 6:5+days].apply(pd.to_numeric)
    values = values.where(values > -100)
    if variable == "prcp" and (values < 0).any().any():
        raise ValueError(f"Unexpected negative precipitation in {path}")
    sha = hashlib.sha256(raw).hexdigest()
    url = f"https://www.ncei.noaa.gov/data/nclimgrid-daily/access/averages/{expected_year}/{path.name}"
    return values, ("weather",url,sha)

def main():
    yields, counties, sources = read_yields()
    years = []
    for year in range(2000,2025):
        sections = []
        for month in (4,5,6,7):
            args = [(ROOT/"noaa"/f"{variable}-{year}{month:02d}-cty-scaled.csv", month, variable, year, counties) for variable in ("tmax","prcp")]
            (tmax,tmax_source), (prcp,prcp_source) = [load_weather(*item) for item in args]
            sources.extend((tmax_source,prcp_source))
            full = tmax.dropna().index.intersection(prcp.dropna().index)
            features = calculate_weather_features(tmax.loc[full],prcp.loc[full])
            sections.append(pd.DataFrame({f"m{month:02d}_{name}": val for name,val in features.items()}))
        primary_weather = pd.concat(sections[:3],axis=1,join="inner")
        years.append(primary_weather.join(sections[3],how="left").assign(year=year).reset_index())
    weather = pd.concat(years,ignore_index=True)
    data = ROOT.parent/"data"
    yields.to_csv(data/"yields.csv",index=False)
    weather.to_csv(data/"weather.csv",index=False,float_format="%.8f")
    pd.DataFrame(sources,columns=["source","url","sha256"]).to_csv(data/"raw_source_manifest.csv",index=False)
    print("USDA records", len(yields), "counties", yields.fips.nunique(), "NOAA county-years", len(weather), "county names verified", weather.fips.nunique())
    print(yields[yields.year.ge(2000)].merge(weather,on=["fips","year"],how="left",indicator=True)._merge.value_counts())

if __name__ == "__main__":
    main()
