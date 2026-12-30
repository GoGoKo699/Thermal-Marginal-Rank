# Two bath energies improve perfect cooling

Let n be a multiple of four. Each bath qubit has marginal diag(3/4, 1/4). Every set of n/2 bath qubits must be within trace distance 1/4 of the corresponding product Gibbs state. Distance is half the trace norm. All qubits have the same positive gap. A supplied bath, independent of the input and its reference, must reset m target qubits exactly to joint vacuum by one number-conserving unitary followed by discarding the bath. There is no preparation label, storage noise or gate count bound.

**The maximum m is 3n/4 − (1.681665725… + o(1)) √n / log₂ n.** The displayed decimal is rounded. Restricting the bath to weight n/4 raises the coefficient to 1.892941903. A slack coefficient of 1.4 fails even with arbitrary mixtures and energy coherence.

The [equal-cut rank test](https://github.com/GoGoKo699/Thermal-Marginal-Rank/blob/c13b95049d0114aad757ee0adabe00e341710218/science/results.md) counts the dimensions available behind a marginal. The [joint reset construction](https://github.com/GoGoKo699/Locally-Thermal-Correlation-Cooling/blob/73dc47170d7373546a88a4b646613179a79aefde/science/joint-reset.md) exchanges an empty block with the targets. Combining them requires optimizing the distribution of a sector-dependent rank budget. The two energies in the optimum differ by less than a thermal standard deviation, yet they give very different ranks.

## Which sectors can contribute?

Write T for the random bath excitation and D = n − m − T for its deficit from the largest permitted value. Total-number dephasing is harmless. It averages on-site phase rotations, preserving the marginal constraints. Covariance of the unitary and invariance of vacuum imply that each rotated bath still resets every input. On the all-excited input the whole support at T must fit into bath weight T + m. Thus D ≥ 0 and its sector rank is at most C(n,D), with C denoting a binomial coefficient. Conversely, rank at most C(n − m,D) in each sector suffices. A direct sum of bath unitaries embeds all supports into the same m empty sites, which are then swapped with the targets. This is one conserving unitary and preserves the reference marginal exactly. The two rank bounds need not agree at finite n.

Put L = √n / log₂ n, K = 2 log₂(3) √(3/16) and Y = D/(KL). Exact site means force

> E Y = (3n/4 − m)/(KL).

It suffices for the converse to consider bounded E Y. Then Y is tight, and for bounded Y the variable T differs from n/4 by O(L). Uniformly for such D, either binomial rank bound has base-two logarithm D log₂(n)/2 + o(√n), by Stirling. This includes bounded D by the elementary binomial bounds.

On a half cut let a be its count and z = (a − n/8)/(√(3n)/8). A uniformly random cut conditional on total T gives the hypergeometric law, for every state, by averaging over each computational string. Its density on this lattice approaches the standard normal density φ. The Gibbs target has limiting density q(z) = φ(z/√2)/√2. These local limits hold uniformly on compact z and Y intervals by Stirling in C(n/2,a) C(n/2,T−a) / C(n,T) and the binomial target, respectively. The variance bounds give tight tails. For d = C(n/2,a) and e = C(n/2,T−a), the same expansion gives

> log₂(d/e) = K z √n / 2 + o(√n).

Consequently for z ≥ Y + η with fixed η positive on these compact sets, the reduced sector block at a occupies an exponentially small fraction of d, bounded by C(n,D)e/d. Indeed each global eigenvector contributes at most e Schmidt directions. Even the span over all such T costs vanishing Gibbs probability, since there are at most n + 1 sectors.

## A sharp bound on the common mass

Write Φ for the standard normal CDF, b = √(2 ln 2) and A = 1/2 − Φ(b) + Φ(b/√2). The negative half-line contributes at most A, the integral there of min(φ,q). For any positive c the interval [0,c] contributes at most Φ(c/√2) − 1/2. Above c the common mass is bounded by the available nondeficient mass. In total the mean over cuts of one minus trace distance is at most

> A + Φ(c/√2) − 1/2 + E max(Φ(Y) − Φ(c), 0) + o(1).

To see this, first measure a. On z negative bound the common mass separately on either side of −b by the smaller limiting law after averaging. On [0,c] use the target. Above c also test the deficient span for that cut. Its Gibbs mass vanishes, and outside it the bath can contribute only through sectors with Y greater than z − η, up to tails. No observer receives T. First work on bounded windows and take n large, then remove the windows by tightness and send η to zero. Measurement can only increase common mass. The hypothesis requires at least 3/4 on every cut.

Choose t positive and define c by Φ(c) = Φ(t) − t φ(t). Then 0 < c < t. The tangent to Φ at t and concavity on the positive axis give

> max(Φ(y) − Φ(c), 0) ≤ y φ(t) for y ≥ 0,

with equality at 0 and t. Set F = q(c)/φ(c) and choose t to solve

> A + Φ(c/√2) − 1/2 + F [Φ(t) − Φ(c)] = 3/4.

The left side increases strictly since c increases, F increases and differentiating the two CDF terms in c cancels by q(c) = F φ(c). The root lies between 1.54 and 1.55, with c ≈ 0.679542213, t ≈ 1.543718750 and F ≈ 0.793636933. In particular c < b and F < 1. This proves E Y ≥ Ft − o(1). The slack coefficient is at least KFt. At coefficient 1.4 even the upper bound on common mass is only about 0.72513.

## Attaining the tangent

Take any fixed t′ slightly above t, with F unchanged. Set m = 3n/4 − ⌈KFt′L⌉. Use just two deficits, 5 and ⌈Kt′L⌉, with probabilities chosen to give mean 3n/4 − m exactly. The probability on the larger deficit tends to F. Their scaled cutoffs tend to 0 and t′.

In each sector take an equally weighted mixture of r = ⌊C(n − m,D)/n⌋ independent complex Haar unit vectors of that total weight. For a fixed cut the expected block is uniform with its hypergeometric mass h. Its expected half trace norm fluctuation from this mean is at most h √(d/(re))/2. This follows from the [sphere second moment](https://github.com/GoGoKo699/Thermal-Marginal-Rank/blob/c13b95049d0114aad757ee0adabe00e341710218/science/ensemble.md) by reshaping a vector into d rows and e columns, averaging r independent reduced blocks and using trace norm ≤ √d times Hilbert–Schmidt norm.

Keep for analysis just the blocks lying a fixed margin below their sector cutoff on a compact z window. Their expected total deviation vanishes. Dropping other positive blocks gives a lower bound on common mass because for positive X and target G this quantity equals Tr X − Tr (X − G)₊, equivalently the minimum of Tr[(I − P)X] + Tr(PG) over effects P. Hence as the window expands and margin shrinks, the lower bound approaches the integral of the smaller of q and the following available density.

| Half-count coordinate | Available density |
|---|---|
| z below 0 | φ(z) |
| 0 to t′ | F φ(z) |
| above t′ | 0 |

At t′ = t this integral is exactly the defining equation, since q/φ increases through F at c on the positive axis. At t′ above t the integral strictly exceeds 3/4. Fix a window and margin retaining a positive surplus. Changing one vector of sector probability p changes the cut distance by at most p/r. Both ensemble sizes grow at least as fast as a constant times n⁴. Bounded differences thus gives failure probability exp(−Ω(n⁴)) per cut, so one realization works for all cuts.

Finally average over cyclic translations. Convexity preserves every cut guarantee. Each one-site marginal is diagonal with excitation exactly 1/4, and the rank multiplier is at most n, already reserved. The sector embeddings and swap above now implement exact reset. Let t′ decrease to t.

## The fixed-energy control

At T = n/4 exactly, Y is deterministic. Using the deficient span above Y and the smaller law below Y gives maximal limiting overlap equal to the integral of min(φ,q) up to Y for a fixed positive limiting cutoff. The same Haar construction with one sector attains it. The root exceeds b, where the integral is Φ(Y) − 2[Φ(b) − Φ(b/√2)]. Setting this to 3/4 gives the larger fixed-weight coefficient. Mixing energies helps because near the center the fixed-weight law supplies more mass than Gibbs can use.

[Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/), §§2.1 and 3.1, supplies the reduced-state and binary-test framework. The quantity optimized here differs from the equal-cut entropy of [Murthy and Srednicki](https://arxiv.org/abs/1906.04295) and the extractable work of [Perarnau-Llobet et al.](https://arxiv.org/abs/1407.7765).

Run `python3 verification/check_two_energies.py` from the repository root for the [companion checks](../verification/check_two_energies.py).

[Overview](../README.md)
