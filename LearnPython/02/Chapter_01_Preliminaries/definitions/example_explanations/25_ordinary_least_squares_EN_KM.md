### Example 25 — Ordinary least squares

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 25_ordinary_least_squares.py

~~~python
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
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
NumPy fallback: [38.5 10.5]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas for tabular data.  
   **ខ្មែរ:** នាំចូល pandas សម្រាប់តារាង។

2. `import numpy as np`  
   **English:** Import NumPy for the numerical fallback.  
   **ខ្មែរ:** នាំចូល NumPy សម្រាប់វិធីគណនាជំនួស។

3. `from importlib.util import find_spec`  
   **English:** Import a module-availability checker.  
   **ខ្មែរ:** នាំចូលឧបករណ៍ពិនិត្យ Package។

4. `df = pd.DataFrame({"hours": [1, 2, 3, 4, 5],`  
   **English:** Start the table with study hours.  
   **ខ្មែរ:** បង្កើតតារាងម៉ោងរៀន។

5. `"score": [48, 61, 69, 82, 90]})`  
   **English:** Add observed scores.  
   **ខ្មែរ:** បន្ថែមពិន្ទុសង្កេត។

6. `if find_spec("statsmodels") is not None:`  
   **English:** Select statsmodels when installed.  
   **ខ្មែរ:** ជ្រើស statsmodels បើបានដំឡើង។

7. `import statsmodels.formula.api as smf`  
   **English:** Import its formula interface.  
   **ខ្មែរ:** នាំចូល API សម្រាប់ Formula។

8. `model = smf.ols("score ~ hours", data=df).fit()`  
   **English:** Fit score as a linear function of hours.  
   **ខ្មែរ:** Fit គំរូតម្រែតម្រង់ពិន្ទុលើម៉ោងរៀន។

9. `print(model.params)`  
   **English:** Report the estimated coefficients.  
   **ខ្មែរ:** បង្ហាញមេគុណប៉ាន់ស្មាន។

10. `else:`  
   **English:** Otherwise use a numerical least-squares calculation.  
   **ខ្មែរ:** បើគ្មាន ប្រើវិធី Least Squares ជំនួស។

11. `X = np.column_stack([np.ones(len(df)), df["hours"]])`  
   **English:** Form a design matrix with a constant and hours.  
   **ខ្មែរ:** បង្កើតម៉ាទ្រីសដែលមានជួរឈរថេរ និងម៉ោងរៀន។

12. `intercept, slope = np.linalg.lstsq(X, df["score"], rcond=None)[0]`  
   **English:** Solve for intercept and slope.  
   **ខ្មែរ:** រក Intercept និង Slope។

13. `print("NumPy fallback:", np.round([intercept, slope], 4))`  
   **English:** Report the two coefficients, not inference statistics.  
   **ខ្មែរ:** បង្ហាញមេគុណពីរ មិនមែនស្ថិតិសន្និដ្ឋានទេ។

**Note / ចំណាំ**
The statsmodels path supplies a fitted model; the fallback checks coefficients only (38.5, 10.5).
វិធី statsmodels ផ្តល់ Model ពេញលេញ។ វិធីជំនួសផ្ទៀងផ្ទាត់តែមេគុណ (38.5, 10.5) ប៉ុណ្ណោះ។
