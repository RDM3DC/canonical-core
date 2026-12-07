# Adaptive Mathematics Symbol Registry v1.1 (draft)

Status: proposed notation extension (research draft), 2026-12-05.
Attribution: RDM3DC / Adaptive Mathematics research.
This document supplements [Canonical Notation Rules](notation.md), [Adaptive Pi Geometry and Calculus](../papers/02-adaptive-pi-geometry.md), [Curve Memory](../papers/03-curve-memory-cma.md), [Phase-Lift](../papers/04-phase-lift-pros.md), [Adaptive Morphism Theory](../papers/11-adaptive-morphism-theory.md), and [Adaptive Observer and Measurement Theory](../papers/12-adaptive-observer-measurement-theory.md). It does not supersede the existing canonical definitions, rename existing APIs, or assert mathematical novelty.

## Registry

| Display | LaTeX | ASCII identifier | Meaning / domain | Units |
|---|---|---|---|---|
| π | `\pi` | pi | Classical constant | 1 |
| πₐ | `\pi_a` | pi_a | Historical adaptive phase-period or conformal scale field; specify the branch | 1 |
| πₐ^circ | `\pi_a^{\mathrm{circ}}` | pi_a_circ | Intrinsic circumference ratio C_g(p,r)/(2r) on a surface | 1 |
| πₐ^dir | `\pi_a^{\mathrm{dir}}` | pi_a_directional | Directional geodesic polar ratio πJ(r,θ)/r on a surface, J the angular Jacobi length | 1 |
| π_f | `\pi_f` | pi_f | Flat weighted-measure branch; not automatically a curvature field | 1 |
| Πₐ | `\boldsymbol{\Pi}_a` | Pi_a | Matrix Adaptive Pi, πJ/r in parallel transverse orthonormal frames, before conjugate points | 1 |
| Πₐ^(n) | `\boldsymbol{\Pi}_a^{(n)}` | Pi_a_n | Ambient dimension n; transverse matrix size n−1; superscript is a label, not a power | 1 |
| Bₐ | `\mathbf B_a` | B_a | Normalized angular Gram matrix ΠₐᵀΠₐ/π²; positive definite where J is invertible | 1 |
| ρₐ | `\rho_a` | rho_a | Positive geometric scale, (det Bₐ)^(1/(2m)), m transverse dimensions | 1 |
| Σₐ | `\boldsymbol{\Sigma}_a` | Sigma_a | Adaptive Shape Tensor, Bₐ/ρₐ², determinant one | 1 |
| Oₐ | \(\mathbf O_a\) | orientation | Adaptive Orientation Tensor, orthogonal right-polar factor | 1 |
| Pₐ | \(P_a\) | geometric_parity | sign(det Πₐ) in oriented transverse frames | 1 |
| Hₐ | \(H_a\) | expansion_rate | normalized matrix expansion rate d log ρₐ/ds | inverse parameter |
| Sₐ | \(\mathbf S_a\) | shear_rate | symmetric trace-free normalized deformation rate | inverse parameter |
| Cₐ (calligraphic) | \(\mathcal C_a\) | memory_cost | minimum serialized byte cost on a declared partition tree | bytes |
| Uₐ (calligraphic) | \(\mathcal U_a\) | memory_uncertainty | cubic Hermite interpolation error bound with certified derivative bound | units of interpolated quantity |
| R_g^(n)(V) | `\mathcal R_g^{(n)}(V)` | geometric_root | Radius obtained by inverting intrinsic n-ball volume; center and inverse interval required | length |
| F_g(r) | `F_g(r)` | volume_coordinate | Dimensionless volume-equivalent radius, (V_g(r)/ω_n)^(1/n)/L | 1 |
| ⊕_g | `\oplus_g` | adaptive_add | Transported addition through F_g, where result exists | length |
| ⊗_g | `\otimes_g` | adaptive_mul | Transported multiplication through dimensionless F_g, where result exists | length |
| T_(g→h) | `\mathcal T_{g\to h}` | geometry_transfer | Scalar volume-coordinate transfer F_h^{-1} ∘ F_g | maps lengths to lengths |
| D_(q_g) | `\mathcal D_{q_g}` | adaptive_derivative | d/dq_g, q_g = L F_g(r); requires F_g' nonzero | inverse length as operator |
| N_D | `\mathcal N_{\mathcal D}` | geometric_blind_space | Kernel of a specified linear curvature measurement map D | curvature space |
| ⧉ | `\PhaseLift` | phase_lift | Existing Phase-Lift operator; retain prefix form ⧉(state, context) | operator |
| PR-Root | `\operatorname{PRRoot}` | phase_resolved_root | Existing branch-aware root; shorthand ⧉√ is proposed only | depends on input |
| CM | `\mathrm{CM}` | curve_memory | Existing Curve Memory object | application dependent |
| M | `M` | memory_field | Existing canonical memory field/density; do not reuse as a Gram matrix | model dependent |

In this document n is ambient dimension, m is transverse dimension, ω_n is the volume of the Euclidean unit n-ball, and L is a positive reference length. An unqualified symbol πₐ retains its historical meaning in historical papers. New work must specify whether it describes a phase period, a conformal field, a circumference ratio, or a directional quantity. These are not generally equal. The ratio πₐ/π is legitimate when explicitly defining the historical conformal factor. Classical π remains constant.

## 1. Adaptive scale and shape

For a positive-definite normalized Gram matrix Bₐ = ΠₐᵀΠₐ/π², let

```math
\rho_a=(\det\mathbf B_a)^{1/(2m)},\qquad
\boldsymbol{\Sigma}_a=\rho_a^{-2}\mathbf B_a.
```

Then

```math
\mathbf B_a=\rho_a^2\boldsymbol{\Sigma}_a,\qquad
\det\boldsymbol{\Sigma}_a=1,\qquad
\sqrt{\det\mathbf B_a}=\rho_a^m.
```

Proof: det(ρₐ⁻²Bₐ) = ρₐ⁻²ᵐ det(Bₐ) = 1. The positive scalar and unit-determinant factor are unique. For example Bₐ = diag(4,1/4) yields ρₐ=1, Σₐ=Bₐ: no local area change but nontrivial directional stretching. For Bₐ=c²I, c>0, ρₐ=c and Σₐ=I. Flat normal geometry gives Πₐ=πI, Bₐ=Σₐ=I and ρₐ=1.

Under an orthonormal change of transverse basis Q, Bₐ and Σₐ transform by Qᵀ(·)Q and ρₐ is invariant. For arbitrary coordinates use a reference metric B₀ and replace det(Bₐ) by det(B₀⁻¹Bₐ); the pair must transform together. The determinant-one decomposition is established matrix mathematics, not a discovery of a new tensor law. The Gram matrix does not preserve an independent output-frame rotation of J. The construction is not defined at singular Jacobi tensors; it does not directly cover indefinite Lorentzian Gram matrices. A positive-definite null screen or timelike transverse space can be handled with its own frame conventions.

## 2. Geometric roots and transported algebra

Fix center p, metric g, dimension n, and a radius interval on which V_g(p,r) is strictly increasing. The geometric root is

```math
\mathcal R_g^{(n)}(V)=V_g(p,\cdot)^{-1}(V),\qquad
F_g(r)=\frac1L\left(\frac{V_g(p,r)}{\omega_n}\right)^{1/n}.
```

The shorthand n-th root with a geometry subscript is optional; the explicit operator avoids confusing volume with normalized volume. In flat space R_g^(n)(V)=(V/ω_n)^(1/n), F_g(r)=r/L.

```math
a\oplus_g b=F_g^{-1}(F_g(a)+F_g(b)),\qquad
a\otimes_g b=F_g^{-1}(F_g(a)F_g(b)).
```

For flat g, addition is a+b and multiplication is ab/L, or ordinary multiplication of dimensionless coordinates. Closure is not guaranteed on bounded volume ranges (e.g. a sphere). The construction transports ordinary arithmetic, not a replacement for it.

## 3. Geometry transfer and derivative

```math
\mathcal T_{g\to h}=F_h^{-1}\circ F_g,\qquad
\mathcal T_{h\to k}\circ\mathcal T_{g\to h}=\mathcal T_{g\to k}.
```

The composition identity follows by cancellation on compatible inverse domains. Use consistent reference lengths, dimensions, centers and normalization to interpret what is preserved. Equal normalized volume coordinate does not imply an isometry or equality of intrinsic volumes when normalizations differ.

```math
q_g=L F_g(r),\qquad
\mathcal D_{q_g}u=\frac{1}{dq_g/dr}\frac{du}{dr}.
```

This is the chain rule for differentiable invertible coordinates. It reduces to d/dr in flat geometry. It is not the full gradient or Laplace–Beltrami operator; those require the metric.

## 4. Geometric blind space

For a specified linear measurement operator D acting on the vector space of algebraic curvature tensors, define

```math
\mathcal N_{\mathcal D}=\ker\mathcal D,\qquad
\dim\mathcal N_{\mathcal D}=\dim\mathcal C-\operatorname{rank}\mathcal D.
```

Here C is the chosen curvature space. Measurements cannot distinguish tensors whose difference lies in this kernel. This notation belongs with Adaptive Observer and Measurement Theory. For 4D algebraic curvature, dim C=20. Null screen tidal measurements do not detect the constant-curvature direction: R(K)(v,k,w,k)=0 for screen vectors v,w orthogonal to null k. A suitable timelike tidal measurement can detect that direction. Full reconstruction from a finite set requires a separately verified rank certificate for the specified directions and frames; no experimental measurement claim is made.

## 5. Phase-Lift and memory compatibility

Retain the historical ⧉ prefix notation, CM and CMA. PR-Root may be represented in the ordinary complex case by sqrt(|z|) exp(i θ_lift/2), with z nonzero and a continuously lifted phase along a specified path. One winding flips its sign; two windings restore it. Sampling must resolve winding; this formula does not by itself implement a dynamically varying phase-period field. Do not rename the existing M memory field to the Gram matrix Bₐ or identify the memory field with a particular CM encoding.

## 6. Status and verification

These are proposed notation choices and exact elementary identities under their stated assumptions. They organize the existing research rather than establish new constants or physical laws. The scalar/Gram decomposition, transported arithmetic, chain rule and kernel identities can be checked directly from the definitions. No new Lean proof, experimental result, or TopEquations award is claimed by this document. A bounded executable reference implementation is provided below.

Related public foundations: Canonical Core papers 02–04 and 10–12 (links above), and [Adaptive-PI](https://github.com/RDM3DC/Adaptive-PI). Future work should add versioned computational tests and cross-reference the research packages after their source and license provenance has been checked. Existing canonical papers and historical notation are intentionally unchanged.

## 7. Executable reference operators

- [Implementation](../code/adaptive_symbols.py)
- [Regression tests](../code/test_adaptive_symbols.py)

Run from the repository root:

```bash
python -m pip install numpy scipy
python -m unittest discover -s code -p test_adaptive_symbols.py -v
```

The new reference module implements matrix Adaptive Pi, its normalized Gram matrix, positive-definite scale/shape separation, bounded geometric volume inversion, scalar algebra and transfer, coordinate differentiation, numerical blind-space extraction and the ordinary complex root with a supplied lifted phase.

Local validation: all 14 unittest methods passed. Coverage includes dimensions 2–16 in flat geometry, constant-curvature surfaces, rejected singular matrices and out-of-domain spherical operations, normalized-coordinate composition, and winding parity. The committed Python blobs were compared against the local tested files.

This is a research API, not a general tensor PDE solver. The generic volume callback must be monotone on its declared interval; the implementation does not prove monotonicity. Floating-point inversion becomes ill-conditioned near saturation; extreme numerical ranges are not certified. Shape decomposition uses positive-definite matrices in an orthonormal reference basis. Blind-space rank depends on the selected tolerance. The phase-root function consumes an already lifted phase, not a phase-unwrapping algorithm or a dynamic-period model. Historical phase-period fields, flat weighted measures and CM/CMA storage remain in their existing research branches.

## 8. Orientation, deformation rates and Curve Memory (v1.1 research extension)

The recovered Adaptive Orientation Tensor completes the right polar decomposition in parallel orthonormal transverse frames:

$$ A=\boldsymbol{\Pi}_a/\pi=\rho_a\mathbf O_a\sqrt{\boldsymbol{\Sigma}_a},\quad \mathbf O_a^T\mathbf O_a=I,\quad P_a=\det\mathbf O_a\in\{-1,1\}. $$

For invertible A, the positive definite square root is unique. O transforms with both input and output frames; parity assumes consistent oriented frames. At caustics the invertible decomposition/rates are undefined. Endpoint parity is not phase winding or a count of caustics.

Let L=A' A^{-1} in parallel frames, with derivative in the declared parameter s. Define

$$ H_a=\operatorname{tr}(L)/m=(\log\rho_a)',\qquad \mathbf S_a=(L+L^T)/2-H_a I. $$

The skew rate is (L-L^T)/2. These are rates of normalized Pi, not raw Jacobi expansion (for J=sA, the raw mean expansion adds 1/s). They are standard polar/velocity-gradient identities, not new physical laws.

The recovered Curve Memory cost uses calligraphic C to distinguish it from the canonical conservation variable. For an interval I and tolerance epsilon:

$$ \mathcal C_a(I,\epsilon)=\min\{B(I,\epsilon),\ \mathcal C_a(I_L,\epsilon)+\mathcal C_a(I_R,\epsilon)+b_{\rm split}\}. $$

Here B must be the actual serialized leaf byte count of a feasible encoding, or infinity if infeasible. The historical recurrence is recovered when split overhead is zero or already charged. The reference minimizes over a fixed midpoint tree, not arbitrary partitions or codecs. All headers/dictionaries/metadata must be accounted for in any end-to-end comparison. It does not itself implement a compressor.

For cubic Hermite interpolation with exact endpoint values and first derivatives, interval width h, and a valid uniform bound M4 on the fourth derivative norm,

$$ \mathcal U_a(I)=M_4h^4/384. $$

Halving h with the same M4 reduces this bound by 16. It is a deterministic interpolation bound, not a probability or an empirical estimator. Floating-point evaluation is not a certified outward-rounded enclosure; endpoint errors, quantization, derivative estimation and rounding require separate accounting.

Reference: [operators](../code/adaptive_symbol_extension.py), [tests](../code/test_adaptive_symbol_extension.py).

Run: python -m unittest discover -s code -p test_adaptive_symbol_extension.py -v

These names recover prior research notation and extend the proposed registry. The earlier definitions and APIs remain intact. No production CAD, optical or compressor integration is implied.
