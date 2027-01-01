### Exercise 06 — Join related tables

**Problem:** Join student names and scores using ID; IDs in scores are in a different order.

**ប្រធានលំហាត់៖** ភ្ជាប់តារាងឈ្មោះសិស្ស និងពិន្ទុតាម ID ដោយ ID ក្នុងតារាងពិន្ទុមានលំដាប់ខុសគ្នា។

**Solution reasoning:** Merge by ID, not row index. Expected Dara=95 and Sokha=81.

**គំនិតដំណោះស្រាយ៖** Merge តាម ID មិនមែនលំដាប់ជួរដេក។ Dara=95 និង Sokha=81។

**Python file / ឯកសារកូដ៖** 06_join_related_tables.py

~~~python
import pandas as pd
names = pd.DataFrame({"ID": [1, 2], "Name": ["Dara", "Sokha"]})
scores = pd.DataFrame({"ID": [2, 1], "Score": [81, 95]})
merged = names.merge(scores, on="ID", validate="one_to_one")
print(merged)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
ID   Name  Score
0   1   Dara     95
1   2  Sokha     81
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import table tools.  
   **ខ្មែរ:** នាំចូល pandas។

2. `names = pd.DataFrame({"ID": [1, 2], "Name": ["Dara", "Sokha"]})`  
   **English:** Build name records.  
   **ខ្មែរ:** បង្កើតតារាងឈ្មោះ។

3. `scores = pd.DataFrame({"ID": [2, 1], "Score": [81, 95]})`  
   **English:** Build score records in another order.  
   **ខ្មែរ:** បង្កើតតារាងពិន្ទុដែលមានលំដាប់ផ្សេង។

4. `merged = names.merge(scores, on="ID", validate="one_to_one")`  
   **English:** Join matching unique IDs.  
   **ខ្មែរ:** ភ្ជាប់តាម ID ដែលត្រូវគ្នា។

5. `print(merged)`  
   **English:** Show the combined table.  
   **ខ្មែរ:** បង្ហាញតារាងបញ្ចូលគ្នា។
