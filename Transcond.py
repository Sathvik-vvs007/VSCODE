import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("MOSFET_ID_VGS.csv")

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))

# Group by VDS because each VDS value has an ID-VGS sweep
for v_ds, group in df.groupby("V_DS (V)"):
    group = group.sort_values("V_GS (V)")

    v_gs = group["V_GS (V)"].to_numpy()
    i_d = group["I_D (mA)"].to_numpy()

    gm = np.gradient(i_d, v_gs)

    # ID-VGS plot
    ax[0].plot(
        v_gs,
        i_d,
        linewidth=2,
        label=f"$V_{{DS}}$ = {v_ds} V"
    )

    # gm-VGS plot
    ax[1].plot(
        v_gs,
        gm,
        linewidth=2,
        label=f"$V_{{DS}}$ = {v_ds} V"
    )

    # Mark peak gm for this VDS
    peak_index = np.argmax(gm)
    ax[1].plot(
        v_gs[peak_index],
        gm[peak_index],
        "o"
    )

# Labels and titles
ax[0].set_title("Transfer Characteristics", fontweight="bold")
ax[0].set_xlabel("$V_{GS}$ (V)")
ax[0].set_ylabel("$I_D$ (mA)")

ax[1].set_title("Transconductance", fontweight="bold")
ax[1].set_xlabel("$V_{GS}$ (V)")
ax[1].set_ylabel("$g_m$ (mS)")

# Grid and legends
for a in ax:
    a.grid(True, linestyle="--", alpha=0.6)
    a.legend(fontsize=9)

plt.tight_layout()

plt.savefig("gm_transfer.png", dpi=300)

plt.show()