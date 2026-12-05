import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Normed.Algebra.MatrixExponential
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
import Mathlib.Data.Set.Card
import Mathlib.Data.Set.Card.Arithmetic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Push
import Mathlib.Tactic.Convert
import Mathlib.Tactic.Ext
import Lean.Elab.Tactic.Omega

open scoped BigOperators Matrix

noncomputable section

namespace PC001363

abbrev RateMatrix (n : ℕ) := Matrix (Fin n) (Fin n) ℝ

/-- Gibbs probabilities, in units with Boltzmann's constant equal to one. -/
def gibbs {n : ℕ} (energy : Fin n → ℝ) (temperature : ℝ) : Fin n → ℝ :=
  fun i => Real.exp (-energy i / temperature) / ∑ j : Fin n, Real.exp (-energy j / temperature)

/-- The row convention makes `Q i j` the rate from `i` to `j` for distinct states. -/
structure ReversibleGenerator {n : ℕ} (Q : RateMatrix n) (equilibrium : Fin n → ℝ) : Prop where
  offDiagonal_nonneg : ∀ i j, i ≠ j → 0 ≤ Q i j
  row_sum_zero : ∀ i, ∑ j, Q i j = 0
  irreducible : ∀ i j, Relation.ReflTransGen (fun x y => x ≠ y ∧ 0 < Q x y) i j
  detailed_balance : ∀ i j, equilibrium i * Q i j = equilibrium j * Q j i

def evolve {n : ℕ} (Q : RateMatrix n) (t : ℝ) (p : Fin n → ℝ) : Fin n → ℝ :=
  Matrix.vecMul p (NormedSpace.exp (t • Q))

def totalVariation {n : ℕ} (p q : Fin n → ℝ) : ℝ :=
  (∑ i, |p i - q i|) / 2

def allowedAuxiliary (accessible : Set ℝ) (initial target : ℝ) : Set ℝ :=
  {a ∈ accessible | 0 < a ∧ ((a < initial ∧ initial < target) ∨ (target < initial ∧ initial < a))}

def directEntryTimes {n : ℕ} (target : RateMatrix n) (start equilibrium : Fin n → ℝ)
    (tolerance : ℝ) : Set ℝ :=
  {t | 0 ≤ t ∧ totalVariation (evolve target t start) equilibrium ≤ tolerance}

/-- An entry into the tolerance ball at or after the switch, with both stages on the clock. -/
def FinishesEarlier {n : ℕ} (auxiliary target : RateMatrix n) (start equilibrium : Fin n → ℝ)
    (tolerance directTime : ℝ) : Prop :=
  ∃ hold settle : ℝ, 0 < hold ∧ 0 ≤ settle ∧ hold + settle < directTime ∧
    totalVariation (evolve target settle (evolve auxiliary hold start)) equilibrium ≤ tolerance

/-- The zero set of a non-identically-zero function. -/
def nontrivialZeros (f : ℝ → ℝ) : Set ℝ :=
  {t | f t = 0 ∧ ∃ s : ℝ, f s ≠ 0}

def Consecutive (cuts : Set ℝ) (left right : ℝ) : Prop :=
  left ∈ cuts ∧ right ∈ cuts ∧ left < right ∧ Disjoint (Set.Ioo left right) cuts

def midpoint (left right : ℝ) : ℝ := (left + right) / 2

def coordinateCuts {n : ℕ} (horizon : ℝ) (deviation : ℝ → Fin n → ℝ) : Set ℝ :=
  ({0, horizon} : Set ℝ) ∪ ⋃ i : Fin n,
    Set.Icc 0 horizon ∩ nontrivialZeros (fun t => deviation t i)

/-- Fix each coordinate's sign by its value at an interior point of the coordinate gap. -/
def signedThreshold {n : ℕ} (deviation : ℝ → Fin n → ℝ) (tolerance sample : ℝ)
    (t : ℝ) : ℝ :=
  (∑ i, if 0 < deviation sample i then deviation t i else -deviation t i) / 2 - tolerance

def thresholdCuts {n : ℕ} (horizon tolerance : ℝ) (deviation : ℝ → Fin n → ℝ) : Set ℝ :=
  let cuts := coordinateCuts horizon deviation
  cuts ∪ {t | ∃ left right : ℝ, Consecutive cuts left right ∧ t ∈ Set.Ioo left right ∧
    t ∈ nontrivialZeros (signedThreshold deviation tolerance (midpoint left right))}


end PC001363


namespace PC001363

lemma gibbs_pos {n : ℕ} [NeZero n] (energy : Fin n → ℝ) (T : ℝ) (i : Fin n) :
    0 < gibbs energy T i := by
  unfold gibbs
  apply div_pos (Real.exp_pos _)
  exact Finset.sum_pos (fun j _ => Real.exp_pos _) Finset.univ_nonempty

lemma gibbs_sum {n : ℕ} [NeZero n] (energy : Fin n → ℝ) (T : ℝ) :
    ∑ i, gibbs energy T i = 1 := by
  have hz : 0 < ∑ j : Fin n, Real.exp (-energy j / T) :=
    Finset.sum_pos (fun j _ => Real.exp_pos _) Finset.univ_nonempty
  simp only [gibbs, ← Finset.sum_div]
  exact div_self (ne_of_gt hz)

lemma totalVariation_nonneg {n : ℕ} (p q : Fin n → ℝ) :
    0 ≤ totalVariation p q := by
  exact div_nonneg (Finset.sum_nonneg (fun i _ => abs_nonneg _)) (by norm_num)

lemma totalVariation_sub_zero {n : ℕ} (p q : Fin n → ℝ) :
    totalVariation (p - q) 0 = totalVariation p q := by
  simp [totalVariation]

lemma midpoint_mem {l r : ℝ} (h : l < r) : midpoint l r ∈ Set.Ioo l r := by
  simp only [midpoint, Set.mem_Ioo]
  constructor <;> linarith

lemma nontrivialZeros_const (c : ℝ) : nontrivialZeros (fun _ => c) = ∅ := by
  ext t
  simp only [nontrivialZeros, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
  rintro ⟨hc, s, hs⟩
  exact hs hc

lemma finite_of_finset_bound {S : Set ℝ} {k : ℕ}
    (bound : ∀ s : Finset ℝ, (↑s : Set ℝ) ⊆ S → s.card ≤ k) :
    S.Finite ∧ S.ncard ≤ k := by
  classical
  have hf : S.Finite := by
    by_contra h
    obtain ⟨s, hs, hc⟩ := (show S.Infinite from h).exists_subset_card_eq (k+1)
    have hb := bound s hs
    omega
  refine ⟨hf, ?_⟩
  rw [Set.ncard_eq_toFinset_card _ hf]
  exact bound hf.toFinset (by simp)

/-- A Rolle-theorem bound that does not presuppose finiteness of the original zero set. -/
lemma zero_bound_of_derivative {f g : ℝ → ℝ} (hf : ∀ t, HasDerivAt f (g t) t)
    (hg : {t | g t = 0}.Finite) :
    {t | f t = 0}.Finite ∧ {t | f t = 0}.ncard ≤ {t | g t = 0}.ncard + 1 := by
  classical
  apply finite_of_finset_bound
  intro s hs
  have hc : Continuous f := continuous_iff_continuousAt.mpr (fun t => (hf t).continuousAt)
  have hcard : s.card ≤ hg.toFinset.card + 1 := by
    apply Finset.card_le_of_interleaved
    intro x hx y hy hxy _
    obtain ⟨z, hz, hgz⟩ := exists_hasDerivAt_eq_zero hxy hc.continuousOn
      ((hs hx).trans (hs hy).symm) (fun t _ => hf t)
    exact ⟨z, by simpa using hgz, hz⟩
  rwa [Set.ncard_eq_toFinset_card _ hg]

/-- A sum of `k` real exponential terms; repeated exponents and zero coefficients are allowed. -/
def expPoly {k : ℕ} (rates coeffs : Fin k → ℝ) (t : ℝ) : ℝ :=
  ∑ i, coeffs i * Real.exp (rates i * t)

lemma expPoly_hasDerivAt {k : ℕ} (rates coeffs : Fin k → ℝ) (t : ℝ) :
    HasDerivAt (expPoly rates coeffs)
      (expPoly rates (fun i => coeffs i * rates i) t) t := by
  unfold expPoly
  have hh := HasDerivAt.fun_sum (u := Finset.univ) (fun i _ =>
    ((Real.hasDerivAt_exp (rates i * t)).comp t (hasDerivAt_const_mul (rates i))).const_mul
      (coeffs i))
  simpa only [Function.comp_def, mul_assoc, mul_comm (rates _), mul_left_comm] using hh

lemma expPoly_factor {k : ℕ} (rates coeffs : Fin (k+1) → ℝ) (t : ℝ) :
    expPoly rates coeffs t = Real.exp (rates 0 * t) *
      (coeffs 0 + expPoly (fun i : Fin k => rates i.succ - rates 0)
        (fun i => coeffs i.succ) t) := by
  unfold expPoly
  rw [Fin.sum_univ_succ, mul_add, Finset.mul_sum]
  congr 1
  · ring
  · apply Finset.sum_congr rfl
    intro i _
    have he : Real.exp (rates i.succ * t) =
        Real.exp (rates 0 * t) * Real.exp ((rates i.succ - rates 0) * t) := by
      rw [← Real.exp_add]
      congr 1
      ring
    rw [he]
    ring

/-- The global real-zero bound, proved by normalization and Rolle induction. -/
lemma expPoly_zero_bound (k : ℕ) (rates coeffs : Fin k → ℝ)
    (hn : ∃ t, expPoly rates coeffs t ≠ 0) :
    {t | expPoly rates coeffs t = 0}.Finite ∧
      {t | expPoly rates coeffs t = 0}.ncard ≤ k - 1 := by
  induction k with
  | zero =>
      obtain ⟨t, ht⟩ := hn
      simp [expPoly] at ht
  | succ k ih =>
      let a : Fin k → ℝ := fun i => rates i.succ - rates 0
      let c : Fin k → ℝ := fun i => coeffs i.succ
      let g : ℝ → ℝ := fun t => coeffs 0 + expPoly a c t
      let h : ℝ → ℝ := expPoly a (fun i => c i * a i)
      have hd : ∀ t, HasDerivAt g (h t) t := fun t =>
        (expPoly_hasDerivAt a c t).const_add (coeffs 0)
      have he : ∀ t, expPoly rates coeffs t = Real.exp (rates 0 * t) * g t :=
        expPoly_factor rates coeffs
      have hz : {t | expPoly rates coeffs t = 0} = {t | g t = 0} := by
        ext t
        simp only [Set.mem_ofPred_eq, he, mul_eq_zero, Real.exp_ne_zero, false_or]
      by_cases hh : ∃ t, h t ≠ 0
      · obtain ⟨hhf, hhc⟩ := ih a (fun i => c i * a i) hh
        have kp : 0 < k := by
          by_contra hk
          have hk0 : k = 0 := by omega
          subst k
          obtain ⟨t, ht⟩ := hh
          simp [h, expPoly] at ht
        obtain ⟨hgf, hgc⟩ := zero_bound_of_derivative hd hhf
        rw [hz]
        refine ⟨hgf, ?_⟩
        change {t | h t = 0}.ncard ≤ k - 1 at hhc
        omega
      · push Not at hh
        obtain ⟨s, hs⟩ := hn
        have hgs : g s ≠ 0 := by
          intro hc
          rw [he, hc, mul_zero] at hs
          exact hs rfl
        have hgconst : ∀ t, g t = g s := fun t =>
          is_const_of_deriv_eq_zero (fun x => (hd x).differentiableAt)
            (fun x => (hd x).deriv.trans (hh x)) t s
        have hempty : {t | g t = 0} = ∅ := by
          ext t
          simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
          intro ht
          exact hgs ((hgconst t).symm.trans ht)
        rw [hz, hempty]
        simp

/-- A continuous scalar function has a fixed strict sign on a gap with no nontrivial zeros. -/
lemma positive_iff_on_zero_free_gap {f : ℝ → ℝ} {l r s t : ℝ}
    (hc : ContinuousOn f (Set.Ioo l r))
    (hz : ∀ u ∈ Set.Ioo l r, u ∉ nontrivialZeros f)
    (hs : s ∈ Set.Ioo l r) (ht : t ∈ Set.Ioo l r) :
    0 < f s ↔ 0 < f t := by
  have step : ∀ x ∈ Set.Ioo l r, ∀ y ∈ Set.Ioo l r, 0 < f x → 0 < f y := by
    intro x hx y hy hp
    by_contra hn
    have hle : f y ≤ 0 := le_of_not_gt hn
    obtain ⟨z, hzg, hzf⟩ := isPreconnected_Ioo.intermediate_value hy hx hc
      (show (0 : ℝ) ∈ Set.Icc (f y) (f x) from ⟨hle, hp.le⟩)
    exact hz z hzg ⟨hzf, x, ne_of_gt hp⟩
  exact ⟨step s hs t ht, step t ht s hs⟩

/-- The signed expression agrees with TV throughout an original coordinate gap. -/
lemma signedThreshold_eq_on_gap {n : ℕ} (x : ℝ → Fin n → ℝ)
    (eps l r sample : ℝ) (hc : ∀ i, ContinuousOn (fun t => x t i) (Set.Ioo l r))
    (hz : ∀ i, ∀ t ∈ Set.Ioo l r, t ∉ nontrivialZeros (fun u => x u i))
    (hs : sample ∈ Set.Ioo l r) :
    ∀ t ∈ Set.Ioo l r,
      signedThreshold x eps sample t = totalVariation (x t) 0 - eps := by
  intro t ht
  unfold signedThreshold totalVariation
  congr 2
  apply Finset.sum_congr rfl
  intro i _
  have hsign := positive_iff_on_zero_free_gap (hc i) (hz i) hs ht
  simp only [Pi.zero_apply, sub_zero]
  by_cases hp : 0 < x sample i
  · rw [ite_eq_left hp, abs_of_pos (hsign.mp hp)]
  · rw [ite_eq_right hp, abs_of_nonpos (le_of_not_gt (fun h => hp (hsign.mpr h)))]

/-- Every point strictly between finite endpoint cuts lies in a consecutive gap. -/
lemma exists_consecutive_around {C : Set ℝ} {D t : ℝ} (hC : C.Finite)
    (h0 : 0 ∈ C) (hD : D ∈ C) (ht : t ∈ Set.Ioo 0 D) (hnt : t ∉ C) :
    ∃ l r, Consecutive C l r ∧ t ∈ Set.Ioo l r := by
  have hleft : (C ∩ Set.Iic t).Nonempty := ⟨0, h0, ht.1.le⟩
  have hright : (C ∩ Set.Ici t).Nonempty := ⟨D, hD, ht.2.le⟩
  obtain ⟨l, hl⟩ := (hC.inter_of_left (Set.Iic t)).isCompact.exists_isGreatest hleft
  obtain ⟨r, hr⟩ := (hC.inter_of_left (Set.Ici t)).isCompact.exists_isLeast hright
  have hlt : l < t := lt_of_le_of_ne hl.1.2 (by intro he; exact hnt (he ▸ hl.1.1))
  have htr : t < r := lt_of_le_of_ne hr.1.2 (by intro he; exact hnt (he ▸ hr.1.1))
  refine ⟨l, r, ⟨hl.1.1, hr.1.1, hlt.trans htr, ?_⟩, hlt, htr⟩
  apply Set.disjoint_left.mpr
  intro z hz hzc
  rcases le_total z t with hzt | htz
  · have hzl := hl.2 ⟨hzc, hzt⟩
    exact (not_le_of_gt hz.1) hzl
  · have hrz := hr.2 ⟨hzc, htz⟩
    exact (not_le_of_gt hz.2) hrz

/-- Bounds on gap endpoints when all cuts lie in the prescribed time interval. -/
lemma consecutive_interval {C : Set ℝ} {D l r : ℝ}
    (hC : C ⊆ Set.Icc 0 D) (h : Consecutive C l r) :
    0 ≤ l ∧ r ≤ D ∧ midpoint l r ∈ Set.Ioo 0 D := by
  have hl := hC h.1
  have hr := hC h.2.1
  have hm := midpoint_mem h.2.2.1
  exact ⟨hl.1, hr.2, lt_of_le_of_lt hl.1 hm.1, lt_of_lt_of_le hm.2 hr.2⟩

/-- Identically zero sums have no nontrivial roots; all other sums obey the Rolle bound. -/
lemma expPoly_nontrivialZeros_bound {k : ℕ} (rates coeffs : Fin k → ℝ) :
    (nontrivialZeros (expPoly rates coeffs)).Finite ∧
      (nontrivialZeros (expPoly rates coeffs)).ncard ≤ k - 1 := by
  by_cases hn : ∃ t, expPoly rates coeffs t ≠ 0
  · have he : nontrivialZeros (expPoly rates coeffs) =
        {t | expPoly rates coeffs t = 0} := by
      ext t
      simp [nontrivialZeros, hn]
    rw [he]
    exact expPoly_zero_bound k rates coeffs hn
  · have he : nontrivialZeros (expPoly rates coeffs) = ∅ := by
      ext t
      simp [nontrivialZeros, hn]
    rw [he]
    simp

/-- The first cut set is finite with the coordinate-wise exponential zero bound. -/
lemma coordinateCuts_bound {n k : ℕ} (horizon : ℝ) (x : ℝ → Fin n → ℝ)
    (rates : Fin k → ℝ) (coeffs : Fin n → Fin k → ℝ)
    (hx : ∀ t i, x t i = expPoly rates (coeffs i) t) :
    (coordinateCuts horizon x).Finite ∧
      (coordinateCuts horizon x).ncard ≤ 2 + n * (k - 1) := by
  have hz : ∀ i, (nontrivialZeros (fun t => x t i)).Finite ∧
      (nontrivialZeros (fun t => x t i)).ncard ≤ k - 1 := by
    intro i
    simpa only [hx] using expPoly_nontrivialZeros_bound rates (coeffs i)
  let Z : Fin n → Set ℝ := fun i =>
    Set.Icc 0 horizon ∩ nontrivialZeros (fun t => x t i)
  have hzf : ∀ i, (Z i).Finite := fun i => (hz i).1.subset Set.inter_subset_right
  have hzb : ∀ i, (Z i).ncard ≤ k - 1 := fun i =>
    (Set.ncard_le_ncard Set.inter_subset_right (hz i).1).trans (hz i).2
  have hu : (⋃ i, Z i).Finite := Set.finite_iUnion hzf
  have hub : (⋃ i, Z i).ncard ≤ n * (k - 1) := by
    calc
      (⋃ i, Z i).ncard ≤ ∑ i, (Z i).ncard := Set.ncard_iUnion_le_of_fintype Z
      _ ≤ ∑ _i : Fin n, (k - 1) := Finset.sum_le_sum (fun i _ => hzb i)
      _ = n * (k - 1) := by simp
  have hpair : ({0, horizon} : Set ℝ).ncard ≤ 2 := by
    by_cases hh : (0 : ℝ) = horizon
    · simp [← hh]
    · exact (Set.ncard_pair hh).le
  refine ⟨(Set.toFinite ({0, horizon} : Set ℝ)).union hu, ?_⟩
  exact (Set.ncard_union_le ({0, horizon} : Set ℝ) (⋃ i, Z i)).trans
    (Nat.add_le_add hpair hub)

end PC001363

#print axioms PC001363.expPoly_zero_bound
#print axioms PC001363.coordinateCuts_bound
#print axioms PC001363.signedThreshold_eq_on_gap
#print axioms PC001363.exists_consecutive_around
