import Markov
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Topology.Order.Monotone

open scoped BigOperators Matrix Matrix.Norms.Operator Topology
open Filter
noncomputable section
namespace PC001363

lemma vecMul_l1_bound {n : ℕ} (P : RateMatrix n) (r : ℝ)
    (hP : ∀ i j, 0 ≤ P i j) (hr : ∀ i, ∑ j, P i j = r) (x : Fin n → ℝ) :
    (∑ j, |Matrix.vecMul x P j|) ≤ r * ∑ i, |x i| := by
  calc
    (∑ j, |Matrix.vecMul x P j|) ≤ ∑ j, ∑ i, |x i * P i j| := by
      apply Finset.sum_le_sum
      intro j _
      change |∑ i, x i * P i j| ≤ ∑ i, |x i * P i j|
      exact Finset.abs_sum_le_sum_abs (fun i => x i * P i j) Finset.univ
    _ = ∑ j, ∑ i, |x i| * P i j := by
      simp_rw [abs_mul, abs_of_nonneg (hP _ _)]
    _ = ∑ i, |x i| * ∑ j, P i j := by rw [Finset.sum_comm]; simp [Finset.mul_sum]
    _ = r * ∑ i, |x i| := by simp [hr, Finset.mul_sum, mul_comm]

lemma positive_stochastic_contraction {n : ℕ} [NeZero n] (P : RateMatrix n)
    (hP : ∀ i j, 0 < P i j) (hrow : ∀ i, ∑ j, P i j = 1) :
    ∃ r : ℝ, 0 ≤ r ∧ r < 1 ∧ ∀ x : Fin n → ℝ, (∑ i, x i) = 0 →
      (∑ j, |Matrix.vecMul x P j|) ≤ r * ∑ i, |x i| := by
  let m : ℝ := Finset.univ.inf' Finset.univ_nonempty (fun ij : Fin n × Fin n => P ij.1 ij.2)
  have hmpos : 0 < m := (Finset.lt_inf'_iff _).mpr (fun ij _ => hP ij.1 ij.2)
  have hm : ∀ i j, m ≤ P i j := fun i j => Finset.inf'_le _ (Finset.mem_univ (i,j))
  have hn : (0 : ℝ) < n := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne n)
  have hnm : (n : ℝ) * m ≤ 1 := by
    have hsum := Finset.sum_le_sum (s := Finset.univ)
      (fun j _ => hm (0 : Fin n) j)
    simpa [hrow] using hsum
  let c := m / 2
  let r := 1 - (n : ℝ) * c
  have hr0 : 0 ≤ r := by dsimp [r, c]; nlinarith
  have hr1 : r < 1 := by dsimp [r, c]; nlinarith [mul_pos hn hmpos]
  refine ⟨r, hr0, hr1, ?_⟩
  intro x hx
  let B : RateMatrix n := fun i j => P i j - c
  have hB : ∀ i j, 0 ≤ B i j := by
    intro i j
    have hh := hm i j
    dsimp [B,c]
    linarith
  have hBr : ∀ i, ∑ j, B i j = r := by
    intro i
    simp [B, r, Finset.sum_sub_distrib, hrow]
  have he : Matrix.vecMul x B = Matrix.vecMul x P := by
    funext j
    change (∑ i, x i * (P i j - c)) = ∑ i, x i * P i j
    simp [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hx]
  rw [← he]
  exact vecMul_l1_bound B r hB hBr x

lemma target_tv_contraction {n : ℕ} [NeZero n] (Q : RateMatrix n) (q : Fin n → ℝ)
    (hQ : ReversibleGenerator Q q) (t : ℝ) (ht : 0 < t) :
    ∃ r : ℝ, 0 ≤ r ∧ r < 1 ∧ ∀ p : Fin n → ℝ,
      (∑ i, p i) = ∑ i, q i →
      totalVariation (evolve Q t p) q ≤ r * totalVariation p q := by
  obtain ⟨r, hr0, hr1, hb⟩ := positive_stochastic_contraction (NormedSpace.exp (t • Q))
    (generator_exp_pos Q q hQ ht) (exp_preserves_rowsum Q hQ.row_sum_zero t)
  refine ⟨r, hr0, hr1, ?_⟩
  intro p hp
  have hz : (∑ i, (p-q) i) = 0 := by simp [Pi.sub_apply, Finset.sum_sub_distrib, hp]
  have hv := hb (p-q) hz
  have he : Matrix.vecMul (p-q) (NormedSpace.exp (t • Q)) = evolve Q t p - q := by
    rw [Matrix.sub_vecMul]
    exact congrArg (fun z => evolve Q t p - z) (stationary_evolve Q q (stationary_generator Q q hQ) t)
  rw [he] at hv
  unfold totalVariation
  simp only [Pi.sub_apply] at hv
  linarith

lemma target_after_positive_time_lt {n : ℕ} [NeZero n] (Q : RateMatrix n) (q p : Fin n → ℝ)
    (hQ : ReversibleGenerator Q q) (hp : (∑ i, p i) = ∑ i, q i)
    (eps t : ℝ) (heps : 0 < eps) (ht : 0 < t) (hd : totalVariation p q ≤ eps) :
    totalVariation (evolve Q t p) q < eps := by
  obtain ⟨r, hr0, hr1, h⟩ := target_tv_contraction Q q hQ t ht
  have hb := h p hp
  have hm := mul_le_mul_of_nonneg_left hd hr0
  have hh : r * eps < eps := by nlinarith
  exact (hb.trans hm).trans_lt hh

lemma evolve_integer_tv_bound {n : ℕ} [NeZero n] (Q : RateMatrix n) (q p : Fin n → ℝ)
    (hQ : ReversibleGenerator Q q) (hp : (∑ i, p i) = ∑ i, q i) :
    ∃ r : ℝ, 0 ≤ r ∧ r < 1 ∧ ∀ k : ℕ,
      totalVariation (evolve Q k p) q ≤ r ^ k * totalVariation p q := by
  obtain ⟨r, hr0, hr1, hb⟩ := target_tv_contraction Q q hQ 1 (by norm_num)
  refine ⟨r, hr0, hr1, ?_⟩
  intro k
  induction k with
  | zero => simp [evolve_zero]
  | succ k ih =>
    have hmass : (∑ i, evolve Q k p i) = ∑ i, q i :=
      (evolve_mass Q hQ.row_sum_zero p k).trans hp
    have hstep := hb (evolve Q k p) hmass
    rw [evolve_add] at hstep
    have hm := mul_le_mul_of_nonneg_left ih hr0
    have he : (k+1 : ℕ) = k+1 := rfl
    simpa only [Nat.cast_add, Nat.cast_one, pow_succ, mul_assoc, mul_left_comm r] using hstep.trans hm

lemma exists_positive_direct_entry {n : ℕ} [NeZero n] (Q : RateMatrix n) (q p : Fin n → ℝ)
    (hQ : ReversibleGenerator Q q) (hp : (∑ i, p i) = ∑ i, q i)
    (eps : ℝ) (heps : 0 < eps) (hsmall : eps < totalVariation p q) :
    ∃ D : ℝ, 0 < D ∧ IsLeast (directEntryTimes Q p q eps) D := by
  obtain ⟨r, hr0, hr1, hbound⟩ := evolve_integer_tv_bound Q q p hQ hp
  have hlim : Tendsto (fun k : ℕ => r ^ k * totalVariation p q) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hr0 hr1).mul_const (totalVariation p q)
  have hlt : ∀ᶠ k : ℕ in atTop, r ^ k * totalVariation p q < eps :=
    hlim.eventually (gt_mem_nhds heps)
  obtain ⟨k, hk⟩ := hlt.exists
  have hne : (directEntryTimes Q p q eps).Nonempty :=
    ⟨k, Nat.cast_nonneg _, (hbound k).trans hk.le⟩
  have hcont : Continuous (fun t => totalVariation (evolve Q t p) q) := by
    unfold totalVariation
    apply Continuous.div_const
    apply continuous_finsetSum
    intro i _
    exact (((continuous_apply i).comp (evolve_continuous Q p)).sub continuous_const).abs
  have hclosed : IsClosed (directEntryTimes Q p q eps) :=
    isClosed_Ici.inter (isClosed_le hcont continuous_const)
  have hbdd : BddBelow (directEntryTimes Q p q eps) := ⟨0, fun t ht => ht.1⟩
  have hleast := hclosed.isLeast_csInf hne hbdd
  refine ⟨sInf (directEntryTimes Q p q eps), ?_, hleast⟩
  have hnonneg := hleast.1.1
  have hnezero : sInf (directEntryTimes Q p q eps) ≠ 0 := by
    intro he
    have hbad := hleast.1.2
    rw [he, evolve_zero] at hbad
    exact (not_le_of_gt hsmall) hbad
  exact lt_of_le_of_ne hnonneg (Ne.symm hnezero)

end PC001363
#print axioms PC001363.target_tv_contraction
#print axioms PC001363.exists_positive_direct_entry
