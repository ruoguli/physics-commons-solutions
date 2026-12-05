import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp

open MeasureTheory Set
open scoped ENNReal

namespace PC003070

noncomputable section

abbrev Vertex := Fin 3
abbrev Edge := Fin 2

structure Distribution where
  mass : Vertex → ℝ
  positive : ∀ x, 0 < mass x
  normalized : ∑ x, mass x = 1

def IsCoupling (p q : Distribution) (plan : Vertex → Vertex → ℝ) : Prop :=
  (∀ x y, 0 ≤ plan x y) ∧
  (∀ x, ∑ y, plan x y = p.mass x) ∧
  (∀ y, ∑ x, plan x y = q.mass y)

/-- The path has unit edges from 0 to 1 and from 1 to 2. -/
def pathDistanceSquared (x y : Vertex) : ℝ :=
  ((x.val : ℝ) - (y.val : ℝ)) ^ 2

def staticWassersteinSquared (p q : Distribution) : ℝ≥0∞ :=
  sInf { value | ∃ plan, IsCoupling p q plan ∧
    value = ENNReal.ofReal (∑ x, ∑ y, pathDistanceSquared x y * plan x y) }

/-- Edge `e` is oriented from vertex `e` to vertex `e + 1`.
The first flux in each pair is along this orientation. -/
abbrev EdgeFlux := Edge → ℝ × ℝ
abbrev FluxProtocol := ℝ → EdgeFlux

def netInflux (flux : EdgeFlux) (x : Vertex) : ℝ :=
  let j₀ := (flux 0).1 - (flux 0).2
  let j₁ := (flux 1).1 - (flux 1).2
  ![-j₀, j₀ - j₁, j₁] x

def massAt (p : Distribution) (flux : FluxProtocol) (t : ℝ) (x : Vertex) : ℝ :=
  p.mass x + ∫ u in 0..t, netInflux (flux u) x

structure Admissible (τ : ℝ) (p q : Distribution) (flux : FluxProtocol) : Prop where
  measurable : Measurable flux
  reversible : ∀ t ∈ Icc 0 τ, ∀ e,
    (0 < (flux t e).1 ∧ 0 < (flux t e).2) ∨ flux t e = (0, 0)
  bounded : ∃ bound : ℝ, ∀ t ∈ Icc 0 τ, ∀ e,
    (flux t e).1 ≤ bound ∧ (flux t e).2 ≤ bound
  positive : ∀ t ∈ Icc 0 τ, ∀ x, 0 < massAt p flux t x
  final : ∀ x, massAt p flux τ x = q.mass x

/-- The time spent in each Borel set of simultaneous, directed edge fluxes. -/
def fluxTimeDistribution (τ : ℝ) (flux : FluxProtocol) : Measure EdgeFlux :=
  Measure.map flux (volume.restrict (Icc 0 τ))

def optimalFluxLawCost (τ : ℝ) (penalty : Measure EdgeFlux → ℝ≥0∞)
    (p q : Distribution) : ℝ≥0∞ :=
  sInf { value | ∃ flux, Admissible τ p q flux ∧ value = penalty (fluxTimeDistribution τ flux) }


-- Supporting lemmas for the exact registered definitions.

def pA : Distribution where
  mass := ![1/2, 1/4, 1/4]
  positive := by intro x; fin_cases x <;> norm_num
  normalized := by norm_num [Fin.sum_univ_succ]

def qA : Distribution where
  mass := ![1/4, 1/4, 1/2]
  positive := by intro x; fin_cases x <;> norm_num
  normalized := by norm_num [Fin.sum_univ_succ]

def pB : Distribution where
  mass := ![1/2, 1/8, 3/8]
  positive := by intro x; fin_cases x <;> norm_num
  normalized := by norm_num [Fin.sum_univ_succ]

def qB : Distribution where
  mass := ![1/4, 1/8, 5/8]
  positive := by intro x; fin_cases x <;> norm_num
  normalized := by norm_num [Fin.sum_univ_succ]

def planA : Vertex → Vertex → ℝ :=
  ![![1/4, 1/4, 0], ![0, 0, 1/4], ![0, 0, 1/4]]

def planB : Vertex → Vertex → ℝ :=
  ![![1/4, 1/8, 1/8], ![0, 0, 1/8], ![0, 0, 3/8]]

lemma coupling_A : IsCoupling pA qA planA := by
  refine ⟨?_, ?_, ?_⟩
  · intro i j; fin_cases i <;> fin_cases j <;> norm_num [planA]
  · intro i; fin_cases i <;> norm_num [planA, pA, Fin.sum_univ_succ]
  · intro j; fin_cases j <;> norm_num [planA, qA, Fin.sum_univ_succ]

lemma coupling_B : IsCoupling pB qB planB := by
  refine ⟨?_, ?_, ?_⟩
  · intro i j; fin_cases i <;> fin_cases j <;> norm_num [planB]
  · intro i; fin_cases i <;> norm_num [planB, pB, Fin.sum_univ_succ]
  · intro j; fin_cases j <;> norm_num [planB, qB, Fin.sum_univ_succ]

lemma cost_lower_A (π : Vertex → Vertex → ℝ) (h : IsCoupling pA qA π) :
    (1/2 : ℝ) ≤ ∑ i, ∑ j, pathDistanceSquared i j * π i j := by
  have h00 := h.1 0 0
  have h01 := h.1 0 1
  have h02 := h.1 0 2
  have h10 := h.1 1 0
  have h11 := h.1 1 1
  have h12 := h.1 1 2
  have h20 := h.1 2 0
  have h21 := h.1 2 1
  have h22 := h.1 2 2
  have r0 := h.2.1 0
  have r1 := h.2.1 1
  have r2 := h.2.1 2
  have c0 := h.2.2 0
  have c1 := h.2.2 1
  have c2 := h.2.2 2
  norm_num [pA, qA, pathDistanceSquared, Fin.sum_univ_succ] at r0 r1 r2 c0 c1 c2 ⊢
  linarith

lemma cost_lower_B (π : Vertex → Vertex → ℝ) (h : IsCoupling pB qB π) :
    (3/4 : ℝ) ≤ ∑ i, ∑ j, pathDistanceSquared i j * π i j := by
  have h00 := h.1 0 0
  have h01 := h.1 0 1
  have h02 := h.1 0 2
  have h10 := h.1 1 0
  have h11 := h.1 1 1
  have h12 := h.1 1 2
  have h20 := h.1 2 0
  have h21 := h.1 2 1
  have h22 := h.1 2 2
  have r0 := h.2.1 0
  have r1 := h.2.1 1
  have r2 := h.2.1 2
  have c0 := h.2.2 0
  have c1 := h.2.2 1
  have c2 := h.2.2 2
  norm_num [pB, qB, pathDistanceSquared, Fin.sum_univ_succ] at r0 r1 r2 c0 c1 c2 ⊢
  linarith

lemma static_A : staticWassersteinSquared pA qA = (1/2 : ℝ≥0∞) := by
  apply le_antisymm
  · apply sInf_le
    refine ⟨planA, coupling_A, ?_⟩
    norm_num [planA, pathDistanceSquared, Fin.sum_univ_succ,
      ENNReal.ofReal_div_of_pos (by norm_num : (0:ℝ) < 2)]
  · apply le_sInf
    rintro v ⟨π, hπ, rfl⟩
    have h := ENNReal.ofReal_le_ofReal (cost_lower_A π hπ)
    norm_num [ENNReal.ofReal_div_of_pos (by norm_num : (0:ℝ) < 2)] at h ⊢
    exact h

lemma static_B : staticWassersteinSquared pB qB = (3/4 : ℝ≥0∞) := by
  apply le_antisymm
  · apply sInf_le
    refine ⟨planB, coupling_B, ?_⟩
    norm_num [planB, pathDistanceSquared, Fin.sum_univ_succ,
      ENNReal.ofReal_div_of_pos (by norm_num : (0:ℝ) < 4)]
  · apply le_sInf
    rintro v ⟨π, hπ, rfl⟩
    have h := ENNReal.ofReal_le_ofReal (cost_lower_B π hπ)
    norm_num [ENNReal.ofReal_div_of_pos (by norm_num : (0:ℝ) < 4)] at h ⊢
    exact h

/-- Execute the flux schedule twice, with unchanged flux amplitudes. -/
def twice (τ : ℝ) (f : FluxProtocol) : FluxProtocol :=
  fun t => if t ≤ τ / 2 then f (2 * t) else f (2 * t - τ)

lemma twice_measurable {τ : ℝ} {f : FluxProtocol} (hf : Measurable f) :
    Measurable (twice τ f) := by
  exact Measurable.ite measurableSet_Iic
    (hf.comp (measurable_const.mul measurable_id))
    (hf.comp ((measurable_const.mul measurable_id).sub measurable_const))

lemma twice_time_mem {τ t : ℝ} (hτ : 0 < τ) (ht : t ∈ Icc 0 τ) :
    (t ≤ τ/2 → 2*t ∈ Icc 0 τ) ∧
    (¬ t ≤ τ/2 → 2*t-τ ∈ Icc 0 τ) := by
  constructor <;> intro h <;> constructor <;> linarith [ht.1, ht.2]

lemma net_measurable {f : FluxProtocol} (hf : Measurable f) (x : Vertex) :
    Measurable (fun t => netInflux (f t) x) := by
  have h0p : Measurable (fun t => (f t 0).1) := (hf.eval (a := 0)).fst
  have h0m : Measurable (fun t => (f t 0).2) := (hf.eval (a := 0)).snd
  have h1p : Measurable (fun t => (f t 1).1) := (hf.eval (a := 1)).fst
  have h1m : Measurable (fun t => (f t 1).2) := (hf.eval (a := 1)).snd
  fin_cases x
  · exact (h0p.sub h0m).neg
  · exact (h0p.sub h0m).sub (h1p.sub h1m)
  · exact h1p.sub h1m

lemma bounded_net_integrable {τ : ℝ} (hτ : 0 ≤ τ) {f : FluxProtocol} (hf : Measurable f)
    (hb : ∃ b : ℝ, ∀ t ∈ Icc 0 τ, ∀ e,
      |(f t e).1| ≤ b ∧ |(f t e).2| ≤ b) (x : Vertex) :
    IntervalIntegrable (fun t => netInflux (f t) x) volume 0 τ := by
  rw [intervalIntegrable_iff_integrableOn_Icc_of_le hτ]
  rcases hb with ⟨b, hb⟩
  apply Measure.integrableOn_of_bounded (M := 4 * |b|) (by simp)
    (net_measurable hf x).aestronglyMeasurable
  apply ae_restrict_of_forall_mem measurableSet_Icc
  intro t ht
  have h0 := hb t ht 0
  have h1 := hb t ht 1
  rw [Real.norm_eq_abs]
  fin_cases x <;> simp only [netInflux, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_fin_one, Matrix.cons_val_succ', Matrix.cons_val_zero']
  · calc
      |-((f t 0).1 - (f t 0).2)| = |(f t 0).1 - (f t 0).2| := abs_neg _
      _ ≤ |(f t 0).1| + |(f t 0).2| := abs_sub _ _
      _ ≤ 4 * |b| := by have := le_abs_self b; have := abs_nonneg b; linarith [h0.1, h0.2]
  · calc
      |((f t 0).1 - (f t 0).2) - ((f t 1).1 - (f t 1).2)|
        ≤ |(f t 0).1 - (f t 0).2| + |(f t 1).1 - (f t 1).2| := abs_sub _ _
      _ ≤ (|(f t 0).1| + |(f t 0).2|) + (|(f t 1).1| + |(f t 1).2|) :=
        add_le_add (abs_sub _ _) (abs_sub _ _)
      _ ≤ 4 * |b| := by have := le_abs_self b; linarith [h0.1, h0.2, h1.1, h1.2]
  · calc
      |(f t 1).1 - (f t 1).2| ≤ |(f t 1).1| + |(f t 1).2| := abs_sub _ _
      _ ≤ 4 * |b| := by have := le_abs_self b; have := abs_nonneg b; linarith [h1.1, h1.2]
lemma admissible_abs_bound {τ : ℝ} {p q : Distribution} {f : FluxProtocol}
    (hf : Admissible τ p q f) :
    ∃ b : ℝ, ∀ t ∈ Icc 0 τ, ∀ e, |(f t e).1| ≤ b ∧ |(f t e).2| ≤ b := by
  rcases hf.bounded with ⟨b, hb⟩
  refine ⟨b, ?_⟩
  intro t ht e
  have hn : 0 ≤ (f t e).1 ∧ 0 ≤ (f t e).2 := by
    rcases hf.reversible t ht e with h | h
    · exact ⟨h.1.le, h.2.le⟩
    · rw [h]; exact ⟨le_rfl, le_rfl⟩
  simpa only [abs_of_nonneg hn.1, abs_of_nonneg hn.2] using hb t ht e

lemma twice_bounded {τ : ℝ} (hτ : 0 < τ) {f : FluxProtocol}
    (hb : ∃ b : ℝ, ∀ t ∈ Icc 0 τ, ∀ e,
      |(f t e).1| ≤ b ∧ |(f t e).2| ≤ b) :
    ∃ b : ℝ, ∀ t ∈ Icc 0 τ, ∀ e,
      |(twice τ f t e).1| ≤ b ∧ |(twice τ f t e).2| ≤ b := by
  rcases hb with ⟨b, hb⟩
  refine ⟨b, ?_⟩
  intro t ht e
  obtain ⟨hl, hr⟩ := twice_time_mem hτ ht
  by_cases h : t ≤ τ/2
  · simpa only [twice, ite_eq_left h] using hb (2*t) (hl h) e
  · simpa only [twice, ite_eq_right h] using hb (2*t-τ) (hr h) e

lemma twice_primitive_left {τ t : ℝ} (hτ : 0 < τ) (ht : 0 ≤ t) (ht' : t ≤ τ/2)
    (f : FluxProtocol) (x : Vertex) :
    (∫ u in 0..t, netInflux (twice τ f u) x) =
      (1/2 : ℝ) * ∫ u in 0..2*t, netInflux (f u) x := by
  calc
    _ = ∫ u in 0..t, netInflux (f (2*u)) x := by
      apply intervalIntegral.integral_congr_Ioo_of_le ht
      intro u hu
      simp only [twice, ite_eq_left (show u ≤ τ/2 by linarith [hu.2])]
    _ = _ := by
      rw [intervalIntegral.integral_comp_mul_left (fun u => netInflux (f u) x)
        (by norm_num : (2:ℝ) ≠ 0)]
      norm_num

lemma twice_primitive_right {τ t : ℝ} (hτ : 0 < τ) (ht : τ/2 ≤ t) (ht' : t ≤ τ)
    {f : FluxProtocol} (hf : Measurable f)
    (hb : ∃ b : ℝ, ∀ u ∈ Icc 0 τ, ∀ e,
      |(f u e).1| ≤ b ∧ |(f u e).2| ≤ b) (x : Vertex) :
    (∫ u in 0..t, netInflux (twice τ f u) x) =
      (1/2 : ℝ) * (∫ u in 0..τ, netInflux (f u) x) +
      (1/2 : ℝ) * (∫ u in 0..2*t-τ, netInflux (f u) x) := by
  have hi := bounded_net_integrable hτ.le (twice_measurable hf) (twice_bounded hτ hb) x
  have hhalf : 0 ≤ τ/2 := by linarith
  have hhalf' : τ/2 ≤ τ := by linarith
  have hl := hi.mono_set (show Set.uIcc 0 (τ/2) ⊆ Set.uIcc 0 τ by
    rw [uIcc_of_le hhalf, uIcc_of_le hτ.le]
    exact Icc_subset_Icc le_rfl hhalf')
  have hr := hi.mono_set (show Set.uIcc (τ/2) t ⊆ Set.uIcc 0 τ by
    rw [uIcc_of_le ht, uIcc_of_le hτ.le]
    exact Icc_subset_Icc hhalf ht')
  rw [← intervalIntegral.integral_add_adjacent_intervals hl hr]
  rw [twice_primitive_left hτ hhalf le_rfl f x]
  have htwo : 2*(τ/2) = τ := by ring
  rw [htwo]
  congr 1
  calc
    (∫ u in τ/2..t, netInflux (twice τ f u) x) =
        ∫ u in τ/2..t, netInflux (f (2*u-τ)) x := by
      apply intervalIntegral.integral_congr_Ioo_of_le ht
      intro u hu
      simp only [twice, ite_eq_right (show ¬u ≤ τ/2 by linarith [hu.1])]
    _ = _ := by
      rw [intervalIntegral.integral_comp_mul_sub (fun u => netInflux (f u) x)
        (by norm_num : (2:ℝ) ≠ 0) τ]
      have hzero : 2*(τ/2)-τ=0 := by ring
      rw [hzero]
      norm_num

lemma map_affine_interval (τ : ℝ) (d : ℝ) :
    Measure.map (fun t : ℝ => 2*t-d)
        (volume.restrict (Ioc (d/2) ((τ+d)/2))) =
      (1/2 : ℝ≥0∞) • volume.restrict (Ioc 0 τ) := by
  have hm : Measurable (fun t : ℝ => 2*t-d) := by fun_prop
  have hpre : (fun t : ℝ => 2*t-d) ⁻¹' Ioc 0 τ = Ioc (d/2) ((τ+d)/2) := by
    ext t
    simp only [mem_preimage, mem_Ioc]
    constructor <;> rintro ⟨h1, h2⟩ <;> constructor <;> linarith
  rw [← hpre, ← Measure.restrict_map hm measurableSet_Ioc]
  have hv : Measure.map (fun t : ℝ => 2*t-d) volume = (1/2 : ℝ≥0∞) • volume := by
    have heq : (fun t : ℝ => 2*t-d) = (fun t : ℝ => t-d) ∘ (fun t : ℝ => 2*t) := rfl
    rw [heq, ← Measure.map_map (by fun_prop) (by fun_prop)]
    rw [Real.map_volume_mul_left (by norm_num : (2:ℝ) ≠ 0)]
    rw [Measure.map_smul _ (by fun_prop)]
    rw [map_sub_right_eq_self]
    norm_num [ENNReal.ofReal_div_of_pos (by norm_num : (0:ℝ) < 2)]
  rw [hv, Measure.restrict_smul]

lemma twice_law {τ : ℝ} (hτ : 0 < τ) {f : FluxProtocol} (hf : Measurable f) :
    fluxTimeDistribution τ (twice τ f) = fluxTimeDistribution τ f := by
  have hhalf : 0 ≤ τ/2 := by linarith
  have hhalf' : τ/2 ≤ τ := by linarith
  have hsplit : volume.restrict (Ioc 0 τ) =
      volume.restrict (Ioc 0 (τ/2)) + volume.restrict (Ioc (τ/2) τ) := by
    rw [← Ioc_union_Ioc_eq_Ioc hhalf hhalf']
    apply Measure.restrict_union
    · exact Ioc_disjoint_Ioc_of_le le_rfl
    · exact measurableSet_Ioc
  have hleft : Measure.map (twice τ f) (volume.restrict (Ioc 0 (τ/2))) =
      (1/2 : ℝ≥0∞) • Measure.map f (volume.restrict (Ioc 0 τ)) := by
    calc
      _ = Measure.map (fun t => f (2*t-0)) (volume.restrict (Ioc 0 (τ/2))) := by
        apply Measure.map_congr
        apply ae_restrict_of_forall_mem measurableSet_Ioc
        intro t ht
        simp [twice, ht.2]
      _ = Measure.map f (Measure.map (fun t : ℝ => 2*t-0)
          (volume.restrict (Ioc 0 (τ/2)))) := by
        rw [Measure.map_map hf (by fun_prop)]; rfl
      _ = _ := by
        have h := map_affine_interval τ 0
        simp only [zero_div, add_zero] at h
        rw [h, Measure.map_smul _ hf.aemeasurable]
  have hright : Measure.map (twice τ f) (volume.restrict (Ioc (τ/2) τ)) =
      (1/2 : ℝ≥0∞) • Measure.map f (volume.restrict (Ioc 0 τ)) := by
    calc
      _ = Measure.map (fun t => f (2*t-τ)) (volume.restrict (Ioc (τ/2) τ)) := by
        apply Measure.map_congr
        apply ae_restrict_of_forall_mem measurableSet_Ioc
        intro t ht
        simp [twice, not_le.mpr ht.1]
      _ = Measure.map f (Measure.map (fun t : ℝ => 2*t-τ)
          (volume.restrict (Ioc (τ/2) τ))) := by
        rw [Measure.map_map hf (by fun_prop)]; rfl
      _ = _ := by
        have h := map_affine_interval τ τ
        have heq : (τ+τ)/2=τ := by ring
        rw [heq] at h
        rw [h, Measure.map_smul _ hf.aemeasurable]
  unfold fluxTimeDistribution
  simp only [← restrict_Ioc_eq_restrict_Icc]
  calc
    _ = Measure.map (twice τ f) (volume.restrict (Ioc 0 (τ/2))) +
        Measure.map (twice τ f) (volume.restrict (Ioc (τ/2) τ)) := by
      rw [hsplit, Measure.map_add _ _ (twice_measurable hf)]
    _ = _ := by rw [hleft, hright, ← add_smul, ENNReal.add_halves, one_smul]

lemma twice_transfer {τ : ℝ} (hτ : 0 < τ) {f : FluxProtocol}
    (hf : Admissible τ pA qA f) : Admissible τ pB qB (twice τ f) := by
  have hb := admissible_abs_bound hf
  have hmeas := twice_measurable (τ := τ) hf.measurable
  have hmass_left : ∀ t ∈ Icc 0 τ, t ≤ τ/2 → ∀ x,
      massAt pB (twice τ f) t x =
        pB.mass x + (massAt pA f (2*t) x - pA.mass x)/2 := by
    intro t ht hl x
    unfold massAt
    rw [twice_primitive_left hτ ht.1 hl]
    ring
  have hmass_right : ∀ t ∈ Icc 0 τ, τ/2 ≤ t → ∀ x,
      massAt pB (twice τ f) t x = pB.mass x +
        (qA.mass x-pA.mass x)/2 + (massAt pA f (2*t-τ) x-pA.mass x)/2 := by
    intro t ht hr x
    unfold massAt
    rw [twice_primitive_right hτ hr ht.2 hf.measurable hb]
    have hfin := hf.final x
    unfold massAt at hfin
    linarith
  refine ⟨hmeas, ?_, ?_, ?_, ?_⟩
  · intro t ht e
    obtain ⟨hl, hr⟩ := twice_time_mem hτ ht
    by_cases h : t ≤ τ/2
    · simpa only [twice, ite_eq_left h] using hf.reversible (2*t) (hl h) e
    · simpa only [twice, ite_eq_right h] using hf.reversible (2*t-τ) (hr h) e
  · rcases twice_bounded hτ hb with ⟨b, hb'⟩
    refine ⟨b, ?_⟩
    intro t ht e
    exact ⟨(le_abs_self _).trans (hb' t ht e).1,
      (le_abs_self _).trans (hb' t ht e).2⟩
  · intro t ht x
    obtain ⟨hl, hr⟩ := twice_time_mem hτ ht
    by_cases h : t ≤ τ/2
    · rw [hmass_left t ht h x]
      have hp := hf.positive (2*t) (hl h) x
      fin_cases x <;> norm_num [pA,pB] at * <;> linarith
    · rw [hmass_right t ht (le_of_not_ge h) x]
      have hp := hf.positive (2*t-τ) (hr h) x
      fin_cases x <;> norm_num [pA,pB,qA] at * <;> linarith
  · intro x
    rw [hmass_right τ ⟨hτ.le, le_rfl⟩ (by linarith) x]
    have ht : 2*τ-τ=τ := by ring
    rw [ht, hf.final]
    fin_cases x <;> norm_num [pA,qA,pB,qB]

lemma optimal_B_le_A {τ : ℝ} (hτ : 0 < τ)
    (penalty : Measure EdgeFlux → ℝ≥0∞) :
    optimalFluxLawCost τ penalty pB qB ≤ optimalFluxLawCost τ penalty pA qA := by
  apply le_sInf
  rintro v ⟨f,hf,rfl⟩
  apply sInf_le
  refine ⟨twice τ f, twice_transfer hτ hf, ?_⟩
  rw [twice_law hτ hf.measurable]

end
end PC003070

open PC003070 in
/-- No endpoint-independent joint-flux-law cost has the static squared transport value. -/
theorem no_flux_law_representation :
    ∀ τ : ℝ, 0 < τ →
      ¬ ∃ penalty : Measure EdgeFlux → ℝ≥0∞,
        ∀ p q : Distribution, optimalFluxLawCost τ penalty p q = staticWassersteinSquared p q := by
  intro τ hτ
  rintro ⟨penalty,h⟩
  have hb := optimal_B_le_A hτ penalty
  rw [h pB qB, h pA qA, static_A, static_B] at hb
  have hreal := (ENNReal.toReal_le_toReal (by finiteness) (by finiteness)).mpr hb
  norm_num [ENNReal.toReal_div] at hreal
