### Exercise 12 — Definite integral

**Problem:** Approximate the integral of 2x+1 on [0,3] using SciPy.

**ប្រធានលំហាត់៖** គណនាអាំងតេក្រាលនៃ 2x+1 ចន្លោះ [0,3] ដោយ SciPy។

**Solution reasoning:** The antiderivative is x²+x; evaluate at 3 and 0 to get 12.

**គំនិតដំណោះស្រាយ៖** ព្រីមីទីវគឺ x²+x; គណនាត្រឹម 3 និង 0 ទទួល 12។

**Python file / ឯកសារកូដ៖** 12_definite_integral.py

~~~python
from scipy.integrate import quad
def f(x):
    return 2 * x + 1
area, error = quad(f, 0, 3)
print("Integral:", round(area, 4))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Integral: 12.0
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.integrate import quad`  
   **English:** Import the numerical integrator.  
   **ខ្មែរ:** នាំចូលឧបករណ៍អាំងតេក្រាល។

2. `def f(x):`  
   **English:** Define the function.  
   **ខ្មែរ:** កំណត់អនុគមន៍។

3. `return 2 * x + 1`  
   **English:** Return 2x+1.  
   **ខ្មែរ:** ត្រឡប់តម្លៃ 2x+1។

4. `area, error = quad(f, 0, 3)`  
   **English:** Integrate from 0 to 3; receive error estimate.  
   **ខ្មែរ:** គណនាពី 0 ដល់ 3 និងទទួលការប៉ាន់ស្មានកំហុស។

5. `print("Integral:", round(area, 4))`  
   **English:** Print the rounded integral.  
   **ខ្មែរ:** បង្ហាញលទ្ធផលបង្គត់។
