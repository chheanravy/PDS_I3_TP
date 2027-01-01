### Exercise 14 — Classification

**Problem:** Train a decision tree on toy scores 20,40,60,90 with labels Fail,Fail,Pass,Pass; predict 75.

**ប្រធានលំហាត់៖** បង្រៀន Decision Tree លើពិន្ទុគំរូ 20,40,60,90 ជាមួយ Label Fail,Fail,Pass,Pass ហើយព្យាករណ៍ 75។

**Solution reasoning:** A threshold between 40 and 60 divides the training classes; 75 is Pass. This is not a validated model.

**គំនិតដំណោះស្រាយ៖** Threshold រវាង 40 និង 60 បំបែកក្រុម Training; 75 ជា Pass។ វាមិនមែន Model ដែលបានវាយតម្លៃពិតទេ។

**Python file / ឯកសារកូដ៖** 14_classification.py

~~~python
from sklearn.tree import DecisionTreeClassifier
X = [[20], [40], [60], [90]]
y = ["Fail", "Fail", "Pass", "Pass"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print(model.predict([[75]])[0])
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Pass
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.tree import DecisionTreeClassifier`  
   **English:** Import a classifier.  
   **ខ្មែរ:** នាំចូល Classifier។

2. `X = [[20], [40], [60], [90]]`  
   **English:** Create a feature matrix.  
   **ខ្មែរ:** បង្កើត Matrix Features។

3. `y = ["Fail", "Fail", "Pass", "Pass"]`  
   **English:** Create target labels.  
   **ខ្មែរ:** បង្កើត Label គោលដៅ។

4. `model = DecisionTreeClassifier(random_state=42)`  
   **English:** Instantiate a reproducible tree.  
   **ខ្មែរ:** បង្កើត Tree មាន Seed ថេរ។

5. `model.fit(X, y)`  
   **English:** Train using labeled examples.  
   **ខ្មែរ:** បង្រៀន Model ដោយទិន្នន័យមាន Label។

6. `print(model.predict([[75]])[0])`  
   **English:** Predict one new example.  
   **ខ្មែរ:** ព្យាករណ៍ទិន្នន័យថ្មីមួយ។
