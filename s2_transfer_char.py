from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def parse_ltspice_steps(filepath: Path) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    steps: dict[str, tuple[list[float], list[float]]] = {}
    current_label = None

    for raw_line in filepath.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line or line.lower().startswith("v1"):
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


def extract_vth_lin(vgs: np.ndarray, id_a: np.ndarray) -> float:
    gm = np.gradient(id_a, vgs)
    idx_max = int(np.argmax(gm))
    slope = gm[idx_max]
    if slope == 0:
        return float("nan")
    return float(vgs[idx_max] - id_a[idx_max] / slope)


def extract_vth_cc(vgs: np.ndarray, id_a: np.ndarray, i_target: float) -> float:
    pos = np.where(id_a > 0)[0]
    if len(pos) < 2:
        return float("nan")
    v_s, i_s = vgs[pos], id_a[pos]
    order = np.argsort(i_s)
    return float(np.interp(i_target, i_s[order], v_s[order]))


def extract_ss_mv_dec(vgs: np.ndarray, id_a: np.ndarray) -> float:
    # Subthreshold region: between 10 pA and 1 uA (where Id > 0)
    mask = (id_a >= 1e-11) & (id_a <= 1e-6)
    if np.count_nonzero(mask) < 5:
        mask = id_a > 0
    v_sub = vgs[mask]
    log_i = np.log10(id_a[mask])
    slope_dec_per_v, _ = np.polyfit(v_sub, log_i, 1)
    if slope_dec_per_v <= 0:
        return float("nan")
    return float(1000.0 / slope_dec_per_v)


def main() -> None:
    repo_dir = Path(__file__).resolve().parent
    data_file = repo_dir / "s2_2.txt"
    if not data_file.exists():
        data_file = repo_dir / "s2.txt"

    steps = parse_ltspice_steps(data_file)
    w_eff_um = 0.99
    l_eff_um = 0.0245
    i_cc_target = 100e-9 * (w_eff_um / l_eff_um)

    fig, (ax_lin, ax_log) = plt.subplots(1, 2, figsize=(11, 4.5))
    extracted: dict[str, tuple[float, float, float, float, float]] = {}

    for label, (vgs, id_a) in steps.items():
        id_per_um = id_a / w_eff_um
        ax_lin.plot(vgs, id_per_um * 1e6, label=label)
        ax_log.plot(vgs, np.maximum(id_per_um, 1e-15), label=label)

        vth_lin = extract_vth_lin(vgs, id_a)
        vth_cc = extract_vth_cc(vgs, id_a, i_cc_target)
        ss_val = extract_ss_mv_dec(vgs, id_a)
        i_off_na_um = float(id_per_um[0] * 1e9)
        i_on_ma_um = float(id_per_um[-1] * 1e3)
        extracted[label] = (vth_lin, vth_cc, ss_val, i_off_na_um, i_on_ma_um)

        print(
            f"{label}: VTH_lin={vth_lin:.3f} V | VTH_cc={vth_cc:.3f} V | "
            f"SS={ss_val:.1f} mV/dec | IOFF={i_off_na_um:.2f} nA/um | ION={i_on_ma_um:.3f} mA/um"
        )

    step_keys = list(extracted.keys())
    if len(step_keys) >= 2:
        vth_cc_low = extracted[step_keys[0]][1]
        vth_cc_high = extracted[step_keys[-1]][1]
        dibl_mv_v = abs(vth_cc_low - vth_cc_high) / (1.1 - 0.05) * 1000.0
        print(f"\nEstimated DIBL = {dibl_mv_v:.1f} mV/V")

    ax_lin.set_title("Transfer Characteristic (Linear)")
    ax_lin.set_xlabel("VGS (V)")
    ax_lin.set_ylabel("ID / Weff (uA/um)")
    ax_lin.grid(True, alpha=0.3)
    ax_lin.legend()

    ax_log.set_yscale("log")
    ax_log.set_title("Transfer Characteristic (Logarithmic)")
    ax_log.set_xlabel("VGS (V)")
    ax_log.set_ylabel("ID / Weff (A/um)")
    ax_log.grid(True, which="both", alpha=0.3)
    ax_log.legend()

    plt.tight_layout()
    out_img = repo_dir / "s2_transfer.png"
    plt.savefig(out_img, dpi=200)
    print(f"Saved plot to {out_img}")


if __name__ == "__main__":
    main()