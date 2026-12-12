# Resolution limits of time-of-flight ranging with energetic neutral atoms

Energetic neutral atoms (ENAs) of different energies travel from the outer heliosphere at different speeds. A change in an emitting structure therefore reaches an imager first at high energy and later at low energy, and the spread of arrival times constrains the path length that the atoms travelled as neutrals.

This repository contains the notebook that computes how precisely that path length can be measured from count time series, for a given set of energy passbands, map cadence and observing duration.

## What the notebook computes

1. The Cramér–Rao bound on the ballistic path length with all nuisance parameters free, summarized by a ranging coefficient `G` such that `sigma = G * eps / c` (`eps`: relative statistical error of one sample; `c`: fractional contrast of the change).
2. The loss of precision when the source responds at energy-dependent times, in closed form for a timing model and from the full count-space Fisher matrix.
3. A Monte Carlo check that a weighted least-squares fit attains the bound.
4. The dependence of the bound on observing duration, rise time, cadence, passband width and line-of-sight depth.
5. The exact degeneracy between path length and an unrestricted energy-dependent source delay, and the worst-case bias caused by a bounded residual delay.

## Instruments and assumptions

- IBEX-Hi is represented by its energy steps 2–6 with the published nominal energies and passband limits.
- IMAP-Hi is represented by nine contiguous, logarithmically spaced passbands over the published 0.44–15.6 keV range. This layout is an approximation to the flight instrument.
- Source scenarios, contrasts and count levels are stipulated. No mission count data are used.

## Contents

| Path | Description |
|---|---|
| `ENA_TimeOfFlight_Ranging_Limits.ipynb` | Executed notebook |
| `outputs/results.json` | All numerical results |
| `outputs/*.csv` | Result tables (separability, ranging coefficient, Monte Carlo check, line-of-sight depth, source-delay bias) |
| `figures/` | Figures produced by the notebook (PDF) |

## Running

Python 3 with NumPy, SciPy and Matplotlib (`pip install -r requirements.txt`). Open the notebook in Jupyter or Google Colab and run all cells; the run takes under a minute on a laptop. The random seed is fixed. Results are written to `outputs/` next to the notebook, or to `MyDrive/Outputs/ENA_TimeOfFlight_Ranging/` in Colab.

## Citation

Archived release: [doi:10.5281/zenodo.25109085](https://doi.org/10.5281/zenodo.25109085). See also `CITATION.cff`.

## License

MIT License. See `LICENSE`.
