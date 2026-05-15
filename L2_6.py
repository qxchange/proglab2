# -*- coding: utf-8 -*-
import os
import shutil
import argparse
import time
from datetime import datetime, timedelta

def reorganize():
    parser = argparse.ArgumentParser(description="Reorganize files by age and size.")
    parser.add_argument("--source", required=True, help="Source directory path")
    parser.add_argument("--days", type=int, required=True, help="Days threshold for Archive")
    parser.add_argument("--size", type=int, required=True, help="Size threshold (bytes) for Small")
    args = parser.parse_args()
    source_dir = args.source.strip('"')
    if not os.path.isdir(source_dir):
        print(f"Error: Directory {source_dir} not found.")
        return
    archive_dir = os.path.join(source_dir, "Archive")
    small_dir = os.path.join(source_dir, "Small")
    now = datetime.now()
    days_threshold = timedelta(days=args.days)
    files = [f for f in os.listdir(source_dir) if os.path.isfile(os.path.join(source_dir, f))]
    for filename in files:
        file_path = os.path.join(source_dir, filename)
        file_stat = os.stat(file_path)
        file_mtime = datetime.fromtimestamp(file_stat.st_mtime)
        file_size = file_stat.st_size
        if (now - file_mtime) > days_threshold:
            if not os.path.exists(archive_dir):
                os.makedirs(archive_dir) 
            shutil.move(file_path, os.path.join(archive_dir, filename))
            print(f"Moved to Archive: {filename}")
            continue 
        if file_size < args.size:
            if not os.path.exists(small_dir):
                os.makedirs(small_dir) 
            shutil.move(file_path, os.path.join(small_dir, filename))
            print(f"Moved to Small: {filename}")

if __name__ == "__main__":
    reorganize()
