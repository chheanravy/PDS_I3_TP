### Example 26 — Match textbook display conventions

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 26_match_textbook_display_conventions.py

~~~python
import numpy as np
import pandas as pd
pd.options.display.max_columns = 20
pd.options.display.max_rows = 20
pd.options.display.max_colwidth = 80
np.set_printoptions(precision=4, suppress=True)
a = np.array([1.123456789, 2.987654321])
print(a)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[1.1235 2.9877]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

3. `pd.options.display.max_columns = 20`  
   **English:** Allow up to 20 displayed columns before truncation.  
   **ខ្មែរ:** កំណត់ជួរឈរបង្ហាញរហូតដល់ 20 មុនកាត់ខ្លី។

4. `pd.options.display.max_rows = 20`  
   **English:** Allow up to 20 displayed rows before truncation.  
   **ខ្មែរ:** កំណត់ជួរដេកបង្ហាញរហូតដល់ 20 មុនកាត់ខ្លី។

5. `pd.options.display.max_colwidth = 80`  
   **English:** Set the maximum displayed column text width.  
   **ខ្មែរ:** កំណត់ទទឹងអត្ថបទបង្ហាញក្នុងជួរឈររហូតដល់ 80។

6. `np.set_printoptions(precision=4, suppress=True)`  
   **English:** Set display precision and suppress scientific notation for small numbers where applicable.  
   **ខ្មែរ:** កំណត់ភាពលម្អិតក្នុងការបង្ហាញលេខ និងជៀសវាង Scientific Notation តាមការកំណត់។

7. `a = np.array([1.123456789, 2.987654321])`  
   **English:** Create an array containing high-precision values.  
   **ខ្មែរ:** បង្កើតអារេដែលមានតម្លៃទសភាគច្រើនខ្ទង់។

8. `print(a)`  
   **English:** Print using the changed display options; underlying values remain unchanged.  
   **ខ្មែរ:** បង្ហាញតាមការកំណត់ថ្មី ប៉ុន្តែតម្លៃក្នុង Memory មិនបានប្តូរ។
