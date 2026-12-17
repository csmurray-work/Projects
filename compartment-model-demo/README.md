# Four-compartment transport model

How can the amount in a peripheral compartment rise while the total amount falls? This Python example follows one unit of material as it moves between a central compartment and three peripheral compartments. Each compartment also loses material through first-order elimination.

![Four simulated amounts and their declining total over 24 time units](trajectory.png)

The simulated system retains about **39.3%** of its starting amount at time 24. The dashed line tracks the sum across compartments. Transfers redistribute material, while elimination decreases that sum.

## Reproduce the simulation

Tested with Python 3.12. In a virtual environment, run

```sh
python -m pip install -r requirements.txt
python model.py
python -m unittest discover -v
python -m pip install matplotlib==3.10.8
python plot.py
```

The model writes 97 time points to `trajectory.csv`. Only the optional figure requires Matplotlib.

## Method

The column vector of amounts obeys **dx/dt = A x**. For a transfer from compartment j to i, add the rate to A[i,j] and subtract it from A[j,j]. Subtract each elimination rate from its diagonal entry. SciPy computes the matrix exponential at each sampling time. The tests check conservation without elimination, exponential decay, monotone total loss and invalid rates.

This AI-assisted educational example uses synthetic rate constants and arbitrary units. It illustrates a method from my pharmacokinetic modeling interests. It contains no patient measurements or fitted drug parameters. Converting amounts to concentrations would require compartment volumes.
