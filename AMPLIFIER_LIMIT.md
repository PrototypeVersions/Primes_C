# Amplifier audit and the prime/semiprime comparison profile

13 December 2026, seventh pass. No twin-prime proof. This pass checks the relevant amplifier in Hughes, identifies an exact support obstruction, and proves a standard-sieve comparison profile on the polynomially rough part. No novelty claim. Neither Primes_A nor Primes_B is changed.

## 1. What the amplifier actually covers

Source: S. D. Hughes, *Two-point Chowla and multiplicative functions at shifted primes*, arXiv:2612.15815v1, December 9, 2026, https://arxiv.org/html/2612.15815v1. Checked the HTML of Section 2, Lemma 14, equation (2.2), the deductions of Theorems 1–3, and Sections 8 and 10 where they specify the scales. This is an unrefereed preprint, and this is not a certification of its complete proof or formalization.

Write L=log X and fix 1/3<theta<1/2, z=X^theta. The tests in RELATIVE_PARITY.md are R_z(m)=1_{P^-(m)>z} and F_z(m)=lambda(m)R_z(m). For integers m comparable to X their support consists exactly of primes and semiprimes (including squares).

Hughes uses separated prime bands whose largest prime is at most exp(L^vartheta), vartheta<1/2. The amplifier uses a product containing one prime from each of K_0 selected bands, with K_0 fixed depending on the desired saving; the cofactor weight is arbitrary and bounded. Section 2 decomposes the test according to whether the number of occupied bands is at least K_0. It applies the strong bilinear estimate (2.2) only on that part and bounds the other part by a sieve. Section 10 permits lower starting bands, not polynomially large upper bands.

For all sufficiently large X, every band prime is <z. Therefore on the support of either of our two tests the number of occupied bands is EXACTLY ZERO. Each amplified piece f(m)F_T(m) in Lemma 14 is identically zero; the discarded-band part is the entire test. This is an exact pointwise fact, not merely a bad bound. It also holds for every linear combination of such rough tests, and for any additional bounded factors multiplying them.

Moreover even if one could extend the method to bands at polynomial scales, a prime occupies at most one band and a semiprime at most two disjoint bands. Any amplifier requiring >=3 occupied bands would still vanish on the entire target. For the signed test R_z-F_z, supported only on primes in this range, >=2 bands already suffice to annihilate it. Thus extending the available band range alone is not a solution. Introducing artificial factors by dilation changes the linear forms or forces special coefficient support, and the theorem's stated fixed-form uniformity cannot simply be applied to a varying dilation.

The unconditional elementary facts here do not say that a different determinant method with one mark is impossible. They show exactly why applying the existing strong amplified estimate to the two functions does not improve the special-function prime comparison. The general theorem still gives its coarse bound if accepted, but its proof does not supply a relative saving on this support.

## 2. An unconditional comparison on the Cramer side

We can compute precisely the part of the model with a semiprime partner whose smaller factor lies in a prescribed polynomial range. This does not use any theorem of Hughes.

Fix a nonzero even shift h, J=(X/3,2X/3], w=L^B for any fixed B>0 and
    V(w)=prod_{ell<=w}(1-1/ell),
    Lambda_w(n)=R_w(n)/V(w),
    A_X=S(h)|J|/L,
where S(h)=prod_ell(1-nu_h(ell)/ell)/(1-1/ell)^2, nu_h(ell)=1 for ell|h and 2 otherwise. Let 1/3<alpha<beta<1/2 be fixed. For N=n+h in J+h define C_{alpha,beta}(N) to indicate N=pq with p,q primes and X^alpha<p<=X^beta, p<=q. Since beta<1/2 and N is comparable to X, necessarily p<q for large X, so the representation is unique.

Then the following asymptotic holds unconditionally:
    B_X(alpha,beta)
      := sum_{n in J} Lambda_w(n) C_{alpha,beta}(n+h)
       = A_X [ integral_alpha^beta dt/(t(1-t)) + o(1) ].

Proof. Fix a prime p in the specified range. Sum over primes q in (X/3+h,2X/3+h]/p. The condition R_w(pq-h)=1 excludes one reduced residue class h/p modulo ell at each prime ell<=w not dividing h. At ell|h no class of primes q is excluded, since q>w. The density relative to primes is 1/(ell-1) for ell not dividing h and zero otherwise. All p>w and (p,h)=1 for large X.

Apply the dimension-one fundamental lemma to the prime sequence in this interval, with sieve level D=X^(1/10), and apply Bombieri–Vinogradov in its maximum-over-reduced-classes form to the absolute progression remainders at the two endpoints. For q of size Y=X/p>=X^(1-beta), D<Y^(1/4) for large X (indeed 1/10 < (1-beta)/4). The sifting parameter log D/log w tends to infinity. For each p the relative sieve error tends to zero uniformly in p, and the absolute remainder is O_{A}(Y L^{-A}) for arbitrary fixed A, by BV. The constants are independent of the residue h/p. Multiplication by V(w)^(-1)=O(log L) preserves an arbitrarily large log saving. Hence uniformly in p the model count is
    (S(h)+o(1)) |J|/[p log(X/p)].
The factor S(h) follows by dividing the finite product of (1-1/(ell-1)) at ell not dividing h by V(w), and taking w->infinity. The prime number theorem uniformly at these polynomial scales supplies the interval prime count. Summing over p and applying prime harmonic summation proves the formula. The same proof works if J is replaced by another fixed central interval. There is no claim of uniformity in h or in moving alpha,beta.

In particular B_X(alpha,beta)/A_X tends to
    log( beta(1-alpha)/(alpha(1-beta)) ).

The same method for the prime partner alone yields
    B_X^P := sum_{n in J} Lambda_w(n) 1_{n+h prime} ~ A_X
as shown in RELATIVE_PARITY.md.

## 3. Unconditional local bound on the actual semiprime profile

Let
    H_X(alpha,beta) := sum_{n in J, n prime} log(n) C_{alpha,beta}(n+h).
There is an absolute-in-alpha,beta constant depending on fixed h with
    0 <= H_X(alpha,beta)/A_X <= C_h (beta-alpha)+o_{alpha,beta,h}(1).

To prove this, fix p as above and count q for which both q and pq-h are prime. Sift the two linear forms q,pq-h through y=X^(1/100). At each odd prime ell<=y not dividing h there are two distinct forbidden classes; at primes dividing h there is one. The prime p exceeds y, so the roots are uniform in p. The standard dimension-two upper sieve at level D=X^(1/10) gives O_h(X/(p L^2)) such q, uniformly in p: for each squarefree d of sifting primes the CRT remainder is O(2^omega(d)), and the divisor-weighted sum of these remainders is O(D L^C), absorbed by X/(p L^2). The sieve parameter is 10 and Mertens gives the claimed local product. Multiplying by log n<=L and summing gives O_h((X/L) sum_{X^alpha<p<=X^beta}1/p). By the prime harmonic sum this tends, in units X/L, to O_h(log(beta/alpha))=O_h(beta-alpha) for alpha>=1/3. The identical upper bound with Lambda_w in place of the prime log follows either from Section 2 or the one-variable prime sieve with the Cramer weight. Bounds remain valid at beta=1/2 by counting ordered factors and retaining p<=q. Prime squares contribute O(sqrt X L)=o(X/L).

Consequently the normalized actual semiprime measures on t=log(p)/L have uniformly bounded limiting mass and all their weak limits on compact subintervals of (1/3,1/2] are absolutely continuous with bounded density. One can prove this by taking subsequences of finite positive measures on a compact interval, and applying the above interval bound to every slightly enlarged interval with fixed endpoints. The endpoint 1/2 has no atom, by taking beta=1/2 and alpha->1/2. Thus there is no hidden semiprime mass at the balanced boundary.

## 4. A precise missing atom, and why cutoff differences cannot detect it

For theta in (1/3,1/2) let
    U_X(theta)=sum_{n in J, n prime} log(n) R_{X^theta}(n+h)/A_X,
    t_X=sum_{n in J, n prime, n+h prime} log(n)/A_X.
A rough partner is a prime or semiprime. Up to the negligible prime squares,
    U_X(theta)=t_X+H_X(theta,1/2)/A_X.
By Section 3, uniformly for fixed theta approaching 1/2 after X->infinity,
    0 <= limsup_X [U_X(theta)-t_X] <= C_h(1/2-theta).
Similarly the Cramer analogue equals 1+log((1-theta)/theta)+o(1), by Section 2, truncating the last interval at 1/2-epsilon and then taking epsilon->0.

In particular the actual normalized rough-partner profile has subsequential limits of the form
    U(theta)=t+integral_theta^(1/2) g(s) ds,
where t>=0 and g>=0 is bounded, and the model profile has t=1 and g(s)=1/[s(1-s)]. Compactness follows from the ordinary twin upper sieve and Section 3. The atom t is the only part left when theta increases to 1/2. It is not determined by the density g.

Even a proof of every semiprime-band asymptotic
    H_X(alpha,beta)=B_X(alpha,beta)+o(A_X)
would therefore determine only the differences U_X(alpha)-U_X(beta), not the additive constant t_X. This is also true of any method that gives the full limiting derivative of U. To conclude twins, at least one independent absolute lower estimate for U_X at some cutoff is needed, strong enough to exceed the mass of semiprimes above that cutoff. For example, if for arbitrarily large X on a common sequence,
    U_X(theta0) >= log((1-theta0)/theta0)+c
and the semiprime-band asymptotics hold on that sequence for every fixed band above theta0, then t_X has liminf>=c on that sequence. No such lower estimate is proved here. A more modest sufficient condition is an absolute positive lower bound U_X(theta)>=c at arbitrarily small fixed 1/2-theta, with a c independent of theta. Section 3 would then control the semiprimes. This is not supplied by ordinary Chen's theorem at its much lower cutoff.

These deductions are also valid if the prime indicators in the definition of t_X are replaced by their prime-log weights divided by L, since the log is L+O(1) on J. They make explicit why controlling the semiprime part or improving cutoff-difference estimates alone cannot be taken as progress toward the missing prime atom.

## 5. One-mark comparison and next decision

On the interval X^alpha<p<=X^beta, let p be the smaller prime factor and q the larger. The discrepancy whose sum would give H_X-B_X is
    D(q)=sum_{p in range, p prime, pq-h in J}
              [log(pq-h) 1_{pq-h prime}-Lambda_w(pq-h)].
Then H_X-B_X=sum_{q prime} D(q) exactly (q>p is automatic). This is a bilinear form with one prime mark, not the many-band amplifier. Its polynomial factor scales and its fixed product-minus-h relation are the real arithmetic obstacle. Even solving it on all such bands would leave the independent absolute anchor in Section 4. Do not claim this is a solution or that standard Bombieri–Vinogradov applies to the actual prime term with the extra primality of q.

Conclusion for this branch: the existing Hughes amplifier cannot reach the support; extending its general uniform estimate is insufficient; and even a perfect semiprime profile leaves the target prime atom free. I do not currently have a viable argument proving the required absolute lower estimate. Treat the amplifier/cutoff branch as stalled, rather than doing another algebraic reformulation. A new parity-sensitive arithmetic input (for example a materially stronger one-mark correlation with an absolute rough-partner lower bound) would be needed. Alternatively devote the next pass to the Beal signature problem or to auditing the publishable partial reflected-correlation theorem; these have concrete independent mathematical objectives.

Sources for the unconditional steps: the standard upper-bound and fundamental-lemma sieve, Bombieri–Vinogradov, and PNT/Mertens (see Ford's Sieve Methods lecture notes, https://ford126.web.illinois.edu/sieve2023.pdf; and any standard analytic number theory text for BV). No theorem from the Hughes preprint is assumed in Sections 2–4. No new full conjecture proof.
