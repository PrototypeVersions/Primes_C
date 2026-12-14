# Direct divisor marks and a vanishing triple-factor tail

13 December 2026, fourth pass. No twin-prime proof. The result here replaces nonlargest-prime marks by ordinary divisor indicators at a slightly higher roughness cutoff, and proves an unconditional bound on the remaining triple-factor contamination.

## 1. A direct quadratic

Let I=(X/3,2X/3], z=X^theta, where 3/10<=theta<1/3, and retain squarefree pairs n,n-2 with all prime factors >z. Write R for their indicator. For either argument m let
```
A(m)=sum_{z<p<sqrt(m), p prime} 1_{p|m}.
```
Each retained integer is prime, semiprime, or a product of three distinct primes. In the three-factor case every prime factor is <sqrt(m): the product of the other two exceeds X^(2theta)>sqrt(m). Hence A(m) is respectively 0, 1, or 3.

The pointwise polynomial
```
P(a,b)=(1-a)(1-b)-(2/3)(binom(a,2)+binom(b,2))
```
has the following table on a,b=0,1,3:
```
 1  0 -4
 0  0 -2
-4 -2  0
```
Thus T(X), the twin count in I, is at least sum R(n)P(A(n),A(n-2)). Importantly, no largest-prime condition remains in the divisor marks. This is different from the nonlargest marking in QUARTER_CUTOFF.md.

In the independent reference model the single-side constants are 1,u,v, where
```
u=log((1-theta)/theta),
v=(1/6) integral_{t1,t2,t3>=theta; t1+t2+t3=1} dt1 dt2/(t1 t2 t3).
```
The predicted score in units A_X=S|I|/log^2 X is 1-(8+4u)v. At theta=3/10, u=log(7/3)<1 and v<=5/216. Indeed the simplex area is (1-3theta)^2/2 and the minimum product is theta^2(1-2theta), by concavity of log and checking vertices. The bound u<1 follows from exp(1)>7/3. Thus the reference score exceeds 13/18. Numerical quadrature gives v=0.02266615247094, score=0.74185085026513. This is a prediction, not an arithmetic estimate.

## 2. Fixed divisor ranges

Let 0<epsilon<1/10, B=X^(1/2-epsilon), and define A_B(m)=sum_{z<p<=B}1_{p|m}, without moving endpoints. For sufficiently large X (at fixed epsilon), B<sqrt(m) on both intervals. On retained triple-factor integers every prime is <=X^(1-2theta)<=X^(2/5)<B; on semiprimes at most one factor is <=B. Thus A_B differs from A only on balanced semiprimes whose smaller prime exceeds B. The proof of the balanced-strip bound in QUARTER_CUTOFF.md applies verbatim with the larger roughness cutoff, giving O((epsilon+o_epsilon(1))X/log^2 X) affected pairs. Since the polynomial is bounded on these values,
```
T(X)>=sum_{n in I}R(n) P(A_B(n),A_B(n-2))
      - O((epsilon+o_epsilon(1))X/log^2 X).
```
The truncation is not itself a pointwise minorant; the subtracted error is essential. All marked moduli are now at most B^2=X^(1-2epsilon), and all marks are ordinary divisibility indicators. In the pure second moments the modulus is in fact <=X^(1-theta), because two marked prime factors can occur only on the triple-factor side and the remaining factor exceeds z.

## 3. Unconditional triple-factor bound

Write eta=1/3-theta, 0<eta<=1/30. Then the number of retained pairs on which either side has three prime factors is
```
O((eta^2+o_eta(1)) X/log^2 X),                       (3)
```
with absolute implied constant.

Proof: write the triple side as p q r with three primes, each >X^theta and <=X^(1-2theta). Fix p,q in this range with pq<=X^(1-theta); there is no contribution otherwise. Count r in the interval from the triple side's required size. This interval has length O(X/(pq)). Both r and pqr+h, h=2 or -2, are rough. Sift the two linear forms in r through y=X^(1/100), using a dimension-two upper sieve at level D=X^(1/10). Since p,q>y, there are two distinct forbidden residues at odd sifting primes, one at 2. For squarefree d from the sifting primes the remainder is O(2^omega(d)), uniformly in p,q and endpoints. The standard upper sieve and Mertens give O(X/(pq log^2 X)+D log^C X). The latter error is absorbed since X/(pq)>=X^theta>=X^(.3). The constant is absolute for the given theta range, since the auxiliary sieve parameters are fixed. Summing this bound over p,q costs the square of
```
sum_{X^theta<p<=X^(1-2theta)} 1/p
 = log((1-2theta)/theta)+o_eta(1)=O(eta)+o_eta(1).
```
Include both possible triple sides. This proves (3); overcounting ordered factorizations causes no problem in an upper bound.

In particular the simpler signed correlation
```
K(X;eta,epsilon)=sum_{n in I} R(n)(1-A_B(n))(1-A_B(n-2))
```
satisfies
```
|T(X)-K(X;eta,epsilon)|
 << (eta^2+epsilon+o_{eta,epsilon}(1))X/log^2 X.      (4)
```
Outside the balanced and triple-factor exceptions each factor 1-A_B is exactly the prime indicator. On the exceptions all weights are absolutely bounded. This proves (4) without any unproved correlation estimate. Limits must be taken with eta,epsilon fixed first; there is no uniform assertion for moving exponents.

A sufficient analytic target is a positive limsup of K/(X/log^2 X) bounded away from zero along a sequence of arbitrarily small fixed eta,epsilon. But (4) also shows this target is essentially equivalent to a quantitative twin-prime lower bound, so the simplification alone does not solve the hard problem.

## 4. Signed CRT expansion and obstruction

Expand K into four signed terms:
```
K = sum_n R(n)
    -sum_p sum_{n: p|n} R(n)
    -sum_q sum_{n: q|n-2} R(n)
    +sum_{p,q} sum_{n: p|n, q|n-2} R(n),
```
where each prime mark lies in (z,B]. In the last term p=q is impossible for odd p. The congruences are an exact CRT class modulo pq; there is no largest-factor test, no third-order marking, and no bounded-length progression. Squarefree restrictions may be removed with o(X/log^2 X) error by counting prime squares >z; bounded weights remain bounded on rough integers, including repeated factors.

Nevertheless the R weight still sifts both sides to X^theta. Even at level X the usual dimension-two beta sieve has parameter 1/theta<=10/3<4.2665 and has no positive universal lower main term (Ford, Sieve Methods, section on sifting limits, https://ford126.web.illinois.edu/sieve2023.pdf). On pq near B^2 the progression length is only X^(2epsilon). The cancellation between the four signed sums would have to be proved by a new estimate; applying the fundamental lemma separately does not work.

Parity stress test: for the full untruncated reference model at fixed theta, replace cell weights by (1-(-1)^(r+s))b_r b_s, r,s being the respective total factor counts. The P score becomes -8uv (only prime-factor counts 2 and 3 contribute); the simpler product (1-A)(1-B) has score exactly zero. This algebraically explains why standard parity-blind inputs cannot suffice for (4). It is not an integer counterexample.

## 5. Verified finite computations

Independent local Python execution rechecked the earlier cubic and quarter-cutoff scores and computed the new untruncated score at theta=3/10:
```
X           twins   cubic   quarter quadratic   direct quadratic
100000        356     352       285                  356
300000        936     923       745.5                920
1000000      2534    2490      1857                 2456
3000000      6702    6522      4593.5               6350
```
No extrapolation is justified. See check_direct.py.

## 6. Handoff decision

This direction has now removed the largest-factor conditions, the third moments, near-X moduli and (to arbitrarily small limiting cost) all triple-factor pairs. What remains is a roughness-sensitive correlation. No further finite-degree reformulation is likely to be decisive without new distribution information.

Next useful approach: audit the analytic square-root correlations in Primes_A/REFLECTION.md independently, or examine whether existing bilinear estimates can control a roughness-sensitive signed CRT remainder rather than the four terms separately. Matomaki and Zuniga-Alterman, Weighted sieves with switching (2025), https://doi.org/10.1017/S0305004125000258, is a relevant established comparison but does not prove a twin-prime lower bound. If no genuinely new analytic mechanism is identified, report that the current avenue has stalled rather than repeatedly redescribing parity as a solution.

Goldbach analogue: the same pointwise weight works on (n,N-n) in a central interval and the triple bound needs local factors depending on N; do not assume the absolute uniform constant without treating primes dividing N. No Beal result is asserted.
