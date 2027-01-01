# -*- coding: utf-8 -*-
"""Exercises — Chapter 01: 18 independent runnable items.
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

# Exercise 01 — Compute mean, range and population variance
# Problem: For [70, 80, 90], calculate the mean, range and population variance.
#
# ប្រធានលំហាត់៖ ចំពោះ [70, 80, 90] គណនាមធ្យមភាគ ដែនទិន្នន័យ និងវ៉ារ្យង់ប្រជាជន។
#
# Solution reasoning: Mean = 240/3 = 80; range = 90−70 = 20; population variance = (100+0+100)/3 ≈ 66.67.
#
# គំនិតដំណោះស្រាយ៖ មធ្យមភាគ = 240/3 = 80; Range = 90−70 = 20; Variance = (100+0+100)/3 ≈ 66.67។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 80.0
# 20
# 66.67
def exercise_01():
    # Problem: For [70, 80, 90], calculate the mean, range and population variance.
    # ចំពោះ [70, 80, 90] គណនាមធ្យមភាគ ដែនទិន្នន័យ និងវ៉ារ្យង់ប្រជាជន។
    # Import NumPy.
    # នាំចូល NumPy។
    import numpy as np
    # Create three marks.
    # បង្កើតអារេពិន្ទុបី។
    x = np.array([70, 80, 90])
    # Compute the arithmetic mean.
    # គណនាមធ្យមភាគ។
    print(np.mean(x))
    # Subtract the minimum from the maximum.
    # ដកពិន្ទុទាបបំផុតពីពិន្ទុខ្ពស់បំផុត។
    print(np.max(x) - np.min(x))
    # Calculate population variance and round to two decimals.
    # គណនាវ៉ារ្យ៉ង់សាកល ហើយបង្គត់ពីរខ្ទង់។
    print(round(np.var(x), 2))

# Exercise 02 — Remove duplicates and calculate a mean
# Problem: Remove duplicates and missing values from [80, 90, 80, None], then calculate the mean.
#
# ប្រធានលំហាត់៖ លុបតម្លៃស្ទួន និងតម្លៃបាត់ពី [80, 90, 80, None] រួចគណនាមធ្យមភាគ។
#
# Solution reasoning: Only 80 and 90 remain. Their mean is 85. Deduplication of values is appropriate here because the question explicitly asks for it.
#
# គំនិតដំណោះស្រាយ៖ នៅសល់ 80 និង 90។ មធ្យមភាគ = 85។ ការលុបតម្លៃស្ទួនសមស្របនៅទីនេះ ព្រោះសំណួរបានកំណត់។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# 85.0
def exercise_02():
    # Problem: Remove duplicates and missing values from [80, 90, 80, None], then calculate the mean.
    # លុបតម្លៃស្ទួន និងតម្លៃបាត់ពី [80, 90, 80, None] រួចគណនាមធ្យមភាគ។
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Create an example table with one duplicate and one missing value.
    # បង្កើតតារាងពិន្ទុដែលមានតម្លៃស្ទួន និងបាត់មួយ។
    df = pd.DataFrame({"Score": [80, 90, 80, None]})
    # Assume duplicate scores are duplicate records for this exercise; remove them and missing data.
    # សន្មត់ថាពិន្ទុស្ទួនគឺជាកំណត់ត្រាស្ទួនសម្រាប់លំហាត់នេះ រួចលុបវា និងទិន្នន័យបាត់។
    clean = df.drop_duplicates().dropna()
    # Calculate the mean of 80 and 90.
    # គណនាមធ្យមពិន្ទុ 80 និង 90។
    print(clean["Score"].mean())

# Exercise 03 — List summary
# Problem: Analyze scores [75, 88, 92, 65, 80]: count, mean, maximum and minimum.
#
# ប្រធានលំហាត់៖ វិភាគពិន្ទុ [75, 88, 92, 65, 80] រកចំនួន មធ្យមភាគ អតិបរមា និងអប្បបរមា។
#
# Solution reasoning: Sum the five scores and divide by 5; use max/min to identify extremes.
#
# គំនិតដំណោះស្រាយ៖ បូកពិន្ទុទាំងប្រាំចែកនឹង 5; ប្រើ max/min រកតម្លៃខ្ពស់ និងទាប។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Count: 5
# Mean: 80.0
# Max/min: 92 65
def exercise_03():
    # Problem: Analyze scores [75, 88, 92, 65, 80]: count, mean, maximum and minimum.
    # វិភាគពិន្ទុ [75, 88, 92, 65, 80] រកចំនួន មធ្យមភាគ អតិបរមា និងអប្បបរមា។
    # Store five scores.
    # រក្សាទុកពិន្ទុប្រាំ។
    scores = [75, 88, 92, 65, 80]
    # Count list items.
    # រាប់ចំនួនធាតុ។
    print("Count:", len(scores))
    # Divide the sum by the count.
    # បូកតម្លៃ រួចចែកនឹងចំនួន។
    print("Mean:", sum(scores) / len(scores))
    # Print largest and smallest values.
    # បង្ហាញតម្លៃធំបំផុត និងតូចបំផុត។
    print("Max/min:", max(scores), min(scores))

# Exercise 04 — Array dimensions
# Problem: Create a 2×3 array with values 1 to 6, report ndim, shape and size.
#
# ប្រធានលំហាត់៖ បង្កើត Array 2×3 មានតម្លៃពី 1 ដល់ 6 រក ndim, shape និង size។
#
# Solution reasoning: Two axes; shape (2,3); six elements.
#
# គំនិតដំណោះស្រាយ៖ មានអ័ក្សពីរ Shape (2,3) និងធាតុប្រាំមួយ។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [[1 2 3]
#  [4 5 6]]
# 2 (2, 3) 6
def exercise_04():
    # Problem: Create a 2×3 array with values 1 to 6, report ndim, shape and size.
    # បង្កើត Array 2×3 មានតម្លៃពី 1 ដល់ 6 រក ndim, shape និង size។
    # Import NumPy.
    # នាំចូល NumPy។
    import numpy as np
    # Create six values and reshape.
    # បង្កើតតម្លៃប្រាំមួយ រួចបម្លែងទម្រង់។
    a = np.arange(1, 7).reshape(2, 3)
    # Display the matrix.
    # បង្ហាញ Matrix។
    print(a)
    # Report its properties.
    # បង្ហាញលក្ខណៈរបស់ Array។
    print(a.ndim, a.shape, a.size)

# Exercise 05 — Element-wise versus matrix product
# Problem: For A=[[1,2],[3,4]] and B=[[2,0],[1,2]], calculate A*B and A@B.
#
# ប្រធានលំហាត់៖ ចំពោះ A និង B ខាងលើ គណនា A*B និង A@B។
#
# Solution reasoning: Element-wise multiplies same-position entries; matrix product uses row-by-column dot products.
#
# គំនិតដំណោះស្រាយ៖ គុណធាតុជាគូតាមទីតាំង; Matrix Product ប្រើផលបូកគុណជួរដេក និងជួរឈរ។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Element-wise:
# [[2 0]
#  [3 8]]
# Matrix product:
# [[ 4  4]
#  [10  8]]
def exercise_05():
    # Problem: For A=[[1,2],[3,4]] and B=[[2,0],[1,2]], calculate A*B and A@B.
    # ចំពោះ A និង B ខាងលើ គណនា A*B និង A@B។
    # Import array tools.
    # នាំចូលឧបករណ៍ Array។
    import numpy as np
    # Define matrix A.
    # កំណត់ Matrix A។
    A = np.array([[1, 2], [3, 4]])
    # Define matrix B.
    # កំណត់ Matrix B។
    B = np.array([[2, 0], [1, 2]])
    # Multiply matching entries.
    # គុណធាតុតាមទីតាំង។
    print("Element-wise:", A * B, sep="\n")
    # Calculate matrix multiplication.
    # គណនាផលគុណ Matrix។
    print("Matrix product:", A @ B, sep="\n")

# Exercise 06 — Join related tables
# Problem: Join student names and scores using ID; IDs in scores are in a different order.
#
# ប្រធានលំហាត់៖ ភ្ជាប់តារាងឈ្មោះសិស្ស និងពិន្ទុតាម ID ដោយ ID ក្នុងតារាងពិន្ទុមានលំដាប់ខុសគ្នា។
#
# Solution reasoning: Merge by ID, not row index. Expected Dara=95 and Sokha=81.
#
# គំនិតដំណោះស្រាយ៖ Merge តាម ID មិនមែនលំដាប់ជួរដេក។ Dara=95 និង Sokha=81។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
#    ID   Name  Score
# 0   1   Dara     95
# 1   2  Sokha     81
def exercise_06():
    # Problem: Join student names and scores using ID; IDs in scores are in a different order.
    # ភ្ជាប់តារាងឈ្មោះសិស្ស និងពិន្ទុតាម ID ដោយ ID ក្នុងតារាងពិន្ទុមានលំដាប់ខុសគ្នា។
    # Import table tools.
    # នាំចូល pandas។
    import pandas as pd
    # Build name records.
    # បង្កើតតារាងឈ្មោះ។
    names = pd.DataFrame({"ID": [1, 2], "Name": ["Dara", "Sokha"]})
    # Build score records in another order.
    # បង្កើតតារាងពិន្ទុដែលមានលំដាប់ផ្សេង។
    scores = pd.DataFrame({"ID": [2, 1], "Score": [81, 95]})
    # Join matching unique IDs.
    # ភ្ជាប់តាម ID ដែលត្រូវគ្នា។
    merged = names.merge(scores, on="ID", validate="one_to_one")
    # Show the combined table.
    # បង្ហាញតារាងបញ្ចូលគ្នា។
    print(merged)

# Exercise 07 — Monthly time series
# Problem: Create January–April monthly sales [100, 140, 120, 160]; find total and maximum month.
#
# ប្រធានលំហាត់៖ បង្កើត Time Series ការលក់ខែមករាដល់មេសា [100, 140, 120, 160] រកផលបូក និងខែដែលលក់ច្រើនបំផុត។
#
# Solution reasoning: Index sales by month; total is 520 and April has the maximum.
#
# គំនិតដំណោះស្រាយ៖ កំណត់ Index តាមខែ; សរុប 520 ហើយខែមេសាខ្ពស់បំផុត។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Total: 520
# Maximum month: 2026-04
def exercise_07():
    # Problem: Create January–April monthly sales [100, 140, 120, 160]; find total and maximum month.
    # បង្កើត Time Series ការលក់ខែមករាដល់មេសា [100, 140, 120, 160] រកផលបូក និងខែដែលលក់ច្រើនបំផុត។
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Generate four month-start dates.
    # បង្កើតកាលបរិច្ឆេទដើមខែចំនួនបួន។
    months = pd.date_range("2026-01-01", periods=4, freq="MS")
    # Associate each sale with a date.
    # ផ្គូផ្គងតម្លៃលក់នឹងកាលបរិច្ឆេទ។
    sales = pd.Series([100, 140, 120, 160], index=months)
    # Sum all sales.
    # បូកការលក់ទាំងអស់។
    print("Total:", sales.sum())
    # Find the date of the largest sale.
    # រកខែដែលមានការលក់ធំបំផុត។
    print("Maximum month:", sales.idxmax().strftime("%Y-%m"))

# Exercise 08 — Word frequencies
# Problem: Count words in 'data python data analytics python data' and find the most common word.
#
# ប្រធានលំហាត់៖ រាប់ពាក្យក្នុង 'data python data analytics python data' និងរកពាក្យដែលច្រើនបំផុត។
#
# Solution reasoning: Split the string on whitespace, count each word, then rank counts; data occurs three times.
#
# គំនិតដំណោះស្រាយ៖ បំបែក String តាមចន្លោះ រួចរាប់ពាក្យ។ data មានបីដង។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Counter({'data': 3, 'python': 2, 'analytics': 1})
# Most common: [('data', 3)]
def exercise_08():
    # Problem: Count words in 'data python data analytics python data' and find the most common word.
    # រាប់ពាក្យក្នុង 'data python data analytics python data' និងរកពាក្យដែលច្រើនបំផុត។
    # Import Counter.
    # នាំចូល Counter។
    from collections import Counter
    # Store a text sample.
    # រក្សាទុកអត្ថបទគំរូ។
    text = "data python data analytics python data"
    # Split and count words.
    # បំបែក និងរាប់ពាក្យ។
    counts = Counter(text.split())
    # Show frequencies.
    # បង្ហាញប្រេកង់។
    print(counts)
    # Show the largest count.
    # បង្ហាញពាក្យដែលច្រើនបំផុត។
    print("Most common:", counts.most_common(1))

# Exercise 09 — Clean and group
# Problem: For classes A,A,B,B with scores [70,None,90,80], drop missing scores and compute class means.
#
# ប្រធានលំហាត់៖ ចំពោះថ្នាក់ A,A,B,B និងពិន្ទុ [70,None,90,80] លុបពិន្ទុបាត់ ហើយគណនាមធ្យមភាគតាមថ្នាក់។
#
# Solution reasoning: One missing record is removed; A=70 and B=(90+80)/2=85.
#
# គំនិតដំណោះស្រាយ៖ លុបកំណត់ត្រាបាត់មួយ; A=70 និង B=(90+80)/2=85។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Missing: 1
# Class
# A    70.0
# B    85.0
# Name: Score, dtype: float64
def exercise_09():
    # Problem: For classes A,A,B,B with scores [70,None,90,80], drop missing scores and compute class means.
    # ចំពោះថ្នាក់ A,A,B,B និងពិន្ទុ [70,None,90,80] លុបពិន្ទុបាត់ ហើយគណនាមធ្យមភាគតាមថ្នាក់។
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Create the table.
    # បង្កើតតារាង។
    df = pd.DataFrame({"Class": ["A", "A", "B", "B"], "Score": [70, None, 90, 80]})
    # Count missing scores.
    # រាប់ពិន្ទុបាត់។
    print("Missing:", df["Score"].isna().sum())
    # Remove only rows with missing Score.
    # លុបតែជួរដេកដែល Score បាត់។
    clean = df.dropna(subset=["Score"])
    # Group by class and average.
    # បែងក្រុមតាមថ្នាក់ ហើយគណនាមធ្យមភាគ។
    print(clean.groupby("Class")["Score"].mean())

# Exercise 10 — Index alignment
# Problem: Add Series with A=10,B=20 and B=100,A=200. Explain why order is unimportant.
#
# ប្រធានលំហាត់៖ បូក Series A=10,B=20 និង B=100,A=200។ ពន្យល់ហេតុអ្វីលំដាប់មិនសំខាន់។
#
# Solution reasoning: Pandas matches labels: A=210 and B=120.
#
# គំនិតដំណោះស្រាយ៖ pandas ផ្គូផ្គងតាម Label៖ A=210 និង B=120។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# A    210
# B    120
# dtype: int64
def exercise_10():
    # Problem: Add Series with A=10,B=20 and B=100,A=200. Explain why order is unimportant.
    # បូក Series A=10,B=20 និង B=100,A=200។ ពន្យល់ហេតុអ្វីលំដាប់មិនសំខាន់។
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Create the first labeled series.
    # បង្កើត Series ដំបូងមាន Label។
    a = pd.Series([10, 20], index=["A", "B"])
    # Create the second series with reversed labels.
    # បង្កើត Series ទីពីរដែល Label បញ្ច្រាស។
    b = pd.Series([100, 200], index=["B", "A"])
    # Add using index alignment.
    # បូកដោយផ្គូផ្គង Index។
    print(a + b)

# Exercise 11 — Bar chart
# Problem: Create a bar chart comparing scores Math=80, Physics=85, Python=95; include title and labels.
#
# ប្រធានលំហាត់៖ គូសក្រាបសសរប្រៀបធៀបពិន្ទុ Math=80, Physics=85, Python=95 មានចំណងជើង និងស្លាកអ័ក្ស។
#
# Solution reasoning: Three categories require a bar chart. Python has the tallest bar.
#
# គំនិតដំណោះស្រាយ៖ ទិន្នន័យបីប្រភេទសមស្របនឹងក្រាបសសរ។ Python មានសសរខ្ពស់ជាងគេ។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Chart output: a PNG is saved in chapter01_outputs/.
# ក្រាបនឹងរក្សាទុកជា PNG ក្នុង chapter01_outputs/។
def exercise_11():
    # Problem: Create a bar chart comparing scores Math=80, Physics=85, Python=95; include title and labels.
    # គូសក្រាបសសរប្រៀបធៀបពិន្ទុ Math=80, Physics=85, Python=95 មានចំណងជើង និងស្លាកអ័ក្ស។
    # Import pyplot.
    # នាំចូល pyplot។
    import matplotlib.pyplot as plt
    # List the categories.
    # កំណត់ប្រភេទមុខវិជ្ជា។
    subjects = ["Math", "Physics", "Python"]
    # List the scores.
    # កំណត់ពិន្ទុ។
    scores = [80, 85, 95]
    # Create a new figure.
    # បង្កើត Figure ថ្មី។
    plt.figure(figsize=(6, 4))
    # Draw colored bars.
    # គូសសសរពណ៌។
    plt.bar(subjects, scores, color=["#386cb0", "#48a9a6", "#e39d32"])
    # Set the title.
    # ដាក់ចំណងជើង។
    plt.title("Scores by subject")
    # Label the y-axis.
    # ដាក់ស្លាកអ័ក្សឈរ។
    plt.ylabel("Score")
    # Set limits to the score range.
    # កំណត់ដែនពិន្ទុពី 0 ដល់ 100។
    plt.ylim(0, 100)
    # Improve spacing.
    # កែចន្លោះក្រាប។
    plt.tight_layout()
    # Display the figure.
    # បង្ហាញក្រាប។
    save_plot("exercise_11.png")

# Exercise 12 — Definite integral
# Problem: Approximate the integral of 2x+1 on [0,3] using SciPy.
#
# ប្រធានលំហាត់៖ គណនាអាំងតេក្រាលនៃ 2x+1 ចន្លោះ [0,3] ដោយ SciPy។
#
# Solution reasoning: The antiderivative is x²+x; evaluate at 3 and 0 to get 12.
#
# គំនិតដំណោះស្រាយ៖ ព្រីមីទីវគឺ x²+x; គណនាត្រឹម 3 និង 0 ទទួល 12។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Integral: 12.0
def exercise_12():
    # Problem: Approximate the integral of 2x+1 on [0,3] using SciPy.
    # គណនាអាំងតេក្រាលនៃ 2x+1 ចន្លោះ [0,3] ដោយ SciPy។
    # Import the numerical integrator.
    # នាំចូលឧបករណ៍អាំងតេក្រាល។
    from scipy.integrate import quad
    # Define the function.
    # កំណត់អនុគមន៍។
    def f(x):
        # Return 2x+1.
        # ត្រឡប់តម្លៃ 2x+1។
        return 2 * x + 1
    # Integrate from 0 to 3; receive error estimate.
    # គណនាពី 0 ដល់ 3 និងទទួលការប៉ាន់ស្មានកំហុស។
    area, error = quad(f, 0, 3)
    # Print the rounded integral.
    # បង្ហាញលទ្ធផលបង្គត់។
    print("Integral:", round(area, 4))

# Exercise 13 — Solve equations
# Problem: Solve x+y=7 and 2x−y=2 using SciPy; verify Ax=b.
#
# ប្រធានលំហាត់៖ ដោះស្រាយ x+y=7 និង 2x−y=2 ដោយ SciPy និងផ្ទៀងផ្ទាត់ Ax=b។
#
# Solution reasoning: Adding equations gives 3x=9, so x=3 and y=4.
#
# គំនិតដំណោះស្រាយ៖ បូកសមីការទាំងពីរបាន 3x=9 ដូច្នេះ x=3 និង y=4។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Solution: [3. 4.]
# Verified: True
def exercise_13():
    # Problem: Solve x+y=7 and 2x−y=2 using SciPy; verify Ax=b.
    # ដោះស្រាយ x+y=7 និង 2x−y=2 ដោយ SciPy និងផ្ទៀងផ្ទាត់ Ax=b។
    # Import array tools.
    # នាំចូល NumPy។
    import numpy as np
    # Import linear system solver.
    # នាំចូលឧបករណ៍ដោះស្រាយប្រព័ន្ធសមីការ។
    from scipy.linalg import solve
    # Create coefficient matrix.
    # បង្កើត Matrix មេគុណ។
    A = np.array([[1, 1], [2, -1]])
    # Create right-hand vector.
    # បង្កើត Vector ខាងស្តាំ។
    b = np.array([7, 2])
    # Solve Ax=b.
    # ដោះស្រាយ Ax=b។
    x = solve(A, b)
    # Print x and y.
    # បង្ហាញ x និង y។
    print("Solution:", x)
    # Verify the equations numerically.
    # ផ្ទៀងផ្ទាត់សមីការជាលេខ។
    print("Verified:", np.allclose(A @ x, b))

# Exercise 14 — Classification
# Problem: Train a decision tree on toy scores 20,40,60,90 with labels Fail,Fail,Pass,Pass; predict 75.
#
# ប្រធានលំហាត់៖ បង្រៀន Decision Tree លើពិន្ទុគំរូ 20,40,60,90 ជាមួយ Label Fail,Fail,Pass,Pass ហើយព្យាករណ៍ 75។
#
# Solution reasoning: A threshold between 40 and 60 divides the training classes; 75 is Pass. This is not a validated model.
#
# គំនិតដំណោះស្រាយ៖ Threshold រវាង 40 និង 60 បំបែកក្រុម Training; 75 ជា Pass។ វាមិនមែន Model ដែលបានវាយតម្លៃពិតទេ។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Pass
def exercise_14():
    # Problem: Train a decision tree on toy scores 20,40,60,90 with labels Fail,Fail,Pass,Pass; predict 75.
    # បង្រៀន Decision Tree លើពិន្ទុគំរូ 20,40,60,90 ជាមួយ Label Fail,Fail,Pass,Pass ហើយព្យាករណ៍ 75។
    # Import a classifier.
    # នាំចូល Classifier។
    from sklearn.tree import DecisionTreeClassifier
    # Create a feature matrix.
    # បង្កើត Matrix Features។
    X = [[20], [40], [60], [90]]
    # Create target labels.
    # បង្កើត Label គោលដៅ។
    y = ["Fail", "Fail", "Pass", "Pass"]
    # Instantiate a reproducible tree.
    # បង្កើត Tree មាន Seed ថេរ។
    model = DecisionTreeClassifier(random_state=42)
    # Train using labeled examples.
    # បង្រៀន Model ដោយទិន្នន័យមាន Label។
    model.fit(X, y)
    # Predict one new example.
    # ព្យាករណ៍ទិន្នន័យថ្មីមួយ។
    print(model.predict([[75]])[0])

# Exercise 15 — Linear regression
# Problem: Fit hours [1,2,3,4] to scores [50,60,70,80] and predict hour 5.
#
# ប្រធានលំហាត់៖ Fit ម៉ោងរៀន [1,2,3,4] ទៅពិន្ទុ [50,60,70,80] ហើយព្យាករណ៍ម៉ោងទី 5។
#
# Solution reasoning: The exact fitted line is score=40+10×hours, giving 90 at hour 5.
#
# គំនិតដំណោះស្រាយ៖ បន្ទាត់គំរូ score=40+10×hours ដូច្នេះ 5 ម៉ោងបាន 90។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Slope/intercept: 10.0 40.0
# Prediction: 90.0
def exercise_15():
    # Problem: Fit hours [1,2,3,4] to scores [50,60,70,80] and predict hour 5.
    # Fit ម៉ោងរៀន [1,2,3,4] ទៅពិន្ទុ [50,60,70,80] ហើយព្យាករណ៍ម៉ោងទី 5។
    # Import regression estimator.
    # នាំចូល Regression Estimator។
    from sklearn.linear_model import LinearRegression
    # Create training feature matrix.
    # បង្កើត Feature Matrix សម្រាប់ Training។
    X = [[1], [2], [3], [4]]
    # Create target scores.
    # បង្កើតពិន្ទុគោលដៅ។
    y = [50, 60, 70, 80]
    # Create and train the model.
    # បង្កើត និងបង្រៀន Model។
    model = LinearRegression().fit(X, y)
    # Show parameters.
    # បង្ហាញមេគុណ Model។
    print("Slope/intercept:", round(model.coef_[0], 4), round(model.intercept_, 4))
    # Predict at five hours.
    # ព្យាករណ៍នៅ 5 ម៉ោង។
    print("Prediction:", round(model.predict([[5]])[0], 4))

# Exercise 16 — Standardization
# Problem: Standardize values 10, 20, 30 and check the transformed mean and population standard deviation.
#
# ប្រធានលំហាត់៖ ធ្វើ Standardization លើ 10,20,30 ហើយពិនិត្យមធ្យមភាគ និងគម្លាតស្តង់ដាប្រជាជន។
#
# Solution reasoning: Use z=(x−mean)/std. Transformed values are approximately -1.2247,0,1.2247; mean 0, std 1.
#
# គំនិតដំណោះស្រាយ៖ ប្រើ z=(x−mean)/std។ លទ្ធផលប្រហែល -1.2247,0,1.2247; Mean=0, Std=1។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# [-1.2247  0.      1.2247]
# Mean/std: 0.0 1.0
def exercise_16():
    # Problem: Standardize values 10, 20, 30 and check the transformed mean and population standard deviation.
    # ធ្វើ Standardization លើ 10,20,30 ហើយពិនិត្យមធ្យមភាគ និងគម្លាតស្តង់ដាប្រជាជន។
    # Import NumPy.
    # នាំចូល NumPy។
    import numpy as np
    # Import scaler.
    # នាំចូល StandardScaler។
    from sklearn.preprocessing import StandardScaler
    # Build one feature column.
    # បង្កើត Feature មួយជួរឈរ។
    X = np.array([[10], [20], [30]])
    # Fit and transform this illustrative dataset.
    # Fit និង Transform ទិន្នន័យគំរូ។
    z = StandardScaler().fit_transform(X)
    # Flatten and round the values for display.
    # បម្លែងជាអារេមួយវិមាត្រ និងបង្គត់សម្រាប់បង្ហាញ។
    print(z.round(4).ravel())
    # Verify the transformed properties.
    # ផ្ទៀងផ្ទាត់លក្ខណៈក្រោយបម្លែង។
    print("Mean/std:", round(z.mean(), 4), round(z.std(), 4))

# Exercise 17 — OLS numerical coefficients
# Problem: Using hours [1,2,3] and scores [52,65,71], find intercept and slope by least squares.
#
# ប្រធានលំហាត់៖ ប្រើ Hours [1,2,3] និង Scores [52,65,71] រក Intercept និង Slope តាម Least Squares។
#
# Solution reasoning: Construct X=[1,hours]. Solve the least-squares system. Slope=9.5, intercept≈43.6667; fitted values minimize squared residuals.
#
# គំនិតដំណោះស្រាយ៖ បង្កើត X=[1,hours] រួចដោះ Least Squares។ Slope=9.5, Intercept≈43.6667។ Model បង្រួមផលបូកការេ Residuals។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
# Intercept/slope: [43.6667  9.5   ]
def exercise_17():
    # Problem: Using hours [1,2,3] and scores [52,65,71], find intercept and slope by least squares.
    # ប្រើ Hours [1,2,3] និង Scores [52,65,71] រក Intercept និង Slope តាម Least Squares។
    # Import NumPy.
    # នាំចូល NumPy។
    import numpy as np
    # Create the predictor.
    # បង្កើតអថេរព្យាករណ៍។
    hours = np.array([1, 2, 3])
    # Create response values.
    # បង្កើតអថេរឆ្លើយតប។
    scores = np.array([52, 65, 71])
    # Create a constant column and predictor column.
    # បង្កើតជួរឈរថេរ និងជួរឈរព្យាករណ៍។
    X = np.column_stack([np.ones(len(hours)), hours])
    # Solve least-squares coefficients.
    # គណនាមេគុណ Least Squares។
    beta = np.linalg.lstsq(X, scores, rcond=None)[0]
    # Print intercept and slope.
    # បង្ហាញ Intercept និង Slope។
    print("Intercept/slope:", beta.round(4))

# Exercise 18 — Mini-project: sales cleaning
# Problem: Read the small sales CSV, remove exact duplicates and missing quantities, compute revenue = quantity×price, total and category revenues.
#
# ប្រធានលំហាត់៖ អាន CSV ការលក់តូច លុបជួរដេកស្ទួន និង Quantity បាត់ គណនា Revenue=Quantity×Price សរុប និងតាមប្រភេទ។
#
# Solution reasoning: The retained rows give Food=2×5+3×5=25, Books=1×12=12, total=37. Treat missing quantity as unknown, not zero.
#
# គំនិតដំណោះស្រាយ៖ ជួរដេកនៅសល់ Food=2×5+3×5=25, Books=1×12=12, សរុប=37។ Quantity បាត់មានន័យថាមិនដឹង មិនមែនសូន្យ។
#
# Observed output (may vary by package version):
# លទ្ធផលដែលបានផ្ទៀងផ្ទាត់ (អាចខុសគ្នាតាមជំនាន់ Package)៖
#  ID Category  Quantity  Price  Revenue
#   1     Food       2.0      5     10.0
#   2    Books       1.0     12     12.0
#   3     Food       3.0      5     15.0
# Total: 37.0
# Category
# Books    12.0
# Food     25.0
# Name: Revenue, dtype: float64
def exercise_18():
    # Problem: Read the small sales CSV, remove exact duplicates and missing quantities, compute revenue = quantity×price, total and category revenues.
    # អាន CSV ការលក់តូច លុបជួរដេកស្ទួន និង Quantity បាត់ គណនា Revenue=Quantity×Price សរុប និងតាមប្រភេទ។
    # Import pandas.
    # នាំចូល pandas។
    import pandas as pd
    # Use in-memory CSV so the notebook is self-contained.
    # ប្រើ CSV ក្នុង Memory ដើម្បី Notebook ដំណើរការឯករាជ្យ។
    from io import StringIO
    # Define the same sample data as data/sales.csv.
    # កំណត់ទិន្នន័យដូច data/sales.csv។
    csv = "ID,Category,Quantity,Price\n1,Food,2,5\n2,Books,1,12\n2,Books,1,12\n3,Food,3,5\n4,Books,,8\n"
    # Parse CSV into a table.
    # អាន CSV ទៅតារាង។
    df = pd.read_csv(StringIO(csv))
    # Remove duplicates and missing quantities; copy the result.
    # លុបជួរស្ទួន និង Quantity បាត់ រួច Copy លទ្ធផល។
    clean = df.drop_duplicates().dropna(subset=["Quantity"]).copy()
    # Calculate revenue for each retained row.
    # គណនា Revenue តាមជួរដេក។
    clean["Revenue"] = clean["Quantity"] * clean["Price"]
    # Show cleaned data.
    # បង្ហាញទិន្នន័យស្អាត។
    print(clean.to_string(index=False))
    # Sum revenue.
    # គណនា Revenue សរុប។
    print("Total:", clean["Revenue"].sum())
    # Aggregate revenue by category.
    # សរុប Revenue តាមប្រភេទ។
    print(clean.groupby("Category")["Revenue"].sum())

ITEMS = {
    1: ('Compute mean, range and population variance', exercise_01),
    2: ('Remove duplicates and calculate a mean', exercise_02),
    3: ('List summary', exercise_03),
    4: ('Array dimensions', exercise_04),
    5: ('Element-wise versus matrix product', exercise_05),
    6: ('Join related tables', exercise_06),
    7: ('Monthly time series', exercise_07),
    8: ('Word frequencies', exercise_08),
    9: ('Clean and group', exercise_09),
    10: ('Index alignment', exercise_10),
    11: ('Bar chart', exercise_11),
    12: ('Definite integral', exercise_12),
    13: ('Solve equations', exercise_13),
    14: ('Classification', exercise_14),
    15: ('Linear regression', exercise_15),
    16: ('Standardization', exercise_16),
    17: ('OLS numerical coefficients', exercise_17),
    18: ('Mini-project: sales cleaning', exercise_18),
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
