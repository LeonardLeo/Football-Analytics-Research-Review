# Football Analytics Research Review

Predicting a league table before the first match of the season is a different problem from explaining why a team finished where it did. The statistics available to the analyst change as the season progresses, and the evaluation needs to reflect that distinction.

This review examines football prediction and performance research, with a particular focus on the choice of target, the timing of inputs and the interpretation of reported model results.

## What the published results show

![Recalculated league-table errors and class-level recall from the published football experiments](docs/figures/research-results.jpg)

The main paper, [Sports Analytics for Football League Table and Player Performance Prediction](https://doi.org/10.1109/IISA50023.2020.9284352) by Chazan-Pantzalis and Tjortjis (2020), compares match prediction and league points estimation across four European competitions.

I used the results in Tables 1–4 to compare the classifier with the highest match accuracy against the classifier with the smallest league points RMSE.

| League | Highest match accuracy | Lowest points RMSE |
| --- | --- | --- |
| Premier League | Polynomial SVM (57%) | Polynomial SVM (11.0) |
| La Liga | RBF SVM (51%) | Polynomial SVM (9.0) |
| Serie A | Naive Bayes (53%) | Decision Tree (11.3) |
| Ligue 1 | Random Forest (45%) | Polynomial SVM (17.3) |

The same model leads on both measures in only one league. These are comparisons of the authors' published test results, not a new model-selection exercise.

### Where league-table predictions go wrong

The polynomial SVM's published La Liga standings in Figure 2 give an opportunity to examine the distribution of errors. I matched predicted and actual points by club rather than comparing teams at the same predicted rank.

| Actual finishing position | Mean signed error (predicted minus actual points) |
| --- | ---: |
| 1–5 | −2.8 |
| 6–10 | +1.6 |
| 11–15 | +7.6 |
| 16–20 | +14.8 |

The recalculated RMSE is 8.96 points, consistent with the rounded value of 9 reported in the paper. The mean absolute error is 7.10 points.

The errors suggest a compression of team performance, with the strongest clubs underestimated and the weakest overestimated. The predicted table also contains 1,136 total points compared with 1,030 in the actual table. In a 380-match league using three points for a win and one for a draw, those totals would imply four and 110 draws respectively, assuming no points adjustments and a consistent simulated schedule. This arithmetic is consistent with the authors' observation that the model seldom predicts draws; it is not an independently observed match count.

### Match prediction after ten matchdays

Figure 3 presents a separate in-season experiment. Its confusion matrix contains 203 correct classifications out of 280, giving 72.5% accuracy. The figure also reports a mean score of approximately 70.4%, which should not be confused with the accuracy computed from the displayed matrix.

| Published label | Support | Recall | Precision |
| --- | ---: | ---: | ---: |
| -1 | 76 | 38.2% | 72.5% |
| 0 | 79 | 78.5% | 59.0% |
| 1 | 125 | 89.6% | 83.0% |

I retain the published numeric labels rather than assume an encoding. The in-season experiment has a different information cutoff and test sample from the pre-season forecast, so the two accuracy figures are not a controlled comparison.

## Research design and feature availability

![Information cutoffs for pre-season forecasts, in-season forecasts and retrospective analysis](docs/figures/forecast-design.jpg)

The [evidence matrix](data/evidence_matrix.csv) records five research questions, their units of analysis, feature timing, evaluation methods and methodological implications. Four questions come from the 2020 paper. The fifth comes from [Modric et al. (2021)](https://doi.org/10.3390/app11188765), a study of running performance in 20 Champions League group matches, with 244 player-match cases.

The latter study links running measurements collected during matches with team outcomes. That can inform retrospective performance analysis but does not establish pre-match forecasting ability. Multiple player observations can share the same team outcome, so the unit of inference matters.

The central defender experiment in the 2020 paper raises a related issue. Its 59-player sample uses same-season statistics to explain ratings, including features from the same provider as the target. A high fitted R-squared does not establish future predictive validity. Independent player or season holdouts and an examination of rating construction would strengthen a forecasting interpretation.

## Applying the review

The [evaluation protocol](docs/evaluation-protocol.md) sets out a practical approach to pre-season and in-season forecasts, including promotion coverage, chronological tuning, baselines and class-level measures.

The [European Top Five Leagues analysis](https://github.com/LeonardLeo/Analysing-Europes-Top-5-Leagues-and-Highlighting-Key-Performance-Indicators-for-Success) implements a separate chronological next-season experiment for returning clubs. It is not a full-table forecast and does not reproduce the models reviewed here. The [comparative literature matrix](https://github.com/LeonardLeo/Comparative-Machine-Learning-Literature-Review) records methods and evaluation measures across a broader set of studies.

## Reproduce the secondary calculations

```bash
python -m pip install -r requirements-analysis.txt
python -m unittest -v test_research_review
python source_inventory.py
python research_review.py
```

The [transcribed numerical inputs](data/published_results.json) identify the source paper and contain the values needed for the calculations. The [recorded summary](docs/research-summary.json) contains the derived results. The scripts generate the summary and both figures under `results/`.

The document inventory counts eight PDF files, seven distinct PDF contents and one duplicate group. The structured review focuses on two verified publications, not all of the archived documents. This is a targeted critical review rather than a systematic literature review or an independent replication.

## References

1. Chazan-Pantzalis, V., and Tjortjis, C. (2020). *Sports Analytics for Football League Table and Player Performance Prediction*. IISA 2020. [DOI](https://doi.org/10.1109/IISA50023.2020.9284352) · [Author-hosted paper](https://ihu.edu.gr/tjortjis/Sports%20Analytics%20for%20Football%20League%20Table%20and%20Player%20Performance%20Prediction%20CR.pdf).
2. Modric, T., et al. (2021). *Analysis of Running Performance in the Offensive and Defensive Phases of the Game: Is It Associated with the Team Achievement in the UEFA Champions League?* Applied Sciences, 11(18), 8765. [DOI](https://doi.org/10.3390/app11188765).
