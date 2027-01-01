### Exercise 13 — Solve equations

**Problem:** Solve x+y=7 and 2x−y=2 using SciPy; verify Ax=b.

**ប្រធានលំហាត់៖** ដោះស្រាយ x+y=7 និង 2x−y=2 ដោយ SciPy និងផ្ទៀងផ្ទាត់ Ax=b។

**Solution reasoning:** Adding equations gives 3x=9, so x=3 and y=4.

**គំនិតដំណោះស្រាយ៖** បូកសមីការទាំងពីរបាន 3x=9 ដូច្នេះ x=3 និង y=4។

**Python file / ឯកសារកូដ៖** 13_solve_equations.py

~~~python
import numpy as np
from scipy.linalg import solve
A = np.array([[1, 1], [2, -1]])
b = np.array([7, 2])
x = solve(A, b)
print("Solution:", x)
print("Verified:", np.allclose(A @ x, b))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Solution: [3. 4.]
Verified: True
~~~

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
