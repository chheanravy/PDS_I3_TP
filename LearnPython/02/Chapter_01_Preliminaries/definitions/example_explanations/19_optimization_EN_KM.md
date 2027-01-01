### Example 19 — Optimization

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 19_optimization.py

~~~python
from scipy.optimize import minimize_scalar
def f(x):
    return (x - 3) ** 2 + 2
result = minimize_scalar(f)
print(round(result.x, 4), round(result.fun, 4))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
3.0 2.0
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.optimize import minimize_scalar`  
   **English:** Import a one-variable optimizer.  
   **ខ្មែរ:** នាំចូល Function ស្វែងរកអប្បបរមានៃអនុគមន៍អថេរមួយ។

2. `def f(x):`  
   **English:** Define the objective function.  
   **ខ្មែរ:** កំណត់អនុគមន៍ដែលត្រូវបម្លែងទៅរកអប្បបរមា។

3. `return (x - 3) ** 2 + 2`  
   **English:** Return the squared distance from 3 plus 2.  
   **ខ្មែរ:** គណនាការេនៃគម្លាតពី 3 បូក 2។

4. `result = minimize_scalar(f)`  
   **English:** Find an approximate minimizing point.  
   **ខ្មែរ:** រកតម្លៃ x ដែលធ្វើឱ្យអនុគមន៍មានអប្បបរមា។

5. `print(round(result.x, 4), round(result.fun, 4))`  
   **English:** Print the minimizing x and function value, rounded.  
   **ខ្មែរ:** បង្ហាញតម្លៃ x និងតម្លៃអនុគមន៍ ដោយបង្គត់។
