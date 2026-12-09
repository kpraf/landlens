"""EuroSAT download, transforms and train/val/test loaders.

The split is stratified and seeded, so every run (Colab or local) sees the
same tiles in train, val and test. The eval transform defined here is the one
the demo must reuse at inference time.
"""

from __future__ import annotations

from pathlib import Path

from sklearn.model_selection import train_test_split
from torch import Tensor
from torch.utils.data import DataLoader, Dataset
from torchvision import datasets, transforms

# Class order is the contract between training and serving: output index i
# always means CLASSES[i]. It matches torchvision's alphabetical folder order.
# Never reorder this list without retraining and re-exporting metrics.json.
CLASSES: list[str] = [
    "AnnualCrop",
    "Forest",
    "HerbaceousVegetation",
    "Highway",
    "Industrial",
    "Pasture",
    "PermanentCrop",
    "Residential",
    "River",
    "SeaLake",
]
NUM_CLASSES = len(CLASSES)

# EuroSAT tiles are 64x64. ResNet-18 was pretrained at 224x224, so upsampling
# keeps the pretrained filters at the scale they learned.
IMAGE_SIZE = 224
IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)

SEED = 42
VAL_FRACTION = 0.15
TEST_FRACTION = 0.15

DEFAULT_ROOT = Path(__file__).resolve().parent.parent / "data"


def train_transform() -> transforms.Compose:
    """Training transform: resize, random flips, normalize.

    Flips are safe for overhead imagery: a forest seen mirrored is still a forest.
    """
    return transforms.Compose(
        [
            transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
            transforms.RandomHorizontalFlip(),
            transforms.RandomVerticalFlip(),
            transforms.ToTensor(),
            transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
        ]
    )


def eval_transform() -> transforms.Compose:
    """Deterministic transform for val, test and the demo."""
    return transforms.Compose(
        [
            transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
            transforms.ToTensor(),
            transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
        ]
    )


class TransformedSubset(Dataset):
    """A view of some indices of a dataset, with its own transform.

    The base dataset is loaded once without a transform, so train and eval
    splits can each apply a different one.
    """

    def __init__(self, base: Dataset, indices: list[int], transform) -> None:
        self.base = base
        self.indices = indices
        self.transform = transform

    def __len__(self) -> int:
        return len(self.indices)

    def __getitem__(self, i: int) -> tuple[Tensor, int]:
        image, label = self.base[self.indices[i]]
        return self.transform(image), label


def load_eurosat(root: str | Path = DEFAULT_ROOT, download: bool = True) -> datasets.EuroSAT:
    """Download (if needed) and open the RGB EuroSAT dataset."""
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    dataset = datasets.EuroSAT(root=str(root), download=download)
    if list(dataset.classes) != CLASSES:
        raise RuntimeError(
            f"EuroSAT class order {dataset.classes} does not match CLASSES {CLASSES}"
        )
    return dataset


def split_indices(targets: list[int], seed: int = SEED) -> dict[str, list[int]]:
    """Stratified train/val/test split, so each class keeps its share in every split."""
    all_indices = list(range(len(targets)))
    holdout = VAL_FRACTION + TEST_FRACTION
    train_idx, rest_idx = train_test_split(
        all_indices, test_size=holdout, stratify=targets, random_state=seed
    )
    rest_targets = [targets[i] for i in rest_idx]
    val_idx, test_idx = train_test_split(
        rest_idx,
        test_size=TEST_FRACTION / holdout,
        stratify=rest_targets,
        random_state=seed,
    )
    return {"train": sorted(train_idx), "val": sorted(val_idx), "test": sorted(test_idx)}


def build_loaders(
    root: str | Path = DEFAULT_ROOT,
    batch_size: int = 64,
    num_workers: int = 2,
    seed: int = SEED,
    pin_memory: bool = False,
) -> dict[str, DataLoader]:
    """Return DataLoaders keyed by "train", "val" and "test"."""
    base = load_eurosat(root)
    splits = split_indices(list(base.targets), seed=seed)
    loaders: dict[str, DataLoader] = {}
    for name, indices in splits.items():
        is_train = name == "train"
        subset = TransformedSubset(
            base, indices, train_transform() if is_train else eval_transform()
        )
        loaders[name] = DataLoader(
            subset,
            batch_size=batch_size,
            shuffle=is_train,
            num_workers=num_workers,
            pin_memory=pin_memory,
            persistent_workers=num_workers > 0,
        )
    return loaders
