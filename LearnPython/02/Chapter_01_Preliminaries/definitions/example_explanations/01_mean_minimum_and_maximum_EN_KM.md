### Example 01 — Mean, minimum and maximum

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 01_mean_minimum_and_maximum.py

~~~python
scores = [80, 90, 75, 95, 85]
average = sum(scores) / len(scores)
highest = max(scores)
lowest = min(scores)
print(average, highest, lowest)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
85.0 95 75
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `scores = [80, 90, 75, 95, 85]`  
   **English:** Create a Python list with five scores.  
   **ខ្មែរ:** បង្កើត List ដែលផ្ទុកពិន្ទុសិស្សប្រាំនាក់។

2. `average = sum(scores) / len(scores)`  
   **English:** Divide the total by the number of observations.  
   **ខ្មែរ:** បូកពិន្ទុទាំងអស់ រួចចែកនឹងចំនួនពិន្ទុ។

3. `highest = max(scores)`  
   **English:** Find the largest value.  
   **ខ្មែរ:** រកតម្លៃពិន្ទុខ្ពស់បំផុត។

4. `lowest = min(scores)`  
   **English:** Find the smallest value.  
   **ខ្មែរ:** រកតម្លៃពិន្ទុទាបបំផុត។

5. `print(average, highest, lowest)`  
   **English:** Print all three results.  
   **ខ្មែរ:** បង្ហាញលទ្ធផលទាំងបី។
