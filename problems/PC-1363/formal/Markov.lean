import Spectral
import Mathlib.Analysis.Matrix.Normed
import Mathlib.Topology.Algebra.InfiniteSum.Order

open scoped BigOperators Matrix Matrix.Norms.Operator
noncomputable section
namespace PC001363

lemma exp_entry_hasSum {n : ℕ} (A : RateMatrix n) (i j : Fin n) :
    HasSum (fun k : ℕ => (Nat.factorial k : ℝ)⁻¹ * (A ^ k) i j)
      (NormedSpace.exp A i j) := by
  have h := NormedSpace.exp_series_hasSum_exp' (𝕂 := ℝ) A
  let ev : RateMatrix n →ₗ[ℝ] ℝ :=
    { toFun := fun A => A i j
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have he := h.map ev.toAddMonoidHom ev.continuous_of_finiteDimensional
  exact he

lemma matrix_mul_nonneg {n : ℕ} {A B : RateMatrix n}
    (hA : ∀ i j, 0 ≤ A i j) (hB : ∀ i j, 0 ≤ B i j) :
    ∀ i j, 0 ≤ (A * B) i j := by
  intro i j
  rw [Matrix.mul_apply]
  exact Finset.sum_nonneg (fun k _ => mul_nonneg (hA i k) (hB k j))

lemma matrix_pow_nonneg {n : ℕ} (A : RateMatrix n) (hA : ∀ i j, 0 ≤ A i j) :
    ∀ k i j, 0 ≤ (A ^ k) i j := by
  intro k
  induction k with
  | zero => intro i j; simp [Matrix.one_apply]; split <;> norm_num
  | succ k ih => rw [pow_succ]; exact matrix_mul_nonneg ih hA

lemma nonneg_matrix_exp_nonneg {n : ℕ} (A : RateMatrix n) (hA : ∀ i j, 0 ≤ A i j) :
    ∀ i j, 0 ≤ NormedSpace.exp A i j := by
  intro i j
  apply le_hasSum_of_le_sum (exp_entry_hasSum A i j)
  intro s
  exact Finset.sum_nonneg (fun k _ => mul_nonneg (inv_nonneg.mpr (Nat.cast_nonneg _))
    (matrix_pow_nonneg A hA k i j))

lemma nonneg_matrix_exp_pos_of_power {n : ℕ} (A : RateMatrix n)
    (hA : ∀ i j, 0 ≤ A i j) {i j : Fin n} (h : ∃ k, 0 < (A ^ k) i j) :
    0 < NormedSpace.exp A i j := by
  obtain ⟨k, hk⟩ := h
  have hcoeff : 0 < (Nat.factorial k : ℝ)⁻¹ := inv_pos.mpr (by positivity)
  exact (mul_pos hcoeff hk).trans_le
    (le_hasSum (exp_entry_hasSum A i j) k (fun l _ =>
      mul_nonneg (inv_nonneg.mpr (Nat.cast_nonneg _)) (matrix_pow_nonneg A hA l i j)))

lemma matrix_path_positive_power {n : ℕ} (A : RateMatrix n) (hA : ∀ i j, 0 ≤ A i j)
    {i j : Fin n} (hpath : Relation.ReflTransGen (fun u v => 0 < A u v) i j) :
    ∃ k : ℕ, 0 < (A ^ k) i j := by
  induction hpath with
  | refl => exact ⟨0, by simp⟩
  | @tail j k _ hjk ih =>
    obtain ⟨m, hm⟩ := ih
    refine ⟨m+1, ?_⟩
    rw [pow_succ, Matrix.mul_apply]
    exact (mul_pos hm hjk).trans_le (Finset.single_le_sum
      (fun l _ => mul_nonneg (matrix_pow_nonneg A hA m i l) (hA l k)) (Finset.mem_univ j))

lemma exp_scalar_one {n : ℕ} (a : ℝ) :
    NormedSpace.exp (a • (1 : RateMatrix n)) = Real.exp a • (1 : RateMatrix n) := by
  have he : (a • (1 : RateMatrix n)) = Matrix.diagonal (fun _ => a) := by
    ext i j
    simp [Matrix.one_apply, Matrix.diagonal_apply, ite_smul]
  rw [he, Matrix.exp_diagonal]
  ext i j
  simp [Matrix.diagonal_apply, Pi.coe_exp, ← Real.exp_eq_exp_ℝ, Matrix.one_apply]

lemma exp_shift_identity {n : ℕ} (Q : RateMatrix n) (c t : ℝ) :
    NormedSpace.exp (t • Q) = Real.exp (-t*c) •
      NormedSpace.exp (t • (Q + c • (1 : RateMatrix n))) := by
  have hsplit : t • Q = (-t*c) • (1 : RateMatrix n) + t • (Q + c • (1 : RateMatrix n)) := by
    ext i j
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  have hcomm : Commute ((-t*c) • (1 : RateMatrix n)) (t • (Q + c • (1 : RateMatrix n))) :=
    (Commute.one_left _).smul_left (-t*c)
  rw [hsplit, Matrix.exp_add_of_commute _ _ hcomm, exp_scalar_one, Matrix.smul_mul,
    Matrix.one_mul]

lemma generator_shift_nonneg {n : ℕ} (Q : RateMatrix n)
    (hoff : ∀ i j, i ≠ j → 0 ≤ Q i j) :
    ∃ c : ℝ, ∀ i j, 0 ≤ (Q + c • (1 : RateMatrix n)) i j := by
  refine ⟨∑ k, |Q k k|, ?_⟩
  intro i j
  by_cases he : i = j
  · subst j
    simp only [Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul, mul_one]
    have hle : |Q i i| ≤ ∑ k, |Q k k| :=
      Finset.single_le_sum (f := fun k => |Q k k|) (fun k _ => abs_nonneg _) (Finset.mem_univ i)
    have hab := neg_abs_le (Q i i)
    linarith
  · simp [Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply_ne he, hoff i j he]

lemma generator_exp_nonneg {n : ℕ} (Q : RateMatrix n)
    (hoff : ∀ i j, i ≠ j → 0 ≤ Q i j) {t : ℝ} (ht : 0 ≤ t) :
    ∀ i j, 0 ≤ NormedSpace.exp (t • Q) i j := by
  obtain ⟨c, hc⟩ := generator_shift_nonneg Q hoff
  rw [exp_shift_identity Q c t]
  intro i j
  exact mul_nonneg (Real.exp_pos _).le
    (nonneg_matrix_exp_nonneg (t • (Q + c • (1 : RateMatrix n)))
      (fun i j => mul_nonneg ht (hc i j)) i j)

lemma generator_exp_pos {n : ℕ} (Q : RateMatrix n) (p : Fin n → ℝ)
    (hQ : ReversibleGenerator Q p) {t : ℝ} (ht : 0 < t) :
    ∀ i j, 0 < NormedSpace.exp (t • Q) i j := by
  obtain ⟨c, hc⟩ := generator_shift_nonneg Q hQ.offDiagonal_nonneg
  rw [exp_shift_identity Q c t]
  intro i j
  apply mul_pos (Real.exp_pos _)
  let A := t • (Q + c • (1 : RateMatrix n))
  have hA : ∀ i j, 0 ≤ A i j := fun i j => mul_nonneg ht.le (hc i j)
  apply nonneg_matrix_exp_pos_of_power A hA
  apply matrix_path_positive_power A hA
  have hedge : ∀ u v, (u ≠ v ∧ 0 < Q u v) → 0 < A u v := by
    intro u v huv
    change 0 < t * (Q u v + c * (1 : RateMatrix n) u v)
    simpa [Matrix.one_apply_ne huv.1] using mul_pos ht huv.2
  exact Relation.ReflTransGen.mono hedge i j (hQ.irreducible i j)

lemma evolve_zero {n : ℕ} (Q : RateMatrix n) (p : Fin n → ℝ) : evolve Q 0 p = p := by
  simp [evolve]

lemma evolve_add {n : ℕ} (Q : RateMatrix n) (p : Fin n → ℝ) (s t : ℝ) :
    evolve Q t (evolve Q s p) = evolve Q (s+t) p := by
  unfold evolve
  rw [Matrix.vecMul_vecMul, add_smul, Matrix.exp_add_of_commute]
  exact ((Commute.refl Q).smul_left s).smul_right t

lemma evolve_continuous {n : ℕ} (Q : RateMatrix n) (p : Fin n → ℝ) :
    Continuous (fun t => evolve Q t p) := by
  apply continuous_pi
  intro i
  unfold evolve Matrix.vecMul dotProduct
  apply continuous_finsetSum
  intro j _
  apply Continuous.mul continuous_const
  exact (NormedSpace.exp_continuous.comp (continuous_id.smul continuous_const)).matrix_elem j i

lemma rowsum_mul {n : ℕ} (A B : RateMatrix n) (i : Fin n) :
    ∑ j, (A*B) i j = ∑ k, A i k * ∑ j, B k j := by
  simp only [Matrix.mul_apply, Finset.mul_sum]
  rw [Finset.sum_comm]

lemma zero_rowsum_pow {n : ℕ} (Q : RateMatrix n) (hQ : ∀ i, ∑ j, Q i j = 0) :
    ∀ k i, ∑ j, (Q ^ (k+1)) i j = 0 := by
  intro k i
  rw [pow_succ, rowsum_mul]
  simp [hQ]

lemma exp_preserves_rowsum {n : ℕ} (Q : RateMatrix n)
    (hQ : ∀ i, ∑ j, Q i j = 0) (t : ℝ) :
    ∀ i, ∑ j, NormedSpace.exp (t • Q) i j = 1 := by
  intro i
  let row : RateMatrix n →ₗ[ℝ] ℝ :=
    { toFun := fun A => ∑ j, A i j
      map_add' := fun A B => by simp [Matrix.add_apply, Finset.sum_add_distrib]
      map_smul' := fun a A => by simp [Matrix.smul_apply, Finset.mul_sum] }
  have hsum := (NormedSpace.exp_series_hasSum_exp' (𝕂 := ℝ) (t • Q)).map
    row.toAddMonoidHom row.continuous_of_finiteDimensional
  have htQ : ∀ i, ∑ j, (t • Q) i j = 0 := by
    intro i
    simp [Matrix.smul_apply, ← Finset.mul_sum, hQ]
  have hterms : ∀ k : ℕ, row ((Nat.factorial k : ℝ)⁻¹ • (t • Q) ^ k) =
      if k = 0 then 1 else 0 := by
    intro k
    cases k with
    | zero => simp [row, Matrix.one_apply]
    | succ k =>
      change (∑ j, (Nat.factorial (k+1) : ℝ)⁻¹ * ((t • Q) ^ (k+1)) i j) = _
      rw [← Finset.mul_sum, zero_rowsum_pow (t • Q) htQ]
      simp
  have he : HasSum (fun k : ℕ => if k = 0 then (1 : ℝ) else 0)
      (∑ j, NormedSpace.exp (t • Q) i j) := by
    change HasSum (fun k : ℕ => row ((Nat.factorial k : ℝ)⁻¹ • (t • Q) ^ k))
      (∑ j, NormedSpace.exp (t • Q) i j) at hsum
    simpa only [hterms] using hsum
  exact he.unique (hasSum_ite_eq 0 1)

lemma stationary_generator {n : ℕ} (Q : RateMatrix n) (p : Fin n → ℝ)
    (hQ : ReversibleGenerator Q p) : Matrix.vecMul p Q = 0 := by
  funext j
  change (∑ i, p i * Q i j) = 0
  simp_rw [hQ.detailed_balance]
  rw [← Finset.mul_sum, hQ.row_sum_zero, mul_zero]

lemma stationary_pow {n : ℕ} (Q : RateMatrix n) (p : Fin n → ℝ)
    (hQ : Matrix.vecMul p Q = 0) : ∀ k, Matrix.vecMul p (Q ^ (k+1)) = 0 := by
  intro k
  rw [pow_succ', ← Matrix.vecMul_vecMul, hQ, Matrix.zero_vecMul]

lemma stationary_evolve {n : ℕ} (Q : RateMatrix n) (p : Fin n → ℝ)
    (hQ : Matrix.vecMul p Q = 0) (t : ℝ) : evolve Q t p = p := by
  funext j
  let row : RateMatrix n →ₗ[ℝ] ℝ :=
    { toFun := fun A => ∑ i, p i * A i j
      map_add' := fun A B => by simp [Matrix.add_apply, mul_add, Finset.sum_add_distrib]
      map_smul' := fun a A => by simp [Matrix.smul_apply, Finset.mul_sum, mul_left_comm] }
  have hsum := (NormedSpace.exp_series_hasSum_exp' (𝕂 := ℝ) (t • Q)).map
    row.toAddMonoidHom row.continuous_of_finiteDimensional
  have htQ : Matrix.vecMul p (t • Q) = 0 := by rw [Matrix.vecMul_smul, hQ, smul_zero]
  have hterms : ∀ k : ℕ, row ((Nat.factorial k : ℝ)⁻¹ • (t • Q) ^ k) =
      if k = 0 then p j else 0 := by
    intro k
    cases k with
    | zero => simp [row, Matrix.one_apply]
    | succ k =>
      have hz := congrFun (stationary_pow (t • Q) p htQ k) j
      change (∑ i, p i * ((t • Q) ^ (k+1)) i j) = 0 at hz
      change (∑ i, p i * ((Nat.factorial (k+1) : ℝ)⁻¹ * ((t • Q) ^ (k+1)) i j)) = _
      simp_rw [mul_left_comm (p _)]
      rw [← Finset.mul_sum, hz]
      simp
  have he : HasSum (fun k : ℕ => if k = 0 then p j else 0) (evolve Q t p j) := by
    change HasSum (fun k : ℕ => row ((Nat.factorial k : ℝ)⁻¹ • (t • Q) ^ k))
      (evolve Q t p j) at hsum
    simpa only [hterms] using hsum
  exact he.unique (hasSum_ite_eq 0 (p j))

lemma vecMul_mass {n : ℕ} (P : RateMatrix n) (hP : ∀ i, ∑ j, P i j = 1)
    (p : Fin n → ℝ) : ∑ j, Matrix.vecMul p P j = ∑ i, p i := by
  simp only [Matrix.vecMul, dotProduct]
  rw [Finset.sum_comm]
  simp only [← Finset.mul_sum, hP, mul_one]

lemma evolve_mass {n : ℕ} (Q : RateMatrix n) (hQ : ∀ i, ∑ j, Q i j = 0)
    (p : Fin n → ℝ) (t : ℝ) : ∑ i, evolve Q t p i = ∑ i, p i :=
  vecMul_mass _ (exp_preserves_rowsum Q hQ t) p

lemma evolve_nonneg {n : ℕ} (Q : RateMatrix n) (hQ : ∀ i j, i ≠ j → 0 ≤ Q i j)
    (p : Fin n → ℝ) (hp : ∀ i, 0 ≤ p i) {t : ℝ} (ht : 0 ≤ t) :
    ∀ i, 0 ≤ evolve Q t p i := by
  intro i
  unfold evolve Matrix.vecMul dotProduct
  exact Finset.sum_nonneg (fun j _ => mul_nonneg (hp j) (generator_exp_nonneg Q hQ ht j i))

end PC001363
#print axioms PC001363.generator_exp_pos
#print axioms PC001363.evolve_add

#print axioms PC001363.exp_preserves_rowsum
#print axioms PC001363.stationary_evolve
