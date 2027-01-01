### Example 21 — Probability distribution

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 21_probability_distribution.py

~~~python
from scipy.stats import norm
p = norm.cdf(1.96)
print(p)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
0.9750021048517795
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.stats import norm`  
   **English:** Import the standard normal distribution object.  
   **ខ្មែរ:** នាំចូលបំណែងចែកណរម៉ាល់ស្តង់ដា។

2. `p = norm.cdf(1.96)`  
   **English:** Evaluate the cumulative probability at z=1.96.  
   **ខ្មែរ:** គណនាប្រូបាបសន្សំពីខាងឆ្វេងរហូតដល់ z ស្មើ 1.96។

3. `print(p)`  
   **English:** Print the probability (approximately 97.5%).  
   **ខ្មែរ:** បង្ហាញប្រូបាបប្រហែល 97.5 ភាគរយ។
