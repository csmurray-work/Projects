"""Unadjusted time-to-event example. Read a local copy of the public veteran CSV."""
import csv
import hashlib
from pathlib import Path
import sys

from scipy.stats import CensoredData, ecdf, logrank

DIGEST = "3fba5cb9b15a10ab94d54e28b54d2c39d95c27b0fcff1c57aee0eb7edfd93950"


def estimate(records):
    """Product limit estimate. Failures precede withdrawals at a shared time."""
    times, events = zip(*records)
    sample = CensoredData.right_censored(times, [not e for e in events])
    reference = ecdf(sample).sf
    survival = 1.0
    median = None
    rows = []
    for day in sorted(set(times)):
        risk = sum(t >= day for t in times)
        deaths = sum(t == day and e for t, e in records)
        survival *= 1 - deaths / risk
        if abs(survival - reference.evaluate(day)) > 1e-10:
            raise ValueError("Product limit disagrees with SciPy")
        if median is None and survival <= 0.5:
            median = day
        rows.append((day, risk, survival))
    return sample, median, rows


def main(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Unexpected source version. Review the file before proceeding.")
    groups = {1: [], 2: []}
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            t, e = int(row["time"]), int(row["status"])
            if t <= 0 or e not in (0, 1):
                raise ValueError("Invalid time or event code")
            groups[int(row["trt"])].append((t, e))
    samples = []
    for arm, records in groups.items():
        sample, median, curve = estimate(records)
        samples.append(sample)
        print("arm, N, deaths, median", arm, len(records), sum(e for _, e in records), median)
        for day in (30, 90, 180, 365):
            risk = sum(t >= day for t, _ in records)
            prob = next((s for t, _, s in reversed(curve) if t <= day), 1)
            print(day, risk, round(prob, 4))
    print("Two-sided log-rank p", logrank(*samples).pvalue)


if __name__ == "__main__":
    # One event and one censor at day 2, followed by an event at day 4.
    _, median, rows = estimate([(2, 1), (2, 0), (4, 1)])
    assert median == 4 and abs(rows[0][2] - 2/3) < 1e-12
    main(Path(sys.argv[1]))
