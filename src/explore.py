import pandas as pd

path = "data/cuad_full/CUAD_v1/master_clauses.csv"
df = pd.read_csv(path)

print("Shape:", df.shape)
print()
print("Columns:")
for i, col in enumerate(df.columns):
    print(i, col)

print()
print("First contract:")
print(df.iloc[0])