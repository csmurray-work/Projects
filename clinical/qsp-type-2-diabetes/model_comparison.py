
import numpy as np
from scipy.integrate import odeint
import pandas as pd
import matplotlib.pyplot as plt

def glucose_insulin_metformin_model(y, t, params):
    G, I, M_gi, M_p, IR_effect = y
    P, Upt_0, Hgp_0, S_0, Sb_0, CL_I, IR_0, k, meal_times, meal_amounts, F, ka, V, CL_M, dose, dose_times, k_effect, E_max, EC50 = params
    
    # Glucose intake (meal simulation)
    P_t = sum([amount * np.exp(-k * (t % 24 - meal_time)) for meal_time, amount in zip(meal_times, meal_amounts) if t % 24 >= meal_time])
    
    # Metformin dosing (twice daily)
    M_dose = sum([dose if abs(t % 24 - dose_time) < 0.1 else 0 for dose_time in dose_times])

    # Current insulin resistance
    IR = IR_0 * (1 - IR_effect)

    # Glucose kinetics with insulin resistance and metformin effect (modified to prevent zero glucose)
    dGdt = -Upt_0 * G * I / (1 + IR) + P_t + Hgp_0 / (1 + I**2) * (1 - 0.5 * M_p / (EC50 + M_p)) - S_0 * (G - 3.5) * (G > 3.5)
    G = max(G + dGdt, 3.5)  # Ensure glucose doesn't fall below 3.5 mmol/L

    # Insulin kinetics with reduced sensitivity in T2D and metformin effect
    dIdt = Sb_0 * G**2 / (25 + G**2) / (1 + IR) - CL_I * I * (1 + 0.3 * IR_effect)
    
    # Metformin PK - GI tract
    dM_gi_dt = M_dose / 0.1 - ka * M_gi
    
    # Metformin PK - Plasma
    dM_p_dt = F * ka * M_gi - CL_M * M_p / V
    
    # Metformin effect on insulin resistance (Emax model)
    dIR_effect_dt = k_effect * (E_max * M_p / (EC50 + M_p) - IR_effect)
    
    return [G, dIdt, dM_gi_dt, dM_p_dt, dIR_effect_dt]

# Set initial conditions and parameters
G0, I0 = 7.0, 150  # Initial glucose (mmol/L) and insulin (pmol/L) levels
M_gi0, M_p0, IR_effect0 = 0, 0, 0  # Initial metformin amounts and effect
Upt_0 = 0.1  # Glucose uptake rate constant (L/pmol/min)
Hgp_0 = 0.1  # Baseline hepatic glucose production (mmol/L/min)
S_0 = 0.01  # Renal glucose clearance rate constant (min^-1)
Sb_0 = 20.0  # Baseline insulin secretion rate (pmol/L/min)
CL_I = 0.03  # Insulin clearance rate constant (min^-1)
IR_0 = 1.5  # Initial insulin resistance factor (higher in T2D)
k = 0.05  # Meal absorption rate constant

# Meal simulation
meal_times = [7, 12, 18]  # Meal times in hours (breakfast, lunch, dinner)
meal_amounts = [50, 75, 60]  # Meal sizes in grams of carbohydrates

# Metformin PK parameters
F = 0.55  # Bioavailability
ka = 0.3  # Absorption rate constant (h^-1)
V = 500  # Volume of distribution (L)
CL_M = 100  # Clearance (L/h)
dose = 1000  # Dose (mg)
dose_times = [8, 20]  # Dosing times (8 AM and 8 PM)

# Metformin PD parameters
k_effect = 0.005  # Rate constant for metformin effect (h^-1)
E_max = 0.6  # Maximum effect of metformin on insulin resistance
EC50 = 0.5  # Metformin concentration for half-maximal effect (mg/L)

params_gim = [0, Upt_0, Hgp_0, S_0, Sb_0, CL_I, IR_0, k, meal_times, meal_amounts, F, ka, V, CL_M, dose, dose_times, k_effect, E_max, EC50]

# Update simulation parameters
simulation_days = 180  # 6 months
t = np.linspace(0, 24*simulation_days, 24*simulation_days*6)  # 10-minute intervals

# Solve ODEs
solution_gim = odeint(glucose_insulin_metformin_model, [G0, I0, M_gi0, M_p0, IR_effect0], t, args=(params_gim,))

# Create DataFrame
df_gim = pd.DataFrame({
    'Time': t/24,
    'Glucose_GIM': solution_gim[:, 0],
    'Insulin_GIM': solution_gim[:, 1],
    'Metformin_GI': solution_gim[:, 2],
    'Metformin_Plasma': solution_gim[:, 3],
    'IR_Effect': solution_gim[:, 4]
})

# Add plots for metformin concentrations and insulin resistance effect
plt.figure(figsize=(12, 12))
plt.subplot(4, 1, 1)
plt.plot(df_gim['Time'], df_gim['Glucose_GIM'])
plt.title('Glucose Levels Over Time')
plt.ylabel('Glucose (mmol/L)')

plt.subplot(4, 1, 2)
plt.plot(df_gim['Time'], df_gim['Insulin_GIM'])
plt.title('Insulin Levels Over Time')
plt.ylabel('Insulin (pmol/L)')

plt.subplot(4, 1, 3)
plt.plot(df_gim['Time'], df_gim['Metformin_Plasma'])
plt.title('Metformin Plasma Concentration Over Time')
plt.ylabel('Metformin (mg/L)')

plt.subplot(4, 1, 4)
plt.plot(df_gim['Time'], df_gim['IR_Effect'])
plt.title('Insulin Resistance Effect Over Time')
plt.xlabel('Time (days)')
plt.ylabel('IR Effect')

plt.tight_layout()
plt.savefig('glucose_insulin_metformin_time_course.png')
print("Time course plot saved as 'glucose_insulin_metformin_time_course.png'")

# Print initial, final, min, and max values
print(f"Glucose - Initial: {df_gim['Glucose_GIM'].iloc[0]:.2f}, Final: {df_gim['Glucose_GIM'].iloc[-1]:.2f}")
print(f"Glucose - Min: {df_gim['Glucose_GIM'].min():.2f}, Max: {df_gim['Glucose_GIM'].max():.2f}")
print(f"Insulin - Initial: {df_gim['Insulin_GIM'].iloc[0]:.2f}, Final: {df_gim['Insulin_GIM'].iloc[-1]:.2f}")
print(f"Insulin - Min: {df_gim['Insulin_GIM'].min():.2f}, Max: {df_gim['Insulin_GIM'].max():.2f}")
print(f"Metformin Plasma - Final: {df_gim['Metformin_Plasma'].iloc[-1]:.2f}")
print(f"IR Effect - Final: {df_gim['IR_Effect'].iloc[-1]:.2f}")

# Save results
df_gim.to_csv('metformin_simulation_6months.csv', index=False)
print("Simulation results saved as 'metformin_simulation_6months.csv'.")
