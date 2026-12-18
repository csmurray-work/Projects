
import numpy as np
from scipy.integrate import odeint
import pandas as pd

def glucose_insulin_metformin_model(y, t, params):
    G, I, M_gi, M_p = y
    P, Upt_0, Hgp_0, S_0, Sb_0, CL_I, IR, k, meal_times, meal_amounts, F, ka, V, CL_M, dose, dose_time = params
    
    # Glucose intake (meal simulation)
    P_t = sum([amount * np.exp(-k * (t - meal_time)) for meal_time, amount in zip(meal_times, meal_amounts) if t >= meal_time])
    
    # Metformin dosing
    if t >= dose_time and t < dose_time + 0.1:  # Assume dose is given over 6 minutes (0.1 hours)
        M_dose = dose / 0.1  # Dose rate (mg/h)
    else:
        M_dose = 0

    # Glucose kinetics with insulin resistance and metformin effect
    dGdt = -Upt_0 * G * I / (1 + IR) + P_t + Hgp_0 * (1 - G/5.5) / (1 + I) * (1 - 0.1 * M_p / (50 + M_p)) - S_0 * max(0, G - 5.5)
    
    # Insulin kinetics with reduced sensitivity in T2D
    dIdt = Sb_0 * (G/5.5)**2 / (1 + (G/5.5)**2) / (1 + IR) - CL_I * I
    
    # Metformin PK - GI tract
    dM_gi_dt = M_dose - ka * M_gi
    
    # Metformin PK - Plasma
    dM_p_dt = F * ka * M_gi - CL_M * M_p / V
    
    return [dGdt, dIdt, dM_gi_dt, dM_p_dt]

# Set initial conditions and parameters
G0, I0 = 7.0, 0.05  # Initial glucose (mmol/L) and insulin (mU/L) levels (elevated for T2D)
M_gi0, M_p0 = 0, 0  # Initial metformin amounts in GI tract and plasma (mg)
Upt_0 = 0.1  # Glucose uptake rate constant (L/mU/min)
Hgp_0 = 0.5  # Baseline hepatic glucose production (mmol/L/min)
S_0 = 0.1  # Renal glucose clearance rate constant (min^-1)
Sb_0 = 0.05  # Baseline insulin secretion rate (mU/L/min) (reduced in T2D)
CL_I = 0.1  # Insulin clearance rate constant (min^-1)
IR = 2.0  # Insulin resistance factor (higher in T2D)
k = 0.01  # Meal absorption rate constant

# Meal simulation
meal_times = [0, 240, 480]  # Meal times in minutes (breakfast, lunch, dinner)
meal_amounts = [50, 75, 60]  # Meal sizes in grams of carbohydrates

# Metformin PK parameters
F = 0.55  # Bioavailability
ka = 0.3  # Absorption rate constant (h^-1)
V = 654  # Volume of distribution (L)
CL_M = 79  # Clearance (L/h)
dose = 1000  # Dose (mg)
dose_time = 0  # Time of dose administration (h)

params = [0, Upt_0, Hgp_0, S_0, Sb_0, CL_I, IR, k, meal_times, meal_amounts, F, ka, V, CL_M, dose, dose_time]

# Set up time points
t = np.linspace(0, 24, 1000)  # 24 hours simulation

# Solve ODE
solution = odeint(glucose_insulin_metformin_model, [G0, I0, M_gi0, M_p0], t, args=(params,))
G, I, M_gi, M_p = solution.T

# Create a DataFrame for easier analysis
df = pd.DataFrame({
    'Time': t,
    'Glucose': G,
    'Insulin': I,
    'Metformin_GI': M_gi,
    'Metformin_Plasma': M_p
})

# Save to CSV
df.to_csv('t2d_glucose_insulin_metformin_dynamics.csv', index=False)
print("Type 2 Diabetes Glucose-Insulin-Metformin dynamics model implemented. Results saved as 't2d_glucose_insulin_metformin_dynamics.csv'.")

# Print first few rows of the dataframe
print(df.head())

# Print some basic statistics
print(df.describe())
