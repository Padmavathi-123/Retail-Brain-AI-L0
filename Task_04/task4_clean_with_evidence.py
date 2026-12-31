
import os
import pandas as pd

os.makedirs("Task_04/Cleaned_Data", exist_ok=True)
os.makedirs("Task_04/Decision_Logs", exist_ok=True)

source = "Task_03/Inspection_Copy/Transactions_For_Inspection.csv"
manifest_file = "Task_01/Supporting_Evidence/Upload_Manifest.csv"

d = pd.read_csv(source)
manifest = pd.read_csv(manifest_file)

original_count = len(d)
clean = d.copy()

manifest_columns = [
    "Transaction_ID",
    "Receipt_No",
    "Store_ID",
    "Source_File",
    "Source_Row_Number",
    "Upload_Batch_ID"
]

clean = clean.merge(
    manifest[manifest_columns + ["Upload_Status"]],
    on=manifest_columns,
    how="left",
    validate="many_to_one"
)

clean["Upload_Status"] = clean["Upload_Status"].fillna(
    "No manifest match"
)

clean["Confirmed_Reupload"] = (
    clean["Upload_Status"] == "Re-upload"
)

clean["Include_In_Analysis"] = ~clean["Confirmed_Reupload"]

clean["Row_Decision"] = clean["Confirmed_Reupload"].map({
    True: "Excluded from analysis - confirmed re-upload",
    False: "Retained in analysis"
})

clean["Calculated_Net_Sales_INR"] = (
    clean["Quantity"] * clean["Unit_Price_INR"]
    - clean["Discount_INR"]
)

clean["Parsed_Date"] = pd.to_datetime(
    clean["Transaction_Date_Time"],
    errors="coerce"
)

channel_map = pd.read_csv(
    "Task_01/Reference_Data/Channel_Master.csv"
).set_index("Channel_ID")["Channel"].to_dict()

clean["Channel_Standardised"] = clean["Channel_ID"].map(
    channel_map
)

clean["Channel_Standardisation_Evidence"] = clean[
    "Channel_Standardised"
].apply(
    lambda x: "Matched using Channel_Master.csv"
    if pd.notna(x) else "No master match"
)

clean["Sales_Check"] = (
    clean["Reported_Net_Sales_INR"]
    == clean["Calculated_Net_Sales_INR"]
).map({
    True: "Matches formula",
    False: "Mismatch - unresolved"
})

duplicate_mask = (
    clean["Transaction_ID"].notna()
    & clean.duplicated("Transaction_ID", keep=False)
)

clean["Duplicate_ID_Group"] = duplicate_mask


def reasons(r):
    problems = []

    if r["Confirmed_Reupload"]:
        problems.append("Confirmed re-upload - excluded from analysis")

    if pd.isna(r["Transaction_ID"]):
        problems.append("Missing Transaction_ID")

    if pd.isna(r["Product_ID"]):
        problems.append("Missing Product_ID")

    if pd.isna(r["Parsed_Date"]):
        problems.append("Invalid timestamp")

    if r["Quantity"] <= 0:
        problems.append("Non-positive quantity")

    if r["Sales_Check"] != "Matches formula":
        problems.append("Sales mismatch")

    if pd.isna(r["Channel_Standardised"]):
        problems.append("Channel ID not in master")

    if (
        r["Duplicate_ID_Group"]
        and r["Upload_Status"] == "No manifest match"
    ):
        problems.append("Repeated transaction ID - review")

    return "; ".join(problems)


clean["Unresolved_Reason"] = clean.apply(reasons, axis=1)

clean["Review_Status"] = clean["Unresolved_Reason"].apply(
    lambda x: "Unresolved - retain for review"
    if x else "Retained - checks passed"
)

clean.to_csv(
    "Task_04/Cleaned_Data/Cleaned_Working_Transactions.csv",
    index=False
)

clean[
    clean["Review_Status"] != "Retained - checks passed"
].to_csv(
    "Task_04/Cleaned_Data/Unresolved_Records.csv",
    index=False
)

clean[
    clean["Include_In_Analysis"]
].to_csv(
    "Task_04/Cleaned_Data/Transactions_For_Analysis.csv",
    index=False
)

accountability = clean[[
    "Source_File",
    "Source_Row_Number",
    "Transaction_ID",
    "Receipt_No",
    "Upload_Batch_ID",
    "Upload_Status",
    "Confirmed_Reupload",
    "Include_In_Analysis",
    "Row_Decision",
    "Review_Status",
    "Unresolved_Reason"
]].copy()

accountability.to_csv(
    "Task_04/Decision_Logs/Row_By_Row_Accountability.csv",
    index=False
)

account = pd.DataFrame([{
    "Original_Rows": original_count,
    "Rows_In_Cleaned_Copy": len(clean),
    "Rows_Included_In_Analysis": int(
        clean["Include_In_Analysis"].sum()
    ),
    "Rows_Excluded_As_Confirmed_Reupload": int(
        clean["Confirmed_Reupload"].sum()
    ),
    "Rows_Unresolved": int(
        (clean["Review_Status"] == "Unresolved - retain for review").sum()
    ),
    "Rows_Accounted_For": len(accountability)
}])

account.to_csv(
    "Task_04/Decision_Logs/Row_Accountability.csv",
    index=False
)

decisions = [
    [
        "Confirmed duplicate upload",
        "Original retained; re-upload excluded from analysis",
        "Upload_Manifest.csv identifies original and re-upload batches",
        "Confirmed"
    ],
    [
        "Missing Product_ID",
        "Row retained without inventing a product",
        "Original receipt or POS item-level export required",
        "Unresolved"
    ],
    [
        "Missing Transaction_ID",
        "Row retained without inventing an ID",
        "POS transaction key or receipt register required",
        "Unresolved"
    ],
    [
        "Invalid timestamp",
        "Row retained; no date guessed",
        "Original POS timestamp or signed report required",
        "Unresolved"
    ],
    [
        "Negative quantity",
        "Value retained unchanged",
        "Return note, refund record and POS receipt required",
        "Unresolved"
    ],
    [
        "Zero quantity",
        "Value retained unchanged",
        "Receipt status or cancellation evidence required",
        "Unresolved"
    ],
    [
        "Sales arithmetic mismatch",
        "Reported and calculated values both preserved",
        "Receipt and approved discount evidence required",
        "Unresolved"
    ],
    [
        "Channel label",
        "Separate standardised column created",
        "Channel_ID matched with Channel_Master.csv",
        "Derived field standardised"
    ],
    [
        "Similar genuine purchases",
        "All separate purchases retained",
        "Distinct transaction IDs and receipt references",
        "Preserved"
    ],
    [
        "College-event order",
        "Large order retained",
        "College_Event_Order_Confirmation.csv",
        "Preserved"
    ]
]

pd.DataFrame(
    decisions,
    columns=[
        "Issue",
        "Action",
        "Evidence_or_Reason",
        "Outcome"
    ]
).to_csv(
    "Task_04/Decision_Logs/Cleaning_Decision_Log.csv",
    index=False
)

with open(
    "Task_04/Decision_Logs/Task_04_Explanation.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write("TASK 4 - CLEANING USING EVIDENCE\n")
    f.write(f"Original rows: {original_count}\n")
    f.write(f"Cleaned working rows: {len(clean)}\n")
    f.write(
        "All original rows are preserved in the cleaned working copy.\n"
    )
    f.write(
        "The upload manifest confirms one original upload and one re-upload.\n"
    )
    f.write(
        "Only the confirmed re-upload is excluded from the analysis copy.\n"
    )
    f.write(
        "Uncertain records remain visible and are not automatically deleted.\n"
    )
    f.write(
        "Reported sales values are preserved; calculated values are separate.\n"
    )
    f.write(
        "Channel labels are standardised in a separate derived column.\n"
    )
    f.write(
        "Row_By_Row_Accountability.csv accounts for every original row.\n"
    )

print("TASK 4 COMPLETE")
print(account.to_string(index=False))
print("Original raw reports were not modified.")
