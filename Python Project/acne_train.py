import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # minimize tensorflow logs to errors only

import warnings
warnings.filterwarnings("ignore")

import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import numpy as np
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score
import random

class AcneModel:
    def __init__(self, input_shape=(224, 224, 3), num_classes=4):
        self.input_shape = input_shape
        self.num_classes = num_classes
        self.model = self._build_model()
    
    def _build_model(self):
        model = models.Sequential([
            layers.Input(shape=self.input_shape),
            layers.Conv2D(32, (3,3), activation='relu'),
            layers.MaxPooling2D(2,2),
            layers.Conv2D(64, (3,3), activation='relu'),
            layers.MaxPooling2D(2,2),
            layers.Conv2D(128, (3,3), activation='relu'),
            layers.MaxPooling2D(2,2),
            layers.Flatten(),
            layers.Dense(128, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(self.num_classes, activation='softmax')
        ])
        model.compile(optimizer='adam',
                      loss='categorical_crossentropy',  
                      metrics=['accuracy'])
        return model
    
    def train(self, train_data, val_data, epochs=7):
        history = self.model.fit(train_data,
                                 validation_data=val_data,
                                 epochs=epochs)
        return history
    
    def predict(self, img):
        if len(img.shape) == 3:
            img = tf.expand_dims(img, 0)
        preds = self.model.predict(img)
        return preds
    
    def save(self, path):
        self.model.save(path)
    
    def load(self, path):
        self.model = models.load_model(path)


dataset_dir = 'C:/Users/Antonia/Dataset-Smartglow'

datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)

train_generator = datagen.flow_from_directory(
    dataset_dir,
    target_size=(224, 224),
    batch_size=32,
    class_mode='categorical',  
    subset='training'
)

validation_generator = datagen.flow_from_directory(
    dataset_dir,
    target_size=(224, 224),
    batch_size=32,
    class_mode='categorical',
    subset='validation',
    shuffle=False  # keep order for correct evaluation
)


# create acne classification model
model = AcneModel(input_shape=(224,224,3), num_classes=4)

# train the model for 7 epochs
history = model.train(train_generator, validation_generator, epochs=7)

# evaluate model on validation set
val_loss, val_acc = model.model.evaluate(validation_generator)
print(f"validation loss: {val_loss:.4f}, validation accuracy: {val_acc:.4f}")

# collect predictions and true labels for validation data
validation_generator.reset()

# predict probabilities for all validation images
predict_probas = model.model.predict(validation_generator, verbose=1)

# predicted classes are the indices with highest probability
y_pred = np.argmax(predict_probas, axis=1)

# true classes from validation generator
y_true = validation_generator.classes

# print confusion matrix
cm = confusion_matrix(y_true, y_pred)
print("Confusion matrix:")
print(cm)

# print classification report with precision, recall, f1-score
print("\nClassification report by class:")
target_names = list(validation_generator.class_indices.keys())
print(classification_report(y_true, y_pred, target_names=target_names))

# print some random examples with predicted and true labels
print("\nRandom examples with predictions and true labels:")
filepaths = validation_generator.filepaths
for _ in range(5):
    idx = random.randint(0, len(filepaths) - 1)
    filepath = filepaths[idx]
    predicted_class = target_names[y_pred[idx]]
    true_class = target_names[y_true[idx]]
    print(f"File: {filepath} | Predicted: {predicted_class} | True: {true_class}")

# print final accuracy as percentage
accuracy = np.sum(y_pred == y_true) / len(y_true)
print(f"\nFinal validation accuracy: {accuracy * 100:.2f}%")

print("\nBinary accuracy (acne vs clear_skin):")

# acne labels
acne_labels = ['acne_level1', 'acne_level2', 'acne_level3']

# map index -> label
idx_to_label = {v: k for k, v in validation_generator.class_indices.items()}

# transform labels to "acne" / "clear_skin"
y_true_binary = ['acne' if idx_to_label[i] in acne_labels else 'clear_skin' for i in y_true]
y_pred_binary = ['acne' if idx_to_label[i] in acne_labels else 'clear_skin' for i in y_pred]

binary_accuracy = accuracy_score(y_true_binary, y_pred_binary)
print(f"Binary acne detection accuracy: {binary_accuracy * 100:.2f}%")


model.save('acne_model.h5')
print("ACNE MODEL SAVED: acne_model.h5")
