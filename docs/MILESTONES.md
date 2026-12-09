# Milestones

Build order for the 6-day window. Deadline to submit the DOST-ASTI application: **15 Dec 2026**. Target to submit: **14 Dec**, leaving the 15th as buffer.

Each milestone has a "Done when" that can be checked.

## M0: Setup (Dec 10)
- [ ] Repo cloned to `C:\Projects\landlens`, docs in place
- [ ] `requirements.txt` + Colab notebook skeleton
- [ ] `src/data.py` downloads EuroSAT and builds train/val/test loaders
- [ ] `src/model.py` builds ResNet-18 with a 10-class head
- **Done when:** a Colab cell loads one batch of tiles and the model does a forward pass without error.

## M1: Train + evaluate (Dec 10 to 11)
- [ ] `src/train.py` fine-tunes and saves `models/model.pt`
- [ ] `src/evaluate.py` writes `models/metrics.json` (accuracy, per-class, confusion matrix) + confusion matrix PNG
- [ ] Test accuracy recorded (EuroSAT RGB with ResNet-18 transfer learning typically lands high; record the real number, do not assume)
- **Done when:** `model.pt` and `metrics.json` exist from one run, and the real test accuracy is written down for the CV bullet.

## M2: Deploy demo (Dec 12)
- [ ] `app.py`: upload a tile, show class + confidence pill + probability bars
- [ ] Metrics panel renders accuracy + confusion matrix from `metrics.json`
- [ ] A few example tiles for one-click try
- [ ] Pushed to a public Hugging Face Space, link works on mobile
- **Done when:** the public Space URL classifies an uploaded tile correctly end to end.

## M3: Docs + diagram (Dec 13)
- [ ] `README.md`: what it is, the result number, the live link, how to run, dataset citation
- [ ] Short technical writeup: problem, data, model, results, next step (segmentation)
- [ ] One systems diagram (architecture or data flow) via the system-diagrams skill, in `docs/diagrams/`
- **Done when:** the repo reads cleanly top to bottom and the live link + accuracy are visible in the README.

## M4: Application package (Dec 14)
- [ ] CV tailored to the JD (your resume section order and statistical bullets), LandLens result + thesis featured
- [ ] Letter of intent to Ms. Joanna G. Syjuco, short, in your voice, no em dashes
- [ ] Checklist gathered: PDS, Diploma + TOR, COEs, training certs, all as PDFs with proper file names
- [ ] Application form accomplished (link in the posting)
- **Done when:** letter of intent emailed to elmer@asti.dost.gov.ph, cc alexandra.solidum@asti.dost.gov.ph and careers@asti.dost.gov.ph, with all attachments and the form submitted.

## Buffer (Dec 15)
- [ ] Anything that slipped. Confirm the email sent and the form shows submitted.

## Deferred (post-deadline, not now)
- Semantic segmentation (U-Net)
- Full-scene / multi-tile inference with a map
- Multispectral bands (beyond RGB)
- Performance monitoring over time
