
import os
import glob
import pandas as pd

os.makedirs("Task_05/Final_Summary", exist_ok=True)

clean = pd.read_csv(
    "Task_04/Cleaned_Data/Cleaned_Working_Transactions.csv"
)

daily = pd.read_csv(
    "Task_01/Report_Registers/Daily_Report_Register.csv"
)

weekly = pd.read_csv(
    "Task_01/Report_Registers/Weekly_Report_Register.csv"
)

# Select records that passed all Task 4 checks.
verified = clean[
    (clean["Store_ID"] == "S001") &
    (clean["Review_Status"] == "Retained - checks passed")
].copy()

verified["Parsed_Date"] = pd.to_datetime(
    verified["Parsed_Date"],
    errors="coerce"
)

# Assign weeks using the actual reporting dates.
verified["Week"] = verified["Parsed_Date"].apply(
    lambda x: (
        "Week 1" if pd.Timestamp("2026-12-01") <= x <= pd.Timestamp("2026-12-07")
        else "Week 2" if pd.Timestamp("2026-12-08") <= x <= pd.Timestamp("2026-12-14")
        else None
    ) if pd.notna(x) else None
)

verified = verified[verified["Week"].notna()].copy()

verified["Calculated_Sales"] = (
    verified["Quantity"] * verified["Unit_Price_INR"]
    - verified["Discount_INR"]
)

summary = verified.groupby("Week").agg(
    Verified_Record_Count=("Transaction_ID", "count"),
    Known_Quantity_Subtotal=("Quantity", "sum"),
    Known_Sales_Subtotal_INR=("Calculated_Sales", "sum")
).reindex(["Week 1", "Week 2"], fill_value=0).reset_index()

# Add weekly report status.
status = weekly[
    weekly["Store_ID"] == "S001"
].set_index("Week")["Report_Status"].to_dict()

summary["Weekly_Report_Status"] = summary["Week"].map(status)

# Count missing daily reports for each week.
daily["Report_Date"] = pd.to_datetime(daily["Report_Date"])

missing_daily = daily[
    (daily["Store_ID"] == "S001") &
    (daily["Report_Status"] == "Missing")
].copy()

missing_counts = []

for week, start, end in [
    ("Week 1", "2026-12-01", "2026-12-07"),
    ("Week 2", "2026-12-08", "2026-12-14")
]:
    count = missing_daily[
        missing_daily["Report_Date"].between(start, end)
    ].shape[0]
    missing_counts.append(count)

summary["Missing_Daily_Report_Count"] = missing_counts

summary["Interpretation"] = summary.apply(
    lambda r: (
        "Incomplete - weekly report missing"
        if r["Weekly_Report_Status"] == "Missing"
        else "Available records; daily report coverage checked"
    ),
    axis=1
)

summary.to_csv(
    "Task_05/Final_Summary/S001_Two_Week_Known_Subtotals.csv",
    index=False
)

# Compare the two known subtotals.
w1 = int(
    summary.loc[
        summary["Week"] == "Week 1",
        "Known_Sales_Subtotal_INR"
    ].iloc[0]
)

w2 = int(
    summary.loc[
        summary["Week"] == "Week 2",
        "Known_Sales_Subtotal_INR"
    ].iloc[0]
)

change = w2 - w1

comparison = pd.DataFrame([{
    "Store_ID": "S001",
    "Week_1_Known_Subtotal_INR": w1,
    "Week_2_Known_Subtotal_INR": w2,
    "Change_INR": change,
    "Change_Direction": (
        "Increase" if change > 0
        else "Decrease" if change < 0
        else "No change"
    ),
    "Percentage_Change_Between_Known_Subtotals": (
        round((change / w1) * 100, 2) if w1 else None
    ),
    "Conclusion_Limit": (
        "These are known subtotals, not complete weekly totals. "
        "S001 Week 2 weekly report is missing and the daily report "
        "for December 11 is missing."
    )
}])

comparison.to_csv(
    "Task_05/Final_Summary/S001_Week_Comparison.csv",
    index=False
)

# Independently reopen the original raw reports.
raw_paths = sorted(
    glob.glob("Task_01/Raw_Reports/Store_*/*.csv")
)

frames = []

for path in raw_paths:
    frame = pd.read_csv(path)
    frame["Source_File"] = os.path.basename(path)
    frames.append(frame)

original = pd.concat(frames, ignore_index=True)

# Use the upload manifest to identify the exact re-upload.
manifest = pd.read_csv(
    "Task_01/Supporting_Evidence/Upload_Manifest.csv"
)

match_columns = [
    "Transaction_ID",
    "Receipt_No",
    "Store_ID",
    "Source_File",
    "Upload_Batch_ID"
]

original = original.merge(
    manifest[match_columns + ["Upload_Status"]],
    on=match_columns,
    how="left",
    validate="many_to_one"
)

original["Upload_Status"] = original["Upload_Status"].fillna(
    "No manifest match"
)

# Recalculate eligibility from original records.
for col in [
    "Quantity",
    "Unit_Price_INR",
    "Discount_INR",
    "Reported_Net_Sales_INR"
]:
    original[col] = pd.to_numeric(
        original[col],
        errors="coerce"
    )

original["Parsed"] = pd.to_datetime(
    original["Transaction_Date_Time"],
    errors="coerce"
)

original["Calc"] = (
    original["Quantity"] * original["Unit_Price_INR"]
    - original["Discount_INR"]
)

original["Channel_Valid"] = original["Channel_ID"].isin(
    pd.read_csv(
        "Task_01/Reference_Data/Channel_Master.csv"
    )["Channel_ID"]
)

original["Duplicate_ID_Group"] = (
    original["Transaction_ID"].notna()
    & original.duplicated("Transaction_ID", keep=False)
)

eligible = original[
    (original["Store_ID"] == "S001") &
    original["Transaction_ID"].notna() &
    original["Product_ID"].notna() &
    original["Parsed"].notna() &
    (original["Quantity"] > 0) &
    (original["Reported_Net_Sales_INR"] == original["Calc"]) &
    original["Channel_Valid"] &
    (original["Upload_Status"] != "Re-upload") &
    (
        ~original["Duplicate_ID_Group"] |
        (original["Upload_Status"] == "Original upload")
    )
].copy()

eligible["Week"] = eligible["Parsed"].apply(
    lambda x: (
        "Week 1" if pd.Timestamp("2026-12-01") <= x <= pd.Timestamp("2026-12-07")
        else "Week 2" if pd.Timestamp("2026-12-08") <= x <= pd.Timestamp("2026-12-14")
        else None
    )
)

eligible = eligible[eligible["Week"].notna()]

independent = eligible.groupby("Week")["Calc"].sum().reindex(
    ["Week 1", "Week 2"],
    fill_value=0
)

verification_rows = []

for week, grouped_total in [
    ("Week 1", w1),
    ("Week 2", w2)
]:
    independent_total = int(independent.loc[week])

    verification_rows.append([
        week,
        grouped_total,
        independent_total,
        "PASS" if grouped_total == independent_total else "FAIL",
        "Recalculated independently from original raw reports and upload manifest"
    ])

verification = pd.DataFrame(
    verification_rows,
    columns=[
        "Week",
        "Cleaned_Summary_Total_INR",
        "Independent_Original_Source_Total_INR",
        "Verification",
        "Method"
    ]
)

verification.to_csv(
    "Task_05/Final_Summary/Independent_Check_From_Originals.csv",
    index=False
)

# Compare preliminary and final figures.
prelim = pd.read_csv(
    "Task_02/Preliminary_Summary/Overall_Preliminary_Summary.csv"
)

unresolved = clean[
    (clean["Store_ID"] == "S001") &
    (clean["Review_Status"] != "Retained - checks passed")
]

difference_note = pd.DataFrame([{
    "Preliminary_All_Stores_Reported_Sales_INR": int(
        prelim["Reported_Sales_INR_Unverified"].iloc[0]
    ),
    "Final_S001_Verified_Sales_INR": int(
        verified["Calculated_Sales"].sum()
    ),
    "S001_Unresolved_Reported_Sales_INR": int(
        unresolved["Reported_Net_Sales_INR"].sum()
    ),
    "Explanation": (
        "Not directly comparable. Preliminary figures include all stores "
        "and reported rows. Final figures include only S001 records passing "
        "checks. Missing reports and unresolved records limit conclusions."
    )
}])

difference_note.to_csv(
    "Task_05/Final_Summary/Preliminary_to_Final_Explanation.csv",
    index=False
)

# Save the conclusion.
with open(
    "Task_05/Final_Summary/Task_05_Conclusion.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write("TASK 5 - TWO-WEEK COMPARISON FOR S001\n")
    f.write(f"Week 1 known subtotal INR: {w1}\n")
    f.write(f"Week 2 known subtotal INR: {w2}\n")
    f.write(f"Change INR: {change}\n")
    f.write(
        "These are known subtotals, not complete weekly totals.\n"
    )
    f.write(
        "S001 Week 2 weekly report is missing.\n"
    )
    f.write(
        "S001 daily report for December 11 is missing.\n"
    )
    f.write(
        "Week 1 daily reports are all marked received.\n"
    )
    f.write(
        "Independent verification uses original raw reports and upload manifest.\n"
    )
    f.write(
        "See Independent_Check_From_Originals.csv for PASS/FAIL results.\n"
    )
    f.write(
        "Preliminary and final figures have different scopes and are not directly comparable.\n"
    )

print("TASK 5 COMPLETE")
print("\nWEEKLY KNOWN SUBTOTALS")
print(summary.to_string(index=False))

print("\nWEEK COMPARISON")
print(comparison.to_string(index=False))

print("\nINDEPENDENT VERIFICATION")
print(verification.to_string(index=False))
