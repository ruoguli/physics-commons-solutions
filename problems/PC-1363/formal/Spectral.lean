import CutBounds
import Mathlib.Analysis.Matrix.Spectrum
import Mathlib.Tactic.FieldSimp

open scoped BigOperators Matrix
noncomputable section
namespace PC001363

/-- Diagonal units from nonzero real diagonal entries. -/
def diagonalUnit {n : ℕ} (w : Fin n → ℝ) (hw : ∀ i, w i ≠ 0) : (RateMatrix n)ˣ where
  val := Matrix.diagonal w
  inv := Matrix.diagonal (fun i => (w i)⁻¹)
  val_inv := by
    rw [Matrix.diagonal_mul_diagonal, Matrix.diagonal_eq_one]
    funext i
    simp [hw]
  inv_val := by
    rw [Matrix.diagonal_mul_diagonal, Matrix.diagonal_eq_one]
    funext i
    simp [hw]

def HasRealDiagonalization {n : ℕ} (Q : RateMatrix n) : Prop :=
  ∃ U : (RateMatrix n)ˣ, ∃ rates : Fin n → ℝ,
    Q = (U : RateMatrix n) * Matrix.diagonal rates * (↑U⁻¹ : RateMatrix n)

lemma reversible_real_diagonalization {n : ℕ} (Q : RateMatrix n) (p : Fin n → ℝ)
    (hp : ∀ i, 0 < p i) (hQ : ReversibleGenerator Q p) : HasRealDiagonalization Q := by
  let w : Fin n → ℝ := fun i => Real.sqrt (p i)
  have hw : ∀ i, w i ≠ 0 := fun i => ne_of_gt (Real.sqrt_pos.mpr (hp i))
  let D := diagonalUnit w hw
  let S : RateMatrix n := (D : RateMatrix n) * Q * (↑D⁻¹ : RateMatrix n)
  have hSentry : ∀ i j, S i j = w i * Q i j * (w j)⁻¹ := by
    intro i j
    simp [S, D, diagonalUnit, Matrix.diagonal_mul, Matrix.mul_diagonal]
  have hS : S.IsHermitian := by
    apply Matrix.IsHermitian.ext
    intro i j
    simp only [star_trivial, hSentry]
    have hb := hQ.detailed_balance i j
    have hwi : w i ^ 2 = p i := Real.sq_sqrt (hp i).le
    have hwj : w j ^ 2 = p j := Real.sq_sqrt (hp j).le
    rw [← hwi, ← hwj] at hb
    field_simp [hw i, hw j]
    nlinarith [hb]
  let V : (RateMatrix n)ˣ := Unitary.toUnits hS.eigenvectorUnitary
  have hspectral : S = (V : RateMatrix n) * Matrix.diagonal hS.eigenvalues *
      (↑V⁻¹ : RateMatrix n) := by
    simpa [V, Unitary.toUnits, Unitary.conjStarAlgAut_apply, Unitary.star_eq_inv,
      Function.comp_def] using hS.spectral_theorem
  refine ⟨D⁻¹ * V, hS.eigenvalues, ?_⟩
  have hback : Q = (↑D⁻¹ : RateMatrix n) * S * (D : RateMatrix n) := by
    simp [S, Matrix.mul_assoc]
  rw [hspectral] at hback
  simpa only [Units.val_mul, mul_inv_rev, inv_inv, Matrix.mul_assoc] using hback

lemma real_diagonalization_exponential {n : ℕ} (Q : RateMatrix n)
    (U : (RateMatrix n)ˣ) (rates : Fin n → ℝ)
    (hQ : Q = (U : RateMatrix n) * Matrix.diagonal rates * (↑U⁻¹ : RateMatrix n))
    (t : ℝ) :
    NormedSpace.exp (t • Q) = (U : RateMatrix n) *
      Matrix.diagonal (fun i => Real.exp (rates i * t)) * (↑U⁻¹ : RateMatrix n) := by
  have hscale : t • Q = (U : RateMatrix n) *
      Matrix.diagonal (fun i => t * rates i) * (↑U⁻¹ : RateMatrix n) := by
    rw [hQ]
    have hd : Matrix.diagonal (fun i => t * rates i) = t • Matrix.diagonal rates := by
      simpa only [Pi.smul_def, smul_eq_mul] using Matrix.diagonal_smul t rates
    rw [hd, Matrix.mul_smul, Matrix.smul_mul]
  rw [hscale, Matrix.exp_units_conj, Matrix.exp_diagonal]
  have he : NormedSpace.exp (fun i => t * rates i) = (fun i => Real.exp (rates i * t)) := by
    funext i
    rw [Pi.coe_exp, ← Real.exp_eq_exp_ℝ]
    congr 1
    ring
  rw [he]

lemma real_diagonalization_entry {n : ℕ} (Q : RateMatrix n)
    (U : (RateMatrix n)ˣ) (rates : Fin n → ℝ)
    (hQ : Q = (U : RateMatrix n) * Matrix.diagonal rates * (↑U⁻¹ : RateMatrix n)) :
    ∀ t i j, NormedSpace.exp (t • Q) i j =
      ∑ k, (U : RateMatrix n) i k * (↑U⁻¹ : RateMatrix n) k j * Real.exp (rates k * t) := by
  intro t i j
  rw [real_diagonalization_exponential Q U rates hQ t]
  rw [Matrix.mul_apply]
  simp only [Matrix.mul_diagonal]
  apply Finset.sum_congr rfl
  intro k _
  ring

lemma diagonal_sandwich_entry {n : ℕ} (v fa fb : Fin n → ℝ) (M N : RateMatrix n)
    (i : Fin n) :
    Matrix.vecMul (Matrix.vecMul (Matrix.vecMul (Matrix.vecMul v (Matrix.diagonal fa)) M)
      (Matrix.diagonal fb)) N i =
      ∑ a, ∑ b, v a * M a b * N b i * fa a * fb b := by
  have hd : ∀ v f : Fin n → ℝ, Matrix.vecMul v (Matrix.diagonal f) = fun j => v j * f j := by
    intro v f
    funext j
    exact Matrix.vecMul_diagonal v f j
  simp_rw [hd]
  simp only [Matrix.vecMul, dotProduct, Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro a _
  apply Finset.sum_congr rfl
  intro b _
  ring

lemma fin_double_sum {n : ℕ} (f : Fin n → Fin n → ℝ) :
    (∑ a, ∑ b, f a b) = ∑ k : Fin (n*n),
      f (finProdFinEquiv.symm k).1 (finProdFinEquiv.symm k).2 := by
  calc
    (∑ a, ∑ b, f a b) = ∑ ab : Fin n × Fin n, f ab.1 ab.2 :=
      (Fintype.sum_prod_type (fun ab : Fin n × Fin n => f ab.1 ab.2)).symm
    _ = _ := (finProdFinEquiv.symm.sum_comp (fun ab : Fin n × Fin n => f ab.1 ab.2)).symm

/-- The entire two-stage deadline curve shares at most n² real exponential rates. -/
lemma diagonalizable_deadline_affine {n : ℕ} (Qa Qf : RateMatrix n)
    (hQa : HasRealDiagonalization Qa) (hQf : HasRealDiagonalization Qf)
    (p q : Fin n → ℝ) (D : ℝ) :
    HasAffineExpRepresentation
      (fun t i => evolve Qf (D-t) (evolve Qa t p) i - q i) (n ^ 2) := by
  obtain ⟨Ua, alpha, ha⟩ := hQa
  obtain ⟨Uf, beta, hf⟩ := hQf
  let v := Matrix.vecMul p (Ua : RateMatrix n)
  let M : RateMatrix n := (↑Ua⁻¹ : RateMatrix n) * (Uf : RateMatrix n)
  let N : RateMatrix n := (↑Uf⁻¹ : RateMatrix n)
  have hfactor : ∀ t, evolve Qf (D-t) (evolve Qa t p) =
      Matrix.vecMul (Matrix.vecMul (Matrix.vecMul
        (Matrix.vecMul v (Matrix.diagonal (fun a => Real.exp (alpha a * t)))) M)
        (Matrix.diagonal (fun b => Real.exp (beta b * (D-t))))) N := by
    intro t
    unfold evolve
    rw [real_diagonalization_exponential Qa Ua alpha ha,
      real_diagonalization_exponential Qf Uf beta hf]
    simp only [v, M, N, Matrix.vecMul_vecMul, Matrix.mul_assoc]
  have hentry : ∀ t i, evolve Qf (D-t) (evolve Qa t p) i =
      ∑ a, ∑ b, (v a * M a b * N b i * Real.exp (beta b * D)) *
        Real.exp ((alpha a - beta b) * t) := by
    intro t i
    rw [hfactor, diagonal_sandwich_entry]
    apply Finset.sum_congr rfl
    intro a _
    apply Finset.sum_congr rfl
    intro b _
    have he : Real.exp (alpha a * t) * Real.exp (beta b * (D-t)) =
        Real.exp (beta b * D) * Real.exp ((alpha a - beta b) * t) := by
      rw [← Real.exp_add, ← Real.exp_add]
      congr 1
      ring
    calc
      v a * M a b * N b i * Real.exp (alpha a * t) * Real.exp (beta b * (D-t)) =
        (v a * M a b * N b i) *
          (Real.exp (alpha a * t) * Real.exp (beta b * (D-t))) := by ring
      _ = (v a * M a b * N b i * Real.exp (beta b * D)) *
          Real.exp ((alpha a - beta b) * t) := by rw [he]; ring
  rw [pow_two]
  refine ⟨(fun k => alpha (finProdFinEquiv.symm k).1 - beta (finProdFinEquiv.symm k).2),
    (fun i => -q i),
    (fun i k => v (finProdFinEquiv.symm k).1 *
      M (finProdFinEquiv.symm k).1 (finProdFinEquiv.symm k).2 *
      N (finProdFinEquiv.symm k).2 i * Real.exp (beta (finProdFinEquiv.symm k).2 * D)), ?_⟩
  intro t i
  dsimp only
  rw [hentry, fin_double_sum]
  unfold expPoly
  ring

lemma reversible_deadline_affine {n : ℕ} (Qa Qf : RateMatrix n)
    (pa pf p : Fin n → ℝ) (hpa : ∀ i, 0 < pa i) (hpf : ∀ i, 0 < pf i)
    (ha : ReversibleGenerator Qa pa) (hf : ReversibleGenerator Qf pf) (D : ℝ) :
    HasAffineExpRepresentation
      (fun t i => evolve Qf (D-t) (evolve Qa t p) i - pf i) (n ^ 2) :=
  diagonalizable_deadline_affine Qa Qf (reversible_real_diagonalization Qa pa hpa ha)
    (reversible_real_diagonalization Qf pf hpf hf) p pf D

lemma affine_exp_continuous {n k : ℕ} (x : ℝ → Fin n → ℝ)
    (hx : HasAffineExpRepresentation x k) : ∀ i, Continuous (fun t => x t i) := by
  obtain ⟨rates, constants, coeffs, hx⟩ := hx
  intro i
  have he : (fun t => x t i) = (fun t => constants i + expPoly rates (coeffs i) t) :=
    funext (fun t => hx t i)
  rw [he]
  apply Continuous.add continuous_const
  exact continuous_iff_continuousAt.mpr
    (fun t => (expPoly_hasDerivAt rates (coeffs i) t).continuousAt)

/-- The full official finite-cut statement for a pair of reversible generators. -/
lemma reversible_finite_midpoint_test {n : ℕ} (Qa Qf : RateMatrix n)
    (pa pf p : Fin n → ℝ) (hpa : ∀ i, 0 < pa i) (hpf : ∀ i, 0 < pf i)
    (ha : ReversibleGenerator Qa pa) (hf : ReversibleGenerator Qf pf)
    (D eps : ℝ) (hD : 0 < D) :
    let x := fun t i => evolve Qf (D-t) (evolve Qa t p) i - pf i
    let C := thresholdCuts D eps x
    C.Finite ∧ C.ncard ≤ 1 + (1 + n ^ 3) * (1 + n ^ 2) ∧
      ((∃ t ∈ Set.Ioo 0 D, totalVariation (x t) 0 < eps) ↔
        ∃ l r, Consecutive C l r ∧ totalVariation (x (midpoint l r)) 0 < eps) := by
  dsimp only
  have hr := reversible_deadline_affine Qa Qf pa pf p hpa hpf ha hf D
  obtain ⟨hfin, hbound⟩ := square_exp_thresholdCuts_bound D eps _ hD.le hr
  exact ⟨hfin, hbound, threshold_midpoint_criterion D eps _ hD (affine_exp_continuous _ hr) hfin⟩

end PC001363
#print axioms PC001363.reversible_real_diagonalization
#print axioms PC001363.real_diagonalization_entry

#print axioms PC001363.reversible_finite_midpoint_test
