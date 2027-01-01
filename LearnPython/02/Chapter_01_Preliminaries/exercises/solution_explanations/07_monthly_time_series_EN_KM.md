### Exercise 07 — Monthly time series

**Problem:** Create January–April monthly sales [100, 140, 120, 160]; find total and maximum month.

**ប្រធានលំហាត់៖** បង្កើត Time Series ការលក់ខែមករាដល់មេសា [100, 140, 120, 160] រកផលបូក និងខែដែលលក់ច្រើនបំផុត។

**Solution reasoning:** Index sales by month; total is 520 and April has the maximum.

**គំនិតដំណោះស្រាយ៖** កំណត់ Index តាមខែ; សរុប 520 ហើយខែមេសាខ្ពស់បំផុត។

**Python file / ឯកសារកូដ៖** 07_monthly_time_series.py

~~~python
import pandas as pd
months = pd.date_range("2026-01-01", periods=4, freq="MS")
sales = pd.Series([100, 140, 120, 160], index=months)
print("Total:", sales.sum())
print("Maximum month:", sales.idxmax().strftime("%Y-%m"))
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
Total: 520
Maximum month: 2026-04
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `months = pd.date_range("2026-01-01", periods=4, freq="MS")`  
   **English:** Generate four month-start dates.  
   **ខ្មែរ:** បង្កើតកាលបរិច្ឆេទដើមខែចំនួនបួន។

3. `sales = pd.Series([100, 140, 120, 160], index=months)`  
   **English:** Associate each sale with a date.  
   **ខ្មែរ:** ផ្គូផ្គងតម្លៃលក់នឹងកាលបរិច្ឆេទ។

4. `print("Total:", sales.sum())`  
   **English:** Sum all sales.  
   **ខ្មែរ:** បូកការលក់ទាំងអស់។

5. `print("Maximum month:", sales.idxmax().strftime("%Y-%m"))`  
   **English:** Find the date of the largest sale.  
   **ខ្មែរ:** រកខែដែលមានការលក់ធំបំផុត។
