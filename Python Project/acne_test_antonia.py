import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # minimize tensorflow logs to errors only

import warnings
warnings.filterwarnings("ignore")

import tensorflow as tf
from tensorflow.keras.models import load_model
import numpy as np
from tensorflow.keras.preprocessing import image

#load model
model = load_model('acne_model.h5')

def predict_acne(image_path):
    img = image.load_img(image_path, target_size=(224, 224))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)  # batch size 1
    
    preds = model.predict(img_array)
    class_idx = np.argmax(preds)
    
    # class dict = the same as the one used during training
    class_names = ['acne_level1', 'acne_level2', 'acne_level3', 'clear_skin']
    
    return class_names[class_idx], preds[0][class_idx]

img_path = "C:/Users/Antonia/OneDrive/Pictures/testAntonia.jpg"
label, confidence = predict_acne(img_path)
print(f"Predicted class: {label} with confidence {confidence:.2f}")


img_path = "C:/Users/Antonia/OneDrive/Pictures/1.png"
label, confidence = predict_acne(img_path)
print(f"Predicted class: {label} with confidence {confidence:.2f}")


img_path = "C:/Users/Antonia/OneDrive/Pictures/2.png"
label, confidence = predict_acne(img_path)
print(f"Predicted class: {label} with confidence {confidence:.2f}")


img_path = "C:/Users/Antonia/OneDrive/Pictures/3.png"
label, confidence = predict_acne(img_path)
print(f"Predicted class: {label} with confidence {confidence:.2f}")