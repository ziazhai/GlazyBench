"""Simple reference baseline for the property prediction benchmark.

This script is intentionally lightweight and dependency-free so it can be
shipped together with the public Hugging Face package.
"""

import argparse
import json
import math
from collections import Counter
from pathlib import Path


HF_ROOT = Path(__file__).resolve().parents[1]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Run a simple majority/mean baseline on the property prediction split."
    )
    parser.add_argument(
        "--hf-root",
        default=str(HF_ROOT),
        help="Path to the exported huggingface package root.",
    )
    parser.add_argument(
        "--output",
        help="Optional JSON output path for the evaluation summary.",
    )
    parser.add_argument(
        "--compact",
        action="store_true",
        help="Write compact JSON instead of pretty JSON.",
    )
    return parser.parse_args()


def load_json(path: Path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def dump_json(value, compact: bool):
    if compact:
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return json.dumps(value, ensure_ascii=False, indent=2)


def write_output(text: str, output_path: str | None):
    if output_path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return
    print(text)


def majority_label(samples, field_name: str):
    counter = Counter(sample[field_name] for sample in samples if sample.get(field_name) is not None)
    label, count = counter.most_common(1)[0]
    return label, count, sum(counter.values())


def evaluate_majority(samples, field_name: str, predicted_label: str):
    labeled = [sample for sample in samples if sample.get(field_name) is not None]
    correct = sum(1 for sample in labeled if sample[field_name] == predicted_label)
    total = len(labeled)
    accuracy = None if total == 0 else correct / total
    return {
        "predicted_label": predicted_label,
        "labeled_samples": total,
        "correct": correct,
        "accuracy": accuracy,
    }


def mean_rgb(samples):
    rgb_values = [sample["color_rgb"] for sample in samples if sample.get("color_rgb") is not None]
    channels = [0.0, 0.0, 0.0]
    for value in rgb_values:
        channels[0] += value["r"]
        channels[1] += value["g"]
        channels[2] += value["b"]
    count = len(rgb_values)
    return {
        "r": channels[0] / count,
        "g": channels[1] / count,
        "b": channels[2] / count,
    }


def evaluate_rgb_mean(samples, rgb_mean):
    labeled = [sample for sample in samples if sample.get("color_rgb") is not None]
    absolute_errors = []
    euclidean_distances = []
    for sample in labeled:
        target = sample["color_rgb"]
        delta_r = abs(target["r"] - rgb_mean["r"])
        delta_g = abs(target["g"] - rgb_mean["g"])
        delta_b = abs(target["b"] - rgb_mean["b"])
        absolute_errors.append((delta_r + delta_g + delta_b) / 3.0)
        euclidean_distances.append(
            math.sqrt(
                (target["r"] - rgb_mean["r"]) ** 2
                + (target["g"] - rgb_mean["g"]) ** 2
                + (target["b"] - rgb_mean["b"]) ** 2
            )
        )
    total = len(labeled)
    return {
        "predicted_mean_rgb": rgb_mean,
        "labeled_samples": total,
        "mean_absolute_error_per_channel": None if total == 0 else sum(absolute_errors) / total,
        "mean_euclidean_distance": None if total == 0 else sum(euclidean_distances) / total,
    }


def main():
    args = parse_args()
    hf_root = Path(args.hf_root)
    train_targets = load_json(hf_root / "property_prediction" / "train" / "targets.json")
    test_targets = load_json(hf_root / "property_prediction" / "test" / "targets.json")

    summary = {
        "benchmark": "property_prediction",
        "baseline": "majority_class_and_mean_rgb",
        "train_samples": len(train_targets),
        "test_samples": len(test_targets),
        "classification": {},
        "regression": {},
    }

    for field_name in ("transparency", "surface", "color_family"):
        label, count, labeled_total = majority_label(train_targets, field_name)
        summary["classification"][field_name] = {
            "train_majority_label": label,
            "train_majority_count": count,
            "train_labeled_samples": labeled_total,
            "test_metrics": evaluate_majority(test_targets, field_name, label),
        }

    rgb_mean = mean_rgb(train_targets)
    summary["regression"]["color_rgb"] = evaluate_rgb_mean(test_targets, rgb_mean)

    write_output(dump_json(summary, args.compact), args.output)


if __name__ == "__main__":
    main()