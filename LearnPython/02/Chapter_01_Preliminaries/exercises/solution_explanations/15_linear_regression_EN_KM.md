### Exercise 15 — Linear regression

**Problem:** Fit hours [1,2,3,4] to scores [50,60,70,80] and predict hour 5.

**ប្រធានលំហាត់៖** Fit ម៉ោងរៀន [1,2,3,4] ទៅពិន្ទុ [50,60,70,80] ហើយព្យាករណ៍ម៉ោងទី 5។

**Solution reasoning:** The exact fitted line is score=40+10×hours, giving 90 at hour 5.

**គំនិតដំណោះស្រាយ៖** បន្ទាត់គំរូ score=40+10×hours ដូច្នេះ 5 ម៉ោងបាន 90។

**Python file / ឯកសារកូដ៖** 15_linear_regression.py

~~~python
from sklearn.linear_model import LinearRegression
X = [[1], [2], [3], [4]]
y = [50, 60, 70, 80]
model = LinearRegression().fit(X, y)
print("Slope/intercept:", round(model.coef_[0], 4), round(model.intercept_, 4))
print("Prediction:", round(model.predict([[5]])[0], 4))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Slope/intercept: 10.0 40.0
Prediction: 90.0
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.linear_model import LinearRegression`  
   **English:** Import regression estimator.  
   **ខ្មែរ:** នាំចូល Regression Estimator។

2. `X = [[1], [2], [3], [4]]`  
   **English:** Create training feature matrix.  
   **ខ្មែរ:** បង្កើត Feature Matrix សម្រាប់ Training។

3. `y = [50, 60, 70, 80]`  
   **English:** Create target scores.  
   **ខ្មែរ:** បង្កើតពិន្ទុគោលដៅ។

4. `model = LinearRegression().fit(X, y)`  
   **English:** Create and train the model.  
   **ខ្មែរ:** បង្កើត និងបង្រៀន Model។

5. `print("Slope/intercept:", round(model.coef_[0], 4), round(model.intercept_, 4))`  
   **English:** Show parameters.  
   **ខ្មែរ:** បង្ហាញមេគុណ Model។

6. `print("Prediction:", round(model.predict([[5]])[0], 4))`  
   **English:** Predict at five hours.  
   **ខ្មែរ:** ព្យាករណ៍នៅ 5 ម៉ោង។
