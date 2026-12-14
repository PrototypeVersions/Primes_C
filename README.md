# Primes_C — a bounded-degree factor-count approach to twin primes

13 December 2026. Independent research workspace. **No proof of twin primes, Goldbach, or Beal is claimed.**

Read-only sources: [Primes_A](https://github.com/PrototypeVersions/Primes_A) (especially REFLECTION.md, PARITY_TEST.md, TWIN_LONG.md and GAP_OBSTRUCTION.md) and [Primes_B](https://github.com/PrototypeVersions/Primes_B) (README.md and REVIEW.md). Neither is modified. A proposes square-root reflected-divisor correlations; B verifies algebra, corrects the higher-factor sign claim and exposes a parity obstruction. A's analytic correlations are not certified here.

## An independent target

The main note [CUBIC_MOMENTS.md](CUBIC_MOMENTS.md) develops an elementary, bounded-coefficient cubic minorant on pairs of X^(2/9)-rough integers separated by exactly 2. Its four factorial moments would suffice, even with limited accuracy, to establish a positive proportion of the predicted twin-prime count. It avoids the unbounded higher-factor signed weights in A/B, but the requisite moment estimate is OPEN. The proposed reference value is positive with an elementary rational certificate, independent of numerical integration. See the note for exact statements and caveats.

The companion [check_moments.py](check_moments.py) tests exact finite identities and prints the score, not a proof by computation.

## Research discipline and handoff

1. First attempt a genuinely arithmetic estimate of the cubic combination. Do not assume independent factor counts. In particular, test every proposed estimate against the parity-deleted model in B.
2. Split marked-prime products by their size and side of the shift; examine switching and bilinear/dispersion estimates. Merely expanding CRT congruences with a trivial remainder does not suffice.
3. Compare known bounds for two-point multiplicative functions, Chen's sieve and the function-field analogues. A claimed fixed-form Chowla theorem does not automatically apply to polynomially moving roughness or yield the X/log^2 X accuracy needed here.
4. If this avenue stalls, revisit the square-root correlation audit in A, or investigate Goldbach's exact additive shift analog; for Beal keep the effective-abc and modular signature problems separate. Ordinary abc finiteness is not elimination.
5. Label all assumptions and new lemmas; retain failed estimates. No novelty or publication claim before independent review.


## Second pass: exact optimization

See [MOMENT_OPTIMIZATION.md](MOMENT_OPTIMIZATION.md) for a nonnegative zero-twin table matching every reference quadratic moment, an exact certificate that the original cubic is optimal among all bivariate cubic minorants, and a simpler cubic dropping pure third moments. The remaining target is mixed second-first moments with nonlargest prime marks, including combined moduli up to X^(7/6). Run `python verify_optimization.py` (SymPy required) to verify symbolic identities. No full proof or arithmetic moment bound yet.

## Third pass: quarter-cutoff quadratic target

See [QUARTER_CUTOFF.md](QUARTER_CUTOFF.md). Increasing the roughness threshold to X^(1/4) permits an optimal quadratic minorant with positive reference score (approximately 0.3966 times the twin-prime prediction). The standard dimension-two upper sieve bounds the contribution of nonlargest marked primes above X^(1/2-epsilon) by O((epsilon+o_epsilon(1))X/log^2 X). Consequently only marked moduli bounded below X by a fixed power are required, but the rough cofactor correlations on these progressions remain unproved. The higher cutoff also falls outside the usual dimension-two lower sieve's positive range. Run `python check_quarter.py` for exact finite checks. Next: attack the signed arithmetic combination itself; do not regard further polynomial optimization as a solution to parity.

## Fourth pass: direct divisor marks

[DIRECT_DIVISORS.md](DIRECT_DIVISORS.md) removes the largest-prime condition from the quadratic moments at theta>=3/10. The reference score at theta=3/10 is about 0.74185 (certified >13/18). The triple-factor contamination is unconditionally O((eta^2+o_eta(1))X/log^2 X), eta=1/3-theta, by a standard two-linear-form upper sieve. The resulting four-term signed CRT correlation has only ordinary marks and moduli <=X^(1-2epsilon). It still requires a genuinely new roughness-sensitive estimate. Further polynomial refinements are unlikely to help; prioritize independent audit of A's analytic reduction or a new bilinear mechanism. Finite checks from prior passes were independently rerun. No full proof.

## Fifth pass: independent reflection audit

[REFLECTION_AUDIT.md](REFLECTION_AUDIT.md) checks the published Maynard, Bettin--Chandee and fundamental-lemma hypotheses used in A's Section 2, reconstructs the two-divisor remainder estimate, and strengthens its allowable sieve level from the chosen X^(1/1000) to X^kappa for any fixed kappa<1/58. The improvement uses the full trilinear frequency sum and sparse coefficient norms. This supports the analytic reduction but does not establish positivity of the even-composite correlation. Expert review and comparison with established asymptotic-sieve literature remain necessary. No full proof.

## Sixth pass: relative parity and the new December 9 preprint

[RELATIVE_PARITY.md](RELATIVE_PARITY.md) checks the statements of Hughes, arXiv:2612.15815v1 (not an independently verified proof). Conditional on its theorems, it derives relative same/opposite parity equidistribution for exact shifted rough pairs at z=exp((log X)^a), a<1/2; all four parity cells for a<1/4; and parity equidistribution at shifted primes for a<1/2 by using a separate polylogarithmic Cramer cutoff. None reaches polynomial roughness. An unconditional reweighting argument quantifies why the cited error scales cannot detect deletion of all twins. The note isolates a sufficient special-function prime-comparison bound at z=X^theta, 1/3<theta<1/2, with error o(X/log X), rather than an impossible blanket strengthening over arbitrary multiplicative functions. Next inspect the preprint amplifier for this specific pair of tests, or mark the twin route stalled if no relative estimate is available. No full proof or novelty claim.

## Seventh pass: amplifier support obstruction and the missing prime atom

[AMPLIFIER_LIMIT.md](AMPLIFIER_LIMIT.md) audits Hughes's amplifier: all polynomially rough integers lie in the unamplified remainder, so its strong many-band estimate gives no improvement for our target. Even extending bands to polynomial scales does not fix the support problem for primes and semiprimes. Independently, BV and the fundamental lemma give the Cramer semiprime-band profile with density 1/[t(1-t)], and a standard upper sieve gives a bounded limiting density for actual shifted semiprimes. There is no atom of semiprime mass at the balanced endpoint. The twin-prime contribution is a separate additive constant, undetermined even by perfect semiprime-band asymptotics. This branch is stalled; a genuinely new absolute lower estimate is needed. Recommended next pass: switch to a concrete Beal signature problem or independently assess the reflected-correlation partial theorem for publication. No full proof.
