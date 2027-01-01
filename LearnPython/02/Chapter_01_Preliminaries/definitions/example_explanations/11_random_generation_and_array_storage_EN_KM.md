### Example 11 — Random generation and array storage

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 11_random_generation_and_array_storage.py

~~~python
import numpy as np
from tempfile import TemporaryDirectory
from pathlib import Path
rng = np.random.default_rng(42)
a = rng.integers(1, 10, size=5)
with TemporaryDirectory() as folder:
    path = Path(folder) / "data.npy"
    np.save(path, a)
    b = np.load(path)
print(np.array_equal(a, b))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
True
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import numpy as np`  
   **English:** Import NumPy.  
   **ខ្មែរ:** នាំចូល NumPy។

2. `from tempfile import TemporaryDirectory`  
   **English:** Import a context manager for temporary storage.  
   **ខ្មែរ:** នាំចូលឧបករណ៍បង្កើតថតបណ្តោះអាសន្ន។

3. `from pathlib import Path`  
   **English:** Import Path to construct file paths.  
   **ខ្មែរ:** នាំចូល Path ដើម្បីរៀបចំទីតាំងឯកសារ។

4. `rng = np.random.default_rng(42)`  
   **English:** Create a reproducible random generator.  
   **ខ្មែរ:** ប្រើ Seed 42 សម្រាប់បង្កើតលេខចៃដន្យដូចគ្នា។

5. `a = rng.integers(1, 10, size=5)`  
   **English:** Generate five integers from 1 through 9.  
   **ខ្មែរ:** បង្កើតចំនួនគត់ ៥ តម្លៃពី 1 ដល់ 9។

6. `with TemporaryDirectory() as folder:`  
   **English:** Create a temporary folder which is cleaned automatically.  
   **ខ្មែរ:** បង្កើតថតបណ្តោះអាសន្ន ដែលត្រូវលុបស្វ័យប្រវត្តិ។

7. `path = Path(folder) / "data.npy"`  
   **English:** Construct the path of an NPY file.  
   **ខ្មែរ:** កំណត់ទីតាំងឯកសារ NPY។

8. `np.save(path, a)`  
   **English:** Save the array.  
   **ខ្មែរ:** រក្សាទុក Array។

9. `b = np.load(path)`  
   **English:** Load it into b.  
   **ខ្មែរ:** អាន Array ចូល b។

10. `print(np.array_equal(a, b))`  
   **English:** Check whether values are identical.  
   **ខ្មែរ:** ពិនិត្យតម្លៃទាំងពីរដូចគ្នាឬអត់។

**Note / ចំណាំ**
A temporary file avoids overwriting a learner's own data.npy.
ប្រើឯកសារបណ្តោះអាសន្ន ដើម្បីមិនសរសេរជាន់លើឯកសាររបស់អ្នករៀន។
