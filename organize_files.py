import json
from datetime import datetime
UNDO_LOG = 'undo_log.json'

def save_undo_log(action, details):
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'action': action,
        'details': details
    }
    try:
        if os.path.exists(UNDO_LOG):
            with open(UNDO_LOG, 'r', encoding='utf-8') as f:
                log = json.load(f)
        else:
            log = []
        log.append(log_entry)
        with open(UNDO_LOG, 'w', encoding='utf-8') as f:
            json.dump(log, f, indent=2)
    except Exception as e:
        logging.error(f"Failed to save undo log: {e}")

def undo_last_operation():
    if not os.path.exists(UNDO_LOG):
        print("No undo log found.")
        return
    try:
        with open(UNDO_LOG, 'r', encoding='utf-8') as f:
            log = json.load(f)
        if not log:
            print("No operations to undo.")
            return
        last = log.pop()
        action = last['action']
        details = last['details']
        if action == 'move':
            # Move file back to original location
            shutil.move(details['dst'], details['src'])
            print(f"Restored {details['dst']} to {details['src']}")
            logging.info(f"Restored {details['dst']} to {details['src']}")
        elif action == 'delete':
            # Restore deleted file from backup
            shutil.move(details['backup'], details['path'])
            print(f"Restored deleted file {details['path']}")
            logging.info(f"Restored deleted file {details['path']}")
        else:
            print(f"Unknown action: {action}")
        # Save updated log
        with open(UNDO_LOG, 'w', encoding='utf-8') as f:
            json.dump(log, f, indent=2)
    except Exception as e:
        print(f"Failed to undo last operation: {e}")
        logging.error(f"Failed to undo last operation: {e}")
def search_files_by_content(directory, keyword):
    matches = []
    for root, _, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        if keyword in line:
                            matches.append(filepath)
                            break
            except Exception as e:
                logging.error(f"Failed to search {filepath}: {e}")
    if matches:
        print(f"Files containing '{keyword}':")
        for m in matches:
            print(m)
        logging.info(f"Found {len(matches)} files containing '{keyword}' in {directory}.")
    else:
        print(f"No files containing '{keyword}' found.")
        logging.info(f"No files containing '{keyword}' found in {directory}.")
import os
import shutil
from collections import defaultdict
import schedule
import time
 
import hashlib
import logging
logging.basicConfig(
    filename='automation.log',
    level=logging.INFO,
    format='%(asctime)s %(levelname)s: %(message)s'
)

# Define file type categories
FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
    'Videos': ['.mp4', '.avi', '.mov', '.mkv'],
    'Music': ['.mp3', '.wav', '.aac'],
    'Archives': ['.zip', '.rar', '.tar', '.gz'],
    'Scripts': ['.py', '.js', '.sh', '.bat'],
}


def hash_file(filepath, block_size=65536):
    hasher = hashlib.md5()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(block_size), b''):
            hasher.update(chunk)
    return hasher.hexdigest()

def find_duplicates(directory):
    hashes = {}
    duplicates = []
    for root, _, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)
            file_hash = hash_file(filepath)
            if file_hash in hashes:
                duplicates.append((filepath, hashes[file_hash]))
            else:
                hashes[file_hash] = filepath
    return duplicates

def organize_files(directory, email=None):
    if not os.path.isdir(directory):
        print(f"Directory '{directory}' does not exist.")
        return
    for category, extensions in FILE_TYPES.items():
        category_path = os.path.join(directory, category)
        os.makedirs(category_path, exist_ok=True)
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath):
            ext = os.path.splitext(filename)[1].lower()
            moved = False
            for category, extensions in FILE_TYPES.items():
                if ext in extensions:
                    dst = os.path.join(directory, category, filename)
                    shutil.move(filepath, dst)
                    save_undo_log('move', {'src': filepath, 'dst': dst})
                    moved = True
                    break
            if not moved:
                other_path = os.path.join(directory, 'Other')
                os.makedirs(other_path, exist_ok=True)
                dst = os.path.join(other_path, filename)
                shutil.move(filepath, dst)
                save_undo_log('move', {'src': filepath, 'dst': dst})
    print("Files organized successfully.")
    logging.info(f"Organized files in {directory}.")
    # Duplicate detection
    duplicates = find_duplicates(directory)
    if duplicates:
        print("Duplicate files detected:")
        logging.info(f"Found {len(duplicates)} duplicate files in {directory}.")
        for dup, orig in duplicates:
            print(f"Duplicate: {dup}\nOriginal: {orig}\n")
            logging.info(f"Duplicate: {dup} | Original: {orig}")
        remove = input("Do you want to remove all duplicates? (y/n): ").strip().lower()
        if remove == 'y':
            for dup, _ in duplicates:
                try:
                    # Backup before delete
                    backup = dup + '.bak'
                    shutil.copy2(dup, backup)
                    os.remove(dup)
                    save_undo_log('delete', {'path': dup, 'backup': backup})
                    print(f"Removed: {dup}")
                    logging.info(f"Removed duplicate: {dup}")
                except Exception as e:
                    print(f"Failed to remove {dup}: {e}")
                    logging.error(f"Failed to remove {dup}: {e}")
        else:
            print("No duplicates were removed.")
            logging.info("No duplicates were removed.")
    if email:
        print(f"Notification would be sent to {email} (email feature disabled in this version).")
        logging.info(f"Notification would be sent to {email} (email feature disabled in this version).")

    # Prompt for file content search
    do_search = input("Do you want to search for a keyword in files? (y/n): ").strip().lower()
    if do_search == 'y':
        keyword = input("Enter the keyword to search for: ").strip()
        search_files_by_content(directory, keyword)


def schedule_organize(directory, interval_minutes, email=None):
    def job():
        print(f"[Scheduled] Organizing files in {directory}...")
        organize_files(directory, email=email)
    schedule.every(interval_minutes).minutes.do(job)
    print(f"Scheduled organization every {interval_minutes} minutes. Press Ctrl+C to stop.")
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nScheduler stopped.")


if __name__ == "__main__":
    target_dir = input("Enter the directory to organize: ")
    mode = input("Run once or schedule? (once/schedule): ").strip().lower()
    email = input("Enter your Gmail address for notification (or leave blank): ").strip()
    email = email if email else None
    if mode == "schedule":
        interval = int(input("Enter interval in minutes: "))
        schedule_organize(target_dir, interval, email=email)
    else:
        organize_files(target_dir, email=email)
    # Undo prompt
    do_undo = input("Do you want to undo the last operation? (y/n): ").strip().lower()
    if do_undo == 'y':
        undo_last_operation()
