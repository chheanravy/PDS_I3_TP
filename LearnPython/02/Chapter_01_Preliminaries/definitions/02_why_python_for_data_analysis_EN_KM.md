## 1.2 — Why Python for data analysis?
### ហេតុអ្វីប្រើ Python សម្រាប់វិភាគទិន្នន័យ?

**General-purpose language**

Python is readable, expressive, and useful beyond analysis, including automation and application development.

Python ជាភាសាទូទៅ ងាយអាន និងប្រើបានសម្រាប់ Automation កម្មវិធី និងការវិភាគទិន្នន័យ។

**Python as glue**

Python can connect high-level code to optimized native libraries, allowing computation and workflow logic to cooperate.

Python ជាភាសាតភ្ជាប់កូដកម្រិតខ្ពស់ទៅ Native Libraries ដែលបានបង្កើនប្រសិទ្ធភាព។

**Two-language problem**

Prototyping and production in separate languages can require rewriting. A shared Python workflow can reduce that burden, though optimized components may still use other languages.

ការសាកល្បង និង Production ដោយភាសាផ្សេងគ្នា អាចត្រូវសរសេរកូដឡើងវិញ។ ការប្រើ Python ទាំងពីរដំណាក់កាលអាចកាត់បន្ថយបញ្ហានេះ។

**Performance and vectorization**

Pure Python loops may have significant overhead for numerical work; NumPy operations can delegate array computation to compiled implementations.

Loop ក្នុង Python សុទ្ធអាចយឺតសម្រាប់ការគណនាធំ។ NumPy អាចបញ្ជូនការគណនាអារេទៅកូដដែល Compile រួច។

**GIL and JIT**

In traditional GIL-enabled CPython, only one thread executes Python bytecode per interpreter at once. Native code may release the lock; Numba JIT can accelerate suitable numeric functions. Speed is workload-dependent.

ក្នុង CPython ដែលប្រើ GIL មាន Thread មួយប៉ុណ្ណោះដំណើរការ Python bytecode ក្នុង Interpreter មួយនៅពេលតែមួយ។ Native Code អាចដោះ GIL ហើយ Numba JIT អាចបង្កើនល្បឿន Function គណនាខ្លះ។ ល្បឿនអាស្រ័យលើការងារ។
