# Python Programming Practicals

**Name:** VINEET VIDYARTHI  
**ERP / Roll Number:** 11679  
**Section:** 3A  
**Repository name:** `Python-Practical-Vineet-Vidyarthi-11679`

## Practical selection

The assignment allows **any 2 programs from each unit**. This repository contains 10 completed practicals:

| Unit | Selected questions | Practical titles |
|---|---|---|
| Unit 1 | **1.2, 1.3** | Text Forensics & Password Policy Auditor; Immutable Student Gradebook Analytics |
| Unit 2 | **2.1, 2.2** | Modular Retail Inventory & Billing System; Functional Data Pipeline & Recursive Toolkit |
| Unit 3 | **3.1, 3.2** | Multi-Account Banking Application; University Employee & Payroll System |
| Unit 4 | **4.1, 4.3** | Multi-File Log Analyzer & Report Generator; NumPy Numerical Weather/Sales Matrix Analyzer |
| Unit 5 | **5.1, 5.2** | End-to-End Sales Data Cleaning & Aggregation; Multi-Chart Student Performance Report |

## Folder structure

```text
Python-Practical-Vineet-Vidyarthi-11679/
├── README.md
├── requirements.txt
├── Unit_1/
│   ├── 1.2_text_forensics_password_auditor.py
│   └── 1.3_immutable_student_gradebook.py
├── Unit_2/
│   ├── billing_utils.py
│   ├── 2.1_modular_retail_inventory_billing.py
│   └── 2.2_functional_data_pipeline_recursive_toolkit.py
├── Unit_3/
│   ├── 3.1_multi_account_banking_application.py
│   └── 3.2_university_employee_payroll.py
├── Unit_4/
│   ├── 4.1_multi_file_log_analyzer.py
│   ├── server.log
│   └── 4.3_numpy_weather_sales_matrix.py
└── Unit_5/
    ├── 5.1_sales_data_cleaning_aggregation.py
    └── 5.2_student_performance_charts.py
```

Programs also create supporting files in their own unit folder when they run. This ZIP includes example console outputs (`sample_output_*.txt`), the Q2.1 starter inventory and invoice, the Q3.2 payroll CSV, the Q4.1 sample log and analysis report, the Q4.3 NumPy CSV/NPY output, and the Q5.1/Q5.2 sample datasets, summaries, and chart images.

## Requirements

- Python 3.10 or newer is recommended.
- Install the libraries used in Units 4 and 5:

```bash
python -m pip install -r requirements.txt
```

## How to run

Open Terminal in this repository's root folder. Run one practical at a time, for example:

```bash
python Unit_1/1.2_text_forensics_password_auditor.py
python Unit_1/1.3_immutable_student_gradebook.py
python Unit_2/2.1_modular_retail_inventory_billing.py
python Unit_2/2.2_functional_data_pipeline_recursive_toolkit.py
python Unit_3/3.1_multi_account_banking_application.py
python Unit_3/3.2_university_employee_payroll.py
python Unit_4/4.1_multi_file_log_analyzer.py
python Unit_4/4.3_numpy_weather_sales_matrix.py
python Unit_5/5.1_sales_data_cleaning_aggregation.py
python Unit_5/5.2_student_performance_charts.py
```

`billing_utils.py` must remain in the same `Unit_2` folder as the Q2.1 main program because it is imported as a custom module. The chart program saves three 300-DPI PNG files in `Unit_5`.

## Notes

- Every practical source file starts with the student's name, ERP/roll number, section, unit, and question number.
- Q1.3 uses four subjects and a 40-mark pass threshold per subject for demonstration; grade bands are A (90+), B (80-89.99), C (70-79.99), D (60-69.99), and F (below 60).
- Q2.1 uses sample inventory and a demo tiered discount policy (5% from Rs. 1,000 and 10% from Rs. 3,000) plus 5% GST.
- Q3.1 starts with two sample bank accounts so deposit, withdrawal, and transfer operations can be tested immediately.
- Q4.3 uses a fixed random seed so that the NumPy sample data can be reproduced.
- Q5.1 and Q5.2 generate their own sample datasets; no external dataset is required.

## GitHub submission

Create a **public** GitHub repository named `Python-Practical-Vineet-Vidyarthi-11679`, then upload the contents of this folder. Keep the unit folders and the root README together so the submission follows the assignment's required structure.
