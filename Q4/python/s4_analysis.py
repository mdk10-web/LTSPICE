from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def parse_ltspice_steps(filepath: Path) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    steps: dict[str, tuple[list[float], list[float]]] = {}
    current_label = None

    for raw_line in filepath.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line or line.lower().startswith(("v", "freq", "time")):
            continue
        if line.lower().startswith("step information:"):
            part = line.split(":", 1)[1].split("(")[0].strip()
            current_label = part
            steps[current_label] = ([], [])
            continue
        if current_label is not None:
            cols = line.split()
            if len(cols) >= 2:
                steps[current_label][0].append(float(cols[0]))
                steps[current_label][1].append(float(cols[1]))

    return {k: (np.array(v[0]), np.array(v[1])) for k, v in steps.items()}


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    search_dirs = [script_dir, script_dir.parent]
    txt_files = [
        p
        for d in search_dirs
        for p in sorted(d.glob("*.txt"))
    ]
    if not txt_files:
        raise FileNotFoundError(
            f"No .txt data files found in {[str(d) for d in search_dirs]}."
        )

    w_eff_um = 0.99

    for data_file in txt_files:
        steps = parse_ltspice_steps(data_file)
        if not steps:
            print(f"Skipping {data_file.name}: no stepped sweeps found.")
            continue

        fig, ax = plt.subplots(figsize=(6.8, 4.6))
        print(f"=== {data_file.name} ===")

        for label, (x_val, id_a) in steps.items():
            order = np.argsort(x_val)
            x_val = x_val[order]
            id_a = id_a[order]

            id_ua_per_um = (id_a / w_eff_um) * 1e6
            ax.plot(x_val, id_ua_per_um, marker="o", markersize=2.5, label=label)
            print(f"  {label}: peak ID/Weff = {np.max(id_ua_per_um) / 1e3:.3f} mA/um")

        ax.set_title(f"65nm BSIM4 S4 Characteristic ({data_file.name})")
        ax.set_xlabel("Sweep Variable (V)")
        ax.set_ylabel("ID / Weff (uA/um)")
        ax.grid(True, alpha=0.3)
        ax.legend(title="Step")

        plt.tight_layout()
        out_img = script_dir / f"{data_file.stem}_plot.png"
        plt.savefig(out_img, dpi=200)
        plt.close(fig)
        print(f"  Saved plot to {out_img}")


if __name__ == "__main__":
    main()
