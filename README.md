# GLAZE Bench GitHub Package

GlazyBench is a benchmark for ceramic glaze property prediction and image generation.

This repository is a trimmed, GitHub-friendly release that preserves the canonical benchmark metadata and lightweight reference code while omitting large bundled assets.

Paper: GlazyBench: A Benchmark for Ceramic Glaze Property Prediction and Image Generation

Paper link: https://arxiv.org/abs/2605.06641

Full dataset: https://huggingface.co/datasets/AlpachinoNLP/GlazyBench

License: CC BY-NC-SA 4.0

## At a glance

- Task areas: glaze property prediction and conditional image generation
- Package type: metadata-only GitHub release
- Full asset host: Hugging Face dataset repository
- Included here: canonical JSON splits, benchmark metadata, and simple baselines
- Excluded here: bundled images, raw HTML pages, and source-record artifacts

## Navigation

| Section | What it contains |
| --- | --- |
| [README](#glaze-bench-github-package) | Project overview, release scope, links, and usage notes |
| [Property prediction benchmark](#1-property-prediction-benchmark) | Canonical train/test metadata for property prediction |
| [Image generation metadata benchmark](#2-image-generation-metadata-benchmark) | Metadata-only split for conditional image generation |
| [Baselines](baselines/README.md) | Lightweight reference scripts and example commands |
| [Architecture](ARCHITECTURE.md) | Directory layout and package design decisions |
| [License](LICENSE.md) | CC BY-NC-SA 4.0 release terms |
| [Notice](NOTICE.md) | Attribution language and AI-use restrictions |

## Why this repository exists

This package makes the benchmark easy to browse, clone, and cite on GitHub without requiring users to download the full asset bundle first.

It keeps the canonical dataset structure and executable reference scripts while removing the largest assets:

- image files under `image_generation/*/images/`
- raw source pages under `raw_html/`
- supplemental source bundles under `source_records/`
- source-bundle tooling that depends on the removed files

The result is a metadata-only package that is much smaller and easier to publish in a normal GitHub repository.

This package is publicly downloadable, but it is not a commercially permissive open-data release. It follows the upstream Glazy non-commercial and share-alike requirements.

## Included contents

- `property_prediction/`: canonical fixed train/test split for property prediction.
- `image_generation/`: metadata-only train/test split for conditional image generation.
- `baselines/`: lightweight executable reference scripts.
- `ARCHITECTURE.md`: package layout and usage notes.
- `LICENSE.md`: dataset license summary.
- `NOTICE.md`: attribution and AI-use restrictions.

## What is preserved

### 1. Property prediction benchmark

Canonical source: `data/`

Tasks:

- `transparency`: 4-class classification
  - Labels: `Opaque`, `Semi-opaque`, `Translucent`, `Transparent`
- `surface`: 9-class classification
  - Labels: `Glossy`, `Semi-glossy`, `Satin`, `Satin-matte`, `Matte`, `Semi-matte`, `Smooth Matte`, `Dry Matte`, `Stony Matte`
- `color_family`: 9-class classification
  - Labels: `Black`, `Blue`, `Gray`, `Green`, `Orange`, `Purple`, `Red`, `White`, `Yellow`
- `color_rgb`: RGB regression target derived from the canonical target file

Current canonical split sizes:

- Train: 16,781 examples
- Test: 4,903 examples

### 2. Image generation metadata benchmark

Canonical source: `image_gen/`

This trimmed package preserves the image-generation JSON side only:

- `metadata.json`
- `recipes.json`
- `targets.json`
- `sample_ids.json`
- `dataset_statistics.json`

Current canonical split sizes:

- Train: 4,490 examples
- Test: 443 examples

The `metadata.json` entries still keep `image_path` values for traceability, but the actual image files are intentionally not bundled in this GitHub package.

## What is excluded

- all image binaries
- all raw HTML pages
- all merged source-record artifacts
- the `tools/read_source_record.py` helper, because it depends on the removed source bundle

## How to use

Run the included baselines from this folder:

```bash
python baselines/property_prediction_baseline.py
python baselines/image_generation_baseline.py
```

See `baselines/README.md` for details.

## Project structure

See `ARCHITECTURE.md` for the full directory layout and a short explanation of each part.

## License and attribution

This repository is released under the same family of terms required by the Glazy community content policy:

- Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (`CC BY-NC-SA 4.0`)
- attribution to Glazy and the original contributors is required
- commercial use is not permitted without a separate Glazy license
- adapted datasets and similar redistributions must remain under the same license

Recommended attribution text:

`Data from Glazy.org (CC BY-NC-SA 4.0). Contributors retain copyright.`

See `LICENSE.md` and `NOTICE.md` for the release terms used by this package.

## Publication note

This package is organized for public release under a non-commercial share-alike license. Non-commercial academic research and open-science experimentation are allowed under the stated terms. Commercial AI training, fine-tuning, testing for commercial deployment, or incorporation into proprietary datasets requires a separate license from Glazy via `info@glazy.org`.