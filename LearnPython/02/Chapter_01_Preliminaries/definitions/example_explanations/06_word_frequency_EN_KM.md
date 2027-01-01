### Example 06 — Word frequency

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 06_word_frequency.py

~~~python
from collections import Counter
text = "python data python science data python"
words = text.split()
frequency = Counter(words)
print(frequency)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Counter({'python': 3, 'data': 2, 'science': 1})
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from collections import Counter`  
   **English:** Import the standard-library Counter class.  
   **ខ្មែរ:** នាំចូល Counter ដែលមានក្នុង Python Standard Library។

2. `text = "python data python science data python"`  
   **English:** Store the example text as a string.  
   **ខ្មែរ:** ផ្ទុកអត្ថបទឧទាហរណ៍ជា String។

3. `words = text.split()`  
   **English:** Split text at whitespace into a list of words.  
   **ខ្មែរ:** បំបែកអត្ថបទតាមចន្លោះទៅជា List នៃពាក្យ។

4. `frequency = Counter(words)`  
   **English:** Count occurrences of each word.  
   **ខ្មែរ:** រាប់ចំនួនដងដែលពាក្យនីមួយៗលេចឡើង។

5. `print(frequency)`  
   **English:** Display the frequency table in dictionary-like form.  
   **ខ្មែរ:** បង្ហាញប្រេកង់ពាក្យជាទម្រង់ស្រដៀង Dictionary។
