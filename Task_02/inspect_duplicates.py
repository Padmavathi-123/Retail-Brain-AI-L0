
import pandas as pd

file = "Task_02/Working_Data/Combined_Preliminary_Transactions.csv"

data = pd.read_csv(file)

duplicates = data[
    data.duplicated("Transaction_ID", keep=False)
].sort_values("Transaction_ID")

print("DUPLICATE TRANSACTION DETAILS")
print("Total duplicate candidate rows:", len(duplicates))

if len(duplicates) > 0:
    print(duplicates.to_string(index=False))
else:
    print("No duplicate transaction IDs found.")
