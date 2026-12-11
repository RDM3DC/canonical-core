# Adaptive Memory Geometry symbol extension v1.0 — 2026-12-11

Research notation extension to [Adaptive Mathematics Symbol Registry v1.0](adaptive-symbol-registry-v1.md) and [Canonical Notation Rules](notation.md). AMG here is a research thread within the existing APMG umbrella (especially Curve Memory, PMT, AOMT and ACCG), not a replacement for APMG or a new canonical arm. All historical definitions remain intact. Use the qualified identifiers below in new work.

| Display | LaTeX | ASCII | Meaning / domain | Units |
|---|---|---|---|---|
| S_g | \mathcal S_g | amg_relative_sqrt | (g^{-1}h)^{1/2}, two SPD metrics on same tangent space | 1 |
| M_g | M_g | amg_log_memory | log S_g, g-self-adjoint; not optical Gram or unconstrained spacetime tensor | 1 |
| Π_a^rel | \boldsymbol{\Pi}_a^{\rm rel} | pi_matrix_relative | π exp M_g; explicitly relative-metric branch, not canonical optical Π_a=πJ/r | 1 |
| W_g | \mathcal W_g | amg_write | prescribed self-adjoint writing rate in transported fiber | inverse history parameter |
| O_g | \mathcal O_g | amg_observe | specified observation X→Y; curvature only if independently derived | application dependent |
| R_AMG | \mathcal R_{\rm AMG} | amg_rollback | restore saved extended-state checkpoint; not geometric root | X×H→X×H |
| T_AMG | \mathcal T_{\rm AMG} | amg_refine | certified proposal/accept/reject update; not geometry transfer | X×H→X×H |
| A_AMG | \mathcal A_{\rm AMG} | amg_admit | policy choosing memory use or abstention under declared budget | decision |
| H_AMG | \mathcal H_{\rm AMG} | amg_history | retained record, checkpoint, transport or solver basis | application dependent |
| V_j | \mathcal V_j | amg_value | estimated future net saved work for cache item j | work units |
| e_k^obs | e_k^{\rm obs} | amg_residual | b−O_g(M_k), target b∈Y | Y units |
| q_AMG | q_{\rm AMG} | amg_contract | certified accepted-step residual contraction factor | 1 |
| Z_AMG | Z_{\rm AMG} | amg_response_basis | columns of learned response differences for discrete solver | solution units |
| B_AMG | B_{\rm AMG} | amg_work_budget | upper bound on extra speculative work | work units |

## Mathematical contracts
- For positive-definite spatial metrics g,h on the same tangent space, S_g is the positive g-self-adjoint square root and M_g its real logarithm. h(u,v)=g(exp(2M_g)u,v). Trace-free M_g additionally requires equal volume densities. The optical Jacobi matrix, phase-period scalar π_a and relative-metric Π_a^rel are distinct. Classical π is unchanged.
- For prescribed isometric transport P, writing W_g and retention rate k≥0 independent of M_g, D_t M_g=W_g−k M_g yields segment records (a,P,B), a=exp(−∫k), M_out=a P M_in+B. Compose (a2 a1,P2 P1,a2 P2 B1+B2). For a>0 invert as P^{-1}(M_out−B)/a; terminal error amplification 1/a in the transported norm if the record is exact. This is an affine cocycle, not proof of a novel geometry.
- For fixed b and observation O_g, accept only when ||e_{k+1}||≤q||e_k||, 0≤q<1. Then ||e_k||≤q^k||e_0||. With additive residual disturbances bounded by δ the upper bound is q^k||e_0||+δ(1−q^k)/(1−q). k counts accepted corrections. No guarantee of candidate existence, state contraction, or runtime speed. Rollback alone does not improve residual. R_AMG∘O_g is not typed without a lifting map. Path dependence alone does not establish non-equivalence to existing geometry.
- For a fixed SPD discrete A, anchor x0 and retained solution differences Z_AMG, choose c minimizing ||b−Ax0−AZ_AMG c||_2; certify actual residual. Solution error ≤||b−Ax||_2/λ_min(A). If speculation fails, restore original checkpoint and use baseline. Additive work W≤Σ_i C_i+Σ_i H_i−Σ_{i∈S} C_i, with identical reference starts, nonnegative additive costs, H_i bounded extra work, S successful speculative recoveries. No universal speedup.
- A proposed admission value V_j=N_j(C_solve−C_reuse)−C_build is an estimate; uncertainty, maintenance and eviction must be charged. The next online abstention policy AMG07 is **not implemented or validated**.

## Evidence and limits
Primary research source pinned to [Round 16](https://github.com/RDM3DC/Groks-Matrix-PI_a/blob/29c20648f56035a9bb7132895998fc9c1534b029/README.md).
- [AMG01](https://github.com/RDM3DC/Groks-Matrix-PI_a/blob/0389b9788ac7e8ab296fc21a0d98772154c6a8ab/README.md): 5/5, conditional halving, exact matched ordinary iteration; no novel speedup.
- [AMG02](https://github.com/RDM3DC/Groks-Matrix-PI_a/blob/877de6a2b988228048ff8439716100c6df92d400/README.md): 5/5 curved scalar benchmark, conventional cached Woodbury equivalent.
- [AMG03](https://github.com/RDM3DC/Groks-Matrix-PI_a/blob/a81b6ff301f640416d567712e5c7a3f08dc13567/README.md): 5 safety checks pass, 2 efficiency targets fail.
- [AMG04](https://github.com/RDM3DC/Groks-Matrix-PI_a/blob/43f4f68d9b31b6bcdfbed406235733ab793679c2/README.md): 7/8, exact replay improves proxy work; strong preconditioner target fails.
- [AMG05](https://github.com/RDM3DC/Groks-Matrix-PI_a/blob/d4cd1d994f0654ddc4163d9b2f34c7069e3688d1/README.md): 10/10, 1440 synthetic solutions, 66/96 smooth near-repeat recoveries, 47.1% proxy reduction vs warm PCG at N=4096. No independent timing replication.
- [AMG06 corrected](https://github.com/RDM3DC/Groks-Matrix-PI_a/blob/29c20648f56035a9bb7132895998fc9c1534b029/experiments/AMG06/results_corrected.json): 6/9, 864 solutions, zero recoveries in 192 probes; all 3 engineering targets fail. Largest smooth P proxy 16847 vs warm 13044, polynomial 15863.32. Original indexing bug and correction retained; no tuning. Do not generalize AMG05 to these new cases.

## Physics boundary
The original unconstrained Lorentzian symmetric traceless tensor action has ghost modes; see [Round 7](https://github.com/RDM3DC/Groks-Matrix-PI_a/blob/c4d4c0d3c438c2bc476a61b3659cef71989d9957/README.md). The formal O_g=−(κ□−m²)M/λ equals trace-free Ricci only on shell in that rejected model, λ≠0; it is not a healthy physical writing operator, is blind to Ricci-flat Weyl curvature, and does not imply permanent shear. The normalized coupling K=8πG_N (Ghat=16πG_N) is conventional; distinguish Newton's G_N, Einstein tensor and ARP conductance. No new gravity, fundamental π, gold, rankings, or certificates. AMG07 abstention and independent external reproduction remain open.

This is documentation, not a new runtime feature or an empirical validation.
