"""Generate a figure from the same synthetic values as the CSV export."""
import matplotlib.pyplot as plt
from model import LABELS, example

times, amounts = example()
fig, ax = plt.subplots(figsize=(9, 4.6), layout="constrained")
for label, values, color in zip(LABELS, amounts.T, ["#17466d", "#018477", "#b35a16", "#78559d"]):
    ax.plot(times, values, label=label.replace("_", " ").title(), color=color, linewidth=2.3)
ax.plot(times, amounts.sum(axis=1), "--", color="#414a57", label="Total remaining")
ax.set(xlabel="Time (arbitrary units)", ylabel="Amount (initial total = 1)", xlim=(0, 24), ylim=(0, 1.04))
ax.spines[["right", "top"]].set_visible(False)
ax.grid(axis="y", alpha=.18)
ax.legend(frameon=False, loc="upper right", ncol=2)
fig.savefig("trajectory.png", dpi=150)
