# Football Analytics Research Review

A critical examination of methods for predicting football team and player performance, with particular attention to prediction horizons, feature availability and the transferability of models between leagues.

## Research synthesis

The central reviewed study, *Sports Analytics for Football League Table and Player Performance Prediction*, investigates two related but distinct problems: long-term team performance and the attributes associated with central-defender performance. The source review describes regression-based approaches to league-table prediction and player evaluation, alongside a classification approach to season performance.

| Research question | Methodological consideration | Implication for further analysis |
| --- | --- | --- |
| Can historical data predict next-season team performance? | Features must be available before the season starts; promotion and relegation change the observed population. | Evaluate chronologically, including newly promoted teams. |
| Can a model generalise across leagues? | Competition size, scoring environment and team strength differ. | Report league-specific errors and a held-out-league experiment. |
| Can player attributes explain central-defender performance? | The target definition and role-dependent features determine what the model measures. | Separate player assessment from team outcomes. |
| Can match outcomes inform league predictions? | Draws are a distinct outcome, and repeated matches introduce dependence. | Evaluate draws separately and preserve time ordering. |

These are methodological observations from the retained review, not newly reproduced experimental results. Reported outcomes from the original papers belong to their authors. The review identifies limitations around newly promoted teams, prediction of draws, league differences and unobserved factors such as injuries or squad rotation.

## Source inventory

```bash
python source_inventory.py
```

The [verified inventory](https://github.com/LeonardLeo/Football-Analytics-Research-Review/actions/runs/47792584259) identified eight PDF files, seven distinct PDF contents and one duplicate-content group. The count includes review material as well as source publications; it is not a count of independently reviewed studies.

## Related analysis

The [European Top Five Leagues performance analysis](https://github.com/LeonardLeo/Analysing-Europes-Top-5-Leagues-and-Highlighting-Key-Performance-Indicators-for-Success) explores team-season performance indicators and league-relative comparisons. Its same-season associations are descriptive, not evidence of next-season predictive accuracy.

The [comparative literature matrix](https://github.com/LeonardLeo/Comparative-Machine-Learning-Literature-Review) provides a broader structured comparison of recorded study methods and evaluation measures.
