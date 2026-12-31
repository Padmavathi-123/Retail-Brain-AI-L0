RETAIL BRAIN AI - L0 DATASET PREPARATION
========================================
Business: Fresh Loaf Bakery
Dataset: 1,000 synthetic transaction rows
Period: 1-14 December 2026 (two consecutive weeks)
Stores: S001 Campus Corner Shop; S002 Green Homes Bakery
Products: P001 Whole Wheat Bread (INR 50); P002 White Bread (INR 40)
Channels: C001 Counter; C002 Online

IMPORTANT: All business and transaction data are synthetic practice data.
No real customer information is included.

SETUP
1. Extract this ZIP.
2. Open the extracted Retail_Brain_AI_L0_1000 folder in VS Code.
3. Open a terminal in this folder.
4. Install dependencies once:
   python -m pip install pandas numpy openpyxl
5. Run tasks in order:
   python Task_01/task1_create_business_and_reports.py
   python Task_02/task2_combine_and_preliminary_summary.py
   python Task_03/task3_inspect_copy_and_explain.py
   python Task_04/task4_clean_with_evidence.py
   python Task_05/task5_final_summary_and_independent_check.py
   python Task_06/task6_questions_and_change_tests.py
   python Task_07/task7_build_evidence_package.py

To run all tasks in order:
   python run_all_tasks.py

IMPORTANT RUNNING NOTE
Run each task in order from this project folder. The scripts recreate their
own task outputs. Do not manually edit the original Task_01 raw reports.

TASK PURPOSES
Task 1: Business scope, rules, source reports, reporting registers, discounts,
        two genuine similar purchases, large order, zero-sales and missing report.
Task 2: Combined preliminary dataset, source traceability, unverified summary,
        reporting coverage and uncertainties.
Task 3: Record-specific inspection findings, effects, evidence needed, and
        distinction between valid, confirmed issue, and unresolved cases.
Task 4: Separate cleaned working copy, conservative evidence-based actions,
        decision log, unresolved rows and complete row accounting.
Task 5: Two-week comparison for S001, known subtotal vs completeness limits,
        and independent calculation directly from original raw reports.
Task 6: Answerable/unanswerable owner questions, wording tests, missing-data
        test, saved versions, and restore/reproduce test.
Task 7: Reproducible evidence index, handover notes, five-minute video plan
        (within the platform's 15-minute maximum), and recording checklist.

DO NOT OVERCLAIM
- Missing report does not mean zero sales.
- A zero-sales report is an explicit confirmation, not a missing report.
- Similar-looking purchases are not duplicates when separate receipts and
  transaction IDs support separate purchases.
- A large order is not automatically an error.
- An arithmetic mismatch confirms inconsistency, not which field is correct.
- Invalid dates and missing fields are not repaired by guessing.
- Weekly totals for a week with a missing report are known subtotals, not
  complete totals.
