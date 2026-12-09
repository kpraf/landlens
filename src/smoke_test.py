"""M0 check: load one batch of EuroSAT tiles and run a forward pass.

Run with `python -m src.smoke_test` from the repo root, or call run() from
the Colab notebook.
"""

from __future__ import annotations

import torch

from src.data import CLASSES, NUM_CLASSES, build_loaders
from src.model import build_model, get_device


def run(batch_size: int = 32, num_workers: int = 2) -> None:
    device = get_device()
    loaders = build_loaders(
        batch_size=batch_size,
        num_workers=num_workers,
        pin_memory=device.type == "cuda",
    )
    for name, loader in loaders.items():
        print(f"{name:>5}: {len(loader.dataset):>6} tiles, {len(loader):>4} batches")

    images, labels = next(iter(loaders["train"]))
    print(f"batch images {tuple(images.shape)}, labels {tuple(labels.shape)}")

    model = build_model().to(device).eval()
    with torch.no_grad():
        logits = model(images.to(device))

    expected = (images.shape[0], NUM_CLASSES)
    if tuple(logits.shape) != expected:
        raise AssertionError(f"logits shape {tuple(logits.shape)}, expected {expected}")

    first = CLASSES[labels[0].item()]
    print(f"logits {tuple(logits.shape)} on {device}; first tile label: {first}")
    print("M0 smoke test passed: one batch loaded and forward pass ran.")


if __name__ == "__main__":
    run()
