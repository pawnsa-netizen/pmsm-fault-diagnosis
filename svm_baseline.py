"""Fit a class-weighted RBF SVM and evaluate the selected model once on test."""
import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score,
                             balanced_accuracy_score, classification_report, f1_score)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from dataset import DATA, LABELS, get_splits


def scores(y, predictions):
    return {
        "accuracy": accuracy_score(y, predictions),
        "balanced_accuracy": balanced_accuracy_score(y, predictions),
        "macro_f1": f1_score(y, predictions, average="macro"),
    }


def run(data, output):
    (X_train, y_train), (X_val, y_val), (X_test, y_test) = get_splits(data)
    candidates = []
    for c in (1, 10, 100):
        for gamma in (0.01, 0.1, 1):
            model = make_pipeline(StandardScaler(), SVC(C=c, gamma=gamma, class_weight="balanced"))
            model.fit(X_train, y_train)
            macro_f1 = f1_score(y_val, model.predict(X_val), average="macro")
            candidates.append((macro_f1, c, gamma, model))
    validation_score, c, gamma, model = max(candidates, key=lambda item: item[0])
    predictions = model.predict(X_test)
    dummy = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
    results = {
        "split_sizes": {"train": len(y_train), "validation": len(y_val), "test": len(y_test)},
        "model": {"C": c, "gamma": gamma, "kernel": "rbf", "class_weight": "balanced"},
        "validation_macro_f1": validation_score,
        "test": scores(y_test, predictions),
        "majority_class_test": scores(y_test, dummy.predict(X_test)),
        "per_class_test": classification_report(
            y_test, predictions, target_names=LABELS, output_dict=True, zero_division=0
        ),
    }
    output.mkdir(parents=True, exist_ok=True)
    (output / "svm_metrics.json").write_text(json.dumps(results, indent=2) + "\n")
    fig, ax = plt.subplots(figsize=(7.2, 6))
    ConfusionMatrixDisplay.from_predictions(
        y_test, predictions, display_labels=LABELS, cmap="Blues", colorbar=False, ax=ax
    )
    ax.set_title("Class-weighted SVM | held-out rows", loc="left", pad=14)
    fig.tight_layout()
    fig.savefig(output / "svm_confusion.png", dpi=170)
    plt.close(fig)
    print(json.dumps({k: v for k, v in results.items() if k != "per_class_test"}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=Path("results"))
    args = parser.parse_args()
    run(args.data, args.output)
