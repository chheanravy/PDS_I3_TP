### Example 13 — Series and index alignment

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 13_series_and_index_alignment.py

~~~python
import pandas as pd
a = pd.Series([10, 20], index=["A", "B"])
b = pd.Series([30, 40], index=["B", "A"])
print(a + b)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
A    50
B    50
dtype: int64
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `a = pd.Series([10, 20], index=["A", "B"])`  
   **English:** Create Series a, assigning labels A and B.  
   **ខ្មែរ:** បង្កើត Series a ដោយផ្តល់ Label A និង B។

3. `b = pd.Series([30, 40], index=["B", "A"])`  
   **English:** Create Series b, with reversed label order.  
   **ខ្មែរ:** បង្កើត Series b ដែលមាន Label ផ្ទុយលំដាប់។

4. `print(a + b)`  
   **English:** Add by label: A is 10+40 and B is 20+30.  
   **ខ្មែរ:** បូកតាម Label ដូចគ្នា៖ A ស្មើ 10+40 ហើយ B ស្មើ 20+30។
