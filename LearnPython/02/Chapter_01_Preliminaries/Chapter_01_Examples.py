# -*- coding: utf-8 -*-
"""Examples — Chapter 01: 29 independent runnable items.
English and Khmer explanations are included.
Run without arguments for all items or use --id N for one."""
import argparse
from pathlib import Path
import os

# Limit numerical-library thread counts for a small teaching example.
# កំណត់ Thread សម្រាប់ឧទាហរណ៍គណនាតូចៗ។
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
OUTPUT_DIR = Path("chapter01_outputs")

def save_plot(filename):
    """Save the current plot, then close it instead of blocking the terminal."""
    import matplotlib.pyplot as plt
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / filename
    plt.savefig(target, dpi=140, bbox_inches="tight")
    plt.close()
    print("Plot saved:", target)

# Example 01 — Mean, minimum and maximum
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 85.0 95 75
def example_01():
    # Create a Python list with five scores.
    # បង្កើត List ដែលផ្ទុកពិន្ទុសិស្សប្រាំនាក់។
    scores = [80, 90, 75, 95, 85]
    # Divide the total by the number of observations.
    # បូកពិន្ទុទាំងអស់ រួចចែកនឹងចំនួនពិន្ទុ។
    average = sum(scores) / len(scores)
    # Find the largest value.
    # រកតម្លៃពិន្ទុខ្ពស់បំផុត។
    highest = max(scores)
    # Find the smallest value.
    # រកតម្លៃពិន្ទុទាបបំផុត។
    lowest = min(scores)
    # Print all three results.
    # បង្ហាញលទ្ធផលទាំងបី។
    print(average, highest, lowest)

# Example 02 — Create a DataFrame
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
#     Name  Age  Score
# 0   Dara   20   85.5
# 1  Sokha   21   90.0
# 2  Bopha   19   95.5
# (3, 3)
def example_02():
    # Import pandas with the alias pd.
    # នាំចូល pandas ហើយកំណត់ឈ្មោះខ្លី pd។
    import pandas as pd
    # Start a dictionary: Name contains text values.
    # ចាប់ផ្តើម Dictionary ដោយ Name ផ្ទុកឈ្មោះ។
    data = {"Name": ["Dara", "Sokha", "Bopha"],
            # Age stores integer values.
            # Age ផ្ទុកអាយុជាចំនួនគត់។
            "Age": [20, 21, 19],
            # Score stores decimal values; close the dictionary.
            # Score ផ្ទុកពិន្ទុទសភាគ ហើយបិទ Dictionary។
            "Score": [85.5, 90.0, 95.5]}
    # Convert the dictionary to a table.
    # បម្លែង Dictionary ទៅជាតារាង DataFrame។
    df = pd.DataFrame(data)
    # Show the table and its row index.
    # បង្ហាញតារាង និងលេខ Index ជួរដេក។
    print(df)
    # Report the pair (number of rows, number of columns).
    # បង្ហាញចំនួនជួរដេក និងជួរឈរ។
    print(df.shape)

# Example 03 — Inspect array dimensions
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 1 2
# (2, 3) 6
def example_03():
    # Import Numerical Python.
    # នាំចូល NumPy ដោយប្រើឈ្មោះ np។
    import numpy as np
    # Create a one-dimensional array.
    # បង្កើតអារេមួយវិមាត្រ។
    a = np.array([1, 2, 3])
    # Create a two-dimensional array with two rows.
    # បង្កើតអារេពីរវិមាត្រដែលមានពីរជួរដេក។
    b = np.array([[1, 2, 3], [4, 5, 6]])
    # ndim returns the number of axes.
    # ndim ផ្តល់ចំនួនវិមាត្រ។
    print(a.ndim, b.ndim)
    # shape gives axis lengths; size gives total elements.
    # shape ផ្តល់ទំហំតាមវិមាត្រ ហើយ size ផ្តល់ចំនួនធាតុសរុប។
    print(b.shape, b.size)

# Example 04 — Merge two tables
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
#     ID   Name  Score
# 0  101   Dara     85
# 1  102  Sokha     90
def example_04():
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Create the student table.
    # បង្កើតតារាងសិស្សដែលមាន ID និងឈ្មោះ។
    students = pd.DataFrame({"ID": [101, 102], "Name": ["Dara", "Sokha"]})
    # Create the scores table.
    # បង្កើតតារាងពិន្ទុដែលមាន ID ដូចគ្នា។
    scores = pd.DataFrame({"ID": [101, 102], "Score": [85, 90]})
    # Perform an inner merge on ID by default.
    # ភ្ជាប់តារាងទាំងពីរតាម ID ដោយយកតែ Key ដែលមានក្នុងតារាងទាំងពីរ។
    result = pd.merge(students, scores, on="ID")
    # Print the combined table.
    # បង្ហាញតារាងដែលបានភ្ជាប់។
    print(result)

# Example 05 — Monthly sales
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 2026-01-01    1000
# 2026-02-01    1500
# 2026-03-01    1300
# 2026-04-01    2100
# 2026-05-01    1900
# 2026-06-01    2800
# Freq: MS, dtype: int64
def example_05():
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Generate six month-start dates beginning in January.
    # បង្កើតកាលបរិច្ឆេទដើមខែចំនួនប្រាំមួយ ចាប់ពីខែមករា។
    dates = pd.date_range("2026-01-01", periods=6, freq="MS")
    # Store monthly sales values in order.
    # ផ្ទុកចំណូលប្រចាំខែតាមលំដាប់។
    sales = [1000, 1500, 1300, 2100, 1900, 2800]
    # Associate each sale with its corresponding date.
    # ភ្ជាប់ចំណូលនីមួយៗជាមួយកាលបរិច្ឆេទដែលត្រូវគ្នា។
    ts = pd.Series(sales, index=dates)
    # Display the labeled time series.
    # បង្ហាញទិន្នន័យតាមកាលបរិច្ឆេទ។
    print(ts)

# Example 06 — Word frequency
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Counter({'python': 3, 'data': 2, 'science': 1})
def example_06():
    # Import the standard-library Counter class.
    # នាំចូល Counter ដែលមានក្នុង Python Standard Library។
    from collections import Counter
    # Store the example text as a string.
    # ផ្ទុកអត្ថបទឧទាហរណ៍ជា String។
    text = "python data python science data python"
    # Split text at whitespace into a list of words.
    # បំបែកអត្ថបទតាមចន្លោះទៅជា List នៃពាក្យ។
    words = text.split()
    # Count occurrences of each word.
    # រាប់ចំនួនដងដែលពាក្យនីមួយៗលេចឡើង។
    frequency = Counter(words)
    # Display the frequency table in dictionary-like form.
    # បង្ហាញប្រេកង់ពាក្យជាទម្រង់ស្រដៀង Dictionary។
    print(frequency)

# Example 07 — Pure Python versus NumPy
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [2, 4, 6, 8, 10]
# [ 2  4  6  8 10]
def example_07():
    # Import NumPy for the second approach.
    # នាំចូល NumPy សម្រាប់វិធីទីពីរ។
    import numpy as np
    # Create the original list.
    # បង្កើត List ដើម។
    numbers = [1, 2, 3, 4, 5]
    # Prepare an empty output list.
    # បង្កើត List ទទេសម្រាប់ទទួលលទ្ធផល។
    result = []
    # Loop over every number.
    # ធ្វើ Loop លើលេខនីមួយៗ។
    for x in numbers:
        # Multiply the current value by 2 and append it.
        # គុណតម្លៃបច្ចុប្បន្ននឹងពីរ ហើយបន្ថែមទៅ List។
        result.append(x * 2)
    # Show the loop result.
    # បង្ហាញលទ្ធផលពី Loop។
    print(result)
    # Convert the list into an ndarray.
    # បម្លែង List ទៅជា NumPy Array។
    arr = np.array(numbers)
    # Multiply all elements using vectorized arithmetic.
    # គុណធាតុទាំងអស់ដោយប្រើ Vectorization។
    print(arr * 2)

# Example 08 — JIT compilation
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Note: Optional-library code has a numeric fallback when that package is missing.
# ចំណាំ៖ បើខ្វះ Package បន្ថែម កូដមានវិធីគណនាជំនួស។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Numba not installed; equivalent Python result: 499500
def example_08():
    # Find an installed module without importing it.
    # ពិនិត្យមើលថាមាន Module ឬអត់។
    from importlib.util import find_spec
    # Use the JIT implementation only when Numba is installed.
    # ប្រើ JIT បើបានដំឡើង Numba។
    if find_spec("numba") is not None:
        # Import the JIT decorator.
        # នាំចូល Decorator សម្រាប់ JIT។
        from numba import njit
        # Request compilation of the following function.
        # ស្នើឱ្យ Numba បកប្រែ Function ខាងក្រោម។
        @njit
        # Define a function taking an integer n.
        # បង្កើត Function ដែលទទួលចំនួនគត់ n។
        def calculate_sum(n):
            # Initialize the running sum.
            # កំណត់ផលបូកដំបូងស្មើសូន្យ។
            total = 0
            # Iterate from zero to n minus one.
            # ធ្វើ Loop ចាប់ពី 0 ដល់ n-1។
            for i in range(n):
                # Add the current integer.
                # បូកចំនួនបច្ចុប្បន្ន។
                total += i
            # Return the total.
            # បញ្ជូនផលបូកត្រឡប់។
            return total
        # Call the compiled function.
        # ហៅ Function ដែលបាន Compile។
        print(calculate_sum(1000))
    # Choose the fallback if the package is absent.
    # ជ្រើសវិធីជំនួស បើគ្មាន Package។
    else:
        # Calculate the same sum without JIT.
        # គណនាផលបូកដូចគ្នាដោយមិនប្រើ JIT។
        print("Numba not installed; equivalent Python result:", sum(range(1000)))

# Example 09 — Element-wise arithmetic
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [11 22 33]
# [ 9 18 27]
# [10 40 90]
# [10. 10. 10.]
def example_09():
    # Import NumPy.
    # នាំចូល NumPy។
    import numpy as np
    # Create the first array.
    # បង្កើតអារេទីមួយ។
    a = np.array([10, 20, 30])
    # Create the second array, with the same shape.
    # បង្កើតអារេទីពីរដែលមាន Shape ដូចគ្នា។
    b = np.array([1, 2, 3])
    # Add corresponding elements.
    # បូកធាតុតាមទីតាំងដែលត្រូវគ្នា។
    print(a + b)
    # Subtract corresponding elements.
    # ដកធាតុតាមទីតាំង។
    print(a - b)
    # Multiply corresponding elements.
    # គុណធាតុតាមទីតាំង មិនមែនគុណម៉ាទ្រីសទេ។
    print(a * b)
    # Divide corresponding elements.
    # ចែកធាតុតាមទីតាំង។
    print(a / b)

# Example 10 — Matrix multiplication
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [[19 22]
#  [43 50]]
def example_10():
    # Import NumPy.
    # នាំចូល NumPy។
    import numpy as np
    # Create matrix A with shape (2,2).
    # បង្កើតម៉ាទ្រីស A ទំហំ 2 គុណ 2។
    A = np.array([[1, 2], [3, 4]])
    # Create matrix B with shape (2,2).
    # បង្កើតម៉ាទ្រីស B ទំហំ 2 គុណ 2។
    B = np.array([[5, 6], [7, 8]])
    # Use @ to compute the matrix product.
    # ប្រើ @ ដើម្បីគុណម៉ាទ្រីស មិនមែនគុណធាតុផ្ទាល់ទេ។
    print(A @ B)

# Example 11 — Random generation and array storage
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# True
def example_11():
    # Import NumPy.
    # នាំចូល NumPy។
    import numpy as np
    # Import a context manager for temporary storage.
    # នាំចូលឧបករណ៍បង្កើតថតបណ្តោះអាសន្ន។
    from tempfile import TemporaryDirectory
    # Import Path to construct file paths.
    # នាំចូល Path ដើម្បីរៀបចំទីតាំងឯកសារ។
    from pathlib import Path
    # Create a reproducible random generator.
    # ប្រើ Seed 42 សម្រាប់បង្កើតលេខចៃដន្យដូចគ្នា។
    rng = np.random.default_rng(42)
    # Generate five integers from 1 through 9.
    # បង្កើតចំនួនគត់ ៥ តម្លៃពី 1 ដល់ 9។
    a = rng.integers(1, 10, size=5)
    # Create a temporary folder which is cleaned automatically.
    # បង្កើតថតបណ្តោះអាសន្ន ដែលត្រូវលុបស្វ័យប្រវត្តិ។
    with TemporaryDirectory() as folder:
        # Construct the path of an NPY file.
        # កំណត់ទីតាំងឯកសារ NPY។
        path = Path(folder) / "data.npy"
        # Save the array.
        # រក្សាទុក Array។
        np.save(path, a)
        # Load it into b.
        # អាន Array ចូល b។
        b = np.load(path)
    # Check whether values are identical.
    # ពិនិត្យតម្លៃទាំងពីរដូចគ្នាឬអត់។
    print(np.array_equal(a, b))

# Example 12 — Fourier transform
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [0.+0.j 0.-2.j 0.+0.j 0.+2.j]
def example_12():
    # Import NumPy.
    # នាំចូល NumPy។
    import numpy as np
    # Represent a sampled signal as an array.
    # តំណាងឱ្យ Signal ជាអារេនៃតម្លៃដែលបានវាស់។
    signal = np.array([0, 1, 0, -1])
    # Compute discrete Fourier transform coefficients.
    # គណនាមេគុណ Fourier Transform ដើម្បីសិក្សាសមាសធាតុប្រេកង់។
    frequency = np.fft.fft(signal)
    # Show the complex frequency-domain coefficients.
    # បង្ហាញមេគុណចំនួនកុំផ្លិចក្នុងដែនប្រេកង់។
    print(frequency)

# Example 13 — Series and index alignment
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# A    50
# B    50
# dtype: int64
def example_13():
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Create Series a, assigning labels A and B.
    # បង្កើត Series a ដោយផ្តល់ Label A និង B។
    a = pd.Series([10, 20], index=["A", "B"])
    # Create Series b, with reversed label order.
    # បង្កើត Series b ដែលមាន Label ផ្ទុយលំដាប់។
    b = pd.Series([30, 40], index=["B", "A"])
    # Add by label: A is 10+40 and B is 20+30.
    # បូកតាម Label ដូចគ្នា៖ A ស្មើ 10+40 ហើយ B ស្មើ 20+30។
    print(a + b)

# Example 14 — Cleaning, filtering and grouping
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 0    False
# 1    False
# 2     True
# 3    False
# Name: Score, dtype: bool
#   Class  Score
# 1     A   90.0
# 3     B  100.0
# Class
# A     85.0
# B    100.0
# Name: Score, dtype: float64
def example_14():
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Start a table with a class label per record.
    # ចាប់ផ្តើមបង្កើតតារាងមានឈ្មោះថ្នាក់។
    df = pd.DataFrame({"Class": ["A", "A", "B", "B"],
                       # Supply scores, including one missing value.
                       # ផ្តល់ពិន្ទុដែលមានតម្លៃបាត់មួយ។
                       "Score": [80, 90, None, 100]})
    # Return a Boolean mask for missing scores.
    # បង្ហាញ Boolean ដែលប្រាប់ថាតម្លៃណាបាត់។
    print(df["Score"].isna())
    # Remove records with missing scores for this example.
    # លុបកំណត់ត្រាដែលពិន្ទុបាត់សម្រាប់ឧទាហរណ៍នេះ។
    clean = df.dropna(subset=["Score"])
    # Select records with score at least 90.
    # ជ្រើសតែកំណត់ត្រាដែលពិន្ទុចាប់ពី 90 ឡើងទៅ។
    print(clean[clean["Score"] >= 90])
    # Group by class, then calculate mean scores.
    # បែងចែកតាមថ្នាក់ រួចគណនាមធ្យមភាគពិន្ទុ។
    print(clean.groupby("Class")["Score"].mean())

# Example 15 — Four plot types
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Chart output: a PNG is saved in chapter01_outputs/.
# ក្រាបនឹងរក្សាទុកជា PNG ក្នុង chapter01_outputs/។
def example_15():
    # Import Matplotlib’s plotting interface.
    # នាំចូល pyplot ជា plt សម្រាប់គូសក្រាប។
    import matplotlib.pyplot as plt
    # Create a figure with four axes in a 2-by-2 grid.
    # បង្កើត Figure ដែលមាន Axes បួនក្នុងក្រឡា 2 គុណ 2។
    fig, ax = plt.subplots(2, 2)
    # Draw a line connecting ordered values.
    # គូសក្រាបបន្ទាត់ភ្ជាប់តម្លៃតាមលំដាប់។
    ax[0, 0].plot([1, 2, 3], [100, 150, 120])
    # Compare three categories using bars.
    # ប្រៀបធៀបមុខវិជ្ជាបីដោយក្រាបសសរ។
    ax[0, 1].bar(["Math", "Physics", "Python"], [85, 75, 95])
    # Plot pairs of numerical observations.
    # បង្ហាញគូទិន្នន័យជាលេខដោយចំណុច។
    ax[1, 0].scatter([1, 2, 3, 4], [45, 55, 60, 75])
    # Count observations in five equal-width intervals.
    # រាប់ប្រេកង់ពិន្ទុតាមចន្លោះទទឹងស្មើគ្នាប្រាំ។
    ax[1, 1].hist([45,50,55,60,65,70,70,75,80,80,85,90,95], bins=5)
    # Adjust spacing between subplots.
    # កែចន្លោះរវាងក្រាបរង។
    fig.tight_layout()
    # Display the figure.
    # បង្ហាញ Figure។
    save_plot("example_15.png")

# Example 16 — Notebook cell
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 88.33333333333333
def example_16():
    # Import NumPy in the active kernel.
    # នាំចូល NumPy ក្នុង Kernel បច្ចុប្បន្ន។
    import numpy as np
    # Create a list of three scores.
    # បង្កើត List ពិន្ទុបី។
    scores = [80, 90, 95]
    # Calculate the mean and print it explicitly in both a script and notebook.
    # គណនាមធ្យមភាគ ហើយប្រើ print ដើម្បីបង្ហាញលទ្ធផលទាំងក្នុង Script និង Notebook។
    print(np.mean(scores))

# Example 17 — Integration
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 2.666666666666667
def example_17():
    # Import the numerical quadrature function.
    # នាំចូល Function សម្រាប់គណនាអាំងតេក្រាល។
    from scipy.integrate import quad
    # Define an integrand with variable x.
    # កំណត់អនុគមន៍ដែលមានអថេរ x។
    def f(x):
        # Return x squared.
        # ត្រឡប់តម្លៃ x លើកជាពីរ។
        return x ** 2
    # Integrate f from 0 to 2; also obtain an error estimate.
    # គណនាអាំងតេក្រាលពី 0 ដល់ 2 ហើយទទួលការប៉ាន់ស្មានកំហុស។
    value, error = quad(f, 0, 2)
    # Display the integral.
    # បង្ហាញលទ្ធផលអាំងតេក្រាល។
    print(value)

# Example 18 — Linear system
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [1.8 1.4]
def example_18():
    # Import a linear-system solver.
    # នាំចូល Function ដោះស្រាយប្រព័ន្ធសមីការ។
    from scipy.linalg import solve
    # Create the coefficient matrix.
    # បង្កើតម៉ាទ្រីសមេគុណ។
    A = [[2, 1], [1, 3]]
    # Create the right-hand-side vector.
    # បង្កើតវ៉ិចទ័រខាងស្តាំនៃសមីការ។
    b = [5, 6]
    # Solve A x = b.
    # ដោះស្រាយប្រព័ន្ធ Ax = b។
    x = solve(A, b)
    # Display the two unknowns.
    # បង្ហាញអថេរមិនស្គាល់ទាំងពីរ។
    print(x)

# Example 19 — Optimization
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 3.0 2.0
def example_19():
    # Import a one-variable optimizer.
    # នាំចូល Function ស្វែងរកអប្បបរមានៃអនុគមន៍អថេរមួយ។
    from scipy.optimize import minimize_scalar
    # Define the objective function.
    # កំណត់អនុគមន៍ដែលត្រូវបម្លែងទៅរកអប្បបរមា។
    def f(x):
        # Return the squared distance from 3 plus 2.
        # គណនាការេនៃគម្លាតពី 3 បូក 2។
        return (x - 3) ** 2 + 2
    # Find an approximate minimizing point.
    # រកតម្លៃ x ដែលធ្វើឱ្យអនុគមន៍មានអប្បបរមា។
    result = minimize_scalar(f)
    # Print the minimizing x and function value, rounded.
    # បង្ហាញតម្លៃ x និងតម្លៃអនុគមន៍ ដោយបង្គត់។
    print(round(result.x, 4), round(result.fun, 4))

# Example 20 — Signal peaks, sparse storage and gamma
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [1 3 5]
# 2
# 24.0
def example_20():
    # Import a signal peak detector.
    # នាំចូល Function រកកំពូល Signal។
    from scipy.signal import find_peaks
    # Import a compressed sparse row matrix constructor.
    # នាំចូល CSR សម្រាប់ផ្ទុកម៉ាទ្រីសមានសូន្យច្រើន។
    from scipy.sparse import csr_matrix
    # Import the gamma function.
    # នាំចូលអនុគមន៍ Gamma។
    from scipy.special import gamma
    # Find local maxima and ignore the additional properties.
    # រក Index នៃកំពូល ហើយមិនប្រើព័ត៌មានបន្ថែម។
    peaks, _ = find_peaks([0, 1, 0, 3, 0, 2, 0])
    # Create a sparse matrix containing two nonzero entries.
    # បង្កើត Sparse Matrix ដែលមានធាតុមិនសូន្យពីរ។
    A = csr_matrix([[0, 0, 3], [0, 5, 0], [0, 0, 0]])
    # Print the peak indices.
    # បង្ហាញ Index នៃកំពូល។
    print(peaks)
    # Print the number of stored entries.
    # បង្ហាញចំនួនធាតុដែលបានផ្ទុកក្នុង Sparse Matrix។
    print(A.nnz)
    # Evaluate gamma(5), which equals 4 factorial.
    # គណនា Gamma នៃ 5 ដែលស្មើហ្វាក់តូរីយ៉ែល 4។
    print(gamma(5))

# Example 21 — Probability distribution
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 0.9750021048517795
def example_21():
    # Import the standard normal distribution object.
    # នាំចូលបំណែងចែកណរម៉ាល់ស្តង់ដា។
    from scipy.stats import norm
    # Evaluate the cumulative probability at z=1.96.
    # គណនាប្រូបាបសន្សំពីខាងឆ្វេងរហូតដល់ z ស្មើ 1.96។
    p = norm.cdf(1.96)
    # Print the probability (approximately 97.5%).
    # បង្ហាញប្រូបាបប្រហែល 97.5 ភាគរយ។
    print(p)

# Example 22 — Classification
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# ['Pass']
def example_22():
    # Import a decision-tree classification model.
    # នាំចូល Model Decision Tree សម្រាប់ Classification។
    from sklearn.tree import DecisionTreeClassifier
    # Build a two-dimensional feature matrix.
    # បង្កើត Feature Matrix ពីរវិមាត្រ មានពិន្ទុជាអថេរបញ្ចូល។
    X = [[20], [35], [45], [60], [80], [95]]
    # Supply one target label per observation.
    # ផ្តល់ចម្លើយជាប់ ឬធ្លាក់សម្រាប់កំណត់ត្រានីមួយៗ។
    y = ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]
    # Create a model; use a fixed seed for reproducibility.
    # បង្កើត Model ដោយកំណត់ Seed សម្រាប់ការធ្វើឡើងវិញ។
    model = DecisionTreeClassifier(random_state=42)
    # Train using features X and labels y.
    # បង្រៀន Model ដោយប្រើ X និងចម្លើយ y។
    model.fit(X, y)
    # Predict a label for score 70.
    # ព្យាករណ៍ថាពិន្ទុ 70 ជាប់ ឬធ្លាក់។
    print(model.predict([[70]]))

# Example 23 — Linear regression
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [100.]
def example_23():
    # Import linear regression.
    # នាំចូល Linear Regression។
    from sklearn.linear_model import LinearRegression
    # Create the study-hours feature matrix.
    # បង្កើត Feature Matrix សម្រាប់ចំនួនម៉ោងរៀន។
    X = [[1], [2], [3], [4], [5]]
    # Provide the matching observed scores.
    # ផ្តល់ពិន្ទុដែលត្រូវគ្នានឹងម៉ោងរៀន។
    y = [50, 60, 70, 80, 90]
    # Instantiate an untrained model.
    # បង្កើត Model ដែលមិនទាន់បានបង្រៀន។
    model = LinearRegression()
    # Estimate intercept and slope from training data.
    # ប៉ាន់ស្មានមេគុណ និងចំណុចកាត់អ័ក្សពីទិន្នន័យបង្រៀន។
    model.fit(X, y)
    # Predict the score at six hours.
    # ព្យាករណ៍ពិន្ទុសម្រាប់ប្រាំមួយម៉ោង។
    print(model.predict([[6]]))

# Example 24 — Clustering and scaling
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [0 0 0 1 1 1]
# [[-1.22474487]
#  [ 0.        ]
#  [ 1.22474487]]
def example_24():
    # Import a clustering algorithm.
    # នាំចូល KMeans សម្រាប់បែងចែកក្រុម។
    from sklearn.cluster import KMeans
    # Import a standardization tool.
    # នាំចូលឧបករណ៍ StandardScaler។
    from sklearn.preprocessing import StandardScaler
    # Create six observations with two features each.
    # បង្កើតទិន្នន័យប្រាំមួយកំណត់ត្រា មានពីរ Features។
    X = [[1, 2], [2, 1], [1, 1], [8, 9], [9, 8], [9, 9]]
    # Create two clusters with reproducible initialization and ten initializations.
    # កំណត់ចំនួនក្រុមពីរ ហើយធ្វើការចាប់ផ្តើមដប់ដង ដោយ Seed ថេរ។
    model = KMeans(n_clusters=2, random_state=42, n_init=10)
    # Fit cluster centers from data.
    # បង្រៀន Model ដើម្បីរកកណ្តាលក្រុម។
    model.fit(X)
    # Show assigned cluster labels (label numbers may vary).
    # បង្ហាញលេខក្រុមដែលបានកំណត់។ លេខក្រុមអាចប្តូរគ្នា។
    print(model.labels_)
    # Create a scaler.
    # បង្កើត Scaler។
    scaler = StandardScaler()
    # Fit and transform one column using its mean and standard deviation.
    # គណនាមធ្យម និងគម្លាតស្តង់ដា រួចបម្លែងតម្លៃ។
    print(scaler.fit_transform([[10], [20], [30]]))

# Example 25 — Ordinary least squares
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Note: Optional-library code has a numeric fallback when that package is missing.
# ចំណាំ៖ បើខ្វះ Package បន្ថែម កូដមានវិធីគណនាជំនួស។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# NumPy fallback: [38.5 10.5]
def example_25():
    # Import pandas for tabular data.
    # នាំចូល pandas សម្រាប់តារាង។
    import pandas as pd
    # Import NumPy for the numerical fallback.
    # នាំចូល NumPy សម្រាប់វិធីគណនាជំនួស។
    import numpy as np
    # Import a module-availability checker.
    # នាំចូលឧបករណ៍ពិនិត្យ Package។
    from importlib.util import find_spec
    # Start the table with study hours.
    # បង្កើតតារាងម៉ោងរៀន។
    df = pd.DataFrame({"hours": [1, 2, 3, 4, 5],
                       # Add observed scores.
                       # បន្ថែមពិន្ទុសង្កេត។
                       "score": [48, 61, 69, 82, 90]})
    # Select statsmodels when installed.
    # ជ្រើស statsmodels បើបានដំឡើង។
    if find_spec("statsmodels") is not None:
        # Import its formula interface.
        # នាំចូល API សម្រាប់ Formula។
        import statsmodels.formula.api as smf
        # Fit score as a linear function of hours.
        # Fit គំរូតម្រែតម្រង់ពិន្ទុលើម៉ោងរៀន។
        model = smf.ols("score ~ hours", data=df).fit()
        # Report the estimated coefficients.
        # បង្ហាញមេគុណប៉ាន់ស្មាន។
        print(model.params)
    # Otherwise use a numerical least-squares calculation.
    # បើគ្មាន ប្រើវិធី Least Squares ជំនួស។
    else:
        # Form a design matrix with a constant and hours.
        # បង្កើតម៉ាទ្រីសដែលមានជួរឈរថេរ និងម៉ោងរៀន។
        X = np.column_stack([np.ones(len(df)), df["hours"]])
        # Solve for intercept and slope.
        # រក Intercept និង Slope។
        intercept, slope = np.linalg.lstsq(X, df["score"], rcond=None)[0]
        # Report the two coefficients, not inference statistics.
        # បង្ហាញមេគុណពីរ មិនមែនស្ថិតិសន្និដ្ឋានទេ។
        print("NumPy fallback:", np.round([intercept, slope], 4))

# Example 26 — Match textbook display conventions
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [1.1235 2.9877]
def example_26():
    # Import NumPy.
    # នាំចូល NumPy។
    import numpy as np
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Allow up to 20 displayed columns before truncation.
    # កំណត់ជួរឈរបង្ហាញរហូតដល់ 20 មុនកាត់ខ្លី។
    pd.options.display.max_columns = 20
    # Allow up to 20 displayed rows before truncation.
    # កំណត់ជួរដេកបង្ហាញរហូតដល់ 20 មុនកាត់ខ្លី។
    pd.options.display.max_rows = 20
    # Set the maximum displayed column text width.
    # កំណត់ទទឹងអត្ថបទបង្ហាញក្នុងជួរឈររហូតដល់ 80។
    pd.options.display.max_colwidth = 80
    # Set display precision and suppress scientific notation for small numbers where applicable.
    # កំណត់ភាពលម្អិតក្នុងការបង្ហាញលេខ និងជៀសវាង Scientific Notation តាមការកំណត់។
    np.set_printoptions(precision=4, suppress=True)
    # Create an array containing high-precision values.
    # បង្កើតអារេដែលមានតម្លៃទសភាគច្រើនខ្ទង់។
    a = np.array([1.123456789, 2.987654321])
    # Print using the changed display options; underlying values remain unchanged.
    # បង្ហាញតាមការកំណត់ថ្មី ប៉ុន្តែតម្លៃក្នុង Memory មិនបានប្តូរ។
    print(a)

# Example 27 — Check the current working directory
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Output depends on the current working directory. / លទ្ធផលអាស្រ័យលើទីតាំង Terminal។
def example_27():
    # Import Python’s operating system module.
    # នាំចូល Module os សម្រាប់ធ្វើការជាមួយប្រព័ន្ធប្រតិបត្តិការ។
    import os
    # Get and display the current working directory.
    # បង្ហាញទីតាំង Folder បច្ចុប្បន្ន។
    print(os.getcwd())

# Example 28 — Standard aliases
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [0 1 2 3 4]
def example_28():
    # Use the conventional alias np.
    # ប្រើឈ្មោះខ្លី np សម្រាប់ NumPy។
    import numpy as np
    # Use pd for pandas.
    # ប្រើ pd សម្រាប់ pandas។
    import pandas as pd
    # Use plt for plotting.
    # ប្រើ plt សម្រាប់ pyplot។
    import matplotlib.pyplot as plt
    # Import a package availability check.
    # នាំចូលឧបករណ៍ពិនិត្យ Package។
    from importlib.util import find_spec
    # Check for optional seaborn.
    # ពិនិត្យថាមាន seaborn។
    if find_spec("seaborn") is not None:
        # Use sns as its conventional alias.
        # ប្រើ sns ជាឈ្មោះខ្លី។
        import seaborn as sns
    # Check for optional statsmodels.
    # ពិនិត្យថាមាន statsmodels។
    if find_spec("statsmodels") is not None:
        # Use sm for its main modeling API.
        # ប្រើ sm សម្រាប់ API នៃ statsmodels។
        import statsmodels.api as sm
    # Create and print integers 0 to 4.
    # បង្កើត និងបង្ហាញចំនួនពី 0 ដល់ 4។
    print(np.arange(5))

# Example 29 — Complete student-data workflow
# Run the example and compare the result.
#
# ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 86.25 87.5 95.0 75.0
# Class
# A    87.5
# B    85.0
# Name: Score, dtype: float64
# Chart output: a PNG is saved in chapter01_outputs/.
# ក្រាបនឹងរក្សាទុកជា PNG ក្នុង chapter01_outputs/។
def example_29():
    # Import pandas for data preparation.
    # នាំចូល pandas សម្រាប់រៀបចំទិន្នន័យ។
    import pandas as pd
    # Import pyplot for plotting.
    # នាំចូល pyplot សម្រាប់គូសក្រាប។
    import matplotlib.pyplot as plt
    # Start a dictionary of six names.
    # ចាប់ផ្តើមបង្កើត Dictionary ដែលមានឈ្មោះសិស្សប្រាំមួយ។
    data = {"Name": ["Dara", "Sokha", "Bopha", "Vanna", "Dara", "Ravy"],
            # Associate each record with a class.
            # ភ្ជាប់កំណត់ត្រានីមួយៗជាមួយឈ្មោះថ្នាក់។
            "Class": ["A", "A", "B", "B", "A", "B"],
            # Enter the scores; None marks a missing score.
            # ផ្តល់ពិន្ទុ។ None សម្គាល់ទិន្នន័យបាត់។
            "Score": [85, 90, 75, None, 85, 95]}
    # Convert the dictionary into a table.
    # បម្លែង Dictionary ទៅជា DataFrame។
    df = pd.DataFrame(data)
    # Remove identical rows (one Dara record).
    # លុបជួរដេកស្ទួន ដូចជាកំណត់ត្រា Dara មួយ។
    df = df.drop_duplicates()
    # Remove records with missing Score for this toy example.
    # លុបកំណត់ត្រាដែល Score បាត់សម្រាប់ឧទាហរណ៍នេះ។
    df = df.dropna(subset=["Score"])
    # Compute the mean of retained scores.
    # គណនាមធ្យមភាគពិន្ទុដែលនៅសល់។
    mean = df["Score"].mean()
    # Compute the middle-value summary.
    # គណនាមេដ្យាននៃពិន្ទុ។
    median = df["Score"].median()
    # Find the largest score.
    # រកពិន្ទុខ្ពស់បំផុត។
    maximum = df["Score"].max()
    # Find the smallest score.
    # រកពិន្ទុទាបបំផុត។
    minimum = df["Score"].min()
    # Compute a separate mean for each class.
    # គណនាមធ្យមភាគពិន្ទុតាមថ្នាក់នីមួយៗ។
    class_average = df.groupby("Class")["Score"].mean()
    # Print four descriptive statistics.
    # បង្ហាញស្ថិតិសង្ខេបទាំងបួន។
    print(mean, median, maximum, minimum)
    # Display class-level means.
    # បង្ហាញមធ្យមភាគតាមថ្នាក់។
    print(class_average)
    # Draw one bar per student.
    # គូសសសរមួយសម្រាប់សិស្សនីមួយៗ។
    plt.bar(df["Name"], df["Score"])
    # Set the vertical axis to the full range of scores.
    # កំណត់អ័ក្សឈរពី 0 ដល់ 100។
    plt.ylim(0, 100)
    # Set the chart title.
    # ដាក់ចំណងជើងក្រាប។
    plt.title("Student Examination Scores")
    # Label the horizontal axis.
    # ដាក់ឈ្មោះអ័ក្សដេក។
    plt.xlabel("Student")
    # Label the vertical axis.
    # ដាក់ឈ្មោះអ័ក្សឈរ។
    plt.ylabel("Score")
    # Display the chart.
    # បង្ហាញក្រាប។
    save_plot("example_29.png")

ITEMS = {
    1: ('Mean, minimum and maximum', example_01),
    2: ('Create a DataFrame', example_02),
    3: ('Inspect array dimensions', example_03),
    4: ('Merge two tables', example_04),
    5: ('Monthly sales', example_05),
    6: ('Word frequency', example_06),
    7: ('Pure Python versus NumPy', example_07),
    8: ('JIT compilation', example_08),
    9: ('Element-wise arithmetic', example_09),
    10: ('Matrix multiplication', example_10),
    11: ('Random generation and array storage', example_11),
    12: ('Fourier transform', example_12),
    13: ('Series and index alignment', example_13),
    14: ('Cleaning, filtering and grouping', example_14),
    15: ('Four plot types', example_15),
    16: ('Notebook cell', example_16),
    17: ('Integration', example_17),
    18: ('Linear system', example_18),
    19: ('Optimization', example_19),
    20: ('Signal peaks, sparse storage and gamma', example_20),
    21: ('Probability distribution', example_21),
    22: ('Classification', example_22),
    23: ('Linear regression', example_23),
    24: ('Clustering and scaling', example_24),
    25: ('Ordinary least squares', example_25),
    26: ('Match textbook display conventions', example_26),
    27: ('Check the current working directory', example_27),
    28: ('Standard aliases', example_28),
    29: ('Complete student-data workflow', example_29),
}

def main():
    global OUTPUT_DIR
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id", type=int, choices=list(ITEMS), help="Run one numbered item")
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR)
    args = parser.parse_args()
    OUTPUT_DIR = args.output_dir
    import matplotlib
    matplotlib.use("Agg")
    items = ITEMS.items() if args.id is None else [(args.id, ITEMS[args.id])]
    for number, (title, run) in items:
        print(f"\n=== {number:02d}: {title} ===")
        run()
    print("\nCompleted all selected items.")

if __name__ == "__main__":
    main()
