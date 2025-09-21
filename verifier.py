import os

root = "E:\\Website Materials\\GOWNS"
folders_to_check = ["Classics", "Luxe", "Premium", "Signature"]
list_of_gowns = "./gowns.txt"

# Read the list of gowns from the file
with open(list_of_gowns, "r") as f:
    gowns_list = set(line.strip() for line in f if line.strip())

existing_gowns = set()
i = 0

# Traverse directories to gather existing gown names
for folder in folders_to_check:
    folder_path = os.path.join(root, folder)
    if not os.path.isdir(folder_path):
        print(f"Directory not found: {folder_path}")
        continue
    for entry in os.listdir(folder_path):
        entry_path = os.path.join(folder_path, entry)
        i += 1
        if os.path.isdir(entry_path):
            existing_gowns.add(entry)

# Gowns on disk but missing in the list
missing_in_list = existing_gowns - gowns_list
# Gowns listed in file but missing on disk
missing_on_disk = gowns_list - existing_gowns

if missing_in_list:
    print("The following gowns exist on disk but are not listed:")
    print(", ".join(missing_in_list))
else:
    print("All gown directories found on disk are listed.")

if missing_on_disk:
    print("The following gowns are listed but not found on disk:")
    print(", ".join(missing_on_disk))
else:
    print("All gowns in the list are present as directories.")

print(f"Total directories checked: {i}")