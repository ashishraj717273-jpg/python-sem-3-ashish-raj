# Python Practical – Semester 3

**Name:** Ashish Raj<br>
**Roll Number:** Ru-26-02874<br>
**Course:** Problem Solving Using Python Programming

## Attempted Questions (2 per Unit)

| Unit | Q. No. | Program | File |
|------|--------|---------|------|
| Unit 1 | 1.2 | Text Forensics & Password Policy Auditor | `Unit_1/1.2_text_forensics_password_auditor.py` |
| Unit 1 | 1.3 | Immutable Student Gradebook Analytics | `Unit_1/1.3_immutable_student_gradebook.py` |
| Unit 2 | 2.1 | Modular Retail Inventory & Billing System | `Unit_2/2.1_retail_inventory_billing.py` (+ `Unit_2/billing_utils.py`) |
| Unit 2 | 2.2 | Functional Data Pipeline & Recursive Toolkit | `Unit_2/2.2_functional_data_pipeline.py` |
| Unit 3 | 3.1 | Multi-Account Banking Application | `Unit_3/3.1_multi_account_banking.py` |
| Unit 3 | 3.3 | OOP Library Management Capstone | `Unit_3/3.3_oop_library_management.py` |
| Unit 4 | 4.1 | Multi-File Log Analyzer & Report Generator | `Unit_4/4.1_log_analyzer.py` |
| Unit 4 | 4.2 | Structured Data ETL Pipeline (CSV → JSON & XML) | `Unit_4/4.2_etl_pipeline.py` |
| Unit 5 | 5.1 | End-to-End Sales Data Cleaning & Aggregation | `Unit_5/5.1_sales_cleaning.py` |
| Unit 5 | 5.2 | Multi-Chart Student Performance Report | `Unit_5/5.2_student_performance_charts.py` |

## Unit-wise Files

### Unit 1
- `1.2_text_forensics_password_auditor.py`
- `1.3_immutable_student_gradebook.py`
- `sample_output_1.2.txt`, `sample_output_1.3.txt`

### Unit 2
- `2.1_retail_inventory_billing.py`, `billing_utils.py` (helper module)
- `2.2_functional_data_pipeline.py`
- `sample_output_2.1.txt`, `sample_output_2.2.txt`

### Unit 3
- `3.1_multi_account_banking.py`
- `3.3_oop_library_management.py`
- `sample_output_3.1.txt`, `sample_output_3.3.txt`

### Unit 4
- `4.1_log_analyzer.py` → `server.log`, `report.txt`, `audit.txt`
- `4.2_etl_pipeline.py` → `students.csv`, `students_filtered.csv`, `students_report.json`, `students_report.xml`, `students_report.html`
- `sample_output_4.1.txt`, `sample_output_4.2.txt`

### Unit 5
- `5.1_sales_cleaning.py` → `sales_transactions.csv`, `sales_cleaned.csv`, `sales_summary.txt`
- `5.2_student_performance_charts.py` → `student_performance.csv`, `student_performance_summary.txt`, `subject_averages_bar.png`, `grade_distribution_pie.png`, `overall_percentage_histogram.png`
- `sample_output_5.1.txt`, `sample_output_5.2.txt`

## Requirements

- Python 3.10 or newer
- `pandas` and `matplotlib` for Unit 5 only

```bash
pip install -r requirements.txt
```

## How to Run

Run Unit 1, Unit 2, and Unit 3 programs from the repository root. These programs are interactive. Unit 2 programs also support `--demo` to run with built-in sample data. Unit 4 and Unit 5 programs create or update their data files and outputs in the current folder, so run them from inside their own unit folder.

```bash
python Unit_1/1.2_text_forensics_password_auditor.py
python Unit_1/1.3_immutable_student_gradebook.py

python Unit_2/2.1_retail_inventory_billing.py
python Unit_2/2.1_retail_inventory_billing.py --demo
python Unit_2/2.2_functional_data_pipeline.py
python Unit_2/2.2_functional_data_pipeline.py --demo

python Unit_3/3.1_multi_account_banking.py
python Unit_3/3.3_oop_library_management.py
```

Unit 4:

```bash
cd Unit_4
python 4.1_log_analyzer.py
python 4.2_etl_pipeline.py
cd ..
```

Unit 5:

```bash
cd Unit_5
python 5.1_sales_cleaning.py
python 5.2_student_performance_charts.py
cd ..
```
