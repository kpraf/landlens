# Architecture

> This doc and the ADRs win over the original PRD. If they disagree, follow the latest decision here.

## What this is

LandLens is a small, self-contained deep learning project: train a land-cover classifier on open satellite tiles, then serve it as a public web demo. It is a portfolio piece built to evidence geospatial deep learning for the DOST-ASTI Junior AI Engineer role.

It is deliberately not a web app with users, accounts or a database. There is no login and no stored user data.

## System shape

Two phases, separated on purpose:

1. **Train (offline, in Colab):** download EuroSAT, fine-tune ResNet-18, evaluate, export a checkpoint and metrics.
2. **Serve (online, Hugging Face Space):** load the exported checkpoint, take an uploaded tile, return the predicted class, the confidence, and a small metrics view.

```
EuroSAT (Sentinel-2)  ->  train.py (Colab GPU)  ->  model.pt + metrics.json
                                                          |
                                                          v
                                   app.py (Gradio)  <-  checkpoint in repo / HF
                                          |
                                          v
                              Public demo: upload tile -> class + confidence
```

The checkpoint is the single artifact that crosses from training to serving. Everything upstream (dataset, training loop) is re-runnable; everything downstream (demo) only reads the checkpoint.

## Stack

| Layer | Choice | Why |
|---|---|---|
| Language | Python 3.11 | Standard for ML, what the role uses |
| DL framework | PyTorch | Most asked-for in AI job posts; the upskill target |
| Model | torchvision ResNet-18, pretrained | Compact, fast to fine-tune, easy to defend |
| Dataset | EuroSAT (RGB) | Open, labeled, benchmarked; no labeling work |
| Training | Google Colab (free GPU) | No local GPU; reproducible notebook |
| Metrics | scikit-learn | Confusion matrix, per-class report |
| Demo UI | Gradio | Fastest path to a public ML demo |
| Hosting | Hugging Face Spaces | Free, public URL, nothing to self-host |
| Repo | GitHub (public), `kpraf/landlens` | Portfolio visibility |

## Repo layout

```
landlens/
  README.md
  CLAUDE.md
  GLOSSARY.md
  requirements.txt
  app.py                 # Gradio demo (loads model.pt, serves predictions)
  src/
    data.py              # download + transforms + loaders
    model.py             # build ResNet-18, swap final layer to 10 classes
    train.py             # fine-tune loop, saves model.pt
    evaluate.py          # confusion matrix + per-class report -> metrics.json
  notebooks/
    train_colab.ipynb    # one-click Colab training
  models/
    model.pt             # trained checkpoint (committed or pulled from HF)
    metrics.json         # accuracy + confusion matrix for the demo panel
  docs/
    PRD.md ARCHITECTURE.md DESIGN.md MILESTONES.md
    adr/ design/
```

## Data model

No database. The only structured data:

- **Label set**: the 10 EuroSAT classes, fixed, in a known order. The order is the contract between `train.py` and `app.py`: index i always means the same class on both sides.
- **metrics.json**: `{ accuracy, per_class: {class: {precision, recall, f1}}, confusion_matrix: [[...]], classes: [...] }`. Written by `evaluate.py`, read by `app.py`.

Invariants:
- The class order in `metrics.json.classes` must match the model's output order. Never reorder one without the other.
- `model.pt` and `metrics.json` are always from the same training run. Export them together.

## Inference flow

1. User uploads an image on the Space.
2. `app.py` applies the same transforms used in training (resize, normalize).
3. Model returns 10 scores; softmax gives probabilities.
4. UI shows the top class, its confidence, and the full probability bar list.
5. A static panel shows overall accuracy and the confusion matrix from `metrics.json`.

## Auth and security

- None needed. Public read-only demo, no accounts, no secrets in the repo.
- No user uploads are stored. A tile is processed in memory for one prediction.
- No `.env` required. If an HF token is ever used for pushing the model, it stays in HF Space secrets, never in git.

## Data safety

- Dataset is open and redistributable (EuroSAT, MIT-style terms; cite the paper in README).
- No personal data anywhere in the project.

## Later (deferred, not in v1)

- Semantic segmentation (U-Net) so the model outlines regions instead of labeling a whole tile. This is the headline "next step" in the writeup.
- Multi-tile / full-scene inference with a map view.
- Multispectral bands beyond RGB (EuroSAT has 13 bands).
- Model monitoring over time (drift, periodic re-eval), which maps to the role's "performance monitoring through time" bullet.
