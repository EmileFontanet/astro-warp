import pandas as pd
import numpy as np
from .config import DATA_DIR
import warnings


def load_star_params():
    """
    Load stellar parameters from a CSV file into a pandas DataFrame.
    This uses an updated file with gaia dr3 ids, and falls back to the original
    one from ottoni 2022 if it is not available
    Returns:
        pd.DataFrame: DataFrame containing stellar parameters.
    """
    path = DATA_DIR / "cascades_ottoni.csv"
    if path.is_file():
        return pd.read_csv(path, dtype={"dr3_id": "string"})
    df = load_star_params_2()
    warnings.warn("CDS Table 2 lacks the additional Gaia DR3 crossmatch.")
    df["dr3_id"] = pd.Series(pd.NA, index=df.index, dtype="string")
    return df


def load_star_params_2():
    from astropy.table import Table
    from astropy.utils.data import download_file
    file_path = DATA_DIR / "table2.dat"
    readme_path = DATA_DIR / "ReadMe"
    if not (file_path.is_file() and readme_path.is_file()):
        base = "https://cdsarc.cds.unistra.fr/ftp/J/A+A/657/A87/"
        try:
            file_path = download_file(
                base + "table2.dat", cache=True, timeout=30)
            readme_path = download_file(
                base + "ReadMe", cache=True, timeout=30)
        except OSError as exc:
            raise OSError(f"Cannot fetch CDS Table 2. Put table2.dat and ReadMe "
                          f"in {DATA_DIR}") from exc
    cols = ['HD', 'Stype', 'V', 'V_e', 'B-V', 'B-V_e', 'BC', 'BC_e', 'pi', 'pi_e', 'd', 'd_e', 'd_E', 'Mv', 'Mv_e', 'Bp-Rp', 'Bp-Rp_e',
            'G', 'G_e', 'Teff', 'Teff_err', 'logg', 'logg_e', 'feh', 'feh_e', 'Mstar', 'Mstar_e', 'Lstar', 'Lstar_e', 'Rstar', 'Rstar_e']

    t = Table.read(file_path, format="ascii.cds", readme=readme_path)
    if len(t.colnames) != len(cols) or len(set(t["HD"])) != 641 or len(t) != 641:
        raise ValueError("Unexpected Ottoni Table 2 schema or target count")
    df = t.to_pandas()
    cols_dict = {df.columns[i]: cols[i] for i in range(len(cols))}
    df = df.rename(columns=cols_dict)
    df['HD'] = np.array(['HD'+str(c) for c in df['HD']])
    return df
