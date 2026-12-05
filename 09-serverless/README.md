# Module 09 — Serverless Deep Learning

The frozen hair-type classifier from Module 08, served as an ONNX model behind an AWS Lambda handler and run locally in the Lambda container image. The model, its external weights file and the sample image are pinned by SHA-256 in [`asset_manifest.json`](./asset_manifest.json).

[Official Module 09 homework](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2026/homework/09-serverless/homework.md)

## Answers

| Question | Answer |
| -------- | ------ |
| Q1 — ONNX output node name | `output` |
| Q2 — target size | `200x200` |
| Q3 — `tensor[0, 0, 0, 0]` of the sample | _pending: run the notebook_ |
| Q4 — local ONNX output | _pending: run the notebook_ |
| Q5 — Lambda base image | `public.ecr.aws/lambda/python:3.13` |
| Q6 — container `straight_probability` | _pending: same value as Q4_ |

### The model returns a logit

The homework calls the output "the probability of the `straight` class", but the exported graph ends in a `Gemm` (linear) layer with no `Sigmoid` (shape-handling nodes left out):

```text
Conv -> Relu -> MaxPool -> Reshape -> Gemm -> Relu -> Gemm
```

Like the Module 08 model, it returns a logit, and values outside `[0, 1]` are normal. `sigmoid(output)` is the actual probability. The handler's `straight = value >= 0.5` therefore means a probability of about 0.62. The Q4 and Q6 answers are still the raw value, because that is what the reference code and the grader compute. The notebook shows both.

## Setup

This module has its own Python 3.13 environment, matching the Lambda runtime, with the same `numpy`, `onnxruntime` and `Pillow` pins as `requirements-lambda.txt`. From the repository root:

```bash
cd 09-serverless
uv sync --locked
uv run python download_assets.py
```

`download_assets.py` downloads the model, its `.onnx.data` file and `sample.jpeg`, and checks all three against the manifest. Files that are already present are re-checked, not re-downloaded. All three are git-ignored.

## Questions 1–4: notebook

```bash
uv run jupyter lab homework.ipynb
```

The notebook reads the checksummed local `sample.jpeg` through the handler's own `download_image` function using a `file://` URL. It gets the same pixels as downloading the URL, without a second download.

## Lambda handler

```bash
uv run python smoke_test.py                    # downloads the sample URL
uv run python -m unittest discover -s tests    # offline, uses sample.jpeg
```

The tests check the asset checksums, the graph interface, the preprocessing, and that direct and API Gateway events give the same response.

## Questions 5–6: container

The [Dockerfile](./Dockerfile) builds from `public.ecr.aws/lambda/python:3.13`, pinned by digest. Run `download_assets.py` first so the model files exist in this folder, then:

```bash
docker build -t mlzoomcamp-2026-serverless .
docker run --rm -p 9000:8080 mlzoomcamp-2026-serverless
```

In a second terminal:

```bash
python invoke_container.py
```

`invoke_container.py` uses only the standard library. It prints the full Lambda response and `straight_probability` rounded to three decimals. That value should equal the Q4 answer, because the container runs the same handler, model and pinned libraries on the CPU.

## Files

| File | Source |
| ---- | ------ |
| `lambda_function.py`, `smoke_test.py`, `Dockerfile`, `requirements-lambda.txt`, `asset_manifest.json` | Course files, unchanged except for Ruff import formatting |
| `download_assets.py` | Downloads and verifies the assets |
| `invoke_container.py` | Standard-library client for the running container |
| `homework.ipynb` | Questions 1–6 |
| `tests/test_lambda.py` | Offline checks for the assets, preprocessing and handler |
