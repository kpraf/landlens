"""ResNet-18 with its final layer swapped for a 10-class land-cover head."""

from __future__ import annotations

import torch
from torch import nn
from torchvision import models

from src.data import NUM_CLASSES


def build_model(num_classes: int = NUM_CLASSES, pretrained: bool = True) -> nn.Module:
    """Build ResNet-18, ImageNet-pretrained by default, with a new classifier head.

    Only the last fully connected layer is replaced; every other layer keeps
    its pretrained weights and is fine-tuned from there.
    """
    weights = models.ResNet18_Weights.DEFAULT if pretrained else None
    model = models.resnet18(weights=weights)
    model.fc = nn.Linear(model.fc.in_features, num_classes)
    return model


def get_device() -> torch.device:
    """CUDA on Colab, CPU everywhere else."""
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")
