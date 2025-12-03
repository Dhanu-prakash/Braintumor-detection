#!/usr/bin/env python3
"""
Brain Tumor Detection Test Script
Test images with your brain tumor detection model
"""

import requests
import base64
import os
import sys

def test_image(image_path):
    """Test a single image with the brain tumor detection API"""
    if not os.path.exists(image_path):
        print(f"Error: File '{image_path}' not found!")
        return
    
    try:
        # Read and encode image
        with open(image_path, 'rb') as f:
            img_data = base64.b64encode(f.read()).decode()
        
        # Send request to API
        response = requests.post('http://localhost:5000/', 
                               json={'image': [f'data:image/png;base64,{img_data}']})
        
        if response.status_code == 200:
            result = response.json()['result'][0]
            tumor_probability = result
            
            # Handle very small numbers
            if tumor_probability < 1e-10:
                tumor_probability_display = f"{tumor_probability:.2e}"
                percentage_display = f"{tumor_probability*100:.2e}%"
            else:
                tumor_probability_display = f"{tumor_probability:.6f}"
                percentage_display = f"{tumor_probability*100:.4f}%"
            
            print(f"Image: {os.path.basename(image_path)}")
            print(f"Tumor Probability: {tumor_probability_display} ({percentage_display})")
            
            # Interpretation
            if tumor_probability > 0.7:
                print("Interpretation: HIGH probability of tumor detected")
            elif tumor_probability > 0.5:
                print("Interpretation: MODERATE probability of tumor")
            elif tumor_probability > 0.1:
                print("Interpretation: LOW probability of tumor")
            else:
                print("Interpretation: VERY LOW probability of tumor (likely normal)")
            print("-" * 50)
        else:
            print(f"Error: API returned status code {response.status_code}")
            
    except Exception as e:
        print(f"Error testing image: {e}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python test_image.py <image_path>")
        print("Example: python test_image.py sample_images/normal_brain_1.png")
        return
    
    image_path = sys.argv[1]
    test_image(image_path)

if __name__ == "__main__":
    main()
