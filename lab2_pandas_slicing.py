import pandas as pd

print("=" * 70)
print("TASK 1: MULTI-SOURCE DATA INGESTION & STRUCTURAL INSPECTION")
print("=" * 70)

# Load datasets
df_students = pd.read_csv("students.csv")
print("[SUCCESS] Loaded students.csv successfully.")
print(df_students.shape)

df_enrollments = pd.read_json("enrollments.json")
print("[SUCCESS] Loaded enrollments.json successfully.")
print(df_enrollments.shape)

# Merge datasets
df_merged = pd.merge(df_students, df_enrollments, on="student_id")

# Set student_id as index
df_merged.set_index("student_id", inplace=True)

print("\nMerged Data:")
print(df_merged.head())

print("\nData Types:")
print(df_merged.dtypes)
print("\n" + "=" * 70)
print("TASK 2: LABEL-BASED VS POSITIONAL SLICING")
print("=" * 70)

slice_label = df_merged.loc[
    "ST-102":"ST-105",
    ["full_name", "program", "gpa"]
]

print("\nUsing .loc:")
print(slice_label)

slice_position = df_merged.iloc[
    1:5,
    [0, 1, 2]
]

print("\nUsing .iloc:")
print(slice_position)

print("\nVerification:")
print(slice_label.equals(slice_position))
print("\n" + "=" * 70)
print("TASK 3: BOOLEAN FILTERING – HONOR ROLL")
print("=" * 70)

honor_roll = df_merged[
    (df_merged["gpa"] >= 3.70) &
    (df_merged["attendance_pct"] >= 90) &
    (df_merged["disciplinary_flag"] == False)
]

print("\nACADEMIC HONOR ROLL QUALIFIED CANDIDATES")
print(honor_roll)

print("\nNumber of qualified students:", len(honor_roll))
print("\n" + "=" * 70)
print("TASK 4: AGGREGATION & EXPORT")
print("=" * 70)

# Compute average metrics by program
program_summary = df_merged.groupby("program")[["gpa", "midterm_score", "attendance_pct"]].mean()

print("\nPROGRAM-LEVEL MEAN METRICS")
print(program_summary)

# Export the Honor Roll students
honor_roll.to_csv("honor_roll_filtered.csv", index=True)

print("\n[SUCCESS] Exported honor_roll_filtered.csv")