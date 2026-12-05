import Mathlib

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

open scoped BigOperators Matrix
noncomputable section
namespace PC001363

lemma scalar_midpoint_criterion {C : Set ℝ} {D : ℝ} {F : ℝ → ℝ} {eps : ℝ}
    (hC : C.Finite) (h0 : 0 ∈ C) (hD : D ∈ C) (hsub : C ⊆ Set.Icc 0 D)
    (hF : Continuous F)
    (hgap : ∀ l r, Consecutive C l r → ∀ s ∈ Set.Ioo l r,
      ∀ t ∈ Set.Ioo l r, (F s < eps ↔ F t < eps)) :
    (∃ t ∈ Set.Ioo 0 D, F t < eps) ↔
      ∃ l r, Consecutive C l r ∧ F (midpoint l r) < eps := by
  constructor
  · rintro ⟨t, ht, hFt⟩
    have hopen : IsOpen (Set.Ioo 0 D ∩ {u | F u < eps}) :=
      isOpen_Ioo.inter (isOpen_lt hF continuous_const)
    have hne : (Set.Ioo 0 D ∩ {u | F u < eps}).Nonempty := ⟨t, ht, hFt⟩
    have hdense : Dense ((Set.univ : Set ℝ) \ C) := dense_univ.sdiff_finite hC
    obtain ⟨u, hu, huc⟩ := hdense.inter_open_nonempty _ hopen hne
    obtain ⟨l, r, hlr, huLR⟩ := exists_consecutive_around hC h0 hD hu.1 huc.2
    exact ⟨l, r, hlr, (hgap l r hlr u huLR _ (midpoint_mem hlr.2.2.1)).mp hu.2⟩
  · rintro ⟨l, r, hlr, hm⟩
    exact ⟨midpoint l r, (consecutive_interval hsub hlr).2.2, hm⟩

lemma coordinateCuts_subset {n : ℕ} {D : ℝ} (hD : 0 ≤ D) (x : ℝ → Fin n → ℝ) :
    coordinateCuts D x ⊆ Set.Icc 0 D := by
  intro t ht
  rcases ht with ht | ht
  · rcases ht with ht | ht
    · subst t
      exact ⟨le_rfl, hD⟩
    · have he : t = D := Set.mem_singleton_iff.mp ht
      subst t
      exact ⟨hD, le_rfl⟩
  · obtain ⟨i, hi⟩ := Set.mem_iUnion.mp ht
    exact hi.1

lemma coordinateCuts_zero {n : ℕ} (D : ℝ) (x : ℝ → Fin n → ℝ) :
    0 ∈ coordinateCuts D x := by
  exact Or.inl (by simp)

lemma coordinateCuts_horizon {n : ℕ} (D : ℝ) (x : ℝ → Fin n → ℝ) :
    D ∈ coordinateCuts D x := by
  exact Or.inl (by simp)

lemma coordinate_gap_no_roots {n : ℕ} {D l r : ℝ} (hD : 0 ≤ D)
    (x : ℝ → Fin n → ℝ) (h : Consecutive (coordinateCuts D x) l r) :
    ∀ i, ∀ t ∈ Set.Ioo l r, t ∉ nontrivialZeros (fun u => x u i) := by
  intro i t ht hn
  have hc := coordinateCuts_subset hD x
  have hl := hc h.1
  have hr := hc h.2.1
  have htc : t ∈ coordinateCuts D x := Or.inr (Set.mem_iUnion.mpr ⟨i,
    ⟨⟨hl.1.trans ht.1.le, ht.2.le.trans hr.2⟩, hn⟩⟩)
  exact Set.disjoint_left.mp h.2.2.2 ht htc

lemma thresholdCuts_subset {n : ℕ} {D eps : ℝ} (hD : 0 ≤ D)
    (x : ℝ → Fin n → ℝ) : thresholdCuts D eps x ⊆ Set.Icc 0 D := by
  intro t ht
  rcases ht with ht | ⟨l, r, hlr, ht, _⟩
  · exact coordinateCuts_subset hD x ht
  · have hl := coordinateCuts_subset hD x hlr.1
    have hr := coordinateCuts_subset hD x hlr.2.1
    exact ⟨hl.1.trans ht.1.le, ht.2.le.trans hr.2⟩

lemma consecutive_refinement {A B : Set ℝ} {l r u v t : ℝ}
    (hAB : A ⊆ B) (hA : Consecutive A l r) (hB : Consecutive B u v)
    (htA : t ∈ Set.Ioo l r) (htB : t ∈ Set.Ioo u v) :
    l ≤ u ∧ v ≤ r := by
  constructor
  · by_contra hn
    have hul : u < l := lt_of_not_ge hn
    exact Set.disjoint_left.mp hB.2.2.2 ⟨hul, htA.1.trans htB.2⟩ (hAB hA.1)
  · by_contra hn
    have hrv : r < v := lt_of_not_ge hn
    exact Set.disjoint_left.mp hB.2.2.2 ⟨htB.1.trans htA.2, hrv⟩ (hAB hA.2.1)

lemma negative_iff_on_zero_free_gap {f : ℝ → ℝ} {l r s t : ℝ}
    (hc : ContinuousOn f (Set.Ioo l r))
    (hz : ∀ u ∈ Set.Ioo l r, u ∉ nontrivialZeros f)
    (hs : s ∈ Set.Ioo l r) (ht : t ∈ Set.Ioo l r) :
    f s < 0 ↔ f t < 0 := by
  have hneg : nontrivialZeros (fun u => -f u) = nontrivialZeros f := by
    ext u
    simp [nontrivialZeros]
  have hh := positive_iff_on_zero_free_gap hc.neg
    (fun u hu => by change u ∉ nontrivialZeros (fun v => -f v); rw [hneg]; exact hz u hu) hs ht
  simpa only [Pi.neg_apply, neg_pos] using hh

lemma totalVariation_continuous_curve {n : ℕ} (x : ℝ → Fin n → ℝ)
    (hc : ∀ i, Continuous (fun t => x t i)) :
    Continuous (fun t => totalVariation (x t) 0) := by
  simp only [totalVariation, Pi.zero_apply, sub_zero]
  exact (continuous_finsetSum _ (fun i _ => (hc i).abs)).div_const 2

lemma signedThreshold_continuous {n : ℕ} (x : ℝ → Fin n → ℝ) (eps sample : ℝ)
    (hc : ∀ i, Continuous (fun t => x t i)) :
    Continuous (signedThreshold x eps sample) := by
  unfold signedThreshold
  apply Continuous.sub _ continuous_const
  apply Continuous.div_const
  apply continuous_finsetSum
  intro i _
  by_cases hp : 0 < x sample i
  · simp only [hp, ite_true]
    exact hc i
  · simp only [hp, ite_false]
    exact (hc i).neg

/-- Once the official cut set is finite, its midpoint tests exactly detect strict improvement. -/
lemma threshold_midpoint_criterion {n : ℕ} (D eps : ℝ) (x : ℝ → Fin n → ℝ)
    (hD : 0 < D) (hc : ∀ i, Continuous (fun t => x t i))
    (hC : (thresholdCuts D eps x).Finite) :
    (∃ t ∈ Set.Ioo 0 D, totalVariation (x t) 0 < eps) ↔
      ∃ l r, Consecutive (thresholdCuts D eps x) l r ∧
        totalVariation (x (midpoint l r)) 0 < eps := by
  let A := coordinateCuts D x
  let B := thresholdCuts D eps x
  have hAB : A ⊆ B := fun _ ht => Or.inl ht
  have hAf : A.Finite := hC.subset hAB
  have hA0 : 0 ∈ A := coordinateCuts_zero D x
  have hAD : D ∈ A := coordinateCuts_horizon D x
  have hBsub : B ⊆ Set.Icc 0 D := thresholdCuts_subset hD.le x
  apply scalar_midpoint_criterion hC (hAB hA0) (hAB hAD) hBsub
    (totalVariation_continuous_curve x hc)
  intro u v huv s hs t ht
  let z := midpoint u v
  have hzuv : z ∈ Set.Ioo u v := midpoint_mem huv.2.2.1
  have hzD : z ∈ Set.Ioo 0 D := (consecutive_interval hBsub huv).2.2
  have hznA : z ∉ A := fun h => Set.disjoint_left.mp huv.2.2.2 hzuv (hAB h)
  obtain ⟨l, r, hlr, hzl⟩ := exists_consecutive_around hAf hA0 hAD hzD hznA
  have href := consecutive_refinement hAB hlr huv hzl hzuv
  have hinc : Set.Ioo u v ⊆ Set.Ioo l r := fun w hw =>
    ⟨lt_of_le_of_lt href.1 hw.1, lt_of_lt_of_le hw.2 href.2⟩
  let sample := midpoint l r
  let f := signedThreshold x eps sample
  have he : ∀ w ∈ Set.Ioo l r, f w = totalVariation (x w) 0 - eps :=
    signedThreshold_eq_on_gap x eps l r sample (fun i => (hc i).continuousOn)
      (coordinate_gap_no_roots hD.le x hlr) (midpoint_mem hlr.2.2.1)
  have hn : ∀ w ∈ Set.Ioo u v, w ∉ nontrivialZeros f := by
    intro w hw hzero
    have hwb : w ∈ B := Or.inr ⟨l, r, hlr, hinc hw, hzero⟩
    exact Set.disjoint_left.mp huv.2.2.2 hw hwb
  have hiff := negative_iff_on_zero_free_gap
    (signedThreshold_continuous x eps sample hc).continuousOn hn hs ht
  change (f s < 0 ↔ f t < 0) at hiff
  rw [he s (hinc hs), he t (hinc ht)] at hiff
  simpa only [sub_lt_zero] using hiff

end PC001363

open scoped BigOperators Matrix
noncomputable section
namespace PC001363

/-- Affine real-exponential coordinates, with one common rate list. -/
def HasAffineExpRepresentation {n : ℕ} (x : ℝ → Fin n → ℝ) (k : ℕ) : Prop :=
  ∃ rates : Fin k → ℝ, ∃ constants : Fin n → ℝ, ∃ coeffs : Fin n → Fin k → ℝ,
    ∀ t i, x t i = constants i + expPoly rates (coeffs i) t

lemma affine_exp_as_expPoly {k : ℕ} (rates coeffs : Fin k → ℝ) (c t : ℝ) :
    c + expPoly rates coeffs t =
      expPoly (Fin.cons 0 rates) (Fin.cons c coeffs) t := by
  simp [expPoly, Fin.sum_univ_succ]

lemma affine_exp_zero_bound {k : ℕ} (rates coeffs : Fin k → ℝ) (c : ℝ) :
    (nontrivialZeros (fun t => c + expPoly rates coeffs t)).Finite ∧
      (nontrivialZeros (fun t => c + expPoly rates coeffs t)).ncard ≤ k := by
  simp_rw [affine_exp_as_expPoly]
  simpa using expPoly_nontrivialZeros_bound (Fin.cons 0 rates) (Fin.cons c coeffs)

lemma signedThreshold_affine {n k : ℕ} (x : ℝ → Fin n → ℝ)
    (rates : Fin k → ℝ) (constants : Fin n → ℝ) (coeffs : Fin n → Fin k → ℝ)
    (hx : ∀ t i, x t i = constants i + expPoly rates (coeffs i) t)
    (eps sample : ℝ) :
    ∃ c : ℝ, ∃ b : Fin k → ℝ, ∀ t,
      signedThreshold x eps sample t = c + expPoly rates b t := by
  let sig : Fin n → ℝ := fun i => if 0 < x sample i then 1 else -1
  refine ⟨(∑ i, sig i * constants i) / 2 - eps,
    (fun j => (∑ i, sig i * coeffs i j) / 2), ?_⟩
  intro t
  have he : signedThreshold x eps sample t = (∑ i, sig i * x t i) / 2 - eps := by
    unfold signedThreshold
    congr 2
    apply Finset.sum_congr rfl
    intro i _
    by_cases h : 0 < x sample i <;> simp [sig, h]
  have hs : (∑ i, sig i * x t i) = (∑ i, sig i * constants i) +
      expPoly rates (fun j => ∑ i, sig i * coeffs i j) t := by
    simp only [hx, mul_add, Finset.sum_add_distrib, expPoly, Finset.mul_sum]
    congr 1
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro j _
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [he, hs, add_div]
  have hh : expPoly rates (fun j => ∑ i, sig i * coeffs i j) t / 2 =
      expPoly rates (fun j => (∑ i, sig i * coeffs i j) / 2) t := by
    unfold expPoly
    rw [Finset.sum_div]
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [hh]
  ring

lemma consecutive_right_unique {C : Set ℝ} {l r s : ℝ}
    (hr : Consecutive C l r) (hs : Consecutive C l s) : r = s := by
  rcases lt_trichotomy r s with h | h | h
  · exact False.elim (Set.disjoint_left.mp hs.2.2.2 ⟨hr.2.2.1, h⟩ hr.2.1)
  · exact h
  · exact False.elim (Set.disjoint_left.mp hr.2.2.2 ⟨hs.2.2.1, h⟩ hs.2.1)

def consecutivePairs (C : Set ℝ) : Set (ℝ × ℝ) :=
  {p | Consecutive C p.1 p.2}

lemma consecutivePairs_finite {C : Set ℝ} (hC : C.Finite) :
    (consecutivePairs C).Finite := by
  apply (hC.prod hC).subset
  intro p hp
  exact ⟨hp.1, hp.2.1⟩

lemma consecutivePairs_bound {C : Set ℝ} {D : ℝ} (hC : C.Finite)
    (hD : D ∈ C) (hupper : ∀ t ∈ C, t ≤ D) :
    (consecutivePairs C).ncard ≤ C.ncard - 1 := by
  have hmap : ∀ p ∈ consecutivePairs C, p.1 ∈ C \ {D} := by
    intro p hp
    refine ⟨hp.1, ?_⟩
    intro he
    have heq : p.1 = D := Set.mem_singleton_iff.mp he
    have hh := hupper p.2 hp.2.1
    have hlt := hp.2.2.1
    rw [heq] at hlt
    exact (not_le_of_gt hlt) hh
  have hinj : Set.InjOn Prod.fst (consecutivePairs C) := by
    intro p hp q hq he
    apply Prod.ext he
    change Consecutive C p.1 p.2 at hp
    exact consecutive_right_unique (by simpa only [he] using hp) hq
  have hb := Set.ncard_le_ncard_of_injOn Prod.fst hmap hinj hC.sdiff
  rwa [Set.ncard_sdiff_singleton_of_mem hD] at hb

/-- Abstract union bound over the gaps of the original coordinate cut set. -/
lemma thresholdCuts_bound_of_roots {n : ℕ} (D eps : ℝ) (x : ℝ → Fin n → ℝ)
    (hD : 0 ≤ D) (hA : (coordinateCuts D x).Finite) (K : ℕ)
    (hroots : ∀ sample, (nontrivialZeros (signedThreshold x eps sample)).Finite ∧
      (nontrivialZeros (signedThreshold x eps sample)).ncard ≤ K) :
    (thresholdCuts D eps x).Finite ∧
      (thresholdCuts D eps x).ncard ≤ (coordinateCuts D x).ncard +
        ((coordinateCuts D x).ncard - 1) * K := by
  classical
  let A := coordinateCuts D x
  let J := consecutivePairs A
  have hJ : J.Finite := consecutivePairs_finite hA
  letI : Fintype J := hJ.fintype
  let Z : J → Set ℝ := fun p => Set.Ioo p.1.1 p.1.2 ∩
    nontrivialZeros (signedThreshold x eps (midpoint p.1.1 p.1.2))
  have hZ : ∀ p : J, (Z p).Finite := fun p => (hroots _).1.subset Set.inter_subset_right
  have hZb : ∀ p : J, (Z p).ncard ≤ K := fun p =>
    (Set.ncard_le_ncard Set.inter_subset_right (hroots _).1).trans (hroots _).2
  have he : thresholdCuts D eps x = A ∪ ⋃ p : J, Z p := by
    ext t
    constructor
    · rintro (ht | ⟨l, r, hlr, htr, htroot⟩)
      · exact Or.inl ht
      · exact Or.inr (Set.mem_iUnion.mpr ⟨⟨(l,r), hlr⟩, htr, htroot⟩)
    · rintro (ht | ht)
      · exact Or.inl ht
      · obtain ⟨p, hp⟩ := Set.mem_iUnion.mp ht
        exact Or.inr ⟨p.1.1, p.1.2, p.2, hp.1, hp.2⟩
  have hJcard : Fintype.card J = J.ncard := by
    rw [← Nat.card_eq_fintype_card, Nat.card_coe_set_eq]
  have hJb : Fintype.card J ≤ A.ncard - 1 := by
    rw [hJcard]
    exact consecutivePairs_bound hA (coordinateCuts_horizon D x)
      (fun t ht => (coordinateCuts_subset hD x ht).2)
  have hUb : (⋃ p : J, Z p).ncard ≤ (A.ncard - 1) * K := by
    calc
      (⋃ p : J, Z p).ncard ≤ ∑ p : J, (Z p).ncard := Set.ncard_iUnion_le_of_fintype Z
      _ ≤ ∑ _p : J, K := Finset.sum_le_sum (fun p _ => hZb p)
      _ = Fintype.card J * K := by simp
      _ ≤ (A.ncard - 1) * K := Nat.mul_le_mul_right K hJb
  rw [he]
  exact ⟨hA.union (Set.finite_iUnion hZ),
    (Set.ncard_union_le A (⋃ p : J, Z p)).trans (Nat.add_le_add_left hUb _)⟩

lemma affine_exp_thresholdCuts_bound {n k : ℕ} (D eps : ℝ) (x : ℝ → Fin n → ℝ)
    (hD : 0 ≤ D) (hx : HasAffineExpRepresentation x k) :
    (thresholdCuts D eps x).Finite ∧
      (thresholdCuts D eps x).ncard ≤ 1 + (1 + n * k) * (1 + k) := by
  obtain ⟨rates, constants, coeffs, hx⟩ := hx
  have hp : ∀ t i, x t i =
      expPoly (Fin.cons 0 rates) (Fin.cons (constants i) (coeffs i)) t := by
    intro t i
    rw [hx, affine_exp_as_expPoly]
  obtain ⟨hA, hb⟩ := coordinateCuts_bound D x (Fin.cons 0 rates)
    (fun i => Fin.cons (constants i) (coeffs i)) hp
  have hroots : ∀ sample, (nontrivialZeros (signedThreshold x eps sample)).Finite ∧
      (nontrivialZeros (signedThreshold x eps sample)).ncard ≤ k := by
    intro sample
    obtain ⟨c, b, he⟩ := signedThreshold_affine x rates constants coeffs hx eps sample
    have hefun : signedThreshold x eps sample = (fun t => c + expPoly rates b t) := funext he
    rw [hefun]
    exact affine_exp_zero_bound rates b c
  obtain ⟨hfin, hc⟩ := thresholdCuts_bound_of_roots D eps x hD hA k hroots
  refine ⟨hfin, ?_⟩
  have hb' : (coordinateCuts D x).ncard ≤ 2 + n * k := by simpa using hb
  have hgap : (coordinateCuts D x).ncard - 1 ≤ 1 + n * k := by omega
  calc
    (thresholdCuts D eps x).ncard ≤ (coordinateCuts D x).ncard +
      ((coordinateCuts D x).ncard - 1) * k := hc
    _ ≤ (2 + n * k) + (1 + n * k) * k :=
      Nat.add_le_add hb' (Nat.mul_le_mul_right k hgap)
    _ = 1 + (1 + n * k) * (1 + k) := by ring

lemma square_exp_thresholdCuts_bound {n : ℕ} (D eps : ℝ) (x : ℝ → Fin n → ℝ)
    (hD : 0 ≤ D) (hx : HasAffineExpRepresentation x (n ^ 2)) :
    (thresholdCuts D eps x).Finite ∧
      (thresholdCuts D eps x).ncard ≤ 1 + (1 + n ^ 3) * (1 + n ^ 2) := by
  have hpow : n * n ^ 2 = n ^ 3 := by ring
  simpa only [hpow] using affine_exp_thresholdCuts_bound D eps x hD hx

end PC001363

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

open scoped BigOperators Matrix Matrix.Norms.Operator Topology
open Filter
noncomputable section
namespace PC001363

lemma continuous_strict_before {f : ℝ → ℝ} {u eps : ℝ}
    (hf : Continuous f) (hu : 0 < u) (h : f u < eps) :
    ∃ s : ℝ, 0 ≤ s ∧ s < u ∧ f s < eps := by
  have hev : ∀ᶠ s in 𝓝 u, f s < eps := hf.continuousAt (gt_mem_nhds h)
  obtain ⟨l, r, ⟨hlu, hur⟩, hsub⟩ := hev.exists_Ioo_subset
  let b := max l 0
  have hbu : b < u := max_lt hlu hu
  obtain ⟨s, hbs, hsu⟩ := exists_between hbu
  refine ⟨s, (le_max_right l 0).trans hbs.le, hsu, ?_⟩
  exact hsub ⟨lt_of_le_of_lt (le_max_left l 0) hbs, hsu.trans hur⟩

/-- All times are on the same clock; strict contraction removes equality at the deadline. -/
lemma finishesEarlier_iff_deadline {n : ℕ} [NeZero n] (Qa Qf : RateMatrix n)
    (pa q p : Fin n → ℝ) (ha : ReversibleGenerator Qa pa) (hf : ReversibleGenerator Qf q)
    (hp : (∑ i, p i) = ∑ i, q i) (D eps : ℝ) (heps : 0 < eps) :
    FinishesEarlier Qa Qf p q eps D ↔
      ∃ t ∈ Set.Ioo 0 D,
        totalVariation (fun i => evolve Qf (D-t) (evolve Qa t p) i - q i) 0 < eps := by
  constructor
  · rintro ⟨hold, settle, hhold, hsettle, hearly, hclose⟩
    refine ⟨hold, ⟨hhold, by linarith⟩, ?_⟩
    let x := evolve Qf settle (evolve Qa hold p)
    have hxmass : (∑ i, x i) = ∑ i, q i := by
      dsimp [x]
      rw [evolve_mass Qf hf.row_sum_zero, evolve_mass Qa ha.row_sum_zero, hp]
    have hremain : 0 < D - (hold + settle) := by linarith
    have hlt := target_after_positive_time_lt Qf q x hf hxmass eps (D-(hold+settle))
      heps hremain hclose
    have htime : settle + (D-(hold+settle)) = D-hold := by ring
    dsimp [x] at hlt
    rw [evolve_add, htime] at hlt
    simpa only [totalVariation, Pi.zero_apply, sub_zero] using hlt
  · rintro ⟨hold, hhold, hclose⟩
    let prep := evolve Qa hold p
    have hcont : Continuous (fun s => totalVariation (evolve Qf s prep) q) := by
      unfold totalVariation
      apply Continuous.div_const
      apply continuous_finsetSum
      intro i _
      exact (((continuous_apply i).comp (evolve_continuous Qf prep)).sub continuous_const).abs
    have hlast : totalVariation (evolve Qf (D-hold) prep) q < eps := by
      simpa only [prep, totalVariation, Pi.zero_apply, sub_zero] using hclose
    obtain ⟨settle, hs0, hst, hdist⟩ := continuous_strict_before hcont (sub_pos.mpr hhold.2) hlast
    exact ⟨hold, settle, hhold.1, hs0, by linarith, hdist.le⟩

end PC001363

open PC001363 in
 theorem speedup_iff_threshold_midpoint {n : ℕ} [NeZero n]
    (energy : Fin n → ℝ) (generator : ℝ → RateMatrix n) (accessible : Set ℝ)
    (initial target tolerance : ℝ)
    (initial_pos : 0 < initial) (target_pos : 0 < target)
    (target_generator : ReversibleGenerator (generator target) (gibbs energy target))
    (auxiliary_generator : ∀ a ∈ allowedAuxiliary accessible initial target,
      ReversibleGenerator (generator a) (gibbs energy a))
    (tolerance_pos : 0 < tolerance)
    (tolerance_small : tolerance < totalVariation (gibbs energy initial) (gibbs energy target)) :
    let start := gibbs energy initial
    let equilibrium := gibbs energy target
    let Qf := generator target
    ∃ d : ℝ, 0 < d ∧ IsLeast (directEntryTimes Qf start equilibrium tolerance) d ∧
      ∀ a ∈ allowedAuxiliary accessible initial target,
        let Qa := generator a
        let deviation := fun t i => evolve Qf (d - t) (evolve Qa t start) i - equilibrium i
        let cuts := thresholdCuts d tolerance deviation
        cuts.Finite ∧ cuts.ncard ≤ 1 + (1 + n ^ 3) * (1 + n ^ 2) ∧
        (FinishesEarlier Qa Qf start equilibrium tolerance d ↔
          ∃ left right : ℝ, Consecutive cuts left right ∧
            totalVariation (deviation (midpoint left right)) 0 < tolerance) := by
  have hmass : (∑ i, gibbs energy initial i) = ∑ i, gibbs energy target i := by
    rw [gibbs_sum, gibbs_sum]
  obtain ⟨d, hd, hleast⟩ := exists_positive_direct_entry (generator target) (gibbs energy target)
    (gibbs energy initial) target_generator hmass tolerance tolerance_pos tolerance_small
  refine ⟨d, hd, hleast, ?_⟩
  intro a ha
  obtain ⟨hfin, hbound, hiff⟩ := reversible_finite_midpoint_test (generator a) (generator target)
    (gibbs energy a) (gibbs energy target) (gibbs energy initial)
    (gibbs_pos energy a) (gibbs_pos energy target) (auxiliary_generator a ha)
    target_generator d tolerance hd
  refine ⟨hfin, hbound, ?_⟩
  exact (finishesEarlier_iff_deadline (generator a) (generator target) (gibbs energy a)
    (gibbs energy target) (gibbs energy initial) (auxiliary_generator a ha) target_generator
    hmass d tolerance tolerance_pos).trans hiff

#print axioms speedup_iff_threshold_midpoint
