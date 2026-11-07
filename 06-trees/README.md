# Module 06 — Decision Trees and Ensemble Learning

The [homework notebook](./homework.ipynb) predicts car fuel efficiency in MPG using a decision tree, random forests and XGBoost. It uses the repository's copy of the [pinned 2026 dataset](../data/car_fuel_efficiency_2026.csv) and holds out the test split while comparing models on validation RMSE.

## Homework answers

| Question | Answer | Validation result or evidence |
| --- | --- | --- |
| 1. Decision tree root split | `model_year` | The split is at `1997.5`. |
| 2. Baseline random forest RMSE | `1.837` | Measured `1.833220` MPG. `1.837` is the closest listed option. |
| 3. Number of trees | `150` | Lowest validation RMSE at three decimal places (`1.769` MPG). |
| 4. Maximum tree depth | `10` | Lowest mean validation RMSE across the four forest sizes (`1.754392` MPG). |
| 5. Most important listed feature | `vehicle_weight` | Highest impurity-based importance among the four options (`0.203313`). |
| 6. XGBoost learning rate | `0.1` | `1.724810` MPG versus `1.826458` MPG for `0.3` at round 100. |

The notebook includes the full random forest sweeps and a chart comparing the two XGBoost learning curves. The saved outputs use scikit-learn `1.9.1` and XGBoost `3.4.1`.

## Run the notebook

Start JupyterLab from the repository root.

```bash
uv sync --locked
uv run jupyter lab 06-trees/homework.ipynb
```

[Official Module 06 homework](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2026/homework/06-trees/homework.md)
