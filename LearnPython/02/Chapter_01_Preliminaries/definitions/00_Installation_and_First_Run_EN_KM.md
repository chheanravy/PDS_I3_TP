### Installation and first run / ការដំឡើង និងការដំណើរការដំបូង

**Option A — Google Colab:** upload the notebook to Colab, then choose Runtime → Run all. If a required package is missing, run a separate code cell with `%pip install numpy pandas matplotlib scipy scikit-learn seaborn statsmodels numba`, then restart the runtime if prompted.
**ជម្រើស A — Google Colab:** Upload Notebook ហើយជ្រើស Runtime → Run all។ បើខ្វះ Package ប្រើ Cell ដាច់ដោយឡែកសម្រាប់ដំឡើង រួច Restart Runtime ប្រសិនបើត្រូវការ។

**Option B — VS Code or local Jupyter:** extract the ZIP, open a terminal in the chapter folder, and create an isolated environment.

**ជម្រើស B — VS Code ឬ Jupyter:** Extract ZIP បើក Terminal ក្នុងថត Chapter ហើយបង្កើត Environment ដាច់ដោយឡែក។

    python -m venv .venv

Windows PowerShell / Windows៖

    .venv\Scripts\Activate.ps1

Linux/macOS៖

    source .venv/bin/activate

Then install dependencies and open the notebook / បន្ទាប់មកដំឡើង Package និងបើក Notebook៖

    python -m pip install -r requirements.txt
    jupyter notebook

Alternatively, with Miniconda / បើប្រើ Miniconda៖

    conda create -n pydata-ch1 python=3.12
    conda activate pydata-ch1
    python -m pip install -r requirements.txt

The 2022 textbook uses a particular conda workflow and Python version. This package uses a compatible modern Python environment rather than claiming an exact reproduction. For Windows/macOS/Linux, obtain the appropriate installer from the official Python or Miniconda website; no installation commands here run automatically.

សៀវភៅឆ្នាំ 2022 ប្រើបរិស្ថាន conda និងជំនាន់ Python ជាក់លាក់។ កញ្ចប់នេះប្រើបរិស្ថានទំនើបដែលសមស្រប មិនអះអាងថាដូចសៀវភៅទាំងស្រុងទេ។ ទាញយក Installer តាមប្រព័ន្ធ Windows/macOS/Linux ពីគេហទំព័រផ្លូវការ។ ពាក្យបញ្ជាទាំងនេះមិនដំណើរការស្វ័យប្រវត្តិទេ។
