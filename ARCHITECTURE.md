# Package Architecture

This package is designed as a small GitHub-ready benchmark export.

## Directory tree

```text
github_glazybench/
├── README.md
├── ARCHITECTURE.md
├── LICENSE.md
├── NOTICE.md
├── baselines/
│   ├── README.md
│   ├── property_prediction_baseline.py
│   └── image_generation_baseline.py
├── property_prediction/
│   ├── README.md
│   ├── test_ids.json
│   ├── train/
│   │   ├── metadata.json
│   │   ├── recipes.json
│   │   └── targets.json
│   └── test/
│       ├── metadata.json
│       ├── recipes.json
│       └── targets.json
└── image_generation/
    ├── README.md
    ├── dataset_statistics.json
    ├── train/
    │   ├── metadata.json
    │   ├── recipes.json
    │   ├── sample_ids.json
    │   └── targets.json
    └── test/
        ├── metadata.json
        ├── recipes.json
        ├── sample_ids.json
        └── targets.json
```

## Design choices

- `property_prediction/` is kept intact because it is already compact and directly usable.
- `image_generation/` is kept as metadata-only so downstream users can inspect conditioning signals and sample identities without downloading image assets.
- `baselines/` stays in the package so users can verify the JSON layout immediately after cloning.
- `LICENSE.md` and `NOTICE.md` are placed at the root so public redistribution terms are explicit on GitHub.
- `raw_html/`, `source_records/`, and image binaries are removed because they dominate package size and are not required for baseline loading.

## Expected use cases

- Share the benchmark schema and canonical train/test splits on GitHub.
- Let downstream users build loaders around the JSON files.
- Provide quick sanity-check baselines without shipping the full research repository.

## Limitations

- This package does not include image files.
- `image_generation/metadata.json` may point to image paths that are not present in this trimmed export.
- This package does not include the supplemental source-side provenance bundle.
- This package is public but non-commercial; it is not equivalent to a commercially permissive open-data release.
