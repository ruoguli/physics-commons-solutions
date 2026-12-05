import Contraction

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

#print axioms PC001363.finishesEarlier_iff_deadline
#print axioms speedup_iff_threshold_midpoint
