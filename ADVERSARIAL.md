# Adversarial verification — Erdős 175 remainder

Independent verifier: `verify175.py` (Python standard library only). It uses
Legendre's digit-sum formula v_p(C(2n,n)) = (2·s_p(n) − s_p(2n))/(p−1),
a different formula from the Kummer-carries implementation in `census175.c`.

Checks performed (2026-12-24, all passed):
1. Every claimed survivor n re-checked directly: v_p ≤ 1 for all odd
   primes p ≤ sqrt(2n).
2. Brute force over all 5 ≤ n ≤ 200000 (no candidate generation): the
   no-odd-square list and the f(n) ≤ 6 list match the census output
   restricted to that range exactly (22438 f ≤ 6 rows).
3. Spot-check every 997th row of `f_le_6.txt` by direct f computation;
   record values f(540928)=3, f(537927682)=4, f(939786752)=5,
   f(973096960)=6 confirmed.
4. Ratio-record logic re-derived in the verifier: minimum over the complete
   f ≤ 4 list by exact integer comparison (n2^f1 vs n1^f2), and
   5/ln(10^9) ≈ 0.241275 > 4/ln(537927682) ≈ 0.198973, so f ≥ 5 cannot
   beat it on n ≤ 10^9.
5. Negative controls: 787 is (correctly) rejected as a survivor;
   f(537927682) ≠ 3.

Completeness arguments a reviewer should check:
- Candidate generation: v_3 ≤ 1 iff at most one base-3 digit position
  generates a carry when doubling; the recursion enumerates exactly those
  digit patterns (20 digits; 3^18 < 10^9 < 3^19, values > 10^9 are
  discarded by the range check). Candidate count 3,145,723 for
  5 ≤ n ≤ 10^9 (a digit DP including n < 5 gives 3,145,728).
- f(n) ≥ popcount(n), so popcount ≤ 6 enumeration is complete for f ≤ 6.
- Odd p > sqrt(2n) has v_p(C(2n,n)) ≤ 1 (only p^1 can divide with
  multiplicity; p^2 > 2n cannot divide C(2n,n) with exponent ≥ 2 since
  v_p = #{k : frac(n/p^k) ≥ 1/2} and p^2 > 2n leaves at most k=1).

Clean-copy test: package copied to a fresh directory; documented commands
rerun at reduced bound (10^7) reproducing the 22 survivors, and
`verify175.py` rerun against the shipped data files. See `clean_copy.log`.

Caveats: the main Erdős 175 statement is proved and is not claimed here.
Only the open f(n) remainder and the finite no-odd-square census are
addressed. No solver is trusted; all arithmetic is exact integer arithmetic.
