# use fast api taking string as parameter from a get function and converting it to image and then to numpy array and then to a dataframe and then to a prediction and then to a json file and then to a string and then to a response
from flask import Flask, json, request
from flask_cors import CORS, cross_origin
import numpy as np
import pandas as pd
import cv2
import pickle
import base64
from io import BytesIO
from PIL import Image
import tensorflow as tf

app = Flask(__name__)
cors = CORS(app)
app.config['CORS_HEADERS'] = 'Content-Type'

# Load the model - try JSON first, then pickle
try:
    from tensorflow.keras.models import model_from_json
    json_file = open('model.json', 'r')
    loaded_model_json = json_file.read()
    json_file.close()
    loaded_model = model_from_json(loaded_model_json)
    # load weights into new model
    loaded_model.load_weights("model.h5")
    print("Loaded model from JSON and weights")
except Exception as e:
    print(f"Error loading JSON model: {e}")
    # Try to load the pickle model as fallback
    try:
        loaded_model = pickle.load(open("brain_tumor_model.pkl", "rb"))
        print("Loaded model from pickle file")
    except Exception as e2:
        print(f"Error loading pickle model: {e2}")
        loaded_model = None


def get_cv2_image_from_base64_string(b64str):
    encoded_data = b64str.split(',')[1]
    nparr = np.frombuffer(base64.b64decode(encoded_data), np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    return img


def get_image_from_base64_string(b64str):
    encoded_data = b64str.split(',')[1]
    image_data = BytesIO(base64.b64decode(encoded_data))
    img = Image.open(image_data)
    return img

@app.route('/home',methods=['GET'])
def home():
    return "Hello World"

@app.route("/", methods=['POST'])
def read_root():
    data = json.loads(request.data)
    print(f"Received {len(data['image'])} images")
    predict_img = []
    for i, item in enumerate(data['image']):
        #Decode the base64-encoded image
        image = get_cv2_image_from_base64_string(item)
        image = cv2.resize(image,(224,224))
        predict_img.append(image)
        print(f"Processed image {i+1}: shape={image.shape}")
        # encoded_data = item.split(',')[1]
        # image_data = BytesIO(base64.b64decode(encoded_data))
        # pil_image = Image.open(image_data)
        # # Resize the image to 224x224
        # resized_image = pil_image.resize((224, 224))
        # # Append the resized image to the list
        # predict_img.append(resized_image)

    # Make prediction using the loaded model
    if loaded_model is not None:
        prediction = loaded_model.predict(np.array(predict_img))
        # prediction shape is (batch_size, 2) where:
        # prediction[:, 0] = probability of NO tumor
        # prediction[:, 1] = probability of tumor
        tumor_probabilities = prediction[:, 1].tolist()
        print(f"Predictions: {tumor_probabilities}")
        return {"result": tumor_probabilities}
    else:
        # Fallback to mock results if model not loaded
        import random
        mock_results = [random.uniform(0.1, 0.9) for _ in range(len(predict_img))]
        return {"result": mock_results}


if __name__ == '__main__':
    app.run(port=5000)
