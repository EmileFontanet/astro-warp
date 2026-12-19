# WARP

**Workflow for Astrometry, Radial velocities and Photometry**

WARP is a Python package for analysing stellar time series. It can retrieve radial velocities from DACE, compute periodograms, fit Keplerian orbits, combine radial velocities with Gaia and Hipparcos astrometry, and extract and detrend TESS light curves.

## Installation

Use Python 3.12 or later. The distribution is called `astro-warp`. Import it as `warp`.

```bash
pip install astro-warp
```


## Get public CORALIE measurements for HD 94890

```python
import matplotlib.pyplot as plt
import warp as wa

star = wa.Star("HD94890", instrument="CORALIE", do_secular_corr=False, do_adjust_means=True)
star.plot_rv()
rv_model = star.fit_keplerian(N_pla=2)
star.plot_keplerian_fit()
star.plot_phasefold()
```

This example disables secular acceleration correction as the published data on DACE is already corrected.

## Joint RV and astrometric fit of HD 106252 b

Combine public ELODIE radial velocities with Gaia DR4 epoch astrometry
to constrain the orbital inclination of HD 106252 b.

```python
import warp as wa
import numpy as np
import matplotlib.pyplot as plt
from warp.kepmodel_wrapper import plot_astro_orbit

star = wa.Star("HD106252", instrument="ELODIE",
               do_secular_corr=False,)

star.gaia_dr4_id = 3905603054348141440
star.load_gaia_astrometry(from_offline=False)

model = star.fit_astro_rv_model(astro_instrument="gaia", N_pla=1)

period = model.get_param("kep.0.P")
inclination = np.degrees(model.get_param("kep.0.i"))

print(f"P = {period:.2f} days")
print(f"i = {inclination:.2f}°")

plot_astro_orbit(model, show_hip=False)
plt.show()
```

## Transits of WASP-18 b

Extract a light curve from TESS Sector 2 and fold it at the orbital period of WASP-18 b. The transit time is given in BTJD.

```python
import matplotlib.pyplot as plt
from warp import tess

lc, _ = tess.download_and_extract_lcs("WASP-18", sector=2, limit=1)[0]
lc.normalize().fold(period=0.94145, epoch_time=1354.46).scatter(s=4)
plt.show()
```
## Optional local data

Local data files can be stored to speed up some queries. Set `WARP_DATA_DIR` before importing WARP to override the default directory `~/.cache/warp`.

```bash
export WARP_DATA_DIR="$HOME/astronomy/warp"
```

- Gaia epoch astrometry uses `cascades_epoch_astrometry.parquet` with raw epoch fields and a Gaia DR3 source ID for lookup. The offline table is used to prevent repeated calls to the Gaia archive, but is optional. Use `star.load_gaia_astrometry(from_offline=False, force=True)` to request a fresh download from the archive.


