"""Use a local copy of EuStockMarkets. Evaluate all windows on identical dates."""
import csv
import hashlib
from pathlib import Path
from statistics import mean
import sys
from analysis import forecasts


def evaluate(values, window):
    errors = [(abs(prev - obs), abs(avg - obs))
              for i, prev, avg, obs in forecasts(values, window) if i >= 20]
    assert len(errors) == len(values) - 20
    return tuple(mean(column) for column in zip(*errors))


def main(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != "aa5513f3ca55daf51294accae9a3f946e957ba53f405dc4fafb4e125e5c03818":
        raise ValueError("Input version changed. Check source and row order.")
    with path.open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert [int(r["rownames"]) for r in rows] == list(range(1, 1861))
    for name in ("DAX", "SMI", "CAC", "FTSE"):
        values = [float(r[name]) for r in rows]
        scores = [evaluate(values, w) for w in (3, 5, 20)]
        assert len({s[0] for s in scores}) == 1
        print(name, *(round(v, 3) for v in [scores[0][0], *[s[1] for s in scores]]))


if __name__ == "__main__":
    main(Path(sys.argv[1]))

