"""Summarize the historical WHO files without imputing missing coverage."""
from pathlib import Path
import pandas as pd

base = Path(__file__).resolve().parent
vacc = pd.read_csv(base / "vaccination-data.csv")
cases = pd.read_csv(base / "WHO-COVID-19-global-table-data.csv")
products = pd.read_csv(base / "vaccination-metadata.csv")
rate = "PERSONS_VACCINATED_1PLUS_DOSE_PER100"
eligible = vacc.dropna(subset=["WHO_REGION", rate])
print("Rows (vaccination, cases, product metadata):", len(vacc), len(cases), len(products))
print("Included, excluded:", len(eligible), len(vacc) - len(eligible))
print("Nonmissing update dates:", vacc.DATE_UPDATED.dropna().agg(["min", "max"]))
print("Rates above 100:", (eligible[rate] > 100).sum())
print(eligible.groupby("WHO_REGION")[rate].agg(["count", "mean", "median"]).round(2))
