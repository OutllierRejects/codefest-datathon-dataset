#!/usr/bin/env python3

import os
import sys
from pathlib import Path
from huggingface_hub import HfApi, upload_folder
import json

def upload_dataset_to_hf():
    """Upload the road issues dataset to Hugging Face Hub"""
    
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
        
        # Upload the entire dataset folder
        print("📁 Uploading dataset files...")
        
        # Upload data directory
        api.upload_folder(
            folder_path=os.path.join(dataset_path, "data"),
            repo_id=repo_id,
            repo_type="dataset",
            path_in_repo="data",
            commit_message="Add dataset images and structure"
        )
        
        # Upload README.md
        api.upload_file(
            path_or_fileobj=os.path.join(dataset_path, "README.md"),
            path_in_repo="README.md",
            repo_id=repo_id,
            repo_type="dataset",
            commit_message="Add dataset README"
        )
        
        # Upload metadata
        api.upload_file(
            path_or_fileobj=os.path.join(dataset_path, "dataset-metadata.json"),
            path_in_repo="dataset-metadata.json",
            repo_id=repo_id,
            repo_type="dataset",
            commit_message="Add dataset metadata"
        )
        
        print(f"🎉 Successfully uploaded dataset to: https://huggingface.co/datasets/{repo_id}")
        
    except Exception as e:
        print(f"❌ Error uploading to Hugging Face: {e}")
        sys.exit(1)

if __name__ == "__main__":
    upload_dataset_to_hf()