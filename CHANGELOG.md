# Changelog — WIMSICAL / GEE v7.5.3

## [v7.5.3] - 2026-12-12

### Added
- **Seesaw-Like Smooth Gravitational Takeover (Sec. 1.3 & Sec. 7.4):** Formalized the three-stage continuous progression from diffuse pre-gravitational dust herding ($g_{\text{self}} \to 0$) through the scale-dependent handover band $M_{\text{handover}}(R, m) \sim |\nabla_r \Phi_{\text{flow}}(m)| R^2 / G$ to full Newtonian/Einsteinian gravitational dominance ($X \gg 1$, $S_{\text{EFE}} \to 0$), replacing coarse binary switching assumptions.
- **Verification Script Update (`wimsical_gee_v7_5_3_verify_massive_3.py`):** Added numerical checks for the continuous seesaw progression stages across $R = 1\text{ pc}$ to $10\text{ kpc}$ alongside massive gravity-dominated system audits.

### Changed
- **Scale-Gradient Decoupling (Iron Law II, Sec. 3.1, Sec. 7.2, Sec. 7.3, Appendix A.1):** Restricted macroscopic standing-wave shell gradients ($|\nabla_r \Phi_{\text{flow}}| \approx 2.16 \times 10^{-12}\text{ m/s}^2$ at $m_{\text{obs}} = 7.05$) to weak early precursor herding of uncondensed particles and optical null-geodesic modulation ($\Phi_{\text{Weyl}} = \Phi_{\text{bar}} + 2\Phi_{\text{flow}}$).
- **Parity Rule Interpretation (Sec. 7.2 & Tables A–D):** Reclassified integer/half-integer $m_{\text{center}}$ shell indices as geometric and optical line-of-sight diagnostics rather than mechanical forces driving galaxy cluster mergers or bulk galaxy expulsion.

### Preserved for Audit Transparency
- Retained four legacy `v7.5.2` mechanical push-pull / cluster-collision / nodal-expulsion paragraphs in struck-through formatting alongside quantitative order-of-magnitude proofs (`【物理與量級證明】`).
