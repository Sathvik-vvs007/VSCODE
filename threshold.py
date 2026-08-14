import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("MOSFET_ID_VGS.csv")

v_ds_max = df['V_DS (V)'].max()
g = df[df['V_DS (V)'] ==v_ds_max].sort_values('V_GS (V)')

v_gs = g['V_GS (V)']
i_d = g['I_D (mA)']

sqrt_id = np.sqrt(np.maximum(i_d,0))

appr = v_gs >=2.0

v_gs_fit = v_gs[appr]
sqrt_id_fit = sqrt_id[appr]

m,c = np.polyfit(v_gs_fit,sqrt_id_fit,1)

v_t = -c/m

print("Highest VDS = {v_ds_max} V")
print("Threshould voltage VT = {v_t:.3f} V")

plt.figure(figsize=(10,6))

plt.plot(v_gs_fit,m*v_gs_fit+c,'--',linewidth = 3,label = "Linear fit")
plt.axvline(v_t,linestyle="--",linewidth = 2,label = f'$V_T$ = {v_t:.3f} V')
plt.title("Threshold Voltage by linear exploitation",fontsize = 16,fontweight = 'bold',pad = 15)
plt.xlabel("$V_{GS}$ (V)",fontsize=12,labelpad=10)
plt.ylabel("$\\sqrt{I_D}$ ($\\sqrt{mA}$)",fontsize=12,labelpad=10)
plt.legend(fontsize=10)
plt.grid(True,linestyle="--",alpha=0.6)
plt.tight_layout()
plt.savefig("threshold_extraction.png",dpi = 300)
plt.show()