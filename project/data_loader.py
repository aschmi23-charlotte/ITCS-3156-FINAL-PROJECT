import os
from pathlib import Path

import pandas as pd
import kagglehub

class DataLoader:
    kaggle_id: str
    output_dir: Path

    def __init__(self, kaggle_id: str, output_dir: Path):
        self.kaggle_id = kaggle_id
        self.output_dir = output_dir

    def download(self) -> Path:
        os.makedirs(self.output_dir, exist_ok=True)
        dl_path = kagglehub.dataset_download(self.kaggle_id, output_dir=self.output_dir)
        return Path(dl_path)

    def get_path(self, filename: str) -> Path:
        return self.output_dir.joinpath(filename)

    def get_csv_dataframe(self, filename: str) -> pd.DataFrame:
        path = self.get_path(filename)

        return pd.read_csv(path)

__all__ = [
    'DataLoader'
]