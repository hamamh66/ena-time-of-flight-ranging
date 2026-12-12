# Resolution limits of time-of-flight ranging with energetic neutral atoms

Energetic neutral atoms (ENAs) of different energies travel from the outer heliosphere at different speeds. A change in an emitting structure therefore reaches an imager first at high energy and later at low energy, and the spread of arrival times constrains the path length that the atoms travelled as neutrals.

This repository contains the notebook that computes how precisely that path length can be measured from count time series, for a given set of energy passbands, map cadence and observing duration, and that fits the path length to public IBEX ribbon maps.

## What the notebook computes

1. The Cramér–Rao bound on the ballistic path length with all nuisance parameters free, summarized by a ranging coefficient `G` such that `sigma = G * eps / c` (`eps`: relative statistical error of one sample; `c`: fractional contrast of the change).
2. The loss of precision when the source responds at energy-dependent times, in closed form for a timing model and from the full count-space Fisher matrix.
3. A Monte Carlo check that a weighted least-squares fit attains the bound.
4. The dependence of the bound on observing duration, rise time, cadence, passband width and line-of-sight depth.
5. The exact degeneracy between path length and an unrestricted energy-dependent source delay, and the worst-case bias caused by a bounded residual delay.
6. A comparison of cadences and energy layouts at a fixed count budget, with the event placed at different positions in the observing window.
7. A fit of the path length to public IBEX ribbon-separated maps in two ribbon sectors, under three assumptions about the source delay, with robustness checks and a synthetic test of the fitting procedure.

## Instruments, data and assumptions

- IBEX-Hi is represented by its energy steps 2–6 with the published nominal energies and passband limits.
- IMAP-Hi is represented by nine contiguous, logarithmically spaced passbands over the published 0.44–15.6 keV range, and in the fixed-count comparison by the published channel energies and widths. Both are approximations to the flight instrument.
- In items 1–6, source scenarios, contrasts and count levels are stipulated.
- Item 7 uses the annual, Compton–Getting corrected ribbon maps of IBEX Data Release 18 (https://ibex.princeton.edu/DataRelease18), reduced to sector time series in `data/ibex_dr18_ribbon_sectors.json`.

## Contents

| Path | Description |
|---|---|
| `ENA_TimeOfFlight_Ranging_Limits.ipynb` | Executed notebook |
| `outputs/` | Numerical results (JSON and CSV) |
| `Figures/` | Figures (PDF) |
| `data/ibex_dr18_ribbon_sectors.json` | Annual ribbon flux and standard error in two ribbon sectors, five energy steps, three ribbon separations |
| `scripts/reduce_ibex_dr18.py` | Builds the sector series from the `RibbonSeparation_14Years` directory of the release |
| `scripts/draw_heliosphere.py` | Draws the schematic of ENA travel paths (requires ReportLab) |

## Running

Python 3 with NumPy, SciPy and Matplotlib (`pip install -r requirements.txt`). Open the notebook in Jupyter or Google Colab and run all cells; the run takes about ten minutes on a laptop, most of it in the fit to the IBEX series. The random seeds are fixed. Results are written to `outputs/` next to the notebook, or to `MyDrive/Outputs/ENA_TimeOfFlight_Ranging/` in Colab. If the data file is not found next to the notebook, it is fetched from this repository.

To rebuild the sector series, download the release, extract `RibbonSeparation_14Years`, and run
`python scripts/reduce_ibex_dr18.py /path/to/RibbonSeparation_14Years data/ibex_dr18_ribbon_sectors.json`.

## Citation

Archive (all versions): [doi:10.5281/zenodo.25109084](https://doi.org/10.5281/zenodo.25109084). See also `CITATION.cff`.

## License

MIT License. See `LICENSE`.
