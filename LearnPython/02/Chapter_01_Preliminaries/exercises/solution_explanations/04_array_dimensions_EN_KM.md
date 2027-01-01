### Exercise 04 — Array dimensions

**Problem:** Create a 2×3 array with values 1 to 6, report ndim, shape and size.

**ប្រធានលំហាត់៖** បង្កើត Array 2×3 មានតម្លៃពី 1 ដល់ 6 រក ndim, shape និង size។

**Solution reasoning:** Two axes; shape (2,3); six elements.

**គំនិតដំណោះស្រាយ៖** មានអ័ក្សពីរ Shape (2,3) និងធាតុប្រាំមួយ។

**Python file / ឯកសារកូដ៖** 04_array_dimensions.py

~~~python
import numpy as np
a = np.arange(1, 7).reshape(2, 3)
print(a)
print(a.ndim, a.shape, a.size)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[[1 2 3]
 [4 5 6]]
2 (2, 3) 6
~~~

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
