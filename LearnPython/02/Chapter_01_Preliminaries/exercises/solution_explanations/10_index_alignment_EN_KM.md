### Exercise 10 — Index alignment

**Problem:** Add Series with A=10,B=20 and B=100,A=200. Explain why order is unimportant.

**ប្រធានលំហាត់៖** បូក Series A=10,B=20 និង B=100,A=200។ ពន្យល់ហេតុអ្វីលំដាប់មិនសំខាន់។

**Solution reasoning:** Pandas matches labels: A=210 and B=120.

**គំនិតដំណោះស្រាយ៖** pandas ផ្គូផ្គងតាម Label៖ A=210 និង B=120។

**Python file / ឯកសារកូដ៖** 10_index_alignment.py

~~~python
import pandas as pd
a = pd.Series([10, 20], index=["A", "B"])
b = pd.Series([100, 200], index=["B", "A"])
print(a + b)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
A    210
B    120
dtype: int64
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `a = pd.Series([10, 20], index=["A", "B"])`  
   **English:** Create the first labeled series.  
   **ខ្មែរ:** បង្កើត Series ដំបូងមាន Label។

3. `b = pd.Series([100, 200], index=["B", "A"])`  
   **English:** Create the second series with reversed labels.  
   **ខ្មែរ:** បង្កើត Series ទីពីរដែល Label បញ្ច្រាស។

4. `print(a + b)`  
   **English:** Add using index alignment.  
   **ខ្មែរ:** បូកដោយផ្គូផ្គង Index។
