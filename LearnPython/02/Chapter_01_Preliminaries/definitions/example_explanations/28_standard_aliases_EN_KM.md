### Example 28 — Standard aliases

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 28_standard_aliases.py

~~~python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from importlib.util import find_spec
if find_spec("seaborn") is not None:
    import seaborn as sns
if find_spec("statsmodels") is not None:
    import statsmodels.api as sm
print(np.arange(5))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[0 1 2 3 4]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Use the conventional alias np.  
   **ខ្មែរ:** ប្រើឈ្មោះខ្លី np សម្រាប់ NumPy។

2. `import pandas as pd`  
   **English:** Use pd for pandas.  
   **ខ្មែរ:** ប្រើ pd សម្រាប់ pandas។

3. `import matplotlib.pyplot as plt`  
   **English:** Use plt for plotting.  
   **ខ្មែរ:** ប្រើ plt សម្រាប់ pyplot។

4. `from importlib.util import find_spec`  
   **English:** Import a package availability check.  
   **ខ្មែរ:** នាំចូលឧបករណ៍ពិនិត្យ Package។

5. `if find_spec("seaborn") is not None:`  
   **English:** Check for optional seaborn.  
   **ខ្មែរ:** ពិនិត្យថាមាន seaborn។

6. `import seaborn as sns`  
   **English:** Use sns as its conventional alias.  
   **ខ្មែរ:** ប្រើ sns ជាឈ្មោះខ្លី។

7. `if find_spec("statsmodels") is not None:`  
   **English:** Check for optional statsmodels.  
   **ខ្មែរ:** ពិនិត្យថាមាន statsmodels។

8. `import statsmodels.api as sm`  
   **English:** Use sm for its main modeling API.  
   **ខ្មែរ:** ប្រើ sm សម្រាប់ API នៃ statsmodels។

9. `print(np.arange(5))`  
   **English:** Create and print integers 0 to 4.  
   **ខ្មែរ:** បង្កើត និងបង្ហាញចំនួនពី 0 ដល់ 4។

**Note / ចំណាំ**
Prefer explicit aliases instead of wildcard imports.
គួរប្រើ Alias ដែលច្បាស់លាស់ ជំនួសការនាំចូលដោយ wildcard។
