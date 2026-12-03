# WIMSICAL: The Global Geometric-Entropic-Electromagnetic Model (GEE v7.5.1)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--2299--0913-green.svg)](https://orcid.org/0009-0007-2299-0913)
[![Framework](https://img.shields.io/badge/Framework-Zero--Free--Parameter-blue.svg)](#)

**Author & Principal Investigator:** Yen-Hao Chen (Independent Researcher, Hsinchu, Taiwan)  
**Contact:** jackwolf1970@gmail.com  
**Repository:** [https://github.com/JackWwolf/Wimsical](https://github.com/JackWwolf/Wimsical)

---

## Overview

**WIMSICAL (GEE v7.5.1)** unifies gravitational curvature interactions ($\chi_1 R$), geometric elastic bounce dynamics ($\pm\chi_2 L_{\mathrm{inv}}$), thermodynamic-informational entropic restoring tension ($\chi_3 L_{\mathrm{ent}}$), and chiral magnetohydrodynamics ($\chi_4 L_{\mathrm{MHD}}$) through a single four-dimensional covariant action principle:

$$\frac{\delta S_{\mathrm{GEE}}}{\delta g^{\mu\nu}} = 0$$

Operating under the strict premise of **Zero Free Fudge Parameters**, GEE v7.5.1 eliminates hypothetical dark matter and dark energy by deriving all macroscopic astrophysical benchmarks from quantum statistical blackbody integrals, 5D phase-space equipartition, and Sturm–Liouville bounded spherical cavity eigenmodes ($N_{\mathrm{shells}} = 68$).

---

## Core First-Principles Constants (GEE v7.5.1)

| Constant / Parameter | Symbol | First-Principles Formula | Locked Value | Physical Origin |
| :--- | :---: | :--- | :---: | :--- |
| **Planck Quantum Benchmark** | $\langle x \rangle_{\mathrm{Planck}}$ | $\frac{\pi^4}{30\zeta(3)}$ | `2.701178033` | 3D Bose–Einstein massless energy-to-number ratio |
| **Spatial Weaving Coefficient** | $\alpha_{\mathrm{ent}}$ | $\frac{\langle x \rangle_{\mathrm{Planck}}}{2\pi}\left(1 - \frac{1}{12\pi}\right)$ | `0.41850223` | Azimuthal normalization + 4D conformal curvature ($\xi=1/6$) |
| **5D Phase-Space Damping Rate** | $\epsilon_0$ | $\frac{1}{5}\alpha_{\mathrm{ent}}$ | `0.08370045` | 5D phase-space equipartition ($f = 4 + 1 = 5$) |
| **Single-Pass Eigenwavelengths** | $N_{\lambda,\mathrm{pass}}$ | $\mathrm{round}\left[\frac{\mathrm{arctanh}(1 - \epsilon_0^2)}{\epsilon_0}\right]$ | `34` ($68$ shells) | Bounded spherical Sturm–Liouville resonance ($1.5$ macro-cycles) |
| **Fundamental Wavelength** | $\lambda_0 \equiv L_0$ | $\frac{3c}{32 H_{0,\mathrm{CMB}}}$ | `417.00 Mpc` | Causal horizon resonant partition ($\Delta R = 208.50\text{ Mpc}$) |
| **Critical Entropic Acceleration** | $g_{\mathrm{ent}}$ | $\left(\frac{c H_{0,\mathrm{CMB}}}{2\pi}\right)\eta_{\mathrm{obs,wave}}$ | `1.120e-10 m/s²` | Clean forward projection onto Earth's off-center shell ($m_{\mathrm{obs}} = 7.05$) |
| **Primordial Magnetic Field** | $B_0$ | $\sqrt{8\pi \alpha_{\mathrm{em}} \epsilon_0^4 e^{-1} \rho_{\mathrm{crit}} c^2}$ | `0.10 nG` | Chiral MHD + Biermann battery induction at $X_e = 1$ |
| **All-Sky Cosmic Birefringence** | $\langle \Delta\Theta \rangle_{\mathrm{Earth}}$ | $\Theta_{\mathrm{center}}(m_{\mathrm{CMB,app}}) f_{\mathrm{ecc}}(\varepsilon)(1 + \frac{1}{40})$ | `0.3387°` ($\approx 0.34^\circ$) | Off-center $4\pi$ integration of grand orbital holonomy lag |
| **Galactic Spin Chirality** | $f_{\mathrm{chiral}}$ | $0.50 + \frac{\sqrt{3}\epsilon_0^2}{4 D_{\mathrm{proj}}}$ | `51.75%` | Triaxial orbital shear projection (SDSS: $51.77\% \pm 0.33\%$) |

---

## Repository Structure

```text
Wimsical/
├── WIMSICAL_GEE_v7.5.1_Revised_Master_Monograph.html   # Definitive v7.5.1 Master Monograph
├── verify_gee_v7_5_1.py                                # Self-contained numerical & forensic audit script
└── README.md                                           # Documentation & benchmark summary
```

---

## Quick Start: Reproducible Numerical Audit

You can verify every constant, equation, cosmic birefringence integral, Hubble tension slope, galaxy terminal velocity (e.g., NGC 3198 at `148.1 km/s`), and cosmocentric shell localization ($m_{\mathrm{center}}$) using pure Python (requires only standard library `math`):

```bash
python3 verify_gee_v7_5_1.py
```

### Key Audit Modules Included in `verify_gee_v7_5_1.py`
1. **First-Principles Constants Audit:** Verifies $\alpha_{\mathrm{ent}}$, $\epsilon_0$, $N_{\lambda,\mathrm{pass}} = 34$, $\lambda_0 = 417.00\text{ Mpc}$, and $g_{\mathrm{ent}} = 1.120 \times 10^{-10}\text{ m/s}^2$ (without legacy $1.184$ empirical anchoring).
2. **IAU 2015 Full-Precision Sensitivity Check:** Evaluates $g_{\mathrm{ent}}$ across unrounded IAU 2015 unit definitions and Planck 2018 parameter bounds ($67.36\text{–}67.66\text{ km/s/Mpc}$), confirming strict convergence within $1.1189\text{–}1.1239 \times 10^{-10}\text{ m/s}^2$.
3. **Copernican $0.34^\circ$ Cosmic Birefringence & $4\pi$ Integration:** Verifies $\Theta_{\max} = 0.337516^\circ$, North-South celestial extrema ($0.2967^\circ$ vs. $0.3667^\circ$), closed-form $4\pi$ eccentricity factor ($0.9963$), geodesic tangential gain ($+2.5\%$), and final all-sky average $\langle \Delta\Theta \rangle_{\mathrm{Earth}} = 0.3387^\circ$.
4. **Wave-Manifold Geodesic & De-Waved Coordinates:** Verifies $\Delta S_{\mathrm{cum}}(m)$, $t_{\mathrm{eff,max}}(68) = 16.88\text{ Gyr}$, and true de-waved radial shell layers ($m_{\mathrm{true}} = 45.55$ for JWST $z \approx 14.88$ galaxies; $m_{\mathrm{CMB,true}} = 62.29$).
5. **Cosmocentric Forensic Ballistics & Galaxy Kinematics:** Computes $m_{\mathrm{center}}$ across all benchmark systems (NGC 3198 at `148.1 km/s`, M87, MACS J0416, El Gordo, Abell 370, Abell 2744, Dipole Repeller, ESO 137-001, Boötes Void, and blind-test target AS-07) alongside directional Hubble tension values ($67.40$, $73.04$, and $77.27\text{ km/s/Mpc}$).

---

## Citation & License

This work is licensed under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)**.  
If you reference GEE v7.5.1 or use the verification scripts in your research, please cite:

> Chen, Y.-H. (2026). *WIMSICAL: The Global Geometric-Entropic-Electromagnetic Model (GEE v7.5.1 Revised Master Monograph)*. ORCID: 0009-0007-2299-0913. https://github.com/JackWwolf/Wimsical
