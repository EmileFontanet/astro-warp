import pandas as pd
import numpy as np
import os







































def load_star_params():
    """
    Load stellar parameters from a CSV file into a pandas DataFrame.

    Returns:
        pd.DataFrame: DataFrame containing stellar parameters.
    """
    file_path = os.path.join(os.path.dirname(
        __file__), "data", "cascades_ottoni.csv")
    df = pd.read_csv(file_path, dtype={'dr3_id': 'str'})
    return df


def load_star_params_2():
    from astropy.table import Table
    file_path = os.path.join(os.path.dirname(__file__), "data", "table2.dat")
    readme_path = os.path.join(os.path.dirname(__file__), "data", "ReadMe")
    cols = ['HD', 'Stype', 'V', 'V_e', 'B-V', 'B-V_e', 'BC', 'BC_e', 'pi', 'pi_e', 'd', 'd_e', 'd_E', 'Mv', 'Mv_e', 'Bp-Rp', 'Bp-Rp_e',
            'G', 'G_e', 'Teff', 'Teff_err', 'logg', 'logg_e', 'feh', 'feh_e', 'Mstar', 'Mstar_e', 'Lstar', 'Lstar_e', 'Rstar', 'Rstar_e']

    t = Table.read(file_path, format="ascii.cds", readme=readme_path)
    df = t.to_pandas()
    cols_dict = {df.columns[i]: cols[i] for i in range(len(cols))}
    df = df.rename(columns=cols_dict)
    df['HD'] = np.array(['HD'+str(c) for c in df['HD']])
    return df
