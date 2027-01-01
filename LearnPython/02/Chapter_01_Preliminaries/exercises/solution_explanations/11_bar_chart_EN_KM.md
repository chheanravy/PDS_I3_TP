### Exercise 11 — Bar chart

**Problem:** Create a bar chart comparing scores Math=80, Physics=85, Python=95; include title and labels.

**ប្រធានលំហាត់៖** គូសក្រាបសសរប្រៀបធៀបពិន្ទុ Math=80, Physics=85, Python=95 មានចំណងជើង និងស្លាកអ័ក្ស។

**Solution reasoning:** Three categories require a bar chart. Python has the tallest bar.

**គំនិតដំណោះស្រាយ៖** ទិន្នន័យបីប្រភេទសមស្របនឹងក្រាបសសរ។ Python មានសសរខ្ពស់ជាងគេ។

**Python file / ឯកសារកូដ៖** 11_bar_chart.py

~~~python
import matplotlib.pyplot as plt
subjects = ["Math", "Physics", "Python"]
scores = [80, 85, 95]
plt.figure(figsize=(6, 4))
plt.bar(subjects, scores, color=["#386cb0", "#48a9a6", "#e39d32"])
plt.title("Scores by subject")
plt.ylabel("Score")
plt.ylim(0, 100)
plt.tight_layout()
plt.show()
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[Chart displayed inline / ក្រាបបង្ហាញក្រោម Cell]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import matplotlib.pyplot as plt`  
   **English:** Import pyplot.  
   **ខ្មែរ:** នាំចូល pyplot។

2. `subjects = ["Math", "Physics", "Python"]`  
   **English:** List the categories.  
   **ខ្មែរ:** កំណត់ប្រភេទមុខវិជ្ជា។

3. `scores = [80, 85, 95]`  
   **English:** List the scores.  
   **ខ្មែរ:** កំណត់ពិន្ទុ។

4. `plt.figure(figsize=(6, 4))`  
   **English:** Create a new figure.  
   **ខ្មែរ:** បង្កើត Figure ថ្មី។

5. `plt.bar(subjects, scores, color=["#386cb0", "#48a9a6", "#e39d32"])`  
   **English:** Draw colored bars.  
   **ខ្មែរ:** គូសសសរពណ៌។

6. `plt.title("Scores by subject")`  
   **English:** Set the title.  
   **ខ្មែរ:** ដាក់ចំណងជើង។

7. `plt.ylabel("Score")`  
   **English:** Label the y-axis.  
   **ខ្មែរ:** ដាក់ស្លាកអ័ក្សឈរ។

8. `plt.ylim(0, 100)`  
   **English:** Set limits to the score range.  
   **ខ្មែរ:** កំណត់ដែនពិន្ទុពី 0 ដល់ 100។

9. `plt.tight_layout()`  
   **English:** Improve spacing.  
   **ខ្មែរ:** កែចន្លោះក្រាប។

10. `plt.show()`  
   **English:** Display the figure.  
   **ខ្មែរ:** បង្ហាញក្រាប។

**Standalone Python plot-saving addition / ការបន្ថែមសម្រាប់ Python File**

The standalone file adds Path, creates the chapter01_outputs directory, saves the figure as a PNG, prints its path and displays it. The notebook displays the figure inline.

File Python បន្ថែម Path, បង្កើតថត chapter01_outputs, រក្សាទុកក្រាបជា PNG បង្ហាញទីតាំង និងបង្ហាញក្រាប។ ក្នុង Notebook ក្រាបបង្ហាញក្រោម Cell។
