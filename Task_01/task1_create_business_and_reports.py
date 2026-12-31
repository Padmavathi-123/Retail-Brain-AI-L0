
import os
import random
import pandas as pd
from datetime import datetime, timedelta

random.seed(2601)

os.makedirs("Task_01/Raw_Reports/Store_1", exist_ok=True)
os.makedirs("Task_01/Raw_Reports/Store_2", exist_ok=True)
os.makedirs("Task_01/Reference_Data", exist_ok=True)
os.makedirs("Task_01/Report_Registers", exist_ok=True)
os.makedirs("Task_01/Supporting_Evidence", exist_ok=True)

stores = pd.DataFrame([
    ["S001", "Campus Corner Shop"],
    ["S002", "Green Homes Bakery"]
], columns=["Store_ID", "Store_Name"])

products = pd.DataFrame([
    ["P001", "Whole Wheat Bread", 50],
    ["P002", "White Bread", 40]
], columns=["Product_ID", "Product_Name", "Unit_Price_INR"])

channels = pd.DataFrame([
    ["C001", "Counter"],
    ["C002", "Online"]
], columns=["Channel_ID", "Channel"])

stores.to_csv("Task_01/Reference_Data/Store_Master.csv", index=False)
products.to_csv("Task_01/Reference_Data/Product_Master.csv", index=False)
channels.to_csv("Task_01/Reference_Data/Channel_Master.csv", index=False)

start = datetime(2026, 12, 1)
days = [start + timedelta(days=i) for i in range(14)]


def make_rows(store_id, channel_id, n, prefix):
    rows = []

    valid_days = days[:]

    if store_id == "S001":
        valid_days = [x for x in valid_days if x.day != 11]

    if store_id == "S002":
        valid_days = [x for x in valid_days if x.day != 7]

    for i in range(n):
        p = random.choice(products.to_dict("records"))
        day = random.choice(valid_days)

        stamp = day + timedelta(
            hours=random.randint(8, 20),
            minutes=random.randint(0, 59)
        )

        qty = random.randint(1, 5)
        discount = random.choice([0, 0, 0, 10, 20])
        price = int(p["Unit_Price_INR"])

        rows.append({
            "Report_ID": f"{store_id}_{day.strftime('%Y%m%d')}",
            "Upload_Batch_ID": f"{prefix}_BATCH_01",
            "Transaction_ID": f"{prefix}_{i+1:04d}",
            "Transaction_Date_Time": stamp.strftime("%Y-%m-%d %H:%M:%S"),
            "Store_ID": store_id,
            "Product_ID": p["Product_ID"],
            "Product_Name": p["Product_Name"],
            "Channel_ID": channel_id,
            "Channel": "Counter" if channel_id == "C001" else "Online",
            "Quantity": qty,
            "Unit_Price_INR": price,
            "Discount_INR": discount,
            "Reported_Net_Sales_INR": qty * price - discount,
            "Payment_Method": random.choice(["Cash", "UPI", "Card"]),
            "Receipt_No": f"RC_{prefix}_{i+1:04d}",
            "Notes": "Synthetic practice transaction"
        })

    # Two genuine similar purchases with separate receipts.
    rows[0]["Transaction_ID"] = f"{prefix}_SIMILAR_A"
    rows[0]["Transaction_Date_Time"] = "2026-12-03 11:30:00"
    rows[0]["Product_ID"] = "P001"
    rows[0]["Product_Name"] = "Whole Wheat Bread"
    rows[0]["Quantity"] = 2
    rows[0]["Unit_Price_INR"] = 50
    rows[0]["Discount_INR"] = 0
    rows[0]["Reported_Net_Sales_INR"] = 100
    rows[0]["Receipt_No"] = f"RC_{prefix}_SIM_A"
    rows[0]["Notes"] = "Genuine similar purchase A; separate receipt"

    rows[1]["Transaction_ID"] = f"{prefix}_SIMILAR_B"
    rows[1]["Transaction_Date_Time"] = "2026-12-03 11:35:00"
    rows[1]["Product_ID"] = "P001"
    rows[1]["Product_Name"] = "Whole Wheat Bread"
    rows[1]["Quantity"] = 2
    rows[1]["Unit_Price_INR"] = 50
    rows[1]["Discount_INR"] = 0
    rows[1]["Reported_Net_Sales_INR"] = 100
    rows[1]["Receipt_No"] = f"RC_{prefix}_SIM_B"
    rows[1]["Notes"] = "Genuine similar purchase B; separate receipt"

    # Large genuine college-event order.
    if store_id == "S001" and channel_id == "C001":
        rows[2]["Transaction_ID"] = "TX_BULK_001"
        rows[2]["Transaction_Date_Time"] = "2026-12-09 09:45:00"
        rows[2]["Product_ID"] = "P001"
        rows[2]["Product_Name"] = "Whole Wheat Bread"
        rows[2]["Quantity"] = 120
        rows[2]["Unit_Price_INR"] = 50
        rows[2]["Discount_INR"] = 300
        rows[2]["Reported_Net_Sales_INR"] = 5700
        rows[2]["Receipt_No"] = "RC_BULK_001"
        rows[2]["Notes"] = "Large college-event order; see supporting order confirmation"

    # Exactly ONE sale is uploaded twice.
    # The original is row 5 and the re-upload is row 4 in this CSV.
    # Both have the same transaction ID and receipt number.
    # Only the upload batch ID is different.
    if store_id == "S001" and channel_id == "C001":
        rows[3] = rows[4].copy()
        rows[3]["Upload_Batch_ID"] = "S1_COUNTER_REUPLOAD_01"
        rows[3]["Notes"] = "Duplicate upload copy; see upload manifest"

    # Other data-quality cases for investigation.
    rows[10]["Product_ID"] = None
    rows[10]["Product_Name"] = None
    rows[10]["Notes"] = "Missing product reference; needs receipt evidence"

    rows[20]["Quantity"] = -2
    rows[20]["Notes"] = "Negative quantity; return/correction status unknown"

    rows[30]["Quantity"] = 0
    rows[30]["Notes"] = "Zero quantity; receipt status unknown"

    rows[40]["Transaction_Date_Time"] = "2026-13-35 25:70:00"
    rows[40]["Notes"] = "Invalid timestamp; source date evidence required"

    rows[50]["Channel"] = "counter sale" if channel_id == "C001" else "ON-LINE"
    rows[50]["Notes"] = "Non-standard channel text; Channel_ID retained"

    rows[60]["Reported_Net_Sales_INR"] += 25
    rows[60]["Notes"] = "Reported amount differs from quantity-price-discount calculation"

    rows[70]["Transaction_ID"] = None
    rows[70]["Notes"] = "Missing transaction identifier; receipt reference remains"

    return pd.DataFrame(rows)


reports = [
    ("S001", "C001", "Store_1/Store_1_Counter_Report.csv", "S1_COUNTER"),
    ("S001", "C002", "Store_1/Store_1_Online_Report.csv", "S1_ONLINE"),
    ("S002", "C001", "Store_2/Store_2_Counter_Report.csv", "S2_COUNTER"),
    ("S002", "C002", "Store_2/Store_2_Online_Report.csv", "S2_ONLINE")
]

for store, channel, rel, prefix in reports:
    df = make_rows(store, channel, 250, prefix)
    df.to_csv("Task_01/Raw_Reports/" + rel, index=False)


# Create a manifest for the single duplicate upload.
counter_path = "Task_01/Raw_Reports/Store_1/Store_1_Counter_Report.csv"
counter_data = pd.read_csv(counter_path)

duplicate_ids = counter_data[
    counter_data["Transaction_ID"].duplicated(keep=False)
]["Transaction_ID"].dropna().unique()

manifest_rows = []

for transaction_id in duplicate_ids:
    matching = counter_data[
        counter_data["Transaction_ID"] == transaction_id
    ]

    for row_index, row in matching.iterrows():
        manifest_rows.append({
            "Transaction_ID": transaction_id,
            "Receipt_No": row["Receipt_No"],
            "Store_ID": row["Store_ID"],
            "Source_File": "Store_1_Counter_Report.csv",
            "Source_Row_Number": row_index + 2,
            "Upload_Batch_ID": row["Upload_Batch_ID"],
            "Upload_Status": (
                "Original upload"
                if row["Upload_Batch_ID"] == "S1_COUNTER_BATCH_01"
                else "Re-upload"
            ),
            "Evidence_Note": "Synthetic upload manifest for duplicate-upload scenario"
        })

pd.DataFrame(manifest_rows).to_csv(
    "Task_01/Supporting_Evidence/Upload_Manifest.csv",
    index=False
)


# Create supporting evidence for the college-event order.
bulk = counter_data[
    counter_data["Transaction_ID"] == "TX_BULK_001"
].iloc[0]

event_evidence = pd.DataFrame([{
    "Order_ID": "COLLEGE_EVENT_ORDER_001",
    "Transaction_ID": bulk["Transaction_ID"],
    "Receipt_No": bulk["Receipt_No"],
    "Store_ID": bulk["Store_ID"],
    "Order_Date": "2026-12-09",
    "Product_ID": bulk["Product_ID"],
    "Product_Name": bulk["Product_Name"],
    "Quantity": bulk["Quantity"],
    "Unit_Price_INR": bulk["Unit_Price_INR"],
    "Discount_INR": bulk["Discount_INR"],
    "Expected_Net_Sales_INR": bulk["Reported_Net_Sales_INR"],
    "Order_Purpose": "College event bread order",
    "Evidence_Status": "Synthetic supporting order confirmation",
    "Evidence_Note": "Practice evidence created for this project; not a real business document"
}])

event_evidence.to_csv(
    "Task_01/Supporting_Evidence/College_Event_Order_Confirmation.csv",
    index=False
)


# Daily report register.
daily = []

for store in ["S001", "S002"]:
    for day in days:
        if store == "S001" and day.day == 11:
            status = "Missing"
        elif store == "S002" and day.day == 7:
            status = "Received - Zero Sales"
        else:
            status = "Received"

        daily.append([
            store,
            day.strftime("%Y-%m-%d"),
            status,
            "10:00 AM next day"
        ])

pd.DataFrame(daily, columns=[
    "Store_ID",
    "Report_Date",
    "Report_Status",
    "Expected_Check_Time"
]).to_csv(
    "Task_01/Report_Registers/Daily_Report_Register.csv",
    index=False
)


# Weekly report register.
weekly = [
    ["S001", "Week 1", "2026-12-01", "2026-12-07", "Received", "Monday 2:00 PM"],
    ["S001", "Week 2", "2026-12-08", "2026-12-14", "Missing", "Monday 2:00 PM"],
    ["S002", "Week 1", "2026-12-01", "2026-12-07", "Received", "Monday 2:00 PM"],
    ["S002", "Week 2", "2026-12-08", "2026-12-14", "Received", "Monday 2:00 PM"]
]

pd.DataFrame(weekly, columns=[
    "Store_ID",
    "Week",
    "Start_Date",
    "End_Date",
    "Report_Status",
    "Expected_Check_Time"
]).to_csv(
    "Task_01/Report_Registers/Weekly_Report_Register.csv",
    index=False
)


# Task 1 notes.
with open("Task_01/Task_01_Notes.txt", "w", encoding="utf-8") as f:
    f.write("TASK 1 - SYNTHETIC PRACTICE DATA\n")
    f.write("Four raw reports x 250 rows = 1,000 source rows.\n")
    f.write("Two stores, two bread products and two purchase channels.\n")
    f.write("Two genuine similar purchases have separate transaction IDs and receipts.\n")
    f.write("Exactly one sale has an original upload and a re-upload copy.\n")
    f.write("See Supporting_Evidence/Upload_Manifest.csv.\n")
    f.write("A large college-event order is recorded as TX_BULK_001.\n")
    f.write("See Supporting_Evidence/College_Event_Order_Confirmation.csv.\n")
    f.write("Daily register includes one missing report and one zero-sales report.\n")
    f.write("Weekly register includes a missing weekly report.\n")
    f.write("All records and supporting evidence are synthetic practice data.\n")


# Final checks.
all_files = [
    "Task_01/Raw_Reports/Store_1/Store_1_Counter_Report.csv",
    "Task_01/Raw_Reports/Store_1/Store_1_Online_Report.csv",
    "Task_01/Raw_Reports/Store_2/Store_2_Counter_Report.csv",
    "Task_01/Raw_Reports/Store_2/Store_2_Online_Report.csv"
]

total_rows = 0

for file in all_files:
    data = pd.read_csv(file)
    total_rows += len(data)

print("TASK 1 COMPLETE")
print("Raw reports:", len(all_files))
print("Total source rows:", total_rows)
print("Duplicate upload candidates:", len(duplicate_ids))
print("Upload manifest rows:", len(manifest_rows))
print("College event order:", bulk["Transaction_ID"])
print("College event quantity:", bulk["Quantity"])
print("Supporting evidence files created.")
print("All data is synthetic practice data.")
