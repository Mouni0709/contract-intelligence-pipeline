import pandas as pd

df = pd.read_csv("data/cuad_full/CUAD_v1/master_clauses.csv")

candidates = [
    "Document Name",
    "Parties",
    "Agreement Date",
    "Effective Date",
    "Expiration Date",
    "Governing Law",
    "Anti-Assignment",
    "Cap On Liability",
    "Termination For Convenience",
]

for name in candidates:
    col = f"{name}-Answer"
    print("=" * 60)
    if col not in df.columns:
        print("MISSING COLUMN:", col)
        continue
    print(col)
    print("Missing values:", df[col].isna().sum(), "of", len(df))
    print("Sample values:")
    for v in df[col].dropna().head(5):
        print("   ", str(v)[:100])