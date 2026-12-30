# A test for every global state

Each of n spins has energies 0 and Δ with $`\Delta>0`$. Write $`\tau=\mathrm{diag}(1-p,p)`$ with $`p=(1+e^{\Delta/T})^{-1}`$ and fixed $`0\lt p\lt 1/2`$, using Boltzmann constant one. For fixed s let m be the nearest integer to $`n/2+s\sqrt n`$. An acceptable state has every m-spin marginal within trace distance $`\varepsilon`$ of $`\tau^{\otimes m}`$. Distance is half the trace norm and $`0\lt \varepsilon\lt 1/2`$ is fixed.

Let R be the minimum global rank. All logarithms below use base two. Define binary entropy h, $`\beta=h'(p)=\log((1-p)/p)`$ and the standard normal distribution function Φ. Then

```math
\lim_{n\to\infty}\frac{\log R}{\sqrt n}
=\max\{0,\,2s h(p)+\beta\sqrt{p(1-p)}\,\Phi^{-1}(1-\varepsilon)\}.
```

The same formula holds if the global state must commute with total energy. Zero on the right only asserts a vanishing scaled logarithm.

## Where rank becomes visible

Fix a cut A of m spins with complement B. Excitation counts a and b index spaces of dimensions $`d_a=\binom ma`$ and $`e_b=\binom{n-m}b`$. For a global rank-r state, project onto these spaces and trace out B. The resulting subnormalized positive A block has rank at most $`r e_b`$, by decomposing into r pure components and expanding each in a B basis.

Set $`w=n^{1/4}`$. Call a pair deficient if

```math
\log(d_a/e_b)>\log r+w .
```

For each a take the projector onto the span of the supports of all deficient A blocks. Use the entire a-space instead if $`|a/m-p|>n^{-1/4}`$. Summing these orthogonal projectors gives an allowed test. Its expectation includes all deficient mass and all atypical mass, counting their union once. Indeed this block test ignores cross terms between distinct a, and partial trace kills cross terms between distinct b. It works even with coherence across different total energies.

The Gibbs state is uniform within each a. The test costs at most $`(n+1)2^{-w}`$ plus the binomial atypical probability, hence vanishing mass. Thus every acceptable state has union probability at most $`\varepsilon+o(1)`$ on every cut.

## Random cuts remove dependence on the state

Average over A. Conditional on any computational string of total weight t, a is a hypergeometric sample of size m from n with t successes, and b=t−a. Any state yields a mixture of these laws by its diagonal. To lower-bound the average it suffices to bound their minimum over t.

Along any subsequence extract a further one with $`q=t/n`$ converging. If its limit differs from p, the atypical event has probability tending to one by the variance bound. If $`q\to p`$, put $`Z=a-mq`$. The hypergeometric variance is $`m(n-m)q(1-q)/(n-1)`$. Consequently

```math
\frac{2Z}{\sqrt n}\ \Longrightarrow\ \mathcal N(0,p(1-p)).
```

For a direct justification, on $`|Z|\le C\sqrt n`$ use Stirling in $`d_a e_b/\binom nt`$. Linear terms cancel and the mass is the centered Gaussian density at Z with variance $`m(n-m)q(1-q)/n`$ times $`1+o(1)`$ uniformly there. Sum on the lattice, then use the variance bound as C grows.

Separately, subtracting the two log dimensions gives

```math
\log(d_a/e_b)=(2m-n)h(q)+2h'(q)Z+O_C(\log n)
```

on the same window. Thus the scaled difference converges to a normal variable G of mean $`2s h(p)`$ and variance $`\beta^2p(1-p)`$. Even a slowly vanishing shift of q from p only affects these limiting coefficients.

Along any subsequence with finite scaled log rank limit c, the union probability has lower limit at least $`\Pr(G>c)`$, including for minimizing t. Hence this tail is at most ε. Invert it and use nonnegativity of log rank. This proves necessity for unrestricted states.

Continue to [Constructing a stationary ensemble](ensemble.md). See the [sources and comparisons](../references/README.md).
