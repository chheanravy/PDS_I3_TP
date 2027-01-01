### Example 22 — Classification

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 22_classification.py

~~~python
from sklearn.tree import DecisionTreeClassifier
X = [[20], [35], [45], [60], [80], [95]]
y = ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print(model.predict([[70]]))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
['Pass']
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.tree import DecisionTreeClassifier`  
   **English:** Import a decision-tree classification model.  
   **ខ្មែរ:** នាំចូល Model Decision Tree សម្រាប់ Classification។

2. `X = [[20], [35], [45], [60], [80], [95]]`  
   **English:** Build a two-dimensional feature matrix.  
   **ខ្មែរ:** បង្កើត Feature Matrix ពីរវិមាត្រ មានពិន្ទុជាអថេរបញ្ចូល។

3. `y = ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]`  
   **English:** Supply one target label per observation.  
   **ខ្មែរ:** ផ្តល់ចម្លើយជាប់ ឬធ្លាក់សម្រាប់កំណត់ត្រានីមួយៗ។

4. `model = DecisionTreeClassifier(random_state=42)`  
   **English:** Create a model; use a fixed seed for reproducibility.  
   **ខ្មែរ:** បង្កើត Model ដោយកំណត់ Seed សម្រាប់ការធ្វើឡើងវិញ។

5. `model.fit(X, y)`  
   **English:** Train using features X and labels y.  
   **ខ្មែរ:** បង្រៀន Model ដោយប្រើ X និងចម្លើយ y។

6. `print(model.predict([[70]]))`  
   **English:** Predict a label for score 70.  
   **ខ្មែរ:** ព្យាករណ៍ថាពិន្ទុ 70 ជាប់ ឬធ្លាក់។
