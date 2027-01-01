### Example 12 — Fourier transform

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 12_fourier_transform.py

~~~python
import numpy as np
signal = np.array([0, 1, 0, -1])
frequency = np.fft.fft(signal)
print(frequency)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
[0.+0.j 0.-2.j 0.+0.j 0.+2.j]
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `signal = np.array([0, 1, 0, -1])`  
   **English:** Represent a sampled signal as an array.  
   **ខ្មែរ:** តំណាងឱ្យ Signal ជាអារេនៃតម្លៃដែលបានវាស់។

3. `frequency = np.fft.fft(signal)`  
   **English:** Compute discrete Fourier transform coefficients.  
   **ខ្មែរ:** គណនាមេគុណ Fourier Transform ដើម្បីសិក្សាសមាសធាតុប្រេកង់។

4. `print(frequency)`  
   **English:** Show the complex frequency-domain coefficients.  
   **ខ្មែរ:** បង្ហាញមេគុណចំនួនកុំផ្លិចក្នុងដែនប្រេកង់។
