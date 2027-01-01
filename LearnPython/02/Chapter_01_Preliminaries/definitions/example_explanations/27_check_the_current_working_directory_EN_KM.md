### Example 27 — Check the current working directory

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 27_check_the_current_working_directory.py

~~~python
import os
print(os.getcwd())
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Run the program to see your current working directory. / Run កូដដើម្បីឃើញទីតាំង Working Directory។
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import os`  
   **English:** Import Python’s operating system module.  
   **ខ្មែរ:** នាំចូល Module os សម្រាប់ធ្វើការជាមួយប្រព័ន្ធប្រតិបត្តិការ។

2. `print(os.getcwd())`  
   **English:** Get and display the current working directory.  
   **ខ្មែរ:** បង្ហាញទីតាំង Folder បច្ចុប្បន្ន។
