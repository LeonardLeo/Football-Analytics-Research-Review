# Evaluation protocol for football forecasting

## Define the prediction before selecting features

| Task | Decision time | Unit | Target |
| --- | --- | --- | --- |
| Pre-season team forecast | Before the first league match | Club-season | Final points per game, rank or improvement |
| Pre-match forecast | Before each fixture | Match | Home win, draw or away win |
| In-season forecast | Fixed matchday or fixture cutoff | Club or match | Remaining points or future outcomes |
| Retrospective performance study | After the observed period | Player, match or club | Association with a recorded outcome |

Record the timestamp or season for every input. Reject features observed after the cutoff. In-season features must be recomputed at that cutoff, not taken from end-of-season aggregates.

## Validation design

1. Order seasons chronologically and reserve the latest season or seasons for evaluation.
2. Select features, fit preprocessing and tune model parameters using earlier rolling validation folds only.
3. Keep all records belonging to a target match or season on the same side of each chronological split. For player analyses, decide whether the goal is transfer to unseen players, clubs or seasons, and group the split accordingly.
4. Compare with a historical league mean, previous-season persistence for returning clubs and an explicitly documented baseline for promoted clubs. Include promoted teams in the evaluation population when claiming a full league forecast.
5. For transfer between competitions, hold out an entire league and report the distinct training and test populations. Do not use held-out league outcomes for tuning.

## Reporting

- Match outcomes: accuracy, macro F1, per-class recall, confusion matrix and, when probabilities exist, multiclass log loss and calibration.
- Team points: MAE, RMSE, signed error and error by actual finishing-position band. Check the aggregate points implied by the simulated match outcomes.
- League positions: rank error, rank correlation and competition-relevant outcomes such as qualification or relegation, with tie rules documented.
- Population coverage: returning and promoted clubs, missing features and excluded fixtures. State the number of observations per group.
- Uncertainty: preserve match and team dependence when constructing intervals; do not treat every player-match observation as independent by default.

The protocol is a methodological proposal arising from the reviewed work, not a claim that every step has been implemented in the companion analysis. The existing returning-team experiment can be inspected in the [European league repository](https://github.com/LeonardLeo/Analysing-Europes-Top-5-Leagues-and-Highlighting-Key-Performance-Indicators-for-Success).
