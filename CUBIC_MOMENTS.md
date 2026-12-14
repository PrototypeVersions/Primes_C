# A cubic minorant for rough twin pairs

13 December 2026. **Exact elementary statements and a conditional analytic target. No proof of the twin prime conjecture and no claim of priority.**

## 1. Setup and exact minorant

Fix theta=2/9, X large, I=(X/3,2X/3] intersected with the integers, and z=X^theta. Keep only m in I such that both m and m-2 exceed 1 and have no prime factor <=z. Let R be the indicator of this event. Write Omega(n) for the number of prime factors with multiplicity.

For each retained pair let k=Omega(m)+Omega(m-2)-2. Each side has between 1 and 4 factors, since five factors >z would have product >X^(10/9)>X. Thus 0<=k<=6. A twin pair is exactly k=0.

The polynomial
```
Q(k)=1-k+binom(k,2)-binom(k,3)
    =-(k-1)(k-2)(k-3)/6
```
has values (1,0,0,0,-1,-4,-10) on k=0,...,6. In particular Q(k)<=1_{k=0}. Hence, denoting the number of retained pairs of total excess factor count k by C_k,
```
L(X)=sum_m R(m) Q(k(m)) = C_0-C_4-4C_5-10C_6 <= C_0.
```
For sufficiently large X every twin pair in I passes the roughness cutoff. If L(X)>0 for an unbounded sequence of X, twin primes are infinite. If L(X)>=c X/log^2 X on an unbounded sequence, this gives a quantitative lower bound along that sequence. The polynomial has uniformly bounded coefficients and its negative part is supported solely on pairs with at least six prime factors in total.

### Four marked-divisor moments

Discard nonsquarefree m or m-2 in the following moments. The number discarded is O(X/z): sum X/p^2 over z<p<=sqrt X, plus O(sqrt X) endpoint errors. This is o(X/log^2 X), and each score/moment is O(1). On the retained squarefree odd pairs, gcd(m,m-2)=1. Therefore N=Omega(m)+Omega(m-2)=omega(m(m-2)). Define
```
D_j(X) = sum_{m in I} R(m) 1_{m,m-2 squarefree}
         sum_{d | m(m-2), omega(d)=j, d squarefree} 1
       = sum_{m in I} R(m) 1_{m,m-2 squarefree} binom(N,j)
```
for j=0,1,2,3. The exact polynomial identity
```
Q(N-2) = 10 - 6N + 3 binom(N,2) - binom(N,3)
```
gives
```
C_0 >= 10D_0 - 6D_1 + 3D_2 - D_3.
```
(The inequality holds exactly without needing to restore discarded pairs, since primes are squarefree.) This is the single target combination. A lower bound needs only a lower estimate for D_0,D_2 and upper estimates for D_1,D_3, or a direct estimate of their signed combination. Each marked divisor is an actual product of at most three distinct prime factors of the exact shifted product.

## 2. Reference prediction and a rational certificate

This section is conditional on a specified joint factor-count model, not a theorem about pairs. Let S=2 prod_{p>2}(1-1/(p-1)^2) and A_X=S |I|/log^2 X. Define b_1=1 and for j=2,3,4 set
```
b_j = (1/j!) integral_{t_1,...,t_{j-1}>=theta,
                        t_j=1-sum_{i<j} t_i>=theta}
                   dt_1 ... dt_{j-1}/(t_1 ... t_j).
```
These are the familiar single-integer rough factor-count constants (prime number theorem and partial summation over prime factors, dividing ordered tuples by j!; repeated primes contribute negligibly). The joint independence prediction with local factors is that pairs with side counts i,j have count asymptotic to A_X b_i b_j. It is not justified by the one-variable calculation. In particular its (1,1) cell is the Hardy–Littlewood conjecture, so we do NOT assume the joint model as a proof.

Instead use this model to define candidate numerical targets for ONLY the four marked moments:
```
d_l^* = sum_{i,j=1}^4 b_i b_j binom(i+j,l), l=0,1,2,3.
```
The cubic score predicted by these targets is
```
s* = 10 d_0^* - 6 d_1^* + 3 d_2^* - d_3^*
   = 1 - b_3^2 - 2 b_2 b_4 - 8 b_3 b_4 - 10 b_4^2.
```
Indeed the coefficient for k=4 is b_3^2+2b_2b_4, for k=5 it is 2b_3b_4, and for k=6 it is b_4^2.

The elementary simplex-volume bound
```
b_j <= (1-j theta)^(j-1) / (j! (j-1)! theta^j)
```
gives b_3<=27/32 and b_4<=1/256 at theta=2/9. Also b_2=log(7/2)<13/10 (e.g. the first five terms of the exponential series at 13/10 exceed 7/2). Consequently
```
s* >= 1-(27/32)^2-2(13/10)/256
        -8(27/32)/256-10/256^2 > 1/4.
```
This rational certificate requires no quadrature. Numerical integration (SciPy quadrature, not a certified error bound) gives b_2=1.2527629685, b_3=0.2714662887, b_4=0.0024737270 and s*=0.9146746060.

### Sufficient analytic condition

It would suffice to prove, on an unbounded common sequence of X, the four one-sided estimates
```
D_0/A_X >= d_0^* - 1/100,
D_1/A_X <= d_1^* + 1/100,
D_2/A_X >= d_2^* - 1/100,
D_3/A_X <= d_3^* + 1/100.
```
Then the cubic lower bound is > (1/4-20/100) A_X = A_X/20. More flexibly, a direct lower bound for the score, or unequal tolerances with 10e_0+6e_1+3e_2+e_3<s*, suffices. Nothing here proves those inequalities. This is not an assumption of the full joint factor-count model. It is a weaker finite moment target that needs independent arithmetic estimates.

## 3. Parity stress test

Adapt Primes_B's parity-deletion model to the reference factor table by replacing each cell b_i b_j with (1-(-1)^(i+j)) b_i b_j. This retains only opposite-parity side counts. It annihilates the prime-prime cell and gives the following cubic score. The k=5 coefficient is: model C_5/A_X = 4 b_3 b_4; Q(5)=-4. Thus the score is exactly -16 b_3 b_4 <=0. All other nonzero Q values occur at even k and are deleted. The four proposed one-sided moment estimates therefore cannot all hold in that model. This is a required test of a genuine parity-sensitive input, not evidence that the input is true on the integers.

## 4. Arithmetic route, and where it currently fails

Expand each marked divisor into d=a b, a|m and b|m-2, with at most three marked primes between them. Because both arguments are odd and coprime, the congruence system has a single residue class mod ab. The count is exactly the number in that progression passing the moving roughness condition.

* For ab well below X, investigate a dimension-two sieve in the progression; at theta=2/9 the sieve parameter is finite, not large. The fundamental lemma does not provide an arbitrarily accurate main term here. Explicit one-sided sieve constants must actually fit the tolerance.
* If a large marked prime consumes most of a side, switch to its small cofactor. For the 2+1 or 3+0 marked-prime split, partition the factor exponents into compact boxes and identify regions admitting long progressions, bilinear estimates or a known almost-prime theorem. Do not replace exact shift by nearby shifts.
* For ab near or above X, the O(1) CRT remainder is not summable trivially. Any proposed cancellation must be proved with the actual roughness and prime-factor weights. These regions are not shown negligible.
* The signed combination may cancel main terms or boundary errors that cannot be estimated separately. Investigate before taking absolute values. A proof of enough one-sided precision would break parity and would be a major new analytic result.

Comparison with A/B: unlike the reflected weight W, the cubic weight is bounded independent of X and theta is fixed at 2/9; no theta->0 limit is needed. The price is a much stronger moving roughness cutoff and hard marked-prime correlations. It does not follow from A's three reflected brackets. No assertion is made that the cubic program is easier than established sieve approaches.

The reported September 24, 2026 [ordinary two-point Chowla preprint](https://mathcommunity.github.io/oai-math-revised/papers/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/) states a logarithmic saving for fixed affine forms. Even accepting that statement, the constants need not be uniform in polynomially growing moduli and a generic O(X/log^c X) error need not be o(X/log^2 X). No new result from that preprint is assumed here. A separate calibration is [Sawin–Shusterman, Annals 2022](https://annals.math.princeton.edu/2022/196-2/p01), where stronger Möbius distribution results enable the function-field twin-prime theorem. No transfer to integers is known from that argument.

## 5. Next concrete milestone

Derive explicit feasible intervals for D_0,...,D_3 from published sieve bounds at theta=2/9 and report the resulting lower score. If the score is nonpositive, isolate which exponent boxes and which moment create the deficit; do not tune or extrapolate finite counts into a proof. Investigate a bivariate polynomial minorant as a secondary optimization. Revisit the original A/B audit if no new arithmetic leverage appears.

For Goldbach, replace the pair by (m,N-m), restrict both to a fixed central interval, and use the same pointwise Q and marked-divisor expansion. The singular series depends on N; uniform estimates in N are required, and common factors must be handled rather than assuming coprimality. No Goldbach theorem is proved by this observation.
