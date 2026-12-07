import Mathlib

open Filter
open scoped Topology

namespace PC1838Check

noncomputable section

def dirac (q : ℕ) : ℝ :=
  (3 / 4) * (6 / (Real.pi * (q : ℝ))) ^ (1 / 3 : ℝ)

def cubeLower : ℝ := 789 / 1120 + 3 * Real.pi / 40

def radialMoment (power : ℝ) : ℝ :=
  Real.pi / (2 * (power + 1))
    - 3 * Real.pi / (4 * (power + 2))
    + 1 / (power + 3) - 1 / (8 * (power + 4))

theorem radialMomentValues :
    4 * radialMoment 1 = 9 / 10 ∧
    1 - 8 * radialMoment 2 = (5 * Real.pi - 13) / 30 ∧
    1 / 2 - 8 * radialMoment 4 = Real.pi / 5 - 29 / 56 := by
  refine ⟨?_, ?_, ?_⟩ <;> unfold radialMoment <;> ring

theorem cubeMoments :
    (9 / 10 : ℝ) + (3 / 4) * ((5 * Real.pi - 13) / 30)
      - (1 / 4) * (Real.pi / 5 - 29 / 56) = cubeLower := by
  unfold cubeLower
  ring

theorem cubeLower_gt : (47 / 50 : ℝ) < cubeLower := by
  unfold cubeLower
  linarith [Real.pi_gt_d4]

theorem dirac_lt (q : ℕ) (hq : 0 < q) : dirac q < 15 / 16 := by
  have hqReal : (1 : ℝ) ≤ q := by exact_mod_cast hq
  have hpi : 0 < Real.pi := Real.pi_pos
  have hdenom : Real.pi ≤ Real.pi * (q : ℝ) := by nlinarith
  have hpos : 0 < Real.pi * (q : ℝ) := hpi.trans_le hdenom
  have hbase : 6 / (Real.pi * (q : ℝ)) < (5 / 4 : ℝ) ^ (3 : ℕ) := by
    apply (div_lt_iff₀ hpos).2
    norm_num
    linarith [Real.pi_gt_d2]
  have hpow :
      (6 / (Real.pi * (q : ℝ))) ^ (1 / 3 : ℝ) <
        ((5 / 4 : ℝ) ^ (3 : ℕ)) ^ (1 / 3 : ℝ) :=
    Real.rpow_lt_rpow (by positivity) hbase (by norm_num)
  have hroot : ((5 / 4 : ℝ) ^ (3 : ℕ)) ^ (1 / 3 : ℝ) = 5 / 4 := by
    calc
      ((5 / 4 : ℝ) ^ (3 : ℕ)) ^ (1 / 3 : ℝ) =
          ((5 / 4 : ℝ) ^ (3 : ℝ)) ^ (1 / 3 : ℝ) := by
            rw [← Real.rpow_natCast]
            norm_num
      _ = (5 / 4 : ℝ) ^ ((3 : ℝ) * (1 / 3 : ℝ)) := by
            rw [Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 5 / 4)]
      _ = 5 / 4 := by norm_num
  rw [hroot] at hpow
  unfold dirac
  linarith

theorem scalarObstruction (q : ℕ) (hq : 0 < q) (constant : ℝ)
    (side missing variation normalizedNegativeEnergy : ℕ → ℝ) (correction : ℝ → ℝ)
    (hSide : Tendsto side atTop (𝓝 1))
    (hMissing : Tendsto missing atTop (𝓝 0))
    (hVariation : Tendsto variation atTop (𝓝 0))
    (hCorrection : ContinuousAt correction 0) (hZero : correction 0 = 0)
    (hLower : ∀ n, side n ^ (5 : ℕ) * cubeLower ≤ normalizedNegativeEnergy n) :
    ¬ (∀ n, normalizedNegativeEnergy n ≤
      dirac q + (constant - dirac q) * missing n + correction (variation n)) := by
  intro hUpper
  have hCubelim : Tendsto (fun n => side n ^ (5 : ℕ) * cubeLower) atTop (𝓝 cubeLower) := by
    simpa using (hSide.pow 5).mul tendsto_const_nhds
  have hCorrectionlim : Tendsto (fun n => correction (variation n)) atTop (𝓝 0) := by
    have hContinuity : Tendsto correction (𝓝 (0 : ℝ)) (𝓝 (correction 0)) := hCorrection
    simpa [Function.comp_def, hZero] using hContinuity.comp hVariation
  have hUpperlim : Tendsto
      (fun n => dirac q + (constant - dirac q) * missing n + correction (variation n))
      atTop (𝓝 (dirac q)) := by
    have hConstant : Tendsto (fun _ : ℕ => constant - dirac q) atTop
        (𝓝 (constant - dirac q)) := tendsto_const_nhds
    have hMissingTerm :
        Tendsto (fun n => (constant - dirac q) * missing n) atTop (𝓝 0) := by
      simpa using hConstant.mul hMissing
    simpa using (tendsto_const_nhds.add hMissingTerm).add hCorrectionlim
  have hCompare : cubeLower ≤ dirac q :=
    le_of_tendsto_of_tendsto hCubelim hUpperlim
      (Eventually.of_forall fun n => (hLower n).trans (hUpper n))
  linarith [cubeLower_gt, dirac_lt q hq]

end

end PC1838Check

#print axioms PC1838Check.cubeMoments
#print axioms PC1838Check.radialMomentValues
#print axioms PC1838Check.cubeLower_gt
#print axioms PC1838Check.dirac_lt
#print axioms PC1838Check.scalarObstruction
