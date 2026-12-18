import PlaneForever

/- Derivations in the archive's infinite-plane model. No sampled traces. -/
namespace Sweeper

theorem triple_time (j n : Nat) :
    tsum 0 n (3*j) = 108*j*j + (2926+72*n)*j := by
  induction j generalizing n with
  | zero => simp [tsum]
  | succ j ih =>
    rw [show 3*(j+1) = 3*j+1+1+1 by omega, tsum, tsum, tsum]
    change 12*(2+2*n)+934 + (12*(2+2*(n+1))+1058 +
      (12*(2+2*(n+2))+898 + tsum 0 (n+3) (3*j))) = _
    rw [ih]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one]
    omega

theorem triple_rise (j : Nat) : asum 0 (3*j) = 3*j := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [show 3*(j+1) = 3*j+1+1+1 by omega, asum, asum, asum]
    change 2+(0+(1+asum 0 (3*j))) = _
    omega

def prepared : PSt := ⟨idealPlane (initial0 0).g 0 (-14), 0, 6, 3⟩

theorem triple_pose (j : Nat) :
    let u := runP (108*j*j + 2926*j) prepared
    u.x = -9*(j : Int) ∧ u.y = 6-3*(j : Int) ∧ u.h = 3 := by
  have a := forever (3*j) 0 0 0 (-14) _ (by decide)
    (good_ideal (initial0 0).g 0 (-14))
  rw [triple_time, triple_rise, Nat.zero_add, Nat.mul_mod_right] at a
  change (runP (108*j*j + 2926*j) prepared).x = 0 - 3*((3*j : Nat) : Int) + 0 ∧
    (runP (108*j*j + 2926*j) prepared).y = -14 - ((3*j : Nat) : Int) + 20 ∧
    (runP (108*j*j + 2926*j) prepared).h = 3 ∧ _ at a
  exact ⟨a.1.trans (by omega), a.2.1.trans (by omega), a.2.2.1⟩

-- Obtain a successful proper prefix before invoking the window bound.
theorem cycle_prefix (q n i : Nat) (hq : q < 3) (hi : i < clockQ q n)
    (ox oy : Int) (p : Int → Int → Nat) (g : Good ox oy (initQ q n).g p) :
    let s := initQ q n
    let r := runP i ⟨p, ox+s.x, oy+s.y, s.h⟩
    ox-2 ≤ r.x ∧ r.x ≤ ox+47 := by
  have complete : ∃ v, runN (clockQ q n) (initQ q n) = some v := by
    obtain rfl | rfl | rfl : q = 0 ∨ q = 1 ∨ q = 2 := by omega
    · exact ⟨_, cycle_runN0 n⟩
    · exact ⟨_, cycle_runN1 n⟩
    · exact ⟨_, cycle_runN2 n⟩
  obtain ⟨v, hv⟩ := complete
  rw [← Nat.add_sub_of_le (Nat.le_of_lt hi), runN_add] at hv
  cases hu : runN i (initQ q n) with
  | none => rw [hu] at hv; contradiction
  | some u =>
    have hx : -2 ≤ u.x ∧ u.x ≤ 47 := by
      obtain rfl | rfl | rfl : q = 0 ∨ q = 1 ∨ q = 2 := by omega
      · exact first_arrival0 n i u hi hu
      · exact first_arrival1 n i u hi hu
      · exact first_arrival2 n i u hi hu
    have he := (runN_sim i _ _ hu ox oy p g.1).1
    dsimp only
    rw [he]
    omega

-- The contradiction used in the partial-row argument. The dynamical
-- interpretation of the five counts is proved separately in PROOF.md.
theorem row_witness (a b c d e : Nat)
    (even : (a+b+c+d+e)%2 = 0) (hc : c ≤ 4) (hd : d ≤ 2) (he : e ≤ 1) :
    a > 0 ∨ b > 0 ∨ (0 < c ∧ c < 4) ∨ d < 2 ∨ e < 1 := by omega

-- Index 0 represents column -3. Check every phase's literals rather
-- than assuming equality from one instance of the five-stage chain.
def band (r : Row) := (r.drop 1).take 5

theorem row_tables :
    [top0.length, top1.length, top2.length] = [29, 30, 29] ∧
    [bulk0, bulk1, bulk2].map band = List.replicate 3 [0,0,0,1,4] ∧
    (rp0 ++ rp1 ++ rp2).map band = List.replicate 6 [1,4,4,2,4] ∧
    (rpp0 ++ rpp1 ++ rpp2).map band = List.replicate 6 [1,4,4,3,5] := by
  decide +kernel

#print axioms row_tables
#print axioms triple_pose
#print axioms cycle_prefix
#print axioms row_witness
end Sweeper
