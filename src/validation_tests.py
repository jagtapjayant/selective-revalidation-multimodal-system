"""Small illustrative validators; these are demonstration checks, not clinical tests."""
import numpy as np


def check_image_range(images):
    arr = np.asarray(images, dtype=float)
    return bool(arr.size and np.isfinite(arr).all() and arr.min() >= 0 and arr.max() <= 1)


def check_feature_matrix(features, expected_columns=8):
    arr = np.asarray(features, dtype=float)
    return bool(arr.ndim == 2 and arr.shape[1] == expected_columns and np.isfinite(arr).all())


def check_prediction_accuracy(y_true, y_pred, baseline_accuracy, tolerance=0.10):
    """Flag a drop greater than tolerance (absolute accuracy fraction)."""
    if len(y_true) == 0 or len(y_true) != len(y_pred):
        return False
    accuracy = float(np.mean(np.asarray(y_true) == np.asarray(y_pred)))
    return accuracy >= baseline_accuracy - tolerance


def check_feature_change(baseline, current, atol=1e-8):
    """Return True when arrays are identical within the given absolute tolerance."""
    a, b = np.asarray(baseline), np.asarray(current)
    return a.shape == b.shape and bool(np.allclose(a, b, atol=atol, rtol=0))
