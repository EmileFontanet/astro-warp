# WARP

**Workflow for Astrometry, Radial velocities and Photometry**

WARP is a Python package for analysing stellar time series. It can retrieve radial velocities from DACE, compute periodograms, fit Keplerian orbits, combine radial velocities with Gaia and Hipparcos astrometry, and extract and detrend TESS light curves.

## Installation

Use Python 3.12 or later. The distribution is called `astro-warp`. Import it as `warp`.

```bash
python -m pip install astro-warp
```



| Task | Extras to install |
| --- | --- |
| Local RV table and periodogram | Base installation |
| RV plots | `plot` |
| Public DACE radial velocities | `dace` |
| Keplerian fitting | `fit` |
| Gaia epoch astrometry and NSS binning | `gaia` |
| Hipparcos astrometry from DACE | `dace,hip` |
| Joint RV, Hipparcos and Gaia fits | `dace,hip,gaia,fit` |
| TESS photometry | `tess` |
| Experimental ASAS-SN or MCMC workflows | `asas` or `mcmc` |


## Get public CORALIE measurements for HD 94890

```python
import matplotlib.pyplot as plt
import warp as wa

star = wa.Star("HD94890", instrument="CORALIE", do_secular_corr=False, do_adjust_means=True)
star.plot_rv()
rv_model = star.fit_keplerian(N_pla=2)
```

This example disables secular acceleration correction as the published data on DACE is already corrected.

## Joint RV and astrometric fit of π Mensae b

Fit the public HARPS velocities and Gaia DR4 epoch astrometry of π Mensae (HD 39091) to estimate the orbital inclination of its outer companion. This example models only the outer orbit and assumes an RV jitter of 3 m/s.

```python
import warp as wa
import numpy as np
import matplotlib.pyplot as plt
from warp.kepmodel_wrapper import plot_astro_orbit

star = wa.Star("HD39091", instrument="HARPS", do_secular_corr=False)
star.adjust_means()
star.bin_by_night(verbose=False)
star.gaia_dr4_id = 4623036865373793408
star.load_gaia_astrometry(from_offline=False)

model = star.fit_astro_rv_model(
    astro_instrument="gaia", N_pla=1, periods_init=[2089], stellar_jitter=3
)
inclination = np.degrees(model.get_param("kep.0.i"))
print(f"i = {inclination:.1f}°")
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


