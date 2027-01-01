### Exercise 16 — Standardization

**Problem:** Standardize values 10, 20, 30 and check the transformed mean and population standard deviation.

**ប្រធានលំហាត់៖** ធ្វើ Standardization លើ 10,20,30 ហើយពិនិត្យមធ្យមភាគ និងគម្លាតស្តង់ដាប្រជាជន។

**Solution reasoning:** Use z=(x−mean)/std. Transformed values are approximately -1.2247,0,1.2247; mean 0, std 1.

**គំនិតដំណោះស្រាយ៖** ប្រើ z=(x−mean)/std។ លទ្ធផលប្រហែល -1.2247,0,1.2247; Mean=0, Std=1។

**Python file / ឯកសារកូដ៖** 16_standardization.py

~~~python
import numpy as np
from sklearn.preprocessing import StandardScaler
X = np.array([[10], [20], [30]])
z = StandardScaler().fit_transform(X)
print(z.round(4).ravel())
print("Mean/std:", round(z.mean(), 4), round(z.std(), 4))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[-1.2247  0.      1.2247]
Mean/std: 0.0 1.0
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `from sklearn.preprocessing import StandardScaler`  
   **English:** Import scaler.  
   **ខ្មែរ:** នាំចូល StandardScaler។

3. `X = np.array([[10], [20], [30]])`  
   **English:** Build one feature column.  
   **ខ្មែរ:** បង្កើត Feature មួយជួរឈរ។

4. `z = StandardScaler().fit_transform(X)`  
   **English:** Fit and transform this illustrative dataset.  
   **ខ្មែរ:** Fit និង Transform ទិន្នន័យគំរូ។

5. `print(z.round(4).ravel())`  
   **English:** Flatten and round the values for display.  
   **ខ្មែរ:** បម្លែងជាអារេមួយវិមាត្រ និងបង្គត់សម្រាប់បង្ហាញ។

6. `print("Mean/std:", round(z.mean(), 4), round(z.std(), 4))`  
   **English:** Verify the transformed properties.  
   **ខ្មែរ:** ផ្ទៀងផ្ទាត់លក្ខណៈក្រោយបម្លែង។
