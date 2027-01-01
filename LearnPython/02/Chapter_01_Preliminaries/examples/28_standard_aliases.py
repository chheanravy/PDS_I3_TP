"""1.6 — Example 28: Standard aliases."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from importlib.util import find_spec
if find_spec("seaborn") is not None:
    import seaborn as sns
if find_spec("statsmodels") is not None:
    import statsmodels.api as sm
print(np.arange(5))
