"""Check archived simulations without modifying their values."""
from pathlib import Path
import pandas as pd
import numpy as np

base = Path(__file__).resolve().parent
files = sorted((base / "outputs").glob("*.csv"))
if len(files) != 6:
    raise ValueError("Expected six archived exports")
for path in files:
    df = pd.read_csv(path)
    time = df.iloc[:, 0]
    if not np.isfinite(df.to_numpy()).all() or not (np.diff(time) > 0).all():
        raise ValueError(f"Check missing values or time order in {path.name}")
    print(path.name, len(df), time.iloc[0], time.iloc[-1])
    if path.name == "metformin_simulation_6months.csv":
        print("Archived glucose minimum:", df.Glucose_GIM.min())
    replay = Path.cwd() / path.name
    if replay.exists() and replay.resolve() != path.resolve():
        fresh = pd.read_csv(replay)
        pd.testing.assert_index_equal(df.columns, fresh.columns)
        if fresh.shape != df.shape:
            raise ValueError("Replay length differs")
        print("Exact file match:", replay.read_bytes() == path.read_bytes())
        print("Largest absolute differences by column:")
        print((fresh - df).abs().max())
