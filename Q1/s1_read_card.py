# S1: BSIM4 Model Card Effective Geometry, Cox, and L-scaling Check

eps_0 = 8.854187817e-12  # F/m
eps_rox = 3.9              # SiO2 relative dielectric constant

# Card parameters from S1
xl_nm = -30.0
lint_nm = 5.25
wint_nm = 5.0
toxe_m = 1.85e-9
w_drawn_um = 1.0

# Convert F/m^2 to uF/cm^2: 1 F/m^2 = 1e6 uF / (100 cm)^2 = 100 uF/cm^2
cox_uf_cm2 = ((eps_0 * eps_rox) / toxe_m) * 100.0
weff_um = w_drawn_um - 2.0 * (wint_nm * 1e-3)

id_ua = {
    65: 1152.29,
    70: 1048.56,
}

print(f"Cox  = {cox_uf_cm2:.2f} uF/cm^2")
print(f"Weff = {weff_um:.2f} um\n")

leff_nm = {}
for l_nm in (65, 70):
    leff_nm[l_nm] = l_nm + xl_nm - 2.0 * lint_nm
    print(f"L = {l_nm} nm -> Leff = {leff_nm[l_nm]:.1f} nm, Id = {id_ua[l_nm]:.2f} uA")

id_ratio = id_ua[70] / id_ua[65]
leff_inv_ratio = leff_nm[65] / leff_nm[70]
pct_drop = (1.0 - id_ratio) * 100.0

print(f"\nId(70nm) / Id(65nm)     = {id_ratio:.3f} ({pct_drop:.1f}% drop)")
print(f"Leff(65nm) / Leff(70nm) = {leff_inv_ratio:.3f}")