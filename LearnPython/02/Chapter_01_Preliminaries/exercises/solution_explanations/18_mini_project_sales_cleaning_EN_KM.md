### Exercise 18 — Mini-project: sales cleaning

**Problem:** Read the small sales CSV, remove exact duplicates and missing quantities, compute revenue = quantity×price, total and category revenues.

**ប្រធានលំហាត់៖** អាន CSV ការលក់តូច លុបជួរដេកស្ទួន និង Quantity បាត់ គណនា Revenue=Quantity×Price សរុប និងតាមប្រភេទ។

**Solution reasoning:** The retained rows give Food=2×5+3×5=25, Books=1×12=12, total=37. Treat missing quantity as unknown, not zero.

**គំនិតដំណោះស្រាយ៖** ជួរដេកនៅសល់ Food=2×5+3×5=25, Books=1×12=12, សរុប=37។ Quantity បាត់មានន័យថាមិនដឹង មិនមែនសូន្យ។

**Python file / ឯកសារកូដ៖** 18_mini_project_sales_cleaning.py

~~~python
import pandas as pd
from io import StringIO
csv = "ID,Category,Quantity,Price\n1,Food,2,5\n2,Books,1,12\n2,Books,1,12\n3,Food,3,5\n4,Books,,8\n"
df = pd.read_csv(StringIO(csv))
clean = df.drop_duplicates().dropna(subset=["Quantity"]).copy()
clean["Revenue"] = clean["Quantity"] * clean["Price"]
print(clean.to_string(index=False))
print("Total:", clean["Revenue"].sum())
print(clean.groupby("Category")["Revenue"].sum())
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
ID Category  Quantity  Price  Revenue
  1     Food       2.0      5     10.0
  2    Books       1.0     12     12.0
  3     Food       3.0      5     15.0
Total: 37.0
Category
Books    12.0
Food     25.0
Name: Revenue, dtype: float64
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `from io import StringIO`  
   **English:** Use in-memory CSV so the notebook is self-contained.  
   **ខ្មែរ:** ប្រើ CSV ក្នុង Memory ដើម្បី Notebook ដំណើរការឯករាជ្យ។

3. `csv = "ID,Category,Quantity,Price\n1,Food,2,5\n2,Books,1,12\n2,Books,1,12\n3,Food,3,5\n4,Books,,8\n"`  
   **English:** Define the same sample data as data/sales.csv.  
   **ខ្មែរ:** កំណត់ទិន្នន័យដូច data/sales.csv។

4. `df = pd.read_csv(StringIO(csv))`  
   **English:** Parse CSV into a table.  
   **ខ្មែរ:** អាន CSV ទៅតារាង។

5. `clean = df.drop_duplicates().dropna(subset=["Quantity"]).copy()`  
   **English:** Remove duplicates and missing quantities; copy the result.  
   **ខ្មែរ:** លុបជួរស្ទួន និង Quantity បាត់ រួច Copy លទ្ធផល។

6. `clean["Revenue"] = clean["Quantity"] * clean["Price"]`  
   **English:** Calculate revenue for each retained row.  
   **ខ្មែរ:** គណនា Revenue តាមជួរដេក។

7. `print(clean.to_string(index=False))`  
   **English:** Show cleaned data.  
   **ខ្មែរ:** បង្ហាញទិន្នន័យស្អាត។

8. `print("Total:", clean["Revenue"].sum())`  
   **English:** Sum revenue.  
   **ខ្មែរ:** គណនា Revenue សរុប។

9. `print(clean.groupby("Category")["Revenue"].sum())`  
   **English:** Aggregate revenue by category.  
   **ខ្មែរ:** សរុប Revenue តាមប្រភេទ។
