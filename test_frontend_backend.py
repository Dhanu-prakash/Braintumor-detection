#!/usr/bin/env python3
"""
Frontend-Backend Communication Test
Tests if the frontend can properly communicate with the backend
"""

import requests
import base64
from PIL import Image
import io
import json

def test_backend_connection():
    """Test if backend is accessible"""
    try:
        response = requests.get('http://localhost:5000/home')
        if response.status_code == 200:
            print("✅ Backend is running and accessible")
            return True
        else:
            print(f"❌ Backend returned status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Cannot connect to backend: {e}")
        return False

def test_prediction_endpoint():
    """Test the prediction endpoint that frontend uses"""
    try:
        # Create a test image
        img = Image.new('RGB', (224, 224), color='white')
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='PNG')
        img_data = base64.b64encode(img_bytes.getvalue()).decode()
        
        # Test the exact format the frontend sends
        data = {
            'image': [f'data:image/png;base64,{img_data}']
        }
        
        print("🧪 Testing prediction endpoint...")
        response = requests.post('http://localhost:5000/', json=data)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Prediction endpoint working")
            print(f"   Response: {result}")
            return True
        else:
            print(f"❌ Prediction endpoint failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing prediction endpoint: {e}")
        return False

def test_cors_headers():
    """Test CORS headers"""
    try:
        response = requests.options('http://localhost:5000/')
        cors_headers = {
            'Access-Control-Allow-Origin': response.headers.get('Access-Control-Allow-Origin'),
            'Access-Control-Allow-Methods': response.headers.get('Access-Control-Allow-Methods'),
            'Access-Control-Allow-Headers': response.headers.get('Access-Control-Allow-Headers')
        }
        
        print("🌐 CORS Headers:")
        for header, value in cors_headers.items():
            if value:
                print(f"   {header}: {value}")
            else:
                print(f"   {header}: Not set")
        
        return True
    except Exception as e:
        print(f"❌ Error checking CORS: {e}")
        return False

def main():
    print("🔍 Frontend-Backend Communication Test")
    print("=" * 50)
    
    # Test 1: Backend connection
    backend_ok = test_backend_connection()
    
    if backend_ok:
        # Test 2: CORS headers
        test_cors_headers()
        
        # Test 3: Prediction endpoint
        prediction_ok = test_prediction_endpoint()
        
        print("\n📋 Summary:")
        print(f"   Backend Connection: {'✅ OK' if backend_ok else '❌ FAILED'}")
        print(f"   Prediction Endpoint: {'✅ OK' if prediction_ok else '❌ FAILED'}")
        
        if backend_ok and prediction_ok:
            print("\n🎉 All tests passed! Frontend should work now.")
            print("   Go to http://localhost:3000 to test the web interface")
        else:
            print("\n⚠️  Some tests failed. Check the backend configuration.")
    else:
        print("\n❌ Backend is not running. Start it with: python app.py")

if __name__ == "__main__":
    main()


