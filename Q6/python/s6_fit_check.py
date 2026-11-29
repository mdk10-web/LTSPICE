from pathlib import Path
import numpy as np

WEFF_UM = 0.99
q6_dir = Path(__file__).resolve().parent.parent
cir_files = sorted(p.name for p in q6_dir.glob("*.cir"))
pm_files = sorted(p.name for p in q6_dir.glob("*.pm"))
log_file = q6_dir / "s6_fit.log"

print("Q6 Netlists:", cir_files)
print("Q6 Models:", pm_files)
print("Normalization W_eff (um):", WEFF_UM)

if log_file.exists():
    lines = log_file.read_text(encoding="utf-8", errors="ignore").splitlines()
    print(f"s6_fit.log lines: {len(lines)}")
    for ln in lines[-8:]:
        print("  ", ln)
