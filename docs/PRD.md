# PRD (original brief)

> Note: `docs/ARCHITECTURE.md`, `docs/DESIGN.md` and the ADRs are the current source of truth. Where they differ from this brief, follow them. This file records the starting intent.

## Why
Kester is applying for the DOST-ASTI Project Technical Specialist I (Junior AI Engineer) role on the PROPEL project, Computer Software Division. The job's core is deep learning on geospatial and remote-sensed data. He needs one fast, deployed portfolio project that proves exactly that skill before the 15 Dec 2026 deadline.

## What
A web demo that classifies land cover in a satellite image tile using a deep learning model, with the model's quality shown honestly (accuracy, confusion matrix).

## Who uses it
Anyone with the link, mainly the hiring panel and interviewers. No accounts, public read-only.

## Must have (v1)
- Fine-tuned deep learning model on open remote-sensed data (EuroSAT, Sentinel-2).
- Public deployed demo: upload a tile, get class + confidence.
- Visible evaluation metrics.
- Clean repo and a short technical writeup.

## Out of scope (v1)
- Segmentation, multi-tile scenes, multispectral bands, user accounts, monitoring over time. All deferred.

## Constraints
- Deadline 15 Dec 2026; also build the application package in the same window.
- No local GPU; train on Colab.
- Public portfolio repo at `kpraf/landlens`.
