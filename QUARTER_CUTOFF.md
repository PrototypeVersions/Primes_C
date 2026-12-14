# Quarter-cutoff quadratic reduction and removal of the balanced modulus strip

13 December 2026, third pass. No proof of twin primes. Two exact algebraic results and one unconditional standard-sieve bound; the remaining correlation estimate is open.

## 1. Reduce to quadratic moments by increasing the cutoff

Use I=(X/3,2X/3], z=X^(1/4), and restrict to pairs n,n-2 in this range that are squarefree and have no prime factor <=z. (The second argument can be just outside I.) Four prime factors would give a product >X, so the excess factor counts i=Omega(n)-1 and j=Omega(n-2)-1 lie in {0,1,2}. Let M_ab count the weighted pairs with weight binom(i,a)binom(j,b), with M_00 counting the pairs. These are the same nonlargest-prime marked moments as in MOMENT_OPTIMIZATION.md, now at a different cutoff.

The polynomial
```
P(i,j)=1-i-j+ij-(binom(i,2)+binom(j,2))/2
```
takes the values
```
 1    0   -3/2
 0    0   -1/2
-3/2 -1/2  0
```
and is a pointwise minorant for the prime-prime indicator. Thus
```
T(X) >= M00-M10-M01+M11-(M20+M02)/2.          (1)
```
No third-order moments occur. The shift is literal, not averaged. For sufficiently large X all twins in I are included.

Let A_X=S |I|/log^2 X, S=2 prod_{p>2}(1-1/(p-1)^2). In the independent reference model let b=(1,u,v) where u=log 3 and
```
v=(1/6) integral_{t1,t2,t3>=1/4, t1+t2+t3=1} dt1 dt2/(t1 t2 t3).
```
As in CUBIC_MOMENTS.md this defines only target constants, not joint asymptotics. The reference value of (1) in units A_X is
```
s = 1-(3+u)v.
```
Since the integration triangle has area 1/32 and t1 t2 t3>=1/32 by log-concavity and checking the vertices, v<=1/6. Also 1<u<11/10, as follows for example from the log series at y=1/2. Therefore s>19/60. Independent numerical quadrature gives v=0.14722067695924126, s=0.3965995242688156. Uniform one-sided errors of 1/20 in the six normalized moments would cost 5/20 and still leave a positive bound. This is only a sufficient condition; none of these error estimates is established.

## 2. Exact optimality at the new cutoff

This quadratic is optimal among all real bivariate minorants of total degree at most 2, including asymmetric ones, for the independent reference functional. Define a symmetric nonnegative table H with entries
```
H00 = 1-(u+3)v
H01=H10 = u+uv+4v
H11 = u^2-4v
H22 = v(1+u+v)
```
and all other entries zero. Nonnegativity follows from 1<u<11/10 and 0<v<=1/6. Direct expansion shows H and b_i b_j have the same moments against binom(i,a)binom(j,b) for a+b<=2. Symmetry reduces the check to (a,b)=(0,0),(1,0),(2,0),(1,1); these span the symmetric degree-two space, and antisymmetric moments vanish. Every minorant has expectation at most H00, which P attains since its values vanish at all non-origin support points of H. This does not establish any joint asymptotic on the integers.

The Primes_B opposite-parity reference table gives the score -2uv<=0: the only nonzero contributions with i+j odd come from (1,2),(2,1). Thus the moment target requires new parity-sensitive arithmetic.

## 3. Unconditional removal of the balanced strip

Fix 0<epsilon<1/16 and put B=X^(1/2-epsilon). For each squarefree rough n, define i_B to be the number of its nonlargest prime factors <=B, likewise j_B for n-2. Then 0<=i_B<=i<=2. The truncated M_ab^B are defined by replacing i,j by i_B,j_B, without changing which pairs are counted.

**Claim.** For every a+b<=2,
```
|M_ab-M_ab^B| << (epsilon+o_epsilon(1)) X/log^2 X,             (2)
```
with absolute implied constant. In particular the score (1) differs from its truncated version by this amount. This allows every modulus in the marked expansion to be bounded away from X by a fixed power at arbitrarily small limiting cost (first X to infinity, then epsilon to zero).

**Proof.** A nonlargest marked prime p>B in either side satisfies p<=sqrt X. Write that side as p k. It is enough to count such pairs regardless of multiplicity, because every moment weight is bounded by an absolute constant. Both k and pk+h are z-rough, where h=+2 or -2; k lies in an interval of length O(X/p). Sift the two linear forms k and pk+h through y=X^(1/100). Since p>B>y, there are two distinct forbidden residues for each odd prime <=y and one at 2. For a squarefree modulus d composed of sifting primes, CRT counts the forbidden roots with error O(2^omega(d)), uniformly in p and the interval. The standard dimension-two upper-bound sieve (e.g. Selberg upper sieve or beta-sieve upper bound) at level D=X^(1/4) bounds the count by
```
O((X/p) prod_{ell<=y}(1-nu(ell)/ell)) + O(D log^C X)
 = O(X/(p log^2 X)).
```
Indeed log D/log y=25 is fixed, the local product is O(1/log^2 X) by Mertens, and the divisor-weighted error sum is O(D log^C X), uniformly for these forms; X/p>=sqrt X. Alternatively use the standard upper bound directly for these two linear forms. Sum over B<p<=sqrt X using the prime harmonic sum formula:
```
sum 1/p = log((1/2)/(1/2-epsilon))+o_epsilon(1)
        = O(epsilon)+o_epsilon(1).
```
Handle both signs, and multiply by the bounded moment weights. QED. This bound uses only an upper sieve, no distribution of primes in growing moduli.

**Consequence.** In the expansion of M_ab^B, mark a nonlargest prime subset on n and b on n-2, with products A,C respectively. For M_10 or M_01 the modulus is <=B; for M_20 or M_02 it is <=X^(2/3) because the omitted largest factor is at least the geometric mean of the two marked factors; for M_11 it is <=B^2=X^(1-2epsilon). All these are genuinely below X by fixed powers. This is a strict improvement over the earlier mixed cubic modulus ceiling X^(7/6).

Important caveat: truncating the polynomial itself need not be a pointwise minorant of the twin indicator. Inequality (1) applies to untruncated moments; use (2) to subtract a controlled error when replacing the score by its truncated version.

## 4. What switching would actually have to prove

For M11^B choose nonlargest primes p,q<=B on the two sides. Then n=p k, n-2=q l, and pk-ql=2. Since (p,q)=1, solutions run along an integer parameter t of ambient length |I|/(pq) >= c X^(2epsilon). But the weights require k,l to be rough, squarefree, coprime to their marked primes, and each to have a prime factor larger than the corresponding mark. (These last conditions ensure the marked primes really are nonlargest.) For M20^B the side with two nonlargest marks has the form p q r with p<q<r primes, p,q<=B; the other side remains rough.

This explicitly removes the bounded-length obstruction but does not estimate the remaining sums. In particular:
* At theta=1/4, even sieving the original dimension-two sequence with level just below X has parameter <4. The usual DHR dimension-two lower sieve has limit about 4.26645, so it gives no positive main term here. Merely gaining a power of X in the progression length does not solve this.
* On a progression of modulus pq close to X^(1-2epsilon) the available length is only about X^(2epsilon), much smaller than z. Standard sifting of the cofactor variables cannot produce the required joint asymptotic.
* Chen-type switching is well suited to upper bounds on products of several primes, but the mixed moment M11 enters with a positive sign. A useful lower estimate for it must keep the exact roughness and largest-factor conditions. Chen's theorem alone provides neither that estimate nor a lower bound for (1).

For background see the [Ford sieve notes](https://ford126.web.illinois.edu/sieve2023.pdf) (dimension-two limit), [Tao's Chen theorem exposition](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/), and Matomäki–Zuniga-Alterman, [Weighted sieves with switching (2025)](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C). No unpublished distribution theorem is assumed.

A concrete next task is to examine a direct estimate of the *signed* combination (1) after truncation, preserving cancellation before summing absolute errors. If this does not produce a parity-sensitive input, change arithmetic methods rather than continue tweaking polynomial coefficients. The analogous central Goldbach pair would require uniformity in the even integer and handling noncoprime marks, so the twin proof does not transfer automatically.

## 5. Computation

The following exact finite results were calculated with a local Python sieve (see check_quarter.py):
```
X          twins    quadratic score
100000       356      285
300000       936      745.5
1000000     2534     1857
3000000     6702     4593.5
```
These are illustrations, not asymptotic evidence strong enough for a proof. In particular the predicted score is only about 0.397 A_X; finite ratios are larger and cannot be extrapolated.

## Status

No full proof. The algebraic objective is now quadratic at the higher cutoff, and a standard upper sieve rigorously removes its near-X modulus region. The parity-sensitive joint estimates at polynomial roughness remain the obstacle. No novelty claim is made.
