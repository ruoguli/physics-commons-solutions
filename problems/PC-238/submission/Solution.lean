import Mathlib


open MeasureTheory

namespace PhysicsCommons.PC000238

/-- The indices for the independent real and imaginary coordinates. -/
abbrev Coordinates (n : ℕ) := Fin n × Fin n × Bool → ℝ

/-- The product law of centered real Gaussians of variance one half. -/
noncomputable def coordinateLaw (n : ℕ) : Measure (Coordinates n) :=
  Measure.pi (fun _ : Fin n × Fin n × Bool ↦ ProbabilityTheory.gaussianReal 0 (1 / 2))

/-- A matrix whose entries use disjoint pairs of Gaussian coordinates. -/
def ginibreMatrix (n : ℕ) (g : Coordinates n) : Matrix (Fin n) (Fin n) ℂ :=
  Matrix.of fun i j ↦ ⟨g (i, j, false), g (i, j, true)⟩

/-- The square of the squared permanent modulus normalized by `n!`. -/
noncomputable def normalizedPermanentFourthPower (n : ℕ) (g : Coordinates n) : ℝ :=
  (‖(ginibreMatrix n g).permanent‖ ^ 2 / (n.factorial : ℝ)) ^ 2

end PhysicsCommons.PC000238


/- Source: Scratch.lean -/
open MeasureTheory
open ProbabilityTheory

noncomputable section

lemma gauss_second_moment :
    (∫ x : ℝ, x ^ 2 ∂ gaussianReal 0 (1 / 2 : NNReal)) = (1 / 2 : ℝ) := by
  have hv := variance_id_gaussianReal (μ := (0 : ℝ)) (v := (1 / 2 : NNReal))
  rw [variance_eq_integral (by fun_prop)] at hv
  simp only [integral_id_gaussianReal, sub_zero, id_eq] at hv
  exact hv

private def f0 : ℝ → ℝ := fun t ↦ Real.exp (t ^ 2 / 4)
private def f1 : ℝ → ℝ := fun t ↦ (t / 2) * Real.exp (t ^ 2 / 4)
private def f2 : ℝ → ℝ := fun t ↦ (1 / 2 + t ^ 2 / 4) * Real.exp (t ^ 2 / 4)
private def f3 : ℝ → ℝ := fun t ↦ (3 * t / 4 + t ^ 3 / 8) * Real.exp (t ^ 2 / 4)
private def f4 : ℝ → ℝ := fun t ↦ (3 / 4 + 3 * t ^ 2 / 4 + t ^ 4 / 16) * Real.exp (t ^ 2 / 4)

private lemma deriv_f0 : deriv f0 = f1 := by
  funext t
  change deriv (fun t : ℝ => Real.exp (t ^ 2 / 4)) t = (t / 2) * Real.exp (t ^ 2 / 4)
  rw [_root_.deriv_exp (by fun_prop)]
  simp only [deriv_div_const, differentiableAt_const, differentiableAt_fun_id,
    DifferentiableAt.fun_pow, deriv_fun_mul, deriv_const', zero_mul, deriv_fun_pow,
    Nat.add_one_sub_one, pow_one, deriv_id'', mul_one, zero_add]
  ring

private lemma deriv_f1 : deriv f1 = f2 := by
  funext t
  change deriv (fun t : ℝ => (t / 2) * Real.exp (t ^ 2 / 4)) t =
    (1 / 2 + t ^ 2 / 4) * Real.exp (t ^ 2 / 4)
  rw [deriv_fun_mul (by fun_prop) (by fun_prop), deriv_div_const, deriv_id'',
    _root_.deriv_exp (by fun_prop)]
  simp only [deriv_div_const, differentiableAt_const, differentiableAt_fun_id,
    DifferentiableAt.fun_pow, deriv_fun_mul, deriv_const', zero_mul, deriv_fun_pow,
    Nat.add_one_sub_one, pow_one, deriv_id'', mul_one, zero_add]
  ring

private lemma deriv_f2 : deriv f2 = f3 := by
  funext t
  change deriv (fun t : ℝ => (1 / 2 + t ^ 2 / 4) * Real.exp (t ^ 2 / 4)) t =
    (3 * t / 4 + t ^ 3 / 8) * Real.exp (t ^ 2 / 4)
  rw [deriv_fun_mul (by fun_prop) (by fun_prop), _root_.deriv_exp (by fun_prop)]
  change deriv ((fun _ : ℝ => (1 / 2 : ℝ)) + (fun t : ℝ => t ^ 2 / 4)) t *
    Real.exp (t ^ 2 / 4) + (1 / 2 + t ^ 2 / 4) *
      (Real.exp (t ^ 2 / 4) * deriv (fun t : ℝ => t ^ 2 / 4) t) = _
  rw [deriv_add (by fun_prop) (by fun_prop)]
  rw [deriv_const, deriv_div_const, deriv_fun_pow (by fun_prop) 2, deriv_id'']
  simp only [Nat.add_one_sub_one, pow_one, mul_one, zero_add]
  ring

private lemma deriv_f3 : deriv f3 = f4 := by
  funext t
  change deriv (fun t : ℝ => (3 * t / 4 + t ^ 3 / 8) * Real.exp (t ^ 2 / 4)) t =
    (3 / 4 + 3 * t ^ 2 / 4 + t ^ 4 / 16) * Real.exp (t ^ 2 / 4)
  rw [deriv_fun_mul (by fun_prop) (by fun_prop), _root_.deriv_exp (by fun_prop)]
  change deriv ((fun t : ℝ => 3 * t / 4) + (fun t : ℝ => t ^ 3 / 8)) t *
    Real.exp (t ^ 2 / 4) + (3 * t / 4 + t ^ 3 / 8) *
      (Real.exp (t ^ 2 / 4) * deriv (fun t : ℝ => t ^ 2 / 4) t) = _
  have hpoly : deriv ((fun t : ℝ => 3 * t / 4) + (fun t : ℝ => t ^ 3 / 8)) t =
      3 / 4 + 3 * t ^ 2 / 8 := by
    rw [deriv_add (by fun_prop) (by fun_prop), deriv_div_const,
      deriv_const_mul_id, deriv_div_const, deriv_fun_pow (by fun_prop) 3,
      deriv_id'']
    simp only [Nat.add_one_sub_one, pow_one, mul_one]
    ring
  rw [hpoly, deriv_div_const, deriv_fun_pow (by fun_prop) 2, deriv_id'']
  simp only [Nat.add_one_sub_one, pow_one, mul_one]
  ring

lemma gauss_fourth_moment :
    (∫ x : ℝ, x ^ 4 ∂ gaussianReal 0 (1 / 2 : NNReal)) = (3 / 4 : ℝ) := by
  have h := iteratedDeriv_mgf_zero (X := id) (μ := gaussianReal 0 (1 / 2 : NNReal)) (by simp) 4
  rw [mgf_id_gaussianReal] at h
  have hfun : (fun t : ℝ => Real.exp (0 * t + (↑(1 / 2 : NNReal) : ℝ) * t ^ 2 / 2)) = f0 := by
    funext t
    dsimp [f0]
    congr 1
    norm_num
    ring
  change iteratedDeriv 4 (fun t : ℝ => Real.exp (0 * t + (↑(1 / 2 : NNReal) : ℝ) * t ^ 2 / 2)) 0 = _ at h
  rw [hfun] at h
  calc
    (∫ x : ℝ, x ^ 4 ∂ gaussianReal 0 (1 / 2 : NNReal)) = iteratedDeriv 4 f0 0 := h.symm
    _ = 3 / 4 := by
      have h1 : iteratedDeriv 1 f0 = f1 := by
        rw [iteratedDeriv_one, deriv_f0]
      have h2 : iteratedDeriv 2 f0 = f2 := by
        rw [iteratedDeriv_succ, h1, deriv_f1]
      have h3 : iteratedDeriv 3 f0 = f3 := by
        rw [iteratedDeriv_succ, h2, deriv_f2]
      have h4 : iteratedDeriv 4 f0 = f4 := by
        rw [iteratedDeriv_succ, h3, deriv_f3]
      rw [h4]
      simp [f4]

lemma gauss_first_moment :
    (∫ x : ℝ, x ∂ gaussianReal 0 (1 / 2 : NNReal)) = 0 := by
  rw [integral_id_gaussianReal]

lemma gauss_third_moment :
    (∫ x : ℝ, x ^ 3 ∂ gaussianReal 0 (1 / 2 : NNReal)) = 0 := by
  have h := iteratedDeriv_mgf_zero (X := id) (μ := gaussianReal 0 (1 / 2 : NNReal)) (by simp) 3
  rw [mgf_id_gaussianReal] at h
  have hfun : (fun t : ℝ => Real.exp (0 * t + (↑(1 / 2 : NNReal) : ℝ) * t ^ 2 / 2)) = f0 := by
    funext t
    dsimp [f0]
    congr 1
    norm_num
    ring
  change iteratedDeriv 3 (fun t : ℝ => Real.exp (0 * t + (↑(1 / 2 : NNReal) : ℝ) * t ^ 2 / 2)) 0 = _ at h
  rw [hfun] at h
  calc
    (∫ x : ℝ, x ^ 3 ∂ gaussianReal 0 (1 / 2 : NNReal)) = iteratedDeriv 3 f0 0 := h.symm
    _ = 0 := by
      have h1 : iteratedDeriv 1 f0 = f1 := by
        rw [iteratedDeriv_one, deriv_f0]
      have h2 : iteratedDeriv 2 f0 = f2 := by
        rw [iteratedDeriv_succ, h1, deriv_f1]
      have h3 : iteratedDeriv 3 f0 = f3 := by
        rw [iteratedDeriv_succ, h2, deriv_f2]
      rw [h3]
      simp [f3]

lemma gauss_integrable_pow (k : ℕ) (hk : k ≠ 0) :
    Integrable (fun x : ℝ => x ^ k) (gaussianReal 0 (1 / 2 : NNReal)) := by
  have hmem : MemLp (id : ℝ → ℝ) (k : NNReal) (gaussianReal 0 (1 / 2 : NNReal)) :=
    memLp_id_gaussianReal (μ := 0) (v := (1 / 2 : NNReal)) k
  have hnorm : Integrable (fun x : ℝ => ‖x ^ k‖) (gaussianReal 0 (1 / 2 : NNReal)) := by
    simpa [Real.norm_eq_abs, abs_pow] using hmem.integrable_norm_pow hk
  exact (integrable_norm_iff (by fun_prop)).mp hnorm

private lemma shifted_weighted_stirling_sum (n : ℕ) (hn : 0 < n) :
    (∑ k ∈ Finset.range (n + 1), Nat.stirlingFirst n (k + 1) * 2 ^ (k + 1)) =
      (∑ k ∈ Finset.range (n + 1), Nat.stirlingFirst n k * 2 ^ k) := by
  have h := Finset.sum_range_succ'
    (fun k ↦ Nat.stirlingFirst n k * 2 ^ k) n
  have hshift := Finset.sum_range_succ
    (fun k ↦ Nat.stirlingFirst n (k + 1) * 2 ^ (k + 1)) n
  have hzero : Nat.stirlingFirst n 0 * 2 ^ 0 = 0 := by
    cases n with
    | zero => omega
    | succ n => simp [Nat.stirlingFirst_succ_zero]
  have htop : Nat.stirlingFirst n (n + 1) * 2 ^ (n + 1) = 0 := by
    simp [Nat.stirlingFirst_eq_zero_of_lt (Nat.lt_succ_self n)]
  rw [hzero, add_zero] at h
  rw [htop, add_zero] at hshift
  exact hshift.trans h.symm

lemma weighted_stirlingFirst (n : ℕ) :
    (∑ k ∈ Finset.range (n + 1), Nat.stirlingFirst n k * 2 ^ k) = Nat.factorial (n + 1) := by
  induction n with
  | zero => simp [Nat.stirlingFirst]
  | succ n ih =>
    rw [Finset.sum_range_succ']
    simp only [Nat.stirlingFirst_succ_zero, zero_mul, zero_add]
    simp_rw [Nat.stirlingFirst_succ_succ]
    have hprod : n * (∑ k ∈ Finset.range (n + 1),
        Nat.stirlingFirst n (k + 1) * 2 ^ (k + 1)) =
        n * (∑ k ∈ Finset.range (n + 1), Nat.stirlingFirst n k * 2 ^ k) := by
      by_cases hn : 0 < n
      · rw [shifted_weighted_stirling_sum n hn]
      · have hn0 : n = 0 := by omega
        subst n
        simp [Nat.stirlingFirst]
    calc
      (∑ k ∈ Finset.range (n + 1),
          (n * Nat.stirlingFirst n (k + 1) + Nat.stirlingFirst n k) * 2 ^ (k + 1))
          = n * (∑ k ∈ Finset.range (n + 1), Nat.stirlingFirst n (k + 1) * 2 ^ (k + 1)) +
              2 * (∑ k ∈ Finset.range (n + 1), Nat.stirlingFirst n k * 2 ^ k) := by
        calc
          _ = ∑ k ∈ Finset.range (n + 1),
              (n * (Nat.stirlingFirst n (k + 1) * 2 ^ (k + 1)) +
                2 * (Nat.stirlingFirst n k * 2 ^ k)) := by
            apply Finset.sum_congr rfl
            intro k hk
            ring
          _ = _ := by
            rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
      _ = n * (∑ k ∈ Finset.range (n + 1), Nat.stirlingFirst n k * 2 ^ k) +
              2 * (∑ k ∈ Finset.range (n + 1), Nat.stirlingFirst n k * 2 ^ k) := by
        rw [hprod]
      _ = Nat.factorial (n + 2) := by
        rw [ih]
        change n * Nat.factorial (n + 1) + 2 * Nat.factorial (n + 1) =
          Nat.factorial ((n + 1) + 1)
        calc
          _ = (n + 2) * Nat.factorial (n + 1) := by ring
          _ = ((n + 1) + 1) * Nat.factorial (n + 1) := by congr 1 <;> omega
          _ = Nat.factorial ((n + 1) + 1) := (Nat.factorial_succ (n + 1)).symm


/- Source: ComplexGaussianScratch.lean -/
open MeasureTheory
open ProbabilityTheory

noncomputable section

def gaussianPairLaw : Measure (Bool → ℝ) :=
  Measure.pi (fun _ : Bool => gaussianReal 0 (1 / 2 : NNReal))

def gaussianPairValue (g : Bool → ℝ) : ℂ :=
  (g false : ℂ) + Complex.I * (g true : ℂ)

def gaussianPairCoordinate (a b : ℕ) (i : Bool) (x : ℝ) : ℂ :=
  if i = false then (x : ℂ) ^ a else (x : ℂ) ^ b

lemma gauss_complex_power_integrable (k : ℕ) :
    Integrable (fun x : ℝ => (x : ℂ) ^ k)
      (gaussianReal 0 (1 / 2 : NNReal)) := by
  by_cases hk : k = 0
  · subst k
    simpa using (integrable_const (1 : ℂ) :
      Integrable (fun _ : ℝ => (1 : ℂ)) (gaussianReal 0 (1 / 2 : NNReal)))
  · have hmem : MemLp (id : ℝ → ℝ) (k : NNReal) (gaussianReal 0 (1 / 2 : NNReal)) :=
      memLp_id_gaussianReal (μ := 0) (v := (1 / 2 : NNReal)) k
    have hnorm : Integrable (fun x : ℝ => ‖(x : ℂ) ^ k‖)
        (gaussianReal 0 (1 / 2 : NNReal)) := by
      simpa [Complex.norm_natCast, Real.norm_eq_abs, abs_pow] using
        hmem.integrable_norm_pow hk
    exact (integrable_norm_iff (by fun_prop)).mp hnorm

lemma gauss_real_moment_small (k : ℕ) (hk : k ≤ 4) :
    (∫ x : ℝ, x ^ k ∂gaussianReal 0 (1 / 2 : NNReal)) =
      if k = 0 then 1 else if k = 1 then 0 else if k = 2 then 1 / 2
        else if k = 3 then 0 else 3 / 4 := by
  interval_cases k
  · simp
  · simpa using gauss_first_moment
  · simpa using gauss_second_moment
  · simpa using gauss_third_moment
  · simpa using gauss_fourth_moment

lemma gauss_complex_moment_small (k : ℕ) (hk : k ≤ 4) :
    (∫ x : ℝ, (x : ℂ) ^ k ∂gaussianReal 0 (1 / 2 : NNReal)) =
      (if k = 0 then 1 else if k = 1 then 0 else if k = 2 then 1 / 2
        else if k = 3 then 0 else 3 / 4 : ℂ) := by
  calc
    (∫ x : ℝ, (x : ℂ) ^ k ∂gaussianReal 0 (1 / 2 : NNReal)) =
        ∫ x : ℝ, ((x ^ k : ℝ) : ℂ) ∂gaussianReal 0 (1 / 2 : NNReal) := by
          congr 1
          funext x
          exact (Complex.ofReal_pow x k).symm
    _ = Complex.ofReal (∫ x : ℝ, x ^ k ∂gaussianReal 0 (1 / 2 : NNReal)) :=
          integral_ofReal (𝕜 := ℂ)
    _ = (if k = 0 then 1 else if k = 1 then 0 else if k = 2 then 1 / 2
          else if k = 3 then 0 else 3 / 4 : ℂ) := by
          rw [gauss_real_moment_small k hk]
          split_ifs <;> norm_num

lemma gaussian_pair_monomial_integrable (a b : ℕ) :
    Integrable (fun g : Bool → ℝ => (g false : ℂ) ^ a * (g true : ℂ) ^ b)
      gaussianPairLaw := by
  unfold gaussianPairLaw
  have hfactor : (fun g : Bool → ℝ => (g false : ℂ) ^ a * (g true : ℂ) ^ b) =
      fun g => ∏ i : Bool, gaussianPairCoordinate a b i (g i) := by
    funext g
    simp [gaussianPairCoordinate, Fintype.prod_bool, mul_comm]
  rw [hfactor]
  apply Integrable.fintype_prod
  intro i
  by_cases hi : i = false
  · subst i
    change Integrable (fun x : ℝ => (x : ℂ) ^ a) _
    exact gauss_complex_power_integrable a
  · have hit : i = true := by cases i <;> simp_all
    subst i
    change Integrable (fun x : ℝ => (x : ℂ) ^ b) _
    exact gauss_complex_power_integrable b

lemma gaussian_pair_monomial_integral (a b : ℕ) (ha : a ≤ 4) (hb : b ≤ 4) :
    (∫ g : Bool → ℝ, (g false : ℂ) ^ a * (g true : ℂ) ^ b ∂gaussianPairLaw) =
      (if a = 0 then 1 else if a = 1 then 0 else if a = 2 then 1 / 2
        else if a = 3 then 0 else 3 / 4 : ℂ) *
      (if b = 0 then 1 else if b = 1 then 0 else if b = 2 then 1 / 2
        else if b = 3 then 0 else 3 / 4 : ℂ) := by
  have hfactor : (fun g : Bool → ℝ => (g false : ℂ) ^ a * (g true : ℂ) ^ b) =
      fun g => ∏ i : Bool, gaussianPairCoordinate a b i (g i) := by
    funext g
    simp [gaussianPairCoordinate, Fintype.prod_bool, mul_comm]
  calc
    (∫ g : Bool → ℝ, (g false : ℂ) ^ a * (g true : ℂ) ^ b ∂gaussianPairLaw) =
        ∫ g : Bool → ℝ, ∏ i : Bool, gaussianPairCoordinate a b i (g i) ∂gaussianPairLaw := by
          rw [hfactor]
    _ = ∏ i : Bool, ∫ x : ℝ, gaussianPairCoordinate a b i x
          ∂gaussianReal 0 (1 / 2 : NNReal) := by
          exact integral_fintype_prod_eq_prod (gaussianPairCoordinate a b)
    _ = (if a = 0 then 1 else if a = 1 then 0 else if a = 2 then 1 / 2
          else if a = 3 then 0 else 3 / 4 : ℂ) *
        (if b = 0 then 1 else if b = 1 then 0 else if b = 2 then 1 / 2
          else if b = 3 then 0 else 3 / 4 : ℂ) := by
          rw [Fintype.prod_bool]
          change
            (∫ x : ℝ, (x : ℂ) ^ b ∂gaussianReal 0 (1 / 2 : NNReal)) *
                (∫ x : ℝ, (x : ℂ) ^ a ∂gaussianReal 0 (1 / 2 : NNReal)) = _
          rw [gauss_complex_moment_small b hb, gauss_complex_moment_small a ha]
          ring


/- Source: TryCell.lean -/
open MeasureTheory ProbabilityTheory
noncomputable section

lemma pairX : (∫ g : Bool → ℝ, (g false : ℂ) ∂gaussianPairLaw) = 0 := by
  have h := gaussian_pair_monomial_integral 1 0 (by norm_num) (by norm_num)
  simpa using h

lemma pairY : (∫ g : Bool → ℝ, (g true : ℂ) ∂gaussianPairLaw) = 0 := by
  have h := gaussian_pair_monomial_integral 0 1 (by norm_num) (by norm_num)
  simpa using h

lemma pairConj : (∫ g : Bool → ℝ, star (gaussianPairValue g) ∂gaussianPairLaw) = 0 := by
  have hXi : Integrable (fun g : Bool → ℝ => (g false : ℂ)) gaussianPairLaw := by
    simpa using (gaussian_pair_monomial_integrable 1 0)
  have hY : Integrable (fun g : Bool → ℝ => (g true : ℂ)) gaussianPairLaw := by
    simpa using (gaussian_pair_monomial_integrable 0 1)
  have hYi : Integrable (fun g : Bool → ℝ => (Complex.I : ℂ) * (g true : ℂ))
      gaussianPairLaw := hY.const_mul Complex.I
  calc
    (∫ g : Bool → ℝ, star (gaussianPairValue g) ∂gaussianPairLaw) =
        ∫ g : Bool → ℝ, ((g false : ℂ) - Complex.I * (g true : ℂ)) ∂gaussianPairLaw := by
          congr 1
          funext g
          simp [gaussianPairValue, Complex.star_def]
          ring
    _ = (∫ g : Bool → ℝ, (g false : ℂ) ∂gaussianPairLaw) -
        ∫ g : Bool → ℝ, Complex.I * (g true : ℂ) ∂gaussianPairLaw := integral_sub hXi hYi
    _ = 0 := by simp [pairX, pairY, integral_const_mul]

def pairMoment (k : ℕ) : ℂ :=
  if k = 0 then 1 else if k = 1 then 0 else if k = 2 then 1 / 2
    else if k = 3 then 0 else 3 / 4

def pairPoly (c : Fin 4 → ℂ) (p q : Fin 4 → ℕ) (g : Bool → ℝ) : ℂ :=
  ∑ i : Fin 4, c i * ((g false : ℂ) ^ p i * (g true : ℂ) ^ q i)

lemma pairPoly_integral (c : Fin 4 → ℂ) (p q : Fin 4 → ℕ)
    (hp : ∀ i, p i ≤ 4) (hq : ∀ i, q i ≤ 4) :
    (∫ g : Bool → ℝ, pairPoly c p q g ∂gaussianPairLaw) =
      ∑ i : Fin 4, c i * pairMoment (p i) * pairMoment (q i) := by
  unfold pairPoly
  rw [integral_finset_sum Finset.univ]
  · apply Finset.sum_congr rfl
    intro i hi
    rw [integral_const_mul]
    rw [gaussian_pair_monomial_integral (p i) (q i) (hp i) (hq i)]
    simp [pairMoment]
    ring_nf
  · intro i hi
    exact (gaussian_pair_monomial_integrable (p i) (q i)).const_mul (c i)

lemma pairConjViaPoly :
    (∫ g : Bool → ℝ, star (gaussianPairValue g) ∂gaussianPairLaw) = 0 := by
  let c : Fin 4 → ℂ := ![1, -Complex.I, 0, 0]
  let p : Fin 4 → ℕ := ![1, 0, 0, 0]
  let q : Fin 4 → ℕ := ![0, 1, 0, 0]
  have hpoly : (fun g : Bool → ℝ => star (gaussianPairValue g)) = pairPoly c p q := by
    funext g
    simp [pairPoly, c, p, q, gaussianPairValue, Fin.sum_univ_succ]
  rw [show (fun g : Bool → ℝ => star (gaussianPairValue g)) = pairPoly c p q from hpoly]
  rw [pairPoly_integral c p q (by intro i; fin_cases i <;> simp [p])
    (by intro i; fin_cases i <;> simp [q])]
  norm_num [pairMoment, c, p, q, Fin.sum_univ_succ]

lemma pairZSqViaPoly :
    (∫ g : Bool → ℝ, gaussianPairValue g ^ 2 ∂gaussianPairLaw) = 0 := by
  let c : Fin 4 → ℂ := ![1, 2 * Complex.I, -1, 0]
  let p : Fin 4 → ℕ := ![2, 1, 0, 0]
  let q : Fin 4 → ℕ := ![0, 1, 2, 0]
  have hpoly : (fun g : Bool → ℝ => gaussianPairValue g ^ 2) = pairPoly c p q := by
    funext g
    simp [pairPoly, c, p, q, gaussianPairValue, Fin.sum_univ_succ]
    ring_nf
    norm_num [Complex.I_sq]
    ring
  rw [hpoly, pairPoly_integral c p q (by intro i; fin_cases i <;> simp [p])
    (by intro i; fin_cases i <;> simp [q])]
  norm_num [pairMoment, c, p, q, Fin.sum_univ_succ]


/- Source: CellMomentTable.lean -/
open MeasureTheory
open ProbabilityTheory

noncomputable section

def smallMomentCoeffs (a b : Fin 3) : Fin 4 → ℂ := fun i =>
  match a.val, b.val with
  | 0, 0 => (![1, 0, 0, 0] : Fin 4 → ℂ) i
  | 0, 1 => (![1, -Complex.I, 0, 0] : Fin 4 → ℂ) i
  | 0, 2 => (![1, -2 * Complex.I, -1, 0] : Fin 4 → ℂ) i
  | 1, 0 => (![1, Complex.I, 0, 0] : Fin 4 → ℂ) i
  | 1, 1 => (![1, 1, 0, 0] : Fin 4 → ℂ) i
  | 1, 2 => (![1, -Complex.I, 1, -Complex.I] : Fin 4 → ℂ) i
  | 2, 0 => (![1, 2 * Complex.I, -1, 0] : Fin 4 → ℂ) i
  | 2, 1 => (![1, Complex.I, 1, Complex.I] : Fin 4 → ℂ) i
  | 2, 2 => (![1, 2, 1, 0] : Fin 4 → ℂ) i
  | _, _ => 0

def smallMomentXPower (a b : Fin 3) : Fin 4 → ℕ := fun i =>
  match a.val, b.val with
  | 0, 0 => (![0, 0, 0, 0] : Fin 4 → ℕ) i
  | 0, 1 => (![1, 0, 0, 0] : Fin 4 → ℕ) i
  | 0, 2 => (![2, 1, 0, 0] : Fin 4 → ℕ) i
  | 1, 0 => (![1, 0, 0, 0] : Fin 4 → ℕ) i
  | 1, 1 => (![2, 0, 0, 0] : Fin 4 → ℕ) i
  | 1, 2 => (![3, 2, 1, 0] : Fin 4 → ℕ) i
  | 2, 0 => (![2, 1, 0, 0] : Fin 4 → ℕ) i
  | 2, 1 => (![3, 2, 1, 0] : Fin 4 → ℕ) i
  | 2, 2 => (![4, 2, 0, 0] : Fin 4 → ℕ) i
  | _, _ => 0

def smallMomentYPower (a b : Fin 3) : Fin 4 → ℕ := fun i =>
  match a.val, b.val with
  | 0, 0 => (![0, 0, 0, 0] : Fin 4 → ℕ) i
  | 0, 1 => (![0, 1, 0, 0] : Fin 4 → ℕ) i
  | 0, 2 => (![0, 1, 2, 0] : Fin 4 → ℕ) i
  | 1, 0 => (![0, 1, 0, 0] : Fin 4 → ℕ) i
  | 1, 1 => (![0, 2, 0, 0] : Fin 4 → ℕ) i
  | 1, 2 => (![0, 1, 2, 3] : Fin 4 → ℕ) i
  | 2, 0 => (![0, 1, 2, 0] : Fin 4 → ℕ) i
  | 2, 1 => (![0, 1, 2, 3] : Fin 4 → ℕ) i
  | 2, 2 => (![0, 2, 4, 0] : Fin 4 → ℕ) i
  | _, _ => 0

lemma gaussian_pair_z_moment_table (a b : Fin 3) :
    (∫ g : Bool → ℝ, gaussianPairValue g ^ a.val *
      star (gaussianPairValue g) ^ b.val ∂gaussianPairLaw) =
      if a = b then (Nat.factorial a.val : ℂ) else 0 := by
  have hpoly : (fun g : Bool → ℝ => gaussianPairValue g ^ a.val *
      star (gaussianPairValue g) ^ b.val) =
      pairPoly (smallMomentCoeffs a b) (smallMomentXPower a b)
        (smallMomentYPower a b) := by
    funext g
    fin_cases a <;> fin_cases b <;>
      simp [smallMomentCoeffs, smallMomentXPower, smallMomentYPower,
        pairPoly, gaussianPairValue, Complex.star_def, Fin.sum_univ_succ] <;>
      ring_nf <;> norm_num [Complex.I_sq] <;> ring
  rw [hpoly]
  rw [pairPoly_integral (smallMomentCoeffs a b) (smallMomentXPower a b)
    (smallMomentYPower a b)]
  · fin_cases a <;> fin_cases b <;>
      norm_num [smallMomentCoeffs, smallMomentXPower, smallMomentYPower,
        pairMoment, Fin.sum_univ_succ, Nat.factorial]
  · intro i
    fin_cases a <;> fin_cases b <;> fin_cases i <;>
      norm_num [smallMomentXPower]
  · intro i
    fin_cases a <;> fin_cases b <;> fin_cases i <;>
      norm_num [smallMomentYPower]


/- Source: PiCurryTest.lean -/
open MeasureTheory ProbabilityTheory

noncomputable section

abbrev CellIndex (n : ℕ) := Fin n × Fin n
abbrev RightIndex (n : ℕ) := Fin n × (Fin n × Bool)
abbrev LeftIndex (n : ℕ) := (Fin n × Fin n) × Bool
abbrev SigmaIndex (n : ℕ) := Σ _ : CellIndex n, Bool
abbrev Gaussian := gaussianReal 0 (1 / 2 : NNReal)

def reindexToCells (n : ℕ) :
    (RightIndex n → ℝ) ≃ᵐ (CellIndex n → Bool → ℝ) := by
  let assoc : LeftIndex n ≃ RightIndex n := Equiv.prodAssoc _ _ _
  let toSigma : LeftIndex n ≃ SigmaIndex n := (Equiv.sigmaEquivProd _ _).symm
  exact ((MeasurableEquiv.piCongrLeft (fun _ : LeftIndex n => ℝ) assoc.symm).trans
    (MeasurableEquiv.piCongrLeft (fun _ : SigmaIndex n => ℝ) toSigma)).trans
    (MeasurableEquiv.piCurry (fun (_ : CellIndex n) (_ : Bool) => ℝ))

lemma reindexToCells_measurePreserving (n : ℕ) :
    MeasurePreserving (reindexToCells n)
      (Measure.pi (fun _ : RightIndex n => Gaussian))
      (Measure.pi (fun _ : CellIndex n => Measure.pi (fun _ : Bool => Gaussian))) := by
  let assoc : LeftIndex n ≃ RightIndex n := Equiv.prodAssoc _ _ _
  let toSigma : LeftIndex n ≃ SigmaIndex n := (Equiv.sigmaEquivProd _ _).symm
  let e₁ := MeasurableEquiv.piCongrLeft (fun _ : LeftIndex n => ℝ) assoc.symm
  let eP := MeasurableEquiv.piCongrLeft (fun _ : SigmaIndex n => ℝ) toSigma
  let e₂ := MeasurableEquiv.piCurry (fun (_ : CellIndex n) (_ : Bool) => ℝ)
  have h₁ : MeasurePreserving e₁
      (Measure.pi (fun _ : RightIndex n => Gaussian))
      (Measure.pi (fun _ : LeftIndex n => Gaussian)) := by
    simpa [e₁, Gaussian] using
      (measurePreserving_piCongrLeft (α := fun _ : LeftIndex n => ℝ)
        (μ := fun _ : LeftIndex n => Gaussian) assoc.symm)
  have hP : MeasurePreserving eP
      (Measure.pi (fun _ : LeftIndex n => Gaussian))
      (Measure.pi (fun _ : SigmaIndex n => Gaussian)) := by
    simpa [eP, toSigma, Gaussian] using
      (measurePreserving_piCongrLeft (α := fun _ : SigmaIndex n => ℝ)
        (μ := fun _ : SigmaIndex n => Gaussian) toSigma)
  have h₂ : MeasurePreserving e₂
      (Measure.pi (fun _ : SigmaIndex n => Gaussian))
      (Measure.pi (fun _ : CellIndex n => Measure.pi (fun _ : Bool => Gaussian))) := by
    let μ : CellIndex n → Bool → Measure ℝ := fun _ _ => Gaussian
    have h := Measure.infinitePi_map_piCurry
      (X := fun (_ : CellIndex n) (_ : Bool) => ℝ) (μ := μ)
    have hfinite : (Measure.pi (fun _ : SigmaIndex n => Gaussian)).map e₂ =
        Measure.pi (fun _ : CellIndex n => Measure.pi (fun _ : Bool => Gaussian)) := by
      simpa only [Measure.infinitePi_eq_pi] using h
    exact ⟨e₂.measurable, hfinite⟩
  change MeasurePreserving (e₂ ∘ eP ∘ e₁)
    (Measure.pi (fun _ : RightIndex n => Gaussian))
    (Measure.pi (fun _ : CellIndex n => Measure.pi (fun _ : Bool => Gaussian)))
  exact h₂.comp (hP.comp h₁)

#check reindexToCells_measurePreserving


/- Source: CellProductMoment.lean -/
open MeasureTheory ProbabilityTheory

noncomputable section

instance : IsProbabilityMeasure gaussianPairLaw := by
  unfold gaussianPairLaw
  infer_instance

def cellGaussianLaw (n : ℕ) : Measure (CellIndex n → Bool → ℝ) :=
  Measure.pi (fun _ : CellIndex n => gaussianPairLaw)

def cellZ {n : ℕ} (g : CellIndex n → Bool → ℝ) (c : CellIndex n) : ℂ :=
  gaussianPairValue (g c)

def localMomentCoeffs (a b : Fin 3) : Fin 4 → ℂ := smallMomentCoeffs a b
def localMomentXPower (a b : Fin 3) : Fin 4 → ℕ := smallMomentXPower a b
def localMomentYPower (a b : Fin 3) : Fin 4 → ℕ := smallMomentYPower a b

lemma localFactor_eq_poly (a b : Fin 3) :
    (fun g : Bool → ℝ => gaussianPairValue g ^ a.val *
      star (gaussianPairValue g) ^ b.val) =
      pairPoly (localMomentCoeffs a b) (localMomentXPower a b)
        (localMomentYPower a b) := by
  simpa [localMomentCoeffs, localMomentXPower, localMomentYPower] using
    (show (fun g : Bool → ℝ => gaussianPairValue g ^ a.val *
      star (gaussianPairValue g) ^ b.val) =
      pairPoly (smallMomentCoeffs a b) (smallMomentXPower a b)
        (smallMomentYPower a b) from by
      funext g
      fin_cases a <;> fin_cases b <;>
        simp [smallMomentCoeffs, smallMomentXPower, smallMomentYPower,
          pairPoly, gaussianPairValue, Complex.star_def, Fin.sum_univ_succ] <;>
        ring_nf <;> norm_num [Complex.I_sq] <;> ring)

lemma pairPoly_integrable (c : Fin 4 → ℂ) (p q : Fin 4 → ℕ)
    (hp : ∀ i, p i ≤ 4) (hq : ∀ i, q i ≤ 4) :
    Integrable (pairPoly c p q) gaussianPairLaw := by
  unfold pairPoly
  apply integrable_finset_sum
  intro i hi
  exact (gaussian_pair_monomial_integrable (p i) (q i)).const_mul (c i)

lemma localFactor_integrable (a b : Fin 3) :
    Integrable (fun g : Bool → ℝ => gaussianPairValue g ^ a.val *
      star (gaussianPairValue g) ^ b.val) gaussianPairLaw := by
  rw [localFactor_eq_poly]
  apply pairPoly_integrable
  · intro i
    fin_cases a <;> fin_cases b <;> fin_cases i <;>
      norm_num [localMomentXPower, smallMomentXPower]
  · intro i
    fin_cases a <;> fin_cases b <;> fin_cases i <;>
      norm_num [localMomentYPower, smallMomentYPower]

lemma cellProduct_integrable {n : ℕ} (a b : CellIndex n → Fin 3) :
    Integrable (fun g : CellIndex n → Bool → ℝ =>
      ∏ c : CellIndex n, cellZ g c ^ (a c).val * star (cellZ g c) ^ (b c).val)
      (cellGaussianLaw n) := by
  change Integrable (fun g : CellIndex n → Bool → ℝ =>
    ∏ c : CellIndex n,
      (fun h : Bool → ℝ => gaussianPairValue h ^ (a c).val *
        star (gaussianPairValue h) ^ (b c).val) (g c))
    (Measure.pi (fun _ : CellIndex n => gaussianPairLaw))
  exact Integrable.fintype_prod
    (μ := fun _ : CellIndex n => gaussianPairLaw)
    (f := fun c h => gaussianPairValue h ^ (a c).val *
      star (gaussianPairValue h) ^ (b c).val)
    (fun c => localFactor_integrable (a c) (b c))

lemma cellProduct_integral {n : ℕ} (a b : CellIndex n → Fin 3) :
    (∫ g : CellIndex n → Bool → ℝ,
      ∏ c : CellIndex n, cellZ g c ^ (a c).val * star (cellZ g c) ^ (b c).val
        ∂cellGaussianLaw n) =
      ∏ c : CellIndex n,
        (if a c = b c then (Nat.factorial (a c).val : ℂ) else 0) := by
  calc
    (∫ g : CellIndex n → Bool → ℝ,
      ∏ c : CellIndex n, cellZ g c ^ (a c).val * star (cellZ g c) ^ (b c).val
        ∂cellGaussianLaw n) =
      ∏ c : CellIndex n, ∫ g : Bool → ℝ,
        gaussianPairValue g ^ (a c).val * star (gaussianPairValue g) ^ (b c).val
          ∂gaussianPairLaw := by
            change (∫ g : CellIndex n → Bool → ℝ,
              ∏ c : CellIndex n,
                (fun h : Bool → ℝ => gaussianPairValue h ^ (a c).val *
                  star (gaussianPairValue h) ^ (b c).val) (g c)
                ∂Measure.pi (fun _ : CellIndex n => gaussianPairLaw)) = _
            exact integral_fintype_prod_eq_prod
              (fun c h => gaussianPairValue h ^ (a c).val *
                star (gaussianPairValue h) ^ (b c).val)
    _ = ∏ c : CellIndex n,
        (if a c = b c then (Nat.factorial (a c).val : ℂ) else 0) := by
          apply Finset.prod_congr rfl
          intro c hc
          exact gaussian_pair_z_moment_table (a c) (b c)


/- Source: CellExpansionScratch.lean -/
open MeasureTheory ProbabilityTheory
open scoped BigOperators

noncomputable section

abbrev CPIndex (n : ℕ) := Fin n × Fin n

def edgeInd {n : ℕ} (σ : Equiv.Perm (Fin n)) (c : CPIndex n) : ℕ :=
  if c.1 = σ c.2 then 1 else 0

def edgeFin {n : ℕ} (σ : Equiv.Perm (Fin n)) (c : CPIndex n) : Fin 3 :=
  ⟨edgeInd σ c, by simp [edgeInd]; split_ifs <;> norm_num⟩

def cpZ {n : ℕ} (g : CPIndex n → Bool → ℝ) (c : CPIndex n) : ℂ :=
  gaussianPairValue (g c)

lemma product_edgeInd {n : ℕ} (σ : Equiv.Perm (Fin n))
    (z : CPIndex n → ℂ) :
    (∏ c : CPIndex n, z c ^ edgeInd σ c) = ∏ i : Fin n, z (σ i, i) := by
  classical
  rw [Fintype.prod_prod_type]
  rw [Finset.prod_comm]
  apply Finset.prod_congr rfl
  intro j hj
  rw [Finset.prod_eq_single (σ j)]
  · simp [edgeInd]
  · intro i hi hne
    simp [edgeInd, hne]
  · intro h
    exact (h (Finset.mem_univ _)).elim

lemma product_edgeFin {n : ℕ} (σ : Equiv.Perm (Fin n))
    (z : CPIndex n → ℂ) :
    (∏ c : CPIndex n, z c ^ (edgeFin σ c).val) = ∏ i : Fin n, z (σ i, i) := by
  simpa [edgeFin, edgeInd] using product_edgeInd σ z

#check product_edgeFin


/- Source: FiniteCountScratch.lean -/
set_option maxHeartbeats 0

open Finset

private theorem card_preserving_perms {α : Type*} [Fintype α] [DecidableEq α]
    (S : Finset α) :
    Nat.card {p : Equiv.Perm α // ∀ x, x ∈ S ↔ p x ∈ S} =
      S.card.factorial * (Fintype.card α - S.card).factorial := by
  classical
  let f : α → Bool := fun x => decide (x ∈ S)
  have hP (p : Equiv.Perm α) : (∀ x, x ∈ S ↔ p x ∈ S) ↔ f ∘ p = f := by
    simp [f, Function.comp_apply, funext_iff, iff_comm]
  rw [Nat.card_eq_fintype_card,
    Fintype.card_congr (Equiv.subtypeEquivRight hP), DomMulAct.stabilizer_card]
  have ht : Fintype.card {x : α // f x = true} = S.card := by
    calc
      Fintype.card {x : α // f x = true} = Fintype.card {x : α // x ∈ S} :=
        Fintype.card_congr (Equiv.subtypeEquivRight (by intro x; simp [f]))
      _ = S.card := Fintype.card_coe S
  have hf : Fintype.card {x : α // f x = false} = Fintype.card α - S.card := by
    calc
      Fintype.card {x : α // f x = false} = Fintype.card {x : α // x ∈ Sᶜ} :=
        Fintype.card_congr (Equiv.subtypeEquivRight (by intro x; simp [f]))
      _ = Sᶜ.card := Fintype.card_coe Sᶜ
      _ = Fintype.card α - S.card := Finset.card_compl S
  rw [Fintype.prod_bool]
  simp [ht, hf]

private theorem sum_inv_pairs {α : Type u} [Fintype α] [DecidableEq α] :
    (∑ p : Equiv.Perm α,
      Nat.card {S : Finset α // ∀ x, x ∈ S ↔ p x ∈ S}) =
      ∑ S : Finset α,
        Nat.card {p : Equiv.Perm α // ∀ x, x ∈ S ↔ p x ∈ S} := by
  classical
  let A : Equiv.Perm α → Type u := fun p => {S : Finset α // ∀ x, x ∈ S ↔ p x ∈ S}
  let B : Finset α → Type u := fun S => {p : Equiv.Perm α // ∀ x, x ∈ S ↔ p x ∈ S}
  let e : (Σ p : Equiv.Perm α, A p) ≃ (Σ S : Finset α, B S) := {
    toFun := fun x => ⟨x.2.1, ⟨x.1, x.2.2⟩⟩
    invFun := fun x => ⟨x.2.1, ⟨x.1, x.2.2⟩⟩
    left_inv := by intro x; cases x with | mk p q => cases q; rfl
    right_inv := by intro x; cases x with | mk S q => cases q; rfl
  }
  calc
    _ = Nat.card (Σ p, A p) := by rw [Nat.card_sigma]
    _ = Nat.card (Σ S, B S) := Nat.card_congr e
    _ = _ := by rw [Nat.card_sigma]

private theorem weighted_subset_sum (n : ℕ) :
    (∑ S ∈ (Finset.univ : Finset (Fin n)).powerset,
      S.card.factorial * (n - S.card).factorial) = (n + 1) * n.factorial := by
  classical
  rw [Finset.powerset_card_biUnion (Finset.univ : Finset (Fin n))]
  have hdis : (↑(Finset.range (n + 1)) : Set ℕ).PairwiseDisjoint
      (fun k => Finset.powersetCard k (Finset.univ : Finset (Fin n))) := by
    intro i hi j hj hij
    exact Finset.disjoint_powersetCard_of_ne hij _ _
  rw [Finset.card_univ, Fintype.card_fin]
  rw [Finset.sum_biUnion hdis]
  calc
    (∑ k ∈ Finset.range (n + 1),
      ∑ S ∈ Finset.powersetCard k (Finset.univ : Finset (Fin n)),
        S.card.factorial * (n - S.card).factorial) =
      ∑ k ∈ Finset.range (n + 1),
        Nat.choose n k * (k.factorial * (n - k).factorial) := by
          apply Finset.sum_congr rfl
          intro k hk
          rw [Finset.sum_powersetCard k (Finset.univ : Finset (Fin n))
            (fun m => m.factorial * (n - m).factorial)]
          simp only [nsmul_eq_mul, Finset.card_univ, Fintype.card_fin]
          norm_cast
    _ = ∑ _k ∈ Finset.range (n + 1), n.factorial := by
          apply Finset.sum_congr rfl
          intro k hk
          have hklt : k < n + 1 := Finset.mem_range.mp hk
          have hkle : k ≤ n := Nat.le_of_lt_succ hklt
          simpa [mul_assoc] using Nat.choose_mul_factorial_mul_factorial hkle
    _ = (n + 1) * n.factorial := by simp

theorem invariant_subset_sum (n : ℕ) :
    (∑ p : Equiv.Perm (Fin n),
      Fintype.card {S : Finset (Fin n) // ∀ x, x ∈ S ↔ p x ∈ S}) =
      (n + 1) * n.factorial := by
  classical
  calc
    (∑ p : Equiv.Perm (Fin n),
      Fintype.card {S : Finset (Fin n) // ∀ x, x ∈ S ↔ p x ∈ S}) =
      ∑ p : Equiv.Perm (Fin n),
        Nat.card {S : Finset (Fin n) // ∀ x, x ∈ S ↔ p x ∈ S} := by
            apply Finset.sum_congr rfl
            intro p hp
            rw [Nat.card_eq_fintype_card]
    _ =
        ∑ S : Finset (Fin n),
          Nat.card {p : Equiv.Perm (Fin n) // ∀ x, x ∈ S ↔ p x ∈ S} := by
            exact sum_inv_pairs (α := Fin n)
    _ = ∑ S : Finset (Fin n), S.card.factorial * (n - S.card).factorial := by
          apply Finset.sum_congr rfl
          intro S hS
          rw [card_preserving_perms (α := Fin n) S]
          simp
    _ = ∑ S ∈ (Finset.univ : Finset (Fin n)).powerset,
        S.card.factorial * (n - S.card).factorial := by
          rw [Finset.powerset_univ]
    _ = (n + 1) * n.factorial := weighted_subset_sum n

#check sum_inv_pairs
#check weighted_subset_sum


/- Source: SelectionProof.lean -/
open Finset

noncomputable section

variable {α : Type*} [Fintype α] [DecidableEq α]

def mixMap (q : Equiv.Perm α) (S : Finset α) (x : α) : α :=
  if x ∈ S then x else q x

lemma mixMap_bijective_iff (q : Equiv.Perm α) (S : Finset α) :
    Function.Bijective (mixMap q S) ↔ ∀ x, x ∈ S ↔ q x ∈ S := by
  classical
  constructor
  · intro h x
    constructor
    · intro hx
      by_contra hqx
      obtain ⟨y, hy⟩ := h.2 (q x)
      by_cases hys : y ∈ S
      · have hyx : y = q x := by simpa [mixMap, hys] using hy
        exact hqx (hyx ▸ hys)
      · have hyx : q y = q x := by simpa [mixMap, hys] using hy
        have hsame : y = x := q.injective hyx
        subst y
        exact hys hx
    · intro hqx
      by_contra hx
      have hEq : mixMap q S x = mixMap q S (q x) := by
        simp [mixMap, hx, hqx]
      have hsame := h.1 hEq
      rw [hsame] at hx
      exact hx hqx
  · intro h
    have hinj : Function.Injective (mixMap q S) := by
      intro x y hxy
      by_cases hx : x ∈ S <;> by_cases hy : y ∈ S
      · simpa [mixMap, hx, hy] using hxy
      · have hnot : q y ∉ S := by
          intro hqy
          exact hy ((h y).2 hqy)
        have : x = q y := by simpa [mixMap, hx, hy] using hxy
        exact False.elim (hnot (this ▸ hx))
      · have hnot : q x ∉ S := by
          intro hqx
          exact hx ((h x).2 hqx)
        have : q x = y := by simpa [mixMap, hx, hy] using hxy
        exact False.elim (hnot (this ▸ hy))
      · have : q x = q y := by simpa [mixMap, hx, hy] using hxy
        exact q.injective this
    exact ⟨hinj, (Finite.injective_iff_surjective.mp hinj)⟩


/- Source: BridgeScratch.lean -/
open Finset

noncomputable section

variable {α : Type*} [Fintype α] [DecidableEq α]

def compatiblePair (q : Equiv.Perm α) :=
  {ab : Equiv.Perm α × Equiv.Perm α //
    ∀ x, (ab.1 x = x ∧ ab.2 x = q x) ∨ (ab.1 x = q x ∧ ab.2 x = x)}

def canonicalInvariantSet (q : Equiv.Perm α) :=
  {S : Finset α // (∀ x, x ∈ S ↔ q x ∈ S) ∧ ∀ x, q x = x → x ∈ S}

lemma selectedMap_invariant (q p : Equiv.Perm α)
    (hsel : ∀ x, p x = x ∨ p x = q x) :
    ∀ x, p x = x ↔ p (q x) = q x := by
  intro x
  constructor
  · intro hx
    by_cases hq : q x = x
    · simpa [hq] using hx
    · obtain ⟨y, hy⟩ := p.surjective (q x)
      rcases hsel y with hyid | hyq
      · have hyx : y = q x := by simpa [hyid] using hy
        subst y
        exact hyid
      · have hyx : y = x := q.injective (by simpa [hyq] using hy)
        subst y
        rw [hx] at hy
        exact (hq hy.symm).elim
  · intro hx
    rcases hsel x with h | h
    · exact h
    · have hp : p x = p (q x) := h.trans hx.symm
      have hsame : x = q x := p.injective hp
      exact h.trans hsame.symm

def pairOfInvariant (q : Equiv.Perm α) (S : canonicalInvariantSet q) :
    compatiblePair q := by
  classical
  let hA := (mixMap_bijective_iff q S.1).2 S.2.1
  have hComp : ∀ x, x ∈ S.1ᶜ ↔ q x ∈ S.1ᶜ := by
    intro x
    simpa using not_congr (S.2.1 x)
  let hB := (mixMap_bijective_iff q S.1ᶜ).2 hComp
  let a : Equiv.Perm α := Equiv.ofBijective (mixMap q S.1) hA
  let b : Equiv.Perm α := Equiv.ofBijective (mixMap q S.1ᶜ) hB
  refine ⟨(a,b), ?_⟩
  intro x
  by_cases hx : x ∈ S.1
  · left
    simp [a, b, mixMap, hx]
  · right
    have hxc : x ∈ S.1ᶜ := by simpa using hx
    simp [a, b, mixMap, hx, hxc]

def invariantOfPair (q : Equiv.Perm α) (ab : compatiblePair q) :
    canonicalInvariantSet q := by
  classical
  let S : Finset α := Finset.univ.filter (fun x => ab.1.1 x = x)
  have hsel : ∀ x, ab.1.1 x = x ∨ ab.1.1 x = q x := by
    intro x
    rcases ab.2 x with h | h
    · exact Or.inl h.1
    · exact Or.inr h.1
  have hinv := selectedMap_invariant q ab.1.1 hsel
  have hS : ∀ x, x ∈ S ↔ q x ∈ S := by
    intro x
    simp only [S, mem_filter, mem_univ, true_and]
    exact hinv x
  have hfix : ∀ x, q x = x → x ∈ S := by
    intro x hq
    simp only [S, mem_filter, mem_univ, true_and]
    rcases ab.2 x with h | h
    · exact h.1
    · simpa [hq] using h.1
  exact ⟨S, hS, hfix⟩

lemma first_of_pair_eq_mixMap (q : Equiv.Perm α) (ab : compatiblePair q) (x : α) :
    ab.1.1 x = mixMap q (invariantOfPair q ab).1 x := by
  classical
  by_cases hx : x ∈ (invariantOfPair q ab).1
  · simp only [mixMap, if_pos hx]
    exact (Finset.mem_filter.mp hx).2
  · have hne : ab.1.1 x ≠ x := by
      intro h
      exact hx (Finset.mem_filter.mpr ⟨Finset.mem_univ x, h⟩)
    rcases ab.2 x with h | h
    · exact (hne h.1).elim
    · simp [mixMap, hx, h.1]

lemma second_of_pair_eq_mixMap_compl (q : Equiv.Perm α) (ab : compatiblePair q)
    (x : α) :
    ab.1.2 x = mixMap q ((invariantOfPair q ab).1ᶜ) x := by
  classical
  by_cases hx : x ∈ (invariantOfPair q ab).1
  · have ha : ab.1.1 x = x := (Finset.mem_filter.mp hx).2
    by_cases hq : q x = x
    · rcases ab.2 x with h | h
      · simp [mixMap, hx, hq, h.2]
      · simp [mixMap, hx, hq, h.2]
    · rcases ab.2 x with h | h
      · simp [mixMap, hx, h.2]
      · have : False := hq (h.1.symm.trans ha)
        exact this.elim
  · have hne : ab.1.1 x ≠ x := by
      intro h
      exact hx (Finset.mem_filter.mpr ⟨Finset.mem_univ x, h⟩)
    have hxc : x ∈ ((invariantOfPair q ab).1)ᶜ := by simpa using hx
    rcases ab.2 x with h | h
    · exact (hne h.1).elim
    · simp [mixMap, hxc, h.2]

def canonicalInvariantEquiv (q : Equiv.Perm α) :
    canonicalInvariantSet q ≃ compatiblePair q where
  toFun := pairOfInvariant q
  invFun := invariantOfPair q
  left_inv := by
    intro S
    apply Subtype.ext
    apply Finset.ext
    intro x
    change x ∈ (Finset.univ.filter (fun y => mixMap q S.1 y = y)) ↔ x ∈ S.1
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · intro h
      by_cases hx : x ∈ S.1
      · exact hx
      · have hq : q x = x := by simpa [mixMap, hx] using h
        exact (hx (S.2.2 x hq)).elim
    · intro hx
      simp [mixMap, hx]
  right_inv := by
    intro ab
    apply Subtype.ext
    apply Prod.ext
    · ext x
      change mixMap q (invariantOfPair q ab).1 x = ab.1.1 x
      exact (first_of_pair_eq_mixMap q ab x).symm
    · ext x
      change mixMap q ((invariantOfPair q ab).1ᶜ) x = ab.1.2 x
      exact (second_of_pair_eq_mixMap_compl q ab x).symm

#check canonicalInvariantEquiv


/- Source: WeightedInvariantScratch.lean -/
open Finset

noncomputable section

variable {α : Type*} [Fintype α] [DecidableEq α]

def fixedPoints (q : Equiv.Perm α) : Finset α :=
  Finset.univ.filter (fun x => q x = x)

def allInvariantSets (q : Equiv.Perm α) :=
  {S : Finset α // ∀ x, x ∈ S ↔ q x ∈ S}

def fixedSubsets (q : Equiv.Perm α) :=
  {F : Finset α // F ⊆ fixedPoints q}

def splitInvariant (q : Equiv.Perm α) (S : allInvariantSets q) :
    canonicalInvariantSet q × fixedSubsets q := by
  classical
  let T : Finset α := S.1 ∪ fixedPoints q
  have hTinv : ∀ x, x ∈ T ↔ q x ∈ T := by
    intro x
    simp only [T, fixedPoints, mem_union, mem_filter, mem_univ, true_and]
    constructor
    · rintro (hx | hx)
      · exact Or.inl ((S.2 x).mp hx)
      · exact Or.inr (by simp [hx])
    · rintro (hx | hx)
      · exact Or.inl ((S.2 x).mpr hx)
      · exact Or.inr (by
          exact q.injective hx)
  have hTfix : ∀ x, q x = x → x ∈ T := by
    intro x hx
    simp [T, fixedPoints, hx]
  refine (⟨T, hTinv, hTfix⟩, ⟨fixedPoints q \ S.1, ?_⟩)
  intro x hx
  exact (mem_sdiff.mp hx).1

def joinInvariant (q : Equiv.Perm α) (x : canonicalInvariantSet q × fixedSubsets q) :
    allInvariantSets q := by
  classical
  refine ⟨x.1.1 \ x.2.1, ?_⟩
  intro y
  have hF : y ∈ x.2.1 ↔ q y ∈ x.2.1 := by
    constructor
    · intro hy
      have hfix := (mem_filter.mp (x.2.2 hy)).2
      simpa [hfix] using hy
    · intro hy
      have hfix := (mem_filter.mp (x.2.2 hy)).2
      have hqy : q y = y := q.injective hfix
      simpa [hqy] using hy
  simp only [mem_sdiff]
  rw [x.1.2.1 y, hF]

def splitJoinEquiv (q : Equiv.Perm α) :
    allInvariantSets q ≃ canonicalInvariantSet q × fixedSubsets q where
  toFun := splitInvariant q
  invFun := joinInvariant q
  left_inv := by
    intro S
    apply Subtype.ext
    apply Finset.ext
    intro x
    by_cases hx : x ∈ S.1 <;> by_cases hq : q x = x <;>
      simp [splitInvariant, joinInvariant, fixedPoints, hx, hq, S.2 x]
  right_inv := by
    intro x
    apply Prod.ext
    · apply Subtype.ext
      apply Finset.ext
      intro y
      by_cases hy : q y = y
      · simp [splitInvariant, joinInvariant, fixedPoints, hy, x.1.2.2 y hy]
      · have hnotF : y ∉ x.2.1 := by
          intro hF
          exact hy ((mem_filter.mp (x.2.2 hF)).2)
        simp [splitInvariant, joinInvariant, fixedPoints, hy, hnotF,
          x.1.2.1 y]
    · apply Subtype.ext
      apply Finset.ext
      intro y
      by_cases hy : q y = y
      · have hT : y ∈ x.1.1 := x.1.2.2 y hy
        simp [splitInvariant, joinInvariant, fixedPoints, hy, hT]
      · have hF : y ∉ x.2.1 := by
          intro hmem
          exact hy ((mem_filter.mp (x.2.2 hmem)).2)
        simp [splitInvariant, joinInvariant, fixedPoints, hy, hF]

theorem weighted_canonical_card (q : Equiv.Perm α)
    [Fintype (canonicalInvariantSet q)] [Fintype (allInvariantSets q)]
    [Fintype (fixedSubsets q)] :
    Fintype.card (canonicalInvariantSet q) * 2 ^ (fixedPoints q).card =
      Fintype.card (allInvariantSets q) := by
  classical
  have hc : Fintype.card (fixedSubsets q) = 2 ^ (fixedPoints q).card := by
    let e : fixedSubsets q ≃ (fixedPoints q).powerset :=
      Equiv.subtypeEquivRight (by intro F; simp [mem_powerset])
    calc
      Fintype.card (fixedSubsets q) = Fintype.card ↥(fixedPoints q).powerset :=
        Fintype.card_congr e
      _ = (fixedPoints q).powerset.card := Fintype.card_coe _
      _ = 2 ^ (fixedPoints q).card := by simp
  calc
    Fintype.card (canonicalInvariantSet q) * 2 ^ (fixedPoints q).card =
      Fintype.card (canonicalInvariantSet q) * Fintype.card (fixedSubsets q) := by rw [hc]
    _ = Fintype.card (canonicalInvariantSet q × fixedSubsets q) := by
      rw [Fintype.card_prod]
    _ = Fintype.card (allInvariantSets q) := Fintype.card_congr (splitJoinEquiv q).symm

theorem weighted_canonical_nat_card (q : Equiv.Perm α) :
    Nat.card (canonicalInvariantSet q) * 2 ^ (fixedPoints q).card =
      Nat.card (allInvariantSets q) := by
  classical
  letI : Fintype (canonicalInvariantSet q) := by
    unfold canonicalInvariantSet
    infer_instance
  letI : Fintype (allInvariantSets q) := by
    unfold allInvariantSets
    infer_instance
  letI : Fintype (fixedSubsets q) := by
    unfold fixedSubsets
    infer_instance
  rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card]
  exact weighted_canonical_card q

theorem weighted_invariant_sum (n : ℕ) :
    (∑ q : Equiv.Perm (Fin n),
      Nat.card (canonicalInvariantSet q) * 2 ^ (fixedPoints q).card) =
      (n + 1) * n.factorial := by
  classical
  calc
    (∑ q : Equiv.Perm (Fin n),
      Nat.card (canonicalInvariantSet q) * 2 ^ (fixedPoints q).card) =
      ∑ q : Equiv.Perm (Fin n), Nat.card (allInvariantSets q) := by
        apply Finset.sum_congr rfl
        intro q hq
        exact weighted_canonical_nat_card q
    _ = (n + 1) * n.factorial := by
      -- Each summand's cardinality is the finite cardinal used by the invariant-subset count.
      have hsum : (∑ q : Equiv.Perm (Fin n), Nat.card (allInvariantSets q)) =
          ∑ q : Equiv.Perm (Fin n),
            Fintype.card {S : Finset (Fin n) // ∀ x, x ∈ S ↔ q x ∈ S} := by
        apply Finset.sum_congr rfl
        intro q hq
        letI : Fintype (allInvariantSets q) := by
          unfold allInvariantSets
          infer_instance
        exact Nat.card_eq_fintype_card
      rw [hsum]
      exact invariant_subset_sum n

#check weighted_canonical_card
#check weighted_canonical_nat_card
#check weighted_invariant_sum


/- Source: QuadTermScratch.lean -/
open MeasureTheory ProbabilityTheory
open scoped BigOperators

noncomputable section

abbrev QIndex (n : ℕ) := Fin n × Fin n

def edgeSumFin {n : ℕ} (σ ρ : Equiv.Perm (Fin n)) (c : QIndex n) : Fin 3 :=
  ⟨edgeInd σ c + edgeInd ρ c, by
    simp [edgeInd]
    split_ifs <;> omega⟩

def qCellMomentProduct {n : ℕ} (a b : QIndex n → Fin 3) : ℂ :=
  ∏ c : QIndex n, if a c = b c then (Nat.factorial (a c).val : ℂ) else 0

lemma edgeSum_prod_identity {n : ℕ} (σ ρ τ κ : Equiv.Perm (Fin n))
    (z : QIndex n → ℂ) :
    (∏ i : Fin n, z (σ i, i)) * (∏ i : Fin n, z (ρ i, i)) *
      star (∏ i : Fin n, z (τ i, i)) * star (∏ i : Fin n, z (κ i, i)) =
    ∏ c : QIndex n,
      z c ^ (edgeSumFin σ ρ c).val * star (z c) ^ (edgeSumFin τ κ c).val := by
  classical
  rw [← product_edgeFin σ z, ← product_edgeFin ρ z]
  rw [← product_edgeFin τ z, ← product_edgeFin κ z]
  simp only [star_prod, star_pow]
  calc
    ((∏ c : QIndex n, z c ^ (edgeFin σ c).val) *
        ∏ c : QIndex n, z c ^ (edgeFin ρ c).val) *
        (∏ c : QIndex n, star (z c) ^ (edgeFin τ c).val) *
        ∏ c : QIndex n, star (z c) ^ (edgeFin κ c).val =
      (∏ c : QIndex n, z c ^ (edgeFin σ c).val * z c ^ (edgeFin ρ c).val) *
        ∏ c : QIndex n, star (z c) ^ (edgeFin τ c).val *
          star (z c) ^ (edgeFin κ c).val := by
            have hAB :
                (∏ c : QIndex n, z c ^ (edgeFin σ c).val) *
                    ∏ c : QIndex n, z c ^ (edgeFin ρ c).val =
                  ∏ c : QIndex n, z c ^ (edgeFin σ c).val * z c ^ (edgeFin ρ c).val :=
              Finset.prod_mul_distrib.symm
            have hCD :
                (∏ c : QIndex n, star (z c) ^ (edgeFin τ c).val) *
                    ∏ c : QIndex n, star (z c) ^ (edgeFin κ c).val =
                  ∏ c : QIndex n, star (z c) ^ (edgeFin τ c).val *
                    star (z c) ^ (edgeFin κ c).val :=
              Finset.prod_mul_distrib.symm
            rw [hAB]
            calc
              (∏ c : QIndex n, z c ^ (edgeFin σ c).val * z c ^ (edgeFin ρ c).val) *
                  (∏ c : QIndex n, star (z c) ^ (edgeFin τ c).val) *
                  (∏ c : QIndex n, star (z c) ^ (edgeFin κ c).val) =
                (∏ c : QIndex n, z c ^ (edgeFin σ c).val * z c ^ (edgeFin ρ c).val) *
                  ((∏ c : QIndex n, star (z c) ^ (edgeFin τ c).val) *
                    (∏ c : QIndex n, star (z c) ^ (edgeFin κ c).val)) := by ac_rfl
              _ = (∏ c : QIndex n, z c ^ (edgeFin σ c).val * z c ^ (edgeFin ρ c).val) *
                  ∏ c : QIndex n, star (z c) ^ (edgeFin τ c).val * star (z c) ^ (edgeFin κ c).val := by
                    rw [hCD]
    _ = ∏ c : QIndex n,
        (z c ^ (edgeFin σ c).val * z c ^ (edgeFin ρ c).val) *
          (star (z c) ^ (edgeFin τ c).val * star (z c) ^ (edgeFin κ c).val) := by
            exact Finset.prod_mul_distrib.symm
    _ = ∏ c : QIndex n,
        z c ^ (edgeSumFin σ ρ c).val * star (z c) ^ (edgeSumFin τ κ c).val := by
            apply Finset.prod_congr rfl
            intro c hc
            simp only [edgeFin, edgeInd, edgeSumFin, Fin.val_mk]
            rw [← pow_add, ← pow_add]

lemma edgeSum_moment_integral {n : ℕ} (σ ρ τ κ : Equiv.Perm (Fin n)) :
    (∫ g : QIndex n → Bool → ℝ,
      (∏ i : Fin n, cellZ g (σ i, i)) * (∏ i : Fin n, cellZ g (ρ i, i)) *
        star (∏ i : Fin n, cellZ g (τ i, i)) * star (∏ i : Fin n, cellZ g (κ i, i))
        ∂cellGaussianLaw n) =
      ∏ c : QIndex n,
        (if edgeSumFin σ ρ c = edgeSumFin τ κ c then
          (Nat.factorial (edgeSumFin σ ρ c).val : ℂ) else 0) := by
  have hpoint : ∀ g : QIndex n → Bool → ℝ,
      (∏ i : Fin n, cellZ g (σ i, i)) * (∏ i : Fin n, cellZ g (ρ i, i)) *
          star (∏ i : Fin n, cellZ g (τ i, i)) *
          star (∏ i : Fin n, cellZ g (κ i, i)) =
        ∏ c : QIndex n,
          cellZ g c ^ (edgeSumFin σ ρ c).val *
            star (cellZ g c) ^ (edgeSumFin τ κ c).val := by
    intro g
    exact edgeSum_prod_identity σ ρ τ κ (fun c => cellZ g c)
  rw [show (fun g : QIndex n → Bool → ℝ =>
      (∏ i : Fin n, cellZ g (σ i, i)) * (∏ i : Fin n, cellZ g (ρ i, i)) *
          star (∏ i : Fin n, cellZ g (τ i, i)) *
          star (∏ i : Fin n, cellZ g (κ i, i))) =
      fun g => ∏ c : QIndex n,
          cellZ g c ^ (edgeSumFin σ ρ c).val *
            star (cellZ g c) ^ (edgeSumFin τ κ c).val from funext hpoint]
  exact cellProduct_integral (fun c => edgeSumFin σ ρ c) (fun c => edgeSumFin τ κ c)

end


/- Source: MainDerivation.lean -/
open MeasureTheory ProbabilityTheory
open scoped BigOperators

namespace PhysicsCommons.PC000238

noncomputable section

abbrev PermIndex (n : ℕ) := Equiv.Perm (Fin n)

def cellTerm {n : ℕ} (g : CellIndex n → Bool → ℝ) (σ : PermIndex n) : ℂ :=
  ∏ i : Fin n, cellZ g (σ i, i)

def cellPermanent {n : ℕ} (g : CellIndex n → Bool → ℝ) : ℂ :=
  ∑ σ : PermIndex n, cellTerm g σ

def fourCellTerm {n : ℕ} (g : CellIndex n → Bool → ℝ)
    (q : PermIndex n × PermIndex n × PermIndex n × PermIndex n) : ℂ :=
  cellTerm g q.1 * cellTerm g q.2.1 * star (cellTerm g q.2.2.1) * star (cellTerm g q.2.2.2)

lemma pair_count_eq_iff {α : Type*} [DecidableEq α] (a b c d : α) :
    (∀ y : α, (if y = a then 1 else 0) + (if y = b then 1 else 0) =
      (if y = c then 1 else 0) + (if y = d then 1 else 0)) ↔
      (c = a ∧ d = b) ∨ (c = b ∧ d = a) := by
  classical
  constructor
  · intro h
    by_cases hab : a = b
    · subst b
      have ha := h a
      have hac : a = c := by
        by_contra hnc
        by_cases had : a = d
        · simp only [if_pos rfl, if_neg hnc, if_pos had] at ha
          norm_num at ha
        · simp only [if_pos rfl, if_neg hnc, if_neg had] at ha
          norm_num at ha
      have had : a = d := by
        by_contra hnd
        simp only [if_pos rfl, if_pos hac, if_neg hnd] at ha
        norm_num at ha
      exact Or.inl ⟨hac.symm, had.symm⟩
    · have ha := h a
      have hb := h b
      have hba : b ≠ a := Ne.symm hab
      by_cases hac : a = c
      · have hdb : b = d := by
          by_contra hbd
          have hbc : b ≠ c := by
            intro hbc
            exact hba (hbc.trans hac.symm)
          simp [hba, hbc, hbd] at hb
        exact Or.inl ⟨hac.symm, hdb.symm⟩
      · have hda : a = d := by
          by_contra hnd
          simp [hab, hac, hnd] at ha
        have hbd : b ≠ d := by
          intro h
          exact hba (h.trans hda.symm)
        have hbc : b = c := by
          by_contra hbc
          simp [hba, hbd, hbc] at hb
        exact Or.inr ⟨hbc.symm, hda.symm⟩
  · intro h
    rcases h with h | h
    · rcases h with ⟨hca, hdb⟩
      subst c
      subst d
      intro y
      by_cases hya : y = a <;> by_cases hyb : y = b <;> simp [hya, hyb] <;> omega
    · rcases h with ⟨hcb, hda⟩
      subst c
      subst d
      intro y
      by_cases hya : y = a <;> by_cases hyb : y = b <;> simp [hya, hyb] <;> omega

def normalizePerm {n : ℕ} (σ : PermIndex n) : PermIndex n ≃ PermIndex n where
  toFun := fun ρ => σ⁻¹ * ρ
  invFun := fun q => σ * q
  left_inv := by intro ρ; simp [mul_assoc]
  right_inv := by intro q; simp [mul_assoc]

def normalizeTriple {n : ℕ} (σ : PermIndex n) :
    (PermIndex n × PermIndex n × PermIndex n) ≃
      (PermIndex n × PermIndex n × PermIndex n) :=
  (normalizePerm σ).prodCongr ((normalizePerm σ).prodCongr (normalizePerm σ))

lemma edge_counts_compatible_iff {n : ℕ} (σ ρ τ κ : PermIndex n) :
    (∀ c : CellIndex n, edgeSumFin σ ρ c = edgeSumFin τ κ c) ↔
      (∀ x : Fin n,
        (σ⁻¹ * τ) x = x ∧ (σ⁻¹ * κ) x = (σ⁻¹ * ρ) x ∨
        ((σ⁻¹ * τ) x = (σ⁻¹ * ρ) x ∧ (σ⁻¹ * κ) x = x)) := by
  classical
  constructor
  · intro h x
    have hcount : ∀ y : Fin n,
        (if y = σ x then 1 else 0) + (if y = ρ x then 1 else 0) =
          (if y = τ x then 1 else 0) + (if y = κ x then 1 else 0) := by
      intro y
      have hc := h (y, x)
      have hc' := congrArg Fin.val hc
      simpa [edgeSumFin, edgeInd] using hc'
    have hpair := (pair_count_eq_iff (σ x) (ρ x) (τ x) (κ x)).mp hcount
    rcases hpair with hpair | hpair
    · left
      constructor
      · simpa [Equiv.Perm.mul_apply] using congrArg σ.symm hpair.1
      · simpa [Equiv.Perm.mul_apply] using congrArg σ.symm hpair.2
    · right
      constructor
      · simpa [Equiv.Perm.mul_apply] using congrArg σ.symm hpair.1
      · simpa [Equiv.Perm.mul_apply] using congrArg σ.symm hpair.2
  · intro h c
    apply Fin.ext
    have hnorm := h c.2
    have horig : (τ c.2 = σ c.2 ∧ κ c.2 = ρ c.2) ∨
        (τ c.2 = ρ c.2 ∧ κ c.2 = σ c.2) := by
      rcases hnorm with hnorm | hnorm
      · left
        constructor
        · have hh := congrArg σ hnorm.1
          simpa [Equiv.Perm.mul_apply] using hh
        · have hh := congrArg σ hnorm.2
          simpa [Equiv.Perm.mul_apply] using hh
      · right
        constructor
        · have hh := congrArg σ hnorm.1
          simpa [Equiv.Perm.mul_apply] using hh
        · have hh := congrArg σ hnorm.2
          simpa [Equiv.Perm.mul_apply] using hh
    have hpair := (pair_count_eq_iff (σ c.2) (ρ c.2) (τ c.2) (κ c.2)).mpr horig
    simpa [edgeSumFin, edgeInd] using hpair c.1

lemma column_factorial_prod {n : ℕ} (σ ρ : PermIndex n) (x : Fin n) :
    (∏ y : Fin n, (Nat.factorial (edgeSumFin σ ρ (y, x)).val : ℂ)) =
      if σ x = ρ x then 2 else 1 := by
  classical
  by_cases h : σ x = ρ x
  · rw [if_pos h]
    rw [Finset.prod_eq_single (σ x)]
    · simp [edgeSumFin, edgeInd, h]
    · intro y hy hne
      by_cases hyr : y = ρ x
      · exact (hne (hyr.trans h.symm)).elim
      · simp [edgeSumFin, edgeInd, hne, hyr]
    · intro hmem
      exact (hmem (Finset.mem_univ _)).elim
  · rw [if_neg h]
    rw [Finset.prod_eq_single (σ x)]
    · simp [edgeSumFin, edgeInd, h]
    · intro y hy hne
      by_cases hyr : y = ρ x
      · have hR : ρ x ≠ σ x := Ne.symm h
        simp [edgeSumFin, edgeInd, hne, hyr, hR]
      · simp [edgeSumFin, edgeInd, hne, hyr]
    · intro hmem
      exact (hmem (Finset.mem_univ _)).elim

lemma edge_count_factorial_prod {n : ℕ} (σ ρ : PermIndex n) :
    (∏ c : CellIndex n, (Nat.factorial (edgeSumFin σ ρ c).val : ℂ)) =
      (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card := by
  classical
  calc
    (∏ c : CellIndex n, (Nat.factorial (edgeSumFin σ ρ c).val : ℂ)) =
        ∏ x : Fin n, ∏ y : Fin n,
          (Nat.factorial (edgeSumFin σ ρ (y, x)).val : ℂ) := by
      rw [Fintype.prod_prod_type]
      rw [Finset.prod_comm]
    _ = ∏ x : Fin n, if σ x = ρ x then (2 : ℂ) else 1 := by
      apply Finset.prod_congr rfl
      intro x hx
      exact column_factorial_prod σ ρ x
    _ = (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card := by
      have hi (x : Fin n) :
          (if σ x = ρ x then (2 : ℂ) else 1) =
            (if (σ⁻¹ * ρ) x = x then (2 : ℂ) else 1) := by
        have hiff : σ x = ρ x ↔ (σ⁻¹ * ρ) x = x := by
          constructor
          · intro h
            simpa [Equiv.Perm.mul_apply] using congrArg σ.symm h.symm
          · intro h
            have hh := congrArg σ h
            simpa [Equiv.Perm.mul_apply] using hh.symm
        by_cases h : σ x = ρ x
        · rw [if_pos h, if_pos (hiff.mp h)]
        · rw [if_neg h, if_neg (fun hh => h (hiff.mpr hh))]
      rw [Finset.prod_congr rfl (by intro x hx; exact hi x)]
      change (∏ x ∈ (Finset.univ : Finset (Fin n)),
          if (σ⁻¹ * ρ) x = x then (2 : ℂ) else 1) =
        (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card
      rw [← Finset.prod_filter]
      simp [fixedPoints]

end
end PhysicsCommons.PC000238


/- Source: ComplexMomentScratch.lean -/
open MeasureTheory ProbabilityTheory
open scoped BigOperators

namespace PhysicsCommons.PC000238

noncomputable section

set_option maxHeartbeats 0

lemma fourCellTerm_eq_product {n : ℕ} (g : CellIndex n → Bool → ℝ)
    (σ ρ τ κ : PermIndex n) :
    fourCellTerm g (σ, ρ, τ, κ) =
      ∏ c : CellIndex n,
        cellZ g c ^ (edgeSumFin σ ρ c).val *
          star (cellZ g c) ^ (edgeSumFin τ κ c).val := by
  exact edgeSum_prod_identity σ ρ τ κ (fun c => cellZ g c)

lemma fourCellTerm_integrable {n : ℕ} (σ ρ τ κ : PermIndex n) :
    Integrable (fun g : CellIndex n → Bool → ℝ => fourCellTerm g (σ, ρ, τ, κ))
      (cellGaussianLaw n) := by
  apply Integrable.congr (cellProduct_integrable (fun c => edgeSumFin σ ρ c)
    (fun c => edgeSumFin τ κ c))
  filter_upwards [] with g
  exact (fourCellTerm_eq_product g σ ρ τ κ).symm

lemma fourCellTerm_integral {n : ℕ} (σ ρ τ κ : PermIndex n) :
    (∫ g : CellIndex n → Bool → ℝ, fourCellTerm g (σ, ρ, τ, κ) ∂cellGaussianLaw n) =
      ∏ c : CellIndex n,
        (if edgeSumFin σ ρ c = edgeSumFin τ κ c then
          (Nat.factorial (edgeSumFin σ ρ c).val : ℂ) else 0) := by
  simpa [fourCellTerm, cellTerm] using edgeSum_moment_integral σ ρ τ κ

def complexFourth {n : ℕ} (g : CellIndex n → Bool → ℝ) : ℂ :=
  cellPermanent g * cellPermanent g * star (cellPermanent g) * star (cellPermanent g)

def complexFourthExpanded {n : ℕ} (g : CellIndex n → Bool → ℝ) : ℂ :=
  ∑ σ : PermIndex n, ∑ ρ : PermIndex n, ∑ τ : PermIndex n, ∑ κ : PermIndex n,
    fourCellTerm g (σ, ρ, τ, κ)

lemma complexFourth_expand {n : ℕ} (g : CellIndex n → Bool → ℝ) :
    complexFourth g = complexFourthExpanded g := by
  unfold complexFourth complexFourthExpanded cellPermanent
  simp only [star_sum]
  have h12 :
      (∑ σ : PermIndex n, cellTerm g σ) * (∑ ρ : PermIndex n, cellTerm g ρ) =
        ∑ σ : PermIndex n, ∑ ρ : PermIndex n, cellTerm g σ * cellTerm g ρ := by
    rw [Finset.sum_mul_sum]
  have h34 :
      (∑ τ : PermIndex n, star (cellTerm g τ)) *
          (∑ κ : PermIndex n, star (cellTerm g κ)) =
        ∑ τ : PermIndex n, ∑ κ : PermIndex n,
          star (cellTerm g τ) * star (cellTerm g κ) := by
    rw [Finset.sum_mul_sum]
  calc
    (((∑ σ : PermIndex n, cellTerm g σ) * (∑ ρ : PermIndex n, cellTerm g ρ)) *
        (∑ τ : PermIndex n, star (cellTerm g τ))) *
        (∑ κ : PermIndex n, star (cellTerm g κ)) =
      ((∑ σ : PermIndex n, cellTerm g σ) * (∑ ρ : PermIndex n, cellTerm g ρ)) *
        ((∑ τ : PermIndex n, star (cellTerm g τ)) *
          (∑ κ : PermIndex n, star (cellTerm g κ))) := by ac_rfl
    _ =
      (∑ σ : PermIndex n, ∑ ρ : PermIndex n, cellTerm g σ * cellTerm g ρ) *
        (∑ τ : PermIndex n, ∑ κ : PermIndex n,
          star (cellTerm g τ) * star (cellTerm g κ)) := by rw [h12, h34]
    _ = ∑ σ : PermIndex n, ∑ τ : PermIndex n,
          (∑ ρ : PermIndex n, cellTerm g σ * cellTerm g ρ) *
            (∑ κ : PermIndex n, star (cellTerm g τ) * star (cellTerm g κ)) := by
      rw [Finset.sum_mul_sum]
    _ = ∑ σ : PermIndex n, ∑ τ : PermIndex n, ∑ ρ : PermIndex n, ∑ κ : PermIndex n,
          cellTerm g σ * cellTerm g ρ * star (cellTerm g τ) * star (cellTerm g κ) := by
      apply Finset.sum_congr rfl
      intro σ hσ
      apply Finset.sum_congr rfl
      intro τ hτ
      rw [Finset.sum_mul_sum]
      apply Finset.sum_congr rfl
      intro ρ hρ
      apply Finset.sum_congr rfl
      intro κ hκ
      ac_rfl
    _ = ∑ σ : PermIndex n, ∑ ρ : PermIndex n, ∑ τ : PermIndex n, ∑ κ : PermIndex n,
          cellTerm g σ * cellTerm g ρ * star (cellTerm g τ) * star (cellTerm g κ) := by
      apply Finset.sum_congr rfl
      intro σ hσ
      rw [Finset.sum_comm]
    _ = ∑ σ : PermIndex n, ∑ ρ : PermIndex n, ∑ τ : PermIndex n, ∑ κ : PermIndex n,
          fourCellTerm g (σ, ρ, τ, κ) := by
      rfl

lemma complexFourth_integrable {n : ℕ} :
    Integrable (fun g : CellIndex n → Bool → ℝ => complexFourth g) (cellGaussianLaw n) := by
  apply Integrable.congr (integrable_finset_sum _ ?_)
  · filter_upwards [] with g
    exact (complexFourth_expand g).symm
  · intro σ hσ
    apply integrable_finset_sum
    intro ρ hρ
    apply integrable_finset_sum
    intro τ hτ
    apply integrable_finset_sum
    intro κ hκ
    exact fourCellTerm_integrable σ ρ τ κ

lemma complexFourth_integral_expanded {n : ℕ} :
    (∫ g : CellIndex n → Bool → ℝ, complexFourth g ∂cellGaussianLaw n) =
      ∑ σ : PermIndex n, ∑ ρ : PermIndex n, ∑ τ : PermIndex n, ∑ κ : PermIndex n,
        ∫ g : CellIndex n → Bool → ℝ,
          fourCellTerm g (σ, ρ, τ, κ) ∂cellGaussianLaw n := by
  rw [show (fun g : CellIndex n → Bool → ℝ => complexFourth g) =
    fun g => complexFourthExpanded g from by
      funext g
      exact complexFourth_expand g]
  simp only [complexFourthExpanded]
  have hκ (σ ρ τ : PermIndex n) :
      Integrable (fun g : CellIndex n → Bool → ℝ =>
        ∑ κ : PermIndex n, fourCellTerm g (σ, ρ, τ, κ)) (cellGaussianLaw n) := by
    apply integrable_finset_sum
    intro κ hκ
    exact fourCellTerm_integrable σ ρ τ κ
  have hτ (σ ρ : PermIndex n) :
      Integrable (fun g : CellIndex n → Bool → ℝ =>
        ∑ τ : PermIndex n, ∑ κ : PermIndex n, fourCellTerm g (σ, ρ, τ, κ))
        (cellGaussianLaw n) := by
    apply integrable_finset_sum
    intro τ hτ
    exact hκ σ ρ τ
  have hρ (σ : PermIndex n) :
      Integrable (fun g : CellIndex n → Bool → ℝ =>
        ∑ ρ : PermIndex n, ∑ τ : PermIndex n, ∑ κ : PermIndex n,
          fourCellTerm g (σ, ρ, τ, κ)) (cellGaussianLaw n) := by
    apply integrable_finset_sum
    intro ρ hρ
    exact hτ σ ρ
  calc
    (∫ g : CellIndex n → Bool → ℝ,
        ∑ σ : PermIndex n, ∑ ρ : PermIndex n, ∑ τ : PermIndex n, ∑ κ : PermIndex n,
          fourCellTerm g (σ, ρ, τ, κ) ∂cellGaussianLaw n) =
      ∑ σ : PermIndex n, ∫ g : CellIndex n → Bool → ℝ,
        ∑ ρ : PermIndex n, ∑ τ : PermIndex n, ∑ κ : PermIndex n,
          fourCellTerm g (σ, ρ, τ, κ) ∂cellGaussianLaw n := by
        apply integral_finset_sum
        intro σ hσ
        exact hρ σ
    _ = ∑ σ : PermIndex n, ∑ ρ : PermIndex n, ∫ g : CellIndex n → Bool → ℝ,
          ∑ τ : PermIndex n, ∑ κ : PermIndex n, fourCellTerm g (σ, ρ, τ, κ)
          ∂cellGaussianLaw n := by
        apply Finset.sum_congr rfl
        intro σ hσ
        apply integral_finset_sum
        intro ρ hρ'
        exact hτ σ ρ
    _ = ∑ σ : PermIndex n, ∑ ρ : PermIndex n, ∑ τ : PermIndex n,
          ∫ g : CellIndex n → Bool → ℝ, ∑ κ : PermIndex n,
            fourCellTerm g (σ, ρ, τ, κ) ∂cellGaussianLaw n := by
        apply Finset.sum_congr rfl
        intro σ hσ
        apply Finset.sum_congr rfl
        intro ρ hρ'
        exact integral_finset_sum _ (by
          intro τ hτ'
          exact hκ σ ρ τ)
    _ = ∑ σ : PermIndex n, ∑ ρ : PermIndex n, ∑ τ : PermIndex n, ∑ κ : PermIndex n,
          ∫ g : CellIndex n → Bool → ℝ,
            fourCellTerm g (σ, ρ, τ, κ) ∂cellGaussianLaw n := by
        apply Finset.sum_congr rfl
        intro σ hσ
        apply Finset.sum_congr rfl
        intro ρ hρ'
        apply Finset.sum_congr rfl
        intro τ hτ'
        exact integral_finset_sum _ (by
          intro κ hκ'
          exact fourCellTerm_integrable σ ρ τ κ)

lemma compatible_factorial_prod {n : ℕ} (σ ρ τ κ : PermIndex n)
    (h : ∀ c : CellIndex n, edgeSumFin σ ρ c = edgeSumFin τ κ c) :
    (∏ c : CellIndex n, (Nat.factorial (edgeSumFin σ ρ c).val : ℂ)) =
      (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card := by
  exact edge_count_factorial_prod σ ρ

lemma fourCellTerm_integral_eq_if {n : ℕ} (σ ρ τ κ : PermIndex n) :
    (∫ g : CellIndex n → Bool → ℝ, fourCellTerm g (σ, ρ, τ, κ) ∂cellGaussianLaw n) =
      if ∀ c : CellIndex n, edgeSumFin σ ρ c = edgeSumFin τ κ c then
        (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card else 0 := by
  rw [fourCellTerm_integral]
  by_cases h : ∀ c : CellIndex n, edgeSumFin σ ρ c = edgeSumFin τ κ c
  · have hprod :
      (∏ c : CellIndex n, (if edgeSumFin σ ρ c = edgeSumFin τ κ c then
        (Nat.factorial (edgeSumFin σ ρ c).val : ℂ) else 0)) =
      ∏ c : CellIndex n, (Nat.factorial (edgeSumFin σ ρ c).val : ℂ) := by
        apply Finset.prod_congr rfl
        intro c hc
        simp [h c]
    rw [if_pos h, hprod, edge_count_factorial_prod]
  · rw [if_neg h]
    obtain ⟨c, hc⟩ := not_forall.mp h
    have hz : ∏ c : CellIndex n,
        (if edgeSumFin σ ρ c = edgeSumFin τ κ c then
          (Nat.factorial (edgeSumFin σ ρ c).val : ℂ) else 0) = 0 := by
      apply Finset.prod_eq_zero (Finset.mem_univ c)
      simp [hc]
    simp [h, hz]

end
end PhysicsCommons.PC000238


/- Source: ComplexAggregateScratch.lean -/
open Finset
open scoped BigOperators

namespace PhysicsCommons.PC000238

noncomputable section

set_option maxHeartbeats 0

lemma sum_ite_property_test {β : Type*} [Fintype β] (P : β → Prop) [DecidablePred P]
    (w : ℂ) :
    (∑ x : β, if P x then w else 0) = (Nat.card {x // P x} : ℂ) * w := by
  classical
  let s : Finset β := Finset.univ.filter P
  have hsum : (∑ x : β, if P x then w else 0) = ∑ x ∈ s, w := by
    simp [s, ← Finset.sum_filter]
  have hcard : s.card = Nat.card {x // P x} := by
    letI : Fintype {x // x ∈ s} := Finset.Subtype.fintype s
    calc
      s.card = Fintype.card {x // x ∈ s} := (Fintype.card_coe s).symm
      _ = Nat.card {x // x ∈ s} := (Nat.card_eq_fintype_card).symm
      _ = Nat.card {x // P x} := Nat.card_congr (Equiv.subtypeEquivRight (by intro x; simp [s]))
  calc
    _ = ∑ x ∈ s, w := hsum
    _ = (s.card : ℂ) * w := by simp [nsmul_eq_mul]
    _ = (Nat.card {x // P x} : ℂ) * w := by rw [hcard]

lemma compatible_pair_sum_test {n : ℕ} (σ ρ : PermIndex n) :
    (∑ τ : PermIndex n, ∑ κ : PermIndex n,
      if ∀ c : CellIndex n, edgeSumFin σ ρ c = edgeSumFin τ κ c then
        (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card else 0) =
      (Nat.card (canonicalInvariantSet (σ⁻¹ * ρ)) : ℂ) *
        (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card := by
  classical
  let q : PermIndex n := σ⁻¹ * ρ
  let w : ℂ := (2 : ℂ) ^ (fixedPoints q).card
  let P : PermIndex n × PermIndex n → Prop := fun ab =>
    ∀ x : Fin n, (ab.1 x = x ∧ ab.2 x = q x) ∨ (ab.1 x = q x ∧ ab.2 x = x)
  let e : (PermIndex n × PermIndex n) ≃ (PermIndex n × PermIndex n) :=
    (normalizePerm σ).prodCongr (normalizePerm σ)
  let g : PermIndex n × PermIndex n → ℂ := fun ab =>
    if ∀ c : CellIndex n,
      edgeSumFin σ ρ c = edgeSumFin (σ * ab.1) (σ * ab.2) c then w else 0
  have hnorm (u v : PermIndex n) :
      (∀ c : CellIndex n,
        edgeSumFin σ ρ c = edgeSumFin (σ * u) (σ * v) c) ↔ P (u, v) := by
    have h := edge_counts_compatible_iff σ ρ (σ * u) (σ * v)
    change _ ↔ _
    simpa [P, q, Equiv.Perm.mul_apply] using h
  calc
    _ = ∑ ab : PermIndex n × PermIndex n,
        if ∀ c : CellIndex n, edgeSumFin σ ρ c = edgeSumFin ab.1 ab.2 c then w else 0 := by
          symm
          exact Fintype.sum_prod_type (fun ab =>
            if ∀ c : CellIndex n, edgeSumFin σ ρ c = edgeSumFin ab.1 ab.2 c then w else 0)
    _ = ∑ ab : PermIndex n × PermIndex n, g (e ab) := by
          apply Finset.sum_congr rfl
          intro ab hab
          simp [g, e, normalizePerm, Equiv.Perm.mul_apply]
    _ = ∑ ab : PermIndex n × PermIndex n, g ab := Equiv.sum_comp e g
    _ = ∑ ab : PermIndex n × PermIndex n, if P ab then w else 0 := by
          apply Finset.sum_congr rfl
          intro ab hab
          rcases ab with ⟨u, v⟩
          change (if ∀ c : CellIndex n,
            edgeSumFin σ ρ c = edgeSumFin (σ * u) (σ * v) c then w else 0) = _
          by_cases hp : ∀ c : CellIndex n,
              edgeSumFin σ ρ c = edgeSumFin (σ * u) (σ * v) c
          · have hP := (hnorm u v).mp hp
            rw [if_pos hp, if_pos hP]
          · have hP : ¬ P (u, v) := fun h => hp ((hnorm u v).mpr h)
            rw [if_neg hp, if_neg hP]
    _ = (Nat.card {ab : PermIndex n × PermIndex n // P ab} : ℂ) * w :=
          sum_ite_property_test P w
    _ = (Nat.card (canonicalInvariantSet q) : ℂ) * w := by
          change (Nat.card (compatiblePair q) : ℂ) * w = _
          rw [← Nat.card_congr (canonicalInvariantEquiv q)]
    _ = (Nat.card (canonicalInvariantSet (σ⁻¹ * ρ)) : ℂ) *
          (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card := by rfl

lemma complexFourth_integral_value_test {n : ℕ} :
    (∫ g : CellIndex n → Bool → ℝ, complexFourth g ∂cellGaussianLaw n) =
      ((n + 1) * (n.factorial ^ 2) : ℂ) := by
  rw [complexFourth_integral_expanded]
  simp_rw [fourCellTerm_integral_eq_if]
  calc
    (∑ σ : PermIndex n, ∑ ρ : PermIndex n, ∑ τ : PermIndex n, ∑ κ : PermIndex n,
        if ∀ c : CellIndex n, edgeSumFin σ ρ c = edgeSumFin τ κ c then
          (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card else 0) =
      ∑ σ : PermIndex n, ∑ ρ : PermIndex n,
        (Nat.card (canonicalInvariantSet (σ⁻¹ * ρ)) : ℂ) *
          (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card := by
            apply Finset.sum_congr rfl
            intro σ hσ
            apply Finset.sum_congr rfl
            intro ρ hρ
            exact compatible_pair_sum_test σ ρ
    _ = ∑ σ : PermIndex n, ((n + 1) * n.factorial : ℂ) := by
          apply Finset.sum_congr rfl
          intro σ hσ
          calc
            (∑ ρ : PermIndex n,
                (Nat.card (canonicalInvariantSet (σ⁻¹ * ρ)) : ℂ) *
                  (2 : ℂ) ^ (fixedPoints (σ⁻¹ * ρ)).card) =
              ∑ q : PermIndex n,
                (Nat.card (canonicalInvariantSet q) : ℂ) *
                  (2 : ℂ) ^ (fixedPoints q).card := by
                    exact Equiv.sum_comp (normalizePerm σ) (fun q =>
                      (Nat.card (canonicalInvariantSet q) : ℂ) *
                        (2 : ℂ) ^ (fixedPoints q).card)
            _ = ((n + 1) * n.factorial : ℂ) := by
                    have h := weighted_invariant_sum n
                    norm_cast at h ⊢
    _ = ((n + 1) * (n.factorial ^ 2) : ℂ) := by
          simp [Finset.sum_const, Fintype.card_perm]
          ring

end
end PhysicsCommons.PC000238


/- Source: BridgeScratchFinal.lean -/
open MeasureTheory
open scoped BigOperators
open PhysicsCommons.PC000238

namespace PhysicsCommons.PC000238

noncomputable section

lemma ginibre_permanent_eq_cellPermanent {n : ℕ} (x : Coordinates n) :
    (ginibreMatrix n x).permanent = cellPermanent (reindexToCells n x) := by
  have hReindex (i j : Fin n) (b : Bool) :
      reindexToCells n x (i, j) b = x (i, j, b) := rfl
  have hEntry (i j : Fin n) :
      (ginibreMatrix n x) i j = cellZ (reindexToCells n x) (i, j) := by
    apply Complex.ext <;>
      simp [ginibreMatrix, cellZ, gaussianPairValue, hReindex]
  simp only [Matrix.permanent, cellPermanent, cellTerm]
  apply Finset.sum_congr rfl
  intro σ hσ
  apply Finset.prod_congr rfl
  intro i hi
  exact hEntry (σ i) i

lemma complexFourth_eq_ofReal_norm_fourth {n : ℕ} (g : CellIndex n → Bool → ℝ) :
    complexFourth g = Complex.ofReal (‖cellPermanent g‖ ^ 4) := by
  unfold complexFourth
  calc
    cellPermanent g * cellPermanent g * star (cellPermanent g) * star (cellPermanent g) =
        (cellPermanent g * star (cellPermanent g)) *
          (cellPermanent g * star (cellPermanent g)) := by ac_rfl
    _ = Complex.ofReal (‖cellPermanent g‖ ^ 4) := by
      simp [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
      push_cast
      ring

lemma pointwise_normalized_eq_re {n : ℕ} (x : Coordinates n) :
    normalizedPermanentFourthPower n x =
      Complex.re (complexFourth (reindexToCells n x)) / (n.factorial : ℝ) ^ 2 := by
  unfold normalizedPermanentFourthPower
  rw [ginibre_permanent_eq_cellPermanent]
  rw [complexFourth_eq_ofReal_norm_fourth]
  simp only [Complex.ofReal_re]
  ring

lemma coordinateLaw_measurePreserving_cells (n : ℕ) :
    MeasurePreserving (reindexToCells n) (coordinateLaw n) (cellGaussianLaw n) := by
  simpa [coordinateLaw, cellGaussianLaw, gaussianPairLaw, Gaussian] using
    reindexToCells_measurePreserving n

lemma normalizedPermanentFourthPower_integrable (n : ℕ) :
    Integrable (normalizedPermanentFourthPower n) (coordinateLaw n) := by
  have hcomplex : Integrable (fun g : CellIndex n → Bool → ℝ => complexFourth g)
      (cellGaussianLaw n) := complexFourth_integrable
  have hmp := coordinateLaw_measurePreserving_cells n
  have hcomplex' : Integrable
      (fun x : Coordinates n => complexFourth (reindexToCells n x)) (coordinateLaw n) := by
    exact (hmp.integrable_comp hcomplex.aestronglyMeasurable).mpr hcomplex
  have hreal' : Integrable
      (fun x : Coordinates n => Complex.re (complexFourth (reindexToCells n x)))
      (coordinateLaw n) := hcomplex'.re
  have hscale : Integrable
      (fun x : Coordinates n => Complex.re (complexFourth (reindexToCells n x)) /
        (n.factorial : ℝ) ^ 2) (coordinateLaw n) := by
    exact hreal'.div_const _
  exact hscale.congr (Filter.Eventually.of_forall
    (fun x => (pointwise_normalized_eq_re (n := n) x).symm))

theorem normalizedPermanentFourthPower_integral (n : ℕ) :
    (∫ x, normalizedPermanentFourthPower n x ∂coordinateLaw n) = (n : ℝ) + 1 := by
  have hcomplex : Integrable (fun g : CellIndex n → Bool → ℝ => complexFourth g)
      (cellGaussianLaw n) := complexFourth_integrable
  have hmp := coordinateLaw_measurePreserving_cells n
  have hcomplex' : Integrable
      (fun x : Coordinates n => complexFourth (reindexToCells n x)) (coordinateLaw n) := by
    exact (hmp.integrable_comp hcomplex.aestronglyMeasurable).mpr hcomplex
  have hcomp :
      (∫ x : Coordinates n, complexFourth (reindexToCells n x) ∂coordinateLaw n) =
        ∫ g : CellIndex n → Bool → ℝ, complexFourth g ∂cellGaussianLaw n :=
    hmp.integral_comp' (fun g => complexFourth g)
  have hreal :
      (∫ x : Coordinates n, Complex.re (complexFourth (reindexToCells n x))
        ∂coordinateLaw n) =
        (n + 1 : ℝ) * (n.factorial : ℝ) ^ 2 := by
    calc
      (∫ x : Coordinates n, Complex.re (complexFourth (reindexToCells n x))
          ∂coordinateLaw n) = Complex.re
          (∫ x : Coordinates n, complexFourth (reindexToCells n x) ∂coordinateLaw n) :=
        integral_re hcomplex'
      _ = Complex.re
          (∫ g : CellIndex n → Bool → ℝ, complexFourth g ∂cellGaussianLaw n) := by
        rw [hcomp]
      _ = (n + 1 : ℝ) * (n.factorial : ℝ) ^ 2 := by
        rw [complexFourth_integral_value_test]
        norm_cast
  rw [show (fun x : Coordinates n => normalizedPermanentFourthPower n x) =
      fun x => Complex.re (complexFourth (reindexToCells n x)) /
        (n.factorial : ℝ) ^ 2 from funext (pointwise_normalized_eq_re (n := n))]
  change (∫ x : Coordinates n,
    Complex.re (complexFourth (reindexToCells n x)) *
      ((n.factorial : ℝ) ^ 2)⁻¹ ∂coordinateLaw n) = (n : ℝ) + 1
  rw [integral_mul_const]
  rw [hreal]
  field_simp

end
end PhysicsCommons.PC000238


open PhysicsCommons.PC000238

theorem ginibre_permanent_fourth_moment (n : ℕ) (hn : 0 < n) :
    Integrable (normalizedPermanentFourthPower n) (coordinateLaw n) ∧
      (∫ g, normalizedPermanentFourthPower n g ∂(coordinateLaw n)) = (n : ℝ) + 1 := by
  constructor
  · exact normalizedPermanentFourthPower_integrable n
  · exact normalizedPermanentFourthPower_integral n
