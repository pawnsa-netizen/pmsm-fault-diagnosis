"""Load the course CSV and make deterministic, duplicate-aware splits."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.preprocessing import MinMaxScaler, StandardScaler

FEATURES = ("Ia", "Ib", "VDC", "IDC", "T1", "T2", "T3", "VD")
LABELS = tuple(f"F{i}" for i in range(9))
DATA = Path(__file__).resolve().parent / "data" / "PMSM_dataset_CSV.csv"


def read_data(path=DATA):
    frame = pd.read_csv(path)
    features = frame.loc[:, list(FEATURES)].apply(pd.to_numeric)
    labels = frame["FDD"].map({name: i for i, name in enumerate(LABELS)})
    if labels.isna().any() or set(labels) != set(range(len(LABELS))):
        raise ValueError("Expected all nine FDD labels, F0 through F8.")
    if not np.isfinite(features.to_numpy()).all():
        raise ValueError("The selected sensor columns must contain finite numbers.")
    return features.to_numpy(dtype=np.float64), labels.to_numpy(dtype=np.int64)


def get_splits(path=DATA, scaling=None):
    """Return (X, y) pairs for train, validation and test, in that order."""
    X, y = read_data(path)
    groups = pd.util.hash_pandas_object(pd.DataFrame(X), index=False).to_numpy()
    splitter = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)
    folds = [holdout for _, holdout in splitter.split(X, y, groups)]
    train, val, test = np.concatenate(folds[2:]), folds[1], folds[0]
    scalers = {"standard": StandardScaler, "minmax": MinMaxScaler}
    if scaling is not None:
        scaler = scalers[scaling]().fit(X[train])
        X = scaler.transform(X)
    return tuple((X[idx], y[idx]) for idx in (train, val, test))
