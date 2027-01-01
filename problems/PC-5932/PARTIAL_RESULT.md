# PC-005932: exact two-stream Eckart special case

## Scope

This is a **partial result** for the open heat-flow-inertia part of PC-005932. It does not solve the kinetic PIC problem or determine a threshold in upstream magnetization. It gives an exact local stress decomposition for a cold, monoenergetic two-stream model that isolates the `yz` component entering the out-of-plane Ohm-law divergence `∂_z Q^{yz}`.

Use metric `η = diag(-1,1,1,1)` and coordinates `(t,y,x,z)`, where `y` is out of plane and `z` is the inflow direction. Let two electron streams have invariant stream weights

```
ν_± = n(1±δ)/2,       |δ|<1,
```

and four-velocities

```
u_±^μ = γ(1,v,0,±w),    γ=(1-v²-w²)^(-1/2),    v²+w²<1.
```

Thus both streams have the same current-carrying out-of-plane drift `v` and opposite inflow velocities `±w`. The symbol `n` is the sum of invariant stream weights; it is not the Eckart proper density.

## Exact derivation

The particle current and stress tensor are

```
N^μ = nγ(1,v,0,δw),
T^{μν} = Σ_± ν_± u_±^μ u_±^ν.
```

Define

```
D0 = 1-v²-w²,
Dδ = 1-v²-δ²w²,
N_E = sqrt(-N·N) = nγ sqrt(Dδ),
U^μ = N^μ/N_E.
```

For the Eckart projection

```
Δ^μ_ν = δ^μ_ν + U^μ U_ν,
q^μ = -Δ^μ_ν T^{νρ}U_ρ,
P^{μν}=Δ^μ_α Δ^ν_β T^{αβ},
Q^{μν}=q^μU^ν+q^νU^μ,
```

direct contraction gives the out-of-plane/inflow cross components

```
P^{yz} = n δ v w³(1-δ²)(1-v²) /
         [D0 Dδ²],

Q^{yz} = -n δ v w³(1-δ²)(1-v²+δ²w²) /
         [D0 Dδ²].
```

Therefore, for `δ v w ≠ 0`,

```
Q^{yz}/P^{yz} = -(1 + δ²w²/(1-v²)).
```

Since `w² < 1-v²` and `|δ|<1`, this implies

```
1 < |Q^{yz}/P^{yz}| < 2.
```

The sum that enters the total stress is

```
(P+Q)^{yz} = -n δ³ v w⁵(1-δ²) / [D0 Dδ²].
```

For a locally symmetric X-line, take `δ→0` while `v,w,n` remain smooth. Then

```
P^{yz} = C δ + O(δ³),
Q^{yz} = -C δ + O(δ³),
C = n v w³ / [D0(1-v²)].
```

If `δ(z)` crosses zero smoothly, the exact sum is a smooth prefactor times `δ³`; its derivative vanishes at the crossing. Therefore `∂_z Q^{yz}=-∂_zP^{yz}` exactly at `δ=0`. Near the crossing the correction is `O(δ²∂_zδ)+O(δ³)` for bounded smooth prefactors. The two separately comparable contributions cancel at leading order in the total stress; a large `Q` term by itself does not establish that heat-flow inertia dominates the reconnection electric field.

## Physical interpretation and limits

The exact special case supplies a concrete cold counter-stream example in which the Eckart heat-flow cross stress is comparable to, and slightly larger in magnitude than, the projected pressure cross stress. It gives a checkable kinematic relation for the orbit mixture: an imbalance `δ` between two populations with opposite inflow velocities and a shared current-carrying drift generates both terms, with opposite leading signs.

This does **not** identify the orbit-resolved contribution in a kinetic reconnection layer, does not map `(v,w,δ)` to upstream magnetization `σ`, and does not include finite temperature, orbit spreading, electromagnetic forces, time derivatives, or the possible `∂_x Q^{yx}` term. Consequently it cannot answer whether `∂_j Q^{yj}` sustains the actual PIC electric field at high `σ`; it is an exact local partial result that narrows the possible interpretation of the open question.
