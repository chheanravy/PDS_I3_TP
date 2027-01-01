### Example 18 — Linear system

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 18_linear_system.py

~~~python
from scipy.linalg import solve
A = [[2, 1], [1, 3]]
b = [5, 6]
x = solve(A, b)
print(x)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[1.8 1.4]
~~~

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
