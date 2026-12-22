# Type 2 diabetes · Glucose, insulin and metformin

[**Open the visual analysis**](story.ipynb) · 7,638 saved glucose values fell below the intended model floor.

I used ordinary differential equations to explore how glucose and insulin change after meals and how adding metformin changes the model. I kept the [six simulation exports](outputs/) separate from the clinical trial analysis.

## What I could reproduce

| Script | Comparison with the saved run |
| --- | --- |
| [24-hour model](glucose_insulin_model.py) | All 1,000 rows matched the archived metformin CSV byte for byte in my check. |
| [180-day model](model_comparison.py) | The 25,920 time points matched. The simulated values differed substantially. |

The longer script returns a modified glucose level where the solver expects a derivative. It also uses narrow dosing windows. The archived glucose minimum is near zero despite the intended lower bound of 3.5. I kept the source equations and results intact so these discrepancies can be examined. I would not use this simulation to estimate a treatment effect.

## Run the checks

From this directory, run the following in a fresh environment. The models write to the working directory. The originals stay in `outputs/`.

```sh
python -m pip install numpy pandas scipy matplotlib
python glucose_insulin_model.py
python model_comparison.py
python check.py
```

The check inspects all six exports for finite values and increasing time, then compares any same-named local run with its archive. The other four exports document earlier versions without matching generators here.

## Clinical trial context

[ClinicalTrials.gov NCT03095651](https://clinicaltrials.gov/study/NCT03095651) compares MK-5160 and insulin glargine. It cannot validate this metformin simulation. I used aggregate results in a separate exploratory script. Row order does not establish elapsed time, and summary values cannot substitute for individual observations.

My original registry file carried a processing date of 2024-11-22. Run `python fetch_trial.py` to obtain the current unmodified record and print its processing date under the [registry terms](https://clinicaltrials.gov/terms-conditions). The script refuses to overwrite a local copy. I adjusted the path in [the exploratory script](json_file_analysis.py) to read that local file. For an analysis of the reported denominators, see my [SAS study](https://github.com/csmurray-work/sas-clinical-trials/tree/main/studies/NCT03095651).

## Original model notes

The following equations, parameter notes and references document the original design. See the comparison above for differences from the executable scripts.



### 1. Glucose-Insulin Model

This model simulates the basic interaction between glucose and insulin in T2D patients.

#### Glucose Kinetics:
dG/dt = -Upt_0 * G * I / (1 + IR) + P_t + Hgp_0 / (1 + I) - S_0 * max(0, G - 5.5)

- G: Plasma glucose concentration (mmol/L)
- I: Plasma insulin concentration (pmol/L)
- Upt_0: Glucose uptake rate constant (L/pmol/min)
- IR: Insulin resistance factor
- P_t: Glucose intake from meals (mmol/L/min)
- Hgp_0: Baseline hepatic glucose production (mmol/L/min)
- S_0: Renal glucose clearance rate constant (min^-1)

Significance:
- Represents glucose utilization, production, and excretion
- Incorporates insulin resistance, a key feature of T2D
- Accounts for meal-induced glucose fluctuations

Evidence:
The glucose kinetics equation is based on the minimal model of glucose-insulin dynamics [1], extended to include insulin resistance and meal effects [2].

#### Insulin Kinetics:
dI/dt = Sb_0 * (G/5.5)^2 / (1 + (G/5.5)^2) / (1 + IR) - CL_I * I

- Sb_0: Baseline insulin secretion rate (pmol/L/min)
- CL_I: Insulin clearance rate constant (min^-1)

Significance:
- Models pancreatic beta-cell function and insulin clearance
- Incorporates reduced insulin sensitivity in T2D

Evidence:
The insulin kinetics equation is derived from studies on beta-cell function in T2D patients [3] and insulin clearance mechanisms [4].

### 2. Glucose-Insulin-Metformin Model

This model extends the basic glucose-insulin model to include the effects of metformin, a common T2D medication.

#### Metformin Pharmacokinetics:
- GI tract: dM_gi/dt = M_dose - ka * M_gi
- Plasma: dM_p/dt = F * ka * M_gi - CL_M * M_p / V

- M_gi: Metformin amount in GI tract (mg)
- M_p: Metformin amount in plasma (mg)
- M_dose: Metformin dosing rate (mg/h)
- ka: Absorption rate constant (h^-1)
- F: Bioavailability
- V: Volume of distribution (L)
- CL_M: Metformin clearance (L/h)

Significance:
- Simulates metformin absorption, distribution, and elimination
- Allows for different dosing regimens

Evidence:
The metformin PK model is based on population pharmacokinetic studies of metformin in T2D patients [5].

#### Modified Glucose Kinetics with Metformin:
dG/dt = -Upt_0 * G * I / (1 + IR) + P_t + Hgp_0 / (1 + I) * (1 - 0.3 * M_p / (EC50 + M_p)) - S_0 * max(0, G - 5.5)

Significance:
- Incorporates metformin's effect on reducing hepatic glucose production
- Models the concentration-dependent action of metformin

Evidence:
The effect of metformin on hepatic glucose production is modeled based on clinical studies demonstrating its primary mechanism of action [6].

#### Metformin Effect on Insulin Resistance:
dIR_effect/dt = k_effect * (E_max * M_p / (EC50 + M_p) - IR_effect)

- k_effect: Rate constant for metformin effect (h^-1)
- E_max: Maximum effect of metformin on insulin resistance
- EC50: Metformin concentration for half-maximal effect (mg/L)

Significance:
- Models the time-dependent improvement in insulin sensitivity due to metformin
- Captures the gradual onset of metformin's effects

Evidence:
The Emax model for metformin's effect on insulin resistance is based on clinical observations of its long-term effects on insulin sensitivity [7].

## Model Parameters

The model parameters are based on literature values and clinical observations. Key parameters include:

- Initial glucose (G0): 4.71 mmol/L (elevated for T2D)
- Initial insulin (I0): 217.36 pmol/L (elevated for T2D)
- Insulin resistance factor (IR_0): 1.5 (higher in T2D)
- Metformin dose: 500 mg twice daily

## Limitations and Future Directions

1. The model assumes a simplified representation of glucose-insulin dynamics and metformin effects.
2. Patient variability is not fully captured. Incorporating parameter distributions could improve individualization.
3. Other T2D medications could be incorporated for combination therapy simulations.
4. Validation against clinical data is needed to ensure model accuracy and predictive power.

This QSP model provides a framework for understanding T2D pathophysiology and treatment effects, potentially aiding in drug development and personalized medicine strategies.

## References

[1] Bergman, R. N., Ider, Y. Z., Bowden, C. R., & Cobelli, C. (1979). Quantitative estimation of insulin sensitivity. American Journal of Physiology-Endocrinology And Metabolism, 236(6), E667.

[2] Dalla Man, C., Rizza, R. A., & Cobelli, C. (2007). Meal simulation model of the glucose-insulin system. IEEE Transactions on Biomedical Engineering, 54(10), 1740-1749.

[3] Ferrannini, E., & Mari, A. (2014). β-Cell function in type 2 diabetes. Metabolism, 63(10), 1217-1227.

[4] Koschorreck, M., & Gilles, E. D. (2008). Mathematical modeling and analysis of insulin clearance in vivo. BMC Systems Biology, 2(1), 43.

[5] Graham, G. G., Punt, J., Arora, M., Day, R. O., Doogue, M. P., Duong, J. K., ... & Williams, K. M. (2011). Clinical pharmacokinetics of metformin. Clinical Pharmacokinetics, 50(2), 81-98.

[6] Hundal, R. S., Krssak, M., Dufour, S., Laurent, D., Lebon, V., Chandramouli, V., ... & Shulman, G. I. (2000). Mechanism by which metformin reduces glucose production in type 2 diabetes. Diabetes, 49(12), 2063-2069.

[7] DeFronzo, R. A., Buse, J. B., Kim, T., Burns, C., Skare, S., Baron, A., & Fineman, M. (2016). Once-daily delayed-release metformin lowers plasma glucose and enhances fasting and postprandial GLP-1 and PYY: results from two randomised trials. Diabetologia, 59(8), 1645-1654.
