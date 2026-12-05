# Module 08 — Neural Networks and Deep Learning

The [homework notebook](./homework.ipynb) trains a small PyTorch CNN to classify curly and straight hair. It follows the frozen 2026 reference setup: a checksummed dataset archive, fixed train and held-out evaluation splits, seed 42, deterministic CPU execution, and pinned `torch==2.9.0`, `torchvision==0.24.0`, `numpy==2.3.3` and `Pillow==11.3.0`. The model trains for 10 epochs on plain images and then 10 more on augmented images, and both phases are scored on the same untouched evaluation split.

[Official Module 08 homework](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2026/homework/08-deep-learning/homework.md)

## Answers

| Question | Answer |
| -------- | ------ |
| Q1 — loss | `nn.BCEWithLogitsLoss()` |
| Q2 — trainable parameters | `20073473` |
| Q3 — median baseline train accuracy | `0.81` |
| Q4 — std of baseline train loss (`ddof=0`) | `0.139` |
| Q5 — mean augmented evaluation loss | `0.575` |
| Q6 — mean augmented evaluation accuracy, epochs 6–10 | `0.72` |

The run's histories are saved in [`history_baseline.json`](./history_baseline.json) and [`history_augmented.json`](./history_augmented.json). Both files are byte-for-byte identical to the output of the course's `reference_train.py` run on the same pinned versions.

## Run the notebook

This module has its own environment, separate from the repository root, because it pins the reference PyTorch versions. From the repository root:

```bash
cd 08-deep-learning
uv sync --locked
uv run jupyter lab homework.ipynb
```

The first cell downloads `data.zip` (about 100 MB), checks its SHA-256 and extracts it into `data/`. Both are git-ignored. A full run takes about six minutes on two CPU cores.

`uv.lock` resolves `torch` from PyPI. On macOS that is the CPU build. On Linux it is the CUDA build, which is a much larger download, but the notebook still runs everything on the CPU, which is what the grading baseline uses.

## Notes on reproducibility

- Every random generator is seeded before the datasets, loaders, model and optimizer are created. Deterministic algorithms are forced, and PyTorch uses two CPU threads, as in `reference_train.py`.
- The augmented phase reuses the same model and optimizer, so it continues from the baseline weights and momentum. Its training loader gets its own generator seeded with `SEED + 1`, also as in the reference script.
- Creating a `DataLoader` iterator draws a seed from PyTorch's global random generator, even when the loader doesn't shuffle. An extra one shifts every later random augmentation, so the Question 1 sanity check reads evaluation images from the dataset directly.
