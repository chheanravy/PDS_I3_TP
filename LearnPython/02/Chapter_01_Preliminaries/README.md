# Chapter 01 — Preliminaries Study Package
## Python for Data Analysis — English–Khmer

This is the reorganized Chapter 1 study package, based on Wes McKinney's *Python for Data Analysis*, third edition (2022), printed pp. 1–16. English definitions and code explanations are followed by Khmer. Every example and coding exercise is a separate, concise, directly runnable Python file (a title docstring followed by the code, like your VS Code example). Each has a matching English–Khmer explanation file. Complete annotated example and solution scripts are also provided.

នេះជាកញ្ចប់មេរៀនជំពូកទី ១ ដែលបានរៀបចំជា Folder ដូចគំរូ។ មាននិយមន័យ ឧទាហរណ៍ និងលំហាត់ដោយឡែកៗ។ ភាសាអង់គ្លេសនៅខាងលើ ភាសាខ្មែរនៅខាងក្រោម។ ឯកសារ Python នីមួយៗសរសេរកូដខ្លី និងអាច Run ដោយឡែកបានដូចរូបគំរូ VS Code។ ការពន្យល់លម្អិតមានជា Markdown ដាច់ដោយឡែក។

## Folder structure / ទម្រង់ឯកសារ

    Chapter_01_Preliminaries_Study_Package/
    ├── definitions/
    │   ├── 00_Installation_and_First_Run_EN_KM.md
    │   ├── 01_what_is_this_book_about_EN_KM.md
    │   ├── ... 13 numbered topic-definition files
    │   ├── example_explanations/ (29 matched English–Khmer notes)
    │   ├── Chapter01_Explanation_EN_KM.md
    │   ├── Python_Data_Analysis_Chapter_01_EN_KM.pdf
    │   └── Python_Data_Analysis_Chapter_01_EN_KM.tex
    ├── examples/
    │   ├── 01_mean_minimum_and_maximum.py
    │   ├── 02_create_a_dataframe.py
    │   └── ... all 29 examples
    ├── exercises/
    │   ├── 00_Theory_Questions_and_Answers_EN_KM.md
    │   ├── 01_compute_mean_range_and_population_variance.py
    │   ├── ... all 18 solved exercises
    │   ├── solution_explanations/ (18 matched English–Khmer solutions)
    │   └── Chapter01_Exercises_and_Solutions_EN_KM.md
    ├── data/
    │   └── sales.csv
    ├── Chapter_01_Examples.py
    ├── Chapter_01_Exercises.py
    ├── Chapter01_Practice_EN_KM.ipynb
    ├── requirements.txt
    └── README.md

- **definitions/** — 13 numbered concepts/sections, installation guide, full bilingual explanation, original revised 52-page PDF, and editable XeLaTeX with 25 TikZ/PGFPlots illustrations.
  - និយមន័យតាមផ្នែក ១៣ ឯកសារ ជំនួយដំឡើង មេរៀនលម្អិត PDF ៥២ ទំព័រ និងកូដ LaTeX ដែលអាចកែប្រែបាន។
- **examples/** — 29 independent, concise Python programs; each has a matched bilingual line explanation and observed output in definitions/example_explanations/.
  - ឧទាហរណ៍ Python ២៩ File កូដស្អាតដូច VS Code ហើយមានការពន្យល់ និង Output ដាច់ដោយឡែកក្នុង definitions/example_explanations/។
- **exercises/** — 18 independent concise solution scripts. Each problem, reasoning, code explanation and output is in its matching exercises/solution_explanations/ note; plus 20 conceptual questions with answers and the full exercise guide.
  - លំហាត់កូដ ១៨ ដាច់ដោយឡែក។ ប្រធាន ដំណោះស្រាយលម្អិត និង Output មានក្នុង exercises/solution_explanations/ ព្រមទាំងសំណួរទ្រឹស្តី ២០ ជាមួយចម្លើយ។
- **Chapter_01_Examples.py**, **Chapter_01_Exercises.py** — the full example and solution code in two master files.
  - File សរុបឧទាហរណ៍មួយ និង File សរុបដំណោះស្រាយមួយ។
- **Chapter01_Practice_EN_KM.ipynb** — one complete self-contained Google Colab/Jupyter notebook with 48 code cells.
  - Notebook មួយពេញលេញ មាន Code Cells ៤៨។

## How to run / របៀបដំណើរការ

Extract the ZIP fully and open a terminal inside the chapter folder (or open any individual Python file in VS Code).
Extract ZIP រួចបើក Terminal ក្នុង Folder មេរៀន ឬបើក Python File នីមួយៗក្នុង VS Code។

Install dependencies in your Python environment:

    python -m pip install -r requirements.txt

Run a single example or exercise:

    python examples/01_mean_minimum_and_maximum.py
    python exercises/01_compute_mean_range_and_population_variance.py

Run all examples or all exercises with the master files:

    python Chapter_01_Examples.py
    python Chapter_01_Exercises.py

Run only a numbered item:

    python Chapter_01_Examples.py --id 14
    python Chapter_01_Exercises.py --id 18

Plots are saved in chapter01_outputs/ relative to your current working directory; individual plot scripts also display the figure when using a graphical backend.
ក្រាបត្រូវបានរក្សាទុកក្នុងថត chapter01_outputs/ តាមទីតាំង Terminal របស់អ្នក។ Python File នីមួយៗដែលគូសក្រាបក៏បង្ហាញក្រាបបើមាន Graphical Backend។

For Google Colab, upload Chapter01_Practice_EN_KM.ipynb. Run cells one by one or select Runtime → Run all. It contains its sample datasets inline. The plain Python files do not depend on the notebook.
សម្រាប់ Google Colab Upload Notebook នោះ ហើយ Run មួយ Cell ម្តងៗ ឬ Run all។ ទិន្នន័យមានក្នុង Notebook រួច។ File Python អាចដំណើរការដោយឯករាជ្យ។

## Notes / ចំណាំ

- The existing 52-page PDF and LaTeX template are preserved unchanged.
- The 29 examples, 18 solved exercises and 20 conceptual questions from the previous package are preserved; the new structure separates each runnable item into its own file.
- All code is original pedagogical material aligned with Chapter 1, using fictional datasets where needed.
- Examples 08 and 25 use clearly labeled numeric fallbacks if optional Numba or statsmodels is unavailable. The fallback is not JIT acceleration or full statistical inference.
- Output formatting, cluster-label ordering, and working directory can vary. Notebook code cells were tested with Python, not a live Colab/Jupyter session.
- For the full setup and LaTeX compilation instructions, see definitions/00_Installation_and_First_Run_EN_KM.md and the preamble in the .tex file.

- PDF ៥២ ទំព័រ និង LaTeX Template បានរក្សាដដែល។
- ខ្លឹមសារកញ្ចប់មុន (ឧទាហរណ៍ ២៩, លំហាត់ ១៨, សំណួរទ្រឹស្តី ២០) នៅដដែល។ កំណែថ្មីបំបែកកូដនីមួយៗជា File ឯករាជ្យ។
- ទិន្នន័យគំរូសម្រាប់ការរៀន និងលំហាត់បន្ថែមរៀបចំថ្មី។
- Example 08 និង 25 មានវិធីជំនួសបើខ្វះ Numba ឬ statsmodels។
- Output អាចខុសគ្នាតាម Version Packages ។ Notebook បានផ្ទៀងផ្ទាត់ដោយ Python មិនមែនបើកផ្ទាល់ក្នុង Colab/Jupyter ទេ។

## Index — individual Python files / បញ្ជី File នីមួយៗ

### Examples

- [01. Mean, minimum and maximum](examples/01_mean_minimum_and_maximum.py) — [Explanation / ពន្យល់](definitions/example_explanations/01_mean_minimum_and_maximum_EN_KM.md)
- [02. Create a DataFrame](examples/02_create_a_dataframe.py) — [Explanation / ពន្យល់](definitions/example_explanations/02_create_a_dataframe_EN_KM.md)
- [03. Inspect array dimensions](examples/03_inspect_array_dimensions.py) — [Explanation / ពន្យល់](definitions/example_explanations/03_inspect_array_dimensions_EN_KM.md)
- [04. Merge two tables](examples/04_merge_two_tables.py) — [Explanation / ពន្យល់](definitions/example_explanations/04_merge_two_tables_EN_KM.md)
- [05. Monthly sales](examples/05_monthly_sales.py) — [Explanation / ពន្យល់](definitions/example_explanations/05_monthly_sales_EN_KM.md)
- [06. Word frequency](examples/06_word_frequency.py) — [Explanation / ពន្យល់](definitions/example_explanations/06_word_frequency_EN_KM.md)
- [07. Pure Python versus NumPy](examples/07_pure_python_versus_numpy.py) — [Explanation / ពន្យល់](definitions/example_explanations/07_pure_python_versus_numpy_EN_KM.md)
- [08. JIT compilation](examples/08_jit_compilation.py) — [Explanation / ពន្យល់](definitions/example_explanations/08_jit_compilation_EN_KM.md)
- [09. Element-wise arithmetic](examples/09_element_wise_arithmetic.py) — [Explanation / ពន្យល់](definitions/example_explanations/09_element_wise_arithmetic_EN_KM.md)
- [10. Matrix multiplication](examples/10_matrix_multiplication.py) — [Explanation / ពន្យល់](definitions/example_explanations/10_matrix_multiplication_EN_KM.md)
- [11. Random generation and array storage](examples/11_random_generation_and_array_storage.py) — [Explanation / ពន្យល់](definitions/example_explanations/11_random_generation_and_array_storage_EN_KM.md)
- [12. Fourier transform](examples/12_fourier_transform.py) — [Explanation / ពន្យល់](definitions/example_explanations/12_fourier_transform_EN_KM.md)
- [13. Series and index alignment](examples/13_series_and_index_alignment.py) — [Explanation / ពន្យល់](definitions/example_explanations/13_series_and_index_alignment_EN_KM.md)
- [14. Cleaning, filtering and grouping](examples/14_cleaning_filtering_and_grouping.py) — [Explanation / ពន្យល់](definitions/example_explanations/14_cleaning_filtering_and_grouping_EN_KM.md)
- [15. Four plot types](examples/15_four_plot_types.py) — [Explanation / ពន្យល់](definitions/example_explanations/15_four_plot_types_EN_KM.md)
- [16. Notebook cell](examples/16_notebook_cell.py) — [Explanation / ពន្យល់](definitions/example_explanations/16_notebook_cell_EN_KM.md)
- [17. Integration](examples/17_integration.py) — [Explanation / ពន្យល់](definitions/example_explanations/17_integration_EN_KM.md)
- [18. Linear system](examples/18_linear_system.py) — [Explanation / ពន្យល់](definitions/example_explanations/18_linear_system_EN_KM.md)
- [19. Optimization](examples/19_optimization.py) — [Explanation / ពន្យល់](definitions/example_explanations/19_optimization_EN_KM.md)
- [20. Signal peaks, sparse storage and gamma](examples/20_signal_peaks_sparse_storage_and_gamma.py) — [Explanation / ពន្យល់](definitions/example_explanations/20_signal_peaks_sparse_storage_and_gamma_EN_KM.md)
- [21. Probability distribution](examples/21_probability_distribution.py) — [Explanation / ពន្យល់](definitions/example_explanations/21_probability_distribution_EN_KM.md)
- [22. Classification](examples/22_classification.py) — [Explanation / ពន្យល់](definitions/example_explanations/22_classification_EN_KM.md)
- [23. Linear regression](examples/23_linear_regression.py) — [Explanation / ពន្យល់](definitions/example_explanations/23_linear_regression_EN_KM.md)
- [24. Clustering and scaling](examples/24_clustering_and_scaling.py) — [Explanation / ពន្យល់](definitions/example_explanations/24_clustering_and_scaling_EN_KM.md)
- [25. Ordinary least squares](examples/25_ordinary_least_squares.py) — [Explanation / ពន្យល់](definitions/example_explanations/25_ordinary_least_squares_EN_KM.md)
- [26. Match textbook display conventions](examples/26_match_textbook_display_conventions.py) — [Explanation / ពន្យល់](definitions/example_explanations/26_match_textbook_display_conventions_EN_KM.md)
- [27. Check the current working directory](examples/27_check_the_current_working_directory.py) — [Explanation / ពន្យល់](definitions/example_explanations/27_check_the_current_working_directory_EN_KM.md)
- [28. Standard aliases](examples/28_standard_aliases.py) — [Explanation / ពន្យល់](definitions/example_explanations/28_standard_aliases_EN_KM.md)
- [29. Complete student-data workflow](examples/29_complete_student_data_workflow.py) — [Explanation / ពន្យល់](definitions/example_explanations/29_complete_student_data_workflow_EN_KM.md)

### Exercises

- [01. Compute mean, range and population variance](exercises/01_compute_mean_range_and_population_variance.py) — [Explanation / ពន្យល់](exercises/solution_explanations/01_compute_mean_range_and_population_variance_EN_KM.md)
- [02. Remove duplicates and calculate a mean](exercises/02_remove_duplicates_and_calculate_a_mean.py) — [Explanation / ពន្យល់](exercises/solution_explanations/02_remove_duplicates_and_calculate_a_mean_EN_KM.md)
- [03. List summary](exercises/03_list_summary.py) — [Explanation / ពន្យល់](exercises/solution_explanations/03_list_summary_EN_KM.md)
- [04. Array dimensions](exercises/04_array_dimensions.py) — [Explanation / ពន្យល់](exercises/solution_explanations/04_array_dimensions_EN_KM.md)
- [05. Element-wise versus matrix product](exercises/05_element_wise_versus_matrix_product.py) — [Explanation / ពន្យល់](exercises/solution_explanations/05_element_wise_versus_matrix_product_EN_KM.md)
- [06. Join related tables](exercises/06_join_related_tables.py) — [Explanation / ពន្យល់](exercises/solution_explanations/06_join_related_tables_EN_KM.md)
- [07. Monthly time series](exercises/07_monthly_time_series.py) — [Explanation / ពន្យល់](exercises/solution_explanations/07_monthly_time_series_EN_KM.md)
- [08. Word frequencies](exercises/08_word_frequencies.py) — [Explanation / ពន្យល់](exercises/solution_explanations/08_word_frequencies_EN_KM.md)
- [09. Clean and group](exercises/09_clean_and_group.py) — [Explanation / ពន្យល់](exercises/solution_explanations/09_clean_and_group_EN_KM.md)
- [10. Index alignment](exercises/10_index_alignment.py) — [Explanation / ពន្យល់](exercises/solution_explanations/10_index_alignment_EN_KM.md)
- [11. Bar chart](exercises/11_bar_chart.py) — [Explanation / ពន្យល់](exercises/solution_explanations/11_bar_chart_EN_KM.md)
- [12. Definite integral](exercises/12_definite_integral.py) — [Explanation / ពន្យល់](exercises/solution_explanations/12_definite_integral_EN_KM.md)
- [13. Solve equations](exercises/13_solve_equations.py) — [Explanation / ពន្យល់](exercises/solution_explanations/13_solve_equations_EN_KM.md)
- [14. Classification](exercises/14_classification.py) — [Explanation / ពន្យល់](exercises/solution_explanations/14_classification_EN_KM.md)
- [15. Linear regression](exercises/15_linear_regression.py) — [Explanation / ពន្យល់](exercises/solution_explanations/15_linear_regression_EN_KM.md)
- [16. Standardization](exercises/16_standardization.py) — [Explanation / ពន្យល់](exercises/solution_explanations/16_standardization_EN_KM.md)
- [17. OLS numerical coefficients](exercises/17_ols_numerical_coefficients.py) — [Explanation / ពន្យល់](exercises/solution_explanations/17_ols_numerical_coefficients_EN_KM.md)
- [18. Mini-project: sales cleaning](exercises/18_mini_project_sales_cleaning.py) — [Explanation / ពន្យល់](exercises/solution_explanations/18_mini_project_sales_cleaning_EN_KM.md)
