# Module 05 — Deploying Machine Learning Models

Homework 5 of DataTalksClub's Machine Learning Zoomcamp 2026: a pre-trained lead-scoring model served with FastAPI and packaged with Docker.

Official assignment: <https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2026/homework/05-deployment/homework.md>

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/), recent enough to install Python 3.11.15. Run `uv self update` if unsure.
- Docker, for Question 6.

The locked environment uses Python `3.11.15`, scikit-learn `1.7.2`, FastAPI `0.119.1`, and Uvicorn `0.38.0`.

## Setup

Every command in this README runs from inside `05-deployment/`, using this module's own environment rather than the repo root's:

```bash
deactivate          # only if the repo-root environment is active
cd 05-deployment
uv sync --locked
```

To stay in the repo root instead, prefix each command with `uv run --directory 05-deployment`. If a command fails, see [Troubleshooting](#troubleshooting).

Verify the model artifact:

```bash
sha256sum artifacts/pipeline.bin
# 1646bbdcd38d4f044da6b630c5b332c93a314245a8c21929011c42de51f629f1  artifacts/pipeline.bin
```

Run the smoke test and the unit tests:

```bash
uv run python smoke_test.py
uv run python -m unittest discover -s tests
```

The tests also check the graded checksum and the Q3/Q4 answers, so an accidental retrain or preprocessing change fails loudly.

## Question 1 — environment check

```bash
uv --version
```

Setup check; not graded.

## Question 2 — locked scikit-learn version

`pyproject.toml` and `uv.lock` pin `scikit-learn==1.7.2`.

**Answer: `1.7.2`**

## Question 3 — direct model inference

```bash
uv run python -m homework.q3
```

Loads `pipeline.bin`, fills in missing values, and prints the probability that the lead converts.

**Answer: `0.533`**

## Question 4 — serve the model

Start the API and leave it running:

```bash
uv run uvicorn predict:app --host 0.0.0.0 --port 9696
```

In a second terminal, also inside `05-deployment/`:

```bash
uv run python -m homework.q4
uv run python -m homework.health  # asserts the checksums match model_metadata.json
```

**Answer: `0.770`**

## Question 5 — Docker base image

The [Dockerfile](Dockerfile) builds from `python:3.11.15-slim-bookworm`.

**Answer: `python:3.11.15-slim-bookworm`**

## Question 6 — run the container

Stop the Question 4 server first; both use port 9696.

```bash
docker build -t zoomcamp-model:2026-hw5 .
docker run --rm -p 9696:9696 zoomcamp-model:2026-hw5
```

In a second terminal, also inside `05-deployment/`:

```bash
python q6_test.py
curl -s http://localhost:9696/health
```

`q6_test.py` needs only the standard library, so any Python 3 works. `/health` should return `"status": "ok"` and the `model_sha256` from `artifacts/model_metadata.json`.

**Answer: `0.770`**

## How it works

```text
JSON request
    ↓
Pydantic Lead model          lead_scoring/schemas.py
    ↓
normalize_record()           lead_scoring/features.py
    ↓
DictVectorizer
    ↓
LogisticRegression           artifacts/pipeline.bin
    ↓
predict_proba()              lead_scoring/scorer.py
    ↓
JSON response
```

## Project layout

```text
05-deployment/
├── artifacts/          frozen model files, graded by checksum
├── lead_scoring/       the application
├── homework/           assignment inputs and question scripts
├── tests/              unit and answer-regression tests
├── predict.py          entry point for `uvicorn predict:app`
├── smoke_test.py       run by the assignment's setup step
├── q6_test.py          run by Question 6, also copied into the image
├── Dockerfile
├── pyproject.toml
└── uv.lock
```

The three root scripts stay at the top level because the assignment runs them by those names.

- `artifacts/` — `pipeline.bin` (fitted `DictVectorizer → LogisticRegression`), `feature_defaults.json` (training-set medians for missing numerical values), and `model_metadata.json` (dataset and artifact checksums).
- `lead_scoring/` — `features.py` (feature schema and missing-value handling), `artifacts.py` (loading and checksums), `settings.py` (environment and `.env` settings), `scorer.py` (`LeadScorer`: raw lead → probability), `schemas.py` (API request and response models), `api.py` (FastAPI app), and `training.py` (retraining).
- `homework/` — `leads.py` (the leads from the assignment), `client.py` (standard-library API client), and the `q3`, `q4`, and `health` scripts.

## Configuration

Every setting has a default that matches the assignment, so nothing needs to be set. All variables are listed in [.env.example](.env.example).

| Variable        | Default                 | Purpose                             |
| --------------- | ----------------------- | ----------------------------------- |
| `ARTIFACTS_DIR` | `artifacts`             | Folder holding the model artifacts  |
| `API_URL`       | `http://localhost:9696` | Base URL the homework clients call  |
| `UVICORN_HOST`  | `0.0.0.0`               | Interface the Docker image binds to |
| `UVICORN_PORT`  | `9696`                  | Port the Docker image listens on    |

To override them, copy the example file and edit it:

```bash
cp .env.example .env
```

- The app, homework scripts, and tests read `ARTIFACTS_DIR` and `API_URL` from `.env` automatically. A real environment variable takes precedence.
- `.env` is parsed with the same rules as `uv run --env-file` (comments, quotes, `export`, `${VAR}`), so it means the same either way.
- `UVICORN_*` are read by uvicorn itself, so pass the file explicitly: `uv run --env-file .env uvicorn predict:app`, or `docker run --env-file .env -p 9696:9696 zoomcamp-model:2026-hw5`. Explicit `--host`/`--port` flags still win, so the Question 4 command is unaffected.
- `MODEL_PATH` from the course's reference code is no longer supported; the API refuses to start if it's set.
- `.env` is never copied into the Docker image.

## Retraining (optional)

`lead_scoring.training` rebuilds the three artifacts from `../data/course_lead_scoring_2026.csv`. A retrained pickle has a different hash from the graded one, so `--model` is required and should point outside `artifacts/`. Serve the result by pointing `ARTIFACTS_DIR` at that folder:

```bash
uv run python -m lead_scoring.training --model /tmp/hw5/pipeline.bin
ARTIFACTS_DIR=/tmp/hw5 uv run uvicorn predict:app --host 0.0.0.0 --port 9696
```

The tests check the graded checksum, so they fail while `ARTIFACTS_DIR` points at retrained artifacts.

## Troubleshooting

- **`No interpreter found for Python 3.11.15`** — uv is too old to download this Python. Run `uv self update`.
- **`ModuleNotFoundError: No module named 'homework'`** — the command ran outside `05-deployment/`. Run `cd 05-deployment` first, or use `uv run --directory 05-deployment …`.
- **`VIRTUAL_ENV=… does not match the project environment path`** — the repo-root environment is active. The warning is harmless; run `deactivate` to silence it.
- **`Connection refused`** from `homework.q4`, `homework.health`, or `q6_test.py` — the API isn't running. Start the Question 4 server or the Question 6 container first.
- **`address already in use`** (starting the Question 4 server) or **`port is already allocated`** (starting a container) — a container is already using port 9696. Stop it with `docker ps` and `docker stop <id>`.
- **Question 6 gives unexpected results** — on macOS, Docker can start the container while the Question 4 server still holds port 9696, and requests may reach either one. Stop the server first.
