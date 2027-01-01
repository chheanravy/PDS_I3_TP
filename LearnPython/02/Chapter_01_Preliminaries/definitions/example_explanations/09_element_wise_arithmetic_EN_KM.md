### Example 09 — Element-wise arithmetic

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 09_element_wise_arithmetic.py

~~~python
import numpy as np
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])
print(a + b)
print(a - b)
print(a * b)
print(a / b)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[11 22 33]
[ 9 18 27]
[10 40 90]
[10. 10. 10.]
~~~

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
