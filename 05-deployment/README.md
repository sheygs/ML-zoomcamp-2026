# Module 05 — Deploying Machine Learning Models

Homework solution for **Module 5: Deploying Machine Learning Models** of DataTalksClub's Machine Learning Zoomcamp 2026.

This module moves beyond notebooks and packages a trained lead-scoring model as a small production-style service.

## What this module covers

- reproducible Python environments with `uv`
- loading a serialized Scikit-learn model with `pickle`
- consistent preprocessing at inference time
- probability prediction with `predict_proba`
- serving a model with FastAPI and Uvicorn
- health checks and artifact checksums
- containerizing the service with Docker
- verifying that local and containerized inference are identical

## Runtime

Homework 5 uses its own frozen environment:

- Python `3.11.15`
- Scikit-learn `1.7.2`
- FastAPI `0.119.1`
- Uvicorn `0.38.0`

Run commands from this directory so `uv` uses this module's `pyproject.toml` and `uv.lock`.

## Setup

```bash
cd 05-deployment
uv sync --locked
```

Verify the model artifact:

```bash
sha256sum pipeline.bin
```

Expected:

```text
1646bbdcd38d4f044da6b630c5b332c93a314245a8c21929011c42de51f629f1  pipeline.bin
```

Run the deterministic smoke test:

```bash
uv run python smoke_test.py
```

## Question 1 — environment check

```bash
uv --version
```

This is a setup check and is not graded.

## Question 2 — locked Scikit-learn version

The reference environment pins:

```text
scikit-learn==1.7.2
```

**Answer: `1.7.2`**

## Question 3 — direct model inference

```bash
uv run python q3_test.py
```

The script loads `pipeline.bin`, normalizes the input record, calls `predict_proba`, and returns the probability of the positive class.

**Answer: `0.533`**

## Question 4 — serve the model

Start the API:

```bash
uv run uvicorn predict:app --host 0.0.0.0 --port 9696
```

In another terminal:

```bash
uv run python q4_test.py
```

Expected probability:

**Answer: `0.770`**

Check health:

```bash
uv run python health_test.py
```

## Question 5 — Docker base image

The Dockerfile uses:

```text
python:3.11.15-slim-bookworm
```

**Answer: `python:3.11.15-slim-bookworm`**

## Question 6 — run the container

```bash
docker build -t zoomcamp-model:2026-hw5 .
docker run --rm -p 9696:9696 zoomcamp-model:2026-hw5
```

Then:

```bash
python q6_test.py
```

The container uses the same model and API, so the result matches Question 4.

**Answer: `0.770`**

## How the application works

```text
JSON request
    ↓
Pydantic Lead model
    ↓
normalize_record()
    ↓
DictVectorizer
    ↓
LogisticRegression
    ↓
predict_proba()
    ↓
JSON response
```

### `model.py`

Defines the accepted features and centralizes preprocessing. Missing categorical values become `"NA"`; missing numerical values use the training-set medians stored in `feature_defaults.json`.

### `pipeline.bin`

Contains a fitted Scikit-learn pipeline:

```text
DictVectorizer → LogisticRegression
```

Serializing both parts together preserves the exact feature mapping used at training time.

### `predict.py`

Loads the model once at application startup and exposes:

- `GET /health`
- `POST /predict`

### `pyproject.toml` and `uv.lock`

The project file declares direct dependencies, while `uv.lock` records the exact resolved dependency graph. `uv sync --locked` guarantees that the locked environment is used.

### `Dockerfile`

The container pins Python and uv, installs locked dependencies, copies the model and serving code, exposes port `9696`, and starts Uvicorn.

## Files

- `.python-version`
- `pyproject.toml`
- `uv.lock`
- `pipeline.bin`
- `feature_defaults.json`
- `model_metadata.json`
- `model.py`
- `predict.py`
- `q3_test.py`
- `q4_test.py`
- `q6_test.py`
- `health_test.py`
- `smoke_test.py`
- `train.py`
- `Dockerfile`

## Answers

| Question | Answer |
| --- | --- |
| Q1 | Local uv check; not graded |
| Q2 | `1.7.2` |
| Q3 | `0.533` |
| Q4 | `0.770` |
| Q5 | `python:3.11.15-slim-bookworm` |
| Q6 | `0.770` |

## Official assignment

https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2026/homework/05-deployment/homework.md
