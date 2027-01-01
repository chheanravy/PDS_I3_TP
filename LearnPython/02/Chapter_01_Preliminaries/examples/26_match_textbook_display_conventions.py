"""1.6 — Example 26: Match textbook display conventions."""

import numpy as np
import pandas as pd
pd.options.display.max_columns = 20
pd.options.display.max_rows = 20
pd.options.display.max_colwidth = 80
np.set_printoptions(precision=4, suppress=True)
a = np.array([1.123456789, 2.987654321])
print(a)
