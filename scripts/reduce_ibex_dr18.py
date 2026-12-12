"""Reduce IBEX Data Release 18 ribbon-separated maps to sector-averaged time series.

Input : the directory `RibbonSeparation_14Years` from the IBEX Data Release 18 archive
        (https://ibex.princeton.edu/DataRelease18).
Output: a JSON file with the annual ribbon flux and its standard error in two ribbon sectors,
        for the five IBEX-Hi energy steps and the lower, median and upper ribbon separations.

Maps used: annual, Compton-Getting corrected, ribbon component, ram and antiram viewing
(`hvset_tabular_{ram,antiram}_cg_ribbon_YYYY`). Each map is a 30 x 60 grid of 6-degree pixels in
ecliptic coordinates; row 0 is the southernmost latitude band and longitude increases with column.

Sectors: pixels within 12 degrees of the ribbon circle (centre at ecliptic longitude 218.33 deg and
latitude 40.38 deg, angular radius 74.81 deg) with ecliptic latitude between 18 and 42 degrees
(north) or between -42 and -18 degrees (south).

Usage: python reduce_ibex_dr18.py /path/to/RibbonSeparation_14Years output.json
"""
import glob, json, sys
import numpy as np

VARIANTS = {"lower": "ribbonlower", "median": "ribbonmedian", "upper": "ribbonupper"}
ENERGIES = ["0.71", "1.11", "1.74", "2.73", "4.29"]
YEARS = list(range(2009, 2023))
CENTRE_LON, CENTRE_LAT, RADIUS, HALF_WIDTH = 218.33, 40.38, 74.81, 12.0

lat = -90 + 6 * (np.arange(30) + 0.5)
lon = 6 * (np.arange(60) + 0.5)
LAT, LON = np.meshgrid(lat, lon, indexing="ij")
rad = np.deg2rad
separation = np.rad2deg(np.arccos(np.clip(
    np.sin(rad(CENTRE_LAT)) * np.sin(rad(LAT))
    + np.cos(rad(CENTRE_LAT)) * np.cos(rad(LAT)) * np.cos(rad(LON - CENTRE_LON)), -1, 1)))
band = np.abs(separation - RADIUS) < HALF_WIDTH
SECTORS = {"south": band & (LAT > -42) & (LAT < -18), "north": band & (LAT > 18) & (LAT < 42)}


def read_map(root, variant, direction, year, energy, kind):
    pattern = f"{root}/{variant}/hvset_tabular_{direction}_cg_ribbon_{year}/*mono_80-{energy}-{kind}.txt"
    files = glob.glob(pattern)
    if len(files) != 1:
        raise FileNotFoundError(pattern)
    return np.loadtxt(files[0], comments="#")


def sector_series(root, variant, mask):
    weight = np.cos(rad(LAT))[mask]
    flux = np.zeros((len(ENERGIES), len(YEARS)))
    sigma = np.zeros_like(flux)
    for e, energy in enumerate(ENERGIES):
        for j, year in enumerate(YEARS):
            f = np.array([read_map(root, variant, d, year, energy, "flux")[mask] for d in ("ram", "antiram")])
            v = np.array([read_map(root, variant, d, year, energy, "fvar")[mask] for d in ("ram", "antiram")])
            inv = np.where(v > 0, 1 / np.where(v > 0, v, 1), 0)      # pixels without exposure carry no weight
            total = inv.sum(axis=0)
            good = total > 0
            pixel_flux = (f * inv).sum(axis=0)[good] / total[good]   # inverse-variance mean of the two viewings
            pixel_var = 1 / total[good]
            w = weight[good] / weight[good].sum()                    # solid-angle weights
            flux[e, j] = (w * pixel_flux).sum()
            sigma[e, j] = np.sqrt((w ** 2 * pixel_var).sum())
    return flux, sigma


def main(root, out):
    result = {"source": "IBEX Data Release 18, RibbonSeparation_14Years, annual Compton-Getting corrected ribbon maps",
              "flux_unit": "ENAs / (cm^2 s sr keV)", "years_mid": [y + 0.5 for y in YEARS],
              "energies_keV": [float(e) for e in ENERGIES],
              "ribbon_circle": {"centre_lon_deg": CENTRE_LON, "centre_lat_deg": CENTRE_LAT,
                                "radius_deg": RADIUS, "half_width_deg": HALF_WIDTH},
              "sectors": {}}
    for name, mask in SECTORS.items():
        result["sectors"][name] = {"n_pixels": int(mask.sum())}
        for label, variant in VARIANTS.items():
            flux, sigma = sector_series(root, variant, mask)
            result["sectors"][name][label] = {"flux": flux.round(5).tolist(), "sigma": sigma.round(5).tolist()}
            print(f"{name:5s} {label:6s} done")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1)
    print("Wrote", out)


if __name__ == "__main__":
    main(sys.argv[1].rstrip("/"), sys.argv[2])
