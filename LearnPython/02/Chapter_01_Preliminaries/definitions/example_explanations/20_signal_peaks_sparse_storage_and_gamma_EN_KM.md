### Example 20 — Signal peaks, sparse storage and gamma

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 20_signal_peaks_sparse_storage_and_gamma.py

~~~python
from scipy.signal import find_peaks
from scipy.sparse import csr_matrix
from scipy.special import gamma
peaks, _ = find_peaks([0, 1, 0, 3, 0, 2, 0])
A = csr_matrix([[0, 0, 3], [0, 5, 0], [0, 0, 0]])
print(peaks)
print(A.nnz)
print(gamma(5))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[1 3 5]
2
24.0
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `from scipy.signal import find_peaks`  
   **English:** Import a signal peak detector.  
   **ខ្មែរ:** នាំចូល Function រកកំពូល Signal។

2. `from scipy.sparse import csr_matrix`  
   **English:** Import a compressed sparse row matrix constructor.  
   **ខ្មែរ:** នាំចូល CSR សម្រាប់ផ្ទុកម៉ាទ្រីសមានសូន្យច្រើន។

3. `from scipy.special import gamma`  
   **English:** Import the gamma function.  
   **ខ្មែរ:** នាំចូលអនុគមន៍ Gamma។

4. `peaks, _ = find_peaks([0, 1, 0, 3, 0, 2, 0])`  
   **English:** Find local maxima and ignore the additional properties.  
   **ខ្មែរ:** រក Index នៃកំពូល ហើយមិនប្រើព័ត៌មានបន្ថែម។

5. `A = csr_matrix([[0, 0, 3], [0, 5, 0], [0, 0, 0]])`  
   **English:** Create a sparse matrix containing two nonzero entries.  
   **ខ្មែរ:** បង្កើត Sparse Matrix ដែលមានធាតុមិនសូន្យពីរ។

6. `print(peaks)`  
   **English:** Print the peak indices.  
   **ខ្មែរ:** បង្ហាញ Index នៃកំពូល។

7. `print(A.nnz)`  
   **English:** Print the number of stored entries.  
   **ខ្មែរ:** បង្ហាញចំនួនធាតុដែលបានផ្ទុកក្នុង Sparse Matrix។

8. `print(gamma(5))`  
   **English:** Evaluate gamma(5), which equals 4 factorial.  
   **ខ្មែរ:** គណនា Gamma នៃ 5 ដែលស្មើហ្វាក់តូរីយ៉ែល 4។
