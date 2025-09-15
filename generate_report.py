import os
from collections import Counter

def generate_report(directory):
    if not os.path.isdir(directory):
        print(f"Directory '{directory}' does not exist.")
        return
    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    ext_counter = Counter([os.path.splitext(f)[1].lower() for f in files])
    total_files = len(files)
    print(f"Summary Report for: {directory}")
    print(f"Total files: {total_files}")
    for ext, count in ext_counter.items():
        print(f"{ext or 'No Extension'}: {count}")

if __name__ == "__main__":
    target_dir = input("Enter the directory to summarize: ")
    generate_report(target_dir)
import os
from collections import Counter

def generate_report(directory):
    if not os.path.isdir(directory):
        print(f"Directory '{directory}' does not exist.")
        return
    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    ext_counter = Counter([os.path.splitext(f)[1].lower() for f in files])
    total_files = len(files)
    print(f"Summary Report for: {directory}")
    print(f"Total files: {total_files}")
    for ext, count in ext_counter.items():
        print(f"{ext or 'No Extension'}: {count}")

if __name__ == "__main__":
    target_dir = input("Enter the directory to summarize: ")
    generate_report(target_dir)
