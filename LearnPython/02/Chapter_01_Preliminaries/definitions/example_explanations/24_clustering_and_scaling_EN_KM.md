### Example 24 — Clustering and scaling

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 24_clustering_and_scaling.py

~~~python
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
X = [[1, 2], [2, 1], [1, 1], [8, 9], [9, 8], [9, 9]]
model = KMeans(n_clusters=2, random_state=42, n_init=10)
model.fit(X)
print(model.labels_)
scaler = StandardScaler()
print(scaler.fit_transform([[10], [20], [30]]))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[0 0 0 1 1 1]
[[-1.22474487]
 [ 0.        ]
 [ 1.22474487]]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from sklearn.cluster import KMeans`  
   **English:** Import a clustering algorithm.  
   **ខ្មែរ:** នាំចូល KMeans សម្រាប់បែងចែកក្រុម។

2. `from sklearn.preprocessing import StandardScaler`  
   **English:** Import a standardization tool.  
   **ខ្មែរ:** នាំចូលឧបករណ៍ StandardScaler។

3. `X = [[1, 2], [2, 1], [1, 1], [8, 9], [9, 8], [9, 9]]`  
   **English:** Create six observations with two features each.  
   **ខ្មែរ:** បង្កើតទិន្នន័យប្រាំមួយកំណត់ត្រា មានពីរ Features។

4. `model = KMeans(n_clusters=2, random_state=42, n_init=10)`  
   **English:** Create two clusters with reproducible initialization and ten initializations.  
   **ខ្មែរ:** កំណត់ចំនួនក្រុមពីរ ហើយធ្វើការចាប់ផ្តើមដប់ដង ដោយ Seed ថេរ។

5. `model.fit(X)`  
   **English:** Fit cluster centers from data.  
   **ខ្មែរ:** បង្រៀន Model ដើម្បីរកកណ្តាលក្រុម។

6. `print(model.labels_)`  
   **English:** Show assigned cluster labels (label numbers may vary).  
   **ខ្មែរ:** បង្ហាញលេខក្រុមដែលបានកំណត់។ លេខក្រុមអាចប្តូរគ្នា។

7. `scaler = StandardScaler()`  
   **English:** Create a scaler.  
   **ខ្មែរ:** បង្កើត Scaler។

8. `print(scaler.fit_transform([[10], [20], [30]]))`  
   **English:** Fit and transform one column using its mean and standard deviation.  
   **ខ្មែរ:** គណនាមធ្យម និងគម្លាតស្តង់ដា រួចបម្លែងតម្លៃ។
