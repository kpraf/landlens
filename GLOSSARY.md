# Glossary

Plain-language terms for LandLens. No implementation details.

- **LandLens**: the project. A web demo that looks at a satellite image tile and names the land cover in it.
- **Land cover**: what is physically on a patch of ground (forest, river, crops, buildings, etc). Different from land use, which is about purpose.
- **Tile**: one small square satellite image. In this project every tile is a fixed-size patch, not a whole map.
- **EuroSAT**: the open dataset we train on. About 27,000 labeled Sentinel-2 tiles across 10 land-cover classes.
- **Sentinel-2**: a European earth-observation satellite pair. It takes the images EuroSAT is made from.
- **Remote-sensed data**: data captured from a distance, here from satellites, rather than measured on the ground.
- **Class**: one of the 10 land-cover labels the model can choose from (AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, SeaLake).
- **Classification**: the task of sorting a tile into exactly one class.
- **Transfer learning**: starting from a model already trained on millions of general images, then teaching it our specific tiles. Faster and needs less data than training from zero.
- **ResNet-18**: the pretrained model we fine-tune. A compact, well-known image network.
- **Fine-tune**: continue training a pretrained model on our data so it adapts to tiles.
- **Confidence**: how sure the model is about its top guess, as a percentage.
- **Confusion matrix**: a grid showing which classes the model mixes up with which. Rows are the true class, columns are the predicted class.
- **Inference**: running the trained model on a new tile to get a prediction. No learning happens.
- **Demo / Space**: the public web page (Hugging Face Space) where anyone can upload a tile and see the prediction.
- **Gradio**: the Python library that builds the demo's web interface.
- **Checkpoint**: the saved file of a trained model's weights.
