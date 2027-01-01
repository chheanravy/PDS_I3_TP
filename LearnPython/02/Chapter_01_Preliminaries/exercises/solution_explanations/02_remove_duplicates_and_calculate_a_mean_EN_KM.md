### Exercise 02 — Remove duplicates and calculate a mean

**Problem:** Remove duplicates and missing values from [80, 90, 80, None], then calculate the mean.

**ប្រធានលំហាត់៖** លុបតម្លៃស្ទួន និងតម្លៃបាត់ពី [80, 90, 80, None] រួចគណនាមធ្យមភាគ។

**Solution reasoning:** Only 80 and 90 remain. Their mean is 85. Deduplication of values is appropriate here because the question explicitly asks for it.

**គំនិតដំណោះស្រាយ៖** នៅសល់ 80 និង 90។ មធ្យមភាគ = 85។ ការលុបតម្លៃស្ទួនសមស្របនៅទីនេះ ព្រោះសំណួរបានកំណត់។

**Python file / ឯកសារកូដ៖** 02_remove_duplicates_and_calculate_a_mean.py

~~~python
import pandas as pd
df = pd.DataFrame({"Score": [80, 90, 80, None]})
clean = df.drop_duplicates().dropna()
print(clean["Score"].mean())
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
85.0
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `df = pd.DataFrame({"Score": [80, 90, 80, None]})`  
   **English:** Create an example table with one duplicate and one missing value.  
   **ខ្មែរ:** បង្កើតតារាងពិន្ទុដែលមានតម្លៃស្ទួន និងបាត់មួយ។

3. `clean = df.drop_duplicates().dropna()`  
   **English:** Assume duplicate scores are duplicate records for this exercise; remove them and missing data.  
   **ខ្មែរ:** សន្មត់ថាពិន្ទុស្ទួនគឺជាកំណត់ត្រាស្ទួនសម្រាប់លំហាត់នេះ រួចលុបវា និងទិន្នន័យបាត់។

4. `print(clean["Score"].mean())`  
   **English:** Calculate the mean of 80 and 90.  
   **ខ្មែរ:** គណនាមធ្យមពិន្ទុ 80 និង 90។
