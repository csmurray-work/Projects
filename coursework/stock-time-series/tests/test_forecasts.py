import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analysis import forecasts, score
from benchmark import evaluate

def test_lagged_forecast_never_uses_current_observation():
    values = [10, 11, 12, 13, 100]
    rows = list(forecasts(values, 3))
    assert rows[-1] == (4, 13, 12, 100)

def test_baseline_and_average_scores():
    values = [10, 11, 12, 13, 14, 15]
    baseline, average = score(values, 3)
    assert baseline == 1
    assert average == 2

def test_reject_invalid_windows():
    try:
        list(forecasts([1, 2, 3], 3))
    except ValueError:
        pass
    else:
        raise AssertionError("Window should be shorter than series")
