### Exercise 08 — Word frequencies

**Problem:** Count words in 'data python data analytics python data' and find the most common word.

**ប្រធានលំហាត់៖** រាប់ពាក្យក្នុង 'data python data analytics python data' និងរកពាក្យដែលច្រើនបំផុត។

**Solution reasoning:** Split the string on whitespace, count each word, then rank counts; data occurs three times.

**គំនិតដំណោះស្រាយ៖** បំបែក String តាមចន្លោះ រួចរាប់ពាក្យ។ data មានបីដង។

**Python file / ឯកសារកូដ៖** 08_word_frequencies.py

~~~python
from collections import Counter
text = "data python data analytics python data"
counts = Counter(text.split())
print(counts)
print("Most common:", counts.most_common(1))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Counter({'data': 3, 'python': 2, 'analytics': 1})
Most common: [('data', 3)]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from collections import Counter`  
   **English:** Import Counter.  
   **ខ្មែរ:** នាំចូល Counter។

2. `text = "data python data analytics python data"`  
   **English:** Store a text sample.  
   **ខ្មែរ:** រក្សាទុកអត្ថបទគំរូ។

3. `counts = Counter(text.split())`  
   **English:** Split and count words.  
   **ខ្មែរ:** បំបែក និងរាប់ពាក្យ។

4. `print(counts)`  
   **English:** Show frequencies.  
   **ខ្មែរ:** បង្ហាញប្រេកង់។

5. `print("Most common:", counts.most_common(1))`  
   **English:** Show the largest count.  
   **ខ្មែរ:** បង្ហាញពាក្យដែលច្រើនបំផុត។
