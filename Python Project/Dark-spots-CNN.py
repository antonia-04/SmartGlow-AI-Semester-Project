import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import ResNet50
from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import ModelCheckpoint
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.utils.class_weight import compute_class_weight

# Parameters
IMG_SIZE = (256, 256)
BATCH_SIZE = 32
DATASET_PATH = r'C:\Users\Omen\Desktop\Facultate\An 2\Sem II\Inteligenta Artificiala\dataset'
MODEL_SAVE_PATH = 'resnet_skin_model.keras'

# ImageDataGenerators
train_datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2,
    horizontal_flip=True,
    rotation_range=15,
    zoom_range=0.1,
    brightness_range=(0.9, 1.1),
    shear_range=0.1
)

val_datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2
)

train_gen = train_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='binary',
    subset='training',
    shuffle=True,
    seed=42
)

val_gen = val_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='binary',
    subset='validation',
    shuffle=True,
    seed=42
)

# Compute class weights to balance bias
class_weights = compute_class_weight(
    class_weight='balanced',
    classes=np.unique(train_gen.classes),
    y=train_gen.classes
)
class_weights = dict(enumerate(class_weights))
class_weights = {0:1, 1:5}
base_model = ResNet50(include_top=False, input_shape=(*IMG_SIZE, 3), weights='imagenet')
base_model.trainable = True

for layer in base_model.layers[:30]:
    layer.trainable = False

inputs = layers.Input(shape=(*IMG_SIZE, 3))
x = base_model(inputs, training=False)
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dense(256, activation='relu')(x)
x = layers.BatchNormalization()(x)
x = layers.Dropout(0.4)(x)
x = layers.Dense(64, activation='relu')(x)
x = layers.Dropout(0.2)(x)
outputs = layers.Dense(1, activation='sigmoid')(x)

model = models.Model(inputs, outputs)

model.compile(optimizer=tf.keras.optimizers.Adam(2e-4),
              loss='binary_crossentropy',
              metrics=['accuracy'])

# Train
checkpoint = ModelCheckpoint(MODEL_SAVE_PATH, save_best_only=True)
history = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=30,
    class_weight=class_weights,
    callbacks=[checkpoint]
)

# Evaluation
val_gen.reset()
y_pred_probs = model.predict(val_gen)
y_pred = (y_pred_probs > 0.4).astype(int).flatten()
y_true = val_gen.classes[:len(y_pred)]

# Metrics
cm = confusion_matrix(y_true, y_pred)
print("\nFINAL RESULTS")
print("Overall Accuracy:", accuracy_score(y_true, y_pred))
print("Confusion Matrix:\n", cm)
print("Classification Report:\n", classification_report(y_true, y_pred, target_names=val_gen.class_indices.keys()))

# Plot
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].plot(history.history['accuracy'], label='Train Accuracy')
axes[0].plot(history.history['val_accuracy'], label='Validation Accuracy')
axes[0].set_title('Accuracy')
axes[0].legend()
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[1],
            xticklabels=val_gen.class_indices.keys(),
            yticklabels=val_gen.class_indices.keys())
axes[1].set_title('Confusion Matrix')
plt.tight_layout()
plt.show()
