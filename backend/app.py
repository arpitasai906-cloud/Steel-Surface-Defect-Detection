# project: Defect Analysis System
# Submitted by: Arpita Sai
# University: KIIT University
# Duration: 4th May to 4th June


print("Server starting...")

from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np

app = Flask(__name__)
CORS(app)

# Load trained model
model = tf.keras.models.load_model("defect_model.h5")

# Defect classes
class_names = [
    'crazing',
    'inclusion',
    'patches',
    'pitted_surface',
    'rolled-in_scale',
    'scratches'
]

def predict_defect(img_path):

    img = image.load_img(img_path, target_size=(224, 224))

    x = image.img_to_array(img)

    x = x / 255.0

    x = np.expand_dims(x, axis=0)

    preds = model.predict(x)
    print(preds)
    predicted_class = class_names[np.argmax(preds)]
    

    return predicted_class

@app.route('/predict', methods=['POST'])
def predict():

    file = request.files['file']

    path = "temp.jpg"

    file.save(path)

    result = predict_defect(path)

    return jsonify({
        "defect": result
    })

if __name__ == '__main__':
    app.run(debug=True)