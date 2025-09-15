import os

def rename_files(directory, pattern):
    if not os.path.isdir(directory):
        print(f"Directory '{directory}' does not exist.")
        return
    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    for idx, filename in enumerate(files, 1):
        ext = os.path.splitext(filename)[1]
        new_name = f"{pattern}_{idx}{ext}"
        os.rename(os.path.join(directory, filename), os.path.join(directory, new_name))
    print("Files renamed successfully.")

if __name__ == "__main__":
    target_dir = input("Enter the directory with files to rename: ")
    pattern = input("Enter the new filename pattern (e.g., 'file'): ")
    rename_files(target_dir, pattern)
