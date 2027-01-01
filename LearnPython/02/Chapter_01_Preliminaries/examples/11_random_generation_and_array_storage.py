"""1.3.1 — Example 11: Random generation and array storage."""

import numpy as np
from tempfile import TemporaryDirectory
from pathlib import Path
rng = np.random.default_rng(42)
a = rng.integers(1, 10, size=5)
with TemporaryDirectory() as folder:
    path = Path(folder) / "data.npy"
    np.save(path, a)
    b = np.load(path)
print(np.array_equal(a, b))
