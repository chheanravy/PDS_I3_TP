### Example 03 — Inspect array dimensions

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 03_inspect_array_dimensions.py

~~~python
import numpy as np
a = np.array([1, 2, 3])
b = np.array([[1, 2, 3], [4, 5, 6]])
print(a.ndim, b.ndim)
print(b.shape, b.size)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
1 2
(2, 3) 6
~~~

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
