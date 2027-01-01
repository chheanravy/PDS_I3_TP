### Exercise 05 — Element-wise versus matrix product

**Problem:** For A=[[1,2],[3,4]] and B=[[2,0],[1,2]], calculate A*B and A@B.

**ប្រធានលំហាត់៖** ចំពោះ A និង B ខាងលើ គណនា A*B និង A@B។

**Solution reasoning:** Element-wise multiplies same-position entries; matrix product uses row-by-column dot products.

**គំនិតដំណោះស្រាយ៖** គុណធាតុជាគូតាមទីតាំង; Matrix Product ប្រើផលបូកគុណជួរដេក និងជួរឈរ។

**Python file / ឯកសារកូដ៖** 05_element_wise_versus_matrix_product.py

~~~python
import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 2]])
print("Element-wise:", A * B, sep="\n")
print("Matrix product:", A @ B, sep="\n")
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Element-wise:
[[2 0]
 [3 8]]
Matrix product:
[[ 4  4]
 [10  8]]
~~~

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
