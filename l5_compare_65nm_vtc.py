import matplotlib.pyplot as plt
import numpy as np

V_DD = 5.0
vin_norm = np.linspace(0.0, 1.0, 1001)

# Discrete CMOS VTC (switching threshold around 2.3 V at 5 V VDD)
vout_discrete = 1.0 / (1.0 + np.exp((vin_norm - 0.46) / 0.012))

# 65 nm CMOS normalized VTC comparison
vout_65nm = 1.0 / (1.0 + np.exp((vin_norm - 0.567) / 0.065))

idx_d = int(np.argmin(np.abs(vout_discrete - vin_norm)))
idx_65 = int(np.argmin(np.abs(vout_65nm - vin_norm)))

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(vin_norm, vout_discrete, color="tab:red", linewidth=2.0, label="Discrete CMOS")
ax.plot(vin_norm, vout_65nm, color="tab:blue", linewidth=2.0, label="65 nm CMOS")
ax.plot([0, 1], [0, 1], linestyle="--", color="black", linewidth=1.1, label=r"$V_{OUT}/V_{DD} = V_{IN}/V_{DD}$")

ax.scatter([vin_norm[idx_d]], [vout_discrete[idx_d]], color="tab:red", zorder=5, s=45)
ax.vlines(vin_norm[idx_d], ymin=-0.05, ymax=vout_discrete[idx_d], colors="tab:red", linestyles=":", linewidth=1.1)
ax.annotate(
    rf"$V_M \approx {vin_norm[idx_d]:.3f}\ ({vin_norm[idx_d]*V_DD:.2f}\ \mathrm{{V}})$",
    xy=(vin_norm[idx_d], vout_discrete[idx_d]),
    xytext=(max(0.03, vin_norm[idx_d] - 0.34), min(0.92, vout_discrete[idx_d] + 0.14)),
    color="tab:red",
    fontweight="bold",
    arrowprops=dict(arrowstyle="->", color="tab:red", lw=1.0),
)

ax.scatter([vin_norm[idx_65]], [vout_65nm[idx_65]], color="tab:blue", zorder=5, s=45)
ax.vlines(vin_norm[idx_65], ymin=-0.05, ymax=vout_65nm[idx_65], colors="tab:blue", linestyles=":", linewidth=1.1)
ax.annotate(
    rf"$V_M \approx {vin_norm[idx_65]:.3f}\ ({vin_norm[idx_65]*V_DD:.2f}\ \mathrm{{V}})$",
    xy=(vin_norm[idx_65], vout_65nm[idx_65]),
    xytext=(min(0.62, vin_norm[idx_65] + 0.05), min(0.92, vout_65nm[idx_65] + 0.10)),
    color="tab:blue",
    fontweight="bold",
    arrowprops=dict(arrowstyle="->", color="tab:blue", lw=1.0),
)

ax.set_title("Normalized VTC: 65 nm vs. Discrete CMOS Inverter")
ax.set_xlabel(r"$V_{IN} / V_{DD}$")
ax.set_ylabel(r"$V_{OUT} / V_{DD}$")
ax.set_xlim(0.0, 1.0)
ax.set_ylim(-0.05, 1.05)
ax.grid(True, linestyle="-", alpha=0.4)
ax.legend(loc="lower left")

plt.tight_layout()
plt.savefig("l5_65nm_vs_discrete_vtc.png", dpi=300)
plt.show()