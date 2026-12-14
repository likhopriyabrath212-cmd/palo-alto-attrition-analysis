import pandas as pd

df = pd.read_csv("Palo_Alto_Networks.csv")


print("Total Rows aur Columns:", df.shape)
print("\n All Columns name :\n", list(df.columns))
print("\nAttrition Count (0 = Stayed, 1 = Left):\n", df["Attrition"].value_counts())
print("\nDepartment wise Attrition Rate (%):")
print(df.groupby("Department")["Attrition"].mean() * 100)