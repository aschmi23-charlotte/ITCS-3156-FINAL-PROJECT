from pathlib import Path
from . import data_loader

root_dir = Path(__file__).parent.parent
data_dir = root_dir / "data"

__all__ = [
    'data_loader'
    'proot',
    'data_dir'
]


