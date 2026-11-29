import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the ID-VGS sweep data
df = pd.read_csv("MOSFET_ID_VGS.csv")

# Use one fixed drain-source voltage (the highest VDS in the dataset)
vds_value = df["V_DS (V)"].max()
data = df[df["V_DS (V)"] == vds_value].sort_values("V_GS (V)")

vgs = data["V_GS (V)"].to_numpy()
id_mA = data["I_D (mA)"].to_numpy()

# Linear-extrapolation method in saturation:
# sqrt(ID) is approximately linear with VGS above threshold.
sqrt_id = np.sqrt(np.clip(id_mA, 0, None))

# Fit the approximately linear above-threshold region
fit_mask = vgs >= 2.0
vgs_fit = vgs[fit_mask]
sqrt_id_fit = sqrt_id[fit_mask]

if len(vgs_fit) < 2:
    raise ValueError("Not enough data points in the selected fitting region.")

# Fit: sqrt(ID) = m * VGS + c
m, c = np.polyfit(vgs_fit, sqrt_id_fit, 1)

if np.isclose(m, 0):
    raise ValueError("The fitted slope is zero; threshold voltage cannot be extracted.")

# Threshold voltage is the VGS-axis intercept
vt = -c / m

# Extend the fitted line to its VGS-axis intercept
vgs_line = np.linspace(vt, vgs.max(), 200)
sqrt_id_line = m * vgs_line + c

print(f"Drain-source voltage used: {vds_value:.2f} V")
print(f"Fitting region: VGS >= 2.00 V")
print(f"Linear-fit slope: {m:.4f} sqrt(mA)/V")
print(f"Linear-fit intercept: {c:.4f} sqrt(mA)")
print(f"Threshold voltage (VT): {vt:.3f} V")

# Plot the selected fixed-VDS sweep and its linear extrapolation
plt.figure(figsize=(8, 6))
plt.scatter(vgs, sqrt_id, color="blue", label="Measured data")
plt.plot(vgs_line, sqrt_id_line, color="red",
         label="Linear fit and extrapolation")
plt.axvline(vt, color="green", linestyle="--",
            label=f"VT = {vt:.3f} V")
plt.axhline(0, color="black", linewidth=0.8)

plt.xlabel("Gate-source voltage, VGS (V)")
plt.ylabel("Square root of drain current, sqrt(ID) (sqrt(mA))")
plt.title(f"MOSFET Threshold Voltage by Linear Extrapolation (VDS = {vds_value:g} V)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("E10_threshold_voltage.png", dpi=300)
plt.show()
