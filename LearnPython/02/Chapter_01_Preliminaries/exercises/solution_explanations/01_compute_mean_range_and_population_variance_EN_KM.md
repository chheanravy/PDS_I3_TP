### Exercise 01 — Compute mean, range and population variance

**Problem:** For [70, 80, 90], calculate the mean, range and population variance.

**ប្រធានលំហាត់៖** ចំពោះ [70, 80, 90] គណនាមធ្យមភាគ ដែនទិន្នន័យ និងវ៉ារ្យង់ប្រជាជន។

**Solution reasoning:** Mean = 240/3 = 80; range = 90−70 = 20; population variance = (100+0+100)/3 ≈ 66.67.

**គំនិតដំណោះស្រាយ៖** មធ្យមភាគ = 240/3 = 80; Range = 90−70 = 20; Variance = (100+0+100)/3 ≈ 66.67។

**Python file / ឯកសារកូដ៖** 01_compute_mean_range_and_population_variance.py

~~~python
import numpy as np
x = np.array([70, 80, 90])
print(np.mean(x))
print(np.max(x) - np.min(x))
print(round(np.var(x), 2))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
80.0
20
66.67
~~~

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
