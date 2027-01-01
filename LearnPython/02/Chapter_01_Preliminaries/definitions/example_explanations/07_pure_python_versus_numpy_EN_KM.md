### Example 07 — Pure Python versus NumPy

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 07_pure_python_versus_numpy.py

~~~python
import numpy as np
numbers = [1, 2, 3, 4, 5]
result = []
for x in numbers:
    result.append(x * 2)
print(result)
arr = np.array(numbers)
print(arr * 2)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[2, 4, 6, 8, 10]
[ 2  4  6  8 10]
~~~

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
