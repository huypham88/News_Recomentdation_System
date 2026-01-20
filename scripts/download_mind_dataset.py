"""
Script to download MIND dataset
"""

import os
import urllib.request
import zipfile
from pathlib import Path

def download_mind_dataset():
    """Download MIND Small dataset"""
    
    print("📥 DOWNLOADING MIND DATASET...")
    print("=" * 60)
    
    # URLs
    MIND_SMALL_TRAIN_URL = "https://mind201910small.blob.core.windows.net/release/MINDsmall_train.zip"
    MIND_SMALL_DEV_URL = "https://mind201910small.blob.core.windows.net/release/MINDsmall_dev.zip"
    
    # Directories
    raw_dir = Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)
    
    # Download Train
    print("\n1️⃣ Downloading MINDsmall_train.zip...")
    train_zip = raw_dir / "MINDsmall_train.zip"
    
    if not train_zip.exists():
        urllib.request.urlretrieve(MIND_SMALL_TRAIN_URL, train_zip)
        print("✅ Downloaded MINDsmall_train.zip")
    else:
        print("⏭️  MINDsmall_train.zip already exists")
    
    # Download Dev
    print("\n2️⃣ Downloading MINDsmall_dev.zip...")
    dev_zip = raw_dir / "MINDsmall_dev.zip"
    
    if not dev_zip.exists():
        urllib.request.urlretrieve(MIND_SMALL_DEV_URL, dev_zip)
        print("✅ Downloaded MINDsmall_dev.zip")
    else:
        print("⏭️  MINDsmall_dev.zip already exists")
    
    # Extract Train
    print("\n3️⃣ Extracting MINDsmall_train.zip...")
    with zipfile.ZipFile(train_zip, 'r') as zip_ref:
        zip_ref.extractall(raw_dir / "MINDsmall_train")
    print("✅ Extracted to data/raw/MINDsmall_train/")
    
    # Extract Dev
    print("\n4️⃣ Extracting MINDsmall_dev.zip...")
    with zipfile.ZipFile(dev_zip, 'r') as zip_ref:
        zip_ref.extractall(raw_dir / "MINDsmall_dev")
    print("✅ Extracted to data/raw/MINDsmall_dev/")
    
    print("\n" + "=" * 60)
    print("🎉 DOWNLOAD COMPLETE!")
    print("=" * 60)
    print("\n📂 Dataset location:")
    print("   - Train: data/raw/MINDsmall_train/")
    print("   - Dev: data/raw/MINDsmall_dev/")

if __name__ == "__main__":
    download_mind_dataset()
