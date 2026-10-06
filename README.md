# Machine Learning Zoomcamp 2026

My coursework, homework solutions, and projects for the **DataTalks.Club Machine Learning Zoomcamp 2026** cohort.

This repository follows the structure of the official 2026 cohort while keeping my own solutions organised module by module.

- Course repository: https://github.com/DataTalksClub/machine-learning-zoomcamp
- 2026 cohort: https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/cohorts/2026

## Progress

| Module | Topic | Status |
| --- | --- | --- |
| 01 | [Introduction to Machine Learning](./01-intro/) | ✅ Completed |
| 02 | [Machine Learning for Regression](./02-regression/) | ✅ Completed |
| 03 | Machine Learning for Classification | ⬜ Upcoming |
| 04 | Evaluation Metrics for Classification | ⬜ Upcoming |
| 05 | Deploying Machine Learning Models | ⬜ Upcoming |
| 06 | Decision Trees and Ensemble Learning | ⬜ Upcoming |
| Midterm | Midterm Project | ⬜ Upcoming |
| 08 | Neural Networks and Deep Learning | ⬜ Upcoming |
| 09 | Serverless Deep Learning | ⬜ Upcoming |
| 10 | Kubernetes and TensorFlow Serving | ⬜ Upcoming |
| Capstone 1 | Capstone Project | ⬜ Upcoming |
| Capstone 2 | Capstone Project | ⬜ Upcoming |

## Running the notebooks

This repository uses [uv](https://docs.astral.sh/uv/) for Python environment and dependency management.

After installing `uv`, set up the project environment and dependencies:

```bash
uv sync
```

This creates the project virtual environment at `.venv` and generates `uv.lock` if it does not already exist.

Start JupyterLab with:

```bash
uv run jupyter lab
```

There is no need to activate the virtual environment manually when using `uv run`.

Project dependencies are declared in `pyproject.toml`. The generated `uv.lock` file should be committed so the same resolved dependency versions can be reproduced across machines.

## Data

The current homework notebooks load the pinned **2026 Car Fuel Efficiency** dataset directly from the official DataTalksClub repository, so the dataset is not duplicated in this repository.

Dependencies will be extended as later modules introduce additional tools.

## Disclaimer

These are my personal solutions created while working through ML Zoomcamp. For the official material, assignments, and submission instructions, use the DataTalksClub course repository and course platform.
