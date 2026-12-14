# Independent audit of the reflected-divisor correlations and a stronger sieve level

13 December 2026, fifth pass. This note audits Primes_A/REFLECTION.md, Section 2, against the original theorem statements. Neither A nor B is changed. No twin-prime proof. The new estimate is a proposed analytic strengthening, with the proof given below; independent expert review remains appropriate.

## 1. Sources and status

Checked directly:
* James Maynard, Primes in arithmetic progressions to large moduli I: Fixed residue classes, Corollary 1.2, p.3 of arXiv:2006.06572v2, https://arxiv.org/pdf/2006.06572.
* Sandro Bettin and Vorrapan Chandee, Trilinear forms with Kloosterman fractions, Theorem 1, p.2, arXiv:1502.00769v1, https://arxiv.org/pdf/1502.00769 (published DOI 10.1016/j.aim.2018.01.026).
* Kevin Ford, Sieve Methods lecture notes, Theorem 3.6, p.38, https://ford126.web.illinois.edu/sieve2023.pdf.

The precise exponent inequalities in A's application of Maynard and Bettin--Chandee check out. Below is an independent reconstruction of the two-divisor remainder that increases the allowable sieve exponent from the particular value 1/1000 used in A to any fixed kappa<1/58. This does not change the basic parity obstruction. A's Section 4 mean-square calculation and all priority questions are outside this pass.

## 2. General two-divisor remainder

Write L=log X, z=X^theta with fixed theta>0, and let D=X^kappa, 0<kappa<1/58. Let a_d,b_r be arbitrary real or complex coefficients bounded in absolute value by 1, supported on squarefree z-rough d,r<=sqrt X. Fix a nonzero even integer j (we need j=2). If h<=D is squarefree with prime factors <=z, define

    E_h = sum_{d,r; (d,r)=1}
          a_d b_r [ sum_{n: d|n, r|n-j, h|n(n-j)} w(n/X)
                    - X integral(w) nu_j(h)/(drh) ].

Here nu_j(p)=1 when p divides j and 2 otherwise, extended multiplicatively to squarefree h. In defining the main term require also (dr,j)=1, automatic for large X since all their primes exceed z. The weight w is a smooth approximation from above or below to the indicator of (1/3,2/3], with fixed compact support and derivatives O_l(L^(100l)). Then there exists c=c(kappa)>0 such that

    sum_{h<=D, h squarefree, P+(h)<=z} |E_h| << X^(1-c).

The implicit constant may depend on the fixed shift and smoothing bounds. The claim does not assert this for arbitrary coefficients depending jointly on d,r, or on the summation variable n.

### CRT and Poisson

Since (h,dr)=1, distribute each prime in h to exactly one of e,g with eg=h. At primes dividing j, assign the unique residue to e only. Other primes have two distinct choices. This gives nu_j(h) disjoint congruence classes in total. In each split u=de,v=rg are coprime. Poisson summation in n gives the zero frequency X integral(w)/(uv), plus terms

    X/(uv) * hat w(l X/(uv)) * exp(2 pi i * (-l j) inverse(u mod v)/v)

for nonzero integral frequencies l (the sign depends only on Fourier convention and is immaterial).

Partition u,v into dyadic blocks of scales U,V. Write Q=UV. The coefficient sequences are supported on multiples of e and g respectively, so their l2 norms are O(sqrt(U/e)), O(sqrt(V/g)), not just O(sqrt U), O(sqrt V). Empty blocks may be dropped. Uniformly Q << X^(1+kappa), max(U,V)<<X^(1/2+kappa).

Take a small fixed tau>0. Rapid decay of hat w (with log-power losses) allows one to discard Q<X^(1-tau) and frequencies |l|> (Q/X) X^tau at an arbitrarily large power saving after summing all splits and coefficients. This follows by repeated integration by parts with fixed order chosen depending on tau and the required saving; the total number of moduli and coefficient pairs is polynomial in X. Partition the remaining frequencies into positive and negative dyadic blocks of size H, with H>=1 and H<< (Q/X) X^tau.

On the normalized compact dyadic box in (u/U,v/V,l/H), the smooth factor (Q/(uv)) hat w(l X/(uv)) has every fixed derivative O(L^C), uniformly in HX/Q. Indeed t^m hat w^(m)(t) has a log-power bound by integration by parts applied to s^m w(s), and t is comparable to HX/Q throughout the box. Multiply by smooth cutoffs equal to 1 on the dyadic ranges. Fourier inversion in the three normalized variables separates the factor into products of three single-variable coefficients with total absolute Fourier mass O(L^C). No cancellation is assumed from these coefficients; multiplication by their phases preserves l2 norms. Thus one can apply Bettin--Chandee to each separated term.

### Trilinear bound including frequency

Bettin--Chandee Theorem 1, with A=H and multiplier j fixed, bounds the separated trilinear sum by a constant times

    sqrt(UV H/h) * (1+|j|H/(UV))^(1/2)
       * [(HUV)^(7/20+xi)(U+V)^(1/4)
          +(HUV)^(3/8+xi)(H(U+V))^(1/8)]

for arbitrary fixed xi>0. The multiplier factor is bounded, and the coprimality condition is exactly the CRT condition. The frequency sequence has l2 norm O(sqrt H). Multiplying by X/Q and absorbing log powers, small xi and tau losses into X^o_small(1), the block bound is

    X/sqrt(h) * [
       Q^(-3/20) H^(17/20) (U+V)^(1/4)
       + Q^(-1/8) H (U+V)^(1/8)
    ].

Insert H<< Q X^(-1+tau). The first term is at most

    X^(39/40 + (19/20) kappa + (17/20) tau + O(xi)) /sqrt(h),

and the second at most

    X^(15/16 + kappa + tau + O(xi)) /sqrt(h).

Unlike the earlier argument, there is no additional factor H for summing individual frequencies: the full frequency block was included in the trilinear estimate. The number of dyadic blocks is logarithmic.

The number of splits for h is at most 2^omega(h), and

    sum_{h<=D} 2^omega(h)/sqrt(h) << sqrt(D) log(2D)

by 2^omega(h)<=tau(h) and the elementary divisor summatory bound (partial summation). Consequently the final exponents before arbitrarily small losses are

    39/40 + (29/20) kappa,      15/16 + (3/2) kappa.

Both are strictly less than 1 when kappa<1/58. Choose tau and xi small in terms of this positive margin, absorb log powers, and obtain the asserted power saving. Endpoints or rounding of D and z are harmless.

The prior exponent 1/1000 is therefore safe. For example kappa=1/60 works and gives first exponent 1199/1200, second 77/80; these are the pre-loss exponents. The larger sieve level improves the exponential error from the fundamental lemma, not the parity sensitivity.

## 3. Recovering A's [F,F] main term

Apply the remainder estimate separately to the four sign classes of mu(d),mu(r), with weights f(t)=1-2t for t=log d/L and log r/L, nonnegative on [0,1/2]. This nonnegativity is what allows smoothing the sharp interval by majorants/minorants and applying the upper and lower sieve before subtracting sign classes. In each class the sieve density is nu_2(p)/p, independent of d,r. Ford's Theorem 3.6 applies at fixed dimension two for theta<kappa/2 and sufficiently small theta, with relative error O(exp(-c kappa/theta)); its sieve coefficients have absolute value <=1. The aggregate remainder just proved stays o(X) after multiplying by L^2.

The sum of absolute harmonic weights on each side is O(1/theta) as X->infinity, with absolute constant (expand the prime products using the exponential series). The coprimality restriction in the main term may be removed: if a common prime p>z divides d,r, its contribution to the absolute harmonic sum is O(theta^(-2) sum_{p>z}p^(-2)), vanishing for fixed theta. The signed harmonic sum, by the Dickman calculation in A/TWIN_LONG.md, tends to 2 integral_0^(1/2) rho(t/theta) dt = 2 exp(gamma) theta + O_N(theta^N), with rho the Dickman function and integral rho=exp(gamma). The prime harmonic sum formula gives the underlying weak convergence; the endpoints have no atom except t=0, included in the sum. Mertens gives L^2 V_2(z) -> S exp(-2 gamma)/theta^2.

Thus for F(n)=R_z(n) sum_{d|n}mu(d)(log n-2 log d)_+, the fixed-cutoff approximation and the sign-class argument yield

    [F,F] = 4 S |I| + O_N(X theta^N)
              + O(X theta^(-4) exp(-c kappa/theta)) + o_theta(X),

for every fixed N and sufficiently small fixed theta, after reindexing N to absorb the powers of theta in the main term. The replacement of log n by L costs O_theta(1) pointwise; the number of rough pairs is O_theta(X/L^2) by a dimension-two upper sieve, so the correlation replacement costs O_theta(X/L)=o_theta(X). The same holds for n-j. This estimate does not require the twin-prime conjecture.

## 4. Mixed brackets: checking Maynard's conditions

In A, theta=delta^(5/4). For d<=X^(1/2-delta) and e<=X^(delta/2), de<=X^(1/2-delta/2), so Bombieri--Vinogradov applies. For the nonexceptional d above this threshold, its product of primes <=X^(1/40) exceeds X^(6 delta), and multiplying these primes successively produces a divisor with log_X in (6 delta, 6 delta+1/40]. The divisor also divides de.

Maynard Corollary 1.2 requires q<=x^(1/2+Delta), a divisor with exponent strictly between 2Delta+eta and min(1/10-7Delta/5-eta, 1/2-19Delta-eta), with 0<Delta<1/42 and 0<eta<(1-42Delta)/4. Use Delta=2delta, eta=delta. Then the lower exponent is 5delta and upper exponent min(1/10-19delta/5,1/2-39delta), matching A. All inequalities have strict margins for sufficiently small delta. The modulus bound de<=X^(1/2+delta/2) has slack relative to x^(1/2+2delta) even at endpoints x comparable to X. Both residues +/-2 are fixed and coprime to the odd moduli. The factorization de is unique since d has only primes >z and e only odd primes <=z. Thus the absolute remainder sum is covered by Maynard's theorem, not a stronger weighted distribution claim. Applying it at both endpoints and multiplying by L is permitted since its log saving is arbitrary.

The exceptional d reciprocal mass O(delta^2/theta)+o_delta(1) from the harmonic calculation follows by splitting the small-prime product (exponent <=6delta) and the remaining rough product (exponent near 1/2): the unsigned harmonic mass for the first is O(delta/theta), and the second has bounded limiting density on the relevant compact interval, hence O(delta). The proof of the weighted exceptional count in A is sound at the level of the cited standard upper sieve: extend the sieve on dk +/-2 alone through X^(1/100), since this form is prime of size comparable to X, and retain the sieve on k through z. The omitted single roots at primes dividing d in the extra range change the product by 1+o_delta(1). The available interval is comparable to X/d>=sqrt X, the level X^(1/5) is admissible, and the dimension-two sieve bound is O(X/(d theta L^2)), uniformly in sufficiently small delta (plus a negligible remainder). With weight L^2 f(t_d)<=2delta L^2, the total is O(X delta^3/theta^2)+o_delta(X) = O(X sqrt(delta))+o_delta(X). The same absolute main-term bound suffices to restore exceptional d. The fundamental lemma at level X^(delta/2) contributes O(X theta^(-2) exp(-c delta/theta)), negligible as delta->0. The signed harmonic sum and Mertens therefore give the mixed main terms 2 S |I| with A's stated error.

This checks the main cited analytic hypotheses and reconstructs the exponent accounting. It is not a refereed certification of the entire repository. A's argument appears substantially better supported than a purely heuristic reduction.

## 5. What has and has not been achieved

Together with the exact reflection identity in A and B, the estimates support the reduction to the even-composite correlation at the stated scale. They do not prove its positivity. In particular the larger kappa still requires theta much smaller than kappa for a useful fundamental-lemma error; it does not reach the theta near 1/3 in DIRECT_DIVISORS.md. The four signed divisor sums there retain the roughness-sensitive parity barrier. There is no valid inference from the new Kloosterman saving to an asymptotic for that correlation.

Next step: compare the reflected correlation theorem against published asymptotic-sieve / truncated von Mangoldt correlation results for novelty, and investigate a genuinely parity-sensitive input such as two-point correlations of multiplicative functions with a uniformity result at polynomial roughness. Do not assume ordinary fixed-form Chowla estimates imply the needed moving-weight estimate. If the latter route cannot be strengthened beyond the existing literature, report it as stalled. No full proof or novelty claim.
