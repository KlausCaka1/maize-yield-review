Budget-constrained review of county maize yield-shortfall forecasts
=================================================================

Journal target: Computers and Electronics in Agriculture.
Manuscript precedent: Zachow et al. (2025), 10.1016/j.compag.2025.110965.

A county-season is a shortfall when USDA NASS corn-grain yield is at least 15%
below a county linear trend extrapolated using at least eight observed years
in the preceding fifteen calendar years. The 10% and 20% outcomes are
sensitivity analyses. This is a county yield anomaly, with no causal
attribution to climate. The 1 August issue uses April–June final historical
NOAA data, leaving July as a latency buffer. These are retrospective final
data and do not reconstruct historical releases or prove operational
real-time performance. All outcomes and local-history baselines use only
strictly earlier years to fit a given county trend or prior. Prior local
yield history is assumed available in a new state at inference.

County yield: USDA NASS Quick Stats, https://www.nass.usda.gov/Quick_Stats/.
Canonical county survey corn grain yield, BU/ACRE, all production practices,
1980–2024. The compact snapshot was derived from the ProductOfAmerica
public-domain NASS mirror at commit 9aac7d9d76921af42d94a828d3460da9c0a12a07.
Noncounty aggregates and unavailable values are excluded. Both irrigated
and rainfed operations can contribute to the county aggregate.
Weather: NOAA NCEI nClimGrid-Daily v1, https://doi.org/10.25921/c4gt-r169.
Used county area averages for each variable and month, 2000–2024. NOAA state
designations were mapped from the county labels to FIPS, retaining the
three-digit county suffix and verifying county names against USDA data.
An exploratory timing check added after the first backtest compares 1 August
with 10 August and adds July weather. The issue-date check reuses the same
test cases and does not change primary routing. Final July weather is again
used retrospectively.
Monthly feature groups contain mean daily maximum temperature, the count of
days with Tmax >= 30 C, April–July monthly precipitation totals, and the count of
days with precipitation < 1 mm. Full daily coverage was required for each
variable-month. See audit/raw_source_manifest.csv for exact raw source URLs
and checksums, and the notebook for the extraction and feature formulas.

Rolling-origin tests cover 2012–2024. Model refits and logistic probability
calibration use earlier years only. The last three prior seasons supply
calibration. The joint protocol holds out a two-state block from both
training and calibration, then assembles forecasts for the whole annual
cohort from four geographically held-out fits. This is a retrospective
pooled assessment across the eight study states. Model choice for the routing
experiment and policy designs were set before this analysis. Four predictor
comparators include a historical event rate with Beta(1,9) smoothing, a
regularized logistic model, and two histogram-gradient boosting models.

Every annual batch refers floor(budget * N) cases. The review queue is formed
from probabilities alone. Random-policy rates and losses average 50 matched
random allocations. Automated decisions use p >= 1/(C_FN + 1). The principal
relative false-negative cost is 5, with 2 and 10 examined in sensitivity.
The benefit policy scores expected automated cost less expected review cost
under an assumed baseline reviewer with sensitivity 0.80 and specificity
0.85. It fills the full quota, including negative-benefit cases if needed.
Review simulations compare perfect, reference, weaker (0.65/0.75),
difficulty/shared-error and uninformative reviewers. The shared-error model
starts at error probabilities 0.18/0.12 for events/non-events, adds 0.20 near
the cost-sensitive decision boundary and 0.20 on cases where the model
errs. Expected confusion counts can be fractional. These scenarios do not
measure human accuracy, skill, time, or trust. The quota counts cases and
does not measure minutes of work. Positive changes in cost indicate worse
performance. The cost unit is a single false-positive alert; none of the
costs are monetary estimates.

Forecast intervals resample complete test years; policy intervals use paired
year resamples of the same annual cohorts. Models are not refitted inside
the bootstrap. There are 13 test-year clusters. Treat intervals as
conditional on these backtest forecasts and the study design. Subgroup
results are descriptive; county inclusion depends on reported yield and
available prior history. The grouped perturbation is predictive model
reliance and does not identify agricultural causes.

Manuscript outputs
------------------
Study area and target: F01_panel_coverage.pdf and T01_study_panel.csv.
Forecast accuracy: F02_forecast_skill_calibration.pdf and T02_forecast_benchmark.csv.
Routing: F03_routing_budget_tradeoffs.pdf and T03_matched_budget_routing.csv.
Reviewer sensitivity: F04_reviewer_scenario_costs.pdf and T04/T05.
Geographic differences and robustness: F05_state_referral_workload.pdf,
F06_target_and_cost_sensitivity.pdf, S01_grouped_permutation.pdf, S02_issue_date_sensitivity.pdf and S01–S16 CSVs.
The audit folder records the panel, per-case cross-fit probabilities and
actual/fractional allocations, split membership, raw input lineage and
configuration. Text files use UTF-8. CSV.gz files are gzip-compressed CSVs.

Run summary
-----------
Study panel: 15,200 county-years, 679 counties.
Seconds before compression: 211.0.

Held-out-state forecast comparison
                 model    n  events  average_precision    brier
        County history 7410     889           0.122434 0.108109
    Logistic + weather 7410     889           0.124918 0.122469
Boosting, history only 7410     889           0.118241 0.118701
    Boosting + weather 7410     889           0.124587 0.120830

Joint holdout, nominal 10% review budget (reviewers simulated)
                    scenario                        policy  actual_review_rate  baseline_cost_per_100_issued  system_cost_per_100_issued
Difficulty and shared errors Decision-boundary uncertainty            0.099055                     74.601889                   72.617274
          Reference reviewer Decision-boundary uncertainty            0.099055                     74.601889                   68.172065
Difficulty and shared errors     Expected reviewer benefit            0.099055                     74.601889                   72.419433
          Reference reviewer     Expected reviewer benefit            0.099055                     74.601889                   67.896086
Difficulty and shared errors    High shortfall probability            0.099055                     74.601889                   71.142240
          Reference reviewer    High shortfall probability            0.099055                     74.601889                   67.763833
Difficulty and shared errors       Probability uncertainty            0.099055                     74.601889                   70.886370
          Reference reviewer       Probability uncertainty            0.099055                     74.601889                   67.464238
Difficulty and shared errors                        Random            0.099055                     74.601889                   71.931973
          Reference reviewer                        Random            0.099055                     74.601889                   69.756599
