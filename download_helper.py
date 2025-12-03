#!/usr/bin/env python3
"""
Brain Tumor Dataset Download Helper
Downloads and organizes brain scan images for testing
"""

import os
import requests
import zipfile
from pathlib import Path

def create_download_instructions():
    """Create step-by-step download instructions"""
    
    instructions = """
# 🧠 Brain Tumor Detection - Dataset Download Guide

## 🥇 RECOMMENDED: Kaggle Dataset (Easiest)

### Step 1: Create Kaggle Account
1. Go to: https://www.kaggle.com/
2. Click "Sign Up" (free)
3. Verify your email

### Step 2: Download Dataset
1. Go to: https://www.kaggle.com/datasets/navoneel/brain-mri-images-for-brain-tumor-detection
2. Click "Download" button
3. Save the ZIP file to your project folder

### Step 3: Extract and Organize
1. Extract the ZIP file
2. You'll get folders:
   - `yes/` - Images WITH tumors
   - `no/` - Images WITHOUT tumors

### Step 4: Test Your Model
```bash
# Test with tumor images
python test_image.py "path/to/yes/image1.jpg"

# Test with normal images  
python test_image.py "path/to/no/image1.jpg"
```

## 🔬 Alternative Sources

### BRATS Dataset (Research Grade)
- URL: https://www.med.upenn.edu/cbica/brats2018/data.html
- Registration required
- High-quality research data

### TCIA (Medical Grade)
- URL: https://www.cancerimagingarchive.net/
- Professional medical images
- DICOM format

### Radiopaedia (Educational)
- URL: https://radiopaedia.org/
- Search "brain tumor"
- Right-click images to save

## 📁 Expected File Structure
```
Brain-Tumor-Detection-main/
├── sample_images/          # Your current test images
├── real_brain_scans/       # New folder for real images
│   ├── with_tumor/         # Images with tumors
│   └── without_tumor/      # Normal brain scans
└── test_image.py          # Your test script
```

## 🎯 Testing Tips
1. Start with Kaggle dataset (easiest)
2. Test 5-10 images from each category
3. Compare results with known labels
4. Real images should give more varied probabilities
"""
    
    with open('DOWNLOAD_INSTRUCTIONS.md', 'w') as f:
        f.write(instructions)
    
    print("📋 Download instructions created: DOWNLOAD_INSTRUCTIONS.md")
    print("📁 Open the file to see detailed steps!")

def create_test_folder():
    """Create folder structure for real brain scans"""
    
    folders = [
        'real_brain_scans',
        'real_brain_scans/with_tumor',
        'real_brain_scans/without_tumor'
    ]
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
    
    print("📁 Created folder structure for real brain scans:")
    print("   real_brain_scans/")
    print("   ├── with_tumor/")
    print("   └── without_tumor/")

if __name__ == "__main__":
    print("🧠 Brain Tumor Detection - Dataset Setup")
    print("=" * 50)
    
    create_download_instructions()
    create_test_folder()
    
    print("\n✅ Setup complete!")
    print("📖 Next steps:")
    print("1. Read DOWNLOAD_INSTRUCTIONS.md")
    print("2. Download Kaggle dataset")
    print("3. Extract images to real_brain_scans/ folders")
    print("4. Test with: python test_image.py real_brain_scans/with_tumor/image1.jpg")
