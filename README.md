# EC2L104 — 65nm BSIM4 Characterization (LTspice + Python)

Standardized lab repository using `Qn/` per section and `Qn/python/` for automated LTspice `.txt` parsing, current normalization ($W_{\text{eff}} = 0.99\text{ \mu m}$), metric extraction, and plotting.

## Repository Layout

* `Q1/` — Section S1 files
* `Q2/` & `Q2/python/` — Section S2 files (`s2.asc`, `s2.txt`) and analysis scripts
* `Q3/` & `Q3/python/` — Section S3 files (`s3.asc`, `s3.txt`), `s3_output_char.py` ($I_{D,\max}$, $g_{ds}$, $r_o$, $|V_A|$), and `s3_output.png`
* `Q4/` & `Q4/python/` — Section S4 files (`s4.asc`, `s4ex1.txt`, `s4ex2.asc`, `s4ex2.txt`), `s4_analysis.py`, `s4ex1_plot.png`, and `s4ex2_plot.png`

## Running Analysis Scripts

From the repository root in PowerShell:

```powershell
py -3 .\Q3\python\s3_output_char.py
py -3 .\Q4\python\s4_analysis.py
