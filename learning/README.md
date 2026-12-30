# The rank needed to imitate a thermal state · learning route

Use John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press (2018). Section references follow the [author’s 2018 manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Sections 2.1.3 and 3.1.1 connect the support of a partial trace to a distinguishing measurement. Section 7.2 supplies spherical moments. The step beyond these tools is to use a random cut in the converse and a random state in the construction.

The first 10 steps develop the background. The remaining 20 connect the proof to the experiment. Each step uses the preceding one unless a different starting point is indicated. Read the [model and theorem](../science/results.md) before the second phase.

## Background and preliminaries

| ID | Question | Connection and goal | Source |
|---|---|---|---|
| M01 | How is temperature encoded? | Compute the excited fraction from the gap. | §2.1 |
| M02 | What is degenerate? | Count strings in a single shell. | [Theorem](../science/results.md) |
| M03 | What fixes the weight of a shell? | Multiply binomial multiplicity by the Gibbs factor. | [Theorem](../science/results.md) |
| M04 | Why is rank an ensemble cost? | Use a spectral decomposition. | §2.1.2 |
| M05 | How does one half get purified? | Pair eigenvectors across a chosen cut. | §2.1.3 |
| M06 | How does tracing affect rank? | Count columns of each pure component. | §2.1.3 |
| M07 | Which test sees a deficit? | Compare projector probabilities. | §3.1.1 |
| M08 | How is a random shell vector drawn? | Normalize a complex Gaussian. | §7.2.1 |
| M09 | What fixes the first two moments? | Identify invariant operators. | §7.2.2 |
| M10 | Why distinguish two randomizations? | Compare sampling a cut to sampling an ensemble. | [Theorem](../science/results.md) |

## Narrative and innovation

| ID | Question | Connection and goal | Source |
|---|---|---|---|
| M11 | What freedoms remain? | Allow arbitrary global coherences. | [Theorem](../science/results.md) |
| M12 | Where does b matter? | Bound each block by complementary dimension. | [Theorem](../science/results.md) |
| M13 | Why combine supports? | Use one test per marginal. | [Theorem](../science/results.md) |
| M14 | What makes the test cheap? | Exploit thermal uniformity within a. | [Theorem](../science/results.md) |
| M15 | What if the total energy is wrong? | Include the entire atypical subspace. | [Theorem](../science/results.md) |
| M16 | Why randomize the cut? | Replace strings with hypergeometric counts. | [Theorem](../science/results.md) |
| M17 | How large is the imbalance? | Compute the finite population correction. | [Theorem](../science/results.md) |
| M18 | Which derivative sets the width? | Differentiate binary entropy. | [Theorem](../science/results.md) |
| M19 | Why randomize within a shell? | Preserve stationarity and generate rank. | [Proof](../science/ensemble.md) |
| M20 | How are shell weights chosen? | Reconstruct the Gibbs expectation. | [Proof](../science/ensemble.md) |
| M21 | Which indices survive? | Contract the two spherical pairings. | [Proof](../science/ensemble.md) |
| M22 | What does independent repetition buy? | Divide block variance by r. | [Proof](../science/ensemble.md) |
| M23 | Why switch norms? | Recover operational trace distance. | [Proof](../science/ensemble.md) |
| M24 | How are bad blocks charged? | Use their mean Gibbs mass. | [Proof](../science/ensemble.md) |
| M25 | What produces the Gaussian tail? | Isolate the dimension threshold. | [Proof](../science/ensemble.md) |
| M26 | How large is one draw’s influence? | Bound the distance change by its mixture weight. | [Proof](../science/ensemble.md) |
| M27 | Why can all cuts work? | Compare exponential counts with concentration. | [Proof](../science/ensemble.md) |
| M28 | What does rounding cost? | Divide the sector overhead by √n. | [Proof](../science/ensemble.md) |
| M29 | Why fix c before taking limits? | Keep an error margin uniform across cuts. | [Proof](../science/ensemble.md) |
| M30 | Where does the law stop? | Separate zero scaled cost from rank one. | [Proof](../science/ensemble.md) |

Compare the [literature](../references/README.md) with the [finite checks](../verification/README.md).

## Two bath energies improve perfect cooling

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.1 and 3.1 alongside the existing milestones. Split the half-register by excitation count. Which reduced blocks have too few Schmidt directions? Compare the pointwise cap on their usable mass to the Gibbs density.

[Work through the argument](../science/two-energies.md).
