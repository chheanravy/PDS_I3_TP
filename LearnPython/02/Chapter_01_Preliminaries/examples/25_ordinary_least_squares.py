"""1.3.7 — Example 25: Ordinary least squares."""

import pandas as pd
import numpy as np
from importlib.util import find_spec
df = pd.DataFrame({"hours": [1, 2, 3, 4, 5],
                   "score": [48, 61, 69, 82, 90]})
if find_spec("statsmodels") is not None:
    import statsmodels.formula.api as smf
    model = smf.ols("score ~ hours", data=df).fit()
    print(model.params)
else:
    X = np.column_stack([np.ones(len(df)), df["hours"]])
    intercept, slope = np.linalg.lstsq(X, df["score"], rcond=None)[0]
    print("NumPy fallback:", np.round([intercept, slope], 4))
