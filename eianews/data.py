"""Weekly EIA inventory data (in the repository) and daily futures prices (downloaded, pinned)."""

from __future__ import annotations

import hashlib
import shutil
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

PRICE_COMMIT = "6d886c6aa755ab28354ff99d95e2ed6f3ba872b6"
PRICE_URL = f"https://raw.githubusercontent.com/ArturSepp/TrendFollowingSystems/{PRICE_COMMIT}/src/trendfollowing/resources/futures/tf_system_data_prices.csv"
PRICE_SHA256 = "454c0292dea4d817526042ff10db9e7b35b6c5c1ebb210f97ca97a449a739ace"
PRICE_PATH = Path("data") / "tf_system_data_prices.csv"
EIA_DIR = Path("data") / "eia"

# EIA API v2 exports (public domain), as pulled from the EIA API on 2026-09-22.
EIA_FILES = {
    "crude": ("PET.WCESTUS1.W.csv", "0f5da9fdf919550c7cd0384686b8d33ce0894bf2559924ee11fd931366d420c5"),
    "gasoline": ("PET.WGTSTUS1.W.csv", "24328c5f1fbe3b510dea78b9c77ecb21941f65029b32026a02c6104510bf73f2"),
    "distillate": ("PET.WDISTUS1.W.csv", "7977ad9799c58639ce2faf18ede528ada1eba85cc58c5b1a09280e9dc83e0175"),
    "cushing": ("PET.W_EPC0_SAX_YCUOK_MBBL.W.csv", "55823cb773070723ed07ad4b944b8555c6f33478ea7cea50c0b48be1d68531eb"),
    "refinery_util": ("PET.WPULEUS3.W.csv", "c86086b76babd0310164f0a7ec8bcbe5adb7ccddc8b777322a30fcdf861c7842"),
    "production": ("PET.WCRFPUS2.W.csv", "76534edd7b1b629d0b35d795e0746baf3d748850da5a272902eba1c10a218da5"),
    "gas": ("NG.NW2_EPG0_SWO_R48_BCF.W.csv", "7af95187f25547a4276c9a61059c06b30dd6e04722535a26ddeba4c384880d06"),
}
# settlements behind the returns that the price file lacks, from the EIA's daily futures series (contracts 1 and 2)
ROLL_RETURNS = ("roll_returns.csv", "d5b5e33886e57e9dd1adc37747f4ae3ce0da03dbd1b8b71c5517b343b469cb26")
STOCKS = ("crude", "gasoline", "distillate", "cushing", "gas")
REPORT = {"crude": "petroleum", "gasoline": "petroleum", "distillate": "petroleum", "cushing": "petroleum", "gas": "gas"}
UNITS = {"crude": "mb", "gasoline": "mb", "distillate": "mb", "cushing": "mb", "gas": "Bcf"}
LABELS = {"crude": "Crude (ex SPR)", "gasoline": "Gasoline", "distillate": "Distillate", "cushing": "Cushing", "gas": "Natural gas"}

FUTURES = {
    "CL1 Comdty": "WTI",
    "CO1 Comdty": "Brent",
    "XB1 Comdty": "RBOB",
    "HO1 Comdty": "ULSD",
    "QS1 Comdty": "Gasoil",
    "NG1 Comdty": "Henry Hub gas",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def download_prices(path: Path = PRICE_PATH, url: str = PRICE_URL, expected: str = PRICE_SHA256) -> Path:
    path = Path(path)
    if path.exists() and sha256(path) == expected:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".part")
    with urllib.request.urlopen(url, timeout=120) as response, open(tmp, "wb") as fh:
        shutil.copyfileobj(response, fh)
    actual = sha256(tmp)
    if actual != expected:
        tmp.unlink()
        raise ValueError(f"checksum mismatch for {url}: expected {expected}, got {actual}")
    tmp.replace(path)
    return path


def load_eia(directory: Path = EIA_DIR, check: bool = True) -> pd.DataFrame:
    """Weekly series indexed by the week-ending Friday; stocks in thousand barrels (natural gas in Bcf)."""
    cols = {}
    for name, (fname, digest) in EIA_FILES.items():
        path = Path(directory) / fname
        if check and sha256(path) != digest:
            raise ValueError(f"{path} does not match its recorded checksum")
        raw = pd.read_csv(path, encoding="utf-8-sig", parse_dates=["date"])
        cols[name] = raw.set_index("date")["value"].astype(float).sort_index()
    out = pd.DataFrame(cols)
    out.index.name = "week"
    return out


def load_roll_returns(directory: Path = EIA_DIR, check: bool = True) -> pd.DataFrame:
    """Log returns of the days on which the price file repeats a price although the contract moved.

    For WTI, RBOB and ULSD the file has no return on the first session after a contract expires and, mostly before
    1994, on some days around it. The table holds the EIA's settlement of the contract on such a day and on the
    session before: contract 1 over contract 2 after an expiry (``kind`` roll), contract 1 over contract 1 otherwise."""
    fname, digest = ROLL_RETURNS
    path = Path(directory) / fname
    if check and sha256(path) != digest:
        raise ValueError(f"{path} does not match its recorded checksum")
    table = pd.read_csv(path, parse_dates=["date"])
    table["ret"] = np.log(table.settlement / table.before)
    return table.pivot(index="date", columns="market", values="ret")


def load_returns(path: Path = PRICE_PATH, directory: Path = EIA_DIR) -> pd.DataFrame:
    """Daily log returns of the energy futures (first generic, back-adjusted). A repeated price is no return: it is
    filled from the EIA's settlements where they exist (``load_roll_returns``) and missing otherwise."""
    prices = pd.read_csv(path, index_col=0, parse_dates=True).sort_index()
    prices = prices[[c for c in FUTURES if c in prices.columns]].astype(float)
    prices = prices.where(prices > 0)
    r = np.log(prices).diff().where(prices.notna() & prices.shift(1).notna())
    r = r.where(r != 0.0)
    known = load_roll_returns(directory).reindex(index=r.index, columns=r.columns)
    r = known.where(known.notna(), r)
    return r[r.notna().any(axis=1)]
