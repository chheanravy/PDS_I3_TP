### Example 29 — Complete student-data workflow

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 29_complete_student_data_workflow.py

~~~python
import pandas as pd
import matplotlib.pyplot as plt
data = {"Name": ["Dara", "Sokha", "Bopha", "Vanna", "Dara", "Ravy"],
        "Class": ["A", "A", "B", "B", "A", "B"],
        "Score": [85, 90, 75, None, 85, 95]}
df = pd.DataFrame(data)
df = df.drop_duplicates()
df = df.dropna(subset=["Score"])
mean = df["Score"].mean()
median = df["Score"].median()
maximum = df["Score"].max()
minimum = df["Score"].min()
class_average = df.groupby("Class")["Score"].mean()
print(mean, median, maximum, minimum)
print(class_average)
plt.bar(df["Name"], df["Score"])
plt.ylim(0, 100)
plt.title("Student Examination Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.show()
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
86.25 87.5 95.0 75.0
Class
A    87.5
B    85.0
Name: Score, dtype: float64
[Chart displayed inline / ក្រាបបង្ហាញក្រោម Cell]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas for data preparation.  
   **ខ្មែរ:** នាំចូល pandas សម្រាប់រៀបចំទិន្នន័យ។

2. `import matplotlib.pyplot as plt`  
   **English:** Import pyplot for plotting.  
   **ខ្មែរ:** នាំចូល pyplot សម្រាប់គូសក្រាប។

3. `data = {"Name": ["Dara", "Sokha", "Bopha", "Vanna", "Dara", "Ravy"],`  
   **English:** Start a dictionary of six names.  
   **ខ្មែរ:** ចាប់ផ្តើមបង្កើត Dictionary ដែលមានឈ្មោះសិស្សប្រាំមួយ។

4. `"Class": ["A", "A", "B", "B", "A", "B"],`  
   **English:** Associate each record with a class.  
   **ខ្មែរ:** ភ្ជាប់កំណត់ត្រានីមួយៗជាមួយឈ្មោះថ្នាក់។

5. `"Score": [85, 90, 75, None, 85, 95]}`  
   **English:** Enter the scores; None marks a missing score.  
   **ខ្មែរ:** ផ្តល់ពិន្ទុ។ None សម្គាល់ទិន្នន័យបាត់។

6. `df = pd.DataFrame(data)`  
   **English:** Convert the dictionary into a table.  
   **ខ្មែរ:** បម្លែង Dictionary ទៅជា DataFrame។

7. `df = df.drop_duplicates()`  
   **English:** Remove identical rows (one Dara record).  
   **ខ្មែរ:** លុបជួរដេកស្ទួន ដូចជាកំណត់ត្រា Dara មួយ។

8. `df = df.dropna(subset=["Score"])`  
   **English:** Remove records with missing Score for this toy example.  
   **ខ្មែរ:** លុបកំណត់ត្រាដែល Score បាត់សម្រាប់ឧទាហរណ៍នេះ។

9. `mean = df["Score"].mean()`  
   **English:** Compute the mean of retained scores.  
   **ខ្មែរ:** គណនាមធ្យមភាគពិន្ទុដែលនៅសល់។

10. `median = df["Score"].median()`  
   **English:** Compute the middle-value summary.  
   **ខ្មែរ:** គណនាមេដ្យាននៃពិន្ទុ។

11. `maximum = df["Score"].max()`  
   **English:** Find the largest score.  
   **ខ្មែរ:** រកពិន្ទុខ្ពស់បំផុត។

12. `minimum = df["Score"].min()`  
   **English:** Find the smallest score.  
   **ខ្មែរ:** រកពិន្ទុទាបបំផុត។

13. `class_average = df.groupby("Class")["Score"].mean()`  
   **English:** Compute a separate mean for each class.  
   **ខ្មែរ:** គណនាមធ្យមភាគពិន្ទុតាមថ្នាក់នីមួយៗ។

14. `print(mean, median, maximum, minimum)`  
   **English:** Print four descriptive statistics.  
   **ខ្មែរ:** បង្ហាញស្ថិតិសង្ខេបទាំងបួន។

15. `print(class_average)`  
   **English:** Display class-level means.  
   **ខ្មែរ:** បង្ហាញមធ្យមភាគតាមថ្នាក់។

16. `plt.bar(df["Name"], df["Score"])`  
   **English:** Draw one bar per student.  
   **ខ្មែរ:** គូសសសរមួយសម្រាប់សិស្សនីមួយៗ។

17. `plt.ylim(0, 100)`  
   **English:** Set the vertical axis to the full range of scores.  
   **ខ្មែរ:** កំណត់អ័ក្សឈរពី 0 ដល់ 100។

18. `plt.title("Student Examination Scores")`  
   **English:** Set the chart title.  
   **ខ្មែរ:** ដាក់ចំណងជើងក្រាប។

19. `plt.xlabel("Student")`  
   **English:** Label the horizontal axis.  
   **ខ្មែរ:** ដាក់ឈ្មោះអ័ក្សដេក។

20. `plt.ylabel("Score")`  
   **English:** Label the vertical axis.  
   **ខ្មែរ:** ដាក់ឈ្មោះអ័ក្សឈរ។

21. `plt.show()`  
   **English:** Display the chart.  
   **ខ្មែរ:** បង្ហាញក្រាប។

**Standalone Python plot-saving addition / ការបន្ថែមសម្រាប់ Python File**

The standalone file adds Path, creates the chapter01_outputs directory, saves the figure as a PNG, prints its path and displays it. The notebook displays the figure inline.

File Python បន្ថែម Path, បង្កើតថត chapter01_outputs, រក្សាទុកក្រាបជា PNG បង្ហាញទីតាំង និងបង្ហាញក្រាប។ ក្នុង Notebook ក្រាបបង្ហាញក្រោម Cell។
