import pandas as pd
from datetime import date 

SEASON_TO_CENTER_MONTH = {
    "DJF": 1, "JFM": 2, "FMA": 3, "MAM": 4, "AMJ": 5, "MJJ": 6,
    "JJA": 7, "JAS": 8, "ASO": 9, "SON": 10, "OND": 11, "NDJ": 12
}

def load_oni(url="https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt"):
    df = pd.read_csv(url, delim_whitespace=True)
    df.columns = [c.strip().upper() for c in df.columns]
    df["CENTER_MONTH"] = df["SEAS"].map(SEASON_TO_CENTER_MONTH)
    df["DATE"] = pd.to_datetime(
        df["YR"].astype(str) + "-" + df["CENTER_MONTH"].astype(str) + "-01")
    df = df.sort_values("DATE").reset_index(drop=True)
    return df[["DATE", "YR", "SEAS", "ANOM"]]
