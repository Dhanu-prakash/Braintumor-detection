#!/usr/bin/env python3
"""
Batch Brain Tumor Detection Tester
Tests multiple images and shows summary results
"""

import os
import requests
import base64
import glob

def test_image_batch(image_path):
    """Test a single image and return results"""
    try:
        with open(image_path, 'rb') as f:
            img_data = base64.b64encode(f.read()).decode()
        
        response = requests.post('http://localhost:5000/', 
                               json={'image': [f'data:image/png;base64,{img_data}']})
        
        if response.status_code == 200:
            result = response.json()['result'][0]
            return result
        else:
            return None
    except Exception as e:
        print(f"Error testing {image_path}: {e}")
        return None

def batch_test():
    """Test multiple images and show summary"""
    
    print("🧠 Brain Tumor Detection - Batch Testing")
    print("=" * 60)
    
    # Test tumor images
    tumor_folder = "real_brain_scans/with_tumor"
    normal_folder = "real_brain_scans/without_tumor"
    
    tumor_results = []
    normal_results = []
    
    # Test 10 tumor images
    print("\n🔍 Testing TUMOR images...")
    tumor_files = glob.glob(f"{tumor_folder}/*.jpg")[:10] + glob.glob(f"{tumor_folder}/*.JPG")[:5]
    
    for i, file_path in enumerate(tumor_files):
        result = test_image_batch(file_path)
        if result is not None:
            tumor_results.append(result)
            filename = os.path.basename(file_path)
            print(f"  {i+1:2d}. {filename:<20} → {result:.6f} ({result*100:.2f}%)")
    
    # Test 10 normal images
    print("\n🔍 Testing NORMAL images...")
    normal_files = glob.glob(f"{normal_folder}/*.jpg")[:5] + glob.glob(f"{normal_folder}/*.JPG")[:5] + glob.glob(f"{normal_folder}/*.jpeg")[:5]
    
    for i, file_path in enumerate(normal_files):
        result = test_image_batch(file_path)
        if result is not None:
            normal_results.append(result)
            filename = os.path.basename(file_path)
            print(f"  {i+1:2d}. {filename:<20} → {result:.6f} ({result*100:.2f}%)")
    
    # Summary
    print("\n📊 SUMMARY RESULTS")
    print("=" * 60)
    
    if tumor_results:
        avg_tumor_prob = sum(tumor_results) / len(tumor_results)
        max_tumor_prob = max(tumor_results)
        min_tumor_prob = min(tumor_results)
        
        print(f"TUMOR Images ({len(tumor_results)} tested):")
        print(f"  Average probability: {avg_tumor_prob:.6f} ({avg_tumor_prob*100:.2f}%)")
        print(f"  Highest probability: {max_tumor_prob:.6f} ({max_tumor_prob*100:.2f}%)")
        print(f"  Lowest probability:  {min_tumor_prob:.6f} ({min_tumor_prob*100:.2f}%)")
    
    if normal_results:
        avg_normal_prob = sum(normal_results) / len(normal_results)
        max_normal_prob = max(normal_results)
        min_normal_prob = min(normal_results)
        
        print(f"\nNORMAL Images ({len(normal_results)} tested):")
        print(f"  Average probability: {avg_normal_prob:.6f} ({avg_normal_prob*100:.2f}%)")
        print(f"  Highest probability: {max_normal_prob:.6f} ({max_normal_prob*100:.2f}%)")
        print(f"  Lowest probability:  {min_normal_prob:.6f} ({min_normal_prob*100:.2f}%)")
    
    # Accuracy assessment
    print(f"\n🎯 MODEL PERFORMANCE:")
    if tumor_results and normal_results:
        # Count correct predictions (tumor > 0.5, normal < 0.5)
        correct_tumor = sum(1 for x in tumor_results if x > 0.5)
        correct_normal = sum(1 for x in normal_results if x < 0.5)
        total_correct = correct_tumor + correct_normal
        total_tested = len(tumor_results) + len(normal_results)
        accuracy = (total_correct / total_tested) * 100
        
        print(f"  Accuracy: {accuracy:.1f}% ({total_correct}/{total_tested})")
        print(f"  Tumor detection: {correct_tumor}/{len(tumor_results)} correct")
        print(f"  Normal detection: {correct_normal}/{len(normal_results)} correct")

if __name__ == "__main__":
    batch_test()


