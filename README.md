# The rank needed to imitate a thermal state

How small an ensemble could fool an observer who may inspect **any half of the spins**? For independent equal-gap spins at fixed positive finite temperature, even fixed small error requires a number of pure components exponential in √n. The leading coefficient depends on temperature and the tolerated error.

A pure state can reproduce the Gibbs state on one designated half by pairing it with a purification on the other half. Allowing the observer to choose the half changes the answer. A random cut divides each excitation sector into two spaces whose dimensions can differ by an exponential factor.

| Observer | Minimum global rank at fixed trace distance between zero and one half |
|---|---|
| One prescribed half, unrestricted state | One |
| Every half | Exponential in √n |
| Every half, stationary state required | Same leading logarithm |

The result also gives the crossover for observation sizes displaced from half by order √n. The construction is an existence proof using pure states drawn inside energy sectors. No efficient preparation time is assumed.

## Read and reproduce

[Model and theorem](science/results.md) · [Constructing a stationary ensemble](science/ensemble.md) · [Related work](references/README.md) · [30 milestones](learning/README.md) · [Reading guide](llms.txt)

Run `python3 verification/check.py` from the repository root. It checks the finite population variance, a normal-tail example and the block variance estimate. See [verification](verification/README.md) for requirements.

## Two bath energies improve perfect cooling

For n divisible by four, the maximum exact reset size is 3n/4 − (1.681665725… + o(1)) √n/log₂ n. Restricting the bath to weight n/4 gives the larger coefficient 1.892941903….

The missing Schmidt directions impose a count-dependent limit on overlap with product Gibbs. See also [Locally-Thermal-Correlation-Cooling](https://github.com/GoGoKo699/Locally-Thermal-Correlation-Cooling). Number conservation turns the rank budget into empty sites that can be swapped with the input.

[Result and argument](science/two-energies.md) · [Reproducible checks](verification/check_two_energies.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
