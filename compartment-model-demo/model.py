"""Independent educational compartment model using illustrative amounts and rate constants."""
import numpy as np
from scipy.linalg import expm

LABELS = ("central", "tissue_a", "tissue_b", "tissue_c")


def generator(transfers, clearance):
    """Return a column-oriented mass-transfer matrix for nonnegative rates."""
    c = np.asarray(clearance, dtype=float)
    if c.shape != (4,) or not np.all(np.isfinite(c)) or np.any(c < 0):
        raise ValueError("Four finite nonnegative clearance rates required")
    matrix = -np.diag(c)
    for (source, destination), rate in transfers.items():
        if not (0 <= source < 4 and 0 <= destination < 4 and source != destination):
            raise ValueError("Invalid compartment edge")
        if not np.isfinite(rate) or rate < 0:
            raise ValueError("Rates must be finite and nonnegative")
        matrix[destination, source] += rate
        matrix[source, source] -= rate
    return matrix


def simulate(matrix, initial, times):
    """Evaluate a time-invariant linear model analytically after an initial bolus."""
    matrix = np.asarray(matrix, dtype=float)
    initial = np.asarray(initial, dtype=float)
    times = np.asarray(times, dtype=float)
    if matrix.shape != (4, 4) or not np.all(np.isfinite(matrix)):
        raise ValueError("Expected finite 4x4 matrix")
    if initial.shape != (4,) or not np.all(np.isfinite(initial)) or np.any(initial < 0):
        raise ValueError("Invalid initial amounts")
    if times.ndim != 1 or times.size == 0 or not np.all(np.isfinite(times)) or np.any(times < 0):
        raise ValueError("Invalid sample times")
    return np.stack([expm(matrix * t) @ initial for t in times])


def example():
    rates = {(0, 1): .5, (1, 0): .2, (0, 2): .3, (2, 0): .1, (0, 3): .15, (3, 0): .05}
    times = np.linspace(0, 24, 97)
    values = simulate(generator(rates, [.1, .02, .03, .04]), [1, 0, 0, 0], times)
    return times, values


if __name__ == "__main__":
    times, values = example()
    np.savetxt("trajectory.csv", np.column_stack([times, values]), delimiter=",",
               header="time," + ",".join(LABELS), comments="")
