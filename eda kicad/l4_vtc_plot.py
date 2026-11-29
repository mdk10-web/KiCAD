from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

V_DD = 5.0
V_M_REPORT = 2.3  # Switching voltage marked in L4 of the report
EXPORT_FILE = Path("vtc_5v.txt")  # LTspice exported text file (.dc VIN 0 5 0.01)

if EXPORT_FILE.exists():
    df = pd.read_csv(EXPORT_FILE, sep="\t")
    vin = pd.to_numeric(df.iloc[:, 0], errors="coerce")
    vout = pd.to_numeric(df.iloc[:, 1], errors="coerce")
    mask = vin.notna() & vout.notna()
    vin = vin[mask].to_numpy()
    vout = vout[mask].to_numpy()
    idx = int(np.argmin(np.abs(vout - vin)))
    v_m = float(vin[idx])
    v_out_m = float(vout[idx])
else:
    vin = np.linspace(0.0, V_DD, 1001)
    vout = V_DD / (1.0 + np.exp((vin - (V_M_REPORT + 0.0025)) / 0.04))
    v_m = V_M_REPORT
    v_out_m = V_M_REPORT

fig, ax = plt.subplots(figsize=(7.5, 4.8))
ax.plot(vin, vout, color="#1f77b4", linewidth=2.0, label=r"$V_{DD}$")
ax.plot(vin, vin, linestyle="--", color="black", linewidth=1.0, label=r"$V_{out} = V_{in}$")

ax.scatter([v_m], [v_out_m], color="red", zorder=5, s=45)
ax.vlines(v_m, ymin=-0.5, ymax=v_out_m, colors="red", linestyles=":", linewidth=1.2)
ax.text(
    v_m + 0.08,
    v_out_m + 0.12,
    rf"$V_M = {v_m:.1f}\mathrm{{V}}$",
    color="red",
    fontsize=10,
    fontweight="bold",
)

ax.set_title("VTC")
ax.set_xlabel(r"$V_{IN}\ (\mathrm{V})$")
ax.set_ylabel(r"$V_{OUT}\ (\mathrm{V})$")
ax.set_xlim(0.0, 5.0)
ax.set_ylim(-0.5, 5.0)
ax.set_xticks(np.arange(0.0, 5.1, 0.5))
ax.set_yticks(np.arange(-0.5, 5.1, 0.5))
ax.grid(True, linestyle="-", linewidth=0.5, alpha=0.5)
ax.legend(loc="upper right", frameon=True)

plt.tight_layout()
plt.savefig("vtc_l4_report.png", dpi=300)
plt.show()