import tensorflow as tf
import numpy as np
import os
from tensorflow.keras.preprocessing import image

model = tf.keras.models.load_model('resnet_skin_model.h5')
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

test_folder = 'C:\\Users\\Omen\\Desktop\\Facultate\\An 2\\Sem II\\Inteligenta Artificiala\\test'

IMG_SIZE = (256, 256)  # use the same size as in training

for filename in os.listdir(test_folder):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg','.webp')):
        img_path = os.path.join(test_folder, filename)
        img = image.load_img(img_path, target_size=IMG_SIZE)
        img_array = image.img_to_array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        prediction = model.predict(img_array)[0][0]
        label = "Dark spots" if prediction >= 0.4 else "Clear skin"
        print(f"{filename}: {label} ({prediction:.2f})")
