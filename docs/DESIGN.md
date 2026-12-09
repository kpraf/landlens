# Design direction

Lightweight by intent. The UI is a single-screen Gradio demo, not an app. The point is that the result reads clearly and looks deliberate, not that it has many screens.

> No reference screenshot given yet. If you drop one in `docs/design/` I will match it. Until then this is the default.

## Principles
- One screen, no scrolling to use it. Upload on the left, result on the right.
- The prediction is the hero. Big class name, big confidence number.
- Honest UI: always show confidence and the full probability list, never just the top label.
- Trust signals visible: overall accuracy and the confusion matrix sit below, so a viewer sees the model's real quality.

## Color tokens
Clean, map-adjacent palette with a single blue accent.

| Token | Hex | Use |
|---|---|---|
| `--bg` | `#F8FAFC` | page background |
| `--surface` | `#FFFFFF` | cards |
| `--ink` | `#0F172A` | primary text |
| `--muted` | `#475569` | secondary text |
| `--accent` | `#1E3A8A` | buttons, highlighted class, bars |
| `--accent-soft` | `#DBEAFE` | bar track, hover |
| `--good` | `#15803D` | high-confidence state |
| `--warn` | `#B45309` | low-confidence state |

Contrast check: `--ink` on `--bg` and `--surface` both pass AA (>7:1). White text on `--accent` #1E3A8A passes AA (>8:1). `--muted` on `--surface` passes AA 4.5:1.

Accent `#1E3A8A` is your brand blue, so the demo quietly reads as yours.

## Type
- System sans stack (Gradio default is fine).
- Scale: prediction class 32px bold, confidence 24px, section labels 14px uppercase tracked, body 16px.

## Layout
- **Desktop:** two columns. Left: image upload + predict button. Right: predicted class, confidence, probability bars. Full-width row below: accuracy stat + confusion matrix image.
- **Mobile:** single column, same order top to bottom. Upload, result, then metrics.

## Component patterns
- **Probability bars:** one row per class, label left, bar in `--accent` on `--accent-soft`, percentage right. Top class row filled, highlighted.
- **Confidence pill:** green `--good` at >=70%, amber `--warn` below, so low-confidence predictions look appropriately unsure.
- **Metrics panel:** static, from `metrics.json`. Big accuracy number + confusion matrix PNG. Caption names the test set and date.

## Reference-to-feature map

| Typical ML demo widget | LandLens equivalent |
|---|---|
| Image dropzone | EuroSAT tile upload |
| "Predict" button | runs inference on the tile |
| Label + score | predicted class + confidence pill |
| Score breakdown | 10-class probability bars |
| Model card / stats | accuracy + confusion matrix panel |
| Examples row | a few sample tiles per class for one-click try |
