# Manuscript handoff — 13 December 2026

Prepared an eight-page, standalone LaTeX research draft entitled **Reflected divisor correlations at the square-root scale and a parity reduction for twin primes**, supplied to the user in the conversation as a PDF and an Overleaf-ready source ZIP. The compiled manuscript is delivered in chat, not committed as a binary or TeX file here. Author attribution is deliberately pending; the draft acknowledges AI assistance and does not claim priority or a full twin-prime proof.

## Mathematical contents and source notes

The paper consolidates the analytic results in [Primes_A/REFLECTION.md](https://github.com/PrototypeVersions/Primes_A/blob/main/REFLECTION.md), the harmonic calculations in A/TWIN_LONG.md, the exact parity and spline observations in [Primes_B/REVIEW.md](https://github.com/PrototypeVersions/Primes_B/blob/main/REVIEW.md), and [REFLECTION_AUDIT.md](REFLECTION_AUDIT.md) in this repository. It omits speculative claims, numerical extrapolations, and recent unverified Chowla theorems. A and B were not edited.

For I=(X/3,2X/3], let P(n) be the prime-log indicator, W(n)=sum_{d|n} mu(d)(log n-2log d)_+, F=R_z W, theta=delta^(5/4), z=X^theta, and A=S X/3 with S the twin singular series. The proposed theorem is [F,P]=[P,F]=2A+O(X sqrt(delta))+o_delta(X) and [F,F]=4A+O(X sqrt(delta))+o_delta(X). First X tends to infinity, then delta tends to zero. The new general summed remainder estimate is for arbitrary separated bounded divisor coefficients supported on rough squarefree d,r<=sqrt X and all squarefree sifting divisors h<=X^kappa, kappa<1/58. Its proof uses Poisson, sparse coefficient norms, separated Fourier weights, and Bettin-Chandee's trilinear estimate. The paper verifies the parameters of Maynard's Corollary 1.2 for the mixed correlations and gives the exceptional-divisor harmonic bound and the two-linear-form upper-sieve estimate.

With M_delta=[mu F,mu F] and T=[P,P], the corollary is T=A+M_delta/4+O(X sqrt(delta))+o_delta(X), so the local Hardy-Littlewood asymptotic is equivalent to lim_{delta downarrow 0} limsup_{X to infinity} |M_delta|/X=0. No cancellation estimate for M_delta is obtained.

## Before publication

- Ask an independent analytic number theorist to scrutinize the aggregated Kloosterman remainder, sign-class sifting, and uniform-in-delta constants in the exceptional-strip estimate. The manuscript presents a proof argument, not a peer-reviewed certification.
- Compare more thoroughly to Bombieri, *On twin almost-primes*, Acta Arith. 28 (1975), and *The asymptotic sieve*, Mem. Accad. Naz. dei XL 1/2 (1976), 243–269; Friedlander–Iwaniec, *Asymptotic sieve for primes*, Ann. Math. 148 (1998), 1041–1065; Ford, *On Bombieri's asymptotic sieve*, Trans. AMS 357 (2005), 1663–1674; Goldston–Yildirim, *Higher correlations of divisor sums related to primes I*, Integers 3 (2003), A05. A preliminary search finds close related frameworks, but does not establish priority.
- Verify author attribution and AI disclosure with the human research organizer. Do not publish automatically.
- Do not describe kappa<1/58 as a record or optimal general sieve level. It is the range established by this particular derivation.
- The corrected version of B/REVIEW.md no longer claims divergence of the absolute higher-factor mass. That topic is omitted from this paper.
