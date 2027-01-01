### Example 05 — Monthly sales

Run the example and compare the result.

ដំណើរការឧទាហរណ៍ និងផ្ទៀងផ្ទាត់លទ្ធផល។

**Python file / ឯកសារកូដ៖** 05_monthly_sales.py

~~~python
import pandas as pd
dates = pd.date_range("2026-01-01", periods=6, freq="MS")
sales = [1000, 1500, 1300, 2100, 1900, 2800]
ts = pd.Series(sales, index=dates)
print(ts)
~~~

**Observed output / លទ្ធផលដែលបានផ្ទៀងផ្ទាត់**

~~~text
2026-01-01    1000
2026-02-01    1500
2026-03-01    1300
2026-04-01    2100
2026-05-01    1900
2026-06-01    2800
Freq: MS, dtype: int64
~~~

**Line-by-line explanation / ពន្យល់កូដមួយបន្ទាត់ម្តងៗ**

1. `import pandas as pd`  
   **English:** Import pandas.  
   **ខ្មែរ:** នាំចូល pandas។

2. `dates = pd.date_range("2026-01-01", periods=6, freq="MS")`  
   **English:** Generate six month-start dates beginning in January.  
   **ខ្មែរ:** បង្កើតកាលបរិច្ឆេទដើមខែចំនួនប្រាំមួយ ចាប់ពីខែមករា។

3. `sales = [1000, 1500, 1300, 2100, 1900, 2800]`  
   **English:** Store monthly sales values in order.  
   **ខ្មែរ:** ផ្ទុកចំណូលប្រចាំខែតាមលំដាប់។

4. `ts = pd.Series(sales, index=dates)`  
   **English:** Associate each sale with its corresponding date.  
   **ខ្មែរ:** ភ្ជាប់ចំណូលនីមួយៗជាមួយកាលបរិច្ឆេទដែលត្រូវគ្នា។

5. `print(ts)`  
   **English:** Display the labeled time series.  
   **ខ្មែរ:** បង្ហាញទិន្នន័យតាមកាលបរិច្ឆេទ។
