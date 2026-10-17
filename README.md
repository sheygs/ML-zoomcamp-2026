# Machine Learning Zoomcamp 2026

My coursework, homework solutions, and projects for the **DataTalks.Club Machine Learning Zoomcamp 2026** cohort.

This repository follows the structure of the official 2026 cohort while keeping my own solutions organised module by module.

- Course repository: <https://github.com/DataTalksClub/machine-learning-zoomcamp>
- 2026 cohort: <https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/cohorts/2026>

## Progress

| Module     | Topic                                                            | Status       |
| ---------- | ---------------------------------------------------------------- | ------------ |
| 01         | [Introduction to Machine Learning](./01-intro/)                  | ✅ Completed |
| 02         | [Machine Learning for Regression](./02-regression/)              | ✅ Completed |
| 03         | [Machine Learning for Classification](./03-classification)       | ✅ Completed |
| 03         | [Machine Learning for Classification](./03-classification)       | ✅ Completed |
| 04         | [Evaluation Metrics for Classification](./04-evaluation-metrics) | ✅ Completed |
| 05         | Deploying Machine Learning Models                                | ⬜ Upcoming  |
| 06         | Decision Trees and Ensemble Learning                             | ⬜ Upcoming  |
| Midterm    | Midterm Project                                                  | ⬜ Upcoming  |
| 08         | Neural Networks and Deep Learning                                | ⬜ Upcoming  |
| 09         | Serverless Deep Learning                                         | ⬜ Upcoming  |
| 10         | Kubernetes and TensorFlow Serving                                | ⬜ Upcoming  |
| Capstone 1 | Capstone Project                                                 | ⬜ Upcoming  |
| Capstone 2 | Capstone Project                                                 | ⬜ Upcoming  |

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

## Linting and formatting

[Ruff](https://docs.astral.sh/ruff/) checks and formats Python files and the code cells in Jupyter notebooks (`.ipynb`) directly. The development tools are installed by `uv sync`, and their versions are recorded in `uv.lock`.

Run the checks from the repository root:

```bash
uv run ruff check .
uv run ruff format --check .
```

Apply automatic lint fixes and formatting:

```bash
uv run ruff check --fix .
uv run ruff format .
```

The rules cover common Python errors, unused names, import order, potential bugs, and Python 3.11 upgrades. Imports may appear later within notebook cells. Ruff edits code cells while preserving Markdown, outputs, and notebook metadata; it does not execute the notebooks.

Install the Git hook once per clone to run these tools automatically on staged Python files and notebooks before committing:

```bash
uv run pre-commit install
```

To check all tracked files with the hooks:

```bash
uv run pre-commit run --all-files
```

If a hook changes a file, review and stage the changes before committing again. The hooks use the same locked Ruff version as the command-line tools. GitHub Actions checks linting and formatting on pushes and pull requests without applying fixes.

For notebook reproducibility, also restart the kernel and run all cells in order. As reusable analysis code grows, move it into Python modules where it can be tested independently. Notebook outputs are retained here as part of the homework solutions.

## Data

The homework notebooks load the **2026 Car Fuel Efficiency** dataset from [`data/car_fuel_efficiency_2026.csv`](./data/car_fuel_efficiency_2026.csv). Both notebooks share this local copy and can run without downloading the dataset.

Source: [official DataTalksClub CSV](https://raw.githubusercontent.com/DataTalksClub/machine-learning-zoomcamp/main/cohorts/2026/data/car_fuel_efficiency_2026.csv).

Dependencies will be extended as later modules introduce additional tools.

## Disclaimer

These are my personal solutions created while working through ML Zoomcamp. For the official material, assignments, and submission instructions, use the DataTalksClub course repository and course platform.
