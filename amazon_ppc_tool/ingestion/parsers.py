from __future__ import annotations

from io import BytesIO

import pandas as pd


SUPPORTED_EXTENSIONS = {"csv", "xlsx"}


def parse_upload(filename: str, content: bytes) -> pd.DataFrame:
    extension = filename.rsplit(".", 1)[-1].lower()
    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file extension: {extension}")

    if extension == "csv":
        return pd.read_csv(BytesIO(content))
    return pd.read_excel(BytesIO(content))
