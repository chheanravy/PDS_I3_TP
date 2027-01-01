### Exercise 17 — OLS numerical coefficients

**Problem:** Using hours [1,2,3] and scores [52,65,71], find intercept and slope by least squares.

**ប្រធានលំហាត់៖** ប្រើ Hours [1,2,3] និង Scores [52,65,71] រក Intercept និង Slope តាម Least Squares។

**Solution reasoning:** Construct X=[1,hours]. Solve the least-squares system. Slope=9.5, intercept≈43.6667; fitted values minimize squared residuals.

**គំនិតដំណោះស្រាយ៖** បង្កើត X=[1,hours] រួចដោះ Least Squares។ Slope=9.5, Intercept≈43.6667។ Model បង្រួមផលបូកការេ Residuals។

**Python file / ឯកសារកូដ៖** 17_ols_numerical_coefficients.py

~~~python
import numpy as np
hours = np.array([1, 2, 3])
scores = np.array([52, 65, 71])
X = np.column_stack([np.ones(len(hours)), hours])
beta = np.linalg.lstsq(X, scores, rcond=None)[0]
print("Intercept/slope:", beta.round(4))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Intercept/slope: [43.6667  9.5   ]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `hours = np.array([1, 2, 3])`  
   **English:** Create the predictor.  
   **ខ្មែរ:** បង្កើតអថេរព្យាករណ៍។

3. `scores = np.array([52, 65, 71])`  
   **English:** Create response values.  
   **ខ្មែរ:** បង្កើតអថេរឆ្លើយតប។

4. `X = np.column_stack([np.ones(len(hours)), hours])`  
   **English:** Create a constant column and predictor column.  
   **ខ្មែរ:** បង្កើតជួរឈរថេរ និងជួរឈរព្យាករណ៍។

5. `beta = np.linalg.lstsq(X, scores, rcond=None)[0]`  
   **English:** Solve least-squares coefficients.  
   **ខ្មែរ:** គណនាមេគុណ Least Squares។

6. `print("Intercept/slope:", beta.round(4))`  
   **English:** Print intercept and slope.  
   **ខ្មែរ:** បង្ហាញ Intercept និង Slope។
