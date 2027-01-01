### Example 02 — Create a DataFrame

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 02_create_a_dataframe.py

~~~python
import pandas as pd
data = {"Name": ["Dara", "Sokha", "Bopha"],
        "Age": [20, 21, 19],
        "Score": [85.5, 90.0, 95.5]}
df = pd.DataFrame(data)
print(df)
print(df.shape)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Name  Age  Score
0   Dara   20   85.5
1  Sokha   21   90.0
2  Bopha   19   95.5
(3, 3)
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas with the alias pd.  
   **ខ្មែរ:** នាំចូល pandas ហើយកំណត់ឈ្មោះខ្លី pd។

2. `data = {"Name": ["Dara", "Sokha", "Bopha"],`  
   **English:** Start a dictionary: Name contains text values.  
   **ខ្មែរ:** ចាប់ផ្តើម Dictionary ដោយ Name ផ្ទុកឈ្មោះ។

3. `"Age": [20, 21, 19],`  
   **English:** Age stores integer values.  
   **ខ្មែរ:** Age ផ្ទុកអាយុជាចំនួនគត់។

4. `"Score": [85.5, 90.0, 95.5]}`  
   **English:** Score stores decimal values; close the dictionary.  
   **ខ្មែរ:** Score ផ្ទុកពិន្ទុទសភាគ ហើយបិទ Dictionary។

5. `df = pd.DataFrame(data)`  
   **English:** Convert the dictionary to a table.  
   **ខ្មែរ:** បម្លែង Dictionary ទៅជាតារាង DataFrame។

6. `print(df)`  
   **English:** Show the table and its row index.  
   **ខ្មែរ:** បង្ហាញតារាង និងលេខ Index ជួរដេក។

7. `print(df.shape)`  
   **English:** Report the pair (number of rows, number of columns).  
   **ខ្មែរ:** បង្ហាញចំនួនជួរដេក និងជួរឈរ។
