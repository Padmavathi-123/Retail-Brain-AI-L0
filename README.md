# RETAIL BRAIN AI – L0 PROJECT

**AI Super 20 | Standard Track | Level L0**

A practical retail data preparation, quality inspection, evidence-based cleaning, sales analysis and validation project developed using Python.

---

## 1. Project Overview

Retail Brain AI is a structured retail business data analysis project based on a synthetic bakery business named Fresh Loaf Bakery.

The project demonstrates how raw transaction reports from multiple stores and sales channels can be combined, inspected, cleaned using supporting evidence, analyzed and independently verified.

It follows seven tasks, covering the complete workflow from business setup and source report preparation to final evidence packaging.

The main focus is not just producing sales figures, but ensuring that every important data decision is traceable, justified and reproducible.

## 2. Business Scenario

**Business Name:** Fresh Loaf Bakery

| Business Detail | Description |
|---|---|
| Dataset | 1,000 synthetic transaction rows |
| Reporting Period | 1–14 December 2026 |
| Duration | Two consecutive weeks |
| Store 1 | S001 – Campus Corner Shop |
| Store 2 | S002 – Green Homes Bakery |
| Product 1 | P001 – Whole Wheat Bread |
| Product 2 | P002 – White Bread |
| Product 1 Price | INR 50 |
| Product 2 Price | INR 40 |
| Channel 1 | C001 – Counter |
| Channel 2 | C002 – Online |

### Data Privacy

All business and transaction data are synthetic practice data. No real customer information is included.

---

## 3. Project Objectives

- Create a synthetic retail business and its source reports.
- Combine transaction records from multiple reports.
- Prepare preliminary business summaries.
- Inspect records and identify data quality issues.
- Distinguish genuine transactions from confirmed duplicate uploads and unresolved cases.
- Clean records using supporting evidence.
- Maintain complete row-level accountability.
- Prepare known sales subtotals and identify reporting limitations.
- Independently verify calculations using original raw reports.
- Test business questions and changes to source information.
- Prepare a reproducible evidence package.

---

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations |
| OpenPyXL | Excel file support |
| CSV | Transaction and report storage |
| Visual Studio Code | Development environment |
| PowerShell | Command-line execution |
| Git | Version control |
| GitHub | Project repository and source code hosting |

---

# 5. Detailed Task Implementation

## Task 01 – Create Business and Its Reports

**Objective:** Define the business scenario and prepare the original source reports.

### Work Completed

- Created the Fresh Loaf Bakery business profile.
- Defined stores, products, prices and sales channels.
- Generated four sales reports with 250 rows each.
- Prepared store, product and channel master datasets.
- Created daily and weekly reporting registers.
- Prepared supporting evidence for transaction and upload investigation.
- Included discounts and genuine similar purchases.
- Included a large order with supporting confirmation.
- Included a zero-sales report and a missing-report situation.

### Source Reports

1. Store 1 Counter Report
2. Store 1 Online Report
3. Store 2 Counter Report
4. Store 2 Online Report

**Total source records: 1,000.**

### Important Business Rules

- A large order is not automatically an error.
- Similar-looking purchases may be genuine separate transactions.
- A zero-sales report is an explicit confirmation of zero sales.
- A missing report means the information is unavailable, not that sales were zero.

**Main Output:** Original reports, reference datasets, report registers and supporting evidence.

## Task 02 – Combine Records and Prepare Preliminary Summary

**Objective:** Combine source reports and understand the initial condition of the business data.

### Work Completed

- Combined all four source reports.
- Prepared a preliminary transaction dataset.
- Maintained source traceability.
- Examined missing values and invalid timestamps.
- Identified duplicate upload candidates.
- Prepared preliminary sales summaries.
- Analyzed reporting coverage and uncertainties.

### Preliminary Findings

| Finding | Result |
|---|---:|
| Original source records | 1,000 |
| Reported quantity | 3,121 |
| Preliminary reported sales | INR 135,390 |
| Missing cells | 12 |
| Unparseable timestamps | 4 |
| Duplicate candidate rows | 2 |

These figures represent preliminary recorded information and should not automatically be treated as verified final business totals.

**Main Output:** Combined preliminary transactions, summary reports, source traceability and reporting coverage analysis.

## Task 03 – Inspect Records and Explain Problems

**Objective:** Inspect transaction records and document data quality issues without modifying the original raw reports.

### Work Completed

- Inspected a separate copy of the combined dataset.
- Identified missing transaction and product information.
- Examined invalid timestamps.
- Identified negative and zero quantities.
- Checked arithmetic inconsistencies.
- Investigated duplicate upload candidates.
- Documented record-specific findings.
- Identified the effect of issues and the evidence required for resolution.
- Distinguished valid transactions, confirmed issues and unresolved cases.

### Inspection Findings

| Finding | Records |
|---|---:|
| Records inspected | 1,000 |
| Issue records documented | 38 |
| Duplicate candidate rows | 2 |
| Confirmed duplicate upload rows | 2 |
| Missing Transaction IDs | 4 |
| Missing Product IDs | 4 |
| Invalid timestamps | 4 |
| Negative quantities | 4 |
| Zero quantities | 4 |
| Arithmetic mismatches | 12 |

Issue categories can overlap. The counts should not be added together to determine the number of unique affected transactions.

**Main Output:** Inspection copy, data quality checks, issue register, genuine sales examples and explanations.

## Task 04 – Clean Records Using Evidence

**Objective:** Prepare a cleaned working dataset using conservative, evidence-based decisions.

### Work Completed

- Created a separate cleaned working copy.
- Investigated duplicate candidates using the upload manifest.
- Excluded only the confirmed re-upload from the analysis dataset.
- Preserved original source information.
- Maintained unresolved records separately.
- Documented cleaning decisions.
- Maintained row-by-row accountability.

### Cleaning Results

| Category | Records |
|---|---:|
| Original records | 1,000 |
| Cleaned working records | 1,000 |
| Included in analysis | 999 |
| Excluded confirmed re-upload | 1 |
| Unresolved records | 25 |
| Accounted-for records | 1,000 |

The unresolved records were not silently corrected or deleted. They were retained for further investigation.

**Main Output:** Cleaned working transactions, analysis dataset, unresolved records, decision log and row accountability files.

## Task 05 – Final Sales Summary and Independent Verification

**Objective:** Prepare the two-week sales comparison for S001 and independently verify calculations using original raw reports.

### Known Sales Subtotals

| Reporting Period | Known Subtotal |
|---|---:|
| Week 1 | INR 32,110 |
| Week 2 | INR 28,590 |
| Difference | INR -3,520 |

The known subtotal decreased by approximately 10.96%.

### Reporting Limitations

The Week 2 amount must not be interpreted as a complete weekly sales total because:

- The S001 Week 2 weekly report is missing.
- The S001 daily report for 11 December is missing.

A missing report does not mean zero sales.

### Independent Verification

The results were independently calculated directly from original raw reports and compared with the prepared summary.

**Main Output:** Final known subtotals, weekly comparison, independent check and reporting limitations.

## Task 06 – Shop-Owner Questions and Change Tests

**Objective:** Prepare business-owner questions and test the reliability of the analysis when information or question wording changes.

### Work Completed

- Prepared six owner questions.
- Identified answerable and unanswerable questions.
- Tested different wording for the same business question.
- Created a separate test version with one valid row missing.
- Restored the original saved version.
- Compared SHA-256 hashes and reproduced the original subtotal.

### Test Results

**Changed Wording Test**

The questions:

- Show S001 sales for Week 1.
- Campus Corner first week.

Both returned the same known subtotal of INR 32,110.

**Missing Information Test**

A separate test copy was created with one valid row removed.

- Original rows: 1,000
- Changed rows: 999
- Original subtotal: INR 32,110
- Changed subtotal: INR 32,010

**Restore and Reproduce Test**

The original saved dataset was restored and checked using SHA-256 comparison and subtotal reproduction.

The tests demonstrate the importance of preserving original data and validating changes independently.

**Main Output:** Owner questions, changed wording test, missing information test and restore/reproduce evidence.

## Task 07 – Prepare Reproducible Evidence Package

**Objective:** Organize project evidence and prepare a reviewer-friendly handover.

### Work Completed

- Generated an evidence index.
- Prepared the L0 completion checklist.
- Created final handover notes.
- Organized evidence files from all seven tasks.
- Prepared a five-minute video script and shot list.
- Included a recording checklist.

### Evidence Index

| Status | Count |
|---|---:|
| Present | 38 |
| Missing | 0 |

The video guide is designed for a five-minute presentation, within the platform's 15-minute maximum.

**Main Output:** Evidence index, final handover, completion checklist and video presentation guide.

---

# 6. Project Folder Structure

```text
Retail_Brain_AI_L0_1000/
│
├── Documentation/
│   ├── BUILD_VALIDATION.txt
│   ├── Business_Profile_and_Rules.txt
│   └── Reviewer_Guide.txt
│
├── Task_01/
│   ├── Raw_Reports/
│   ├── Reference_Data/
│   ├── Report_Registers/
│   ├── Supporting_Evidence/
│   ├── Task_01_Notes.txt
│   └── task1_create_business_and_reports.py
│
├── Task_02/
│   ├── Preliminary_Summary/
│   ├── Working_Data/
│   ├── inspect_duplicates.py
│   └── task2_combine_and_preliminary_summary.py
│
├── Task_03/
│   ├── Findings/
│   ├── Inspection_Copy/
│   └── task3_inspect_copy_and_explain.py
│
├── Task_04/
│   ├── Cleaned_Data/
│   ├── Decision_Logs/
│   └── task4_clean_with_evidence.py
│
├── Task_05/
│   ├── Final_Summary/
│   └── task5_final_summary_and_independent_check.py
│
├── Task_06/
│   ├── Changed_Versions/
│   ├── Owner_Questions/
│   ├── Test_Results/
│   └── task6_questions_and_change_tests.py
│
├── Task_07/
│   ├── Evidence_Index/
│   ├── Video_Guide/
│   └── task7_build_evidence_package.py
│
├── .gitignore
├── README_START_HERE.txt
├── run_all_tasks.py
└── README.md
```

---

# 7. Setup and Execution Instructions

### Prerequisites

- Python 3.12
- Visual Studio Code
- Required Python libraries

### Step 1 – Extract and Open

1. Extract the project ZIP file.
2. Open the extracted `Retail_Brain_AI_L0_1000` folder in VS Code.
3. Open a terminal in the project root folder.

### Step 2 – Install Dependencies

Run this command once:

```bash
python -m pip install pandas numpy openpyxl
```

### Step 3 – Run Tasks in Order

```bash
python Task_01/task1_create_business_and_reports.py
python Task_02/task2_combine_and_preliminary_summary.py
python Task_03/task3_inspect_copy_and_explain.py
python Task_04/task4_clean_with_evidence.py
python Task_05/task5_final_summary_and_independent_check.py
python Task_06/task6_questions_and_change_tests.py
python Task_07/task7_build_evidence_package.py
```

### Run All Tasks

The project also includes a main execution script:

```bash
python run_all_tasks.py
```

### Important Execution Note

Run each task in order from the project root folder.

The scripts recreate their own task outputs. Do not manually edit the original Task 01 raw reports.

---

# 8. Key Results and Project Outcomes

- Created four original sales reports containing 1,000 synthetic transaction rows.
- Combined the reports into one preliminary dataset.
- Identified and documented data quality issues.
- Investigated duplicate upload evidence.
- Preserved the original source records.
- Excluded one confirmed re-upload from the analysis dataset.
- Maintained 25 unresolved records separately.
- Prepared known sales subtotals for S001.
- Independently verified calculations directly from original reports.
- Tested changed wording and missing information.
- Restored and reproduced the original saved dataset.
- Prepared a structured evidence package containing 38 present items.

---

# 9. Data Quality Principles and Limitations

This project follows conservative data handling principles.

1. Missing reports must not be interpreted as zero sales.
2. An explicit zero-sales report is different from a missing report.
3. Similar-looking purchases are not duplicates when separate receipts and transaction IDs support separate purchases.
4. Large orders are not automatically errors.
5. An arithmetic mismatch confirms inconsistency, but does not establish which field is correct.
6. Invalid dates and missing fields must not be repaired by guessing.
7. Weekly totals with missing reports must be described as known subtotals, not complete totals.
8. Original reports must remain unchanged during inspection and cleaning.
9. Every cleaning decision should have supporting evidence and a documented reason.

---

# 10. Conclusion

Retail Brain AI – L0 demonstrates an end-to-end retail data preparation and analysis workflow.

Through seven structured tasks, the project covers business setup, report generation, data integration, quality inspection, evidence-based cleaning, sales summarization, independent verification, business-question testing and final documentation.

The project emphasizes accuracy, transparency, source traceability and reproducibility rather than making unsupported assumptions about incomplete business data.

It demonstrates how Python and structured data analysis techniques can support reliable business reporting and informed decision-making.

---

## Project Details

**Project Name:** Retail Brain AI

**Business Scenario:** Fresh Loaf Bakery

**Program:** AI Super 20

**Track:** Standard Track

**Level:** L0

**Dataset:** 1,000 Synthetic Transaction Rows

**Programming Language:** Python 3.12

**Repository:** [Retail Brain AI – L0](https://github.com/Padmavathi-123/Retail-Brain-AI-L0)
