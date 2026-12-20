
import os
import shutil

source_folder = "Automation_Test"
destination_folder = os.path.join(source_folder, "Images")

if not os.path.exists(source_folder):
    print("Source folder not found!")

else:
    os.makedirs(destination_folder, exist_ok=True)

    moved_count = 0

    for filename in os.listdir(source_folder):
        source_path = os.path.join(source_folder, filename)

        if os.path.isfile(source_path) and filename.lower().endswith((".jpg", ".jpeg", ".png")):

            destination_path = os.path.join(destination_folder, filename)

            if os.path.exists(destination_path):
                print(f"Already exists: {filename}")
                continue

            shutil.move(source_path, destination_path)
            print(f"Moved: {filename}")
            moved_count += 1

    print(f"Total images moved: {moved_count}")
    print("File organization completed!")
