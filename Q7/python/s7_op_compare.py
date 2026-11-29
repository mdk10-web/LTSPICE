from pathlib import Path

WEFF_UM = 0.99
q7_dir = Path(__file__).resolve().parent.parent
op_file = q7_dir / "Operation point analysis.txt"
pm_variants = [
    p.name for p in sorted(q7_dir.glob("*.pm"))
    if "(" not in p.name
]

print("Q7 Core Model Variants:", pm_variants)
print("Normalization W_eff (um):", WEFF_UM)

if op_file.exists():
    text = op_file.read_text(encoding="utf-8", errors="ignore").strip()
    print("\n--- Operation Point Summary ---")
    print(text[:1000])
