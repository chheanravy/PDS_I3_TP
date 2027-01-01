### Example 16 — Notebook cell

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 16_notebook_cell.py

~~~python
import numpy as np
scores = [80, 90, 95]
print(np.mean(scores))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
88.33333333333333
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy in the active kernel.  
   **ខ្មែរ:** នាំចូល NumPy ក្នុង Kernel បច្ចុប្បន្ន។

2. `scores = [80, 90, 95]`  
   **English:** Create a list of three scores.  
   **ខ្មែរ:** បង្កើត List ពិន្ទុបី។

3. `print(np.mean(scores))`  
   **English:** Calculate the mean and print it explicitly in both a script and notebook.  
   **ខ្មែរ:** គណនាមធ្យមភាគ ហើយប្រើ print ដើម្បីបង្ហាញលទ្ធផលទាំងក្នុង Script និង Notebook។
