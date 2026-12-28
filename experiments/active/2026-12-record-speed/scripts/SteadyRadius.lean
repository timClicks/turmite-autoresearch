import Steady

/- Corollary of Oliver Boersma's Steady.steady. See REFEREES.md for the
   pinned import. Quantifying over s and i expresses the running maximum
   without choosing a time or coordinate where it is attained. -/
open Steady

theorem steadyRadius {d Q A : Nat} (M : Machine d Q A) (c : Config d Q A)
    (bg : Fin A) (hc : FinitelyMany c bg) :
    Highway M c ∨ ∀ C : Nat, ∃ T : Nat, ∀ t : Nat, T ≤ t →
      ∀ s : Nat, s ≤ t → ∀ i, C * ((run M c s).pos i - c.pos i).natAbs ≤ t := by
  rcases steady M c bg hc with hw | slow
  · exact Or.inl hw
  right
  intro C
  obtain ⟨N, hN⟩ := slow (2 * C)
  -- Give half the budget to the fixed initial offset. A single finite
  -- sum bounds every earlier displacement, however long the transient.
  suffices h : ∃ T : Nat, ∀ t : Nat, T ≤ t → ∀ i, ∀ s : Nat, s ≤ t →
      C * ((run M c s).pos i - c.pos i).natAbs ≤ t by
    obtain ⟨T, hT⟩ := h
    exact ⟨T, fun t ht s hs i => hT t ht i s hs⟩
  apply all_late
  intro i
  let early := fun s => C * ((run M c s).pos i - c.pos i).natAbs
  refine ⟨sum early N + 2 * (C * (c.pos i).natAbs), ?_⟩
  intro t ht s hs
  by_cases h : s < N
  · exact Nat.le_trans (le_sum early h) (by omega)
  have late := hN s (by omega) i
  rw [Nat.mul_assoc] at late
  have triangle : ((run M c s).pos i - c.pos i).natAbs ≤
      ((run M c s).pos i).natAbs + (c.pos i).natAbs := by omega
  apply Nat.le_trans (Nat.mul_le_mul_left C triangle)
  rw [Nat.mul_add]
  omega

#print axioms steadyRadius
