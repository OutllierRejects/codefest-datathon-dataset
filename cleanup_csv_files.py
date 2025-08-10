#!/usr/bin/env python3
"""
Script to remove all _classes.csv files from the dataset directories.
This cleans up the dataset to contain only images.
"""

import os
import glob

def main():
    base_dir = "/home/ranuga/Programming/Team/OutlierRejects/codefest-datathon-dataset"
    
    print("="*60)
    print("CSV FILES CLEANUP SCRIPT")
    print("="*60)
    print(f"Searching for CSV files in: {base_dir}")
    print()
    
    # Find all CSV files containing "classes" in the name
    csv_patterns = [
        "**/classes.csv",
        "**/*classes*.csv",
        "**/_classes.csv"
    ]
    
    csv_files = []
    for pattern in csv_patterns:
        csv_files.extend(glob.glob(os.path.join(base_dir, pattern), recursive=True))
    
    # Remove duplicates by converting to set and back to list
    csv_files = list(set(csv_files))
    
    if not csv_files:
        print("No CSV files found.")
        return
    
    print(f"Found {len(csv_files)} CSV files to remove:")
    print("-" * 40)
    
    removed_count = 0
    error_count = 0
    
    for csv_file in csv_files:
        relative_path = os.path.relpath(csv_file, base_dir)
        try:
            if os.path.exists(csv_file):
                os.remove(csv_file)
                print(f"REMOVED: {relative_path}")
                removed_count += 1
            else:
                print(f"NOT FOUND: {relative_path}")
        except Exception as e:
            print(f"ERROR removing {relative_path}: {str(e)}")
            error_count += 1
    
    print("-" * 40)
    print(f"Successfully removed: {removed_count} files")
    print(f"Errors encountered: {error_count} files")
    print()
    print("CSV cleanup completed!")

if __name__ == "__main__":
    main()