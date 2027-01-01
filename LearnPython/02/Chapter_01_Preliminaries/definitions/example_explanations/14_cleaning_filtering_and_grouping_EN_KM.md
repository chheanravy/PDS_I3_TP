### Example 14 — Cleaning, filtering and grouping

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 14_cleaning_filtering_and_grouping.py

~~~python
import pandas as pd
df = pd.DataFrame({"Class": ["A", "A", "B", "B"],
                   "Score": [80, 90, None, 100]})
print(df["Score"].isna())
clean = df.dropna(subset=["Score"])
print(clean[clean["Score"] >= 90])
print(clean.groupby("Class")["Score"].mean())
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
0    False
1    False
2     True
3    False
Name: Score, dtype: bool
  Class  Score
1     A   90.0
3     B  100.0
Class
A     85.0
B    100.0
Name: Score, dtype: float64
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `df = pd.DataFrame({"Class": ["A", "A", "B", "B"],`  
   **English:** Start a table with a class label per record.  
   **ខ្មែរ:** ចាប់ផ្តើមបង្កើតតារាងមានឈ្មោះថ្នាក់។

3. `"Score": [80, 90, None, 100]})`  
   **English:** Supply scores, including one missing value.  
   **ខ្មែរ:** ផ្តល់ពិន្ទុដែលមានតម្លៃបាត់មួយ។

4. `print(df["Score"].isna())`  
   **English:** Return a Boolean mask for missing scores.  
   **ខ្មែរ:** បង្ហាញ Boolean ដែលប្រាប់ថាតម្លៃណាបាត់។

5. `clean = df.dropna(subset=["Score"])`  
   **English:** Remove records with missing scores for this example.  
   **ខ្មែរ:** លុបកំណត់ត្រាដែលពិន្ទុបាត់សម្រាប់ឧទាហរណ៍នេះ។

6. `print(clean[clean["Score"] >= 90])`  
   **English:** Select records with score at least 90.  
   **ខ្មែរ:** ជ្រើសតែកំណត់ត្រាដែលពិន្ទុចាប់ពី 90 ឡើងទៅ។

7. `print(clean.groupby("Class")["Score"].mean())`  
   **English:** Group by class, then calculate mean scores.  
   **ខ្មែរ:** បែងចែកតាមថ្នាក់ រួចគណនាមធ្យមភាគពិន្ទុ។
