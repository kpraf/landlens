# LandLens

Land-cover classification on satellite tiles. Upload a Sentinel-2 image patch and the model names what is on the ground (forest, crops, river, residential, and six more) with a confidence score.

**Status:** in development (started Dec 2026). Built as a geospatial deep learning portfolio project.

**Live demo:** _(Hugging Face Space link goes here once deployed)_

## What it does
A ResNet-18 fine-tuned on the EuroSAT dataset classifies a tile into one of 10 land-cover classes, served through a Gradio web demo with a confidence breakdown and the model's accuracy and confusion matrix on display.

## Stack
Python, PyTorch, torchvision, scikit-learn, Gradio. Trained on Google Colab, hosted on Hugging Face Spaces.

## Run locally
```bash
pip install -r requirements.txt
python app.py        # serves the demo if models/model.pt exists
```
Training is in `notebooks/train_colab.ipynb` (Colab, free GPU).

## Docs
- `docs/ARCHITECTURE.md` - system shape, stack, data model
- `docs/DESIGN.md` - UI direction and tokens
- `docs/MILESTONES.md` - build plan
- `docs/adr/` - key decisions
- `GLOSSARY.md` - terms

## Dataset
EuroSAT: Helber et al., "EuroSAT: A Novel Dataset and Deep Learning Benchmark for Land Use and Land Cover Classification," IEEE JSTARS, 2019. Sentinel-2 imagery, open data.

## Next step
Semantic segmentation (U-Net) to outline land-cover regions within a scene, instead of one label per tile.
