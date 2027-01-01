### Example 10 — Matrix multiplication

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 10_matrix_multiplication.py

~~~python
import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(A @ B)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[[19 22]
 [43 50]]
~~~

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
