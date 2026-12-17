"""One-step price forecasts evaluated in chronological order."""
from math import isfinite
from statistics import mean


def forecasts(prices, window=3):
    """Yield index, previous close, trailing mean and observed close."""
    if type(window) is not int or not 1 <= window < len(prices):
        raise ValueError("Need a positive window and at least one holdout")
    if any(not isfinite(x) or x <= 0 for x in prices):
        raise ValueError("Expected positive finite closes")
    for i in range(window, len(prices)):
        yield i, prices[i - 1], mean(prices[i - window:i]), prices[i]


def score(prices, window=3):
    rows = list(forecasts(prices, window))
    return tuple(mean(abs(row[j] - row[3]) for row in rows) for j in (1, 2))

