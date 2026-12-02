#!/usr/bin/env python3
"""
WIMSICAL: The Global Geometric-Entropic-Electromagnetic Model (GEE v7.5.1)
Zero-Free-Parameter Analytical Benchmark & Cosmocentric Verification Suite

Author & Principal Investigator: Yen-Hao Chen (Seven-Colored Lotus)
ORCID: 0009-0007-2299-0913
Repository: https://github.com/JackWwolf/Wimsical
Version: v7.5.1
License: CC BY 4.0
"""

import math

# ==============================================================================
# 1. FUNDAMENTAL PHYSICAL CONSTANTS & OBSERVATIONAL ANCHORS
# ==============================================================================
C_KM_S = 299792.458                  # Speed of light (km/s)
C_M_S = 299792458.0                  # Speed of light (m/s)
G_SI = 6.67430e-11                   # Gravitational constant (m^3 kg^-1 s^-2)
MPC_TO_M = 3.085677581491367e22      # Megaparsec to meters
GLY_PER_MPC = 0.003261563777         # Giga-lightyears per Megaparsec
ALPHA_EM = 1.0 / 137.035999084       # Fine-structure constant
APERY_ZETA_3 = 1.2020569031595942    # Riemann zeta(3)

H0_CMB = 67.40                       # Planck 2018 CMB baseline (km/s/Mpc)
H0_CMB_SI = H0_CMB * 1000.0 / MPC_TO_M
T_BARYON_GYR = 13.7962               # 1st-ring baryonic cosmic age (Gyr)
T_BARYON_S = T_BARYON_GYR * 1e9 * 365.25 * 86400.0
C_MPC_GYR = 306.6013938              # Speed of light in Mpc/Gyr


def verify_locked_constants():
    """Section II: First-principles derivation of the four locked constants."""
    x_planck = (math.pi ** 4) / (30.0 * APERY_ZETA_3)
    curvature_corr = 1.0 - 1.0 / (12.0 * math.pi)
    alpha_ent = (x_planck / (2.0 * math.pi)) * curvature_corr
    epsilon_0 = alpha_ent / 5.0
    q_decay = math.exp(-epsilon_0)
    g_ent = (alpha_ent * C_M_S * H0_CMB_SI) / (2.0 * math.pi)

    r_hubble = C_KM_S / H0_CMB
    lambda_0 = (3.0 * r_hubble) / 32.0
    lambda_0_gly = lambda_0 * GLY_PER_MPC
    delta_r = lambda_0 / 2.0
    r_max = 68.0 * delta_r

    return {
        "x_planck": x_planck,
        "alpha_ent": alpha_ent,
        "epsilon_0": epsilon_0,
        "q_decay": q_decay,
        "g_ent": g_ent,
        "r_hubble": r_hubble,
        "lambda_0": lambda_0,
        "lambda_0_gly": lambda_0_gly,
        "delta_r": delta_r,
        "r_max": r_max,
    }


def verify_sturm_liouville(epsilon_0):
    """Section 2.3: Dual-path cross-proof of N_lambda,pass = 34 and 68 shells."""
    n_path_a = math.atanh(1.0 - epsilon_0 ** 2) / epsilon_0
    eps_eff = epsilon_0 / (1.0 - epsilon_0)
    n_path_b = math.atanh(1.0 - (eps_eff ** 2) / 2.0) / eps_eff
    n_shells = 2 * round(n_path_a)
    return n_path_a, n_path_b, eps_eff, n_shells


def verify_birefringence_and_chirality(epsilon_0, m_obs=7.05, m_cmb_app=66.820):
    """Section IV & VI: Chiral MHD B0, 0.34 deg birefringence, and 51.75% spin."""
    rho_crit_c2 = (3.0 * (H0_CMB_SI ** 2) * (C_M_S ** 2)) / (8.0 * math.pi * G_SI)
    u_b = ALPHA_EM * (epsilon_0 ** 4) * math.exp(-1.0) * rho_crit_c2  # J/m^3
    b0_tesla = math.sqrt(2.0 * 4.0 * math.pi * 1e-7 * u_b)
    b0_gauss = b0_tesla * 1e4
    b0_ng = b0_tesla * 1e9

    theta_max_rad = (epsilon_0 ** 2) * ((2.0 * math.pi - 1.0) / (2.0 * math.pi))
    theta_max_deg = math.degrees(theta_max_rad)
    omega_0 = theta_max_rad / T_BARYON_S
    delta_theta_0 = theta_max_deg / 68.0

    d_proj = (1.0 / 6.0) * (1.0 + epsilon_0 / 2.0)
    f_chiral = 0.50 + (math.sqrt(3.0) * (epsilon_0 ** 2)) / (4.0 * d_proj)

    theta_center_cmb = delta_theta_0 * m_cmb_app
    theta_near = delta_theta_0 * (m_cmb_app - m_obs)
    theta_far = delta_theta_0 * (m_cmb_app + m_obs)
    eps_ratio = m_obs / m_cmb_app
    geom_mean = 0.5 * (
        1.0
        + ((1.0 - eps_ratio ** 2) / (2.0 * eps_ratio))
        * math.log((1.0 + eps_ratio) / (1.0 - eps_ratio))
    )
    theta_4pi = theta_center_cmb * geom_mean
    geodesic_gain = 1.0 + (1.0 / 15.0) * (3.0 / 8.0)
    theta_earth = theta_4pi * geodesic_gain

    return {
        "b0_gauss": b0_gauss,
        "b0_ng": b0_ng,
        "theta_max_deg": theta_max_deg,
        "omega_0": omega_0,
        "delta_theta_0": delta_theta_0,
        "f_chiral_pct": f_chiral * 100.0,
        "theta_near": theta_near,
        "theta_far": theta_far,
        "theta_4pi": theta_4pi,
        "theta_earth": theta_earth,
    }


def verify_hubble_and_shells(constants):
    """Section V & VI: Geodesic excess, Hubble tension tiers, and cosmocentric localization."""
    alpha_ent = constants["alpha_ent"]
    epsilon_0 = constants["epsilon_0"]
    delta_r = constants["delta_r"]
    r_max = constants["r_max"]

    h_center = (51.0 * C_KM_S) / (16.0 * r_max)

    h_cmb = H0_CMB * (1.0 + epsilon_0 * 0.0)
    h_shoes = H0_CMB * (1.0 + epsilon_0 * 1.0)
    h_eridanus = H0_CMB * (1.0 + epsilon_0 * 1.75)

    eta_geo = 0.90983
    ds_max = (alpha_ent * delta_r / epsilon_0) * eta_geo
    ds_68 = ds_max * (1.0 - math.exp(-epsilon_0 * 68.0))
    t_eff_68 = T_BARYON_GYR + ds_68 / C_MPC_GYR

    m_obs = 7.05
    targets = [
        ("NGC 3198", 13.8, 53.8),
        ("M87 / Virgo Core", 16.4, 27.9),
        ("MACS J0416 (AS-01)", 1590.5, 103.5),
        ("El Gordo", 3085.0, 108.2),
        ("Abell 370", 1513.0, 127.4),
        ("Abell 2744", 1265.0, 139.8),
        ("AS-07 Blind Test", 1610.0, 94.6),
    ]
    shell_results = []
    for name, d_earth, theta_deg in targets:
        m_earth = d_earth / delta_r
        m_center = math.sqrt(
            m_earth ** 2 + m_obs ** 2 + 2.0 * m_earth * m_obs * math.cos(math.radians(theta_deg))
        )
        shell_results.append((name, m_earth, m_center))

    return {
        "h_center": h_center,
        "h_cmb": h_cmb,
        "h_shoes": h_shoes,
        "h_eridanus": h_eridanus,
        "ds_max": ds_max,
        "ds_68": ds_68,
        "t_eff_68": t_eff_68,
        "shell_results": shell_results,
    }


def main():
    print("=" * 76)
    print("WIMSICAL GEE v7.5.1 ANALYTICAL VERIFICATION SUITE")
    print("=" * 76)

    c_vals = verify_locked_constants()
    print(f"[1] <x>_Planck          = {c_vals['x_planck']:.9f}")
    print(f"[2] alpha_ent           = {c_vals['alpha_ent']:.8f}")
    print(f"[3] epsilon_0           = {c_vals['epsilon_0']:.8f}  (q = {c_vals['q_decay']:.6f})")
    print(f"[4] g_ent               = {c_vals['g_ent']:.3e} m/s^2")
    print(f"[5] lambda_0 (L_0)      = {c_vals['lambda_0']:.2f} Mpc ({c_vals['lambda_0_gly']:.3f} Gly)")
    print(f"[6] Delta R / R_max     = {c_vals['delta_r']:.2f} Mpc / {c_vals['r_max']:.2f} Mpc")

    na, nb, eps_eff, n_shells = verify_sturm_liouville(c_vals["epsilon_0"])
    print("-" * 76)
    print(f"[7] Sturm-Liouville     : Path A = {na:.3f} -> {round(na)}, Path B = {nb:.3f} -> {round(nb)} ({n_shells} shells)")

    b_vals = verify_birefringence_and_chirality(c_vals["epsilon_0"])
    print("-" * 76)
    print(f"[8] Primordial B_0      = {b_vals['b0_gauss']:.2e} G ({b_vals['b0_ng']:.2f} nG)")
    print(f"[9] Theta_max (m=68)    = {b_vals['theta_max_deg']:.6f} deg (Omega_0 = {b_vals['omega_0']:.3e} rad/s)")
    print(f"[10] Birefringence      : Near = {b_vals['theta_near']:.4f} deg, Far = {b_vals['theta_far']:.4f} deg")
    print(f"[11] <DeltaTheta>_Earth = {b_vals['theta_earth']:.4f} deg (~0.34 deg)")
    print(f"[12] Spin Chirality     = {b_vals['f_chiral_pct']:.2f}% (SDSS: 51.77% +/- 0.33%)")

    h_vals = verify_hubble_and_shells(c_vals)
    print("-" * 76)
    print(f"[13] H_center           = {h_vals['h_center']:.3f} km/s/Mpc")
    print(f"[14] H_obs Tiers        : CMB = {h_vals['h_cmb']:.2f}, SH0ES = {h_vals['h_shoes']:.4f}, Eridanus = {h_vals['h_eridanus']:.4f} km/s/Mpc")
    print(f"[15] Geodesic Excess    : DeltaS_cum(68) = {h_vals['ds_68']:.2f} Mpc, t_eff,max(68) = {h_vals['t_eff_68']:.2f} Gyr")
    print("-" * 76)
    print("[16] Cosmocentric Shell Localization (m_obs = 7.05):")
    for name, m_earth, m_center in h_vals["shell_results"]:
        print(f"     - {name:<22}: m_Earth = {m_earth:6.3f} -> m_center = {m_center:6.3f}")
    print("=" * 76)


if __name__ == "__main__":
    main()