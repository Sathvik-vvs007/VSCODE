import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Diode_IV_Temperature.csv")

print(df.columns)
print(df.shape)
print(df.describe())

plt.figure(figsize=(10, 6))

for temperature, group in df.groupby("T (C)"):
    group = group.sort_values("V (V)")

    plt.plot(group["V (V)"], group["I (mA)"],marker="o",linewidth=2,label=f"T = {temperature} °C" )

plt.title("Diode I-V Characteristics at Different Temperatures",fontsize=14,fontweight="bold",pad=15)

plt.xlabel("Voltage, V (V)",fontsize=12,labelpad=10)

plt.ylabel("Current, I (mA)",fontsize=12,labelpad=10)

plt.legend(title="Ambient Temperature",fontsize=10)

plt.grid(True, linestyle="--",alpha=0.6)

plt.tight_layout()

plt.savefig("diode_iv_temperature.png", dpi=350)

plt.show()