### Example 15 — Four plot types

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 15_four_plot_types.py

~~~python
import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 2)
ax[0, 0].plot([1, 2, 3], [100, 150, 120])
ax[0, 1].bar(["Math", "Physics", "Python"], [85, 75, 95])
ax[1, 0].scatter([1, 2, 3, 4], [45, 55, 60, 75])
ax[1, 1].hist([45,50,55,60,65,70,70,75,80,80,85,90,95], bins=5)
fig.tight_layout()
plt.show()
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[Chart displayed inline / ក្រាបបង្ហាញក្រោម Cell]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import matplotlib.pyplot as plt`  
   **English:** Import Matplotlib’s plotting interface.  
   **ខ្មែរ:** នាំចូល pyplot ជា plt សម្រាប់គូសក្រាប។

2. `fig, ax = plt.subplots(2, 2)`  
   **English:** Create a figure with four axes in a 2-by-2 grid.  
   **ខ្មែរ:** បង្កើត Figure ដែលមាន Axes បួនក្នុងក្រឡា 2 គុណ 2។

3. `ax[0, 0].plot([1, 2, 3], [100, 150, 120])`  
   **English:** Draw a line connecting ordered values.  
   **ខ្មែរ:** គូសក្រាបបន្ទាត់ភ្ជាប់តម្លៃតាមលំដាប់។

4. `ax[0, 1].bar(["Math", "Physics", "Python"], [85, 75, 95])`  
   **English:** Compare three categories using bars.  
   **ខ្មែរ:** ប្រៀបធៀបមុខវិជ្ជាបីដោយក្រាបសសរ។

5. `ax[1, 0].scatter([1, 2, 3, 4], [45, 55, 60, 75])`  
   **English:** Plot pairs of numerical observations.  
   **ខ្មែរ:** បង្ហាញគូទិន្នន័យជាលេខដោយចំណុច។

6. `ax[1, 1].hist([45,50,55,60,65,70,70,75,80,80,85,90,95], bins=5)`  
   **English:** Count observations in five equal-width intervals.  
   **ខ្មែរ:** រាប់ប្រេកង់ពិន្ទុតាមចន្លោះទទឹងស្មើគ្នាប្រាំ។

7. `fig.tight_layout()`  
   **English:** Adjust spacing between subplots.  
   **ខ្មែរ:** កែចន្លោះរវាងក្រាបរង។

8. `plt.show()`  
   **English:** Display the figure.  
   **ខ្មែរ:** បង្ហាញ Figure។

**Standalone Python plot-saving addition / ការបន្ថែមសម្រាប់ Python File**

The standalone file adds Path, creates the chapter01_outputs directory, saves the figure as a PNG, prints its path and displays it. The notebook displays the figure inline.

File Python បន្ថែម Path, បង្កើតថត chapter01_outputs, រក្សាទុកក្រាបជា PNG បង្ហាញទីតាំង និងបង្ហាញក្រាប។ ក្នុង Notebook ក្រាបបង្ហាញក្រោម Cell។
