import Cuts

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
#print axioms PC001363.square_exp_thresholdCuts_bound
