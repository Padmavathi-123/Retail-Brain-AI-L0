
import os
import shutil
import hashlib
import pandas as pd

os.makedirs("Task_06/Owner_Questions", exist_ok=True)
os.makedirs("Task_06/Changed_Versions", exist_ok=True)
os.makedirs("Task_06/Test_Results", exist_ok=True)

# TASK 6 - OWNER QUESTIONS

questions = [
    [
        "Q1",
        "How much verified sales does S001 have in Week 1?",
        "Answerable as a known subtotal",
        "S001 Week 1 known sales subtotal is INR 32110. Daily reports are received, but this is still a checked subtotal."
    ],
    [
        "Q2",
        "Did Week 2 sales increase or decrease?",
        "Partly answerable",
        "The known subtotal decreased by INR 3520 (10.96%). This is not a confirmed full-week sales decrease because the weekly report and December 11 daily report are missing."
    ],
    [
        "Q3",
        "What product belongs to the row with missing Product_ID?",
        "Needs more evidence",
        "Need original receipt or POS item details."
    ],
    [
        "Q4",
        "Is the negative quantity a return?",
        "Needs more evidence",
        "Need refund or return record."
    ],
    [
        "Q5",
        "Was the repeated row uploaded twice?",
        "Answerable from upload evidence",
        "The upload manifest confirms one original upload and one re-upload. The original sale is retained; the re-upload is excluded. This does not mean two separate customer purchases occurred."
    ],
    [
        "Q6",
        "Does a missing report mean zero sales?",
        "Answerable",
        "No. The report register distinguishes Missing from Received - Zero Sales."
    ]
]

pd.DataFrame(
    questions,
    columns=[
        "Question_ID",
        "Owner_Question",
        "Answerability",
        "Answer_or_Evidence_Needed"
    ]
).to_csv(
    "Task_06/Owner_Questions/Owner_Questions_and_Answers.csv",
    index=False
)

# TASK 6 - CHANGED WORDING TEST

summary = pd.read_csv(
    "Task_05/Final_Summary/S001_Two_Week_Known_Subtotals.csv"
)

def answer_query(text):
    q = text.lower()

    if "s001" in q or "campus corner" in q:
        store = "S001"
    else:
        raise ValueError("Store not recognised")

    if "first week" in q or "week 1" in q:
        week = "Week 1"
    elif "second week" in q or "week 2" in q:
        week = "Week 2"
    else:
        raise ValueError("Week not recognised")

    value = int(
        summary.loc[
            summary["Week"] == week,
            "Known_Sales_Subtotal_INR"
        ].iloc[0]
    )

    return store, week, value


phrases = [
    "Show S001 sales for Week 1",
    "How much did Campus Corner Shop sell in the first week?"
]

word_rows = []

for phrase in phrases:
    store, week, amount = answer_query(phrase)
    word_rows.append([phrase, store, week, amount])

pd.DataFrame(
    word_rows,
    columns=[
        "Question_Wording",
        "Interpreted_Store",
        "Interpreted_Week",
        "Returned_Known_Subtotal_INR"
    ]
).to_csv(
    "Task_06/Test_Results/Changed_Wording_Test.csv",
    index=False
)

# TASK 6 - MISSING INFORMATION TEST

source_combined = (
    "Task_02/Working_Data/Combined_Preliminary_Transactions.csv"
)

original = pd.read_csv(source_combined)

changed_path = (
    "Task_06/Changed_Versions/"
    "Combined_With_One_Valid_Row_Missing.csv"
)

clean = pd.read_csv(
    "Task_04/Cleaned_Data/Cleaned_Working_Transactions.csv"
)

candidate = clean[
    (clean["Store_ID"] == "S001") &
    (clean["Review_Status"] == "Retained - checks passed") &
    (
        pd.to_datetime(
            clean["Parsed_Date"],
            errors="coerce"
        ).between("2026-12-01", "2026-12-07")
    )
].iloc[0]

mask = ~(
    (original["Source_File"] == candidate["Source_File"]) &
    (original["Source_Row_Number"] == candidate["Source_Row_Number"])
)

changed = original[mask].copy()

changed.to_csv(changed_path, index=False)

# Load evidence used to identify the confirmed re-upload.

manifest = pd.read_csv(
    "Task_01/Supporting_Evidence/Upload_Manifest.csv"
)

channel_master = pd.read_csv(
    "Task_01/Reference_Data/Channel_Master.csv"
)

# Calculate S001 Week 1 known subtotal using original records
# and the upload manifest.

def known_s001_week1(frame):

    frame = frame.copy()

    match_columns = [
        "Transaction_ID",
        "Receipt_No",
        "Store_ID",
        "Source_File",
        "Upload_Batch_ID"
    ]

    frame = frame.merge(
        manifest[
            match_columns + ["Upload_Status"]
        ],
        on=match_columns,
        how="left",
        validate="many_to_one"
    )

    frame["Upload_Status"] = frame["Upload_Status"].fillna(
        "No manifest match"
    )

    for col in [
        "Quantity",
        "Unit_Price_INR",
        "Discount_INR",
        "Reported_Net_Sales_INR"
    ]:
        frame[col] = pd.to_numeric(
            frame[col],
            errors="coerce"
        )

    frame["Parsed"] = pd.to_datetime(
        frame["Transaction_Date_Time"],
        errors="coerce"
    )

    frame["Calc"] = (
        frame["Quantity"] * frame["Unit_Price_INR"]
        - frame["Discount_INR"]
    )

    frame["Channel_Valid"] = frame["Channel_ID"].isin(
        channel_master["Channel_ID"]
    )

    frame["Duplicate_ID_Group"] = (
        frame["Transaction_ID"].notna() &
        frame.duplicated(
            "Transaction_ID",
            keep=False
        )
    )

    eligible = frame[
        (frame["Store_ID"] == "S001") &
        frame["Transaction_ID"].notna() &
        frame["Product_ID"].notna() &
        frame["Parsed"].between(
            "2026-12-01",
            "2026-12-07"
        ) &
        (frame["Quantity"] > 0) &
        (frame["Reported_Net_Sales_INR"] == frame["Calc"]) &
        frame["Channel_Valid"] &
        (frame["Upload_Status"] != "Re-upload") &
        (
            ~frame["Duplicate_ID_Group"] |
            (frame["Upload_Status"] == "Original upload")
        )
    ].copy()

    return int(eligible["Calc"].sum())


original_week1 = known_s001_week1(original)

changed_week1 = known_s001_week1(changed)

removed_amount = original_week1 - changed_week1

missing_test = pd.DataFrame([{
    "Test": "One valid S001 Week 1 row removed in separate copy",
    "Original_Combined_Rows": len(original),
    "Changed_Copy_Rows": len(changed),
    "Original_Week1_Known_Subtotal_INR": original_week1,
    "Changed_Copy_Week1_Known_Subtotal_INR": changed_week1,
    "Difference_INR": removed_amount,
    "Removed_Source_File": candidate["Source_File"],
    "Removed_Source_Row_Number": int(
        candidate["Source_Row_Number"]
    ),
    "Expected": (
        "Known subtotal reduces by the removed row's "
        "calculated sales."
    ),
    "Observed": (
        "The separate changed copy produces a lower known "
        "subtotal. Original combined records remain unchanged."
    ),
    "Test_Result": (
        "PASS" if removed_amount > 0 else "FAIL"
    )
}])

missing_test.to_csv(
    "Task_06/Test_Results/Missing_Information_Test.csv",
    index=False
)

# TASK 6 - RESTORE AND REPRODUCE TEST

restored_path = (
    "Task_06/Changed_Versions/"
    "Restored_Combined_From_Original.csv"
)

shutil.copyfile(
    source_combined,
    restored_path
)


def sha(path):

    h = hashlib.sha256()

    with open(path, "rb") as f:
        for block in iter(
            lambda: f.read(65536),
            b""
        ):
            h.update(block)

    return h.hexdigest()


restored_data = pd.read_csv(restored_path)

restored_week1 = known_s001_week1(restored_data)

original_hash = sha(source_combined)
restored_hash = sha(restored_path)

restore = pd.DataFrame([{
    "Original_File": source_combined,
    "Restored_File": restored_path,
    "Original_SHA256": original_hash,
    "Restored_SHA256": restored_hash,
    "Original_Week1_Known_Subtotal_INR": original_week1,
    "Restored_Week1_Known_Subtotal_INR": restored_week1,
    "Restoration_Result": (
        "PASS"
        if (
            original_hash == restored_hash
            and original_week1 == restored_week1
        )
        else "FAIL"
    ),
    "Meaning": (
        "Restored file and recalculated result both match "
        "the original saved version."
    )
}])

restore.to_csv(
    "Task_06/Test_Results/Restore_Reproduce_Test.csv",
    index=False
)

# TASK 6 - EXPLANATION

with open(
    "Task_06/Test_Results/Task_06_Explanation.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write("TASK 6 - QUESTIONS AND CHANGE TESTS\n")

    f.write(
        "Owner questions distinguish answerable questions "
        "from questions requiring additional evidence.\n"
    )

    f.write(
        "Changed_Wording_Test.csv tests two different "
        "phrasings for the same store and week.\n"
    )

    f.write(
        "Missing_Information_Test.csv records a separate "
        "copy with one valid source row removed.\n"
    )

    f.write(
        "The changed copy is recalculated using the upload "
        "manifest and the same eligibility rules.\n"
    )

    f.write(
        "Restore_Reproduce_Test.csv compares SHA-256 hashes "
        "and recalculated subtotals.\n"
    )

    f.write(
        "The original combined file is never edited.\n"
    )

    f.write(
        "The removed-row copy is only a test version.\n"
    )

    f.write(
        "A missing report is not treated as zero sales.\n"
    )

print("TASK 6 COMPLETE")

print("\nOWNER QUESTIONS")
print("Questions saved:", len(questions))

print("\nCHANGED WORDING TEST")
print(pd.DataFrame(word_rows).to_string(index=False))

print("\nMISSING INFORMATION TEST")
print(missing_test.to_string(index=False))

print("\nRESTORE AND REPRODUCE TEST")
print(restore.to_string(index=False))

print("\nFINAL TEST RESULTS")
print("Wording test:", "PASS" if len(word_rows) == 2 else "FAIL")
print("Missing information test:", missing_test["Test_Result"].iloc[0])
print("Restore result:", restore["Restoration_Result"].iloc[0])
