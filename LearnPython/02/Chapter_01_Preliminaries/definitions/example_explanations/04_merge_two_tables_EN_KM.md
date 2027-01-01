### Example 04 — Merge two tables

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 04_merge_two_tables.py

~~~python
import pandas as pd
students = pd.DataFrame({"ID": [101, 102], "Name": ["Dara", "Sokha"]})
scores = pd.DataFrame({"ID": [101, 102], "Score": [85, 90]})
result = pd.merge(students, scores, on="ID")
print(result)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
ID   Name  Score
0  101   Dara     85
1  102  Sokha     90
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `students = pd.DataFrame({"ID": [101, 102], "Name": ["Dara", "Sokha"]})`  
   **English:** Create the student table.  
   **ខ្មែរ:** បង្កើតតារាងសិស្សដែលមាន ID និងឈ្មោះ។

3. `scores = pd.DataFrame({"ID": [101, 102], "Score": [85, 90]})`  
   **English:** Create the scores table.  
   **ខ្មែរ:** បង្កើតតារាងពិន្ទុដែលមាន ID ដូចគ្នា។

4. `result = pd.merge(students, scores, on="ID")`  
   **English:** Perform an inner merge on ID by default.  
   **ខ្មែរ:** ភ្ជាប់តារាងទាំងពីរតាម ID ដោយយកតែ Key ដែលមានក្នុងតារាងទាំងពីរ។

5. `print(result)`  
   **English:** Print the combined table.  
   **ខ្មែរ:** បង្ហាញតារាងដែលបានភ្ជាប់។
