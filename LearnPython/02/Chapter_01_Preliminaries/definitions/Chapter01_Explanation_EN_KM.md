# Python for Data Analysis — Chapter 1: Preliminaries
## ជំពូកទី១៖ ចំណេះដឹងត្រៀមដំបូង

**Bilingual practical study package (English first, Khmer immediately below)**

Based on Wes McKinney, *Python for Data Analysis*, third edition (2022), Chapter 1, printed pp. 1–16. This is an original learning companion: the earlier 52-page teaching guide is included, and the practical examples and added exercises use small fictional datasets.

**កញ្ចប់សិក្សាអនុវត្ត English–Khmer**  
ផ្អែកលើសៀវភៅ Wes McKinney ជំនាន់ទីបី (2022) Chapter 1 ទំព័រ 1–16។ កញ្ចប់នេះជាឯកសារពន្យល់បន្ថែម៖ រួមបញ្ចូលមេរៀន ៥២ ទំព័រកំណែមុន និងឧទាហរណ៍/លំហាត់បន្ថែមដែលប្រើទិន្នន័យសិប្បនិម្មិតតូចៗ។

### How to study / របៀបសិក្សា
Read the definition; run the example; inspect each line; predict outputs before running; attempt each exercise before revealing the solution.
អាននិយមន័យ → Run ឧទាហរណ៍ → សិក្សាកូដមួយបន្ទាត់ម្តងៗ → សាកទាយ Output → ធ្វើលំហាត់ដោយខ្លួនឯងមុនមើលដំណោះស្រាយ។

All demonstration datasets are included inline. No external data download is needed. The notebook runs independently of the .py file.
ទិន្នន័យគំរូមានក្នុងកូដរួច ដូច្នេះមិនចាំបាច់ទាញយកទិន្នន័យពីក្រៅ។ Notebook ដំណើរការដោយឡែកពីឯកសារ .py។


### Installation and first run / ការដំឡើង និងការដំណើរការដំបូង

**Option A — Google Colab:** upload the notebook to Colab, then choose Runtime → Run all. If a required package is missing, run a separate code cell with `%pip install numpy pandas matplotlib scipy scikit-learn seaborn statsmodels numba`, then restart the runtime if prompted.
**ជម្រើស A — Google Colab:** Upload Notebook ហើយជ្រើស Runtime → Run all។ បើខ្វះ Package ប្រើ Cell ដាច់ដោយឡែកសម្រាប់ដំឡើង រួច Restart Runtime ប្រសិនបើត្រូវការ។

**Option B — VS Code or local Jupyter:** extract the ZIP, open a terminal in the chapter folder, and create an isolated environment.

**ជម្រើស B — VS Code ឬ Jupyter:** Extract ZIP បើក Terminal ក្នុងថត Chapter ហើយបង្កើត Environment ដាច់ដោយឡែក។

    python -m venv .venv

Windows PowerShell / Windows៖

    .venv\Scripts\Activate.ps1

Linux/macOS៖

    source .venv/bin/activate

Then install dependencies and open the notebook / បន្ទាប់មកដំឡើង Package និងបើក Notebook៖

    python -m pip install -r requirements.txt
    jupyter notebook

Alternatively, with Miniconda / បើប្រើ Miniconda៖

    conda create -n pydata-ch1 python=3.12
    conda activate pydata-ch1
    python -m pip install -r requirements.txt

The 2022 textbook uses a particular conda workflow and Python version. This package uses a compatible modern Python environment rather than claiming an exact reproduction. For Windows/macOS/Linux, obtain the appropriate installer from the official Python or Miniconda website; no installation commands here run automatically.

សៀវភៅឆ្នាំ 2022 ប្រើបរិស្ថាន conda និងជំនាន់ Python ជាក់លាក់។ កញ្ចប់នេះប្រើបរិស្ថានទំនើបដែលសមស្រប មិនអះអាងថាដូចសៀវភៅទាំងស្រុងទេ។ ទាញយក Installer តាមប្រព័ន្ធ Windows/macOS/Linux ពីគេហទំព័រផ្លូវការ។ ពាក្យបញ្ជាទាំងនេះមិនដំណើរការស្វ័យប្រវត្តិទេ។


## 1.1 — What is this book about?
### តើសៀវភៅនេះសិក្សាអំពីអ្វី?

**Data analysis**

Analysis turns raw observations into information by collecting, inspecting, cleaning, transforming, summarizing and interpreting them.

ការវិភាគទិន្នន័យ គឺដំណើរការប្រមូល ពិនិត្យ សម្អាត បម្លែង សង្ខេប និងបកស្រាយទិន្នន័យ ដើម្បីទាញយកព័ត៌មានមានប្រយោជន៍។

**Data manipulation and wrangling**

Manipulation changes or selects values; wrangling prepares messy data into a structure suitable for analysis.

Data Manipulation គឺជ្រើស ឬកែតម្លៃ។ Data Wrangling គឺរៀបចំទិន្នន័យរញ៉េរញ៉ៃឱ្យមានទម្រង់សមស្របសម្រាប់វិភាគ។

**Data cleaning**

Detect missing, duplicate, invalid, or inconsistent records and choose a justified treatment; not every missing value should be deleted.

ការសម្អាត គឺរកទិន្នន័យបាត់ ស្ទួន មិនត្រឹមត្រូវ ឬមិនស្របគ្នា ហើយជ្រើសវិធីដោះស្រាយសមស្រប។ មិនមែនទិន្នន័យបាត់ទាំងអស់ត្រូវលុបទេ។

**Data science**

Data science combines programming, statistics, domain knowledge and communication. This book concentrates on programming tools for data analysis.

Data Science ផ្សំពីការសរសេរកូដ ស្ថិតិ ចំណេះដឹងវិស័យ និងការប្រាស្រ័យទាក់ទង។ សៀវភៅនេះផ្តោតលើឧបករណ៍ Python សម្រាប់វិភាគ។

**Tabular data**

A table represents observations as rows and variables as columns. A column may contain numbers, labels, dates or other values.

តារាងតំណាងឱ្យការសង្កេតតាមជួរដេក និងអថេរតាមជួរឈរ។ ជួរឈរអាចមានលេខ អត្ថបទ កាលបរិច្ឆេទ។

**Multidimensional arrays**

An array has dimensions (axes), a shape (length per axis), and a size (number of elements). A matrix is a two-dimensional array.

Array មានវិមាត្រ (Axes), Shape (ប្រវែងតាមអ័ក្ស) និង Size (ចំនួនធាតុសរុប)។ Matrix គឺ Array ពីរវិមាត្រ។

**Related tables**

A shared key, such as StudentID, links records across separate tables. Join only when the key relationships make sense.

Key ដូចជា StudentID ភ្ជាប់កំណត់ត្រារវាងតារាង។ ត្រូវពិនិត្យទំនាក់ទំនង Key មុន Join។

**Time series**

A time series consists of observations indexed by time. The time index enables ordering, comparison and time-based summaries.

Time Series គឺទិន្នន័យដែលកំណត់តាមពេលវេលា។ Time Index ជួយរៀបលំដាប់ ប្រៀបធៀប និងសង្ខេបតាមពេលវេលា។

**Unstructured data and feature extraction**

Text, images and sound may be represented by numerical or categorical features; word counts are one elementary text representation.

អត្ថបទ រូបភាព និងសំឡេង អាចបម្លែងទៅជា Features ជាលេខ ឬប្រភេទ។ ការរាប់ពាក្យជាវិធីតំណាងអត្ថបទមូលដ្ឋាន។



### Example 01 — Mean, minimum and maximum

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
scores = [80, 90, 75, 95, 85]
average = sum(scores) / len(scores)
highest = max(scores)
lowest = min(scores)
print(average, highest, lowest)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
85.0 95 75
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `scores = [80, 90, 75, 95, 85]`  
   **English:** Create a Python list with five scores.  
   **ខ្មែរ:** បង្កើត List ដែលផ្ទុកពិន្ទុសិស្សប្រាំនាក់។

2. `average = sum(scores) / len(scores)`  
   **English:** Divide the total by the number of observations.  
   **ខ្មែរ:** បូកពិន្ទុទាំងអស់ រួចចែកនឹងចំនួនពិន្ទុ។

3. `highest = max(scores)`  
   **English:** Find the largest value.  
   **ខ្មែរ:** រកតម្លៃពិន្ទុខ្ពស់បំផុត។

4. `lowest = min(scores)`  
   **English:** Find the smallest value.  
   **ខ្មែរ:** រកតម្លៃពិន្ទុទាបបំផុត។

5. `print(average, highest, lowest)`  
   **English:** Print all three results.  
   **ខ្មែរ:** បង្ហាញលទ្ធផលទាំងបី។


### Example 02 — Create a DataFrame

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import pandas as pd
data = {"Name": ["Dara", "Sokha", "Bopha"],
        "Age": [20, 21, 19],
        "Score": [85.5, 90.0, 95.5]}
df = pd.DataFrame(data)
print(df)
print(df.shape)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Name  Age  Score
0   Dara   20   85.5
1  Sokha   21   90.0
2  Bopha   19   95.5
(3, 3)
```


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


### Example 03 — Inspect array dimensions

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import numpy as np
a = np.array([1, 2, 3])
b = np.array([[1, 2, 3], [4, 5, 6]])
print(a.ndim, b.ndim)
print(b.shape, b.size)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
1 2
(2, 3) 6
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import Numerical Python.  
   **ខ្មែរ:** នាំចូល NumPy ដោយប្រើឈ្មោះ np។

2. `a = np.array([1, 2, 3])`  
   **English:** Create a one-dimensional array.  
   **ខ្មែរ:** បង្កើតអារេមួយវិមាត្រ។

3. `b = np.array([[1, 2, 3], [4, 5, 6]])`  
   **English:** Create a two-dimensional array with two rows.  
   **ខ្មែរ:** បង្កើតអារេពីរវិមាត្រដែលមានពីរជួរដេក។

4. `print(a.ndim, b.ndim)`  
   **English:** ndim returns the number of axes.  
   **ខ្មែរ:** ndim ផ្តល់ចំនួនវិមាត្រ។

5. `print(b.shape, b.size)`  
   **English:** shape gives axis lengths; size gives total elements.  
   **ខ្មែរ:** shape ផ្តល់ទំហំតាមវិមាត្រ ហើយ size ផ្តល់ចំនួនធាតុសរុប។


### Example 04 — Merge two tables

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import pandas as pd
students = pd.DataFrame({"ID": [101, 102], "Name": ["Dara", "Sokha"]})
scores = pd.DataFrame({"ID": [101, 102], "Score": [85, 90]})
result = pd.merge(students, scores, on="ID")
print(result)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
ID   Name  Score
0  101   Dara     85
1  102  Sokha     90
```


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


### Example 05 — Monthly sales

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import pandas as pd
dates = pd.date_range("2026-01-01", periods=6, freq="MS")
sales = [1000, 1500, 1300, 2100, 1900, 2800]
ts = pd.Series(sales, index=dates)
print(ts)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
2026-01-01    1000
2026-02-01    1500
2026-03-01    1300
2026-04-01    2100
2026-05-01    1900
2026-06-01    2800
Freq: MS, dtype: int64
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `dates = pd.date_range("2026-01-01", periods=6, freq="MS")`  
   **English:** Generate six month-start dates beginning in January.  
   **ខ្មែរ:** បង្កើតកាលបរិច្ឆេទដើមខែចំនួនប្រាំមួយ ចាប់ពីខែមករា។

3. `sales = [1000, 1500, 1300, 2100, 1900, 2800]`  
   **English:** Store monthly sales values in order.  
   **ខ្មែរ:** ផ្ទុកចំណូលប្រចាំខែតាមលំដាប់។

4. `ts = pd.Series(sales, index=dates)`  
   **English:** Associate each sale with its corresponding date.  
   **ខ្មែរ:** ភ្ជាប់ចំណូលនីមួយៗជាមួយកាលបរិច្ឆេទដែលត្រូវគ្នា។

5. `print(ts)`  
   **English:** Display the labeled time series.  
   **ខ្មែរ:** បង្ហាញទិន្នន័យតាមកាលបរិច្ឆេទ។


### Example 06 — Word frequency

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from collections import Counter
text = "python data python science data python"
words = text.split()
frequency = Counter(words)
print(frequency)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Counter({'python': 3, 'data': 2, 'science': 1})
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from collections import Counter`  
   **English:** Import the standard-library Counter class.  
   **ខ្មែរ:** នាំចូល Counter ដែលមានក្នុង Python Standard Library។

2. `text = "python data python science data python"`  
   **English:** Store the example text as a string.  
   **ខ្មែរ:** ផ្ទុកអត្ថបទឧទាហរណ៍ជា String។

3. `words = text.split()`  
   **English:** Split text at whitespace into a list of words.  
   **ខ្មែរ:** បំបែកអត្ថបទតាមចន្លោះទៅជា List នៃពាក្យ។

4. `frequency = Counter(words)`  
   **English:** Count occurrences of each word.  
   **ខ្មែរ:** រាប់ចំនួនដងដែលពាក្យនីមួយៗលេចឡើង។

5. `print(frequency)`  
   **English:** Display the frequency table in dictionary-like form.  
   **ខ្មែរ:** បង្ហាញប្រេកង់ពាក្យជាទម្រង់ស្រដៀង Dictionary។


## 1.2 — Why Python for data analysis?
### ហេតុអ្វីប្រើ Python សម្រាប់វិភាគទិន្នន័យ?

**General-purpose language**

Python is readable, expressive, and useful beyond analysis, including automation and application development.

Python ជាភាសាទូទៅ ងាយអាន និងប្រើបានសម្រាប់ Automation កម្មវិធី និងការវិភាគទិន្នន័យ។

**Python as glue**

Python can connect high-level code to optimized native libraries, allowing computation and workflow logic to cooperate.

Python ជាភាសាតភ្ជាប់កូដកម្រិតខ្ពស់ទៅ Native Libraries ដែលបានបង្កើនប្រសិទ្ធភាព។

**Two-language problem**

Prototyping and production in separate languages can require rewriting. A shared Python workflow can reduce that burden, though optimized components may still use other languages.

ការសាកល្បង និង Production ដោយភាសាផ្សេងគ្នា អាចត្រូវសរសេរកូដឡើងវិញ។ ការប្រើ Python ទាំងពីរដំណាក់កាលអាចកាត់បន្ថយបញ្ហានេះ។

**Performance and vectorization**

Pure Python loops may have significant overhead for numerical work; NumPy operations can delegate array computation to compiled implementations.

Loop ក្នុង Python សុទ្ធអាចយឺតសម្រាប់ការគណនាធំ។ NumPy អាចបញ្ជូនការគណនាអារេទៅកូដដែល Compile រួច។

**GIL and JIT**

In traditional GIL-enabled CPython, only one thread executes Python bytecode per interpreter at once. Native code may release the lock; Numba JIT can accelerate suitable numeric functions. Speed is workload-dependent.

ក្នុង CPython ដែលប្រើ GIL មាន Thread មួយប៉ុណ្ណោះដំណើរការ Python bytecode ក្នុង Interpreter មួយនៅពេលតែមួយ។ Native Code អាចដោះ GIL ហើយ Numba JIT អាចបង្កើនល្បឿន Function គណនាខ្លះ។ ល្បឿនអាស្រ័យលើការងារ។



### Example 07 — Pure Python versus NumPy

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import numpy as np
numbers = [1, 2, 3, 4, 5]
result = []
for x in numbers:
    result.append(x * 2)
print(result)
arr = np.array(numbers)
print(arr * 2)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[2, 4, 6, 8, 10]
[ 2  4  6  8 10]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy for the second approach.  
   **ខ្មែរ:** នាំចូល NumPy សម្រាប់វិធីទីពីរ។

2. `numbers = [1, 2, 3, 4, 5]`  
   **English:** Create the original list.  
   **ខ្មែរ:** បង្កើត List ដើម។

3. `result = []`  
   **English:** Prepare an empty output list.  
   **ខ្មែរ:** បង្កើត List ទទេសម្រាប់ទទួលលទ្ធផល។

4. `for x in numbers:`  
   **English:** Loop over every number.  
   **ខ្មែរ:** ធ្វើ Loop លើលេខនីមួយៗ។

5. `result.append(x * 2)`  
   **English:** Multiply the current value by 2 and append it.  
   **ខ្មែរ:** គុណតម្លៃបច្ចុប្បន្ននឹងពីរ ហើយបន្ថែមទៅ List។

6. `print(result)`  
   **English:** Show the loop result.  
   **ខ្មែរ:** បង្ហាញលទ្ធផលពី Loop។

7. `arr = np.array(numbers)`  
   **English:** Convert the list into an ndarray.  
   **ខ្មែរ:** បម្លែង List ទៅជា NumPy Array។

8. `print(arr * 2)`  
   **English:** Multiply all elements using vectorized arithmetic.  
   **ខ្មែរ:** គុណធាតុទាំងអស់ដោយប្រើ Vectorization។


### Example 08 — JIT compilation

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from importlib.util import find_spec
if find_spec("numba") is not None:
    from numba import njit
    @njit
    def calculate_sum(n):
        total = 0
        for i in range(n):
            total += i
        return total
    print(calculate_sum(1000))
else:
    print("Numba not installed; equivalent Python result:", sum(range(1000)))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
Numba not installed; equivalent Python result: 499500
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from importlib.util import find_spec`  
   **English:** Find an installed module without importing it.  
   **ខ្មែរ:** ពិនិត្យមើលថាមាន Module ឬអត់។

2. `if find_spec("numba") is not None:`  
   **English:** Use the JIT implementation only when Numba is installed.  
   **ខ្មែរ:** ប្រើ JIT បើបានដំឡើង Numba។

3. `from numba import njit`  
   **English:** Import the JIT decorator.  
   **ខ្មែរ:** នាំចូល Decorator សម្រាប់ JIT។

4. `@njit`  
   **English:** Request compilation of the following function.  
   **ខ្មែរ:** ស្នើឱ្យ Numba បកប្រែ Function ខាងក្រោម។

5. `def calculate_sum(n):`  
   **English:** Define a function taking an integer n.  
   **ខ្មែរ:** បង្កើត Function ដែលទទួលចំនួនគត់ n។

6. `total = 0`  
   **English:** Initialize the running sum.  
   **ខ្មែរ:** កំណត់ផលបូកដំបូងស្មើសូន្យ។

7. `for i in range(n):`  
   **English:** Iterate from zero to n minus one.  
   **ខ្មែរ:** ធ្វើ Loop ចាប់ពី 0 ដល់ n-1។

8. `total += i`  
   **English:** Add the current integer.  
   **ខ្មែរ:** បូកចំនួនបច្ចុប្បន្ន។

9. `return total`  
   **English:** Return the total.  
   **ខ្មែរ:** បញ្ជូនផលបូកត្រឡប់។

10. `print(calculate_sum(1000))`  
   **English:** Call the compiled function.  
   **ខ្មែរ:** ហៅ Function ដែលបាន Compile។

11. `else:`  
   **English:** Choose the fallback if the package is absent.  
   **ខ្មែរ:** ជ្រើសវិធីជំនួស បើគ្មាន Package។

12. `print("Numba not installed; equivalent Python result:", sum(range(1000)))`  
   **English:** Calculate the same sum without JIT.  
   **ខ្មែរ:** គណនាផលបូកដូចគ្នាដោយមិនប្រើ JIT។

**Note / ចំណាំ**
Numba is optional; the fallback verifies the numerical result, not compilation speed.
Numba អាចដំឡើងបន្ថែម។ វិធីជំនួសគ្រាន់តែផ្ទៀងផ្ទាត់លទ្ធផលលេខ មិនមែនល្បឿន JIT ទេ។


## 1.3.1 — NumPy
### NumPy — គណនាលេខ និងអារេ

**ndarray**

NumPy provides a homogeneous multidimensional array and vectorized numerical functions; shape, dtype and size describe the array.

NumPy ផ្តល់ ndarray ដែលមានប្រភេទទិន្នន័យដូចគ្នា និង Function គណនាបែប Vectorization។ Shape, dtype និង Size ពិពណ៌នាអារេ។

**Element-wise operations and matrix multiplication**

The * operator multiplies corresponding entries of compatible arrays; @ performs matrix multiplication with matching inner dimensions.

* គុណធាតុតាមទីតាំងស្របគ្នា ខណៈ @ គុណ Matrix តាមវិមាត្រខាងក្នុងដែលត្រូវគ្នា។

**Random generation, I/O and FFT**

A seeded random generator enables repeatable experiments, NPY stores NumPy arrays, and FFT represents a finite signal in frequency components.

Seed អាចឱ្យបង្កើតលេខចៃដន្យដូចគ្នា។ NPY រក្សាទុក Array។ FFT បម្លែងសញ្ញាទៅសមាសភាគប្រេកង់។



### Example 09 — Element-wise arithmetic

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import numpy as np
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])
print(a + b)
print(a - b)
print(a * b)
print(a / b)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[11 22 33]
[ 9 18 27]
[10 40 90]
[10. 10. 10.]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `a = np.array([10, 20, 30])`  
   **English:** Create the first array.  
   **ខ្មែរ:** បង្កើតអារេទីមួយ។

3. `b = np.array([1, 2, 3])`  
   **English:** Create the second array, with the same shape.  
   **ខ្មែរ:** បង្កើតអារេទីពីរដែលមាន Shape ដូចគ្នា។

4. `print(a + b)`  
   **English:** Add corresponding elements.  
   **ខ្មែរ:** បូកធាតុតាមទីតាំងដែលត្រូវគ្នា។

5. `print(a - b)`  
   **English:** Subtract corresponding elements.  
   **ខ្មែរ:** ដកធាតុតាមទីតាំង។

6. `print(a * b)`  
   **English:** Multiply corresponding elements.  
   **ខ្មែរ:** គុណធាតុតាមទីតាំង មិនមែនគុណម៉ាទ្រីសទេ។

7. `print(a / b)`  
   **English:** Divide corresponding elements.  
   **ខ្មែរ:** ចែកធាតុតាមទីតាំង។


### Example 10 — Matrix multiplication

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(A @ B)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[[19 22]
 [43 50]]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `A = np.array([[1, 2], [3, 4]])`  
   **English:** Create matrix A with shape (2,2).  
   **ខ្មែរ:** បង្កើតម៉ាទ្រីស A ទំហំ 2 គុណ 2។

3. `B = np.array([[5, 6], [7, 8]])`  
   **English:** Create matrix B with shape (2,2).  
   **ខ្មែរ:** បង្កើតម៉ាទ្រីស B ទំហំ 2 គុណ 2។

4. `print(A @ B)`  
   **English:** Use @ to compute the matrix product.  
   **ខ្មែរ:** ប្រើ @ ដើម្បីគុណម៉ាទ្រីស មិនមែនគុណធាតុផ្ទាល់ទេ។


### Example 11 — Random generation and array storage

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import numpy as np
from tempfile import TemporaryDirectory
from pathlib import Path
rng = np.random.default_rng(42)
a = rng.integers(1, 10, size=5)
with TemporaryDirectory() as folder:
    path = Path(folder) / "data.npy"
    np.save(path, a)
    b = np.load(path)
print(np.array_equal(a, b))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
True
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `from tempfile import TemporaryDirectory`  
   **English:** Import a context manager for temporary storage.  
   **ខ្មែរ:** នាំចូលឧបករណ៍បង្កើតថតបណ្តោះអាសន្ន។

3. `from pathlib import Path`  
   **English:** Import Path to construct file paths.  
   **ខ្មែរ:** នាំចូល Path ដើម្បីរៀបចំទីតាំងឯកសារ។

4. `rng = np.random.default_rng(42)`  
   **English:** Create a reproducible random generator.  
   **ខ្មែរ:** ប្រើ Seed 42 សម្រាប់បង្កើតលេខចៃដន្យដូចគ្នា។

5. `a = rng.integers(1, 10, size=5)`  
   **English:** Generate five integers from 1 through 9.  
   **ខ្មែរ:** បង្កើតចំនួនគត់ ៥ តម្លៃពី 1 ដល់ 9។

6. `with TemporaryDirectory() as folder:`  
   **English:** Create a temporary folder which is cleaned automatically.  
   **ខ្មែរ:** បង្កើតថតបណ្តោះអាសន្ន ដែលត្រូវលុបស្វ័យប្រវត្តិ។

7. `path = Path(folder) / "data.npy"`  
   **English:** Construct the path of an NPY file.  
   **ខ្មែរ:** កំណត់ទីតាំងឯកសារ NPY។

8. `np.save(path, a)`  
   **English:** Save the array.  
   **ខ្មែរ:** រក្សាទុក Array។

9. `b = np.load(path)`  
   **English:** Load it into b.  
   **ខ្មែរ:** អាន Array ចូល b។

10. `print(np.array_equal(a, b))`  
   **English:** Check whether values are identical.  
   **ខ្មែរ:** ពិនិត្យតម្លៃទាំងពីរដូចគ្នាឬអត់។

**Note / ចំណាំ**
A temporary file avoids overwriting a learner's own data.npy.
ប្រើឯកសារបណ្តោះអាសន្ន ដើម្បីមិនសរសេរជាន់លើឯកសាររបស់អ្នករៀន។


### Example 12 — Fourier transform

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import numpy as np
signal = np.array([0, 1, 0, -1])
frequency = np.fft.fft(signal)
print(frequency)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[0.+0.j 0.-2.j 0.+0.j 0.+2.j]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `signal = np.array([0, 1, 0, -1])`  
   **English:** Represent a sampled signal as an array.  
   **ខ្មែរ:** តំណាងឱ្យ Signal ជាអារេនៃតម្លៃដែលបានវាស់។

3. `frequency = np.fft.fft(signal)`  
   **English:** Compute discrete Fourier transform coefficients.  
   **ខ្មែរ:** គណនាមេគុណ Fourier Transform ដើម្បីសិក្សាសមាសធាតុប្រេកង់។

4. `print(frequency)`  
   **English:** Show the complex frequency-domain coefficients.  
   **ខ្មែរ:** បង្ហាញមេគុណចំនួនកុំផ្លិចក្នុងដែនប្រេកង់។


## 1.3.2 — pandas
### pandas — រៀបចំ និងវិភាគទិន្នន័យ

**Series and DataFrame**

A Series is a one-dimensional labeled object; a DataFrame is a two-dimensional labeled table with potentially mixed column types.

Series ជា Object មួយវិមាត្រមាន Index។ DataFrame ជាតារាងពីរវិមាត្រមានស្លាកជួរដេក និងជួរឈរដែលអាចមានប្រភេទផ្សេងគ្នា។

**Alignment**

Pandas uses index labels when combining Series; unmatched labels may introduce missing values.

pandas ផ្គូផ្គង Index Label ពេលបូក Series។ Label ដែលមិនត្រូវគ្នាអាចបង្កើតតម្លៃបាត់។

**Cleaning and groupby**

isna detects missing values; dropna removes chosen missing rows; filtering selects records; groupby groups and aggregates.

isna រកតម្លៃបាត់, dropna លុបជួរដេកដែលបាត់តាមលក្ខខណ្ឌ, Filtering ជ្រើសកំណត់ត្រា, groupby បែងចែកនិងសង្ខេបតាមក្រុម។



### Example 13 — Series and index alignment

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import pandas as pd
a = pd.Series([10, 20], index=["A", "B"])
b = pd.Series([30, 40], index=["B", "A"])
print(a + b)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
A    50
B    50
dtype: int64
```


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


### Example 14 — Cleaning, filtering and grouping

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import pandas as pd
df = pd.DataFrame({"Class": ["A", "A", "B", "B"],
                   "Score": [80, 90, None, 100]})
print(df["Score"].isna())
clean = df.dropna(subset=["Score"])
print(clean[clean["Score"] >= 90])
print(clean.groupby("Class")["Score"].mean())
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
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
```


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


## 1.3.3 — Matplotlib
### Matplotlib — ក្រាបទិន្នន័យ

**Figure and Axes**

A figure contains one or more axes. Use line plots for ordered values, bars for categories, scatter plots for pairs, histograms for distributions.

Figure មាន Axes មួយ ឬច្រើន។ ប្រើក្រាបបន្ទាត់សម្រាប់តម្លៃតាមលំដាប់ សសរសម្រាប់ប្រភេទ ចំណុចសម្រាប់គូតម្លៃ Histogram សម្រាប់បំណែងចែក។



### Example 15 — Four plot types

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 2)
ax[0, 0].plot([1, 2, 3], [100, 150, 120])
ax[0, 1].bar(["Math", "Physics", "Python"], [85, 75, 95])
ax[1, 0].scatter([1, 2, 3, 4], [45, 55, 60, 75])
ax[1, 1].hist([45,50,55,60,65,70,70,75,80,80,85,90,95], bins=5)
fig.tight_layout()
plt.show()
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[Figure displayed]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import matplotlib.pyplot as plt`  
   **English:** Import Matplotlib’s plotting interface.  
   **ខ្មែរ:** នាំចូល pyplot ជា plt សម្រាប់គូសក្រាប។

2. `fig, ax = plt.subplots(2, 2)`  
   **English:** Create a figure with four axes in a 2-by-2 grid.  
   **ខ្មែរ:** បង្កើត Figure ដែលមាន Axes បួនក្នុងក្រឡា 2 គុណ 2។

3. `ax[0, 0].plot([1, 2, 3], [100, 150, 120])`  
   **English:** Draw a line connecting ordered values.  
   **ខ្មែរ:** គូសក្រាបបន្ទាត់ភ្ជាប់តម្លៃតាមលំដាប់។

4. `ax[0, 1].bar(["Math", "Physics", "Python"], [85, 75, 95])`  
   **English:** Compare three categories using bars.  
   **ខ្មែរ:** ប្រៀបធៀបមុខវិជ្ជាបីដោយក្រាបសសរ។

5. `ax[1, 0].scatter([1, 2, 3, 4], [45, 55, 60, 75])`  
   **English:** Plot pairs of numerical observations.  
   **ខ្មែរ:** បង្ហាញគូទិន្នន័យជាលេខដោយចំណុច។

6. `ax[1, 1].hist([45,50,55,60,65,70,70,75,80,80,85,90,95], bins=5)`  
   **English:** Count observations in five equal-width intervals.  
   **ខ្មែរ:** រាប់ប្រេកង់ពិន្ទុតាមចន្លោះទទឹងស្មើគ្នាប្រាំ។

7. `fig.tight_layout()`  
   **English:** Adjust spacing between subplots.  
   **ខ្មែរ:** កែចន្លោះរវាងក្រាបរង។

8. `plt.show()`  
   **English:** Display the figure.  
   **ខ្មែរ:** បង្ហាញ Figure។


## 1.3.4 — IPython and Jupyter
### IPython និង Jupyter

**Interactive computing**

IPython extends interactive Python; a Jupyter notebook combines Markdown, code cells, outputs and visualizations. A kernel executes code; run cells in dependency order.

IPython ពង្រីកការប្រើ Python បែបអន្តរកម្ម។ Jupyter Notebook ផ្សំ Markdown, Code Cells, Output និងក្រាប។ Kernel ដំណើរការកូដ។ ត្រូវ Run Cells តាមលំដាប់។



### Example 16 — Notebook cell

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import numpy as np
scores = [80, 90, 95]
print(np.mean(scores))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
88.33333333333333
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy in the active kernel.  
   **ខ្មែរ:** នាំចូល NumPy ក្នុង Kernel បច្ចុប្បន្ន។

2. `scores = [80, 90, 95]`  
   **English:** Create a list of three scores.  
   **ខ្មែរ:** បង្កើត List ពិន្ទុបី។

3. `print(np.mean(scores))`  
   **English:** Calculate the mean and print it explicitly in both a script and notebook.  
   **ខ្មែរ:** គណនាមធ្យមភាគ ហើយប្រើ print ដើម្បីបង្ហាញលទ្ធផលទាំងក្នុង Script និង Notebook។


## 1.3.5 — SciPy
### SciPy — គណនាវិទ្យាសាស្ត្រ

**Scientific computing**

SciPy builds on NumPy and supports integration, linear algebra, optimization, statistics, signal processing, sparse matrices, special functions and more.

SciPy ផ្អែកលើ NumPy ហើយផ្តល់ Integration, Linear Algebra, Optimization, Statistics, Signal Processing, Sparse Matrix និង Special Functions។

**Integration and optimization**

Integration approximates an area or accumulated quantity; optimization finds a minimum or maximum subject to a specified objective.

Integration គណនាអាំងតេក្រាល ឬបរិមាណសរុប។ Optimization ស្វែងរកតម្លៃតូចបំផុត ឬធំបំផុតតាមអនុគមន៍គោលដៅ។

**Probability distributions**

A cumulative distribution function gives P(X ≤ x). It is different from a density, which is not a probability at a point for a continuous variable.

CDF ផ្តល់ P(X ≤ x)។ វាខុសពី Density ដែលមិនមែនប្រូបាបនៅចំណុចតែមួយសម្រាប់អថេរបន្ត។



### Example 17 — Integration

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from scipy.integrate import quad
def f(x):
    return x ** 2
value, error = quad(f, 0, 2)
print(value)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
2.666666666666667
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.integrate import quad`  
   **English:** Import the numerical quadrature function.  
   **ខ្មែរ:** នាំចូល Function សម្រាប់គណនាអាំងតេក្រាល។

2. `def f(x):`  
   **English:** Define an integrand with variable x.  
   **ខ្មែរ:** កំណត់អនុគមន៍ដែលមានអថេរ x។

3. `return x ** 2`  
   **English:** Return x squared.  
   **ខ្មែរ:** ត្រឡប់តម្លៃ x លើកជាពីរ។

4. `value, error = quad(f, 0, 2)`  
   **English:** Integrate f from 0 to 2; also obtain an error estimate.  
   **ខ្មែរ:** គណនាអាំងតេក្រាលពី 0 ដល់ 2 ហើយទទួលការប៉ាន់ស្មានកំហុស។

5. `print(value)`  
   **English:** Display the integral.  
   **ខ្មែរ:** បង្ហាញលទ្ធផលអាំងតេក្រាល។


### Example 18 — Linear system

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from scipy.linalg import solve
A = [[2, 1], [1, 3]]
b = [5, 6]
x = solve(A, b)
print(x)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[1.8 1.4]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.linalg import solve`  
   **English:** Import a linear-system solver.  
   **ខ្មែរ:** នាំចូល Function ដោះស្រាយប្រព័ន្ធសមីការ។

2. `A = [[2, 1], [1, 3]]`  
   **English:** Create the coefficient matrix.  
   **ខ្មែរ:** បង្កើតម៉ាទ្រីសមេគុណ។

3. `b = [5, 6]`  
   **English:** Create the right-hand-side vector.  
   **ខ្មែរ:** បង្កើតវ៉ិចទ័រខាងស្តាំនៃសមីការ។

4. `x = solve(A, b)`  
   **English:** Solve A x = b.  
   **ខ្មែរ:** ដោះស្រាយប្រព័ន្ធ Ax = b។

5. `print(x)`  
   **English:** Display the two unknowns.  
   **ខ្មែរ:** បង្ហាញអថេរមិនស្គាល់ទាំងពីរ។


### Example 19 — Optimization

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from scipy.optimize import minimize_scalar
def f(x):
    return (x - 3) ** 2 + 2
result = minimize_scalar(f)
print(round(result.x, 4), round(result.fun, 4))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
3.0 2.0
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.optimize import minimize_scalar`  
   **English:** Import a one-variable optimizer.  
   **ខ្មែរ:** នាំចូល Function ស្វែងរកអប្បបរមានៃអនុគមន៍អថេរមួយ។

2. `def f(x):`  
   **English:** Define the objective function.  
   **ខ្មែរ:** កំណត់អនុគមន៍ដែលត្រូវបម្លែងទៅរកអប្បបរមា។

3. `return (x - 3) ** 2 + 2`  
   **English:** Return the squared distance from 3 plus 2.  
   **ខ្មែរ:** គណនាការេនៃគម្លាតពី 3 បូក 2។

4. `result = minimize_scalar(f)`  
   **English:** Find an approximate minimizing point.  
   **ខ្មែរ:** រកតម្លៃ x ដែលធ្វើឱ្យអនុគមន៍មានអប្បបរមា។

5. `print(round(result.x, 4), round(result.fun, 4))`  
   **English:** Print the minimizing x and function value, rounded.  
   **ខ្មែរ:** បង្ហាញតម្លៃ x និងតម្លៃអនុគមន៍ ដោយបង្គត់។


### Example 20 — Signal peaks, sparse storage and gamma

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from scipy.signal import find_peaks
from scipy.sparse import csr_matrix
from scipy.special import gamma
peaks, _ = find_peaks([0, 1, 0, 3, 0, 2, 0])
A = csr_matrix([[0, 0, 3], [0, 5, 0], [0, 0, 0]])
print(peaks)
print(A.nnz)
print(gamma(5))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[1 3 5]
2
24.0
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.signal import find_peaks`  
   **English:** Import a signal peak detector.  
   **ខ្មែរ:** នាំចូល Function រកកំពូល Signal។

2. `from scipy.sparse import csr_matrix`  
   **English:** Import a compressed sparse row matrix constructor.  
   **ខ្មែរ:** នាំចូល CSR សម្រាប់ផ្ទុកម៉ាទ្រីសមានសូន្យច្រើន។

3. `from scipy.special import gamma`  
   **English:** Import the gamma function.  
   **ខ្មែរ:** នាំចូលអនុគមន៍ Gamma។

4. `peaks, _ = find_peaks([0, 1, 0, 3, 0, 2, 0])`  
   **English:** Find local maxima and ignore the additional properties.  
   **ខ្មែរ:** រក Index នៃកំពូល ហើយមិនប្រើព័ត៌មានបន្ថែម។

5. `A = csr_matrix([[0, 0, 3], [0, 5, 0], [0, 0, 0]])`  
   **English:** Create a sparse matrix containing two nonzero entries.  
   **ខ្មែរ:** បង្កើត Sparse Matrix ដែលមានធាតុមិនសូន្យពីរ។

6. `print(peaks)`  
   **English:** Print the peak indices.  
   **ខ្មែរ:** បង្ហាញ Index នៃកំពូល។

7. `print(A.nnz)`  
   **English:** Print the number of stored entries.  
   **ខ្មែរ:** បង្ហាញចំនួនធាតុដែលបានផ្ទុកក្នុង Sparse Matrix។

8. `print(gamma(5))`  
   **English:** Evaluate gamma(5), which equals 4 factorial.  
   **ខ្មែរ:** គណនា Gamma នៃ 5 ដែលស្មើហ្វាក់តូរីយ៉ែល 4។


### Example 21 — Probability distribution

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from scipy.stats import norm
p = norm.cdf(1.96)
print(p)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
0.9750021048517795
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.stats import norm`  
   **English:** Import the standard normal distribution object.  
   **ខ្មែរ:** នាំចូលបំណែងចែកណរម៉ាល់ស្តង់ដា។

2. `p = norm.cdf(1.96)`  
   **English:** Evaluate the cumulative probability at z=1.96.  
   **ខ្មែរ:** គណនាប្រូបាបសន្សំពីខាងឆ្វេងរហូតដល់ z ស្មើ 1.96។

3. `print(p)`  
   **English:** Print the probability (approximately 97.5%).  
   **ខ្មែរ:** បង្ហាញប្រូបាបប្រហែល 97.5 ភាគរយ។


## 1.3.6 — scikit-learn
### scikit-learn — Machine Learning

**Supervised learning**

Classification predicts categories and regression predicts numerical targets from labeled examples.

Classification ព្យាករណ៍ប្រភេទ ហើយ Regression ព្យាករណ៍តម្លៃជាលេខ ដោយរៀនពីទិន្នន័យមាន Label។

**Unsupervised learning**

Clustering groups observations without preassigned class labels. Cluster label numbers are arbitrary.

Clustering បែងចែកទិន្នន័យជាក្រុមដោយគ្មាន Label ជាមុន។ លេខ Label របស់ក្រុមអាចប្តូរគ្នា។

**Fit, predict and preprocessing**

fit learns parameters; predict applies a fitted model. Fit preprocessors on training data only before transforming validation/test data.

fit រៀន Parameters ហើយ predict ប្រើ Model ដែលបានរៀន។ ត្រូវ fit Preprocessor លើទិន្នន័យ Training តែប៉ុណ្ណោះ មុន transform ទិន្នន័យ Validation/Test។

**Model evaluation**

The toy datasets here illustrate API behavior only; real accuracy claims require held-out evaluation and a valid data split.

ទិន្នន័យតូចនៅទីនេះគ្រាន់តែបង្ហាញ API។ ការអះអាងពី Accuracy ពិតត្រូវវាយតម្លៃលើទិន្នន័យមិនបានប្រើសម្រាប់បង្រៀន Model។



### Example 22 — Classification

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from sklearn.tree import DecisionTreeClassifier
X = [[20], [35], [45], [60], [80], [95]]
y = ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print(model.predict([[70]]))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
['Pass']
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.tree import DecisionTreeClassifier`  
   **English:** Import a decision-tree classification model.  
   **ខ្មែរ:** នាំចូល Model Decision Tree សម្រាប់ Classification។

2. `X = [[20], [35], [45], [60], [80], [95]]`  
   **English:** Build a two-dimensional feature matrix.  
   **ខ្មែរ:** បង្កើត Feature Matrix ពីរវិមាត្រ មានពិន្ទុជាអថេរបញ្ចូល។

3. `y = ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]`  
   **English:** Supply one target label per observation.  
   **ខ្មែរ:** ផ្តល់ចម្លើយជាប់ ឬធ្លាក់សម្រាប់កំណត់ត្រានីមួយៗ។

4. `model = DecisionTreeClassifier(random_state=42)`  
   **English:** Create a model; use a fixed seed for reproducibility.  
   **ខ្មែរ:** បង្កើត Model ដោយកំណត់ Seed សម្រាប់ការធ្វើឡើងវិញ។

5. `model.fit(X, y)`  
   **English:** Train using features X and labels y.  
   **ខ្មែរ:** បង្រៀន Model ដោយប្រើ X និងចម្លើយ y។

6. `print(model.predict([[70]]))`  
   **English:** Predict a label for score 70.  
   **ខ្មែរ:** ព្យាករណ៍ថាពិន្ទុ 70 ជាប់ ឬធ្លាក់។


### Example 23 — Linear regression

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from sklearn.linear_model import LinearRegression
X = [[1], [2], [3], [4], [5]]
y = [50, 60, 70, 80, 90]
model = LinearRegression()
model.fit(X, y)
print(model.predict([[6]]))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[100.]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.linear_model import LinearRegression`  
   **English:** Import linear regression.  
   **ខ្មែរ:** នាំចូល Linear Regression។

2. `X = [[1], [2], [3], [4], [5]]`  
   **English:** Create the study-hours feature matrix.  
   **ខ្មែរ:** បង្កើត Feature Matrix សម្រាប់ចំនួនម៉ោងរៀន។

3. `y = [50, 60, 70, 80, 90]`  
   **English:** Provide the matching observed scores.  
   **ខ្មែរ:** ផ្តល់ពិន្ទុដែលត្រូវគ្នានឹងម៉ោងរៀន។

4. `model = LinearRegression()`  
   **English:** Instantiate an untrained model.  
   **ខ្មែរ:** បង្កើត Model ដែលមិនទាន់បានបង្រៀន។

5. `model.fit(X, y)`  
   **English:** Estimate intercept and slope from training data.  
   **ខ្មែរ:** ប៉ាន់ស្មានមេគុណ និងចំណុចកាត់អ័ក្សពីទិន្នន័យបង្រៀន។

6. `print(model.predict([[6]]))`  
   **English:** Predict the score at six hours.  
   **ខ្មែរ:** ព្យាករណ៍ពិន្ទុសម្រាប់ប្រាំមួយម៉ោង។


### Example 24 — Clustering and scaling

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
X = [[1, 2], [2, 1], [1, 1], [8, 9], [9, 8], [9, 9]]
model = KMeans(n_clusters=2, random_state=42, n_init=10)
model.fit(X)
print(model.labels_)
scaler = StandardScaler()
print(scaler.fit_transform([[10], [20], [30]]))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[0 0 0 1 1 1]
[[-1.22474487]
 [ 0.        ]
 [ 1.22474487]]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.cluster import KMeans`  
   **English:** Import a clustering algorithm.  
   **ខ្មែរ:** នាំចូល KMeans សម្រាប់បែងចែកក្រុម។

2. `from sklearn.preprocessing import StandardScaler`  
   **English:** Import a standardization tool.  
   **ខ្មែរ:** នាំចូលឧបករណ៍ StandardScaler។

3. `X = [[1, 2], [2, 1], [1, 1], [8, 9], [9, 8], [9, 9]]`  
   **English:** Create six observations with two features each.  
   **ខ្មែរ:** បង្កើតទិន្នន័យប្រាំមួយកំណត់ត្រា មានពីរ Features។

4. `model = KMeans(n_clusters=2, random_state=42, n_init=10)`  
   **English:** Create two clusters with reproducible initialization and ten initializations.  
   **ខ្មែរ:** កំណត់ចំនួនក្រុមពីរ ហើយធ្វើការចាប់ផ្តើមដប់ដង ដោយ Seed ថេរ។

5. `model.fit(X)`  
   **English:** Fit cluster centers from data.  
   **ខ្មែរ:** បង្រៀន Model ដើម្បីរកកណ្តាលក្រុម។

6. `print(model.labels_)`  
   **English:** Show assigned cluster labels (label numbers may vary).  
   **ខ្មែរ:** បង្ហាញលេខក្រុមដែលបានកំណត់។ លេខក្រុមអាចប្តូរគ្នា។

7. `scaler = StandardScaler()`  
   **English:** Create a scaler.  
   **ខ្មែរ:** បង្កើត Scaler។

8. `print(scaler.fit_transform([[10], [20], [30]]))`  
   **English:** Fit and transform one column using its mean and standard deviation.  
   **ខ្មែរ:** គណនាមធ្យម និងគម្លាតស្តង់ដា រួចបម្លែងតម្លៃ។


## 1.3.7 — statsmodels and other packages
### statsmodels និង Package ផ្សេងៗ

**Statistical modeling**

statsmodels estimates statistical models and can report coefficients, uncertainty and diagnostics. OLS minimizes the sum of squared residuals.

statsmodels ប៉ាន់ស្មាន Model ស្ថិតិ និងអាចបង្ហាញមេគុណ ភាពមិនប្រាកដប្រជា និង Diagnostics។ OLS បង្រួមផលបូកការេ Residuals ឱ្យតូចបំផុត។

**Other packages**

seaborn provides statistical visualization; openpyxl works with Excel files; PyArrow supports columnar data formats; requests retrieves HTTP resources; SQLAlchemy helps access relational databases.

seaborn បង្ហាញក្រាបស្ថិតិ, openpyxl ធ្វើការជាមួយ Excel, PyArrow គាំទ្រទម្រង់ទិន្នន័យតាមជួរឈរ, requests សម្រាប់ HTTP និង SQLAlchemy សម្រាប់ទិន្នន័យ Database។



### Example 25 — Ordinary least squares

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import pandas as pd
import numpy as np
from importlib.util import find_spec
df = pd.DataFrame({"hours": [1, 2, 3, 4, 5],
                   "score": [48, 61, 69, 82, 90]})
if find_spec("statsmodels") is not None:
    import statsmodels.formula.api as smf
    model = smf.ols("score ~ hours", data=df).fit()
    print(model.params)
else:
    X = np.column_stack([np.ones(len(df)), df["hours"]])
    intercept, slope = np.linalg.lstsq(X, df["score"], rcond=None)[0]
    print("NumPy fallback:", np.round([intercept, slope], 4))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
NumPy fallback: [38.5 10.5]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas for tabular data.  
   **ខ្មែរ:** នាំចូល pandas សម្រាប់តារាង។

2. `import numpy as np`  
   **English:** Import NumPy for the numerical fallback.  
   **ខ្មែរ:** នាំចូល NumPy សម្រាប់វិធីគណនាជំនួស។

3. `from importlib.util import find_spec`  
   **English:** Import a module-availability checker.  
   **ខ្មែរ:** នាំចូលឧបករណ៍ពិនិត្យ Package។

4. `df = pd.DataFrame({"hours": [1, 2, 3, 4, 5],`  
   **English:** Start the table with study hours.  
   **ខ្មែរ:** បង្កើតតារាងម៉ោងរៀន។

5. `"score": [48, 61, 69, 82, 90]})`  
   **English:** Add observed scores.  
   **ខ្មែរ:** បន្ថែមពិន្ទុសង្កេត។

6. `if find_spec("statsmodels") is not None:`  
   **English:** Select statsmodels when installed.  
   **ខ្មែរ:** ជ្រើស statsmodels បើបានដំឡើង។

7. `import statsmodels.formula.api as smf`  
   **English:** Import its formula interface.  
   **ខ្មែរ:** នាំចូល API សម្រាប់ Formula។

8. `model = smf.ols("score ~ hours", data=df).fit()`  
   **English:** Fit score as a linear function of hours.  
   **ខ្មែរ:** Fit គំរូតម្រែតម្រង់ពិន្ទុលើម៉ោងរៀន។

9. `print(model.params)`  
   **English:** Report the estimated coefficients.  
   **ខ្មែរ:** បង្ហាញមេគុណប៉ាន់ស្មាន។

10. `else:`  
   **English:** Otherwise use a numerical least-squares calculation.  
   **ខ្មែរ:** បើគ្មាន ប្រើវិធី Least Squares ជំនួស។

11. `X = np.column_stack([np.ones(len(df)), df["hours"]])`  
   **English:** Form a design matrix with a constant and hours.  
   **ខ្មែរ:** បង្កើតម៉ាទ្រីសដែលមានជួរឈរថេរ និងម៉ោងរៀន។

12. `intercept, slope = np.linalg.lstsq(X, df["score"], rcond=None)[0]`  
   **English:** Solve for intercept and slope.  
   **ខ្មែរ:** រក Intercept និង Slope។

13. `print("NumPy fallback:", np.round([intercept, slope], 4))`  
   **English:** Report the two coefficients, not inference statistics.  
   **ខ្មែរ:** បង្ហាញមេគុណពីរ មិនមែនស្ថិតិសន្និដ្ឋានទេ។

**Note / ចំណាំ**
The statsmodels path supplies a fitted model; the fallback checks coefficients only (38.5, 10.5).
វិធី statsmodels ផ្តល់ Model ពេញលេញ។ វិធីជំនួសផ្ទៀងផ្ទាត់តែមេគុណ (38.5, 10.5) ប៉ុណ្ណោះ។


## 1.4 — Installation and setup
### ការដំឡើង និងកំណត់បរិស្ថាន

**Interpreter, environment and package**

The interpreter runs Python code; an environment isolates installed packages; a package is reusable software. Miniconda/conda or Python venv/pip can manage environments.

Interpreter ដំណើរការ Python Code, Environment បំបែក Packages តាម Project, Package ជាកម្មវិធីប្រើឡើងវិញ។ អាចប្រើ Miniconda/conda ឬ venv/pip។

**Windows, Linux and macOS**

Choose the installer appropriate to your operating system and CPU architecture. On Windows use PowerShell/Anaconda Prompt; on Linux/macOS use a terminal.

ជ្រើស Installer តាមប្រព័ន្ធប្រតិបត្តិការ និងស្ថាបត្យកម្ម CPU។ Windows ប្រើ PowerShell/Anaconda Prompt, Linux/macOS ប្រើ Terminal។

**IDE versus notebook**

An IDE helps manage files, edit, run and debug programs; notebooks are especially useful for exploratory analysis and notes.

IDE ជួយគ្រប់គ្រង File កែ Run និង Debug កម្មវិធី។ Notebook មានប្រយោជន៍សម្រាប់សាកល្បងទិន្នន័យ និងកត់ត្រាមេរៀន។



## 1.5 — Community and conferences
### សហគមន៍ និងសន្និសីទ

**Open-source community**

Use official documentation, package issue trackers, community forums and conferences such as PyData and SciPy for learning and sharing reproducible problems.

ប្រើឯកសារផ្លូវការ Issue Tracker វេទិកា និងសន្និសីទដូចជា PyData និង SciPy សម្រាប់រៀន និងចែករំលែកបញ្ហាដែលអាចបង្កើតឡើងវិញ។

**Asking for help**

Include the smallest reproducible example, package versions, traceback, expected behavior and actual behavior. Never share private data or secrets.

ពេលសួរជំនួយ ផ្តល់កូដតូចបំផុតដែលបង្កើតបញ្ហាឡើងវិញ ជំនាន់ Packages, Traceback និងលទ្ធផលរំពឹងទុក/ពិត។ មិនត្រូវចែកទិន្នន័យឯកជន ឬព័ត៌មានសម្ងាត់។



## 1.6 — Navigating the book
### របៀបសិក្សាសៀវភៅ

**Five categories of work**

Input/output, preparation, transformation, modeling/computation, presentation. These steps may repeat as you learn more about the data.

ការងារ ៥ ប្រភេទ៖ អាន/សរសេរ ទិន្នន័យ, រៀបចំ, បម្លែង, បង្កើត Model/គណនា និងបង្ហាញ។ ដំណាក់កាលទាំងនេះអាចធ្វើម្តងហើយម្តងទៀត។

**Imports and display conventions**

Common aliases are np, pd, plt, sns and sm. Display settings change printed representation, not stored numeric values. Avoid wildcard imports.

Alias ទូទៅ np, pd, plt, sns និង sm។ ការកំណត់ Display ប្តូររបៀបបង្ហាញ មិនប្តូរតម្លៃក្នុង Memory។ ជៀសវាង Wildcard Import។

**Data for examples**

The textbook has companion datasets. This package instead uses small, fictional datasets so that the exercises run without an internet connection.

សៀវភៅមានទិន្នន័យ Companion។ កញ្ចប់នេះប្រើទិន្នន័យសិប្បនិម្មិតតូចៗ ដើម្បីអនុវត្តដោយមិនចាំបាច់ប្រើ Internet ក្រៅពីការដំឡើង Package។



### Example 26 — Match textbook display conventions

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import numpy as np
import pandas as pd
pd.options.display.max_columns = 20
pd.options.display.max_rows = 20
pd.options.display.max_colwidth = 80
np.set_printoptions(precision=4, suppress=True)
a = np.array([1.123456789, 2.987654321])
print(a)
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[1.1235 2.9877]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

3. `pd.options.display.max_columns = 20`  
   **English:** Allow up to 20 displayed columns before truncation.  
   **ខ្មែរ:** កំណត់ជួរឈរបង្ហាញរហូតដល់ 20 មុនកាត់ខ្លី។

4. `pd.options.display.max_rows = 20`  
   **English:** Allow up to 20 displayed rows before truncation.  
   **ខ្មែរ:** កំណត់ជួរដេកបង្ហាញរហូតដល់ 20 មុនកាត់ខ្លី។

5. `pd.options.display.max_colwidth = 80`  
   **English:** Set the maximum displayed column text width.  
   **ខ្មែរ:** កំណត់ទទឹងអត្ថបទបង្ហាញក្នុងជួរឈររហូតដល់ 80។

6. `np.set_printoptions(precision=4, suppress=True)`  
   **English:** Set display precision and suppress scientific notation for small numbers where applicable.  
   **ខ្មែរ:** កំណត់ភាពលម្អិតក្នុងការបង្ហាញលេខ និងជៀសវាង Scientific Notation តាមការកំណត់។

7. `a = np.array([1.123456789, 2.987654321])`  
   **English:** Create an array containing high-precision values.  
   **ខ្មែរ:** បង្កើតអារេដែលមានតម្លៃទសភាគច្រើនខ្ទង់។

8. `print(a)`  
   **English:** Print using the changed display options; underlying values remain unchanged.  
   **ខ្មែរ:** បង្ហាញតាមការកំណត់ថ្មី ប៉ុន្តែតម្លៃក្នុង Memory មិនបានប្តូរ។


### Example 27 — Check the current working directory

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import os
print(os.getcwd())
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
(Run this cell to see your current working directory.)
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import os`  
   **English:** Import Python’s operating system module.  
   **ខ្មែរ:** នាំចូល Module os សម្រាប់ធ្វើការជាមួយប្រព័ន្ធប្រតិបត្តិការ។

2. `print(os.getcwd())`  
   **English:** Get and display the current working directory.  
   **ខ្មែរ:** បង្ហាញទីតាំង Folder បច្ចុប្បន្ន។


### Example 28 — Standard aliases

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from importlib.util import find_spec
if find_spec("seaborn") is not None:
    import seaborn as sns
if find_spec("statsmodels") is not None:
    import statsmodels.api as sm
print(np.arange(5))
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
[0 1 2 3 4]
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Use the conventional alias np.  
   **ខ្មែរ:** ប្រើឈ្មោះខ្លី np សម្រាប់ NumPy។

2. `import pandas as pd`  
   **English:** Use pd for pandas.  
   **ខ្មែរ:** ប្រើ pd សម្រាប់ pandas។

3. `import matplotlib.pyplot as plt`  
   **English:** Use plt for plotting.  
   **ខ្មែរ:** ប្រើ plt សម្រាប់ pyplot។

4. `from importlib.util import find_spec`  
   **English:** Import a package availability check.  
   **ខ្មែរ:** នាំចូលឧបករណ៍ពិនិត្យ Package។

5. `if find_spec("seaborn") is not None:`  
   **English:** Check for optional seaborn.  
   **ខ្មែរ:** ពិនិត្យថាមាន seaborn។

6. `import seaborn as sns`  
   **English:** Use sns as its conventional alias.  
   **ខ្មែរ:** ប្រើ sns ជាឈ្មោះខ្លី។

7. `if find_spec("statsmodels") is not None:`  
   **English:** Check for optional statsmodels.  
   **ខ្មែរ:** ពិនិត្យថាមាន statsmodels។

8. `import statsmodels.api as sm`  
   **English:** Use sm for its main modeling API.  
   **ខ្មែរ:** ប្រើ sm សម្រាប់ API នៃ statsmodels។

9. `print(np.arange(5))`  
   **English:** Create and print integers 0 to 4.  
   **ខ្មែរ:** បង្កើត និងបង្ហាញចំនួនពី 0 ដល់ 4។

**Note / ចំណាំ**
Prefer explicit aliases instead of wildcard imports.
គួរប្រើ Alias ដែលច្បាស់លាស់ ជំនួសការនាំចូលដោយ wildcard។


## Mini project — Student examination analysis
### គម្រោងវិភាគពិន្ទុសិស្ស

**Workflow**

Build a DataFrame, remove exact duplicates, handle the missing score for this toy dataset, calculate statistics, group by class, and visualize. Report limitations; a tiny group difference is descriptive, not evidence of population differences.

បង្កើត DataFrame លុបទិន្នន័យស្ទួន ដោះស្រាយពិន្ទុបាត់សម្រាប់ឧទាហរណ៍នេះ គណនាស្ថិតិ បែងក្រុមតាមថ្នាក់ និងបង្ហាញក្រាប។ ត្រូវរាយការណ៍ដែនកំណត់៖ ភាពខុសគ្នាក្រុមតូចគ្រាន់តែពណ៌នា មិនមែនភស្តុតាងសម្រាប់ប្រជាជនទាំងមូល។



### Example 29 — Complete student-data workflow

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។



```python
import pandas as pd
import matplotlib.pyplot as plt
data = {"Name": ["Dara", "Sokha", "Bopha", "Vanna", "Dara", "Ravy"],
        "Class": ["A", "A", "B", "B", "A", "B"],
        "Score": [85, 90, 75, None, 85, 95]}
df = pd.DataFrame(data)
df = df.drop_duplicates()
df = df.dropna(subset=["Score"])
mean = df["Score"].mean()
median = df["Score"].median()
maximum = df["Score"].max()
minimum = df["Score"].min()
class_average = df.groupby("Class")["Score"].mean()
print(mean, median, maximum, minimum)
print(class_average)
plt.bar(df["Name"], df["Score"])
plt.ylim(0, 100)
plt.title("Student Examination Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.show()
```


**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

```text
86.25 87.5 95.0 75.0
Class
A    87.5
B    85.0
Name: Score, dtype: float64
```


**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas for data preparation.  
   **ខ្មែរ:** នាំចូល pandas សម្រាប់រៀបចំទិន្នន័យ។

2. `import matplotlib.pyplot as plt`  
   **English:** Import pyplot for plotting.  
   **ខ្មែរ:** នាំចូល pyplot សម្រាប់គូសក្រាប។

3. `data = {"Name": ["Dara", "Sokha", "Bopha", "Vanna", "Dara", "Ravy"],`  
   **English:** Start a dictionary of six names.  
   **ខ្មែរ:** ចាប់ផ្តើមបង្កើត Dictionary ដែលមានឈ្មោះសិស្សប្រាំមួយ។

4. `"Class": ["A", "A", "B", "B", "A", "B"],`  
   **English:** Associate each record with a class.  
   **ខ្មែរ:** ភ្ជាប់កំណត់ត្រានីមួយៗជាមួយឈ្មោះថ្នាក់។

5. `"Score": [85, 90, 75, None, 85, 95]}`  
   **English:** Enter the scores; None marks a missing score.  
   **ខ្មែរ:** ផ្តល់ពិន្ទុ។ None សម្គាល់ទិន្នន័យបាត់។

6. `df = pd.DataFrame(data)`  
   **English:** Convert the dictionary into a table.  
   **ខ្មែរ:** បម្លែង Dictionary ទៅជា DataFrame។

7. `df = df.drop_duplicates()`  
   **English:** Remove identical rows (one Dara record).  
   **ខ្មែរ:** លុបជួរដេកស្ទួន ដូចជាកំណត់ត្រា Dara មួយ។

8. `df = df.dropna(subset=["Score"])`  
   **English:** Remove records with missing Score for this toy example.  
   **ខ្មែរ:** លុបកំណត់ត្រាដែល Score បាត់សម្រាប់ឧទាហរណ៍នេះ។

9. `mean = df["Score"].mean()`  
   **English:** Compute the mean of retained scores.  
   **ខ្មែរ:** គណនាមធ្យមភាគពិន្ទុដែលនៅសល់។

10. `median = df["Score"].median()`  
   **English:** Compute the middle-value summary.  
   **ខ្មែរ:** គណនាមេដ្យាននៃពិន្ទុ។

11. `maximum = df["Score"].max()`  
   **English:** Find the largest score.  
   **ខ្មែរ:** រកពិន្ទុខ្ពស់បំផុត។

12. `minimum = df["Score"].min()`  
   **English:** Find the smallest score.  
   **ខ្មែរ:** រកពិន្ទុទាបបំផុត។

13. `class_average = df.groupby("Class")["Score"].mean()`  
   **English:** Compute a separate mean for each class.  
   **ខ្មែរ:** គណនាមធ្យមភាគពិន្ទុតាមថ្នាក់នីមួយៗ។

14. `print(mean, median, maximum, minimum)`  
   **English:** Print four descriptive statistics.  
   **ខ្មែរ:** បង្ហាញស្ថិតិសង្ខេបទាំងបួន។

15. `print(class_average)`  
   **English:** Display class-level means.  
   **ខ្មែរ:** បង្ហាញមធ្យមភាគតាមថ្នាក់។

16. `plt.bar(df["Name"], df["Score"])`  
   **English:** Draw one bar per student.  
   **ខ្មែរ:** គូសសសរមួយសម្រាប់សិស្សនីមួយៗ។

17. `plt.ylim(0, 100)`  
   **English:** Set the vertical axis to the full range of scores.  
   **ខ្មែរ:** កំណត់អ័ក្សឈរពី 0 ដល់ 100។

18. `plt.title("Student Examination Scores")`  
   **English:** Set the chart title.  
   **ខ្មែរ:** ដាក់ចំណងជើងក្រាប។

19. `plt.xlabel("Student")`  
   **English:** Label the horizontal axis.  
   **ខ្មែរ:** ដាក់ឈ្មោះអ័ក្សដេក។

20. `plt.ylabel("Score")`  
   **English:** Label the vertical axis.  
   **ខ្មែរ:** ដាក់ឈ្មោះអ័ក្សឈរ។

21. `plt.show()`  
   **English:** Display the chart.  
   **ខ្មែរ:** បង្ហាញក្រាប។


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


