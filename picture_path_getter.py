import pandas as pd
import os

root = "E:\\Website Materials\\GOWNS"
folders_to_check = ["Classics", "Luxe", "Premium", "Signature"]
list_of_gowns = "./gowns.csv"

# Load CSV with headers
gowns_picture = pd.read_csv(list_of_gowns)

# Ensure correct dtypes for picture columns
for col in ["S", "F", "P", "T"]:
    gowns_picture[col] = gowns_picture[col].astype("string")

for idx, row in gowns_picture.iterrows():
    gown_name = str(row["Gown"]).strip()
    if gown_name.lower() == "nan" or gown_name == "":
        continue  # skip empty rows

    for folder in folders_to_check:
        picture_path = os.path.join(root, folder, gown_name)
        if os.path.exists(picture_path):
            paths = {
                "S": os.path.join(picture_path, "S"),
                "F": os.path.join(picture_path, "F"),
                "P": os.path.join(picture_path, "P"),
                "T": os.path.join(picture_path, "T"),
            }
            for key, path in paths.items():
                if os.path.exists(path):
                    # collect only image files
                    files = [
                        os.path.join(path, f)
                        for f in os.listdir(path)
                        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
                    ]

                    # sort so "cover" files come first (case-insensitive)
                    files.sort(key=lambda x: (0 if "cover" in x.lower() else 1, x.lower()))

                    gowns_picture.at[idx, key] = ",".join(files)

# Save updated CSV
gowns_picture.to_csv("./gowns_with_pictures.csv", index=False)
