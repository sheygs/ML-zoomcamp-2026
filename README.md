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

## Repository structure

```text
.
├── 01-intro/
│   ├── README.md
│   └── homework.ipynb
├── 02-regression/
│   ├── README.md
│   └── homework.ipynb
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

New module folders will be added as the course progresses rather than keeping empty directories in the repository.

## Running the notebooks

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install the current dependencies and start JupyterLab:

```bash
pip install -r requirements.txt
jupyter lab
```

## Data

The current homework notebooks load the pinned **2026 Car Fuel Efficiency** dataset directly from the official DataTalksClub repository, so the dataset is not duplicated in this repository.

Dependencies and repository structure will be extended as later modules introduce additional tools.

## Disclaimer

These are my personal solutions created while working through ML Zoomcamp. For the official material, assignments, and submission instructions, use the DataTalksClub course repository and course platform.
