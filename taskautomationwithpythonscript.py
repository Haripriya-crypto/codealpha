import os
import shutil

# 1 Define source and destination folders
source_folder = r"C:\Users\user\Desktop\code alpha"       
destination_folder = r"C:\Users\user\Desktop\first project"  

# 2 Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)
    print(f"Created destination folder: {destination_folder}")

# 3 Loop through all files in the source folder
for filename in os.listdir(source_folder):
    if filename.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)

        # 4 Move the file
        shutil.move(source_path, destination_path)
        print(f"Moved: {filename}")

print(" All JPG files moved successfully!")
