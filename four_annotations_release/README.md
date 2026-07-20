# Color Reannotation Dataset

`annotations_all.csv` — Four annotators independently judged which of two
color swatches better matched the glaze color in original photographs.

## Columns

| Column | Description |
|--------|-------------|
| `sample_id` | Unique sample identifier |
| `final_hex` | Verified hex color (ground truth) |
| `final_color_family` | Color family label |
| `raw_color_1_hex` | First raw extracted hex color |
| `raw_color_2_hex` | Second raw extracted hex color |
| `annotator_id` | Anonymized annotator (A/B/C/D) |
| `annotation_mode` | `raw` (Color 1 vs 2) or `final` (Final vs other) |
| `raw_color_choice_closest_to_glaze` | `color1`, `color2`, `both`, or `neither` |
| `image_sufficient_for_color_judgment` | `yes` / `no` |