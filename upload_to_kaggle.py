#!/usr/bin/env python3

import os
import sys
import json
import shutil
from pathlib import Path

def setup_kaggle_credentials():
    """Setup Kaggle credentials from local kaggle.json"""
    kaggle_dir = Path.home() / '.kaggle'
    kaggle_dir.mkdir(exist_ok=True)
    
    # Copy kaggle.json to ~/.kaggle/
    local_kaggle_json = Path('kaggle.json')
    target_kaggle_json = kaggle_dir / 'kaggle.json'
    
    if local_kaggle_json.exists():
        shutil.copy2(local_kaggle_json, target_kaggle_json)
        target_kaggle_json.chmod(0o600)  # Set proper permissions
        print("✅ Kaggle credentials configured")
    else:
        print("❌ kaggle.json not found")
        return False
    return True

def create_kaggle_dataset_metadata():
    """Create dataset-meta.json for Kaggle upload"""
    metadata = {
        "title": "Road Issues Detection Dataset",
        "id": "programmerrdai/road-issues-detection-dataset",
        "licenses": [{"name": "CC0-1.0"}],
        "keywords": [
            "computer vision",
            "image classification", 
            "road safety",
            "infrastructure",
            "potholes",
            "road damage",
            "urban planning",
            "smart cities",
            "environmental monitoring"
        ],
        "collaborators": [],
        "data": []
    }
    
    with open('dataset-meta.json', 'w') as f:
        json.dump(metadata, f, indent=2)
    
    print("✅ Created dataset-meta.json for Kaggle")

def upload_to_kaggle():
    """Upload dataset to Kaggle"""
    try:
        import kaggle
        
        print("🚀 Starting upload to Kaggle...")
        
        # Create dataset metadata
        create_kaggle_dataset_metadata()
        
        # Create new dataset
        try:
            kaggle.api.dataset_create_new(
                folder='.',
                convert_to_csv=False,
                dir_mode='tar'
            )
            print("🎉 Successfully created new dataset on Kaggle!")
        except Exception as create_error:
            print(f"⚠️  Dataset creation failed: {create_error}")
            
            # Try to create a new version if dataset exists
            print("🔄 Attempting to create new version...")
            kaggle.api.dataset_create_version(
                folder='.',
                version_notes="Updated road issues detection dataset with comprehensive image collection",
                convert_to_csv=False,
                dir_mode='tar'
            )
            print("🎉 Successfully updated dataset on Kaggle!")
        
        print("📊 Dataset available at: https://www.kaggle.com/datasets/programmerrdai/road-issues-detection-dataset")
        
    except Exception as e:
        print(f"❌ Error uploading to Kaggle: {e}")
        return False
    
    return True

def main():
    """Main upload function"""
    if not setup_kaggle_credentials():
        sys.exit(1)
    
    if not upload_to_kaggle():
        sys.exit(1)
    
    print("✅ All uploads completed successfully!")

if __name__ == "__main__":
    main()