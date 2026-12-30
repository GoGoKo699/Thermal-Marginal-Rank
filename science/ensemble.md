# Constructing a stationary ensemble

Choose any c strictly above the claimed nonnegative coefficient and set $`r=\lceil2^{c\sqrt n}\rceil`$. For each total weight t from zero through n, mix r independent uniform unit vectors in its weight space with equal probabilities. Give the resulting density matrix the binomial weight $`P_t=\binom nt p^t(1-p)^{n-t}`$. Use independent draws across t. The full state commutes with total energy and has rank at most $`(n+1)r`$. Its expectation is the product Gibbs state.

## Fluctuation of one block

For a fixed cut and a+b=t, abbreviate $`d=d_a`$, $`e=e_b`$ and $`D=\binom nt`$. Reshape the corresponding de coefficients of one vector into a d by e matrix X. The A contribution is $`Y=XX^\dagger`$. Different b sectors add after tracing out B. Its expectation is $`eI_d/D`$ and its expected mass is $`u=de/D`$.

The complex spherical second moment on two copies is $`(I+\mathrm{SWAP})/[D(D+1)]`$, by unitary invariance on the symmetric subspace and trace one. Contracting the two pairings gives

```math
\mathbb E\,\mathrm{Tr}\,Y^2=\frac{de(d+e)}{D(D+1)}.
```

Indeed one pairing leaves a common row with two free columns, and the other a common column with two free rows. After subtracting $`de^2/D^2`$, the mean squared Hilbert–Schmidt fluctuation is at most $`d^2 e/D^2`$. Averaging r independent matrices divides this variance by r. The trace norm is at most √d times the Hilbert–Schmidt norm, so the expected half trace norm deviation is at most

```math
u \min\left\{1,\frac12\sqrt{\frac{d}{re}}\right\}.
```

The first bound uses positivity and the expected trace. No independence between different subblocks of the same vector is needed.

## From one cut to all cuts

Sum these estimates with weights $`P_t`$ by the triangle inequality. The weights $`P_t u`$ are precisely the probabilities for independent Gibbs counts on A and B. Blocks with $`\log(d/e)\le\log r-n^{1/4}`$ contribute vanishing error. The remaining probability tends to $`\Pr(G>c)`$ by the dimension expansion on the [first page](results.md). One can also take the ordinary binomial central limit theorem directly on the two counts. The mean error therefore lies below ε by a fixed margin η for large n.

Replacing one vector changes any fixed cut's error by at most $`P_t/r`$ by trace distance contraction. The sum of squared sensitivities is $`\sum_t P_t^2/r\le1/r`$. The bounded differences inequality gives failure probability at most $`\exp(-2\eta^2 r)`$ per cut. This beats the union bound over at most $`2^n`$ choices. Some one realization succeeds on all cuts. The extra sector factor n+1 has negligible scaled logarithm. Now decrease c to the claimed coefficient.

For example, with p=0.2, half access and error equal to the standard normal upper tail at one, the leading log rank is $`0.8\sqrt n`$ bits. This comes from ordinary fluctuations in the share of excitations. Imposing a fully diagonal state would remove the random within-sector superpositions used here. The positivity of the variance requires the stated temperature regime.

[Model and theorem](results.md) · [Check the example](../verification/README.md) · [Overview](../README.md)
