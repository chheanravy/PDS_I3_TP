### Example 17 — Integration

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 17_integration.py

~~~python
from scipy.integrate import quad
def f(x):
    return x ** 2
value, error = quad(f, 0, 2)
print(value)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
2.666666666666667
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.integrate import quad`  
   **English:** Import the numerical quadrature function.  
   **ខ្មែរ:** នាំចូល Function សម្រាប់គណនាអាំងតេក្រាល។

2. `def f(x):`  
   **English:** Define an integrand with variable x.  
   **ខ្មែរ:** កំណត់អនុគមន៍ដែលមានអថេរ x។

3. `return x ** 2`  
   **English:** Return x squared.  
   **ខ្មែរ:** ត្រឡប់តម្លៃ x លើកជាពីរ។

4. `value, error = quad(f, 0, 2)`  
   **English:** Integrate f from 0 to 2; also obtain an error estimate.  
   **ខ្មែរ:** គណនាអាំងតេក្រាលពី 0 ដល់ 2 ហើយទទួលការប៉ាន់ស្មានកំហុស។

5. `print(value)`  
   **English:** Display the integral.  
   **ខ្មែរ:** បង្ហាញលទ្ធផលអាំងតេក្រាល។
