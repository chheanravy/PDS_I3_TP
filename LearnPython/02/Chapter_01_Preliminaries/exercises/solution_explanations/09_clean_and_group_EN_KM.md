### Exercise 09 — Clean and group

**Problem:** For classes A,A,B,B with scores [70,None,90,80], drop missing scores and compute class means.

**ប្រធានលំហាត់៖** ចំពោះថ្នាក់ A,A,B,B និងពិន្ទុ [70,None,90,80] លុបពិន្ទុបាត់ ហើយគណនាមធ្យមភាគតាមថ្នាក់។

**Solution reasoning:** One missing record is removed; A=70 and B=(90+80)/2=85.

**គំនិតដំណោះស្រាយ៖** លុបកំណត់ត្រាបាត់មួយ; A=70 និង B=(90+80)/2=85។

**Python file / ឯកសារកូដ៖** 09_clean_and_group.py

~~~python
import pandas as pd
df = pd.DataFrame({"Class": ["A", "A", "B", "B"], "Score": [70, None, 90, 80]})
print("Missing:", df["Score"].isna().sum())
clean = df.dropna(subset=["Score"])
print(clean.groupby("Class")["Score"].mean())
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Missing: 1
Class
A    70.0
B    85.0
Name: Score, dtype: float64
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `df = pd.DataFrame({"Class": ["A", "A", "B", "B"], "Score": [70, None, 90, 80]})`  
   **English:** Create the table.  
   **ខ្មែរ:** បង្កើតតារាង។

3. `print("Missing:", df["Score"].isna().sum())`  
   **English:** Count missing scores.  
   **ខ្មែរ:** រាប់ពិន្ទុបាត់។

4. `clean = df.dropna(subset=["Score"])`  
   **English:** Remove only rows with missing Score.  
   **ខ្មែរ:** លុបតែជួរដេកដែល Score បាត់។

5. `print(clean.groupby("Class")["Score"].mean())`  
   **English:** Group by class and average.  
   **ខ្មែរ:** បែងក្រុមតាមថ្នាក់ ហើយគណនាមធ្យមភាគ។
