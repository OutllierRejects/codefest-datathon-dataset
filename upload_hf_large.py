#!/usr/bin/env python3

import os
import sys
from pathlib import Path
from huggingface_hub import HfApi
import time

def upload_dataset_to_hf():
    """Upload the road issues dataset to Hugging Face Hub using large folder upload"""
    
    # Dataset configuration
    repo_id = "Programmer-RD-AI/road-issues-detection-dataset"
    dataset_path = "/home/ranuga/Programming/Team/OutlierRejects/codefest-datathon-dataset"
    
    # Initialize HF API
    api = HfApi()
    
    try:
        print("🚀 Starting upload to Hugging Face Hub...")
        
        # Create the repository if it doesn't exist
        try:
            api.create_repo(
                repo_id=repo_id,
                repo_type="dataset",
                exist_ok=True
            )
            print(f"✅ Repository {repo_id} is ready")
        except Exception as e:
            print(f"⚠️  Repository creation issue: {e}")
        
        print("📁 Uploading dataset using large folder method...")
        
        # First upload smaller files individually
        files_to_upload = [
            ("README.md", "README.md"),
            ("dataset-metadata.json", "dataset-metadata.json")
        ]
        
        for local_file, remote_path in files_to_upload:
            local_path = os.path.join(dataset_path, local_file)
            if os.path.exists(local_path):
                print(f"📄 Uploading {local_file}...")
                api.upload_file(
                    path_or_fileobj=local_path,
                    path_in_repo=remote_path,
                    repo_id=repo_id,
                    repo_type="dataset",
                    commit_message=f"Add {local_file}"
                )
        
        # Upload the large data folder
        print("📁 Starting large folder upload for data directory...")
        data_path = os.path.join(dataset_path, "data")
        
        # Use upload_large_folder for the data directory
        api.upload_large_folder(
            folder_path=data_path,
            repo_id=repo_id,
            repo_type="dataset",
            commit_message="Add dataset images and structure"
        )
        
        print(f"🎉 Successfully uploaded dataset to: https://huggingface.co/datasets/{repo_id}")
        
    except Exception as e:
        print(f"❌ Error uploading to Hugging Face: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    upload_dataset_to_hf()