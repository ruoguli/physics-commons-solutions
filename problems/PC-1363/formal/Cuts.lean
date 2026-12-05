import Foundation
import Mathlib.Topology.Separation.Basic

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
#print axioms PC001363.scalar_midpoint_criterion
#print axioms PC001363.coordinate_gap_no_roots

#print axioms PC001363.threshold_midpoint_criterion
