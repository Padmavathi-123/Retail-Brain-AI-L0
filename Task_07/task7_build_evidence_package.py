
import os
import hashlib
import pandas as pd

os.makedirs("Task_07/Evidence_Index", exist_ok=True)
os.makedirs("Task_07/Video_Guide", exist_ok=True)

required = [
    "README_START_HERE.txt",
    "Documentation/Business_Profile_and_Rules.txt",

    "Task_01/task1_create_business_and_reports.py",
    "Task_01/Task_01_Notes.txt",
    "Task_01/Raw_Reports/Store_1/Store_1_Counter_Report.csv",
    "Task_01/Raw_Reports/Store_1/Store_1_Online_Report.csv",
    "Task_01/Raw_Reports/Store_2/Store_2_Counter_Report.csv",
    "Task_01/Raw_Reports/Store_2/Store_2_Online_Report.csv",
    "Task_01/Supporting_Evidence/Upload_Manifest.csv",
    "Task_01/Supporting_Evidence/College_Event_Order_Confirmation.csv",

    "Task_02/task2_combine_and_preliminary_summary.py",
    "Task_02/Working_Data/Combined_Preliminary_Transactions.csv",
    "Task_02/Preliminary_Summary/Preliminary_Findings.txt",
    "Task_02/Preliminary_Summary/Daily_Report_Coverage.csv",
    "Task_02/Preliminary_Summary/Weekly_Report_Coverage.csv",

    "Task_03/task3_inspect_copy_and_explain.py",
    "Task_03/Findings/Record_Level_Issue_Register.csv",
    "Task_03/Findings/Task_03_Explanation.txt",

    "Task_04/task4_clean_with_evidence.py",
    "Task_04/Cleaned_Data/Cleaned_Working_Transactions.csv",
    "Task_04/Cleaned_Data/Transactions_For_Analysis.csv",
    "Task_04/Cleaned_Data/Unresolved_Records.csv",
    "Task_04/Decision_Logs/Cleaning_Decision_Log.csv",
    "Task_04/Decision_Logs/Row_By_Row_Accountability.csv",

    "Task_05/task5_final_summary_and_independent_check.py",
    "Task_05/Final_Summary/S001_Two_Week_Known_Subtotals.csv",
    "Task_05/Final_Summary/S001_Week_Comparison.csv",
    "Task_05/Final_Summary/Independent_Check_From_Originals.csv",
    "Task_05/Final_Summary/Task_05_Conclusion.txt",

    "Task_06/task6_questions_and_change_tests.py",
    "Task_06/Owner_Questions/Owner_Questions_and_Answers.csv",
    "Task_06/Test_Results/Changed_Wording_Test.csv",
    "Task_06/Test_Results/Missing_Information_Test.csv",
    "Task_06/Test_Results/Restore_Reproduce_Test.csv",
    "Task_06/Test_Results/Task_06_Explanation.txt",
    "Task_06/Changed_Versions/Combined_With_One_Valid_Row_Missing.csv",
    "Task_06/Changed_Versions/Restored_Combined_From_Original.csv",

    "Task_07/task7_build_evidence_package.py"
]

rows = []

for path in required:
    if os.path.exists(path):
        with open(path, "rb") as f:
            digest = hashlib.sha256(f.read()).hexdigest()

        rows.append([
            path,
            os.path.getsize(path),
            digest,
            "Present"
        ])
    else:
        rows.append([path, None, None, "MISSING"])

pd.DataFrame(rows, columns=[
    "Evidence_File",
    "Size_Bytes",
    "SHA256",
    "Status"
]).to_csv(
    "Task_07/Evidence_Index/Evidence_Index.csv",
    index=False
)

checklist = [
    ["Task 1", "Business scope, source reports, two stores, products, channels, discounts, similar purchases, large order, zero-sales and missing report", "Included"],
    ["Task 2", "Combined preliminary summary, report coverage, uncertainty and source traceability", "Included"],
    ["Task 3", "Record-level findings, impacts, evidence needed and issue classification", "Included"],
    ["Task 4", "Evidence-based decisions, row accountability, genuine purchases preserved and unresolved rows visible", "Included"],
    ["Task 5", "S001 weekly known subtotals, completeness limitations and independent verification", "Included"],
    ["Task 6", "Owner questions, wording test, missing-information test and restore/reproduce test", "Included"],
    ["Task 7", "Evidence index, handover, reproduction instructions and video plan", "Included - student must record video"]
]

pd.DataFrame(checklist, columns=[
    "Task",
    "Completion_Check",
    "Package_Status"
]).to_csv(
    "Task_07/Evidence_Index/L0_Completion_Checklist.csv",
    index=False
)

video = [
    "L0 VIDEO PLAN - TARGET ABOUT 5 MINUTES (MAXIMUM 15 MINUTES)",
    "",
    "0:00-0:35 INTRODUCTION",
    "Introduce Fresh Loaf Bakery, two stores, two products, two channels, the two-week period and synthetic data.",
    "",
    "0:35-1:15 TASK 1 AND TASK 2",
    "Show four source reports, report registers, similar purchases, large order, combined data and preliminary summary.",
    "",
    "1:15-2:05 TASK 3",
    "Show record-level issues, missing fields, invalid dates, arithmetic mismatches and duplicate evidence.",
    "",
    "2:05-2:55 TASK 4",
    "Show cleaning decisions and row accountability. Explain why genuine purchases were preserved and unresolved records were retained.",
    "",
    "2:55-3:55 TASK 5",
    "Show S001 weekly comparison and independent verification. Explain known subtotals and missing-report limitations.",
    "",
    "3:55-4:35 TASK 6",
    "Show changed wording, missing-information and restore/reproduce test results.",
    "",
    "4:35-5:00 TASK 7 AND LIMITATIONS",
    "Show the evidence index and explain remaining uncertainties.",
    "",
    "RECORDING CHECKLIST",
    "- Record your own screen and voice.",
    "- Keep the video within 15 minutes.",
    "- Show the outputs from this exact project version.",
    "- Save the actual video alongside the project if the portal permits."
]

with open(
    "Task_07/Video_Guide/Five_Minute_Video_Script_and_Shot_List.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write("\n".join(video) + "\n")

handover = [
    "L0 EVIDENCE PACKAGE",
    "Use README_START_HERE.txt to reproduce all seven tasks.",
    "The video guide is a recording plan; the student must record and submit the actual video.",
    "Unresolved records remain visible and require owner or source evidence.",
    "S001 weekly sales are known subtotals, not complete totals where reports are missing.",
    "Check Evidence_Index.csv for missing files before submission."
]

with open(
    "Task_07/Evidence_Index/FINAL_HANDOVER.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write("\n".join(handover) + "\n")

print("TASK 7 COMPLETE")
print("Evidence index, checklist, handover and video guide saved.")
print("Check the evidence index for any MISSING files.")