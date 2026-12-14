# Relative parity cancellation: a subexponential window and a sharp missing scale

13 December 2026, sixth pass. **No proof of twin primes.** This note derives precise consequences CONDITIONAL on the statements in a new preprint, not on an established or independently certified theorem. The elementary scale obstruction in Section 4 does not depend on that preprint. No changes to Primes_A or Primes_B.

## 1. New literature and exactly what is used

Scott D. Hughes, *Two-point Chowla and multiplicative functions at shifted primes*, arXiv:2612.15815v1, posted 9 December 2026, https://arxiv.org/html/2612.15815v1 (Theorems 1–3 and Proposition 4). The HTML statement allows multiplicative functions to depend on x. We have checked the statements, not the full proof or its Lean hypotheses. Accordingly all applications are conditional on the validity of those statements.

Write L=log X. For fixed nonproportional affine forms and any fixed 0<e<1/2, Theorem 1 claims an O(X L^(-1/2+e)) correlation bound for multiplicative g,f bounded by 1, with g(p)=-1 on primes p>exp(L^(1-e)). Theorem 2 claims O(X L^(-1+e)) when both factors meet the large-prime condition, 0<e<1. Constants are uniform over the functions, but depend on the forms and e. Theorem 3 claims, for fixed nonzero h and multiplicative |f|<=1,

    sum_{p<=X} log(p) f(p+h)
      = sum_{n<=X} Lambda_w(n) f(n+h) + O_e,h(X L^(-1/2+e)),

where Lambda_w(n)=R_w(n)/V_1(w), V_1(w)=prod_{p<=w}(1-1/p), R_w(n)=1_{P^-(n)>w}, and L^B0<=w<=exp(sqrt L). These are preprint claims. In particular the large-prime hypotheses and absolute error must not be omitted.

The September 24 OpenAI manuscript *Ordinary two-point correlations of multiplicative functions* (https://github.com/openai/math/tree/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026) likewise claims fixed-form ordinary Chowla and a qualitative Elliott theorem. The latter is not a relative error estimate for polynomially rough pairs. Neither result is assumed established in the unconditional parts below.

## 2. A conditional relative two-point theorem on rough pairs

Fix a nonzero even shift h (especially h=2). Let J=(X/3,2X/3], z=exp(L^a) with fixed 0<a<1. Define

    F_z(n)=lambda(n) R_z(n),    lambda(n)=(-1)^Omega(n),
    C_h(X,z)=sum_{n in J} R_z(n)R_z(n+h).

Both factors are multiplicative and bounded by 1. For p>z, F_z(p)=-1 exactly. At either endpoint x comparable to X, this meets the large-prime hypothesis of the Hughes preprint when a<1-e, for all sufficiently large X. The function uses the same z at both endpoints; uniformity over the functions is essential here.

For every fixed 0<a<1, independently of Hughes, the dimension-two fundamental lemma of the sieve gives

    C_h(X,z) = (1+o(1)) |J| V_2,h(z)
             ~ S(h) exp(-2 gamma) |J| / (log z)^2,

where V_2,h(z)=prod_{p<=z}(1-nu_h(p)/p), nu_h(p)=1 if p|h and 2 otherwise, and S(h)=prod_p (1-nu_h(p)/p)/(1-1/p)^2. The product is positive for even h. Proof: for every squarefree sieve divisor d the CRT remainder is O(nu_h(d)), with nu_h(d)<=2^omega(d). Take sieve level D=X^(1/4), so the divisor-weighted remainder is O(D log^C X) and the sieve parameter log D/log z=(1/4)L^(1-a) tends to infinity. Apply Mertens to the product. The same argument works for unequal subexponential cutoffs on the two sides (dimension at most two).

Conditional on Theorem 2 of Hughes, for any fixed 0<a<1/2 choose 0<e<1-2a. Then

    sum_{n in J} F_z(n)F_z(n+h) = O_e,h(X L^(-1+e))
                               = o(C_h(X,z)).

Hence SAME and OPPOSITE factor-count parity each occur on (1/2+o(1)) of the actual rough pairs. This is a relative cancellation result, not merely o(X). The exact shift is retained throughout.

Conditional on Theorem 1 as well, if 0<a<1/4 choose e>0 with 2a+e<1/2. Both single-sign sums

    sum_{n in J} F_z(n)R_z(n+h),
    sum_{n in J} R_z(n)F_z(n+h)

are O(X L^(-1/2+e))=o(C_h(X,z)). For each s,t in {-1,+1}, the exact indicator identity

    1_{R_z(n)=R_z(n+h)=1, lambda(n)=s, lambda(n+h)=t}
      = (R_z(n)+s F_z(n))(R_z(n+h)+t F_z(n+h))/4

then proves that each of the four parity cells contains (1/4+o(1))C_h(X,z). In particular this would be a positive even-even correlation on true rough integer pairs at these subexponential cutoffs. The parity-deleted model of Primes_B fails these relative estimates.

This does NOT imply twins: Omega on the support is not bounded independently of X, because log X/log z=L^(1-a) tends to infinity. Even the odd-odd cell includes many pairs with at least three factors. No quantitative transfer to polynomial roughness is justified.

## 3. Conditional parity equidistribution at shifted primes up to a<1/2

There is a useful way to avoid an extra factor log z in the prime comparison. Use the LOW cutoff w=(log X)^B with fixed B>B0, where B0 is from Hughes Theorem 3. At both endpoints x comparable to X, w meets the permitted range for sufficiently large X; w<z. Use the high cutoff z only in the test function F_z or R_z.

For 0<a<1/2 choose e>0 with a+e<1/2. Theorem 3 followed by Theorem 1, with g=F_z and f=R_w and affine forms n+h,n, yields

    sum_{p in J} log(p) F_z(p+h)
      = V_1(w)^(-1) sum_{n in J} R_w(n) F_z(n+h)
           + O(X L^(-1/2+e))
      = O(X L^(-1/2+e) log L)
      = o(X/log z).

Here V_1(w)^(-1)=O(log w)=O(log L) by Mertens, and the large-prime condition for F_z holds as before. Taking w=z instead would unnecessarily lose log z and restrict the range to a<1/4.

For the denominator use Theorem 3 with f=R_z and the standard unequal-cutoff sieve:

    sum_{p in J} log(p) R_z(p+h)
      = (1+o(1)) |J| V_2,h(w) V_1(z)/V_1(w)^2
      ~ S(h) exp(-gamma) |J| / log z.

For clarity, the unnormalized unequal-cutoff density is V_2,h(w) * prod_{w<p<=z}(1-1/p). Dividing by V_1(w) gives the displayed formula. The error of Theorem 3 is o(X/log z), and the sieve remainder is negligible even after multiplying by V_1(w)^(-1).

Adding and subtracting the two equations gives the conditional formula

    #{p in J prime : P^-(p+h)>z, lambda(p+h)=s}
       ~ S(h) exp(-gamma) |J| / (2 log X log z)

for each s=+1 or -1. Removing the log weight is valid since log p=log X+O(1) uniformly on J. The s=+1 side consists of composites for large X. But their factor count need not be two; the statement does not prove a new Chen-type theorem. The twin-prime upper sieve gives O(X/L^2) actual prime partners, negligible relative to X/(L log z) for a<1. So parity equidistribution at these cutoffs cannot isolate the desired odd-prime component.

These deductions may be familiar consequences or weaker than other established or recent results; no novelty is asserted. They identify exactly where the new preprint's uniformity is useful.

## 4. Why the current numerical exponents cannot establish the polynomial-cutoff result

Now fix theta>0 and set z=X^theta. By the standard upper sieve C_h(X,z)=O_theta(X/L^2), not X/L^(2a) with a<1. There are two separate obstacles:

* F_z(p)=0 on all primes p<=z. For any fixed e>0, exp(L^(1-e))<z eventually, so there are primes between these thresholds (PNT). F_z fails the required large-prime hypothesis in both Hughes Theorem 1 and Theorem 2.
* Even if that hypothesis could be removed without changing the error, X L^(-1+e) is larger than the entire rough-pair population by a factor L^(1+e). A bound of that strength conveys no relative cancellation. Theorem 3 does apply to R_z and F_z, but X L^(-1/2+e) is larger than the one-log-weighted twin scale X/L by L^(1/2+e).

Here is a precise elementary black-box scale test on the actual exact shift. On n in J define a nonnegative reweighting

    A(n)=1-R_z(n) R_z(n+h) lambda(n)lambda(n+h).

It equals 1 outside rough pairs, 0 on same-parity rough pairs, and 2 on opposite-parity rough pairs. Every twin pair is removed for sufficiently large X. For every bounded test |U(n)|<=1, uniformly even if U depends on X,

    |sum A(n)U(n)-sum U(n)| <= C_h(X,z)=O_theta(X/L^2).

For a test log(n)1_{n prime} f(n+h), |f|<=1, the perturbation is O_theta(X/L). If f or both factors are bounded by fixed divisor functions d_C, the same bounds hold with constants depending on C,theta: on the altered support Omega(n),Omega(n+h)<=2/theta for large X, so d_C(n)<=C^Omega(n)<=C^(2/theta). This elementary inequality follows by assigning each of the e copies of a prime to one of C boxes, which dominates binom(e+C-1,e).

Thus all bounded correlation estimates at the cited coarse error scales would be numerically insensitive to deleting every twin pair in this fashion. The original theorems are about true unweighted integer averages and need not apply to A-weighted averages; this is a statement about information content of the coarse estimates, NOT a formal independence theorem or a counterexample to any published result. The December preprint itself (Proposition 4) claims lower bounds for its uniform error over arbitrary varying multiplicative f of order X/L for the Möbius correlation and X log L/L for the prime comparison. If correct, these independently rule out a blanket improvement to o(X/L) for those whole classes of functions. They do not rule out special-function improvements for R_z and F_z.

## 5. A targeted prime-comparison route that WOULD suffice

Fix 1/3<theta<1/2 and z=X^theta; take w=L^B as above. Every z-rough integer m in J+h is prime or semiprime (including a prime square). Consequently

    P_ind(m) = (R_z(m)-F_z(m))/2

exactly there, for X sufficiently large. A prime has lambda=-1 and a semiprime lambda=+1. Suppose we could prove, just for the TWO specific varying multiplicative functions f=R_z and f=F_z, the strengthened comparison

    sum_{p in J} log(p) f(p+h)
        - sum_{n in J} Lambda_w(n) f(n+h) = o(X/L).

Subtract and divide by two. The right side becomes sum Lambda_w(n) P_ind(n+h). This main term is unconditional:

    sum_{n in J} Lambda_w(n) 1_{n+h prime}
           ~ S(h) |J| / L.

Proof: write q=n+h prime and apply the dimension-one sieve to primes q in J+h avoiding q-h divisible by p<=w. For primes p not dividing h the forbidden density is 1/(p-1); for p|h it is 0 apart from the finitely many q=p, absent for large X. The CRT progression residues for sieve divisors coprime to h are fixed h mod d and reduced. Bombieri–Vinogradov up to level X^(1/4) supplies the remainder with arbitrary log savings, and the sieve parameter log D/log w tends to infinity. The sifted count has main term |J|/L times prod_{p<=w,p not dividing h}(1-1/(p-1)). Multiplying by V_1(w)^(-1) gives S(h) in the limit: at p not dividing h the ratio is p(p-2)/(p-1)^2 and at p|h it is p/(p-1). All endpoints are comparable to X and prime-log to prime-count conversion is harmless.

The targeted comparison would therefore prove

    sum_{p in J, p+h prime} log(p) ~ S(h)|J|/L,

hence the expected twin-prime asymptotic for h=2 on these intervals. For a lower bound it suffices to bound the SIGNED DIFFERENCE of the two comparison errors below by -(2-c) S(h)|J|/L with fixed c>0 (the factor two is from subtraction). No separate full asymptotic for the errors is necessary. This is also essentially the original conjecture in a special-function prime-comparison form; no circularity is disguised as a proof.

This is a narrower, explicit target for adapting the amplifier in Hughes Sections 2–10. The general uniform theorem cannot deliver it, and the existing A/B parity-sensitive weighted sums are not controlled by the results in Sections 2–3. Next step: identify where the amplifier discards large prime-free inputs and whether the proof admits a relative estimate on these two special functions. If no such new mechanism is found, this twin route should be regarded as stalled. No full proof and no novelty claim.
