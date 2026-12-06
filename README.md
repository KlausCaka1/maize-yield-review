# Budget-constrained review of county maize yield-shortfall forecasts

**Research reproducibility package | Manuscript preparation**

This repository accompanies a retrospective study of probabilistic county-level maize yield-shortfall forecasts and budget-constrained referral to simulated reviewers. The study examines future-year forecasts, geographic holdout and decision costs under alternative review assumptions. No actual human reviewer performance was measured.

## Study overview

| Item | Specification |
|---|---|
| Analysis panel | 15,200 county-years; 679 counties across eight US Corn Belt states |
| Evaluation period | 2012–2024; 13 harvest-year clusters |
| Primary outcome | Observed county yield at least 15% below a trend fitted only to prior yields |
| Primary issue date | 1 August, using April–June final historical weather data |
| Evaluation | Rolling-origin temporal and joint temporal/geographic holdout |
| Models | Historical frequency; logistic + weather; history-only boosting; boosting + weather |
| Review policies | Random; probability uncertainty; decision-boundary uncertainty; high shortfall probability; expected reviewer benefit |

## Reproduce the analysis

The original run recorded Python 3.13.18 and the principal scientific package versions in `results/audit/configuration.json`. Use Python 3.13 and the supplied requirements; the original transitive environment is not fully recorded. Commands below assume a shell at the repository root.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/verify_artifacts.py
python scripts/run_analysis.py
```

The analysis uses CPU and requires no network after environment installation. The original run reported 211 seconds before compression; runtime will vary. The runner writes `reproduced/Maize_Yield_Review_Results.zip` without modifying reference results. Alternatively, install JupyterLab (`python -m pip install jupyterlab`), open `analysis.ipynb` from the repository root and run all cells. The notebook writes the ZIP to the root by default unless `MAIZE_WORKDIR` is set.

## Repository map

| Path | Contents |
|---|---|
| `analysis.ipynb` | Complete, output-cleared notebook, reading frozen input files |
| `data/` | Exact verified input snapshots and raw-source lineage |
| `source/` | Reference extraction script and independent reconstruction instructions |
| `results/figures_pdf/` | Six main figures and two supplementary figures (vector PDF) |
| `results/tables_csv/` | Five main tables and sixteen supplementary tables |
| `results/audit/` | Analysis panel, predictions, split memberships, referrals, configuration and checksums |
| `results/README.txt` | Original study methods, limitations, and output mapping |
| `scripts/` | Offline analysis runner and artifact verification |
| `docs/PRE_RELEASE.md` | Publication checklist and packaging limitations |

## Main results and interpretation

In the joint temporal/geographic holdout (7,410 county-years, 889 events), weather-informed boosting achieved average precision 0.1246 and Brier score 0.1208. Historical frequency achieved 0.1224 and 0.1081, respectively. These results do not establish superiority of weather-informed boosting. At a nominal 10% review budget (actual 9.91%), the assumed reference reviewer and probability-uncertainty policy yielded a modeled cost of 67.46 per 100 issued forecasts versus 74.60 without review. Costs are relative false-positive-alert units, not monetary values. Simulated review benefits are conditional on reviewer and cost assumptions.

For complete results, uncertainty intervals and sensitivity analyses, see `results/README.txt` and the tables below.

| Manuscript topic | Figure | Table(s) |
|---|---|---|
| Study panel | [F01](results/figures_pdf/F01_panel_coverage.pdf) | [T01](results/tables_csv/T01_study_panel.csv) |
| Forecast skill and calibration | [F02](results/figures_pdf/F02_forecast_skill_calibration.pdf) | [T02](results/tables_csv/T02_forecast_benchmark.csv) |
| Matched-budget routing | [F03](results/figures_pdf/F03_routing_budget_tradeoffs.pdf) | [T03](results/tables_csv/T03_matched_budget_routing.csv) |
| Reviewer scenarios | [F04](results/figures_pdf/F04_reviewer_scenario_costs.pdf) | [T04](results/tables_csv/T04_reviewer_scenarios.csv), [T05](results/tables_csv/T05_paired_policy_contrasts.csv) |
| Geographic workloads and sensitivity | [F05](results/figures_pdf/F05_state_referral_workload.pdf), [F06](results/figures_pdf/F06_target_and_cost_sensitivity.pdf) | [Supplementary tables](results/tables_csv/) |
| Grouped perturbation and issue-date sensitivity | [S01](results/figures_pdf/S01_grouped_permutation.pdf), [S02](results/figures_pdf/S02_issue_date_sensitivity.pdf) | [Supplementary tables](results/tables_csv/) |

## Data sources and limitations

See [data provenance](data/README.md) and the [original methods and audit notes](results/README.txt). Final retrospective data do not establish historical operational performance. The bootstrap resamples harvest years conditional on fitted predictions; only 13 test-year clusters are available. The geographic protocol assumes prior local yield histories are available at prediction time. Reviewer accuracy, time and workload are not empirically measured; review budgets count cases. The July-weather timing analysis is exploratory. The outcome is a yield anomaly rather than causal attribution to climate.

## Citation and release status

This is a prepared repository package, not a published GitHub or DOI release. Complete `CITATION.cff.example` and rename it to `CITATION.cff` with verified author details. Add an approved license before public distribution, and follow the [pre-release checklist](docs/PRE_RELEASE.md). The supplied results were checksum-verified; the repackaged analysis has not yet been rerun end-to-end. No journal acceptance is implied.
