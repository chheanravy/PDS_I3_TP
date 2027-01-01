# Chapter 1 — 20 conceptual questions and 18 solved coding exercises

# Conceptual review: 20 questions and answers
## សំណួររំឭកទ្រឹស្តី ២០ ជាមួយចម្លើយ

### Q01. What is the primary focus of the book?
តើសៀវភៅផ្តោតសំខាន់លើអ្វី?

**Answer:** Python programming and data-analysis tools.

**ចម្លើយ៖** Python Programming និងឧបករណ៍វិភាគទិន្នន័យ។

### Q02. Give one example of structured data.
ឱ្យឧទាហរណ៍ទិន្នន័យមានរចនាសម្ព័ន្ធមួយ។

**Answer:** A CSV table.

**ចម្លើយ៖** តារាង CSV។

### Q03. What is data wrangling?
តើ Data Wrangling ជាអ្វី?

**Answer:** Preparing and transforming data for analysis.

**ចម្លើយ៖** រៀបចំ និងបម្លែងទិន្នន័យសម្រាប់វិភាគ។

### Q04. What does Python as glue mean?
តើ Python as Glue មានន័យអ្វី?

**Answer:** Connecting software components, including native libraries.

**ចម្លើយ៖** ភ្ជាប់ផ្នែកកម្មវិធី និង Libraries Native។

### Q05. What is the two-language problem?
តើបញ្ហាភាសាពីរមានន័យដូចម្តេច?

**Answer:** Using separate research and production languages, requiring translation.

**ចម្លើយ៖** ប្រើភាសាផ្សេងគ្នាសម្រាប់ស្រាវជ្រាវ និង Production ដែលត្រូវសរសេរកូដឡើងវិញ។

### Q06. How can the GIL limit CPU-bound threading?
តើ GIL អាចកំណត់ CPU-bound Threading ដូចម្តេច?

**Answer:** Traditional GIL-enabled CPython runs Python bytecode in only one thread at a time per interpreter.

**ចម្លើយ៖** CPython ដែលប្រើ GIL ដំណើរការ Bytecode ក្នុង Thread មួយក្នុងពេលតែមួយ។

### Q07. Which library provides ndarray?
តើ Library ណាផ្តល់ ndarray?

**Answer:** NumPy.

**ចម្លើយ៖** NumPy។

### Q08. What is the shape of an array with 2 rows and 3 columns?
តើអារេជួរដេកពីរ ជួរឈរបី មាន Shape ប៉ុន្មាន?

**Answer:** (2, 3).

**ចម្លើយ៖** ទំហំគឺ (2, 3)។

### Q09. Which pandas object is one-dimensional?
តើ Object ណារបស់ pandas មានវិមាត្រមួយ?

**Answer:** Series.

**ចម្លើយ៖** Series។

### Q10. What does alignment use?
តើ Data Alignment ប្រើអ្វី?

**Answer:** Index labels.

**ចម្លើយ៖** ឈ្មោះ Index។

### Q11. Which tool creates plots?
តើឧបករណ៍ណាគូសក្រាប?

**Answer:** Matplotlib.

**ចម្លើយ៖** Matplotlib។

### Q12. Which plot displays numerical frequencies?
តើក្រាបណាបង្ហាញប្រេកង់ទិន្នន័យលេខ?

**Answer:** Histogram.

**ចម្លើយ៖** Histogram។

### Q13. Which SciPy module integrates functions?
តើ Module ណាគណនាអាំងតេក្រាល?

**Answer:** scipy.integrate.

**ចម្លើយ៖** scipy.integrate។

### Q14. What predicts categories?
តើវិធីណាព្យាករណ៍ប្រភេទ?

**Answer:** Classification.

**ចម្លើយ៖** Classification។

### Q15. What groups unlabeled data?
តើវិធីណាបែងចែកទិន្នន័យគ្មាន Label?

**Answer:** Clustering.

**ចម្លើយ៖** Clustering។

### Q16. Which library focuses on statistical inference?
តើ Library ណាផ្តោតលើការសន្និដ្ឋានស្ថិតិ?

**Answer:** statsmodels.

**ចម្លើយ៖** statsmodels។

### Q17. How do you activate a conda environment?
តើចូល Conda Environment ដូចម្តេច?

**Answer:** conda activate pydata-book.

**ចម្លើយ៖** ប្រើ conda activate pydata-book។

### Q18. What file extension does Jupyter Notebook use?
តើ File Extension របស់ Notebook ជាអ្វី?

**Answer:** .ipynb.

**ចម្លើយ៖** ប្រើ .ipynb។

### Q19. What is the standard alias for pandas?
តើឈ្មោះខ្លីស្តង់ដាររបស់ pandas ជាអ្វី?

**Answer:** pd.

**ចម្លើយ៖** pd។

### Q20. Which method trains a scikit-learn model?
តើ Method ណាបង្រៀន Model?

**Answer:** fit().

**ចម្លើយ៖** fit()។



### Exercise 01 — Compute mean, range and population variance

**Problem:** For [70, 80, 90], calculate the mean, range and population variance.

**ប្រធានលំហាត់៖** ចំពោះ [70, 80, 90] គណនាមធ្យមភាគ ដែនទិន្នន័យ និងវ៉ារ្យង់ប្រជាជន។

**Solution reasoning:** Mean = 240/3 = 80; range = 90−70 = 20; population variance = (100+0+100)/3 ≈ 66.67.

**គំនិតដំណោះស្រាយ៖** មធ្យមភាគ = 240/3 = 80; Range = 90−70 = 20; Variance = (100+0+100)/3 ≈ 66.67។

```python
import numpy as np
x = np.array([70, 80, 90])
print(np.mean(x))
print(np.max(x) - np.min(x))
print(round(np.var(x), 2))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
80.0
20
66.67
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `x = np.array([70, 80, 90])`  
   **English:** Create three marks.  
   **ខ្មែរ:** បង្កើតអារេពិន្ទុបី។

3. `print(np.mean(x))`  
   **English:** Compute the arithmetic mean.  
   **ខ្មែរ:** គណនាមធ្យមភាគ។

4. `print(np.max(x) - np.min(x))`  
   **English:** Subtract the minimum from the maximum.  
   **ខ្មែរ:** ដកពិន្ទុទាបបំផុតពីពិន្ទុខ្ពស់បំផុត។

5. `print(round(np.var(x), 2))`  
   **English:** Calculate population variance and round to two decimals.  
   **ខ្មែរ:** គណនាវ៉ារ្យ៉ង់សាកល ហើយបង្គត់ពីរខ្ទង់។


### Exercise 02 — Remove duplicates and calculate a mean

**Problem:** Remove duplicates and missing values from [80, 90, 80, None], then calculate the mean.

**ប្រធានលំហាត់៖** លុបតម្លៃស្ទួន និងតម្លៃបាត់ពី [80, 90, 80, None] រួចគណនាមធ្យមភាគ។

**Solution reasoning:** Only 80 and 90 remain. Their mean is 85. Deduplication of values is appropriate here because the question explicitly asks for it.

**គំនិតដំណោះស្រាយ៖** នៅសល់ 80 និង 90។ មធ្យមភាគ = 85។ ការលុបតម្លៃស្ទួនសមស្របនៅទីនេះ ព្រោះសំណួរបានកំណត់។

```python
import pandas as pd
df = pd.DataFrame({"Score": [80, 90, 80, None]})
clean = df.drop_duplicates().dropna()
print(clean["Score"].mean())
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
85.0
```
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


### Exercise 03 — List summary

**Problem:** Analyze scores [75, 88, 92, 65, 80]: count, mean, maximum and minimum.

**ប្រធានលំហាត់៖** វិភាគពិន្ទុ [75, 88, 92, 65, 80] រកចំនួន មធ្យមភាគ អតិបរមា និងអប្បបរមា។

**Solution reasoning:** Sum the five scores and divide by 5; use max/min to identify extremes.

**គំនិតដំណោះស្រាយ៖** បូកពិន្ទុទាំងប្រាំចែកនឹង 5; ប្រើ max/min រកតម្លៃខ្ពស់ និងទាប។

```python
scores = [75, 88, 92, 65, 80]
print("Count:", len(scores))
print("Mean:", sum(scores) / len(scores))
print("Max/min:", max(scores), min(scores))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Count: 5
Mean: 80.0
Max/min: 92 65
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `scores = [75, 88, 92, 65, 80]`  
   **English:** Store five scores.  
   **ខ្មែរ:** រក្សាទុកពិន្ទុប្រាំ។

2. `print("Count:", len(scores))`  
   **English:** Count list items.  
   **ខ្មែរ:** រាប់ចំនួនធាតុ។

3. `print("Mean:", sum(scores) / len(scores))`  
   **English:** Divide the sum by the count.  
   **ខ្មែរ:** បូកតម្លៃ រួចចែកនឹងចំនួន។

4. `print("Max/min:", max(scores), min(scores))`  
   **English:** Print largest and smallest values.  
   **ខ្មែរ:** បង្ហាញតម្លៃធំបំផុត និងតូចបំផុត។


### Exercise 04 — Array dimensions

**Problem:** Create a 2×3 array with values 1 to 6, report ndim, shape and size.

**ប្រធានលំហាត់៖** បង្កើត Array 2×3 មានតម្លៃពី 1 ដល់ 6 រក ndim, shape និង size។

**Solution reasoning:** Two axes; shape (2,3); six elements.

**គំនិតដំណោះស្រាយ៖** មានអ័ក្សពីរ Shape (2,3) និងធាតុប្រាំមួយ។

```python
import numpy as np
a = np.arange(1, 7).reshape(2, 3)
print(a)
print(a.ndim, a.shape, a.size)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[[1 2 3]
 [4 5 6]]
2 (2, 3) 6
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `a = np.arange(1, 7).reshape(2, 3)`  
   **English:** Create six values and reshape.  
   **ខ្មែរ:** បង្កើតតម្លៃប្រាំមួយ រួចបម្លែងទម្រង់។

3. `print(a)`  
   **English:** Display the matrix.  
   **ខ្មែរ:** បង្ហាញ Matrix។

4. `print(a.ndim, a.shape, a.size)`  
   **English:** Report its properties.  
   **ខ្មែរ:** បង្ហាញលក្ខណៈរបស់ Array។


### Exercise 05 — Element-wise versus matrix product

**Problem:** For A=[[1,2],[3,4]] and B=[[2,0],[1,2]], calculate A*B and A@B.

**ប្រធានលំហាត់៖** ចំពោះ A និង B ខាងលើ គណនា A*B និង A@B។

**Solution reasoning:** Element-wise multiplies same-position entries; matrix product uses row-by-column dot products.

**គំនិតដំណោះស្រាយ៖** គុណធាតុជាគូតាមទីតាំង; Matrix Product ប្រើផលបូកគុណជួរដេក និងជួរឈរ។

```python
import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 2]])
print("Element-wise:", A * B, sep="\n")
print("Matrix product:", A @ B, sep="\n")
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Element-wise:
[[2 0]
 [3 8]]
Matrix product:
[[ 4  4]
 [10  8]]
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import array tools.  
   **ខ្មែរ:** នាំចូលឧបករណ៍ Array។

2. `A = np.array([[1, 2], [3, 4]])`  
   **English:** Define matrix A.  
   **ខ្មែរ:** កំណត់ Matrix A។

3. `B = np.array([[2, 0], [1, 2]])`  
   **English:** Define matrix B.  
   **ខ្មែរ:** កំណត់ Matrix B។

4. `print("Element-wise:", A * B, sep="\n")`  
   **English:** Multiply matching entries.  
   **ខ្មែរ:** គុណធាតុតាមទីតាំង។

5. `print("Matrix product:", A @ B, sep="\n")`  
   **English:** Calculate matrix multiplication.  
   **ខ្មែរ:** គណនាផលគុណ Matrix។


### Exercise 06 — Join related tables

**Problem:** Join student names and scores using ID; IDs in scores are in a different order.

**ប្រធានលំហាត់៖** ភ្ជាប់តារាងឈ្មោះសិស្ស និងពិន្ទុតាម ID ដោយ ID ក្នុងតារាងពិន្ទុមានលំដាប់ខុសគ្នា។

**Solution reasoning:** Merge by ID, not row index. Expected Dara=95 and Sokha=81.

**គំនិតដំណោះស្រាយ៖** Merge តាម ID មិនមែនលំដាប់ជួរដេក។ Dara=95 និង Sokha=81។

```python
import pandas as pd
names = pd.DataFrame({"ID": [1, 2], "Name": ["Dara", "Sokha"]})
scores = pd.DataFrame({"ID": [2, 1], "Score": [81, 95]})
merged = names.merge(scores, on="ID", validate="one_to_one")
print(merged)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
ID   Name  Score
0   1   Dara     95
1   2  Sokha     81
```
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


### Exercise 07 — Monthly time series

**Problem:** Create January–April monthly sales [100, 140, 120, 160]; find total and maximum month.

**ប្រធានលំហាត់៖** បង្កើត Time Series ការលក់ខែមករាដល់មេសា [100, 140, 120, 160] រកផលបូក និងខែដែលលក់ច្រើនបំផុត។

**Solution reasoning:** Index sales by month; total is 520 and April has the maximum.

**គំនិតដំណោះស្រាយ៖** កំណត់ Index តាមខែ; សរុប 520 ហើយខែមេសាខ្ពស់បំផុត។

```python
import pandas as pd
months = pd.date_range("2026-01-01", periods=4, freq="MS")
sales = pd.Series([100, 140, 120, 160], index=months)
print("Total:", sales.sum())
print("Maximum month:", sales.idxmax().strftime("%Y-%m"))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Total: 520
Maximum month: 2026-04
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `months = pd.date_range("2026-01-01", periods=4, freq="MS")`  
   **English:** Generate four month-start dates.  
   **ខ្មែរ:** បង្កើតកាលបរិច្ឆេទដើមខែចំនួនបួន។

3. `sales = pd.Series([100, 140, 120, 160], index=months)`  
   **English:** Associate each sale with a date.  
   **ខ្មែរ:** ផ្គូផ្គងតម្លៃលក់នឹងកាលបរិច្ឆេទ។

4. `print("Total:", sales.sum())`  
   **English:** Sum all sales.  
   **ខ្មែរ:** បូកការលក់ទាំងអស់។

5. `print("Maximum month:", sales.idxmax().strftime("%Y-%m"))`  
   **English:** Find the date of the largest sale.  
   **ខ្មែរ:** រកខែដែលមានការលក់ធំបំផុត។


### Exercise 08 — Word frequencies

**Problem:** Count words in 'data python data analytics python data' and find the most common word.

**ប្រធានលំហាត់៖** រាប់ពាក្យក្នុង 'data python data analytics python data' និងរកពាក្យដែលច្រើនបំផុត។

**Solution reasoning:** Split the string on whitespace, count each word, then rank counts; data occurs three times.

**គំនិតដំណោះស្រាយ៖** បំបែក String តាមចន្លោះ រួចរាប់ពាក្យ។ data មានបីដង។

```python
from collections import Counter
text = "data python data analytics python data"
counts = Counter(text.split())
print(counts)
print("Most common:", counts.most_common(1))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Counter({'data': 3, 'python': 2, 'analytics': 1})
Most common: [('data', 3)]
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from collections import Counter`  
   **English:** Import Counter.  
   **ខ្មែរ:** នាំចូល Counter។

2. `text = "data python data analytics python data"`  
   **English:** Store a text sample.  
   **ខ្មែរ:** រក្សាទុកអត្ថបទគំរូ។

3. `counts = Counter(text.split())`  
   **English:** Split and count words.  
   **ខ្មែរ:** បំបែក និងរាប់ពាក្យ។

4. `print(counts)`  
   **English:** Show frequencies.  
   **ខ្មែរ:** បង្ហាញប្រេកង់។

5. `print("Most common:", counts.most_common(1))`  
   **English:** Show the largest count.  
   **ខ្មែរ:** បង្ហាញពាក្យដែលច្រើនបំផុត។


### Exercise 09 — Clean and group

**Problem:** For classes A,A,B,B with scores [70,None,90,80], drop missing scores and compute class means.

**ប្រធានលំហាត់៖** ចំពោះថ្នាក់ A,A,B,B និងពិន្ទុ [70,None,90,80] លុបពិន្ទុបាត់ ហើយគណនាមធ្យមភាគតាមថ្នាក់។

**Solution reasoning:** One missing record is removed; A=70 and B=(90+80)/2=85.

**គំនិតដំណោះស្រាយ៖** លុបកំណត់ត្រាបាត់មួយ; A=70 និង B=(90+80)/2=85។

```python
import pandas as pd
df = pd.DataFrame({"Class": ["A", "A", "B", "B"], "Score": [70, None, 90, 80]})
print("Missing:", df["Score"].isna().sum())
clean = df.dropna(subset=["Score"])
print(clean.groupby("Class")["Score"].mean())
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Missing: 1
Class
A    70.0
B    85.0
Name: Score, dtype: float64
```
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


### Exercise 10 — Index alignment

**Problem:** Add Series with A=10,B=20 and B=100,A=200. Explain why order is unimportant.

**ប្រធានលំហាត់៖** បូក Series A=10,B=20 និង B=100,A=200។ ពន្យល់ហេតុអ្វីលំដាប់មិនសំខាន់។

**Solution reasoning:** Pandas matches labels: A=210 and B=120.

**គំនិតដំណោះស្រាយ៖** pandas ផ្គូផ្គងតាម Label៖ A=210 និង B=120។

```python
import pandas as pd
a = pd.Series([10, 20], index=["A", "B"])
b = pd.Series([100, 200], index=["B", "A"])
print(a + b)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
A    210
B    120
dtype: int64
```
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


### Exercise 11 — Bar chart

**Problem:** Create a bar chart comparing scores Math=80, Physics=85, Python=95; include title and labels.

**ប្រធានលំហាត់៖** គូសក្រាបសសរប្រៀបធៀបពិន្ទុ Math=80, Physics=85, Python=95 មានចំណងជើង និងស្លាកអ័ក្ស។

**Solution reasoning:** Three categories require a bar chart. Python has the tallest bar.

**គំនិតដំណោះស្រាយ៖** ទិន្នន័យបីប្រភេទសមស្របនឹងក្រាបសសរ។ Python មានសសរខ្ពស់ជាងគេ។

```python
import matplotlib.pyplot as plt
subjects = ["Math", "Physics", "Python"]
scores = [80, 85, 95]
plt.figure(figsize=(6, 4))
plt.bar(subjects, scores, color=["#386cb0", "#48a9a6", "#e39d32"])
plt.title("Scores by subject")
plt.ylabel("Score")
plt.ylim(0, 100)
plt.tight_layout()
plt.show()
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[Figure displayed]
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import matplotlib.pyplot as plt`  
   **English:** Import pyplot.  
   **ខ្មែរ:** នាំចូល pyplot។

2. `subjects = ["Math", "Physics", "Python"]`  
   **English:** List the categories.  
   **ខ្មែរ:** កំណត់ប្រភេទមុខវិជ្ជា។

3. `scores = [80, 85, 95]`  
   **English:** List the scores.  
   **ខ្មែរ:** កំណត់ពិន្ទុ។

4. `plt.figure(figsize=(6, 4))`  
   **English:** Create a new figure.  
   **ខ្មែរ:** បង្កើត Figure ថ្មី។

5. `plt.bar(subjects, scores, color=["#386cb0", "#48a9a6", "#e39d32"])`  
   **English:** Draw colored bars.  
   **ខ្មែរ:** គូសសសរពណ៌។

6. `plt.title("Scores by subject")`  
   **English:** Set the title.  
   **ខ្មែរ:** ដាក់ចំណងជើង។

7. `plt.ylabel("Score")`  
   **English:** Label the y-axis.  
   **ខ្មែរ:** ដាក់ស្លាកអ័ក្សឈរ។

8. `plt.ylim(0, 100)`  
   **English:** Set limits to the score range.  
   **ខ្មែរ:** កំណត់ដែនពិន្ទុពី 0 ដល់ 100។

9. `plt.tight_layout()`  
   **English:** Improve spacing.  
   **ខ្មែរ:** កែចន្លោះក្រាប។

10. `plt.show()`  
   **English:** Display the figure.  
   **ខ្មែរ:** បង្ហាញក្រាប។


### Exercise 12 — Definite integral

**Problem:** Approximate the integral of 2x+1 on [0,3] using SciPy.

**ប្រធានលំហាត់៖** គណនាអាំងតេក្រាលនៃ 2x+1 ចន្លោះ [0,3] ដោយ SciPy។

**Solution reasoning:** The antiderivative is x²+x; evaluate at 3 and 0 to get 12.

**គំនិតដំណោះស្រាយ៖** ព្រីមីទីវគឺ x²+x; គណនាត្រឹម 3 និង 0 ទទួល 12។

```python
from scipy.integrate import quad
def f(x):
    return 2 * x + 1
area, error = quad(f, 0, 3)
print("Integral:", round(area, 4))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Integral: 12.0
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.integrate import quad`  
   **English:** Import the numerical integrator.  
   **ខ្មែរ:** នាំចូលឧបករណ៍អាំងតេក្រាល។

2. `def f(x):`  
   **English:** Define the function.  
   **ខ្មែរ:** កំណត់អនុគមន៍។

3. `return 2 * x + 1`  
   **English:** Return 2x+1.  
   **ខ្មែរ:** ត្រឡប់តម្លៃ 2x+1។

4. `area, error = quad(f, 0, 3)`  
   **English:** Integrate from 0 to 3; receive error estimate.  
   **ខ្មែរ:** គណនាពី 0 ដល់ 3 និងទទួលការប៉ាន់ស្មានកំហុស។

5. `print("Integral:", round(area, 4))`  
   **English:** Print the rounded integral.  
   **ខ្មែរ:** បង្ហាញលទ្ធផលបង្គត់។


### Exercise 13 — Solve equations

**Problem:** Solve x+y=7 and 2x−y=2 using SciPy; verify Ax=b.

**ប្រធានលំហាត់៖** ដោះស្រាយ x+y=7 និង 2x−y=2 ដោយ SciPy និងផ្ទៀងផ្ទាត់ Ax=b។

**Solution reasoning:** Adding equations gives 3x=9, so x=3 and y=4.

**គំនិតដំណោះស្រាយ៖** បូកសមីការទាំងពីរបាន 3x=9 ដូច្នេះ x=3 និង y=4។

```python
import numpy as np
from scipy.linalg import solve
A = np.array([[1, 1], [2, -1]])
b = np.array([7, 2])
x = solve(A, b)
print("Solution:", x)
print("Verified:", np.allclose(A @ x, b))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Solution: [3. 4.]
Verified: True
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import array tools.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `from scipy.linalg import solve`  
   **English:** Import linear system solver.  
   **ខ្មែរ:** នាំចូលឧបករណ៍ដោះស្រាយប្រព័ន្ធសមីការ។

3. `A = np.array([[1, 1], [2, -1]])`  
   **English:** Create coefficient matrix.  
   **ខ្មែរ:** បង្កើត Matrix មេគុណ។

4. `b = np.array([7, 2])`  
   **English:** Create right-hand vector.  
   **ខ្មែរ:** បង្កើត Vector ខាងស្តាំ។

5. `x = solve(A, b)`  
   **English:** Solve Ax=b.  
   **ខ្មែរ:** ដោះស្រាយ Ax=b។

6. `print("Solution:", x)`  
   **English:** Print x and y.  
   **ខ្មែរ:** បង្ហាញ x និង y។

7. `print("Verified:", np.allclose(A @ x, b))`  
   **English:** Verify the equations numerically.  
   **ខ្មែរ:** ផ្ទៀងផ្ទាត់សមីការជាលេខ។


### Exercise 14 — Classification

**Problem:** Train a decision tree on toy scores 20,40,60,90 with labels Fail,Fail,Pass,Pass; predict 75.

**ប្រធានលំហាត់៖** បង្រៀន Decision Tree លើពិន្ទុគំរូ 20,40,60,90 ជាមួយ Label Fail,Fail,Pass,Pass ហើយព្យាករណ៍ 75។

**Solution reasoning:** A threshold between 40 and 60 divides the training classes; 75 is Pass. This is not a validated model.

**គំនិតដំណោះស្រាយ៖** Threshold រវាង 40 និង 60 បំបែកក្រុម Training; 75 ជា Pass។ វាមិនមែន Model ដែលបានវាយតម្លៃពិតទេ។

```python
from sklearn.tree import DecisionTreeClassifier
X = [[20], [40], [60], [90]]
y = ["Fail", "Fail", "Pass", "Pass"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print(model.predict([[75]])[0])
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Pass
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.tree import DecisionTreeClassifier`  
   **English:** Import a classifier.  
   **ខ្មែរ:** នាំចូល Classifier។

2. `X = [[20], [40], [60], [90]]`  
   **English:** Create a feature matrix.  
   **ខ្មែរ:** បង្កើត Matrix Features។

3. `y = ["Fail", "Fail", "Pass", "Pass"]`  
   **English:** Create target labels.  
   **ខ្មែរ:** បង្កើត Label គោលដៅ។

4. `model = DecisionTreeClassifier(random_state=42)`  
   **English:** Instantiate a reproducible tree.  
   **ខ្មែរ:** បង្កើត Tree មាន Seed ថេរ។

5. `model.fit(X, y)`  
   **English:** Train using labeled examples.  
   **ខ្មែរ:** បង្រៀន Model ដោយទិន្នន័យមាន Label។

6. `print(model.predict([[75]])[0])`  
   **English:** Predict one new example.  
   **ខ្មែរ:** ព្យាករណ៍ទិន្នន័យថ្មីមួយ។


### Exercise 15 — Linear regression

**Problem:** Fit hours [1,2,3,4] to scores [50,60,70,80] and predict hour 5.

**ប្រធានលំហាត់៖** Fit ម៉ោងរៀន [1,2,3,4] ទៅពិន្ទុ [50,60,70,80] ហើយព្យាករណ៍ម៉ោងទី 5។

**Solution reasoning:** The exact fitted line is score=40+10×hours, giving 90 at hour 5.

**គំនិតដំណោះស្រាយ៖** បន្ទាត់គំរូ score=40+10×hours ដូច្នេះ 5 ម៉ោងបាន 90។

```python
from sklearn.linear_model import LinearRegression
X = [[1], [2], [3], [4]]
y = [50, 60, 70, 80]
model = LinearRegression().fit(X, y)
print("Slope/intercept:", round(model.coef_[0], 4), round(model.intercept_, 4))
print("Prediction:", round(model.predict([[5]])[0], 4))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Slope/intercept: 10.0 40.0
Prediction: 90.0
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.linear_model import LinearRegression`  
   **English:** Import regression estimator.  
   **ខ្មែរ:** នាំចូល Regression Estimator។

2. `X = [[1], [2], [3], [4]]`  
   **English:** Create training feature matrix.  
   **ខ្មែរ:** បង្កើត Feature Matrix សម្រាប់ Training។

3. `y = [50, 60, 70, 80]`  
   **English:** Create target scores.  
   **ខ្មែរ:** បង្កើតពិន្ទុគោលដៅ។

4. `model = LinearRegression().fit(X, y)`  
   **English:** Create and train the model.  
   **ខ្មែរ:** បង្កើត និងបង្រៀន Model។

5. `print("Slope/intercept:", round(model.coef_[0], 4), round(model.intercept_, 4))`  
   **English:** Show parameters.  
   **ខ្មែរ:** បង្ហាញមេគុណ Model។

6. `print("Prediction:", round(model.predict([[5]])[0], 4))`  
   **English:** Predict at five hours.  
   **ខ្មែរ:** ព្យាករណ៍នៅ 5 ម៉ោង។


### Exercise 16 — Standardization

**Problem:** Standardize values 10, 20, 30 and check the transformed mean and population standard deviation.

**ប្រធានលំហាត់៖** ធ្វើ Standardization លើ 10,20,30 ហើយពិនិត្យមធ្យមភាគ និងគម្លាតស្តង់ដាប្រជាជន។

**Solution reasoning:** Use z=(x−mean)/std. Transformed values are approximately -1.2247,0,1.2247; mean 0, std 1.

**គំនិតដំណោះស្រាយ៖** ប្រើ z=(x−mean)/std។ លទ្ធផលប្រហែល -1.2247,0,1.2247; Mean=0, Std=1។

```python
import numpy as np
from sklearn.preprocessing import StandardScaler
X = np.array([[10], [20], [30]])
z = StandardScaler().fit_transform(X)
print(z.round(4).ravel())
print("Mean/std:", round(z.mean(), 4), round(z.std(), 4))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[-1.2247  0.      1.2247]
Mean/std: 0.0 1.0
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `from sklearn.preprocessing import StandardScaler`  
   **English:** Import scaler.  
   **ខ្មែរ:** នាំចូល StandardScaler។

3. `X = np.array([[10], [20], [30]])`  
   **English:** Build one feature column.  
   **ខ្មែរ:** បង្កើត Feature មួយជួរឈរ។

4. `z = StandardScaler().fit_transform(X)`  
   **English:** Fit and transform this illustrative dataset.  
   **ខ្មែរ:** Fit និង Transform ទិន្នន័យគំរូ។

5. `print(z.round(4).ravel())`  
   **English:** Flatten and round the values for display.  
   **ខ្មែរ:** បម្លែងជាអារេមួយវិមាត្រ និងបង្គត់សម្រាប់បង្ហាញ។

6. `print("Mean/std:", round(z.mean(), 4), round(z.std(), 4))`  
   **English:** Verify the transformed properties.  
   **ខ្មែរ:** ផ្ទៀងផ្ទាត់លក្ខណៈក្រោយបម្លែង។


### Exercise 17 — OLS numerical coefficients

**Problem:** Using hours [1,2,3] and scores [52,65,71], find intercept and slope by least squares.

**ប្រធានលំហាត់៖** ប្រើ Hours [1,2,3] និង Scores [52,65,71] រក Intercept និង Slope តាម Least Squares។

**Solution reasoning:** Construct X=[1,hours]. Solve the least-squares system. Slope=9.5, intercept≈43.6667; fitted values minimize squared residuals.

**គំនិតដំណោះស្រាយ៖** បង្កើត X=[1,hours] រួចដោះ Least Squares។ Slope=9.5, Intercept≈43.6667។ Model បង្រួមផលបូកការេ Residuals។

```python
import numpy as np
hours = np.array([1, 2, 3])
scores = np.array([52, 65, 71])
X = np.column_stack([np.ones(len(hours)), hours])
beta = np.linalg.lstsq(X, scores, rcond=None)[0]
print("Intercept/slope:", beta.round(4))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Intercept/slope: [43.6667  9.5   ]
```
**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `hours = np.array([1, 2, 3])`  
   **English:** Create the predictor.  
   **ខ្មែរ:** បង្កើតអថេរព្យាករណ៍។

3. `scores = np.array([52, 65, 71])`  
   **English:** Create response values.  
   **ខ្មែរ:** បង្កើតអថេរឆ្លើយតប។

4. `X = np.column_stack([np.ones(len(hours)), hours])`  
   **English:** Create a constant column and predictor column.  
   **ខ្មែរ:** បង្កើតជួរឈរថេរ និងជួរឈរព្យាករណ៍។

5. `beta = np.linalg.lstsq(X, scores, rcond=None)[0]`  
   **English:** Solve least-squares coefficients.  
   **ខ្មែរ:** គណនាមេគុណ Least Squares។

6. `print("Intercept/slope:", beta.round(4))`  
   **English:** Print intercept and slope.  
   **ខ្មែរ:** បង្ហាញ Intercept និង Slope។


### Exercise 18 — Mini-project: sales cleaning

**Problem:** Read the small sales CSV, remove exact duplicates and missing quantities, compute revenue = quantity×price, total and category revenues.

**ប្រធានលំហាត់៖** អាន CSV ការលក់តូច លុបជួរដេកស្ទួន និង Quantity បាត់ គណនា Revenue=Quantity×Price សរុប និងតាមប្រភេទ។

**Solution reasoning:** The retained rows give Food=2×5+3×5=25, Books=1×12=12, total=37. Treat missing quantity as unknown, not zero.

**គំនិតដំណោះស្រាយ៖** ជួរដេកនៅសល់ Food=2×5+3×5=25, Books=1×12=12, សរុប=37។ Quantity បាត់មានន័យថាមិនដឹង មិនមែនសូន្យ។

```python
import pandas as pd
from io import StringIO
csv = "ID,Category,Quantity,Price\n1,Food,2,5\n2,Books,1,12\n2,Books,1,12\n3,Food,3,5\n4,Books,,8\n"
df = pd.read_csv(StringIO(csv))
clean = df.drop_duplicates().dropna(subset=["Quantity"]).copy()
clean["Revenue"] = clean["Quantity"] * clean["Price"]
print(clean.to_string(index=False))
print("Total:", clean["Revenue"].sum())
print(clean.groupby("Category")["Revenue"].sum())
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
ID Category  Quantity  Price  Revenue
  1     Food       2.0      5     10.0
  2    Books       1.0     12     12.0
  3     Food       3.0      5     15.0
Total: 37.0
Category
Books    12.0
Food     25.0
Name: Revenue, dtype: float64
```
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

