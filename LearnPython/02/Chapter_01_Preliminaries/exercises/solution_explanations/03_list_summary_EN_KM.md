### Exercise 03 — List summary

**Problem:** Analyze scores [75, 88, 92, 65, 80]: count, mean, maximum and minimum.

**ប្រធានលំហាត់៖** វិភាគពិន្ទុ [75, 88, 92, 65, 80] រកចំនួន មធ្យមភាគ អតិបរមា និងអប្បបរមា។

**Solution reasoning:** Sum the five scores and divide by 5; use max/min to identify extremes.

**គំនិតដំណោះស្រាយ៖** បូកពិន្ទុទាំងប្រាំចែកនឹង 5; ប្រើ max/min រកតម្លៃខ្ពស់ និងទាប។

**Python file / ឯកសារកូដ៖** 03_list_summary.py

~~~python
scores = [75, 88, 92, 65, 80]
print("Count:", len(scores))
print("Mean:", sum(scores) / len(scores))
print("Max/min:", max(scores), min(scores))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Count: 5
Mean: 80.0
Max/min: 92 65
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `scores = [75, 88, 92, 65, 80]`  
   **English:** Store five scores.  
   **ខ្មែរ:** រក្សាទុកពិន្ទុប្រាំ។

2. `print("Count:", len(scores))`  
   **English:** Count list items.  
   **ខ្មែរ:** រាប់ចំនួនធាតុ។

3. `print("Mean:", sum(scores) / len(scores))`  
   **English:** Divide the sum by the count.  
   **ខ្មែរ:** បូកតម្លៃ រួចចែកនឹងចំនួន។

4. `print("Max/min:", max(scores), min(scores))`  
   **English:** Print largest and smallest values.  
   **ខ្មែរ:** បង្ហាញតម្លៃធំបំផុត និងតូចបំផុត។
