# Exact optimization of bounded-degree moment minorants

13 December 2026, second research pass. **No twin-prime proof.** This note gives two exact finite-dimensional obstruction/optimization theorems and a new reduced-moment target. The arithmetic estimates needed for a positive score are open.

Use theta=2/9 and the definitions of CUBIC_MOMENTS.md. For squarefree rough pairs let i=Omega(m)-1, j=Omega(m-2)-1, so i,j in {0,1,2,3}. Write u=b_2, v=b_3, w=b_4; put b=(1,u,v,w). Define the reference functional E(P)=sum_{i,j=0}^3 b_i b_j P(i,j) (zero-based indices for b in this note). This is a model functional, not an established asymptotic for the true integer pairs.

## 1. Elementary constant bounds

The integrals in CUBIC_MOMENTS.md imply
```
6/5 < u=log(7/2) < 13/10,
1/4 <= v <= 27/80,
0 < w <= 1/256.
```
For v, the integration simplex has area (1-3 theta)^2/2=1/18. On it t1+t2+t3=1, each ti>=2/9. The product is at most 1/27 by AM-GM and at least (2/9)^2(5/9)=20/729: concavity of log(product) implies its minimum on the simplex is attained at a vertex. Divide the corresponding reciprocal integrals by 3!. The w upper bound is the earlier simplex-volume bound. For u use the exponential series, or the convergent log series with y=(7/2-1)/(7/2+1)=5/9. In particular the first two terms 2(y+y^3/3)>6/5; summing through y^7/7 and bounding the rest by 2 y^9/(9(1-y^2)) gives <13/10.

Numerical integration independently reproduced (u,v,w)=(1.252762968495,0.271466288697,0.002473726958).

## 2. All bivariate quadratic minorants fail at this cutoff

Call a real polynomial P a minorant if P(0,0)<=1 and P(i,j)<=0 at all other grid points. No polynomial of total degree <=2 has E(P)>0. This includes asymmetric polynomials.

**Proof.** Construct a nonnegative table T supported only at the following cells; entries are identical on transposed cells.
```
T01=T10 = (13+12u-4uv+6v-3v^2+8w+4w^2)/12
T11     = (u+v-w-1)(u+v+w+1)
T13=T31 = (uv+3uw+3v-w^2+7w-1)/3
T23=T32 = (v+2w-1)^2/4
```
All other entries, including T00, are zero. The bounds in Section 1 imply each displayed entry is nonnegative: in particular uv+3v-1 >= (6/5+3)/4-1=1/20, and w(7-w)>0. Direct expansion verifies that for all a,b>=0 with a+b<=2,
```
sum T_ij binom(i,a)binom(j,b)
 = sum b_i b_j binom(i,a)binom(j,b).
```
Those six polynomials form a basis for total degree <=2. Consequently E(P)=sum T_ij P(i,j)<=0. QED.

This is an exact moment obstruction, independent of the approximate parity model. It does not assert that T is realizable by integers. It shows that even perfect knowledge of all joint quadratic moments at their independent reference values cannot certify twins through a general pointwise minorant at this particular roughness.

## 3. The original cubic is globally optimal in degree three

Let Q(k)=1-k+binom(k,2)-binom(k,3). Among all real bivariate minorants of total degree <=3, Q(i+j) maximizes E. Its score is s*=1-2uw-v^2-8vw-10w^2.

**Proof.** Construct a symmetric nonnegative table H supported on i+j<=3:
```
H00 = 1-2uw-v^2-8vw-10w^2
H01 = u+4uw+2v^2+15vw+18w^2
H02 = v-v^2-3uw-8vw-9w^2
H03 = w(1+u+v+w)
H11 = (u-2v-9w)(u+2v+3w)
H12 = (v+3w)(u+2v+3w)
```
All transposed entries agree; other entries vanish. Nonnegativity follows from Section 1: e.g. H02 >= (1/4)(1-27/80)-3(13/10)/256-8(27/80)/256-9/256^2>0; u-2v-9w>0; H00>0 by the original certificate. For every a+b<=3, direct expansion verifies the same moment identity as in Section 2 with H replacing T. Hence for any admissible cubic P,
```
E(P)=sum H_ij P(i,j) <= H00.
```
Q(i+j) achieves equality because it is 1 at the origin and zero at all other cells in the support of H. QED.

Thus bivariate optimization alone does not improve the existing degree-three objective. This closes an avenue without assuming any arithmetic estimates.

## 4. A simpler cubic that drops both pure third moments

The following alternative sacrifices some predicted signal in return for dropping both pure third factorial moments:
```
P(i,j)=1-i-j+ij
       +(2/3)[binom(i,2)+binom(j,2)]
       -(2/3)[binom(i,2)j+i binom(j,2)].
```
Its values, multiplied by 3, are
```
 3   0  -1   0
 0   0   0   0
-1   0  -1  -4
 0   0  -4 -12
```
Thus it is a pointwise minorant. It requires only total mass, the first marginal moments, the mixed first-first moment, the second marginal moments, and the mixed second-first moment. No third moment on a single side occurs. Define M_ab=sum R_sf binom(i,a)binom(j,b), where R_sf indicates both rough and squarefree. Then the true twin count is at least
```
M00-M10-M01+M11
 +(2/3)(M20+M02)-(2/3)(M21+M12).
```
The reference score is
```
s_red = 1-(2/3)v-(1/3)v^2-(8/3)vw-4w^2.
```
By Section 1, s_red >= 1-(2/3)(27/80)-(1/3)(27/80)^2-(8/3)(27/80)/256-4/256^2 > 7/10. Numerically s_red=0.792642592332. Uniform one-sided errors of 1/20 in each of the eight displayed normalized moments (lower estimates for positive terms, upper for negative) cost at most (1+1+1+1+4/3+4/3)/20=1/3, so would yield a positive lower bound. **No such estimates are proved.** The moments can also be combined symmetrically without assuming equality of the two sides.

The mixed cubic terms cannot be evaluated by assuming pair independence, and removing pure cubes does not remove parity. In the parity-deleted reference table the score is -16vw/3 <=0 (only the (2,3),(3,2) cells contribute).

## 5. A concrete refinement: mark only nonlargest prime factors

On squarefree rough m, i is exactly the number of prime divisors other than its largest prime factor. Hence binom(i,a) counts marked subsets of a distinct nonlargest primes. If their product is A, the omitted largest prime is >= A^(1/a) and m>=A^(1+1/a), so A<=X^(a/(a+1)) for a>=1. The same applies to the other side.

Consequences for the reduced score:
* M10,M01: one marked product <=X^1/2.
* M20,M02: two marked factors on one side, product <=X^2/3.
* M11: two sides combined modulus <=X.
* M21,M12: three marks across both sides, combined modulus <=X^7/6.

This exact improvement over unrestricted divisor marking avoids modulus scales up to X^2, but it introduces the condition that an unmarked larger prime divides each relevant argument. The conditional count is no longer an ordinary CRT count with local roughness alone. The remaining large-modulus region is not negligible by this bound. It needs switching (for example, write m=A r, m-2=B s, with the largest prime on the respective cofactor side) or a stronger bilinear estimate. The cutoff theta=2/9 makes the rough sieve at level X have parameter only 4.5, close to the DHR dimension-two sifting limit 4.26645, so arbitrary precision from a fundamental lemma is unavailable. See Kevin Ford, Sieve Methods lecture notes, section 3.5, https://ford126.web.illinois.edu/sieve2023.pdf; and the switching discussion in Tao's Chen theorem notes https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/.

Next: split M21 and M12 by marked product AB and omitted-largest-prime sizes. Seek a direct signed upper bound for the mixed third moment relative to M11, not a full joint factor-count theorem. Before investing in a distribution estimate, test it against both explicit moment tables above and the parity-deletion table. If this fails, the next worthwhile investigation is a different arithmetic input, rather than further optimization of degree-three polynomials.

## 6. Reproducibility

The previous check_moments.py counts were rerun independently in a local Python process:
```
X          twins    squarefree cubic score
100000       356      352
300000       936      923
1000000     2534     2490
3000000     6702     6522
```
They agree with the earlier reported values. The companion verify_optimization.py checks the two moment-table identities symbolically and the rational bounds. No computation proves the desired arithmetic estimates.
