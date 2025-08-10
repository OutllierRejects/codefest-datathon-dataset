#!/usr/bin/env python3
"""
Script to move images from 'pothole and speed breaker detect.v1i.multiclass' directory 
to proper folders in 'data/Road Issues/' based on their classification in the CSV files.

Classification rules:
- Images with "broken road" = 1, "potholes" = 0 → "data/Road Issues/Damaged Road issues"
- Images with "broken road" = 0, "potholes" = 1 → "data/Road Issues/Pothole Issues" 
- Images with both labels = 1 → "data/Road Issues/Mixed Issues" (created automatically)
- Images with both labels = 0 → Skipped (no issue detected)
"""

import os
import shutil
import csv
import sys
from pathlib import Path

def create_directory_if_not_exists(path):
    """Create directory if it doesn't exist"""
    Path(path).mkdir(parents=True, exist_ok=True)
    print(f"Ensured directory exists: {path}")

def process_csv_and_move_images(source_dir, csv_file, dest_base_dir, split_name):
    """
    Process a CSV file and move images based on their classifications
    
    Args:
        source_dir: Directory containing the images
        csv_file: Path to the CSV file with classifications
        dest_base_dir: Base destination directory
        split_name: Name of the split (test, train, valid)
    """
    
    # Destination directories
    damaged_road_dir = os.path.join(dest_base_dir, "Damaged Road issues", split_name)
    pothole_dir = os.path.join(dest_base_dir, "Pothole Issues", split_name)
    mixed_dir = os.path.join(dest_base_dir, "Mixed Issues", split_name)
    
    # Create destination directories
    create_directory_if_not_exists(damaged_road_dir)
    create_directory_if_not_exists(pothole_dir)
    create_directory_if_not_exists(mixed_dir)
    
    # Counters for statistics
    stats = {
        'damaged_road': 0,
        'pothole': 0,
        'mixed': 0,
        'skipped_no_issue': 0,
        'errors': 0
    }
    
    print(f"\nProcessing {split_name} split...")
    print(f"Reading CSV: {csv_file}")
    
    with open(csv_file, 'r', newline='') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            filename = row['filename']
            broken_road = int(row['broken road'])
            potholes = int(row['potholes'])
            
            source_file = os.path.join(source_dir, filename)
            
            # Check if source file exists
            if not os.path.exists(source_file):
                print(f"WARNING: Source file not found: {source_file}")
                stats['errors'] += 1
                continue
            
            # Determine destination based on classification
            if broken_road == 1 and potholes == 0:
                # Damaged road only
                dest_file = os.path.join(damaged_road_dir, filename)
                category = 'damaged_road'
            elif broken_road == 0 and potholes == 1:
                # Pothole only
                dest_file = os.path.join(pothole_dir, filename)
                category = 'pothole'
            elif broken_road == 1 and potholes == 1:
                # Both issues (mixed)
                dest_file = os.path.join(mixed_dir, filename)
                category = 'mixed'
            else:
                # Both labels are 0 - no issue detected, skip
                print(f"SKIPPED (no issue): {filename}")
                stats['skipped_no_issue'] += 1
                continue
            
            # Move the file
            try:
                shutil.move(source_file, dest_file)
                print(f"MOVED {category}: {filename}")
                stats[category] += 1
            except Exception as e:
                print(f"ERROR moving {filename}: {str(e)}")
                stats['errors'] += 1
    
    return stats

def main():
    # Base directories
    base_dir = "/home/ranuga/Programming/Team/OutlierRejects/codefest-datathon-dataset"
    source_base_dir = os.path.join(base_dir, "pothole and speed breaker detect.v1i.multiclass")
    dest_base_dir = os.path.join(base_dir, "data", "Road Issues")
    
    # Define splits to process
    splits = ['test', 'train', 'valid']
    
    # Overall statistics
    total_stats = {
        'damaged_road': 0,
        'pothole': 0,
        'mixed': 0,
        'skipped_no_issue': 0,
        'errors': 0
    }
    
    print("="*60)
    print("IMAGE CLASSIFICATION AND MOVEMENT SCRIPT")
    print("="*60)
    print(f"Source base directory: {source_base_dir}")
    print(f"Destination base directory: {dest_base_dir}")
    print()
    
    # Check if source directory exists
    if not os.path.exists(source_base_dir):
        print(f"ERROR: Source directory does not exist: {source_base_dir}")
        sys.exit(1)
    
    # Process each split
    for split in splits:
        source_dir = os.path.join(source_base_dir, split)
        csv_file = os.path.join(source_dir, "_classes.csv")
        
        # Check if split directory and CSV exist
        if not os.path.exists(source_dir):
            print(f"WARNING: Split directory not found: {source_dir}")
            continue
            
        if not os.path.exists(csv_file):
            print(f"WARNING: CSV file not found: {csv_file}")
            continue
        
        # Process this split
        split_stats = process_csv_and_move_images(source_dir, csv_file, dest_base_dir, split)
        
        # Add to total stats
        for key in total_stats:
            total_stats[key] += split_stats[key]
        
        # Print split summary
        print(f"\n{split.upper()} SPLIT SUMMARY:")
        print(f"  Damaged Road: {split_stats['damaged_road']} images")
        print(f"  Pothole: {split_stats['pothole']} images")
        print(f"  Mixed Issues: {split_stats['mixed']} images")
        print(f"  Skipped (no issue): {split_stats['skipped_no_issue']} images")
        print(f"  Errors: {split_stats['errors']} images")
        print("-" * 40)
    
    # Print final summary
    print("\n" + "="*60)
    print("FINAL SUMMARY")
    print("="*60)
    print(f"Total Damaged Road images moved: {total_stats['damaged_road']}")
    print(f"Total Pothole images moved: {total_stats['pothole']}")
    print(f"Total Mixed Issues images moved: {total_stats['mixed']}")
    print(f"Total images skipped (no issue): {total_stats['skipped_no_issue']}")
    print(f"Total errors encountered: {total_stats['errors']}")
    print(f"Total images processed: {sum(total_stats.values())}")
    
    if total_stats['mixed'] > 0:
        print(f"\nNOTE: {total_stats['mixed']} images with both 'broken road' and 'pothole' labels")
        print("were placed in 'Mixed Issues' directories.")
    
    print("\nImage movement completed successfully!")

if __name__ == "__main__":
    main()