
import os
import glob
import pandas as pd

os.makedirs("Task_02/Working_Data", exist_ok=True)
os.makedirs("Task_02/Preliminary_Summary", exist_ok=True)

source_files = sorted(
    glob.glob("Task_01/Raw_Reports/Store_*/*.csv")
)

if len(source_files) != 4:
    raise ValueError(
        f"Expected 4 source files, but found {len(source_files)}"
    )

frames = []

for file in source_files:
    frame = pd.read_csv(file)
    frame["Source_File"] = os.path.basename(file)
    frame["Source_Row_Number"] = range(2, len(frame) + 2)
    frames.append(frame)

combined = pd.concat(frames, ignore_index=True)

if len(combined) != 1000:
    raise ValueError(
        f"Expected 1000 rows, but found {len(combined)}"
    )

combined.to_csv(
    "Task_02/Working_Data/Combined_Preliminary_Transactions.csv",
    index=False
)

out = "Task_02/Preliminary_Summary"

daily = pd.read_csv(
    "Task_01/Report_Registers/Daily_Report_Register.csv"
)

weekly = pd.read_csv(
    "Task_01/Report_Registers/Weekly_Report_Register.csv"
)

duplicate_rows = combined[
    combined["Transaction_ID"].notna()
    & combined.duplicated("Transaction_ID", keep=False)
].sort_values("Transaction_ID")

overall = pd.DataFrame([{
    "Source_Files": len(source_files),
    "Records": len(combined),
    "Quantity_As_Reported": combined["Quantity"].sum(),
    "Reported_Sales_INR_Unverified":
        combined["Reported_Net_Sales_INR"].sum(),
    "Missing_Cells": int(combined.isna().sum().sum()),
    "Duplicate_Candidate_Rows": len(duplicate_rows)
}])

overall.to_csv(
    out + "/Overall_Preliminary_Summary.csv",
    index=False
)

for col, name in [
    ("Store_ID", "Store_Wise_Preliminary_Summary.csv"),
    ("Channel", "Channel_Wise_Preliminary_Summary.csv"),
    ("Product_ID", "Product_Wise_Preliminary_Summary.csv")
]:
    result = combined.groupby(col, dropna=False).agg(
        Records=("Transaction_ID", "size"),
        Quantity=("Quantity", "sum"),
        Reported_Sales_INR=("Reported_Net_Sales_INR", "sum")
    ).reset_index()

    result.to_csv(out + "/" + name, index=False)

for frame, name in [
    (daily, "Daily_Report_Coverage.csv"),
    (weekly, "Weekly_Report_Coverage.csv")
]:
    frame["Report_Status"].value_counts(
        dropna=False
    ).rename_axis("Report_Status").reset_index(
        name="Count"
    ).to_csv(out + "/" + name, index=False)

combined.isna().sum().rename_axis(
    "Column"
).reset_index(
    name="Missing_Count"
).query(
    "Missing_Count > 0"
).to_csv(
    out + "/Missing_Values_By_Column.csv",
    index=False
)

duplicate_rows.to_csv(
    out + "/Duplicate_Upload_Candidates.csv",
    index=False
)

date_check = pd.to_datetime(
    combined["Transaction_Date_Time"],
    errors="coerce"
)

with open(
    out + "/Preliminary_Findings.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write("TASK 2 - PRELIMINARY, UNVERIFIED SUMMARY\n")
    f.write(f"Source files combined: {len(source_files)}\n")
    f.write(f"Combined rows: {len(combined)}\n")
    f.write(f"Reported quantity: {combined['Quantity'].sum()}\n")
    f.write(
        "Reported sales INR (unverified): "
        f"{combined['Reported_Net_Sales_INR'].sum()}\n"
    )
    f.write(
        f"Missing cells: {int(combined.isna().sum().sum())}\n"
    )
    f.write(
        f"Unparseable timestamps: {int(date_check.isna().sum())}\n"
    )
    f.write(
        f"Duplicate candidate rows: {len(duplicate_rows)}\n"
    )
    f.write(
        "Uncertainties: missing fields, invalid timestamp, "
        "non-positive quantity, arithmetic mismatch, "
        "duplicate candidate and missing reports.\n"
    )
    f.write(
        "Duplicate candidates are flagged, not removed.\n"
    )
    f.write(
        "Original raw reports are not modified. No cleaning was done.\n"
    )

print("TASK 2 COMPLETE")
print("Source files:", len(source_files))
print("Combined records:", len(combined))
print("Duplicate candidate rows:", len(duplicate_rows))
print("Upload_Batch_ID preserved:", "Upload_Batch_ID" in combined.columns)
print("Original raw reports were not modified.")