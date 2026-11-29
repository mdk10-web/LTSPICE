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
    candidates = [
        d / name
        for d in search_dirs
        for name in ("s3.txt", "s3_3.txt", "Q3.txt")
    ]
    data_file = next((p for p in candidates if p.exists()), None)
    if data_file is None:
        raise FileNotFoundError(
            f"Could not find S3 data file in {[str(d) for d in search_dirs]}."
        )

    steps = parse_ltspice_steps(data_file)
    if not steps:
        raise ValueError(f"No stepped sweeps found in {data_file.name}.")

    w_eff_um = 0.99
    fig, ax = plt.subplots(figsize=(6.8, 4.6))

    for label, (vds, id_a) in steps.items():
        order = np.argsort(vds)
        vds = vds[order]
        id_a = id_a[order]

        id_ua_per_um = (id_a / w_eff_um) * 1e6
        ax.plot(vds, id_ua_per_um, marker="o", markersize=2.5, label=label)

        id_max_ma_um = float(id_ua_per_um[-1]) / 1e3
        gds_us_um = 0.0
        ro_str = "N/A"
        va_str = "N/A"

        if len(vds) >= 2:
            gds_s = np.gradient(id_a, vds)
            tail_n = min(3, len(gds_s))
            gds_end = float(np.mean(gds_s[-tail_n:]))
            gds_us_um = (gds_end / w_eff_um) * 1e6
            if abs(gds_end) > 1e-15:
                ro_ohm = abs(1.0 / gds_end)
                ro_str = f"{ro_ohm / 1e3:.2f} kOhm"
                va_v = abs(float(id_a[-1]) / gds_end)
                va_str = f"{va_v:.2f} V"

        print(
            f"{label}: ID_max={id_max_ma_um:.3f} mA/um | "
            f"gds(sat)={gds_us_um:.2f} uS/um | ro={ro_str} | |VA|~={va_str}"
        )

    ax.set_title("65nm BSIM4 Output Characteristic (ID/Weff vs. VDS)")
    ax.set_xlabel("VDS (V)")
    ax.set_ylabel("ID / Weff (uA/um)")
    ax.grid(True, alpha=0.3)
    ax.legend(title="Step")

    plt.tight_layout()
    out_img = script_dir / "s3_output.png"
    plt.savefig(out_img, dpi=200)
    print(f"Saved plot to {out_img}")


if __name__ == "__main__":
    main()
