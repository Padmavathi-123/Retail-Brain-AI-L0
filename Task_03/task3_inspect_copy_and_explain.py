
import os
import pandas as pd

os.makedirs("Task_03/Inspection_Copy", exist_ok=True)
os.makedirs("Task_03/Findings", exist_ok=True)

source = "Task_02/Working_Data/Combined_Preliminary_Transactions.csv"
copy_path = "Task_03/Inspection_Copy/Transactions_For_Inspection.csv"

manifest_path = "Task_01/Supporting_Evidence/Upload_Manifest.csv"

d = pd.read_csv(source)
d.to_csv(copy_path, index=False)
d = pd.read_csv(copy_path)

manifest = pd.read_csv(manifest_path)

manifest_lookup = {}

for _, row in manifest.iterrows():
    key = (
        str(row["Transaction_ID"]),
        str(row["Receipt_No"]),
        str(row["Source_File"]),
        int(row["Source_Row_Number"]),
        str(row["Upload_Batch_ID"])
    )
    manifest_lookup[key] = row["Upload_Status"]

def get_manifest_status(row):
    key = (
        str(row["Transaction_ID"]),
        str(row["Receipt_No"]),
        str(row["Source_File"]),
        int(row["Source_Row_Number"]),
        str(row["Upload_Batch_ID"])
    )
    return manifest_lookup.get(key, "No manifest match")

d["Manifest_Status"] = d.apply(get_manifest_status, axis=1)

expected = (
    d["Quantity"] * d["Unit_Price_INR"]
    - d["Discount_INR"]
)

reported = d["Reported_Net_Sales_INR"]

parsed = pd.to_datetime(
    d["Transaction_Date_Time"],
    errors="coerce"
)

duplicate_mask = (
    d["Transaction_ID"].notna()
    & d.duplicated("Transaction_ID", keep=False)
)

confirmed_duplicate_ids = set()

for transaction_id, group in d[duplicate_mask].groupby("Transaction_ID"):
    statuses = set(group["Manifest_Status"])

    if {"Original upload", "Re-upload"}.issubset(statuses):
        confirmed_duplicate_ids.add(transaction_id)

confirmed_duplicate_mask = (
    duplicate_mask
    & d["Transaction_ID"].isin(confirmed_duplicate_ids)
)

issues = []

def add_issue(mask, issue, effect, evidence, classification):
    for idx in d.index[mask.fillna(False)]:
        r = d.loc[idx]

        issues.append([
            r["Source_File"],
            r["Source_Row_Number"],
            r.get("Transaction_ID"),
            r.get("Receipt_No"),
            r.get("Upload_Batch_ID"),
            r.get("Manifest_Status"),
            issue,
            effect,
            evidence,
            classification
        ])

add_issue(
    d["Product_ID"].isna(),
    "Missing Product_ID",
    "Product totals may be incomplete or misclassified.",
    "Original receipt or POS item-level export.",
    "Uncertain - investigate"
)

add_issue(
    d["Transaction_ID"].isna(),
    "Missing Transaction_ID",
    "Automated matching and duplicate checks may fail.",
    "POS transaction key or receipt register.",
    "Uncertain - investigate"
)

add_issue(
    parsed.isna(),
    "Invalid/unparseable timestamp",
    "Transaction may be assigned to the wrong week.",
    "Original POS timestamp or signed daily report.",
    "Confirmed invalid field; intended date unknown"
)

add_issue(
    d["Quantity"] < 0,
    "Negative quantity",
    "May represent a return or an incorrect quantity.",
    "Return note, refund record and POS receipt.",
    "Uncertain - investigate"
)

add_issue(
    d["Quantity"] == 0,
    "Zero quantity",
    "May represent cancellation, test or another event.",
    "Receipt status and POS event history.",
    "Uncertain - investigate"
)

arithmetic_mask = (
    expected.notna()
    & reported.notna()
    & (reported != expected)
)

add_issue(
    arithmetic_mask,
    "Sales arithmetic mismatch",
    "Reported sales differ from quantity-price-discount calculation.",
    "Receipt, approved discount and POS source-of-truth.",
    "Confirmed arithmetic inconsistency; correct field unknown"
)

add_issue(
    ~d["Channel"].isin(["Counter", "Online"]),
    "Non-standard channel text",
    "Channel grouping may split the same sales channel.",
    "Channel_ID and approved channel master.",
    "Uncertain - investigate"
)

add_issue(
    duplicate_mask & ~confirmed_duplicate_mask,
    "Duplicate transaction ID candidate",
    "May cause sales to be counted more than once.",
    "Original receipt, upload manifest and POS audit trail.",
    "Uncertain - investigate"
)

add_issue(
    confirmed_duplicate_mask,
    "Confirmed duplicate upload",
    "Re-upload copy can double-count the same sale.",
    "Upload manifest confirms original and re-upload batches.",
    "Confirmed duplicate upload - manifest evidence"
)

issue_df = pd.DataFrame(issues, columns=[
    "Source_File",
    "Source_Row_Number",
    "Transaction_ID",
    "Receipt_No",
    "Upload_Batch_ID",
    "Manifest_Status",
    "Issue",
    "Possible_Effect",
    "Evidence_Needed",
    "Classification"
])

issue_df.to_csv(
    "Task_03/Findings/Record_Level_Issue_Register.csv",
    index=False
)

positive = d[
    d["Notes"].astype(str).str.contains(
        "Genuine similar purchase|Large genuine",
        case=False,
        regex=True
    )
    | d["Transaction_ID"].eq("TX_BULK_001")
].copy()

positive.to_csv(
    "Task_03/Findings/Genuine_Sales_Examples.csv",
    index=False
)

checks = pd.DataFrame([
    ["Rows inspected", len(d), "All combined rows"],
    ["Missing Product_ID", int(d["Product_ID"].isna().sum()), "Product classification incomplete"],
    ["Missing Transaction_ID", int(d["Transaction_ID"].isna().sum()), "Transaction traceability affected"],
    ["Invalid timestamps", int(parsed.isna().sum()), "Week assignment uncertain"],
    ["Negative quantity", int((d["Quantity"] < 0).sum()), "Could be return or error"],
    ["Zero quantity", int((d["Quantity"] == 0).sum()), "Needs receipt status"],
    ["Arithmetic mismatches", int(arithmetic_mask.sum()), "Correct amount not yet known"],
    ["Duplicate candidate rows", int(duplicate_mask.sum()), "Rows sharing a transaction ID"],
    ["Confirmed duplicate upload rows", int(confirmed_duplicate_mask.sum()), "Manifest confirms original and re-upload"],
    ["Missing transaction IDs", int(d["Transaction_ID"].isna().sum()), "Not counted as duplicate IDs"]
], columns=["Check", "Count", "Potential_Impact"])

checks.to_csv(
    "Task_03/Findings/Data_Quality_Checks.csv",
    index=False
)

with open(
    "Task_03/Findings/Task_03_Explanation.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write("TASK 3 - INSPECT A COPY AND EXPLAIN PROBLEMS\n")
    f.write(f"Rows inspected: {len(d)}\n")
    f.write(
        f"Confirmed duplicate upload rows: "
        f"{int(confirmed_duplicate_mask.sum())}\n"
    )
    f.write(
        "The upload manifest identifies one original upload "
        "and one re-upload of the same transaction.\n"
    )
    f.write(
        "Both duplicate rows are retained at Task 3. "
        "No cleaning or deletion was performed.\n"
    )
    f.write(
        "Missing transaction IDs are uncertain records, "
        "not confirmed duplicate sales.\n"
    )
    f.write(
        "Similar genuine purchases have separate transaction "
        "identifiers and receipt references.\n"
    )
    f.write(
        "The college event order is retained as a genuine "
        "large order requiring supporting evidence.\n"
    )
    f.write(
        "An arithmetic mismatch proves an inconsistency, "
        "not which input is incorrect.\n"
    )
    f.write(
        "Invalid timestamps are confirmed invalid fields, "
        "but their intended dates are unknown.\n"
    )
    f.write(
        "All findings are based on an inspection copy. "
        "Original raw reports remain unchanged.\n"
    )

print("TASK 3 COMPLETE")
print("Rows inspected:", len(d))
print("Issue records:", len(issue_df))
print("Duplicate candidate rows:", int(duplicate_mask.sum()))
print("Confirmed duplicate upload rows:", int(confirmed_duplicate_mask.sum()))
print("Missing transaction IDs:", int(d["Transaction_ID"].isna().sum()))
print("Genuine sales examples:", len(positive))
print("Original raw reports were not modified.")
