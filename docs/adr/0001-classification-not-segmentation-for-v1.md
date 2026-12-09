# ADR 0001: Classification, not segmentation, for v1

## Status
Accepted (2026-12-09)

## Context
The DOST-ASTI role wants deep learning on remote-sensed data. Segmentation (U-Net outlining regions) is the more impressive demo, but the application deadline is 15 December 2026, six days out, and the same window has to also cover the full application package (CV, letter of intent, PDS, TOR, COEs, certs, application form).

Segmentation carries real schedule risk: labeled segmentation data needs more prep, training is slower, and debugging mask output eats time. Classification on EuroSAT is a known-good path that trains in minutes to a couple of hours and deploys cleanly.

## Decision
Ship a land-cover **classification** demo for v1 (EuroSAT + fine-tuned ResNet-18, Gradio on Hugging Face). Keep **segmentation** as the documented "next step" rather than a v1 goal.

## Consequences
- Lower risk of missing the deadline with nothing deployed.
- Still hits the core signal: neural network architecture, deep learning, remote-sensed data, deployment, visualization.
- The writeup frames segmentation as the planned extension, which also gives an interview talking point.
- Reversible after the deadline: the repo structure supports adding a segmentation path later without a rewrite.
