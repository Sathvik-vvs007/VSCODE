import pandas as pd
import numpy as np
import matplotlib.pyplot as plt



df = pd.read_csv("MOSFET_ID_VDS.csv")


plt.figure(2, figsize=(10,6))

for v_gs, group in df.groupby('V_GS (V)'):

    v_ds = group['V_DS (V)']
    i_d = group['I_D (mA)']

    did_dvds = np.gradient(i_d,v_ds)

    plt.plot(
        v_ds,
        did_dvds,
        marker='s',
        linestyle='--',
        linewidth=2,
        label=f'$V_{{GS}}$ = {v_gs} V'
    )

    plt.title('MOSFET Differential Output conductance ($g_d = dI_D/dV_{DS}$)',fontsize=15,fontweight='bold',pad=15)
    plt.xlabel('Drain to Source Voltage, $V_{DS}$ (V)',fontsize=12,labelpad=10)
plt.ylabel('Conductance, $g_d$ (mS or mA/V)',fontsize=12,labelpad=10)
plt.legend(title='Gate-Source Voltage',loc='upper right',fontsize='10')
plt.grid(True, linestyle ='--',alpha = 0.6)
plt.tight_layout()
plt.savefig('gd_vds.png', dpi=300)
plt.show()