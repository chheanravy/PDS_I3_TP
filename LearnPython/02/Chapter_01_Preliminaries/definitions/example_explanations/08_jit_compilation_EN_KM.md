### Example 08 — JIT compilation

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 08_jit_compilation.py

~~~python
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
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Numba not installed; equivalent Python result: 499500
~~~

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
