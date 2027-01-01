### Example 23 — Linear regression

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 23_linear_regression.py

~~~python
from sklearn.linear_model import LinearRegression
X = [[1], [2], [3], [4], [5]]
y = [50, 60, 70, 80, 90]
model = LinearRegression()
model.fit(X, y)
print(model.predict([[6]]))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[100.]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.linear_model import LinearRegression`  
   **English:** Import linear regression.  
   **ខ្មែរ:** នាំចូល Linear Regression។

2. `X = [[1], [2], [3], [4], [5]]`  
   **English:** Create the study-hours feature matrix.  
   **ខ្មែរ:** បង្កើត Feature Matrix សម្រាប់ចំនួនម៉ោងរៀន។

3. `y = [50, 60, 70, 80, 90]`  
   **English:** Provide the matching observed scores.  
   **ខ្មែរ:** ផ្តល់ពិន្ទុដែលត្រូវគ្នានឹងម៉ោងរៀន។

4. `model = LinearRegression()`  
   **English:** Instantiate an untrained model.  
   **ខ្មែរ:** បង្កើត Model ដែលមិនទាន់បានបង្រៀន។

5. `model.fit(X, y)`  
   **English:** Estimate intercept and slope from training data.  
   **ខ្មែរ:** ប៉ាន់ស្មានមេគុណ និងចំណុចកាត់អ័ក្សពីទិន្នន័យបង្រៀន។

6. `print(model.predict([[6]]))`  
   **English:** Predict the score at six hours.  
   **ខ្មែរ:** ព្យាករណ៍ពិន្ទុសម្រាប់ប្រាំមួយម៉ោង។
