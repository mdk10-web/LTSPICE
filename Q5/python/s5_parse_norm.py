from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

WEFF_UM = 0.99
src = Path(__file__).resolve().parent.parent / "Final_Plots.txt"
out_png = Path(__file__).resolve().parent / "s5_normalized_summary.png"

rows = []
for line in src.read_text(encoding="utf-8", errors="ignore").splitlines():
    parts = line.replace(",", " ").split()
    try:
        vals = [float(x) for x in parts]
        if len(vals) >= 2:
            rows.append(vals[:2])
    except ValueError:
        continue

data = np.array(rows, dtype=float)
x_val = data[:, 0]
id_norm_a_per_um = data[:, 1] / WEFF_UM

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(x_val, id_norm_a_per_um, lw=1.6)
ax.set_xlabel("Sweep Variable")
ax.set_ylabel(r"$I_D / W_{\mathrm{eff}}$ (A/$\mu$m)")
ax.set_title(f"Q5 Normalized Sweep (W_eff = {WEFF_UM} um)")
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig(out_png, dpi=200)
print(f"Parsed {len(data)} points -> {out_png.name}")
