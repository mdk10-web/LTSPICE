# EC2L104 — LTspice Lab Repository

Lab organization and automated Python analysis across sections `Q1` through `Q7`, standardized with effective channel width normalization $W_{\mathrm{eff}} = 0.99\,\mu\mathrm{m}$.

## Repository Structure
* `Q1/`–`Q4/`: Earlier lab sections with schematics, sweep data, and Python analysis scripts (`s3_output_char.py`, `s4_analysis.py`).
* `Q5/`: Plot and sweep data (`Final_Plots.txt`, `S5_exp01.png`–`S5_exp08.png`) and `python/s5_parse_norm.py`.
* `Q6/`: Model fitting netlists and models (`s6_fit.cir`, `s6_fit_initiay.cir`, `nfit.pm`) and `python/s6_fit_check.py`.
* `Q7/`: Model variants (`65nm_bulk.pm`, `nfit.pm`, `uaubzero.pm`, `vsat100.pm`), operating-point analysis (`Operation point analysis.txt`), and `python/s7_op_compare.py`.

## Running Analysis Scripts
From the repository root in PowerShell:

```powershell
py -3 .\Q3\python\s3_output_char.py
py -3 .\Q4\python\s4_analysis.py
py -3 .\Q5\python\s5_parse_norm.py
py -3 .\Q6\python\s6_fit_check.py
py -3 .\Q7\python\s7_op_compare.py
