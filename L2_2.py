# -*- coding: utf-8 -*-
import os
import hashlib
def get_file_checksum(file_path):
    """Вычисляет MD5-хеш файла (бинарное чтение для точности)[cite: 108, 112]."""
    try:
        with open(file_path, 'rb') as f:
            content = f.read()
            return hashlib.md5(content).hexdigest()
    except (IOError, OSError):
        return None
def manage_duplicates():
    root_dir = input("Enter path to directory: ")
    if not os.path.isdir(root_dir):
        print("Error: Invalid directory path.")
        return
    hashes = {}
    print("Scanning files...")
    for root, _, files in os.walk(root_dir):
        for filename in files:
            full_path = os.path.join(root, filename)
            checksum = get_file_checksum(full_path)
            
            if checksum:
                if checksum not in hashes:
                    hashes[checksum] = []
                hashes[checksum].append(full_path)
    # Поиск групп, где больше одного файла 
    duplicates_groups = [paths for paths in hashes.values() if len(paths) > 1]

    if not duplicates_groups:
        print("No duplicates found.")
        return
    print(f"\nFound {len(duplicates_groups)} groups of duplicates:")
    for i, group in enumerate(duplicates_groups, 1):
        print(f"Group {i}:")
        for path in group:
            print(f"  [ ] {path}")
    confirm = input("\nDo you want to delete duplicates? (y/n): ").lower()
    if confirm == 'y':
        for group in duplicates_groups: 
            original = group[0]
            to_delete = group[1:]
            for file_to_remove in to_delete:
                try:
                    os.remove(file_to_remove)
                    print(f"Deleted: {file_to_remove}")
                except Exception as e:
                    print(f"Failed to delete {file_to_remove}: {e}")
        print("\nCleanup finished.")
    else:
        print("\nDeletion cancelled.")

if __name__ == "__main__":
    manage_duplicates()
